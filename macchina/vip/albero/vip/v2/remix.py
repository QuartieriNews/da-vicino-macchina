"""Rifà solo l'audio di un reel v2 già montato (video invariato) e la consegna."""
import subprocess, sys
sys.path.insert(0, "/home/claude/vip/v2")
sys.path.insert(0, "/home/claude/rubriche/scripts")
sys.path.insert(0, "/home/claude/vip/reels")
import reelkit as rk
from storia import Storia, WORK, OUT
from vipreel import loudness
for slug in sys.argv[1:]:
    r = Storia(slug)
    r.mix(f"{WORK}/{slug}_audio.m4a")
    out = f"{OUT}/{slug}.mp4"
    rk.mux(f"{WORK}/{slug}_video.mp4", f"{WORK}/{slug}_audio.m4a", out)
    i, tp = loudness(out)
    print(f"{slug} {i:.1f} LUFS  TP {tp:.1f} dBTP", flush=True)
