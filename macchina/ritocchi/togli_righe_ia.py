"""Copre nel cartello finale di un reel già fatto le righe vietate, senza rifare voce né montaggio (regia, 18/12).

  python3 ritocchi/togli_righe_ia.py <in.mp4> <out.mp4> [--prova <foglio.jpg>]

Decisione di Riccardo del 18/12 («sì»): nei 19 reel già nel pacco si coprono la riga «realizzati con l'IA» (tolta il 26/11)
e, in Chi era?, «Ogni martedì · Chi era?», che diventa «Due volte a settimana · Chi era?».
1. Sull'ultimo fotogramma tesseract trova le righe vietate e il loro riquadro.
2. Ogni riga si copre con una fascia della stessa altezza presa dallo stesso fotogramma, poco sopra o sotto, dove non c'è
   testo: lo sfondo (grana, foto sfocata) resta vivo.
3. La copertura compare con la stessa dissolvenza del cartello: dall'inizio del passaggio (quando la fascia comincia a
   cambiare) alla fine, misurato sulla fascia stessa.
4. Ricodifica x264 CRF 18, audio copiato. Con --prova scrive un foglio prima/dopo degli ultimi secondi.
"""
import json
import re
import subprocess
import sys
import tempfile

import numpy as np
from PIL import Image, ImageDraw, ImageFont

VIETATE = re.compile(r"realizzat\w*\s*con\W*l\W*[il1|]a\b|\(\s*[il1|]a\s*\)|intelligenza artificiale|ogni\s+marted", re.I)
MARTEDI = re.compile(r"ogni\s+marted", re.I)
CREAM = (251, 246, 236)
INTER_SB = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
W, H = 1080, 1920
# Posizioni note dei cartelli finali (dal codice dei motori): fascia da coprire, fascia sorgente, riga nuova.
# Chi era? (chi-era/scripts/reel.py, EndCard): «Ogni martedì · Chi era?» in alto a 981 px (Inter SemiBold 40),
# «Voce e video realizzati con l'IA…» a 1146 px (Inter Medium 28); i crediti delle foto partono da 1319 px.
# VIP (rubriche/scripts/davicino_style.py, end_card incollato a 560 px): riga dell'IA con la base a 1208 px.
FISSE = {"chi-era-": [(970, 1040, 1205, "Due volte a settimana · Chi era?", 981), (1138, 1186, 1245, None, None)],
         "vip-": [(1174, 1230, 1252, None, None)]}


def run(cmd, **k):
    return subprocess.run(cmd, capture_output=True, text=True, **k)


def durata(p):
    return float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]).stdout)


def fotogramma(video, t, path, scala=1, grigio_=False):
    vf = f"scale={W * scala}:{H * scala}" + (",format=gray" if grigio_ else "")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{max(0, t):.3f}", "-i", video, "-frames:v", "1", "-vf", vf, path], check=True)


def righe_ocr(png, scala):
    """Righe di testo (testo, x0, y0, x1, y1) in coordinate 1080×1920."""
    out = run(["tesseract", png, "-", "--psm", "3", "-l", "eng", "tsv"]).stdout
    righe = {}
    for r in out.splitlines()[1:]:
        c = r.split("\t")
        if len(c) < 12 or not c[11].strip():
            continue
        k = (c[2], c[3], c[4])
        x, y, w, h = (int(v) / scala for v in c[6:10])
        t, x0, y0, x1, y1 = righe.get(k, ("", 1e9, 1e9, 0, 0))
        righe[k] = ((t + " " + c[11]).strip(), min(x0, x), min(y0, y), max(x1, x + w), max(y1, y + h))
    return list(righe.values())


def grigio(video, t0, t1, y0, y1, fps=10):
    """La fascia y0-y1 a colori (il grigio confonde sfondi di colore diverso ma stessa luce), ridotta e sfocata
    (la grana non conta), da t0 a t1."""
    h = y1 - y0
    hh = max(2, h // 8)
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t0:.3f}", "-to", f"{t1:.3f}", "-i", video, "-vf",
                          f"fps={fps},crop={W}:{h}:0:{y0},scale=135:{hh},gblur=sigma=2,format=rgb24", "-f", "rawvideo", "-"],
                         capture_output=True).stdout
    k = 135 * hh * 3
    n = len(raw) // k
    return np.frombuffer(raw[:n * k], np.uint8).reshape(n, -1).astype(np.float32)


def _salto(video, t0, d, y0, y1):
    """L'ultimo passaggio prima della fine: tb = da quando la fascia resta uguale all'ultimo fotogramma,
    ta = dove comincia la discesa che porta lì (la dissolvenza)."""
    g = grigio(video, t0, d, y0, y1)
    diff = np.abs(g - g[-1]).mean(axis=1)
    hi, lo = float(diff.max()), float(diff[-5:].mean())
    if hi - lo < 2:          # non cambia negli ultimi 8 secondi
        return 0.0, 0.01
    soglia = lo + 0.15 * (hi - lo)
    tb = next(i for i in range(len(diff)) if diff[i:].max() < soglia)
    ta = tb
    while ta > 0 and diff[ta - 1] > diff[ta] + 0.02 * (hi - lo):
        ta -= 1
    return ta / 10, max(tb, ta + 1) / 10


