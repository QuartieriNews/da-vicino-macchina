#!/usr/bin/env python3
"""Invito a seguire sovrapposto a un reel già montato (per i reel vecchi senza scheda: formato 2027, revisione del 23/12).

  python3 strumenti/segui_sovrapposto.py <video> <secondo> <@handle> <colore #RRGGBB> "<riga sotto>" <uscita.mp4>

Disegna la stessa pillola dei modelli 2027 (cerchio col «+» nel colore della pagina, «Segui @…», riga in corsivo oro),
in alto a sinistra (top 96 px), per 4,6 s con dissolvenza, e la sovrappone con ffmpeg. Audio copiato.
"""
import subprocess, sys
from PIL import Image, ImageDraw, ImageFont

video, t, handle, colore, riga, out = sys.argv[1], float(sys.argv[2]), sys.argv[3], sys.argv[4], sys.argv[5], sys.argv[6]
INTER = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
SERIF = "/home/claude/da-vicino-macchina/macchina/quiz/fonts/InstrumentSerif-Italic.ttf"
S = 2  # disegno a doppia risoluzione, poi riduco
f1 = ImageFont.truetype(INTER, 40 * S)
f2 = ImageFont.truetype(SERIF, 36 * S)
t1 = f"Segui {handle}"
w1 = f1.getbbox(t1)[2]; w2 = f2.getbbox(riga)[2]
W = (16 + 84 + 20) * S + max(w1, w2) + 34 * S
H = 114 * S
img = Image.new("RGBA", (W + 40 * S, H + 40 * S), (0, 0, 0, 0))
d = ImageDraw.Draw(img)
ox, oy = 0, 0
d.rounded_rectangle([ox, oy, ox + W, oy + H], radius=H // 2, fill=(10, 14, 22, 238), outline=(255, 255, 255, 96), width=3 * S)
cx, cy, r = ox + (16 + 42) * S, oy + H // 2, 42 * S
c = tuple(int(colore.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4))
d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=c + (255,), outline=(251, 246, 236, 102), width=5 * S)
fp = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Bold.otf", 58 * S)
bb = d.textbbox((0, 0), "+", font=fp)
d.text((cx - (bb[0] + bb[2]) / 2, cy - (bb[1] + bb[3]) / 2), "+", font=fp, fill=(251, 246, 236, 255))
x = ox + (16 + 84 + 20) * S
d.text((x, oy + 14 * S), t1, font=f1, fill=(251, 246, 236, 255))
d.text((x, oy + 14 * S + 44 * S + 6 * S), riga, font=f2, fill=(242, 193, 78, 255))
img = img.resize((img.width // S, img.height // S), Image.LANCZOS)
png = out + ".pillola.png"
img.save(png)
fi = f"fade=in:st={t:.2f}:d=0.4:alpha=1,fade=out:st={t + 4.3:.2f}:d=0.3:alpha=1"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", video, "-loop", "1", "-t", f"{t + 4.8:.2f}", "-i", png,
                "-filter_complex", f"[1:v]format=rgba,{fi}[p];[0:v][p]overlay=66:96:eof_action=pass:enable='between(t,{t:.2f},{t + 4.6:.2f})'[v]",
                "-map", "[v]", "-map", "0:a?", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
                "-c:a", "copy", "-movflags", "+faststart", out], check=True)
print(out)
