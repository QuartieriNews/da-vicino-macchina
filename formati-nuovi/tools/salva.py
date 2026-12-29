"""salva.py <nome lab> <cartella reel> "<Rubrica>" "<Quartiere N · titolo>" ["nota sulla voce"]: dopo la consegna mette al sicuro il reel.
Codice (scena.js, mix.json, voce.json, stile.css) in formati-nuovi/reel/<cartella>/ su main; voce tagliata in un solo mp3 nel magazzino (voci/formati-nuovi-<cartella>.mp3) con la riga di catalogo. Fa pull --rebase e push."""
import sys,json,os,time,shutil,subprocess,csv,datetime,numpy as np,soundfile as sf
n,cart,rub,tit=sys.argv[1:5]; nota=sys.argv[5] if len(sys.argv)>5 else "righe tagliate e velocizzate dalla voce del reel precedente"
L="/home/claude/lab"; M="/home/claude/da-vicino-macchina"; G="/home/claude/da-vicino-materiali"; SR=48000
D=f"{M}/formati-nuovi/reel/{cart}"; os.makedirs(D,exist_ok=True)
for f in ("scena.js","mix.json","stile.css"):
    if os.path.exists(f"{L}/{n}/{f}"): shutil.copy(f"{L}/{n}/{f}",D)
m=json.load(open(f"{L}/{n}/mix.json")); X=[];t=0;V=[]
for v in m["voce"]:
    x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f"{L}/voci/{v['n']}/{v['r']:02d}.wav","-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True,check=True).stdout,np.float32)
    r=dict(json.load(open(f"{L}/voci/{v['n']}/righe.json"))[v["r"]]); r.update(n=v["n"],r=v["r"],da=round(t,4),a=round(t+len(x)/SR,4)); V.append(r); X+=[x,np.zeros(SR//2,np.float32)]; t+=len(x)/SR+.5
json.dump(V,open(f"{D}/voce.json","w"),ensure_ascii=False); mp=f"formati-nuovi-{cart}.mp3"; sf.write("/tmp/salva.wav",np.concatenate(X),SR); subprocess.run(["ffmpeg","-v","error","-y","-i","/tmp/salva.wav","-b:a","192k",f"{G}/voci/{mp}"],check=True)
c=f"{G}/voci/catalogo-formati-nuovi.csv"; R=list(csv.reader(open(c,encoding="utf8")))
if not any(r and r[0]==mp for r in R):
    s=open(c,encoding="utf8").read(); w=open(c,"a",encoding="utf8",newline=""); w.write("" if s.endswith("\n") else "\n"); csv.writer(w,lineterminator="\n").writerow([mp,rub,tit,nota,"Gemini TTS (voci dei reel precedenti)",datetime.date.today().isoformat()][:len(R[0])] ); w.close()
def git(d,*a): return subprocess.run(["git","-C",d,*a],capture_output=True,text=True)
for d in (M,G): os.makedirs(f"{d}/.git/info",exist_ok=True); open(f"{d}/.git/info/attributes","w").write("*.csv merge=union\n")   # 29/12: due turni aggiungono una riga in fondo allo stesso catalogo, si tengono tutte e due (prima: conflitto e «NON SALVATO»)
for d,p in ((M,["formati-nuovi"]),(G,["voci"])):
    git(d,"add","--sparse",*p); git(d,"commit","-q","-m",f"Reel {cart}")
    for k in range(8):   # 28/12: due turni salvano insieme; prima dopo 4 tentativi si arrendeva in silenzio e una voce e' rimasta fuori dal magazzino
        if git(d,"pull","-q","--rebase").returncode: git(d,"rebase","--abort")
        q=git(d,"push","-q","origin","HEAD:main")
        if q.returncode==0: break
        time.sleep(2+3*k)
    else: sys.exit("NON SALVATO in "+os.path.basename(d)+": rifare salva.py. "+q.stderr[-300:])
    print(os.path.basename(d),"ok" if q.returncode==0 else q.stderr[-300:],git(d,"log","--oneline","-1").stdout.strip())
