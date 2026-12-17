#!/usr/bin/env python3
"""Tempi delle parole: faster-whisper sull'audio, parole dal copione (così i sottotitoli restano quelli scritti).

  stt-venv/bin/python -I align.py <slug> [<slug> ...]
Scrive work/<slug>/words.json e segnala le parole che la voce non ha detto come scritte.
"""
import difflib, json, re, sys, unicodedata, wave
import numpy as np
from faster_whisper import WhisperModel

ROOT = "/home/claude/davicino"


def norm(w):
    w = unicodedata.normalize("NFD", w.lower())
    w = "".join(c for c in w if unicodedata.category(c) != "Mn")
    return re.sub(r"[^\w]", "", w)


def load16k(path):
    import subprocess
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768


class W:
    def __init__(self, word, start, end):
        self.word, self.start, self.end = word, start, end


def chunks(audio, sr=16000, target=11.0, maxlen=16.0):
    """Taglia la voce nelle pause (almeno 0,25 s di quasi silenzio) in pezzi di circa 11 s:
    whisper sui pezzi brevi non salta frasi come a volte fa sul file intero."""
    hop = int(0.02 * sr)
    n = len(audio) // hop
    e = 20 * np.log10(np.sqrt((audio[:n * hop].reshape(n, hop) ** 2).mean(1)) + 1e-9)
    quiet = e < e.max() - 38
    pauses, i = [], 0
    while i < n:
        if quiet[i]:
            j = i
            while j < n and quiet[j]:
                j += 1
            if j - i >= 12:
                pauses.append(((i + j) // 2) * hop)
            i = j
        else:
            i += 1
    out, start = [], 0
    for p in pauses:
        if (p - start) / sr >= target:
            out.append((start, p))
            start = p
    if (len(audio) - start) / sr > 0.5 or not out:
        out.append((start, len(audio)))
    final = []
    for c0, c1 in out:                      # pezzi troppo lunghi: si spezzano con 0,5 s di sovrapposizione
        while (c1 - c0) / sr > maxlen:
            mid = c0 + int(maxlen * 0.75 * sr)
            final.append((c0, mid + int(0.5 * sr)))
            c0 = mid
        final.append((c0, c1))
    return final


def align(model, slug):
    m = json.load(open(f"{ROOT}/material/{slug}.json"))
    script = re.sub(r"\s+", " ", m["narration"]).strip().split(" ")
    audio = load16k(f"{ROOT}/work/{slug}/voice.wav")
    heard = []
    for c0, c1 in chunks(audio):
        segs, _ = model.transcribe(audio[c0:c1], language="it", word_timestamps=True, beam_size=5, condition_on_previous_text=False)
        off = c0 / 16000
        for s_ in segs:
            for w in s_.words:
                heard.append(W(w.word, w.start + off, w.end + off))
    a = [norm(x) for x in script]
    b = [norm(w.word) for w in heard]
    sm = difflib.SequenceMatcher(a=a, b=b, autojunk=False)
    times = [None] * len(script)
    for blk in sm.get_matching_blocks():
        for k in range(blk.size):
            w = heard[blk.b + k]
            times[blk.a + k] = (w.start, w.end)
    # buchi lunghi (whisper a volte salta un pezzo): si riascolta solo quel tratto e si riallinea
    n = len(script)
    i = 0
    while i < n:
        if times[i] is None:
            j = i
            while j < n and times[j] is None:
                j += 1
            if j - i >= 3:
                t0 = times[i - 1][1] if i > 0 else 0.0
                t1 = times[j][0] if j < n else len(audio) / 16000
                w0, w1 = max(0.0, t0 - 0.25), min(len(audio) / 16000, t1 + 0.25)
                if w1 - w0 > 0.8:
                    sub, _ = model.transcribe(audio[int(w0 * 16000):int(w1 * 16000)], language="it", word_timestamps=True, beam_size=5, condition_on_previous_text=False)
                    hw = [w for s_ in sub for w in s_.words]
                    sm2 = difflib.SequenceMatcher(a=a[i:j], b=[norm(w.word) for w in hw], autojunk=False)
                    got = 0
                    for blk in sm2.get_matching_blocks():
                        for k in range(blk.size):
                            w = hw[blk.b + k]
                            times[i + blk.a + k] = (w0 + w.start, w0 + w.end)
                            got += 1
                    print(f"   {slug}: buco di {j - i} parole tra {t0:.1f} e {t1:.1f} s, ritrovate {got}")
            i = j
        else:
            i += 1
    # parole non riconosciute: tempi interpolati tra i vicini, in proporzione alla lunghezza
    i = 0
    while i < n:
        if times[i] is None:
            j = i
            while j < n and times[j] is None:
                j += 1
            t0 = times[i - 1][1] if i > 0 else 0.0
            t1 = times[j][0] if j < n else len(audio) / 16000
            L = [max(1, len(script[k])) for k in range(i, j)]
            tot = sum(L)
            acc = t0
            for k, l in zip(range(i, j), L):
                d = (t1 - t0) * l / tot
                times[k] = (acc, acc + d)
                acc += d
            i = j
        else:
            i += 1
    words = [{"text": s, "start": round(t[0], 3), "end": round(t[1], 3)} for s, t in zip(script, times)]
    json.dump({"words": words}, open(f"{ROOT}/work/{slug}/words.json", "w"), ensure_ascii=False, indent=0)
    miss = [script[k] for k in range(n) if a[k] not in b]
    ratio = sm.ratio()
    print(f"{slug}: {n} parole, somiglianza {ratio:.3f}; dette diversamente o mancanti: {miss[:20]}")
    print("   sentito:", " ".join(w.word.strip() for w in heard)[:600])
    return ratio


if __name__ == "__main__":
    model = WhisperModel("medium", device="cpu", compute_type="int8", cpu_threads=2)
    for slug in sys.argv[1:]:
        align(model, slug)