def finestra(video, d, y0, y1):
    """Inizio e fine dell'entrata del cartello finale, misurate su tutto il fotogramma: la copertura prende lo sfondo
    dallo stesso fotogramma, quindi va bene per tutto il tempo in cui il cartello è in scena, anche prima che la riga
    compaia, e non tocca mai la scena precedente."""
    t0 = max(0.0, d - 8)
    ca, cb = _salto(video, t0, d, 0, H)
    return t0 + ca, t0 + cb


def correggi(video, out, prova=None):
    d = durata(video)
    tmp = tempfile.mkdtemp()
    nome = video.rsplit("/", 1)[-1]
    fisse = next((v for k, v in FISSE.items() if k in nome), None)
    piano = []      # (riga, a, b, sorgente, testo nuovo, alto del testo nuovo)
    if fisse:
        piano = [("posizione nota del motore", a_, b_, src_, nuovo_, top_) for a_, b_, src_, nuovo_, top_ in fisse]
    else:
        # più fotogrammi della fine, in grigio e ingranditi
        righe, vietate = [], []
        for i, t in enumerate((d - 0.4, d - 0.9, d - 1.5)):
            fotogramma(video, t, f"{tmp}/fine{i}.png", 2, grigio_=True)
            rr = righe_ocr(f"{tmp}/fine{i}.png", 2)
            righe += rr
            for r in rr:
                if VIETATE.search(r[0]) and not any(abs(r[2] - v[2]) < 15 for v in vietate):
                    vietate.append(r)
        if not vietate:
            return {"video": video, "righe": [], "nota": "nessuna riga vietata trovata"}
        testo_y = [(r[2], r[4]) for r in righe if r not in vietate and len(re.sub(r"\W", "", r[0])) >= 2]
        for (t, x0, y0, x1, y1) in vietate:
            a_, b_ = int(y0) - 12, int(y1) + 12
            h_ = b_ - a_
            cand = [a_ + sg * dy for dy in range(h_ + 8, 400, 6) for sg in (-1, 1)]
            src_ = next((y for y in cand if 0 <= y and y + h_ <= H and all(y + h_ < q0 - 6 or y > q1 + 6 for q0, q1 in testo_y + [(a_, b_)])), None)
            if src_ is None:
                return {"video": video, "errore": f"nessuna fascia libera per coprire «{t}»"}
            nuovo_ = "Due volte a settimana · Chi era?" if MARTEDI.search(t) else None
            piano.append((t, a_, b_, src_, nuovo_, int(y0) if nuovo_ else None))
    filtri, ingressi, n, fatto = [], ["-i", video], 0, []
    cur = "[0:v]"
    for k, (t, a, b, src, nuovo, top) in enumerate(piano):
        h = b - a
        ta, tb = finestra(video, d, a, b)
        filtri.append(f"{cur}split=2[m{k}][s{k}];[s{k}]crop={W}:{h}:0:{src},format=rgba,"
                      f"fade=in:st={ta:.2f}:d={max(0.05, tb - ta):.2f}:alpha=1[p{k}];"
                      f"[m{k}][p{k}]overlay=0:{a}:enable='gte(t,{ta:.2f})'[v{k}]")
        cur = f"[v{k}]"
        voce = {"riga": t, "fascia": [a, b], "da": src, "comparsa_s": [round(ta, 2), round(tb, 2)]}
        if nuovo:   # Chi era?: al posto di «Ogni martedì» il ritmo nuovo, stesso carattere e stessa altezza
            f = ImageFont.truetype(INTER_SB, 40)
            im = Image.new("RGBA", (W, h), (0, 0, 0, 0))
            dr = ImageDraw.Draw(im)
            bb = dr.textbbox((0, 0), nuovo, font=f)
            dr.text(((W - (bb[2] - bb[0])) / 2 - bb[0], (top - a) - bb[1]), nuovo, font=f, fill=CREAM + (255,))
            im.save(f"{tmp}/testo{k}.png")
            n += 1
            ingressi += ["-loop", "1", "-t", f"{d:.2f}", "-i", f"{tmp}/testo{k}.png"]
            filtri.append(f"[{n}:v]format=rgba,fade=in:st={ta:.2f}:d={max(0.05, tb - ta):.2f}:alpha=1[q{k}];"
                          f"{cur}[q{k}]overlay=0:{a}:enable='gte(t,{ta:.2f})'[w{k}]")
            cur = f"[w{k}]"
            voce["scritto"] = nuovo
        fatto.append(voce)
    subprocess.run(["ffmpeg", "-v", "error", "-y"] + ingressi + ["-filter_complex", ";".join(filtri), "-map", cur, "-map", "0:a?",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "copy",
                    "-movflags", "+faststart", "-t", f"{d:.3f}", out], check=True)
    if prova:
        for i, t in enumerate((d - 3.0, d - 1.5, d - 0.4)):
            fotogramma(video, t, f"{tmp}/a{i}.png"); fotogramma(out, t, f"{tmp}/b{i}.png")
        subprocess.run(["ffmpeg", "-v", "error", "-y"] + sum([["-i", f"{tmp}/{x}{i}.png"] for x in "ab" for i in range(3)], []) +
                       ["-filter_complex", "[0][1][2][3][4][5]xstack=inputs=6:layout=0_0|w0_0|w0+w1_0|0_h0|w0_h0|w0+w1_h0,scale=1080:-1",
                        "-frames:v", "1", prova], check=True)
    return {"video": video, "uscita": out, "righe": fatto}


if __name__ == "__main__":
    a = sys.argv[1:]
    print(json.dumps(correggi(a[0], a[1], a[a.index("--prova") + 1] if "--prova" in a else None), ensure_ascii=False, indent=1))
