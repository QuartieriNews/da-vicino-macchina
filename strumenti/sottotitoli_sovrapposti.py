#!/usr/bin/env python3
"""Sottotitoli sovrapposti all'inizio di un reel già montato (formato 2027: sottotitoli dalla prima parola parlata).

  python3 strumenti/sottotitoli_sovrapposti.py <video> "<testo detto>" <fino al secondo> <uscita.mp4> [--top 1305]

Per i reel vecchi senza scheda che hanno i sottotitoli solo dopo l'apertura. Il testo è quello che la voce dice
tra 0 e <fino al secondo> (dal copione); i tempi delle parole vengono da faster-whisper (gratis), allineati al testo
come in davicino/align_words.py. Righe da 30 caratteri al massimo, due alla volta, ognuna nel suo riquadro scuro;
le parole già dette in bianco, le altre in grigio (come i sottotitoli dei Chi era? del motore vecchio). Audio copiato.
"""
import difflib, os, re, subprocess, sys, tempfile, unicodedata
import numpy as np
from PIL import Image, ImageDraw, ImageFont

argv = sys.argv[1:]
TOP = 1305
if "--top" in argv:
    k = argv.index("--top")
    TOP = int(argv[k + 1])
    del argv[k:k + 2]
video, testo, fine, out = argv[0], argv[1], float(argv[2]), argv[3]
FONT = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
BIANCO, GRIGIO, FONDO = (255, 255, 255, 255), (196, 190, 210, 255), (30, 27, 40, 214)
FS, PAD_X, ALT, GAP = 46, 24, 68, 10


def norm(t):
    t = unicodedata.normalize("NFD", t.lower())
    t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    return re.sub(r"[^\w]", "", t)


def tempi(parole):
    from faster_whisper import WhisperModel
    raw = subprocess.run(["ffmpeg", "-v", "error", "-t", str(fine + 1.0), "-i", video, "-f", "f32le", "-ac", "1",
                          "-ar", "16000", "-"], capture_output=True, check=True).stdout
    m = WhisperModel("small", device="cpu", compute_type="int8")
    segs, _ = m.transcribe(np.frombuffer(raw, dtype=np.float32), language="it", beam_size=5, word_timestamps=True,
                           condition_on_previous_text=False)
    ww = [(w.word.strip(), w.start, w.end) for s in segs for w in s.words]
    print("whisper:", " ".join(w[0] for w in ww))
    a, b = [norm(t) for t in parole], [norm(w[0]) for w in ww]
    tt = [None] * len(parole)
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op == "equal" or (op == "replace" and i2 - i1 == j2 - j1):
            for k in range(i2 - i1):
                tt[i1 + k] = (ww[j1 + k][1], ww[j1 + k][2])
        elif op == "replace":
            t0, t1 = ww[j1][1], ww[j2 - 1][2]
            ln = [max(len(a[i]), 1) for i in range(i1, i2)]
            acc = t0
            for k, L in enumerate(ln):
                d = (t1 - t0) * L / sum(ln)
                tt[i1 + k] = (acc, acc + d)
                acc += d
    for i in range(len(tt)):   # parole non sentite: tra la precedente e la successiva
        if tt[i] is None:
            p = tt[i - 1][1] if i and tt[i - 1] else 0.0
            n = next((x[0] for x in tt[i + 1:] if x), p + 0.4)
            tt[i] = (p, max(p + 0.1, min(n, p + 0.4)))
    return tt


def righe_da(parole):
    righe, cur = [], []
    for i, p in enumerate(parole):
        if cur and len(" ".join(parole[j] for j in cur + [i])) > 30:
            righe.append(cur); cur = []
        cur.append(i)
        if re.search(r"[.?!:;]$", p):
            righe.append(cur); cur = []
            righe.append(None)
    if cur:
        righe.append(cur)
    gruppi, g = [], []
    for r in righe:
        if r is None:
            if g:
                gruppi.append(g); g = []
            continue
        g.append(r)
        if len(g) == 2:
            gruppi.append(g); g = []
    if g:
        gruppi.append(g)
    return gruppi


def disegna(parole, gruppo, k, path):
    f = ImageFont.truetype(FONT, FS)
    img = Image.new("RGBA", (1080, 2 * ALT + GAP + 10), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    for n, riga in enumerate(gruppo):
        testo_r = " ".join(parole[i] for i in riga)
        w = d.textlength(testo_r, font=f)
        x0 = (1080 - w) / 2
        y0 = n * (ALT + GAP)
        d.rounded_rectangle([x0 - PAD_X, y0, x0 + w + PAD_X, y0 + ALT], radius=14, fill=FONDO)
        x = x0
        for i in riga:
            d.text((x, y0 + (ALT - FS) / 2 - 4), parole[i], font=f, fill=BIANCO if i <= k else GRIGIO)
            x += d.textlength(parole[i] + " ", font=f)
    img.save(path)


def main():
    parole = testo.split()
    tt = tempi(parole)
    gruppi = righe_da(parole)
    tmp = tempfile.mkdtemp(prefix="sottotitoli-")
    pezzi = []   # (png, da, a)
    prima = 0.0
    for gi, g in enumerate(gruppi):
        idx = [i for r in g for i in r]
        fine_g = tt[idx[-1]][1] + 0.3
        if gi + 1 < len(gruppi):
            fine_g = min(fine_g, tt[gruppi[gi + 1][0][0]][0] - 0.05)
        fine_g = min(max(fine_g, tt[idx[-1]][1]), fine)
        for n, i in enumerate(idx):
            da = max(0.0, tt[i][0] - 0.05) if n else max(0.0, tt[i][0] - 0.08)
            a = tt[idx[n + 1]][0] - 0.05 if n + 1 < len(idx) else fine_g
            da = max(da, prima)
            if a <= da:
                continue
            prima = a
            p = f"{tmp}/g{gi}-{n}.png"
            disegna(parole, g, i, p)
            pezzi.append((p, da, a))
    ins, fil, prev = [], [], "0:v"
    for j, (p, da, a) in enumerate(pezzi):
        ins += ["-i", p]
        fil.append(f"[{prev}][{j + 1}:v]overlay=0:{TOP}:enable='gte(t,{da:.3f})*lt(t,{a:.3f})'[v{j}]")
        prev = f"v{j}"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", video] + ins +
                   ["-filter_complex", ";".join(fil), "-map", f"[{prev}]", "-map", "0:a", "-c:v", "libx264", "-crf", "18",
                    "-preset", "veryfast", "-pix_fmt", "yuv420p", "-c:a", "copy", out], check=True)
    for p, da, a in pezzi:
        print(f"{da:6.2f}-{a:6.2f} {os.path.basename(p)}")


main()
