"""tts.py <nome> <voce> : legge voci/<nome>.txt (righe = frasi) e voci/<nome>.stile, scrive voci/<nome>.wav e registra i token."""
import base64, json, os, re, subprocess, sys, time, urllib.request, urllib.error
V="/home/claude/lab/voci"; M=os.environ.get("MODELLO_TTS","gemini-3.1-flash-tts-preview")
nome, voce = sys.argv[1], sys.argv[2]
key=open(os.path.expanduser("~/.config/davicino/gemini.key")).read().strip()
testo=open(f"{V}/{nome}.txt",encoding="utf-8").read().strip()
stile=open(f"{V}/{nome}.stile",encoding="utf-8").read().strip()
body={"contents":[{"parts":[{"text":stile+"\nRead the transcript exactly as written: do not add, drop or change any word.\n## TRANSCRIPT\n"+testo}]}],
 "generationConfig":{"responseModalities":["AUDIO"],"speechConfig":{"voiceConfig":{"prebuiltVoiceConfig":{"voiceName":voce}}}}}
for t in range(4):
    try:
        r=json.load(urllib.request.urlopen(urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{M}:generateContent",data=json.dumps(body).encode(),headers={"x-goog-api-key":key,"Content-Type":"application/json"}),timeout=300))
        c=(r.get("candidates") or [{}])[0]
        if "content" in c: break
        print("senza audio",c.get("finishReason"))
    except urllib.error.HTTPError as e:
        m=e.read()[:1500].decode(errors="replace"); print("HTTP",e.code,m)
        if e.code in (400,402,403) or "PerDay" in m: sys.exit(1)
    time.sleep(8*(t+1))
p=c["content"]["parts"][0]["inlineData"]; rate=int(re.search(r"rate=(\d+)",p["mimeType"]).group(1)) if "rate=" in p["mimeType"] else 24000
pcm=f"{V}/{nome}.pcm"; open(pcm,"wb").write(base64.b64decode(p["data"]))
subprocess.run(["ffmpeg","-v","error","-y","-f","s16le","-ar",str(rate),"-ac","1","-i",pcm,"-ar","48000",f"{V}/{nome}.wav"],check=True); os.remove(pcm)
u=r["usageMetadata"]; tok=u.get("candidatesTokenCount",0)
d=float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f"{V}/{nome}.wav"],capture_output=True,text=True).stdout)
open(f"{V}/spesa.tsv","a").write(f"{time.strftime('%F %T')}\t{nome}{' [3.8]' if '3.8' in M else ''}\t{voce}\t{d:.1f}\t{tok}\t{tok*(9 if '3.8' in M else 20)/1e6*0.93:.4f}\n")
print(nome,voce,round(d,1),"s",tok,"token")
