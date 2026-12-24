#!/usr/bin/env python3
"""Misura un reel finito contro i due video di riferimento di Riccardo (23/12): movimento, fermi, volume, voce.

  python3 tools/misura_stile.py <video.mp4> [altri video …]

Solo misure, nessuna modifica. Riferimenti (claude/laboratorio-formati-nuovi.md, sezione 9):
  «Perché…? nuovo» (Sotto, il platano di Montesacro): movimento 9,3, cambi grandi 54%, fermo 1%
  «Chi era? nuovo» (Teatrino, il Colosseo giungla):   movimento 7,8, cambi grandi 50%, fermo 2%
  reel del pacco al 23/12 (14 misurati):              movimento 2,0-4,2, cambi grandi 12-24%, fermo fino al 15%
Obiettivo: movimento almeno 6, cambi grandi almeno 35%, fermo al massimo 5% e mai oltre 1,5 s; volume -14,5 LUFS (±0,5).
«voce_sopra_bassi» è solo un indizio (energia della voce contro quella sotto i 150 Hz mentre si parla): la misura
vera della musica sotto la voce resta quella di mix.py.
"""
import json, re, subprocess, sys
import cv2
import numpy as np

OBIETTIVO = dict(movimento=6.0, cambi=35, fermo=5)


def movimento(f):
    cap = cv2.VideoCapture(f)
    fps = cap.get(cv2.CAP_PROP_FPS) or 30
    step = max(1, int(round(fps / 4)))
    prev, d, i = None, [], 0
    while cap.grab():
        if i % step == 0:
            _, fr = cap.retrieve()
            g = cv2.GaussianBlur(cv2.cvtColor(cv2.resize(fr, (135, 240)), cv2.COLOR_BGR2GRAY), (5, 5), 0)
            if prev is not None:
                d.append(float(np.mean(cv2.absdiff(g, prev))))
            prev = g
        i += 1
    d = np.array(d)
    # il tratto fermo più lungo (in secondi)
    fermo_lungo, run = 0, 0
    for x in d:
        run = run + 1 if x < 0.5 else 0
        fermo_lungo = max(fermo_lungo, run)
    return dict(movimento=round(float(np.median(d)), 2), cambi=round(100 * float((d > 8).mean())),
                fermo=round(100 * float((d < 0.5).mean())), fermo_piu_lungo_s=round(fermo_lungo / 4, 2))


def volume(f):
    e = subprocess.run(["ffmpeg", "-nostats", "-i", f, "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    s = e[e.rfind("Summary:"):]
    return dict(lufs=float(re.search(r"I:\s+(-?[\d.]+)", s).group(1)), picco=float(re.search(r"Peak:\s+(-?[\d.]+)", s).group(1)))


def voce(f):
    from faster_whisper.vad import get_speech_timestamps, VadOptions
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True).stdout
    a = np.frombuffer(raw, dtype=np.float32)
    sp = [(s["start"] / 16000, s["end"] / 16000) for s in get_speech_timestamps(a, VadOptions(min_silence_duration_ms=250, speech_pad_ms=30))]
    N = 1024
    fr = np.fft.rfftfreq(N, 1 / 16000)
    lo, vb = fr < 150, (fr > 300) & (fr < 3000)
    rr = []
    for s, e in sp:
        for k in range(int(s * 16000), int(e * 16000) - N, N):
            P = np.abs(np.fft.rfft(a[k:k + N] * np.hanning(N))) ** 2
            if P[vb].sum() > 1e-6:
                rr.append(10 * np.log10(P[vb].sum() / (P[lo].sum() + 1e-12)))
    return dict(voce_sopra_bassi=round(float(np.median(rr)), 1) if rr else None)


if __name__ == "__main__":
    for f in sys.argv[1:]:
        r = dict(video=f)
        r.update(movimento(f)); r.update(volume(f)); r.update(voce(f))
        note = []
        if r["movimento"] < OBIETTIVO["movimento"]:
            note.append(f"movimento {r['movimento']} sotto {OBIETTIVO['movimento']}: telecamera e burattini più vivi")
        if r["cambi"] < OBIETTIVO["cambi"]:
            note.append(f"cambi grandi {r['cambi']}% sotto {OBIETTIVO['cambi']}%: più passaggi di scena e spostamenti")
        if r["fermo"] > OBIETTIVO["fermo"] or r["fermo_piu_lungo_s"] > 1.5:
            note.append(f"fermo {r['fermo']}% (tratto più lungo {r['fermo_piu_lungo_s']} s): nessun fotogramma fermo oltre 1,5 s")
        if abs(r["lufs"] + 14.5) > 0.5:
            note.append(f"volume {r['lufs']} LUFS: va a -14,5")
        r["esito"] = "ok" if not note else "da migliorare"
        r["note"] = note
        print(json.dumps(r, ensure_ascii=False, indent=1))
