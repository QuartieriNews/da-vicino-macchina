#!/usr/bin/env python3
"""Porta la voce nella durata della rubrica senza rigenerarla (gratis): accorcia le pause troppo lunghe e, se serve, ne
aggiunge di naturali tra le frasi.

  python3 fit_voice.py <slug> [voce minima, s] [voce massima, s]      (default 51.8 e 66.6: reel di 55-70 s con 0,3 s di attacco e 3 s di coda)

1. ogni pausa tra due parole più lunga di 0,75 s scende a 0,6 s (le linee guida chiedono «nessuna pausa lunga»);
2. se la voce è ancora corta, aggiunge fino a 0,45 s dopo le parole che chiudono una frase (. ? ! :);
3. se è ancora lunga, accorcia a 0,4 s le pause tra le frasi.
Lavora su voice_raw.wav e words_raw.json (copiati la prima volta) e riscrive voice.wav e words.json con i tempi spostati.
"""
import json, os, re, shutil, subprocess, sys
import numpy as np

ROOT = "/home/claude/davicino"
SR = 24000


def main(slug, vmin=51.8, vmax=66.6):
    d = f"{ROOT}/work/{slug}"
    if not os.path.exists(f"{d}/voice_raw.wav"):
        shutil.copy(f"{d}/voice.wav", f"{d}/voice_raw.wav")
        shutil.copy(f"{d}/words.json", f"{d}/words_raw.json")
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", f"{d}/voice_raw.wav", "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"], capture_output=True, check=True).stdout
    a = np.frombuffer(raw, np.int16)
    full = json.load(open(f"{d}/words_raw.json"))
    W = full["words"]
    dur0 = W[-1]["end"]          # conta fin dove finisce l'ultima parola: il reel dura 0,3 s + questo + 3 s di coda
    # pause tra parole: (indice della parola prima, inizio, fine)
    gaps = [(i, W[i]["end"], W[i + 1]["start"]) for i in range(len(W) - 1)]
    ends = {i for i in range(len(W) - 1) if re.search(r"[.?!:][»”\"]?$", W[i]["text"])}
    change = {}   # indice -> nuova durata della pausa
    for i, s, e in gaps:
        if e - s > 0.75:
            change[i] = 0.6
    dur = dur0 - sum((e - s) - change[i] for i, s, e in gaps if i in change)
    if dur < vmin:
        extra = min(float(os.environ.get("PAD_MAX", "0.45")), (vmin - dur) / max(1, len(ends)))
        for i, s, e in gaps:
            if i in ends:
                change[i] = change.get(i, e - s) + extra
        dur = dur0 + sum(change[i] - (e - s) for i, s, e in gaps if i in change)
    if dur < vmin:               # ancora corta: piccole pause anche dopo le virgole (al massimo 0,3 s ciascuna)
        commas = [i for i in range(len(W) - 1) if re.search(r"[,;][»”\"]?$", W[i]["text"]) and i not in ends]
        extra = min(0.3, (vmin - dur) / max(1, len(commas)))
        for i, s, e in gaps:
            if i in commas:
                change[i] = change.get(i, e - s) + extra
        dur = dur0 + sum(change[i] - (e - s) for i, s, e in gaps if i in change)
    if dur > vmax:
        for i, s, e in gaps:
            if i in ends and change.get(i, e - s) > 0.4:
                change[i] = 0.4
        dur = dur0 + sum(change[i] - (e - s) for i, s, e in gaps if i in change)
    if not change:
        shutil.copy(f"{d}/voice_raw.wav", f"{d}/voice.wav")
        shutil.copy(f"{d}/words_raw.json", f"{d}/words.json")
        print(slug, f"{dur0:.1f} s: niente da cambiare")
        return
    # ricostruisce l'audio: ogni pausa cambiata è tagliata (o allungata) nel mezzo, con un silenzio della durata nuova
    pieces, prev, shift, out = [], 0, 0.0, []
    for i, w in enumerate(W):
        w = dict(w)
        w["start"] += shift
        w["end"] += shift
        out.append(w)
        if i in change:
            s, e = W[i]["end"], W[i + 1]["start"]
            old = e - s
            new = change[i]
            keep = min(old, new) / 2                     # mezzo silenzio vero da ogni lato
            k0, k1 = int((s + keep) * SR), int((e - keep) * SR)
            pieces.append(a[prev:k0])
            pieces.append(np.zeros(max(0, int((new - 2 * keep) * SR)), np.int16))
            prev = k1
            shift += new - old
    pieces.append(a[prev:])
    b = np.concatenate(pieces)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", str(SR), "-ac", "1", "-i", "-", f"{d}/voice.wav"], input=b.tobytes(), check=True)
    full["words"] = out
    json.dump(full, open(f"{d}/words.json", "w"), ensure_ascii=False, indent=0)
    longs = sum(1 for i, s, e in gaps if e - s > 0.75)
    print(slug, f"{dur0:.1f} -> {out[-1]['end']:.1f} s di parlato ({longs} pause lunghe accorciate, {len(change)} pause cambiate); reel circa {out[-1]['end'] + 3.3:.1f} s")


if __name__ == "__main__":
    main(sys.argv[1], *(float(x) for x in sys.argv[2:4]))
