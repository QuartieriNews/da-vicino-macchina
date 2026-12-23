#!/usr/bin/env python3
"""Chiusura B di «Perché…?» (test di gennaio 2027, claude/revisione-rubriche-2027.md):
rifà solo la coda della voce, da «Ogni posto ha un perché.» in poi, con una richiesta finale sul tema.

    GEMINI_API_KEY=… python3 strumenti/chiusura_nuova.py puntate/ostia-09 \\
        --voce-cta "Tu, al Kursaal, ci sei mai stato? Raccontacelo nei commenti." \\
        --schermo "Ci sei mai stato? Raccontalo nei commenti"

Che cosa fa:
1. salva la versione A (voce.mp3, parole.json, puntata.json) in scartate/chiusura-A/ (solo la prima volta);
2. chiede a Gemini UNA lettura breve: «Ogni posto ha un perché. <voce-cta> <firma>», con la voce della puntata
   (la firma è l'ultima riga di testo.txt, per esempio «Ostia… da vicino.»);
3. monta la coda nuova al posto della vecchia (dal silenzio prima di «Ogni»), con il volume della voce di prima;
4. trascrive solo la coda con Whisper e aggiorna parole.json senza toccare le parole prima della chiusura
   (le correzioni a mano restano); ricostruisce i gruppi delle didascalie come allinea.py;
5. in puntata.json: ancora "cta" sulla prima parola della richiesta, "cta" (testo della pillola), durata,
   "variante_chiusura": "B"; in testo.txt la riga della chiusura nuova;
6. scrive assets/audio/voce-chiusura.json (token usati, per claude/spese-strumenti.md).
Con --da-file <mp3> usa una lettura già fatta invece di chiamare Gemini.
Dopo: costruisci.py, lint, render.
"""
import argparse
import difflib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

import numpy as np

QUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, QUI)
from allinea import norm  # noqa: E402

SR = 48000


def load(f):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()


def rms(x):
    y = x[np.abs(x) > 0.01]
    return float(np.sqrt(np.mean(y ** 2))) if len(y) else 1e-6


def save(x, f):
    t = f + ".f32"
    open(t, "wb").write(x.astype(np.float32).tobytes())
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", t,
                    "-c:a", "libmp3lame", "-b:a", "192k", f], check=True)
    os.remove(t)


def gruppi(W):
    """Stessa regola di allinea.py."""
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
    return frasi


def tempi_coda(mp3, testo, glossario):
    """Tempi delle parole della coda. Se con il glossario Whisper sente solo un pezzo (successo il 23/12 su
    Montesacro n.5: 3 parole su 19), riprova senza glossario e tiene il risultato con più parole sentite."""
    r1 = _tempi_coda(mp3, testo, glossario)
    if len(r1[1].split()) >= 0.8 * len(testo.split()):
        return r1
    print("  Whisper ha sentito poco con il glossario: riprovo senza")
    r2 = _tempi_coda(mp3, testo, "", prompt=False)
    return r2 if len(r2[1].split()) > len(r1[1].split()) else r1


