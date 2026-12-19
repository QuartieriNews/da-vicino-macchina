"""Voices one after the other; each finished voice goes straight to montage (two montages at a time).
  python3 -I morning.py 16 7 8 ...      (log in work/batch.log)"""
import sys
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, "/home/claude/scritto-qui/scripts")
import batch  # noqa: E402

eps = sys.argv[1:]
pool = ThreadPoolExecutor(2)
jobs = []
for k in eps:
    if not batch.voice(k):
        batch.log("STOP: voce non riuscita per", k, "- le successive non partono")
        break
    jobs.append(pool.submit(batch.montage, k))
for j in jobs:
    j.result()
batch.log("MATTINA FINITA", len(jobs), "reel montati")
