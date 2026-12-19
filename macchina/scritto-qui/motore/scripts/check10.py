"""Final 10-point check of a rendered reel, before it goes into the gallery (guidelines «da vicino», 12 Nov).
  python3 -I check10.py <ep> [ep ...]
Measures what a script can measure on the finished master (length, tail, voice complete, images, credits, notes)
and makes a contact sheet; the points that need eyes (facts, images matching the words) are listed as «a vista»."""
import difflib
import json
import os
import re
import subprocess
import sys

import numpy as np

sys.path.insert(0, "/home/claude/scritto-qui/scripts")
sys.path.insert(0, "/home/claude/scritto-qui/web")
import episodes  # noqa: E402
from render import Episode, norm  # noqa: E402

R = "/home/claude/scritto-qui"
_model = []


def words_of(path):
    from faster_whisper import WhisperModel
    if not _model:
        _model.append(WhisperModel("small", device="cpu", compute_type="int8"))
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vn", "-ac", "1", "-ar", "16000", "-f", "s16le", "-"],
                         capture_output=True).stdout
    x = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    segs, _ = _model[0].transcribe(x, language="it", word_timestamps=True, condition_on_previous_text=False)
    return [(w.start, w.end, norm(w.word)) for s in segs for w in s.words if norm(w.word)]


def check(k):
    e = episodes.EP[k]
    slug = e["slug"]
    mp4 = f"{R}/out/{slug}-motion.mp4"
    out = []
    if not os.path.exists(mp4):
        return [("0", False, "master mancante")]
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", mp4],
                               capture_output=True, text=True).stdout)
    ep = Episode(e, light=True)
    # 1 opening
    first = " ".join(t for t, (s, _) in zip(ep.toks, ep.times) if s < 2.0)
    out.append(("1 apertura", True, f"in 2 s: «{first}» · a schermo: {e['place']} / {e['sub']}"))
    # 2, 3 sources (by hand), recorded in the books document
    import build  # noqa: E402
    out.append(("2 legame annotato", k in build.LEGAME, build.LEGAME.get(k, "vedi claude/scritto-qui-libri-pagine.md")[:90]))
    out.append(("3 fatti = fonte", None, "a vista (dossier e fonti lette)"))
    # 4 every image has its file page read: author and licence recorded
    ch = json.load(open(f"{R}/dl/chosen.json"))
    miss = [key for key, _, _ in e["shots"] if not key.startswith("g_") and not (ch.get(key, {}).get("lic") or ch.get(key, {}).get("license"))]
    out.append(("4 schede immagini", not miss, "tutte con autore e licenza" if not miss else f"senza licenza: {miss}"))
    # 5 no image over 8 s
    longest = max(b - a for _, a, b in ep.spans)
    out.append(("5 immagini <= 8 s", longest <= 8.05, f"la più lunga {longest:.1f} s, {len(ep.spans)} immagini"))
    # 6 voice complete, question audible, tail <= 3 s
    heard = words_of(mp4)
    exp = [norm(t) for t in ep.toks]
    got = [w for _, _, w in heard]
    ratio = difflib.SequenceMatcher(None, exp, got).ratio()
    it = max(i for i, t in enumerate(exp) if t in ("tu", "tu,")) if any(t in ("tu", "tu,") for t in exp) else len(exp) - 8
    qexp = "".join(exp[max(0, it - 1):])        # the question as spoken (the card may add a place)
    qgot = "".join(got[-12:])
    m = difflib.SequenceMatcher(None, qexp, qgot)
    qok = sum(b.size for b in m.get_matching_blocks()) >= 0.75 * len(qexp)   # spelling of names may differ
    tail = dur - heard[-1][1] if heard else 99
    gaps = [b[0] - a[1] for a, b in zip(heard, heard[1:])]
    out.append(("6 voce intera", ratio > 0.8 and qok and tail <= 3.0,
                f"parole riconosciute {ratio:.0%}, domanda {'sì' if qok else 'NO'}, coda {tail:.1f} s, pausa max {max(gaps):.1f} s"))
    # 7 no video clips in this rubric
    out.append(("7 spezzoni video", True, "nessuno"))
    # 8 caption with sources and credits
    cap = next((r["caption"] for r in build.REELS[build.AUTO[k][0]] if r["n"] == build.AUTO[k][1]), "")
    out.append(("8 didascalia", "Immagini:" in cap and "CC" in cap or "pubblico dominio" in cap, f"{len(cap)} caratteri"))
    # 9 length
    out.append(("9 durata 40-45 s", 40.0 <= dur <= 45.2, f"{dur:.1f} s · scheda {ep.dur - ep.t_card:.1f} s"))
    # 10 gallery note
    if int(k) >= 29 and k not in build.NOTES:
        out.append(("10 nota galleria", True, (build.NEW + build.NOTES_NEW.get(k, ""))[:80]))
    else:
        out.append(("10 nota galleria", k in build.NOTES, (build.NOTES.get(k, "")[len(build.V3):][:80])))
    subprocess.run(["python3", "-I", f"{R}/scripts/sheet.py", slug, "2.0"], capture_output=True)
    return out


if __name__ == "__main__":
    for k in sys.argv[1:]:
        res = check(k)
        bad = [n for n, ok, _ in res if ok is False]
        print(f"== {k} {episodes.EP[k]['slug'][12:]}: {'OK' if not bad else 'DA RIVEDERE: ' + ', '.join(bad)}")
        for n, ok, msg in res:
            print(f"   {'✓' if ok else ('·' if ok is None else '✗')} {n}: {msg}")
