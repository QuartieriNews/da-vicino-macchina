"""ricuci.py <nome> <vel> [cartella reel]...: ritaglia dalla lettura intera le righe gia' scelte, con i confini veri (bordi.py). I testi e i tempi delle parole nel video non cambiano. DRY=1 prova; SOLOFINE=1 allunga solo le code; RIGHE=1,2 solo quelle righe."""
import sys,json,re,os,shutil,subprocess,unicodedata,difflib,numpy as np,soundfile as sf
sys.path.insert(0,"/home/claude/lab/tools"); from bordi import bordi
V="/home/claude/lab/voci"; n,vel=sys.argv[1],float(sys.argv[2]); cart=sys.argv[3:]
V0=json.load(open(f"{V}/{n}/righe.json")); W=json.load(open(f"{V}/{n}.w.json")); x,sr=sf.read(f"{V}/{n}.wav")
N=lambda s:re.sub(r"[^a-z0-9]","","".join(c for c in unicodedata.normalize("NFD",s.lower()) if unicodedata.category(c)!="Mn")); WN=[N(w[0]) for w in W]
R0=[];R1=[]
for r in V0:
    P=[N(w[0]) for w in r["parole"]]; sm=[k for k in range(len(WN)-len(P)+1) if WN[k:k+len(P)]==P]
    if not sm: sm=[max(range(len(WN)),key=lambda k:difflib.SequenceMatcher(None,P,WN[k:k+len(P)],autojunk=False).ratio())]; print("  a senso:",r["testo"][:60],"=",W[sm[0]][0],W[min(len(W)-1,sm[0]+len(P)-1)][0])
    k0,k1=sm[0],min(len(W)-1,sm[0]+len(P)-1); a,b=W[k0][1],W[k1][2]; pr=W[k0-1][2] if k0 else 0; su=W[k1+1][1] if k1+1<len(W) else b+.3
    R0.append([round(max(a-.08,(a+pr)/2 if k0 else 0),3),round(min(b+.14,(b+su)/2),3),r["testo"]]); A,B=bordi(x,sr,*R0[-1][:2],b,a,pr,su if k1+1<len(W) else None); R1.append([R0[-1][0] if os.environ.get("SOLOFINE") else A,B,r["testo"]])
def taglia(R,pa):
    subprocess.run([sys.executable,"/home/claude/lab/tools/taglia.py",n,str(vel),str(pa)],input=json.dumps(R),text=True,check=True,stdout=subprocess.DEVNULL); return json.load(open(f"{V}/{n}/righe.json"))
bak=f"/tmp/k/bak-{n}"; shutil.rmtree(bak,ignore_errors=True); shutil.copytree(f"{V}/{n}",bak)
prove={}
for pa in (.12,.14,.15,.16,.18,.2,.22,.24,.25,.26,.28,.3,.35,.4,.5): r=taglia(R0,pa); prove[pa]=sum(abs(p["dur"]-q["dur"]) for p,q in zip(r,V0))
pa=min(prove,key=prove.get); print(n,"pausa",pa,"scarto dalle righe di prima",round(prove[pa],3))
R=taglia(R1,pa); sh={}
if os.environ.get("RIGHE"): # solo alcune righe: le altre restano com'erano
    tieni={int(k) for k in os.environ["RIGHE"].split(",")}
    for i in range(len(R)):
        if i not in tieni: R[i]=V0[i]; shutil.copy(f"{bak}/{i:02d}.wav",f"{V}/{n}/{i:02d}.wav")
    json.dump(R,open(f"{V}/{n}/righe.json","w"),ensure_ascii=False)
for i,(p,q) in enumerate(zip(V0,R)):
    # spostamento dell'attacco: quanto si e' mosso l'inizio dell'ultima parola
    k=len(p["parole"])-1; d=q["parole"][k][1]-p["parole"][k][1] if k else q["parole"][0][2]-p["parole"][0][2]; d=0 if abs(d)<.004 else round(d,3); sh[i]=d
    if abs(q["dur"]-p["dur"])>.02 or d: print(f"  riga {i}: {p['dur']:.2f} -> {q['dur']:.2f} s, attacco {-d:+.2f}  «…{' '.join(w[0] for w in p['parole'][-2:])}»")
if os.environ.get("DRY"): shutil.rmtree(f"{V}/{n}"); shutil.copytree(bak,f"{V}/{n}"); sys.exit()
for c in cart:
    f=f"/home/claude/lab/{c}/mix.json"; m=json.load(open(f))
    for v in m["voce"]:
        if v["n"]==n: v["t"]=round(max(0,v["t"]-sh[v["r"]]),3)
    A=sorted(m["voce"],key=lambda v:v["t"]); D=lambda v:json.load(open(f"{V}/{v['n']}/righe.json"))[v["r"]]["dur"]
    for a,b in zip(A,A[1:]):
        s=a["t"]+D(a)-b["t"]
        if s>-.03: print(f"  ATTENZIONE {c}: riga {a['r']} e riga {b['r']} a {-s:.2f}s")
    json.dump(m,open(f,"w"))
