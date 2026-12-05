#!/usr/bin/env python3
"""Genera la libreria di effetti sonori della rubrica "Perché…?" (kit/sfx).

Si lancia una volta sola: i file restano nel kit e ogni puntata li richiama
per nome da puntata.json. Scrive anche kit/sfx/suoni.json con il picco
originale di ogni file, che costruisci.py usa per tenere i livelli identici
a quelli della puntata n.1.

    python3 strumenti/suoni.py
"""
import json
import os
import wave

import numpy as np

SR = 48000
QUI = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(QUI, "..", "kit", "sfx")


def env_lp(x, k):
    y = np.zeros_like(x)
    acc = 0.0
    for i in range(len(x)):
        acc += k * (x[i] - acc)
        y[i] = acc
    return y


def colpo(rng):  # timbro che sbatte sul foglio
    n = int(0.45 * SR)
    t = np.arange(n) / SR
    body = np.sin(2 * np.pi * (62 + 40 * np.exp(-t * 18)) * t) * np.exp(-t / 0.12)
    click = env_lp(rng.normal(0, 1, n), 0.25) * np.exp(-t / 0.018)
    paper = env_lp(rng.normal(0, 1, n), 0.6) * np.exp(-t / 0.05) * 0.25
    return 0.9 * body + 0.5 * click + paper


def whoosh(rng, dur=0.5):  # passaggio di scena
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = rng.normal(0, 1, n)
    k = 0.04 + 0.25 * np.sin(np.pi * t / dur) ** 2
    y = np.zeros(n)
    acc = 0.0
    for i in range(n):
        acc += k[i] * (x[i] - acc)
        y[i] = acc
    return y * np.sin(np.pi * t / dur) ** 1.5 * 1.6


def pop(rng, f):  # etichetta o numero che atterra
    n = int(0.09 * SR)
    t = np.arange(n) / SR
    return np.sin(2 * np.pi * (f + 500 * np.exp(-t * 60)) * t) * np.exp(-t / 0.025) + 0.3 * rng.normal(0, 1, n) * np.exp(-t / 0.004)


def clop(rng, f):
    n = int(0.07 * SR)
    t = np.arange(n) / SR
    return np.sin(2 * np.pi * f * t) * np.exp(-t / 0.018) + 0.4 * env_lp(rng.normal(0, 1, n), 0.5) * np.exp(-t / 0.006)


def zoccoli(rng, dur=8.0):  # cavalli al passo (si taglia con data-duration)
    out = np.zeros(int(dur * SR))
    pat = [0, 0.11, 0.36, 0.47]
    fs = [1150, 980, 1080, 920]
    tt = 0
    while tt < dur - 0.1:
        for o, f in zip(pat, fs):
            i = int((tt + o) * SR)
            c = clop(rng, f) * 0.55
            if i + len(c) < len(out):
                out[i:i + len(c)] += c
        tt += 0.72
    ramp = np.minimum(1, np.arange(len(out)) / (0.4 * SR))
    return out * ramp


def proiettore(rng, dur=12.0):  # cinepresa d'epoca
    out = np.zeros(int(dur * SR))
    step = 1 / 18
    for k in range(int(dur / step)):
        i = int(k * step * SR)
        n = int(0.012 * SR)
        c = rng.normal(0, 1, n) * np.exp(-np.arange(n) / SR / 0.003) * (0.6 + 0.4 * (k % 2))
        if i + n < len(out):
            out[i:i + n] += c
    hum = 0.08 * np.sin(2 * np.pi * 55 * np.arange(len(out)) / SR)
    out = env_lp(out, 0.3) * 0.9 + hum
    ramp = np.minimum(1, np.arange(len(out)) / (0.5 * SR))
    return out * ramp


def scrivi(nome, sig, picchi):
    picco = float(np.abs(sig).max())
    pcm = (sig / picco * 0.9 * 32767).astype(np.int16)
    with wave.open(os.path.join(OUT, nome + ".wav"), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    picchi[nome] = round(picco / 0.9, 6)  # fattore per tornare al livello grezzo


def main():
    os.makedirs(OUT, exist_ok=True)
    rng = np.random.default_rng(3)
    picchi = {}
    scrivi("colpo", colpo(rng), picchi)
    for nome in ("whoosh-a", "whoosh-b", "whoosh-c"):
        scrivi(nome, whoosh(rng, 0.5), picchi)
    scrivi("whoosh-corto", whoosh(rng, 0.4), picchi)
    scrivi("whoosh-breve", whoosh(rng, 0.35), picchi)
    for f in (700, 720, 760, 780, 800, 820, 860, 880, 940, 980):
        scrivi(f"pop-{f}", pop(rng, f), picchi)
    scrivi("zoccoli", zoccoli(rng), picchi)
    scrivi("proiettore", proiettore(rng), picchi)
    with open(os.path.join(OUT, "suoni.json"), "w") as f:
        json.dump(picchi, f, indent=1)
    print("effetti scritti:", ", ".join(sorted(picchi)))


if __name__ == "__main__":
    main()
