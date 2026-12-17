#!/usr/bin/env python3
"""Porta i suoni scelti a un livello comune (-20 LUFS integrati, picco sotto -1 dBFS): data/sfx/<nome>.wav.
  python3 sfx_norm.py dl/riot_1.mp3:riot dl/cannon_1.mp3:cannon ...
"""
import re, subprocess, sys
D = "/home/claude/davicino/data/sfx"
for arg in sys.argv[1:]:
    src, name = arg.split(":")
    src = f"{D}/{src}"
    out = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", src, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    I = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", out)[-1])
    g = -20.0 - I
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-af", f"volume={g:.2f}dB,alimiter=limit=0.89:level=false", "-ar", "48000", "-ac", "2", f"{D}/{name}.wav"], check=True)
    print(f"{name}: {I:.1f} LUFS -> -20 (guadagno {g:+.1f} dB)")
