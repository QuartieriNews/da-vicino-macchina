"""Final masters of a rendered reel.
  python3 scripts/finalize.py <slug> [poster_time]
out/<slug>.mp4 (render)  ->  out/<slug>-motion.mp4  (1080p to publish, audio at -14 LUFS, true peak -1.5 dB)
                          ->  web/<slug>-720.mp4     (720p for the review page)
                          ->  web/poster/<short>.jpg (frame of the hook card)"""
import json
import re
import subprocess
import sys

ROOT = "/home/claude/scritto-qui"
slug = sys.argv[1]
pt = sys.argv[2] if len(sys.argv) > 2 else "1.4"
src = f"{ROOT}/out/{slug}.mp4"
short = slug.replace("scritto-qui-", "")

# pass 1: measure loudness
COMP = "acompressor=threshold=0.1:ratio=3:attack=5:release=150:makeup=1.6"
r = subprocess.run(["ffmpeg", "-hide_banner", "-i", src, "-af", COMP + ",loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json",
                    "-f", "null", "-"], capture_output=True, text=True)
m = json.loads(re.findall(r"\{[^{}]+\}", r.stderr)[-1])
ln = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
      f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
# pass 2: masters
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-c:v", "libx264", "-preset", "medium", "-crf", "22",
                "-pix_fmt", "yuv420p", "-af", COMP + "," + ln + ",aresample=48000", "-c:a", "aac", "-b:a", "192k",
                "-movflags", "+faststart", f"{ROOT}/out/{slug}-motion.mp4"], check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{ROOT}/out/{slug}-motion.mp4", "-vf", "scale=720:1280:flags=lanczos",
                "-c:v", "libx264", "-preset", "slow", "-crf", "26", "-profile:v", "high", "-pix_fmt", "yuv420p",
                "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", f"{ROOT}/web/{slug}-720.mp4"], check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", pt, "-i", f"{ROOT}/out/{slug}-motion.mp4", "-frames:v", "1",
                "-vf", "scale=720:1280:flags=lanczos", "-q:v", "4", f"{ROOT}/web/poster/{short}.jpg"], check=True)
r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", f"{ROOT}/out/{slug}-motion.mp4", "-af", "ebur128=framelog=quiet",
                    "-f", "null", "-"], capture_output=True, text=True)
lufs = re.findall(r"I:\s+(-?[\d.]+) LUFS", r.stderr)
dur = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                      f"{ROOT}/out/{slug}-motion.mp4"], capture_output=True, text=True).stdout.strip()
print("OK", slug, "LUFS", lufs[-1] if lufs else "?", "dur", dur)
