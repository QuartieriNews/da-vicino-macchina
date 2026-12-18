"""Testo e tempi delle parole per i quiz (Il Quizzone, Una è falsa).

tok() riduce una frase alle parole come le pronuncia la voce (minuscole, niente punteggiatura, numeri in lettere),
così il copione si confronta con quello che whisper sente. Dal codice della produzione in serie del 14/11
(tts2.py, claude/quiz-del-quartiere-codice-serie.md).
"""
import difflib
import re

from num2words import num2words


def tok(text):
    text = str(text).lower().replace("’", "'")
    text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"[«»\"“”!?.,:;()…]", " ", text)
    text = re.sub(r"['\-–]", " ", text)
    out = []
    for w in text.split():
        if re.fullmatch(r"\d+", w):
            try:
                out += num2words(int(w), lang="it").split()
                continue
            except Exception:
                pass
        out.append(w)
    return out


def align(script_toks, words):
    """Per ogni parola del copione l'indice della parola sentita corrispondente (o None) e la somiglianza."""
    sm = difflib.SequenceMatcher(None, script_toks, [w[0] for w in words], autojunk=False)
    m = [None] * len(script_toks)
    for a, b, n in sm.get_matching_blocks():
        for k in range(n):
            m[a + k] = b + k
    return m, sm.ratio()


def tstart(m, words, k):
    """Inizio (s) della parola k del copione; se non è stata sentita, la più vicina sentita dopo, poi prima."""
    for j in range(k, len(m)):
        if m[j] is not None:
            return words[m[j]][1]
    for j in range(k, -1, -1):
        if m[j] is not None:
            return words[m[j]][2]
    return 0.0


def tend(m, words, k):
    for j in range(k, -1, -1):
        if m[j] is not None:
            return words[m[j]][2]
    return 0.0
