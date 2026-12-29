"""calma.py <cartella di reel/> <n> : ridà respiro a un reel gia' fatto, senza registrare di nuovo la voce (Riccardo, 29/12, 0:40: «scorre un po' troppo veloce… sembra aver fretta di finire»).
Prende la voce dal magazzino, la taglia con cut.py «calma», prepara nuovi/<n>.js (DUR = window.DURATA) e sposta gli effetti di nuovi/<n>.fx sui tempi nuovi.
Poi: immagini in <n>/assets/img (ritaglio.py o testo.txt del reel), CODA=1.6 nuovo.py come sempre, `calma.py fx <cartella> <n>`, eventi.mjs <n> nuovi/<n>.fx, mix.py, scatti, coda.sh, collaudo.
I tempi scritti a mano nella scena (numeri invece di ancore) vanno guardati uno per uno."""
import sys,json,os,re,subprocess
F=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); F=F if os.path.isdir(F+"/reel") else "/home/claude/da-vicino-macchina/formati-nuovi"; L="/home/claude/lab"; V=L+"/voci"; G="/home/claude/da-vicino-materiali"
def vecchi(c):
    D=f"{F}/reel/{c}"; R=json.load(open(D+"/voce.json")); M=json.load(open(D+"/mix.json"))["voce"]; return R,M,[(m["t"]+w[1],m["t"]+w[2]) for r,m in zip(R,M) for w in r["parole"]]
if sys.argv[1]=="fx":   # dopo nuovo.py: i tempi del file .fx passano dalla linea del tempo vecchia alla nuova, parola per parola
    c,n=sys.argv[2:4]; import numpy as np; A=[t for w in vecchi(c)[2] for t in w]; P=json.loads(re.search(r"window\.PAROLE=(\[.*?\]);",open(f"{L}/{n}/assets/parole.js").read()).group(1)); B=[t for w in P for t in w[1:3]]; assert len(A)==len(B)
    A=[0]+A; B=[0]+B; o=np.argsort(A,kind="stable"); A=np.maximum.accumulate(np.array(A)[o]); B=np.maximum.accumulate(np.array(B)[o]); f=lambda t:round(float(np.interp(t,A,B)+max(0,t-A[-1])),2); out=[]
    for r in open(f"{F}/reel/{c}/effetti.fx"):
        q=r.split()
        if len(q)>2 and re.match(r"^[\d.,]+$",q[1]): q[1]=",".join("%.2f"%f(float(t)) for t in q[1].split(",") if t)
        out.append(" ".join(q))
    open(f"{L}/nuovi/{n}.fx","w").write("\n".join(out)+"\n"); print("effetti spostati:",len(out)); sys.exit()
c,n=sys.argv[1:3]; R,M,_=vecchi(c); os.makedirs(V,exist_ok=True); os.makedirs(L+"/nuovi",exist_ok=True)
if not os.environ.get("VOCE_NUOVA"):   # VOCE_NUOVA=1: voci/<n>.wav e .json sono gia' una lettura nuova dello stesso testo (tts, align, stacca): 29/12, «vidova», «scindi»
    b=subprocess.run(["git","-C",G,"show",f"origin/main:voci/formati-nuovi-{c}.mp3"],capture_output=True,check=True).stdout
    subprocess.run(["ffmpeg","-v","error","-y","-i","-","-ac","1","-ar","48000",f"{V}/{n}.wav"],input=b,check=True)
    json.dump([dict(r=i,w=w[0],s=round(r["da"]+w[1],3),e=round(r["da"]+w[2],3)) for i,r in enumerate(R) for w in r["parole"]],open(f"{V}/{n}.json","w"),ensure_ascii=False); open(f"{V}/{n}.txt","w").write("\n".join(r["testo"] for r in R)+"\n")
subprocess.run([sys.executable,L+"/tools/cut.py",n,*os.environ.get("TAGLIO","calma").split()],check=True)
d=json.load(open(f"{F}/reel/{c}/mix.json"))["dur"]; s=open(f"{F}/reel/{c}/scena.js").read(); k=re.sub(r"\bDUR\s*=\s*"+re.escape(str(d))+r"\b","DUR=window.DURATA",s); open(f"{L}/nuovi/{n}.js","w").write(k); print("durata legata alla voce" if k!=s else "ATTENZIONE: la durata va corretta a mano nella scena")
