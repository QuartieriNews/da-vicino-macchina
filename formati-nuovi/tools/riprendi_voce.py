"""riprendi_voce.py <reel del repository> <nome lab> <mp3 del magazzino formati-nuovi-….mp3>: reel di un'altra chat con voce.json e voce tagliata in un solo mp3 (righe a 0,5 s): prepara <nome lab>/ (scena.js, mix.json) e voci/<nome lab>/."""
import sys,json,os,shutil,subprocess,numpy as np,soundfile as sf
reel,n,mp=sys.argv[1:4]; L="/home/claude/lab"; S=f"/home/claude/da-vicino-macchina/formati-nuovi/reel/{reel}"; G="/home/claude/da-vicino-materiali"; D=f"{L}/{n}"; V=f"{L}/voci/{n}"
os.makedirs(D,exist_ok=True); shutil.rmtree(V,ignore_errors=True); os.makedirs(V); [shutil.copy(f"{S}/{f}",D) for f in ("scena.js","mix.json")]
if not os.path.exists(f"{G}/voci/{mp}"): subprocess.run(["git","-C",G,"sparse-checkout","add","--skip-checks",f"/voci/{mp}"],check=True)
x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f"{G}/voci/{mp}","-ac","1","-ar","48000","-f","f32le","-"],capture_output=True,check=True).stdout,np.float32)
J=json.load(open(f"{S}/voce.json")); m=json.load(open(f"{D}/mix.json")); t=0; tot=sum(r["dur"] for r in J)+.5*len(J); print("durata mp3 %.2f attesa %.2f"%(len(x)/48000,tot)); idx={}
for k,r in enumerate(J):
    y=x[int(t*48000):int((t+r["dur"])*48000)].copy(); sf.write(f"{V}/{k:02d}.wav",y,48000); t+=r["dur"]+.5; idx[(r.get("n"),r.get("r",k))]=k; idx[k]=k
    print(k,"%.2f"%r["dur"],"coda %.4f"%np.abs(x[int((t-.4)*48000):int((t-.1)*48000)]).max(),r["testo"][:70])
json.dump(J,open(f"{V}/righe.json","w"),ensure_ascii=False)
for v in m["voce"]: v["r"]=idx.get((v["n"],v["r"]),v["r"]); v["n"]=n
json.dump(m,open(f"{D}/mix.json","w"),ensure_ascii=False)
