"""voci_unite.py unisci <uscita.mp3> <nome>  |  dividi <file.mp3> <nome>
Le righe di voce tagliate di un reel in un solo file (per il magazzino) e viceversa. I punti di taglio stanno in formati-nuovi/voci/<nome>.json"""
import sys,json,os,subprocess,numpy as np,soundfile as sf
az,f,n=sys.argv[1:4]; V=f"/home/claude/lab/voci/{n}"; J=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","voci",f"{n}.json"); SR=48000
def leggi(p): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",p,"-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True,check=True).stdout,np.float32)
if az=="unisci":
    R=json.load(open(f"{V}/righe.json")); X=[];t=0
    for i,r in enumerate(R): x=leggi(f"{V}/{i:02d}.wav"); r["da"]=round(t,4); r["a"]=round(t+len(x)/SR,4); X+= [x,np.zeros(SR//2,np.float32)]; t+=len(x)/SR+.5
    sf.write("/tmp/unite.wav",np.concatenate(X),SR); subprocess.run(["ffmpeg","-v","error","-y","-i","/tmp/unite.wav","-b:a","192k",f],check=True); os.makedirs(os.path.dirname(J),exist_ok=True); json.dump(R,open(J,"w"),ensure_ascii=False)
else:
    R=json.load(open(J)); x=leggi(f); os.makedirs(V,exist_ok=True)
    for i,r in enumerate(R): sf.write(f"{V}/{i:02d}.wav",x[int(r["da"]*SR):int(r["a"]*SR)],SR)
    json.dump(R,open(f"{V}/righe.json","w"),ensure_ascii=False)
