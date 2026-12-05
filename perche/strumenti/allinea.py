#!/usr/bin/env python3
"""Tempi parola per parola della voce → parole.json (serve a didascalie e ancore).

    python3 strumenti/allinea.py puntate/garbatella-01

Legge testo.txt (il copione, esattamente come lo legge la voce) e
assets/audio/voce.mp3, trascrive con Whisper (faster-whisper, modello
"small", italiano) e allinea il copione ai tempi: le didascalie mostrano
il testo del copione, con la punteggiatura giusta, non quello di Whisper.

Richiede:  pip install faster-whisper numpy   ·   ffmpeg nel PATH
"""
import difflib
import json
import os
import re
import subprocess
import sys

import numpy as np


def norm(s):
    return re.sub(r"[^a-zàèéìòù0-9']", "", s.lower())


def trascrivi(voce, glossario):
    from faster_whisper import WhisperModel
    m = WhisperModel("small", device="cpu", compute_type="int8", cpu_threads=os.cpu_count() or 2)
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", voce, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"],
                         capture_output=True, check=True).stdout
    audio = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    segs, _ = m.transcribe(audio, language="it", word_timestamps=True, vad_filter=False, beam_size=5,
                           initial_prompt=glossario or None)
    parole = []
    for s in segs:
        for w in s.words:
            parole.append({"w": w.word.strip(), "s": round(w.start, 3), "e": round(w.end, 3)})
    return parole


def durata_audio(p):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p],
                         capture_output=True, text=True, check=True).stdout
    return float(out.strip())


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    P = os.path.abspath(sys.argv[1])
    pt = json.load(open(os.path.join(P, "puntata.json"), encoding="utf-8"))
    voce = os.path.join(P, pt["audio"]["voce"])
    copione = open(os.path.join(P, "testo.txt"), encoding="utf-8").read().strip()

    ww = []
    for w in trascrivi(voce, pt["audio"].get("glossario_trascrizione", "")):
        if w["w"].startswith("'") and ww:  # "d" + "'aereo" → "d'aereo"
            ww[-1] = {"w": ww[-1]["w"] + w["w"], "s": ww[-1]["s"], "e": w["e"]}
        else:
            ww.append(dict(w))

    st = copione.replace("…", "… ").split()
    a = [norm(x) for x in st]
    b = [norm(x["w"]) for x in ww]
    res = [None] * len(st)
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if tag == "equal":
            for k in range(i2 - i1):
                res[i1 + k] = (ww[j1 + k]["s"], ww[j1 + k]["e"])
        elif tag == "replace":
            s0, e0, n = ww[j1]["s"], ww[j2 - 1]["e"], i2 - i1
            for k in range(n):
                res[i1 + k] = (s0 + (e0 - s0) * k / n, s0 + (e0 - s0) * (k + 1) / n)
            print("  sostituite:", " ".join(st[i1:i2]), "←", " ".join(x["w"] for x in ww[j1:j2]))
        elif tag == "delete":
            print("  non sentite nella voce:", " ".join(st[i1:i2]))
        elif tag == "insert":
            print("  in più nella voce:", " ".join(x["w"] for x in ww[j1:j2]))
    for i in range(len(res)):
        if res[i] is None:
            prev = next((res[k][1] for k in range(i - 1, -1, -1) if res[k]), 0)
            nxt = next((res[k][0] for k in range(i + 1, len(res)) if res[k]), prev + 0.3)
            res[i] = (prev, min(nxt, prev + 0.3))
    W = [{"w": st[i], "s": round(res[i][0], 3), "e": round(res[i][1], 3)} for i in range(len(st))]

    # gruppi di didascalia: si chiude a fine frase, a una virgola/puntini dopo 3+ parole, o oltre 34 caratteri
    frasi, cur = [], []
    for i, w in enumerate(W):
        cur.append(w)
        txt = " ".join(x["w"] for x in cur)
        nxt = W[i + 1]["w"] if i + 1 < len(W) else ""
        nxt_chiude = nxt[-1:] in (".", "?", "!") if nxt else False
        fine = (w["w"][-1] in ".?!" or (w["w"].endswith(("…", ",", ":")) and len(cur) >= 3)
                or (len(txt) > 34 and not (nxt_chiude and len(txt) + len(nxt) <= 50)))
        if fine or i == len(W) - 1:
            frasi.append({"s": cur[0]["s"], "e": cur[-1]["e"], "parole": cur})
            cur = []
    for i in range(len(frasi) - 1):
        if frasi[i + 1]["s"] - frasi[i]["e"] < 0.6:
            frasi[i]["e"] = round(frasi[i + 1]["s"] - 0.06, 3)

    durata = round(durata_audio(voce) + 2.6, 1)  # coda per la chiusura
    out = {"parole": W, "frasi": frasi, "durata": durata}
    json.dump(out, open(os.path.join(P, "parole.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    for f in frasi:
        print(f"  {f['s']:5.1f}–{f['e']:5.1f}  " + " ".join(x["w"] for x in f["parole"]))
    print(f"parole.json scritto: {len(W)} parole, {len(frasi)} gruppi, durata suggerita {durata} s")


if __name__ == "__main__":
    main()
