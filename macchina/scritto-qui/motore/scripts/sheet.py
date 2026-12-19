"""Contact sheet of a finished reel (for checking): python3 -I sheet.py <slug> [step]
Frames every <step> seconds (default 2.5) from out/<slug>-motion.mp4, tiled 8 per row, with the time on each."""
import subprocess
import sys

from PIL import Image, ImageDraw, ImageFont

ROOT = "/home/claude/scritto-qui"
slug = sys.argv[1]
step = float(sys.argv[2]) if len(sys.argv) > 2 else 2.5
src = f"{ROOT}/out/{slug}-motion.mp4"
dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src],
                           capture_output=True, text=True).stdout.strip())
W, H = 270, 480
ts = [round(0.5 + i * step, 2) for i in range(int((dur - 0.6) / step) + 1)]
tiles = []
for t in ts:
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", src, "-frames:v", "1", "-vf", f"scale={W}:{H}",
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    if len(raw) == W * H * 3:
        tiles.append((t, Image.frombytes("RGB", (W, H), raw)))
cols = 8
rows = (len(tiles) + cols - 1) // cols
sheet = Image.new("RGB", (W * cols, (H + 22) * rows), "white")
d = ImageDraw.Draw(sheet)
f = ImageFont.load_default()
for i, (t, im) in enumerate(tiles):
    x, y = (i % cols) * W, (i // cols) * (H + 22)
    sheet.paste(im, (x, y + 22))
    d.text((x + 6, y + 5), f"{t:.1f} s", fill="black", font=f)
out = f"{ROOT}/work/sheet-{slug.replace('scritto-qui-', '')}.jpg"
sheet.save(out, quality=80)
print(out, len(tiles), "fotogrammi", round(dur, 2), "s")
