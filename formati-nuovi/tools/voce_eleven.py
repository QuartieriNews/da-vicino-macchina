"""voce_eleven.py <nome> <indirizzo dell'audio> : la voce di riserva (Riccardo, 28/12, 14:40: «se finiscono le voci perché Gemini si blocca, hai anche ElevenLabs»).
L'audio si genera con il connettore ElevenLabs (creative_generate_speech, passi in produzione/ISTRUZIONI.md, sezione 3); qui si scarica e diventa voci/<nome>.wav, come se l'avesse fatto tts.py. Poi align.py, stacca.py, cut.py e i controlli di sempre."""
import subprocess,sys,time,urllib.request,os
V="/home/claude/lab/voci"; n,u=sys.argv[1:3]; m=f"{V}/{n}.eleven.mp3"
for t in range(4):
    try: open(m,"wb").write(urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"Mozilla/5.0"}),timeout=120).read()); break
    except Exception as e: print("riprovo:",e); time.sleep(4*(t+1))
else: sys.exit("audio non scaricato: rileggere l'indirizzo con creative_get_flow_run_status (scade)")
subprocess.run(["ffmpeg","-v","error","-y","-i",m,"-ac","1","-ar","48000",f"{V}/{n}.wav"],check=True); os.remove(m)
print(n,"ElevenLabs",round(float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f"{V}/{n}.wav"],capture_output=True,text=True).stdout),1),"s")
