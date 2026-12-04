"""Due effetti da vecchio televisore per «Domenica al campo», sintetizzati (gratuiti).
  calcio-tv-zapping-01     cambio canale: scatto + fruscio di statica (0,32 s)
  calcio-tv-spegnimento-01 spegnimento a tubo catodico: colpo sordo + fischio che scende + coda di statica (1,0 s)
  python3 tv_sfx.py <cartella>
"""
import sys, subprocess, wave
import numpy as np
SR = 44100
rng = np.random.default_rng(7)


def bp(x, lo, hi):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    X[(f < lo) | (f > hi)] = 0
    return np.fft.irfft(X, len(x))


def save(y, out):
    y = y / np.max(np.abs(y)) * 0.89
    tmp = out + '.wav'
    w = wave.open(tmp, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((y * 32767).astype(np.int16).tobytes()); w.close()
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', tmp, '-ac', '2', '-b:a', '192k', out], check=True)
    subprocess.run(['rm', tmp])


def zapping():
    n = int(0.32 * SR); t = np.arange(n) / SR
    st = bp(rng.standard_normal(n), 900, 9000)
    st *= np.clip(t / 0.006, 0, 1) * np.exp(-((t - 0.09) / 0.13) ** 2 * 1.2)
    st *= 1 + 0.35 * np.sign(np.sin(2 * np.pi * 50 * t))          # ronzio di riga a 50 Hz
    click = np.zeros(n); k = int(0.004 * SR)
    click[:k] = np.hanning(2 * k)[k:] * np.sin(2 * np.pi * 1800 * t[:k])
    return st * 0.8 + click * 1.4


def spegnimento():
    n = int(1.0 * SR); t = np.arange(n) / SR
    thump = np.sin(2 * np.pi * (70 + 40 * np.exp(-t / 0.03)) * t) * np.exp(-t / 0.07)
    f = 1500 * np.exp(-t / 0.22) + 160
    whine = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.28) * 0.28
    st = bp(rng.standard_normal(n), 1200, 7000) * np.exp(-t / 0.12) * 0.35
    y = thump * 1.0 + whine + st
    y[-int(0.05 * SR):] *= np.linspace(1, 0, int(0.05 * SR))
    return y


save(zapping(), f'{sys.argv[1]}/calcio-tv-zapping-01.mp3')
save(spegnimento(), f'{sys.argv[1]}/calcio-tv-spegnimento-01.mp3')
