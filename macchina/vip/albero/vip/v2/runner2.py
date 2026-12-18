"""Lavoratore in background per i reel v2. Uso: python3 runner2.py <nome> [minuti_max]

Prende in ordine le schede elencate in v2/order.txt e le porta fino alla consegna (build, voce, musica, montaggio,
consegna), poi fa il provino di controllo in v2/qa/<slug>.jpg e libera lo spazio dei file intermedi.
Rifà una scheda se la scheda è più recente della consegna. Gli errori finiscono in logs/<slug>.err (saltati finché la
scheda non cambia). Due lavoratori possono girare insieme: ogni scheda è prenotata con un lucchetto.
"""
import fcntl
import os
import subprocess
import sys
import time

V2 = "/home/claude/vip/v2"
os.makedirs(f"{V2}/qa", exist_ok=True)
os.makedirs(f"{V2}/locks", exist_ok=True)
name = sys.argv[1]
limit = time.time() + 60 * float(sys.argv[2] if len(sys.argv) > 2 else 115)


def todo(slug):
    spec = f"{V2}/specs/{slug}.json"
    if not os.path.exists(spec):
        return False
    err = f"{V2}/logs/{slug}.err"
    if os.path.exists(err) and os.path.getmtime(err) > os.path.getmtime(spec):
        return False
    out = f"{V2}/deliver/{slug}.mp4"
    return not os.path.exists(out) or os.path.getmtime(out) < os.path.getmtime(spec)


def log(msg):
    print(time.strftime("%H:%M"), name, msg, flush=True)


while time.time() < limit:
    order = [ln.strip() for ln in open(f"{V2}/order.txt") if ln.strip() and not ln.startswith("#")]
    job = None
    for slug in order:
        if not todo(slug):
            continue
        lk = open(f"{V2}/locks/{slug}.lock", "w")
        try:
            fcntl.flock(lk, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            lk.close()
            continue
        if not todo(slug):          # done by the other worker meanwhile
            lk.close()
            continue
        job = (slug, lk)
        break
    if not job:
        time.sleep(15)
        continue
    slug, lk = job
    t0 = time.time()
    m0 = os.path.getmtime(f"{V2}/specs/{slug}.json")
    lf = f"{V2}/logs/{slug}.run.log"
    with open(lf, "a") as f:
        r = subprocess.run(["python3", f"{V2}/v2.py", slug, "--steps", "build,voice,music,render,deliver"], cwd=V2, stdout=f,
                           stderr=subprocess.STDOUT)
    if r.returncode != 0:
        tail = open(lf).read()[-1500:]
        open(f"{V2}/logs/{slug}.err", "w").write(tail)
        log(f"ERRORE {slug}: {tail.strip().splitlines()[-1][:160]}")
    else:
        subprocess.run(["python3", f"{V2}/qa2.py", f"{V2}/qa/{slug}.jpg", slug], cwd=V2, capture_output=True)
        for junk in (f"{V2}/out/{slug}.mp4", f"{V2}/work/{slug}.pcm", f"{V2}/work/{slug}.raw.wav"):
            if os.path.exists(junk):
                os.remove(junk)
        out = f"{V2}/deliver/{slug}.mp4"
        if os.path.getmtime(f"{V2}/specs/{slug}.json") != m0 and os.path.exists(out):
            os.utime(out, (m0, m0))      # the spec changed during the render: make it due again
        last = [ln for ln in open(lf).read().splitlines() if ln.startswith("OK ")]
        log(f"{last[-1] if last else 'OK ' + slug}  ({(time.time() - t0) / 60:.1f} min)")
    fcntl.flock(lk, fcntl.LOCK_UN)
    lk.close()
log("fermo (tempo scaduto)")
