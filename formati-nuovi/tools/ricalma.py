"""ricalma.py : rimonta con il ritmo calmo un reel delle pagine nuove gia' fatto (Riccardo, 29/12, 0:40 e 0:54), stessa voce e stessi testi.
  prepara <id> <cartella di reel/> <n>   voce, scena, immagini, montaggio, suoni (senza video)
  video <n> <rubrica>                    video ed esame
  consegna <id> <cartella> <n> gancio=.. chiarezza=.. disegno=.. ritmo=.. fatti=.. finale=.. "nota"   voto, consegna nel ramo della pagina, salvataggio
Se una scena usa tempi scritti a mano (segui:22.95, seg(t,12.3…) li sposta sui tempi nuovi e lo dice: guardarli."""
import sys,json,os,re,subprocess,glob,numpy as np
R="/home/claude/da-vicino-macchina"; F=R+"/formati-nuovi"; L="/home/claude/lab"; G="/home/claude/da-vicino-materiali"; IMG="/tmp/immagini-magazzino"
def sh(*a,env=None,cwd=L,zitto=False):
    r=subprocess.run(a,cwd=cwd,env={**os.environ,**(env or {})},capture_output=True,text=True)
    if r.returncode: sys.exit(f"ERRORE {a[:3]}\n{r.stdout[-1500:]}\n{r.stderr[-1500:]}")
    if not zitto: print(r.stdout[-700:].strip())
    return r.stdout
