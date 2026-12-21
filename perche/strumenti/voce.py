#!/usr/bin/env python3
"""Voce della puntata con Gemini TTS (gemini-3.1-flash-tts-preview), come nelle altre rubriche «… da vicino».

    GEMINI_API_KEY=… python3 strumenti/voce.py puntate/prati-01 [Umbriel|Vindemiatrix]

Legge testo.txt, scrive assets/audio/voce.mp3 (48 kHz, silenzi in testa e in coda tolti) e
assets/audio/voce.json (modello, voce, token audio usati: servono per claude/spese-strumenti.md).
La voce si sceglie in puntata.json → audio.voce_gemini, oppure come secondo argomento.
Le voci si alternano tra una puntata e l'altra (decisione di Riccardo, 5/12/2026).
La chiave non si scrive mai in un file del repository.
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

MODELLO = "gemini-3.1-flash-tts-preview"  # Riccardo, 10/11: il 3.8 «perde troppa qualità»
REGIA = ("# AUDIO PROFILE: A Roman storyteller explaining a true local story to friends.\n"
         "## THE SCENE: An evening chat at a café table in Rome. Relaxed, intimate, the listeners are curious.\n"
         "## DIRECTOR'S NOTES\n"
         "Style: completely natural and conversational, like a real person talking, not an announcer, not an audiobook, "
         "not a commercial. Warm and curious, with a slight smile in the voice and a hint of complicity. The first line is a "
         "real question that makes the listener want to know the answer. Natural micro-pauses and breaths, varied rhythm, "
         "gentle emphasis on the surprising details. Read the transcript exactly as written: do not add, drop or change any word.\n"
         "Accent: native Italian from Rome, light and natural, never exaggerated.\n"
         "Pace: relaxed but lively.\n"
         "## TRANSCRIPT\n")


def main():
    P = os.path.abspath(sys.argv[1])
    pt = json.load(open(os.path.join(P, "puntata.json"), encoding="utf-8"))
    voce = sys.argv[2] if len(sys.argv) > 2 else pt["audio"].get("voce_gemini", "Umbriel")
    chiave = os.environ.get("GEMINI_API_KEY")
    if not chiave:
        sys.exit("manca GEMINI_API_KEY")
    testo = re.sub(r"\s+", " ", open(os.path.join(P, "testo.txt"), encoding="utf-8").read()).strip()
    corpo = {"contents": [{"parts": [{"text": REGIA + testo}]}],
             "generationConfig": {"responseModalities": ["AUDIO"],
                                  "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voce}}}}}
    req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{MODELLO}:generateContent",
                                 data=json.dumps(corpo).encode(),
                                 headers={"x-goog-api-key": chiave, "Content-Type": "application/json"})
    r, cand = None, {}
    for tentativo in range(4):
        try:
            r = json.load(urllib.request.urlopen(req, timeout=300))
            cand = (r.get("candidates") or [{}])[0]
            if "content" in cand:
                break
            print("risposta senza audio:", cand.get("finishReason"), flush=True)
        except urllib.error.HTTPError as e:
            msg = e.read()[:4000].decode(errors="replace").replace(chiave, "***")
            print("HTTP", e.code, msg, flush=True)
            if e.code in (402, 400, 403):
                sys.exit(1)  # credito finito o richiesta sbagliata: non si riprova
            if "PerDay" in msg:
                sys.exit("limite giornaliero di 100 richieste raggiunto (si azzera alle 9 di Roma)")
        time.sleep(10 * (tentativo + 1))
    if "content" not in cand:
        sys.exit("nessun audio")
    part = cand["content"]["parts"][0]["inlineData"]
    rate = int(re.search(r"rate=(\d+)", part["mimeType"]).group(1)) if "rate=" in part["mimeType"] else 24000
    audio = os.path.join(P, "assets", "audio")
    os.makedirs(audio, exist_ok=True)
    pcm = os.path.join(audio, "voce.pcm")
    open(pcm, "wb").write(base64.b64decode(part["data"]))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", str(rate), "-ac", "1", "-i", pcm, "-af",
                    "silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.05,areverse,"
                    "silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.15,areverse,"
                    "loudnorm=I=-17.5:TP=-3:LRA=9",  # livello fisso della voce: il mix esce intorno a -15,5 LUFS
                    "-ar", "48000", "-b:a", "192k", os.path.join(audio, "voce.mp3")], check=True)
    os.remove(pcm)
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                os.path.join(audio, "voce.mp3")], capture_output=True, text=True).stdout)
    meta = {"modello": MODELLO, "voce": voce, "secondi": round(dur, 2), "uso": r.get("usageMetadata")}
    json.dump(meta, open(os.path.join(audio, "voce.json"), "w"), indent=1)
    print(json.dumps(meta))


if __name__ == "__main__":
    main()
