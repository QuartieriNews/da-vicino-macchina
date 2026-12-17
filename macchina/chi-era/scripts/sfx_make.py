#!/usr/bin/env python3
"""Effetti sonori di «Chi era?» (versione 2).

Letti sonori sintetici (vento di bufera, fuoco) fatti di rumore filtrato, e riverbero a convoluzione
per allungare i colpi brevi generati con ElevenLabs (campane, portone).

  python3 sfx_make.py            ->  data/sfx/<nome>.wav (48 kHz, stereo, float)
"""
import subprocess

import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, fftconvolve, lfilter, sosfilt

SR = 48000
D = "/home/claude/davicino/data/sfx"


def load(path):
    a = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(a, np.float32).reshape(-1, 2).astype(np.float64)


def save(name, x, peak_db=-3.0):
    x = x / (np.abs(x).max() + 1e-12) * 10 ** (peak_db / 20)
    wavfile.write(f"{D}/{name}.wav", SR, x.astype(np.float32))
    print(f"{name}: {len(x) / SR:.2f} s")


def band(x, lo=None, hi=None, order=2):
    if lo and hi:
        sos = butter(order, [lo, hi], "band", fs=SR, output="sos")
    elif lo:
        sos = butter(order, lo, "high", fs=SR, output="sos")
    else:
        sos = butter(order, hi, "low", fs=SR, output="sos")
    return sosfilt(sos, x, axis=0)


def control(n, rate, rng, lo=0.0, hi=1.0, rough=0.0):
    """Curva lenta casuale tra lo e hi (punti a 'rate' Hz, raccordati con il coseno)."""
    k = int(n / SR * rate) + 3
    pts = rng.uniform(lo, hi, k)
    pos = np.arange(n) / SR * rate
    i = np.floor(pos).astype(int)
    f = pos - i
    f = (1 - np.cos(np.pi * f)) / 2
    c = pts[i] * (1 - f) + pts[i + 1] * f
    if rough:
        c += rough * band(rng.standard_normal(n), hi=6) * 8
    return c


def fades(x, fin, fout):
    n = len(x)
    e = np.ones(n)
    a, b = int(fin * SR), int(fout * SR)
    if a:
        e[:a] = np.sin(np.linspace(0, np.pi / 2, a)) ** 2
    if b:
        e[n - b:] = np.cos(np.linspace(0, np.pi / 2, b)) ** 2
    return x * e[:, None]


def resonator(x, freq, q):
    """Passabanda risonante con frequenza che varia nel tempo (blocchi da 256 campioni)."""
    y = np.zeros_like(x)
    zi = np.zeros(2)
    for s in range(0, len(x), 256):
        f = freq[s]
        w0 = 2 * np.pi * f / SR
        al = np.sin(w0) / (2 * q)
        b = np.array([al, 0, -al]) / (1 + al)
        a = np.array([1, -2 * np.cos(w0) / (1 + al), (1 - al) / (1 + al)])
        y[s:s + 256], zi = lfilter(b, a, x[s:s + 256], zi=zi)
    return y


# ------------------------------------------------------------------ vento di bufera
def blizzard(dur=14.0, seed=3):
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    gust = control(n, 0.35, rng, 0.25, 1.0)                     # raffiche lente, uguali nei due canali
    gust = np.clip(gust + 0.18 * control(n, 1.3, rng, -1, 1), 0.05, 1.1)
    out = np.zeros((n, 2))
    for ch in range(2):
        w = rng.standard_normal(n)
        brown = lfilter([1.0], [1.0, -0.997], w)
        rumble = band(brown, hi=220) * (0.35 + 0.65 * gust)
        rumble /= np.abs(rumble).max() + 1e-12
        body = band(rng.standard_normal(n), 250, 1400) * (0.15 + 0.85 * gust ** 1.6)
        body /= np.abs(body).max() + 1e-12
        f1 = 380 + 520 * gust + 40 * np.sin(2 * np.pi * 0.11 * np.arange(n) / SR + ch)
        f2 = 900 + 700 * gust + 60 * np.sin(2 * np.pi * 0.07 * np.arange(n) / SR + 2 * ch)
        wh = resonator(rng.standard_normal(n), f1, 14) + 0.6 * resonator(rng.standard_normal(n), f2, 18)
        wh = wh / (np.abs(wh).max() + 1e-12) * np.clip(gust - 0.35, 0, None) ** 1.5 * 1.6
        hiss = band(rng.standard_normal(n), 4500, 11000) * (0.3 + 0.7 * gust)
        hiss /= np.abs(hiss).max() + 1e-12
        out[:, ch] = 0.55 * rumble + 0.75 * body + 0.5 * wh + 0.06 * hiss
    # le raffiche brevi di ElevenLabs sopra il letto, dove il vento sale
    for name, at, g in (("wind_2", 2.4, 0.55), ("wind_3", 6.6, 0.45), ("wind_1", 10.2, 0.5)):
        s = load(f"{D}/dl/{name}.mp3")
        s = s / (np.abs(s).max() + 1e-12)
        i = int(at * SR)
        out[i:i + len(s)] += g * s[:n - i]
    return fades(out, 1.6, 2.4)


