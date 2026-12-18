"""Un quiz dall'inizio alla fine: scheda → voci → progetto HyperFrames → controllo → render → volume → foglio dei fotogrammi.

  python3 produci.py <scheda.json> <cartella di lavoro> [--solo-tempi]

<scheda.json> ha "tipo": "quizzone" o "falsa" (esempi in esempi/). Con --solo-tempi non chiama Gemini: usa le voci già
indicate in "voci" (prove senza spesa). Senza, voci.py fa una sola lettura Gemini per tutto il reel.
Scrive in <cartella>: voci/, parole.json, scheda-pronta.json, hf/ (il progetto), grezzo.mp4, <id>.mp4 (finale, −14 LUFS,
picco −1,5, x264 CRF 20), foglio.jpg (12 fotogrammi da guardare con Read) ed esito.json (durata, domanda in scena,
avvisi del controllo, tempi).
Variabili: MAGAZZINO (default /home/claude/da-vicino-materiali), HF_VERSIONE (default 0.10.8).
"""
import json
import os
import shutil
import subprocess
import sys
import time

QUIZ = os.path.dirname(os.path.abspath(__file__))
MACCHINA = os.path.dirname(QUIZ)
HFV = os.environ.get("HF_VERSIONE", "0.10.8")
SHELL = "/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell"
GSAP = os.path.expanduser("~/.cache/davicino/gsap.min.js")


def env():
    e = dict(os.environ, HYPERFRAMES_NO_TELEMETRY="1")
    if os.path.exists(SHELL):
        e["PRODUCER_HEADLESS_SHELL_PATH"] = SHELL
    return e


def sh(cmd, cwd=None, timeout=None, check=True):
    t = time.time()
    p = subprocess.run(cmd, cwd=cwd, env=env(), capture_output=True, text=True, timeout=timeout)
    if check and p.returncode:
        raise SystemExit(f"errore ({' '.join(cmd[:4])}…):\n{p.stdout[-2000:]}\n{p.stderr[-2000:]}")
    return p, round(time.time() - t, 1)


def gsap():
    if os.path.exists(GSAP):
        return
    d = os.path.dirname(GSAP)
    os.makedirs(d, exist_ok=True)
    sh(["npm", "pack", "gsap@3.15.0", "--silent"], cwd=d)
    sh(["tar", "xzf", "gsap-3.15.0.tgz", "package/dist/gsap.min.js"], cwd=d)
    shutil.copy(f"{d}/package/dist/gsap.min.js", GSAP)


def foglio(video, out, n=12):
    """12 fotogrammi in una griglia 6×2 (270×480 ciascuno), da guardare prima dei revisori."""
    d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", video],
                             capture_output=True, text=True).stdout)
    tmp = out + ".d"
    os.makedirs(tmp, exist_ok=True)
    for i in range(n):
        t = d * (i + 0.5) / n
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", video, "-frames:v", "1", "-vf", "scale=270:480,"
                        f"drawtext=text='{t:.1f}s':x=8:y=8:fontsize=22:fontcolor=white:box=1:boxcolor=black@0.6",
                        f"{tmp}/{i:02d}.jpg"], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{tmp}/%02d.jpg", "-vf", "tile=6x2", "-frames:v", "1", "-q:v", "3", out], check=True)
    shutil.rmtree(tmp)


def main():
    scheda_path, lavoro = sys.argv[1], os.path.abspath(sys.argv[2])
    os.makedirs(lavoro, exist_ok=True)
    scheda = json.load(open(scheda_path))
    tempi = {}
    # 1 · voci e tempi delle parole
    cmd = ["python3", f"{QUIZ}/voci.py", scheda_path, lavoro] + (["--solo-tempi"] if "--solo-tempi" in sys.argv else [])
    p, tempi["voci"] = sh(cmd, timeout=1800)
    print(p.stdout.strip()[-1500:], flush=True)
    pronta = f"{lavoro}/scheda-pronta.json"
    # 2 · progetto HyperFrames
    gsap()
    hf = f"{lavoro}/hf"
    if os.path.exists(hf):
        shutil.rmtree(hf)
    _, tempi["init"] = sh(["npx", "-y", f"hyperframes@{HFV}", "init", hf, "--skip-skills", "--non-interactive", "--resolution", "portrait"],
                          cwd=lavoro, timeout=600)
    gen = "crea_hf.py" if scheda["tipo"] == "quizzone" else "crea_hf_falsa.py"
    p, tempi["generatore"] = sh(["python3", f"{QUIZ}/{gen}", pronta, hf], timeout=600)
    scaletta = json.loads(p.stdout.strip().splitlines()[-1])
    print("scaletta:", json.dumps(scaletta, ensure_ascii=False), flush=True)
    # 3 · controllo di HyperFrames (zona sicura, sovrapposizioni): zero errori, altrimenti ci si ferma
    p, tempi["check"] = sh(["npx", "-y", f"hyperframes@{HFV}", "check", "--json"], cwd=hf, timeout=600, check=False)
    try:
        ck = json.loads(p.stdout[p.stdout.index("{"):])
    except ValueError:
        ck = {"grezzo": p.stdout[-3000:]}
    json.dump(ck, open(f"{lavoro}/check.json", "w"), ensure_ascii=False, indent=1)
    errori = sum(v.get("errorCount", 0) for v in ck.values() if isinstance(v, dict))
    avvisi = sum(v.get("warningCount", 0) for v in ck.values() if isinstance(v, dict))
    if errori or ck.get("ok") is False:
        raise SystemExit(f"il controllo di HyperFrames ha trovato {errori} errori: vedi {lavoro}/check.json")
    # 4 · render (una ripresa se si blocca: «capture_disk stalled» visto il 2/12)
    grezzo = f"{lavoro}/grezzo.mp4"
    for prova in (1, 2):
        try:
            _, tempi[f"render{prova}"] = sh(["npx", "-y", f"hyperframes@{HFV}", "render", "--crf", "18", "-o", grezzo], cwd=hf, timeout=1500)
            break
        except (SystemExit, subprocess.TimeoutExpired) as e:
            print(f"render {prova} non riuscito: {str(e)[:500]}", flush=True)
            if prova == 2:
                raise SystemExit("render non riuscito due volte")
    # 5 · volume −14 LUFS e ricodifica finale (codice/correzioni.py, senza taglio della coda: è già di 2 s)
    sys.path.insert(0, f"{MACCHINA}/codice")
    import correzioni
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", grezzo],
                               capture_output=True, text=True).stdout)
    finale = f"{lavoro}/{scheda['id']}.mp4"
    t = time.time()
    fatto = correzioni.correggi(grezzo, {"durata_s": dur}, finale)
    tempi["volume"] = round(time.time() - t, 1)
    foglio(finale, f"{lavoro}/foglio.jpg")
    esito = {"id": scheda["id"], "tipo": scheda["tipo"], "video": finale, "foglio": f"{lavoro}/foglio.jpg", "durata_s": round(dur, 2),
             "scaletta": scaletta, "volume": fatto, "tempi_s": tempi, "check_avvisi": avvisi}
    json.dump(esito, open(f"{lavoro}/esito.json", "w"), ensure_ascii=False, indent=1)
    print(json.dumps(esito, ensure_ascii=False, indent=1), flush=True)


if __name__ == "__main__":
    main()
