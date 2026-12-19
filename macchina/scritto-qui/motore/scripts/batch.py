"""Morning batch: voices, timings, montage and masters for a list of episodes.
  python3 -I batch.py voices 7 8 9 ...   -> for each: Gemini 3.1 reading, word timings, pauses shortened if > 41.5 s
  python3 -I batch.py render 7 8 9 ...   -> two montages at a time, then finalize (1080p -14 LUFS, 720p, poster)
Logs in work/batch.log. Stops a voice on the first daily-limit error and says so (no retry loops)."""
import json
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor

ROOT = "/home/claude/scritto-qui"
sys.path.insert(0, f"{ROOT}/scripts")
import episodes  # noqa: E402

LOG = open(f"{ROOT}/work/batch.log", "a")


def log(*a):
    s = time.strftime("%H:%M:%S ") + " ".join(str(x) for x in a)
    print(s, flush=True)
    LOG.write(s + "\n")
    LOG.flush()


def run(cmd, timeout=1800):
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, cwd=f"{ROOT}/scripts")
    return r.returncode, (r.stdout + r.stderr)


def dur(name):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                        f"{ROOT}/dl/voce/{name}.mp3"], capture_output=True, text=True)
    return float(r.stdout.strip() or 0)


def voice(k):
    e = episodes.EP[k]
    final = e["voice"]               # e.g. "ts1c"
    base = final[:-1] if final.endswith("c") else final + "_raw"
    txt = " ".join(c.replace("|", " ") for c in e["chunks"])
    open(f"{ROOT}/dl/voce/{base}.txt", "w").write(txt)
    code, out = run(["python3", "-I", "gvoice.py", base, e.get("voice_name", "Umbriel"), txt], 600)
    if code != 0 or "RESOURCE_EXHAUSTED" in out and "candidatesTokenCount" not in out:
        log("VOCE NON RIUSCITA", k, out[-300:].replace("\n", " "))
        return False
    log("voce", k, base, round(dur(base), 1), "s")
    code, out = run(["python3", "-I", "galign2.py", base, txt], 900)
    log("tempi", k, out.strip().splitlines()[0] if out.strip() else out)
    if dur(base) > 41.5:
        code, out = run(["python3", "-I", "tighten.py", base, final, "0.55", "0.3", "0.18"], 300)
        log("pause", k, out.strip())
        code, out = run(["python3", "-I", "galign2.py", final, txt], 900)
        log("tempi", k, final, out.strip().splitlines()[0] if out.strip() else out)
    else:
        for ext in ("mp3", "json", "txt"):
            subprocess.run(["cp", f"{ROOT}/dl/voce/{base}.{ext}", f"{ROOT}/dl/voce/{final}.{ext}"])
    return True


def montage(k):
    e = episodes.EP[k]
    code, out = run(["python3", "-I", "render.py", k, "render"], 3600)
    if code != 0:
        log("MONTAGGIO NON RIUSCITO", k, out[-400:].replace("\n", " "))
        return
    code, out = run(["python3", "-I", "finalize.py", e["slug"]], 1800)
    log("finito", k, out.strip().splitlines()[-1] if out.strip() else out)


if __name__ == "__main__":
    mode, ks = sys.argv[1], sys.argv[2:]
    if mode == "voices":
        for k in ks:
            if not voice(k):
                break
    elif mode == "render":
        with ThreadPoolExecutor(2) as ex:
            list(ex.map(montage, ks))