def presa(i): return json.load(open(f"{F}/produzione/prese/{i}.json",encoding="utf8"))
def pagina(q): return next(p for p in json.load(open(F+"/ricerca/pagine.json",encoding="utf8"))["pagine"] if p["id"]==q)
c=sys.argv[1]
if c=="prepara":
    i,cart,n=sys.argv[2:5]; D=f"{F}/reel/{cart}"; p=presa(i); PG=pagina(p["quartiere"]); N=PG["nome"]; H=f"{N} da vicino" if PG.get("campagna")=="nuove" else {"torrino":"eurtorrino"}.get(p["quartiere"],p["quartiere"].replace("-",""))+"davicino"; M=json.load(open(D+"/mix.json")); V=json.load(open(D+"/voce.json"))
    sh(sys.executable,"tools/calma.py",cart,n,zitto=True)
    T=[(m["t"]+r["parole"][0][1],m["t"]+r["parole"][-1][2]) for r,m in zip(V,M["voce"])]; P=",".join(f"{k}:{T[k][0]-T[k-1][1]:.2f}" for k in range(1,len(T)))
    if os.path.exists(f"{L}/{n}/mix.json"): os.remove(f"{L}/{n}/mix.json")   # se si rilancia si riparte pulito
    os.makedirs(f"{L}/{n}/assets/img",exist_ok=True); s=open(f"{L}/nuovi/{n}.js").read(); qz="QUIZ.quizzone" in s
    if os.path.exists(D+"/stile.css"): open(f"{L}/{n}/stile.css","w").write(open(D+"/stile.css").read())
    if os.path.exists(D+"/ritaglio.py"):
        r=open(D+"/ritaglio.py").read(); os.makedirs(IMG,exist_ok=True)
        r=re.sub(r"/home/claude/lab/[\w-]+/assets/img",f"{L}/{n}/assets/img",r); r=r.replace("/home/claude/da-vicino-materiali/immagini",IMG)
        for nome in subprocess.run(["git","-C",G,"ls-tree","--name-only","origin/main","immagini/"],capture_output=True,text=True).stdout.split("\n"):
            b=os.path.basename(nome); k=os.path.splitext(b)[0]
            if b and not os.path.exists(f"{IMG}/{b}") and (k in r or (k.startswith(i.split("-"+p["quartiere"])[0]+"-"+p["quartiere"]))): open(f"{IMG}/{b}","wb").write(subprocess.run(["git","-C",G,"show","origin/main:"+nome],capture_output=True).stdout)
        open(f"/tmp/ritaglio-{n}.py","w").write(r); x=subprocess.run([sys.executable,f"/tmp/ritaglio-{n}.py"],capture_output=True,text=True,cwd=L)
        if x.returncode: print("RITAGLIO DA GUARDARE:",x.stderr[-600:])
    mon="crea_quizzone" if qz else "crea_viaggio" if "VIAGGIO" in s else "crea_carta"; m=M["musica"][0]
    env=dict(PAUSE=P,CODA=f"{max(1.6,M['dur']-T[-1][1]):.2f}",DA=str(m.get("da",0)))
    sh(sys.executable,"tools/nuovo.py",n,n,N.upper(),H,p["titolo"],m["f"],mon,env=env,zitto=True)
    # tempi scritti a mano nella scena
    A=[0]+[t for r,m_ in zip(V,M["voce"]) for w in r["parole"] for t in (m_["t"]+w[1],m_["t"]+w[2])]; W=json.loads(re.search(r"window\.PAROLE=(\[.*?\]);",open(f"{L}/{n}/assets/parole.js").read()).group(1)); B=[0]+[t for w in W for t in w[1:3]]; assert len(A)==len(B); A=np.maximum.accumulate(A); B=np.maximum.accumulate(B)
    f=lambda x:round(float(np.interp(x,A,B)+max(0,x-A[-1])),2); mani=[]
    def sposta(z): v=f(float(z.group(2))); mani.append(z.group(0)+" -> "+str(v)); return z.group(1)+str(v)
    s=re.sub(r"(segui:)(\d+\.\d+)",sposta,s); s=re.sub(r"(seg\(t,\s*)(\d+\.\d+)(?=,)",sposta,s); s=re.sub(r"(\b[PT]\d+=)(\d+\.\d+)(?=[,;])",sposta,s)   # anche i passaggi di scena P2=5.30 (28/12: Elodie e Charlot)
    if mani: open(f"{L}/nuovi/{n}.js","w").write(s); sh(sys.executable,"tools/nuovo.py",n,n,N.upper(),H,p["titolo"],m["f"],mon,env=env,zitto=True); print("TEMPI A MANO:",mani)
    # suoni speciali del reel che nel kit non ci sono: stanno nel magazzino (effetti/formati-nuovi-<nome>.mp3 o simili)
    LE=subprocess.run(["git","-C",G,"ls-tree","--name-only","origin/main","effetti/"],capture_output=True,text=True).stdout.split("\n")
    nomi={re.sub(r"(?<=[a-z])([1-9])$",r"-0\1",r.split()[0]) for r in open(D+"/effetti.fx") if len(r.split())>2} if os.path.exists(D+"/effetti.fx") else set()
    for k in sorted(nomi):
        if glob.glob(f"{L}/kit/sfx/{k}.wav") or glob.glob(f"{L}/kit/sfx/{k}-01.wav"): continue
        b=re.sub(r"-[0-9][0-9]$","",k); z=[e for e in LE if re.search(rf"[/-]{re.escape(k)}(-01)?\.(mp3|wav)$",e)] or [e for e in LE if re.search(rf"[/-]{re.escape(b)}[-.]",e)]
        if not z: print("SUONO CHE MANCA:",k); continue
        w=f"{L}/kit/sfx/{k if re.search(r'-[0-9][0-9]$',k) else k+'-01'}.wav"; subprocess.run(["ffmpeg","-v","error","-y","-i","-","-ar","48000",w],input=subprocess.run(["git","-C",G,"show","origin/main:"+z[0]],capture_output=True).stdout,check=True); print("suono",k,"da",z[0])
    if qz: sh(sys.executable,"tools/effetti_quiz_auto.py",n,zitto=True)
    else:
        ex=[]
        if os.path.exists(D+"/effetti.fx"): sh(sys.executable,"tools/calma.py","fx",cart,n,zitto=True); ex=[f"nuovi/{n}.fx"]
        sh("node","tools/eventi.mjs",n,*ex,zitto=True); sh(sys.executable,"tools/mix.py",n,zitto=True)
        j=json.load(open(f"{L}/{n}/mix.json")); gia={x["f"] for x in j["sfx"]}; piu=[dict(x,t=f(x["t"])) for x in M["sfx"] if x["f"] not in gia]   # suoni messi a mano
        if piu: j["sfx"]+=piu; json.dump(j,open(f"{L}/{n}/mix.json","w"),ensure_ascii=False); sh(sys.executable,"tools/mix.py",n,zitto=True); print("suoni a mano:",sorted({x["f"] for x in piu}))
    vuole=set(re.findall(r"\bIM?\[?['\"\.]([a-zA-Z][\w-]{2,})",s)+re.findall(r"\bimg\('([\w-]+)'",s))-{"length","forEach","map"}; ha={os.path.splitext(x)[0] for x in os.listdir(f"{L}/{n}/assets/img")}
    if vuole-ha: print("IMMAGINI DA CONTROLLARE:",sorted(vuole-ha))
    j=json.load(open(f"{L}/{n}/mix.json")); print("PRONTO",n,mon,"durata",M["dur"],"->",j["dur"],"immagini",len(os.listdir(f"{L}/{n}/assets/img")),"effetti",len(j["sfx"]))