def _tempi_coda(mp3, testo, glossario, prompt=True):
    from faster_whisper import WhisperModel
    m = WhisperModel("small", device="cpu", compute_type="int8", cpu_threads=os.cpu_count() or 2)
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", mp3, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"],
                         capture_output=True, check=True).stdout
    audio = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    segs, _ = m.transcribe(audio, language="it", word_timestamps=True, vad_filter=False, beam_size=5,
                           initial_prompt=(glossario + " " + testo).strip() if prompt else None)
    ww = []
    for s in segs:
        for w in s.words:
            if w.word.strip().startswith("'") and ww:
                ww[-1] = {"w": ww[-1]["w"] + w.word.strip(), "s": ww[-1]["s"], "e": round(w.end, 3)}
            else:
                ww.append({"w": w.word.strip(), "s": round(w.start, 3), "e": round(w.end, 3)})
    st = testo.replace("…", "… ").split()
    a, b = [norm(x) for x in st], [norm(x["w"]) for x in ww]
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
            print("  NON SENTITE nella voce:", " ".join(st[i1:i2]))
        elif tag == "insert":
            print("  IN PIÙ nella voce:", " ".join(x["w"] for x in ww[j1:j2]))
    for i in range(len(res)):
        if res[i] is None:
            prev = next((res[k][1] for k in range(i - 1, -1, -1) if res[k]), 0)
            nxt = next((res[k][0] for k in range(i + 1, len(res)) if res[k]), prev + 0.3)
            res[i] = (prev, min(nxt, prev + 0.3))
    return [{"w": st[i], "s": res[i][0], "e": res[i][1]} for i in range(len(st))], " ".join(x["w"] for x in ww)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("puntata")
    ap.add_argument("--voce-cta", required=True, help="la richiesta finale detta dalla voce")
    ap.add_argument("--schermo", required=True, help="la richiesta finale nella pillola (corta)")
    ap.add_argument("--voce", help="voce Gemini (di solito quella della puntata)")
    ap.add_argument("--da-file", help="mp3 di una lettura già fatta della coda")
    a = ap.parse_args()
    P = os.path.abspath(a.puntata)
    pt = json.load(open(os.path.join(P, "puntata.json"), encoding="utf-8"))
    pj = json.load(open(os.path.join(P, "parole.json"), encoding="utf-8"))
    righe = [r for r in open(os.path.join(P, "testo.txt"), encoding="utf-8").read().strip().split("\n") if r.strip()]
    firma = righe[-1].strip()
    if "da vicino" not in firma:
        sys.exit(f"l'ultima riga di testo.txt non è la firma: {firma!r}")
    i_ch = next((i for i, r in enumerate(righe) if r.startswith("Ogni posto ha un perché")), None)
    if i_ch is None:
        sys.exit("in testo.txt manca la riga «Ogni posto ha un perché…»")
    coda_testo = f"Ogni posto ha un perché. {a.voce_cta.strip()} {firma}"

    # 1) versione A da parte
    bk = os.path.join(P, "scartate", "chiusura-A")
    if not os.path.isdir(bk):
        os.makedirs(bk)
        for f in ("assets/audio/voce.mp3", "parole.json", "puntata.json", "testo.txt"):
            shutil.copy(os.path.join(P, f), os.path.join(bk, os.path.basename(f)))
    voceA = os.path.join(bk, "voce.mp3")
    pjA = json.load(open(os.path.join(bk, "parole.json"), encoding="utf-8"))
    parole = pjA["parole"]
    idx = next(i for i in range(len(parole) - 1, -1, -1)
               if norm(parole[i]["w"]) == "ogni" and i + 2 < len(parole) and norm(parole[i + 1]["w"]) == "posto")

    # 2) lettura della coda
    tmp = tempfile.mkdtemp(prefix="chiusura-")
    if a.da_file:
        coda_mp3, uso = a.da_file, None
    else:
        tp = dict(pt)
        open(os.path.join(tmp, "puntata.json"), "w").write(json.dumps(tp, ensure_ascii=False))
        open(os.path.join(tmp, "testo.txt"), "w").write(coda_testo + "\n")
        voce = a.voce or pt["audio"].get("voce_gemini", "Umbriel")
        r = subprocess.run([sys.executable, os.path.join(QUI, "voce.py"), tmp, voce])
        if r.returncode:
            sys.exit("lettura non riuscita")
        coda_mp3 = os.path.join(tmp, "assets", "audio", "voce.mp3")
        uso = json.load(open(os.path.join(tmp, "assets", "audio", "voce.json")))
        shutil.copy(coda_mp3, os.path.join(P, "scartate", "coda-B.mp3"))

    # 3) montaggio: la voce A fino a poco prima di «Ogni», poi la coda nuova
    xA, xB = load(voceA), load(coda_mp3)
    taglio = parole[idx]["s"] - 0.06
    keep = xA[: int(taglio * SR)]
    ctx = keep[-int(8 * SR):]
    xB = xB * (rms(ctx) / rms(xB))
    xf = int(0.03 * SR)
    r_ = np.linspace(1, 0, xf)
    out = np.concatenate([keep[:-xf], keep[-xf:] * r_ + xB[:xf] * (1 - r_), xB[xf:]])
    save(out, os.path.join(P, pt["audio"]["voce"]))
    inizio_coda = taglio - 0.03

    # 4) tempi della coda e parole.json
    W, sentito = tempi_coda(coda_mp3, coda_testo, pt["audio"].get("glossario_trascrizione", ""))
    print("  Whisper sulla coda:", sentito)
    nuove = [{"w": w["w"], "s": round(w["s"] + inizio_coda, 3), "e": round(w["e"] + inizio_coda, 3)} for w in W]
    tutte = [dict(w) for w in parole[:idx]] + nuove
    dur_voce = len(out) / SR
    pj_out = {"parole": tutte, "frasi": gruppi(tutte), "durata": round(dur_voce + 2.6, 1)}
    json.dump(pj_out, open(os.path.join(P, "parole.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)

    # 5) puntata.json e testo.txt
    prima = norm(a.voce_cta.split()[0])
    pt["ancore"]["cta"] = {"parola": prima, "dopo": "chiusura"}
    pt["cta"] = a.schermo.strip()
    pt["variante_chiusura"] = "B"
    pt["durata"] = round(tutte[-1]["e"] + 1.4, 1)
    json.dump(pt, open(os.path.join(P, "puntata.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    righe[i_ch] = f"Ogni posto ha un perché. {a.voce_cta.strip()}"
    open(os.path.join(P, "testo.txt"), "w", encoding="utf-8").write("\n".join(righe) + "\n")
    if uso:
        json.dump(uso, open(os.path.join(P, "assets", "audio", "voce-chiusura.json"), "w"), indent=1)
    print(json.dumps({"puntata": os.path.basename(P), "durata": pt["durata"], "coda": round(len(xB) / SR, 2),
                      "uso": uso and uso.get("uso")}, ensure_ascii=False))


if __name__ == "__main__":
    main()
