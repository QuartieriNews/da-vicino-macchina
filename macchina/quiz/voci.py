"""Voci dei quiz: una sola lettura Gemini per reel, poi taglio per scena e tempi delle parole.

  python3 voci.py <scheda.json> <cartella di lavoro>             una lettura Gemini (spesa), taglio, tempi
  python3 voci.py <scheda.json> <cartella> --rifai <seg> "<testo>"  rifà una sola scena (una richiesta)
  python3 voci.py <scheda.json> <cartella> --solo-tempi           nessuna spesa: tempi delle voci già nella scheda

La scheda ha "tipo" ("quizzone" o "falsa"), "id" e "voce": {scena: testo} nell'ordine in cui si legge
(Quizzone a1…a7, Una è falsa b1…b9). Scrive <cartella>/voci/<id>-<scena>.mp3, <cartella>/parole.json
(per ogni scena le parole del copione con inizio e fine) e <cartella>/scheda-pronta.json, cioè la scheda
con i campi "voci" e "parole" che crea_hf.py e crea_hf_falsa.py si aspettano.
Chiave Gemini: variabile GEMINI_API_KEY oppure ~/.config/davicino/gemini.key (mai nel repository).
Dal codice di tts.py e tts2.py della produzione in serie del 14/11 (claude/quiz-del-quartiere-codice*.md).
"""
import base64
import json
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from testo import align, tend, tok, tstart  # noqa: E402

MODEL = os.environ.get("GEMINI_TTS_MODEL", "gemini-3.1-flash-tts-preview")
PROMPTS = {
    "quizzone": ("# AUDIO PROFILE: The host of a vintage Italian TV quiz show, live in the studio.\n"
                 "## THE SCENE: A black-and-white TV studio in Rome, 1960s style. The audience is excited and the host loves this game.\n"
                 "## DIRECTOR'S NOTES\n"
                 "Style: warm, charismatic, playful game-show host with a smile in the voice. Natural and human, never shouty, never cartoonish, not a commercial. "
                 "Build a little suspense on questions, celebrate the right answer with real joy. Read the transcript exactly as written: do not add, drop or change any word.\n"
                 "Accent: native Italian from Rome, light and natural.\n"
                 "Pace: lively, with clear diction.\n"
                 "## TRANSCRIPT\n"),
    "falsa": ("# AUDIO PROFILE: A sly, witty Roman woman challenging her friends to spot the lie.\n"
              "## THE SCENE: An evening chat at a café table in Rome. She has just dealt three cards on the table and she is enjoying the game.\n"
              "## DIRECTOR'S NOTES\n"
              "Style: playful, teasing and conspiratorial, warm, completely natural and conversational, like a real person talking, not an announcer, not a commercial. "
              "Deliver each statement with the same confidence, so the lie does not stand out. On the reveal, enjoy it. Read the transcript exactly as written: do not add, drop or change any word.\n"
              "Accent: native Italian from Rome, light and natural.\n"
              "Pace: relaxed but lively.\n"
              "## TRANSCRIPT\n"),
}
PAUSE = "Leave a short, clear pause between one line and the next.\n"
VOCE = {"quizzone": "Umbriel", "falsa": "Vindemiatrix"}
TEMPO = {"quizzone": 1.07, "falsa": 1.08}
PULIZIA = ("silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.02,areverse,"
           "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.06,areverse,"
           "silenceremove=stop_periods=-1:stop_duration=0.3:stop_threshold=-38dB:stop_silence=0.24,atempo={t},"
           "afade=t=in:d=0.01,areverse,afade=t=in:d=0.03,areverse")


def chiave():
    k = os.environ.get("GEMINI_API_KEY", "").strip()
    if not k and os.path.exists(os.path.expanduser("~/.config/davicino/gemini.key")):
        k = open(os.path.expanduser("~/.config/davicino/gemini.key")).read().strip()
    if not k:
        raise SystemExit("manca la chiave Gemini (GEMINI_API_KEY o ~/.config/davicino/gemini.key)")
    return k