elif c=="video":
    n,ru=sys.argv[2:4]; sh("bash","tools/render.sh",n,n,zitto=True)
    sh("ffmpeg","-v","error","-y","-i",f"out/{n}-grezzo.mp4","-c:v","libx264","-preset","veryfast","-crf","20","-maxrate","6M","-bufsize","12M","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-movflags","+faststart",f"out/{n}.mp4",zitto=True)   # una codifica sola: le altre le fa consegna.py
    o=sh(sys.executable,"tools/collaudo.py","misura",n,ru,"voce-pronta",zitto=True); r=json.load(open(f"{L}/{n}/collaudo.json")); print("VIDEO",n,r["durata"],"s",r["parole_al_minuto"],"par/min movimento",r["movimento"],"cambi",r["cambi"],"capite",r["parole_capite"],"DIFETTI",r["difetti"])
    for x in ("-grezzo.mp4","-p.mp4"):
        if os.path.exists(f"{L}/out/{n}{x}"): os.remove(f"{L}/out/{n}{x}")
elif c=="consegna":
    i,cart,n=sys.argv[2:5]; p=presa(i); q=p["quartiere"]; sh(sys.executable,"tools/collaudo.py","voto",n,*sys.argv[5:])
    if not json.load(open(f"{L}/{n}/collaudo.json"))["passa"]: sys.exit("NON PASSA")
    b=f"nuovo-{q}"; subprocess.run(["git","-C",R,"fetch","-q","--depth","1","origin",b],check=True); d=json.loads(subprocess.run(["git","-C",R,"show",f"FETCH_HEAD:{i}.json"],capture_output=True,check=True).stdout)
    t=f"/tmp/didascalia-{n}.txt"; open(t,"w").write(d["didascalia"]); sh(sys.executable,"tools/consegna.py",n,q,i,t,d["variante"],"si")
    NR={"perche":"Perché…?","vip":"I VIP del quartiere","chi-era":"Chi era?","il-quizzone":"Il Quizzone","quizzone":"Il Quizzone","scritto-qui":"Scritto qui"}
    if subprocess.run(["git","-C",G,"pull","-q","--rebase"],capture_output=True).returncode: subprocess.run(["git","-C",G,"rebase","--abort"]); sys.exit("magazzino non allineato: guardare")
    sh(sys.executable,"tools/salva.py",n,cart,NR.get(p["rubrica"],p["rubrica"]),p["titolo"],os.environ.get("NOTA_VOCE","stessa lettura, ritmo calmo"))
    import shutil
    for a,z in ((f"{L}/{n}/collaudo.json","collaudo.json"),(f"{L}/nuovi/{n}.fx","effetti.fx"),(t,"didascalia.txt")):
        if os.path.exists(a): shutil.copy(a,f"{F}/reel/{cart}/{z}")
    g=lambda *a:subprocess.run(["git","-C",R,*a],capture_output=True,text=True); g("add","formati-nuovi/reel/"+cart); g("commit","-qm",os.environ.get("NOTA_VOCE","ritmo calmo")+": "+cart); g("pull","-q","--rebase"); print(g("push","-q").stderr or "salvato",i)