# ------------------------------------------------------------------ fuoco
def fire(dur=7.0, seed=8):
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    out = np.zeros((n, 2))
    lick = control(n, 1.6, rng, 0.35, 1.0)
    for ch in range(2):
        brown = lfilter([1.0], [1.0, -0.996], rng.standard_normal(n))
        roar = band(brown, 40, 260) * lick
        roar /= np.abs(roar).max() + 1e-12
        flutter = np.clip(control(n, 18, rng, 0.0, 1.0), 0, 1) ** 2
        hiss = band(rng.standard_normal(n), 1800, 7000) * (0.2 + 0.8 * flutter)
        hiss /= np.abs(hiss).max() + 1e-12
        cr = np.zeros(n)
        t = 0.0
        while True:
            t += rng.exponential(1 / 16)                          # circa 16 scoppiettii al secondo
            i = int(t * SR)
            if i >= n - 2000:
                break
            big = rng.random() < 0.12
            L = int(rng.uniform(0.002, 0.012 if not big else 0.03) * SR)
            burst = rng.standard_normal(L) * np.exp(-np.arange(L) / (L / 4))
            lo, hi = (500, 2500) if big else (1500, 6500)
            burst = band(burst, lo, hi)
            amp = 10 ** rng.uniform(-1.6, 0) * (1.6 if big else 1.0)
            cr[i:i + L] += amp * burst
        cr /= np.abs(cr).max() + 1e-12
        out[:, ch] = 0.7 * roar + 0.18 * hiss + 0.55 * cr
    s = load(f"{D}/dl/sack_4.mp3")                               # il tumulto della città, un accento all'inizio
    s = s / (np.abs(s).max() + 1e-12)
    out[int(0.3 * SR):int(0.3 * SR) + len(s)] += 0.45 * s[:n - int(0.3 * SR)]
    return fades(out, 0.5, 1.8)


# ------------------------------------------------------------------ riverbero (risposta all'impulso sintetica)
def impulse(rt60, seed, dur=None, bright=3500, dark=1400):
    rng = np.random.default_rng(seed)
    dur = dur or rt60 * 1.1
    n = int(dur * SR)
    t = np.arange(n) / SR
    env = np.exp(-6.91 * t / rt60)
    noise = rng.standard_normal((n, 2))
    early = band(noise, hi=bright) * np.exp(-t / 0.25)[:, None]
    late = band(noise, hi=dark) * (1 - np.exp(-t / 0.25))[:, None]
    ir = (early + late) * env[:, None]
    ir[: int(0.018 * SR)] = 0                                       # piccolo ritardo iniziale
    return ir / np.sqrt((ir ** 2).sum(axis=0, keepdims=True))


def reverb(dry, ir, wet=0.55, tail=0.0):
    x = np.vstack([dry, np.zeros((int(tail * SR), 2))])
    y = np.stack([fftconvolve(x[:, c], ir[:, c])[: len(x)] for c in range(2)], axis=1)
    y *= np.abs(x).max() / (np.abs(y).max() + 1e-12)
    return (1 - wet) * x + wet * y


def bells():
    """Due rintocchi, in una grande chiesa: il colpo breve si allunga con il riverbero."""
    a = load(f"{D}/dl/bells_4.mp3")
    b = load(f"{D}/dl/bells_1.mp3")
    n = int(1.5 * SR)
    x = np.zeros((n + len(b), 2))
    x[: len(a)] += a / np.abs(a).max()
    x[n:n + len(b)] += 0.8 * b / np.abs(b).max()
    return fades(reverb(x, impulse(4.2, 21), wet=0.6, tail=3.8), 0.0, 1.2)


def gate():
    """Il portone che si chiude, in un androne di pietra."""
    a = load(f"{D}/dl/gate_2.mp3")
    return fades(reverb(a / np.abs(a).max(), impulse(2.2, 5, bright=2500, dark=900), wet=0.45, tail=2.0), 0.0, 0.6)


if __name__ == "__main__":
    save("blizzard", blizzard())
    save("fire", fire())
    save("bells_toll", bells())
    save("gate_reverb", gate())
