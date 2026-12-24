"""weekend_insieme.py <quartiere> : una sola lettura per i weekend del quartiere (schede pronte e senza voce), poi divisa in una voce per reel. Solo laboratorio.
Serve perche' il limite di Gemini conta le richieste, non i secondi. Dopo: verifica_voce.py, ascolta.py, kit_scheda.py carica."""
import glob,json,os,shutil,subprocess,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import kit_scheda as K
q=sys.argv[1]; L=K.L; V=K.V; F=[p for p in K.schede(q) if K.kit(p)=="weekend" and K.leggi(p).get("pronta") and not K.voce_c_e(K.leggi(p)["voce"])]
if not F: sys.exit("niente da registrare per "+q)
T=[]; n=f"wk-insieme-{q}"
for p in F:
    r=K.fai(p,"testo"); assert r.returncode==0,r.stderr[-600:]; v=K.leggi(p)["voce"]; T.append((v,[x for x in open(f"{V}/{v}.txt",encoding="utf8").read().split("\n") if x.strip()]))
open(f"{V}/{n}.txt","w").write("\n\n".join(x for _,R in T for x in R)+"\n"); open(f"{V}/{n}.stile","w").write(open(f"{V}/{T[0][0]}.stile").read()+f" There are {len(T)} separate messages for {len(T)} different weekends: each one starts fresh, with the same energy as the first, after a two-second silence.")
if not os.path.exists(f"{V}/{n}.wav"): subprocess.run([sys.executable,"tools/tts.py",n,"Vindemiatrix"],cwd=L,check=True)
subprocess.run([sys.executable,"tools/align.py",n],cwd=L,check=True); subprocess.run([sys.executable,"tools/cut.py",n,"1.0","0.28"],cwd=L,check=True,stdout=subprocess.DEVNULL)
R=json.load(open(f"{V}/{n}/righe.json")); i=0; assert len(R)==sum(len(x) for _,x in T)
for v,x in T:
    D=f"{V}/{v}"; shutil.rmtree(D,ignore_errors=True); os.makedirs(D)
    for k in range(len(x)): shutil.copy(f"{V}/{n}/{i+k:02d}.wav",f"{D}/{k:02d}.wav")
    json.dump(R[i:i+len(x)],open(f"{D}/righe.json","w"),ensure_ascii=False,indent=0); i+=len(x); print(v,len(x),"righe",round(sum(r["dur"] for r in R[i-len(x):i]),1),"s")