def leggi(testo, tipo, lavoro, nome):
    """Una richiesta Gemini; restituisce il file wav a 48 kHz e annota l'uso in voci/registro.jsonl."""
    key = chiave()
    body = {"contents": [{"parts": [{"text": PROMPTS[tipo].replace("## TRANSCRIPT\n", PAUSE + "## TRANSCRIPT\n") + testo}]}],
            "generationConfig": {"responseModalities": ["AUDIO"],
                                 "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": VOCE[tipo]}}}}}
    for a in range(5):
        req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent",
                                     data=json.dumps(body).encode(), headers={"x-goog-api-key": key, "Content-Type": "application/json"})
        try:
            r = json.load(urllib.request.urlopen(req, timeout=300))
            cand = (r.get("candidates") or [{}])[0]
            if "content" in cand:
                break
            print("nessun audio:", cand.get("finishReason"), flush=True)
        except urllib.error.HTTPError as err:
            msg = err.read().decode(errors="replace").replace(key, "***")   # intero: il motivo del 429 sta in fondo
            print("HTTP", err.code, msg[:300], flush=True)
            if err.code in (400, 401, 402, 403) or "PerDay" in msg or "per_day" in msg:
                raise SystemExit(2)
        time.sleep(20 * (a + 1))
    else:
        raise SystemExit("Gemini: troppi tentativi")
    part = cand["content"]["parts"][0]["inlineData"]
    rate = int(re.search(r"rate=(\d+)", part["mimeType"]).group(1)) if "rate=" in part["mimeType"] else 24000
    pcm = f"{lavoro}/voci/{nome}.pcm"
    open(pcm, "wb").write(base64.b64decode(part["data"]))
    wav = f"{lavoro}/voci/{nome}.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", str(rate), "-ac", "1", "-i", pcm, "-ar", "48000", wav], check=True)
    os.remove(pcm)
    u = r.get("usageMetadata", {})
    open(f"{lavoro}/voci/registro.jsonl", "a").write(json.dumps({"t": time.strftime("%Y-%m-%d %H:%M:%S"), "lettura": nome,
                                                                 "voce": VOCE[tipo], "modello": MODEL, "uso": u}) + "\n")
    print(nome, "letto,", u.get("candidatesTokenCount"), "token", flush=True)
    return wav


_M = [None]


def senti(path):
    """Parole sentite da faster-whisper: [(parola, inizio, fine)], già ridotte con tok()."""
    import numpy as np
    if _M[0] is None:
        from faster_whisper import WhisperModel
        _M[0] = WhisperModel("small", device="cpu", compute_type="int8")
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    segs, _ = _M[0].transcribe(np.frombuffer(raw, np.float32), language="it", word_timestamps=True, beam_size=5)
    return [(t, w.start, w.end) for s in segs for w in s.words for t in tok(w.word)]


def durata(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p],
                                capture_output=True, text=True).stdout)


def silenzi(path, noise=-38, d=0.10):
    err = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-af", f"silencedetect=noise={noise}dB:d={d}", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r"silence_start: (-?[\d.]+)", err)]
    en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", err)]
    return list(zip(st, en))


def taglia(full, scheda, lavoro):
    """Taglia la lettura intera nella pausa più lunga tra una scena e la successiva (lezione del 14/11)."""
    segs = list(scheda["voce"])
    toks = [tok(scheda["voce"][s]) for s in segs]
    words = senti(full)
    m, ratio = align(sum(toks, []), words)
    dur = durata(full)
    sil = silenzi(full)
    cuts, pos = [0.0], 0
    for k in range(len(segs) - 1):
        a_idx = [j for j in range(pos, pos + len(toks[k])) if m[j] is not None]
        b_idx = [j for j in range(pos + len(toks[k]), pos + len(toks[k]) + len(toks[k + 1])) if m[j] is not None]
        a = words[m[a_idx[-1]]][1] + 0.05 if a_idx else cuts[-1]
        b0 = words[m[b_idx[0]]][1] if b_idx else dur
        b = min(b0 + 0.9, dur)
        cand = [(min(y, b) - max(x, a), (max(x, a) + min(y, b)) / 2) for x, y in sil
                if y > a and x < b0 + 0.35 and min(y, b) - max(x, a) > 0.06]
        if cand:
            cut = max(cand)[1]
        else:
            ta, tb = tend(m, words, pos + len(toks[k]) - 1), tstart(m, words, pos + len(toks[k]))
            cut = (ta + tb) / 2 if tb > ta else ta + 0.02
        cuts.append(cut)
        pos += len(toks[k])
    cuts.append(dur)
    for k, s in enumerate(segs):
        a, b = max(0, cuts[k] - 0.02), cuts[k + 1] + 0.02
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a:.3f}", "-to", f"{b:.3f}", "-i", full, "-af",
                        PULIZIA.format(t=TEMPO[scheda["tipo"]]), "-ar", "48000", "-b:a", "128k",
                        f"{lavoro}/voci/{scheda['id']}-{s}.mp3"], check=True)
    print("lettura intera: somiglianza con il copione", round(ratio, 3), flush=True)


