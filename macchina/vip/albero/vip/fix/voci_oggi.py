"""Conta le letture Gemini fatte oggi (righe «voce N:» nei log dei montaggi di oggi) e i secondi di audio."""
import re, collections, sys
V2 = "/home/claude/vip/v2"
lo, hi = sys.argv[1] if len(sys.argv) > 1 else "08:00", sys.argv[2] if len(sys.argv) > 2 else "23:59"
runs = collections.Counter()
for r in ("A", "B"):
    lines = open(f"{V2}/logs/runner_{r}.log").read().splitlines()
    today = []
    for line in reversed(lines):          # solo le righe di oggi: dalla fine, finché l'orario resta nella finestra
        if "fermo" in line:
            break
        m = re.match(r"(\d\d:\d\d) [AB] (OK|ERRORE) (\S+?)(:|\s)", line)
        if not m:
            continue
        if not (lo <= m.group(1) <= hi):
            break
        today.append(m.group(3))
    for s in today:
        runs[s] += 1
tot_n, tot_s, rows = 0, 0.0, []
for slug, k in sorted(runs.items()):
    txt = open(f"{V2}/logs/{slug}.run.log").read()
    segs = re.split(r"(?m)^(?:OK \S+.*|Traceback.*)$", txt)
    # gli ultimi k montaggi: k segmenti prima dell'ultimo separatore
    last = segs[-(k + 1):-1] if len(segs) > k else segs
    n, s = 0, 0.0
    for seg in last:
        for m in re.finditer(r"voce \d+: .*?durata ([\d.]+)s", seg):
            n += 1; s += float(m.group(1))
    if n:
        rows.append((slug, n, s)); tot_n += n; tot_s += s
for r in rows: print(f"{r[1]} {r[2]:6.1f}s {r[0]}")
print(f"TOTALE {tot_n} letture, {tot_s:.0f} s")
