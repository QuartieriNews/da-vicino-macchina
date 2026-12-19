"""Gemini TTS voice (same direction prompt as Chi era?) + word timings with faster-whisper.
  python3 gvoice.py <name> <voice> "<text>"   -> dl/voce/<name>.mp3 and <name>.json"""
import base64, json, os, re, subprocess, sys, time, urllib.request
ROOT = "/home/claude/scritto-qui"
KEY = (os.environ.get("GEMINI_API_KEY") or open(os.path.expanduser("~/.gemini.key")).read()).strip()
PROMPT = ("# AUDIO PROFILE: A Roman storyteller telling a true local story to friends.\n"
          "## THE SCENE: An evening chat at a café table in Rome. Relaxed, intimate, the listeners are curious.\n"
          "## DIRECTOR'S NOTES\n"
          "Style: completely natural and conversational, like a real person talking, not an announcer, not an audiobook, not a commercial. "
          "Warm and curious, with a slight smile in the voice. Natural micro-pauses and breaths, varied rhythm, gentle emphasis on the surprising details. "
          "Read the transcript exactly as written: do not add, drop or change any word.\n"
          "Accent: native Italian from Rome, light and natural, never exaggerated.\n"
          "Pace: relaxed but lively.\n"
          "## TRANSCRIPT\n")
name, voice, text = sys.argv[1:4]
model = os.environ.get("GEMINI_TTS_MODEL", "gemini-3.1-flash-tts-preview")
body = {"contents": [{"parts": [{"text": PROMPT + text}]}],
        "generationConfig": {"responseModalities": ["AUDIO"],
                             "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voice}}}}}
cand = {}
for a in range(4):
    try:
        req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
                                     data=json.dumps(body).encode(), headers={"x-goog-api-key": KEY, "Content-Type": "application/json"})
        r = json.load(urllib.request.urlopen(req, timeout=180))
        cand = (r.get("candidates") or [{}])[0]
        if "content" in cand: break
        print("no audio", cand.get("finishReason"))
    except urllib.error.HTTPError as e:
        print("HTTP", e.code, e.read()[:300])
    time.sleep(6)
part = cand["content"]["parts"][0]["inlineData"]
rate = int(re.search(r"rate=(\d+)", part["mimeType"]).group(1)) if "rate=" in part["mimeType"] else 24000
pcm = f"{ROOT}/dl/voce/{name}.pcm"
open(pcm, "wb").write(base64.b64decode(part["data"]))
mp3 = f"{ROOT}/dl/voce/{name}.mp3"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", str(rate), "-ac", "1", "-i", pcm, "-af",
                "silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.02,areverse,"
                "silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.15,areverse",
                "-ar", "48000", "-b:a", "192k", mp3], check=True)
print(name, voice, r.get("usageMetadata"))