def tempi(scheda, lavoro, voci):
    """Per ogni scena le parole del copione con inizio e fine, dalla voce tagliata."""
    out, deboli = {}, []
    for s in voci:
        testo = scheda.get("voce", {}).get(s)
        w = senti(voci[s])
        if testo is None:            # voce già fatta senza copione nella scheda: si usano le parole sentite
            out[f"{scheda['id']}-{s}"] = [[x[0], round(x[1], 3), round(x[2], 3)] for x in w]
            continue
        t = tok(testo)
        m, rr = align(t, w)
        out[f"{scheda['id']}-{s}"] = [[t[j], round(tstart(m, w, j), 3), round(max(tstart(m, w, j), tend(m, w, j)), 3)] for j in range(len(t))]
        if rr < 0.75:
            deboli.append((s, round(rr, 3), " ".join(x[0] for x in w)))
    json.dump(out, open(f"{lavoro}/parole.json", "w"), ensure_ascii=False)
    for s, rr, sentito in deboli:
        print(f"SCENA DEBOLE {s}: somiglianza {rr}; sentito: {sentito}", flush=True)
    return deboli


def main():
    scheda = json.load(open(sys.argv[1]))
    lavoro = os.path.abspath(sys.argv[2])
    os.makedirs(f"{lavoro}/voci", exist_ok=True)
    tipo, rid = scheda["tipo"], scheda["id"]
    if "--solo-tempi" in sys.argv:
        voci = {s: f if os.path.isabs(f) else os.path.join(os.environ.get("MAGAZZINO", "/home/claude/da-vicino-materiali"), f)
                for s, f in scheda["voci"].items()}
    elif "--rifai" in sys.argv:
        i = sys.argv.index("--rifai")
        seg, testo = sys.argv[i + 1], sys.argv[i + 2]
        scheda["voce"][seg] = testo
        wav = leggi(testo, tipo, lavoro, f"{rid}-{seg}-rifatta")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", wav, "-af", PULIZIA.format(t=TEMPO[tipo]), "-ar", "48000", "-b:a", "128k",
                        f"{lavoro}/voci/{rid}-{seg}.mp3"], check=True)
        json.dump(scheda, open(sys.argv[1], "w"), ensure_ascii=False, indent=1)
        voci = {s: f"{lavoro}/voci/{rid}-{s}.mp3" for s in scheda["voce"]}
    else:
        full = f"{lavoro}/voci/{rid}-lettura.wav"
        if not os.path.exists(full):
            testo = "\n".join(scheda["voce"][s] for s in scheda["voce"])
            os.replace(leggi(testo, tipo, lavoro, f"{rid}-lettura"), full)
        taglia(full, scheda, lavoro)
        voci = {s: f"{lavoro}/voci/{rid}-{s}.mp3" for s in scheda["voce"]}
    deboli = tempi(scheda, lavoro, voci)
    pronta = dict(scheda, voci=voci, parole=f"{lavoro}/parole.json")
    json.dump(pronta, open(f"{lavoro}/scheda-pronta.json", "w"), ensure_ascii=False, indent=1)
    durate = {s: round(durata(v), 2) for s, v in voci.items()}
    print("durate:", durate, "· totale voce", round(sum(durate.values()), 1), "s", flush=True)
    print("ok:", f"{lavoro}/scheda-pronta.json", "· scene deboli:", [d[0] for d in deboli] or "nessuna", flush=True)


if __name__ == "__main__":
    main()
