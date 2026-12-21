#!/usr/bin/env python3
"""Voce narrante con Gemini TTS (Umbriel, regia «racconto tra amici»), poi file WAV pulito.

  python3 voice.py <slug> [voce] [modello]
Legge material/<slug>.json (campo "narration"), scrive work/<slug>/voice.wav e voice_meta.json.
"""
import base64, json, os, re, subprocess, sys, time, urllib.request

ROOT = "/home/claude/davicino"
KEY = open(os.path.expanduser("~/.config/davicino/gemini.key")).read().strip()
PROMPT = ("# AUDIO PROFILE: A Roman storyteller telling a true local story to friends.\n"
          "## THE SCENE: An evening chat at a café table in Rome. Relaxed, intimate, the listeners are curious.\n"
          "## DIRECTOR'S NOTES\n"
          "Style: completely natural and conversational, like a real person talking, not an announcer, not an audiobook, not a commercial. "
          "Warm and curious, with a slight smile in the voice. Natural micro-pauses and breaths, varied rhythm, gentle emphasis on the surprising details. "
          "Read the transcript exactly as written: do not add, drop or change any word.\n"
          "Accent: native Italian from Rome, light and natural, never exaggerated.\n"
          "Pace: relaxed but lively.\n"
          "## TRANSCRIPT\n")


def tts(text, voice, model):
    body = {"contents": [{"parts": [{"text": PROMPT + text}]}],
            "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voice}}}}}
    req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
                                 data=json.dumps(body).encode(), headers={"x-goog-api-key": KEY, "Content-Type": "application/json"})
    for a in range(5):
        try:
            return json.load(urllib.request.urlopen(req, timeout=300))
        except urllib.error.HTTPError as e:
            full = e.read().decode(errors="replace"); msg = full[:300]
            print("  HTTP", e.code, msg.replace(KEY, "***"), flush=True)
            if e.code == 429 and ("PerDay" in full or "per_day" in full):   # il motivo sta dopo i primi 300 caratteri
                raise SystemExit("LIMITE GIORNALIERO GEMINI (429): non si riprova")
            if e.code in (429, 500, 503):
                time.sleep(15 * (a + 1)); continue
            raise
        except Exception as e:
            print("  errore", repr(e)[:150], flush=True); time.sleep(10 * (a + 1))
    raise RuntimeError("TTS non riuscito")


def main(slug, voice="Umbriel", model="gemini-3.1-flash-tts-preview"):
    m = json.load(open(f"{ROOT}/material/{slug}.json"))
    text = re.sub(r"\s+", " ", m["narration"]).strip()
    # Pronuncia (29 novembre): parole che la voce legge male si scrivono per esteso solo per la voce;
    # copione e sottotitoli restano come sono. Le sostituzioni stanno in fix27/fix27.py (SAY).
    try:
        import importlib.util as _u
        _s = _u.spec_from_file_location("fix27", f"{ROOT}/fix27/fix27.py"); _f = _u.module_from_spec(_s); _s.loader.exec_module(_f)
        for a, b in getattr(_f, "SAY", {}).get(slug, []):
            assert a in text, (slug, a)
            text = text.replace(a, b)
    except FileNotFoundError:
        pass
    W = f"{ROOT}/work/{slug}"
    os.makedirs(W, exist_ok=True)
    t0 = time.time()
    for a in range(4):
        r = tts(text, voice, model)
        cand = (r.get("candidates") or [{}])[0]
        if "content" in cand:
            break
        # a volte il modello risponde senza audio: si riprova
        print(f"  {slug}: risposta senza audio (finishReason={cand.get('finishReason')}), riprovo", flush=True)
        time.sleep(5)
    part = cand["content"]["parts"][0]["inlineData"]
    raw = base64.b64decode(part["data"])
    rate = int(re.search(r"rate=(\d+)", part["mimeType"]).group(1)) if "rate=" in part["mimeType"] else 24000
    open(f"{W}/voice.pcm", "wb").write(raw)
    # silenzio iniziale e finale tolto, 48 kHz
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", str(rate), "-ac", "1", "-i", f"{W}/voice.pcm",
                    "-af", "silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.05,areverse,"
                           "silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.15,areverse",
                    "-ar", "48000", f"{W}/voice.wav"], check=True)
    os.remove(f"{W}/voice.pcm")
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f"{W}/voice.wav"], capture_output=True, text=True).stdout)
    meta = {"model": model, "voice": voice, "usage": r.get("usageMetadata"), "seconds": round(dur, 2), "took": round(time.time() - t0, 1)}
    json.dump(meta, open(f"{W}/voice_meta.json", "w"), indent=1)
    print(f"{slug}: {dur:.1f} s di voce, {meta['usage']}", flush=True)


if __name__ == "__main__":
    main(*sys.argv[1:])
