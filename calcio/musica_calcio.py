"""Le due sigle d'epoca montate sul battito, per i due video del calcio di quartiere.

  stadium · «Stadium» di Oscar Prudente (sigla di Domenica Sprint), file dato da Riccardo: parte 8 battiti prima
            dell'attacco pieno (23,428 s), così l'attacco cade sulla prima locandina; sfuma in coda.
  pancho  · «Pancho», sigla di 90° minuto (16,9 s), file dato da Riccardo: inizio, giro centrale di 16 battiti
            (0,90-10,72 s) ripetuto k volte, chiusa originale (10,72-16,30 s) sul cartello finale.
Volume a -14 LUFS, picco -1,5 dB.
I file stanno solo nel repository privato QuartieriNews/da-vicino-materiali (cartella musica, catalogo-calcio.csv):
questo repository è pubblico e non contiene musica.
"""
import os, subprocess, wave
import numpy as np

import config

STADIUM = dict(file=os.path.join(config.MUSICA, 'calcio-sigla-domenica-sprint-stadium.mp3'), periodo=0.4587, attacco=23.428)
PANCHO = dict(file=os.path.join(config.MUSICA, 'calcio-sigla-90-minuto-pancho.mp3'), periodo=0.6135, fase=0.285, g0=0.90, g1=10.72, fine=16.30)
for _m in (STADIUM, PANCHO):
    if not os.path.exists(_m['file']):
        raise SystemExit(f"Manca {_m['file']}: clonare QuartieriNews/da-vicino-materiali e impostare QN_MATERIALI")


def stadium(durata, out, sfuma=2.2):
    s = STADIUM['attacco'] - 8 * STADIUM['periodo']
    fx = (f"[0:a]atrim=start={s:.3f}:duration={durata:.3f},asetpts=PTS-STARTPTS,"
          f"afade=t=in:d=0.04,afade=t=out:st={durata - sfuma:.3f}:d={sfuma},loudnorm=I=-14:TP=-1.5:LRA=11,aresample=44100[m]")
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', STADIUM['file'], '-filter_complex', fx, '-map', '[m]',
                    '-c:a', 'pcm_s16le', out], check=True)


def pancho(giri, out):
    g0, g1, fine = PANCHO['g0'], PANCHO['g1'], PANCHO['fine']
    raw = out + '.src.wav'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', PANCHO['file'], '-ac', '2', '-ar', '44100', '-c:a', 'pcm_s16le', raw], check=True)
    w = wave.open(raw); sr = w.getframerate()
    x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).reshape(-1, 2).astype(np.float32); w.close()
    X = int(0.06 * sr); pre = X / sr
    seg = lambda a, b: x[int(a * sr):int(b * sr)]
    pezzi = [seg(0, g1)] + [seg(g0 - pre, g1)] * giri + [seg(g1 - pre, fine)]
    y = pezzi[0].copy()
    for pz in pezzi[1:]:
        f = np.linspace(0, 1, X)[:, None]
        y[-X:] = y[-X:] * (1 - f) + pz[:X] * f
        y = np.concatenate([y, pz[X:]])
    n = int(0.6 * sr); y[-n:] *= np.linspace(1, 0, n)[:, None]
    tmp = out + '.tmp.wav'
    w = wave.open(tmp, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr)
    w.writeframes(np.clip(y, -32768, 32767).astype(np.int16).tobytes()); w.close()
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', tmp, '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11,aresample=44100',
                    '-c:a', 'pcm_s16le', out], check=True)
    os.remove(tmp); os.remove(raw)
    return g1 + giri * (g1 - g0) + (fine - g1)
