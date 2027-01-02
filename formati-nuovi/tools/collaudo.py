"""collaudo.py : l'esame di un reel finito, prima della consegna (Riccardo, 28/12: «alla fine della produzione di ogni reel ripassare sul reel e controllare che la qualità sia almeno di un livello alto, se no rifarlo»).
  misura <n> <rubrica> [voce-pronta]   misura il video finito out/<n>.mp4 e scrive i due fogli da guardare: out/<n>-inizio.jpg (i primi 5 secondi) e out/<n>-foglio.jpg
  voto <n> gancio=4 chiarezza=4 disegno=4 ritmo=4 fatti=5 finale=4 "nota"    il voto da 1 a 5 di chi riguarda il reel come se non l'avesse fatto
Passa solo se le misure sono a posto e ogni voto e' almeno 4. Per le pagine nuove consegna.py non accetta un reel senza esame passato."""
import json,os,re,subprocess,sys,unicodedata,datetime
L="/home/claude/lab"; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
VOCI=("gancio","chiarezza","disegno","ritmo","fatti","finale")
SOGLIE={"il-quizzone":dict(dur=(34,68),mov=2.2,cambi=11,segui=(.25,.60)),"una-e-falsa":dict(dur=(34,68),mov=2.2,cambi=11,segui=(.18,.60)),
        "perche":dict(dur=(34,68),mov=5.5,cambi=33,segui=(.33,.60)),"scritto-qui":dict(dur=(34,68),mov=5,cambi=30,segui=(.33,.60)),"*":dict(dur=(34,68),mov=6,cambi=35,segui=(.33,.60))}
N=lambda s:re.sub(r"[^a-z0-9 ]"," ","".join(c for c in unicodedata.normalize("NFD",s.lower()) if unicodedata.category(c)!="Mn")).split()
def pillola(f):
    """quando si vede l'invito a seguire: il rosso pieno della pillola in alto al centro"""
    import cv2,numpy as np
    c=cv2.VideoCapture(f); fps=c.get(cv2.CAP_PROP_FPS) or 30; k=max(1,round(fps/4)); i=0; T=[]
    while c.grab():
        if i%k==0:
            _,q=c.retrieve(); s=q.shape[1]/1080; rosso=lambda a,b:(np.abs(q[int(a*s):int(b*s),int(380*s):int(700*s)].astype(int)-np.array([30,42,212])).max(axis=2)<34).mean()
            if rosso(300,396)>.42 or rosso(425,560)>.42: T.append(i/fps)   # piccola in alto, o grande sotto «ma prima…"
        i+=1
    G=[]
    for t in T:
        if G and t-G[-1][1]<.6: G[-1][1]=t
        else: G.append([t,t])
    return [g for g in G if 1.8<=g[1]-g[0]<=8]
def misura(n,rub,pronta=False):
    import cv2,numpy as np,misura_stile as M
    f=f"{L}/out/{n}.mp4"; S=SOGLIE.get(rub,SOGLIE["*"]); D=float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f],capture_output=True,text=True).stdout); E=[]; r=dict(nome=n,rubrica=rub,durata=round(D,1),quando=datetime.datetime.now().isoformat(timespec="minutes"))
    r.update(M.movimento(f)); r.update(M.volume(f))
    if pronta: S=dict(S,mov=S["mov"]*.88,cambi=S["cambi"]*.88)   # reel rimontati con il ritmo calmo: stesse scene, piu' tempo per guardarle
    if not S["dur"][0]<=D<=S["dur"][1]: E.append(f"dura {D:.0f} s: deve stare tra {S['dur'][0]} e {S['dur'][1]}")
    if r["movimento"]<S["mov"]: E.append(f"movimento {r['movimento']}: almeno {S['mov']}, scene piu' vive")
    if r["cambi"]<S["cambi"]: E.append(f"cambi grandi {r['cambi']}%: almeno {S['cambi']}%, piu' passaggi di scena")
    if r["movimento"]>12.5 or r["cambi"]>75: E.append(f"troppo agitato (movimento {r['movimento']}, cambi {r['cambi']}%): ritmo vivo ma non ansioso, al massimo 12,5 e 75%; scritte ferme il tempo di leggerle, telecamera piu' dolce")
    if r["fermo"]>6 or r["fermo_piu_lungo_s"]>1.5: E.append(f"fermo {r['fermo']}% (tratto piu' lungo {r['fermo_piu_lungo_s']} s): mai oltre 1,5 s")
    if abs(r["lufs"]+14.5)>.8: E.append(f"volume {r['lufs']}: va a -14,5")
    # i primi secondi: qualcosa si muove, la voce parte subito, la prima frase e' breve
    c=cv2.VideoCapture(f); c0=[]
    for t in np.arange(0,5.01,.2):
        c.set(cv2.CAP_PROP_POS_MSEC,float(t)*1000); ok,q=c.read()
        if ok: c0.append(cv2.GaussianBlur(cv2.cvtColor(cv2.resize(q,(135,240)),cv2.COLOR_BGR2GRAY),(5,5),0))
    a=[float(np.mean(cv2.absdiff(x,y))) for x,y in zip(c0,c0[1:])]; r["inizio_movimento"]=round(float(np.mean(a[:15])),1)
    if r["inizio_movimento"]<(1.5 if S["mov"]<3 else 3.5): E.append(f"i primi 3 secondi si muovono poco ({r['inizio_movimento']}): serve un colpo d'occhio subito")
    # 2/1/2027: il fatto d'apertura finisce ai due punti, se prima ci sono almeno 9 parole (Di Veroli: «…danza classica: è cresciuto…»)
    m=json.load(open(f"{L}/{n}/mix.json")); R=json.load(open(f"{L}/voci/{m['voce'][0]['n']}/righe.json")); v=m["voce"][0]; w=R[v["r"]]["parole"]; r["voce_da"]=round(w[0][1]+v["t"],2); _k=next((k for k,x in enumerate(w) if k>=8 and x[0][-1:] in ":;"),len(w)-1); r["prima_frase_fino_a"]=round(w[_k][2]+v["t"],2); r["prima_frase"]=R[v["r"]]["testo"]; r["ultima_frase"]=R[m["voce"][-1]["r"]]["testo"]
    if r["voce_da"]>.6: E.append("la voce parte tardi: entro mezzo secondo")
    if r["prima_frase_fino_a"]>(6.8 if pronta else 6.2): E.append(f"la prima frase finisce a {r['prima_frase_fino_a']} s: il fatto che ferma chi scorre va detto entro 5")
    if "?" not in r["ultima_frase"]+R[m["voce"][-2]["r"]]["testo"]: E.append("manca la domanda finale")
    # il passo: deve respirare (Riccardo, 29/12, 0:40: «scorre un po' troppo veloce, sembra aver fretta di finire»)
    I=[(R[y["r"]]["testo"],R[y["r"]]["parole"][0][1]+y["t"],R[y["r"]]["parole"][-1][2]+y["t"],len(R[y["r"]]["parole"])) for y in m["voce"]]; r["parole_al_minuto"]=round(sum(i[3] for i in I)/(I[-1][2]-I[0][1])*60); H=[z[1]-q[2] for q,z in zip(I,I[1:])]; r["pausa_media_s"]=round(sum(H)/len(H),2)
    if r["parole_al_minuto"]>(152 if pronta else 148): E.append(f"va di fretta: {r['parole_al_minuto']} parole al minuto, al massimo 148. Voce con cut.py «calma», pause di nuovo.py, mai tagliare il racconto per starci dentro")
    if r["pausa_media_s"]<.5: E.append(f"tra una riga e l'altra passano in media solo {r['pausa_media_s']} s: almeno mezzo secondo")
    k=[h for q,h in zip(I,H) if re.search(r"\bsegui(ci)?\b",q[0].lower()) and "pagina" in q[0].lower()]
    if k and k[0]<1.3: E.append(f"dopo l'invito a seguire la storia riparte dopo {k[0]:.1f} s: serve una pausa di 1,5 s, il tempo di premere")
    P=pillola(f); r["segui"]=[round(P[0][0],1),round(P[0][0]/D,2)] if P else None
    if not P: E.append("l'invito a seguire la pagina non si vede")
    elif not any(S["segui"][0]<=p[0]/D<=S["segui"][1] for p in P): E.append(f"l'invito a seguire e' al {P[0][0]/D:.0%} del reel: va verso meta' ({S['segui'][0]:.0%}-{S['segui'][1]:.0%})")
    # l'invito detto a voce tra la domanda e la risposta (Riccardo, 28/12, 23:47)
    X=[(j,R[y["r"]]["testo"],R[y["r"]]["parole"][0][1]+y["t"]) for j,y in enumerate(m["voce"])]; g=[x for x in X if 2<=x[0]<len(X)-2 and re.search(r"\bsegui(ci)?\b",x[1].lower()) and "pagina" in x[1].lower()]
    r["segui_a_voce"]=[g[0][1],round(g[0][2],1),round(g[0][2]/D,2)] if g else None
    if pronta: pass
    elif not g: E.append("manca l'invito a voce a meta' reel: domanda, «Ma prima, segui la nostra pagina!», risposta")
    else:
        j,_,tg=g[0]; ind=3 if rub=="il-quizzone" else 2
        if not any("?" in x[1] for x in X[max(0,j-ind):j]): E.append("l'invito a voce non viene subito dopo una domanda: domanda, invito, risposta")
        if not S["segui"][0]<=tg/D<=S["segui"][1]: E.append(f"l'invito a voce e' al {tg/D:.0%} del reel: va verso meta' ({S['segui'][0]:.0%}-{S['segui'][1]:.0%})")
        if P and not any(-.4<=p[0]-tg<=1.1 for p in P): E.append(f"la pillola non parte con la voce (voce {tg:.1f} s, pillola {P[0][0]:.1f} s): segui = inizio della frase, prima:1")
    try:   # si riascolta il video finito, musica compresa: le parole del testo ci sono tutte?
        from faster_whisper import WhisperModel; import difflib
        x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout,np.float32).copy(); s,_=WhisperModel("small",device="cpu",compute_type="int8",cpu_threads=2).transcribe(x,language="it",beam_size=3); t=N(" ".join(q.text for q in s)); z=N(" ".join(R[y["r"]]["testo"] for y in m["voce"])); r["parole_capite"]=round(difflib.SequenceMatcher(None,z,t,autojunk=False).ratio(),2)
        if r["parole_capite"]<.8: E.append(f"riascoltando il video si capisce solo il {r['parole_capite']:.0%} delle parole: musica troppo alta o voce rovinata")
    except Exception as e: r["parole_capite"]=None; print("(riascolto non riuscito:",e,")")
    subprocess.run(["ffmpeg","-v","error","-y","-t","5","-i",f,"-vf","fps=2,scale=300:-1,tile=5x2:padding=6","-frames:v","1",f"{L}/out/{n}-inizio.jpg"]); subprocess.run(["bash",f"{L}/tools/foglio.sh",f,f"{L}/out/{n}-foglio.jpg","8","3"])
    r["difetti"]=E; r["passa"]=False; json.dump(r,open(f"{L}/{n}/collaudo.json","w"),ensure_ascii=False,indent=1); print(json.dumps(r,ensure_ascii=False,indent=1))
    print("\nMISURE A POSTO." if not E else "\nDA CORREGGERE:\n- "+"\n- ".join(E)); print(f"Adesso guardare con Read out/{n}-inizio.jpg e out/{n}-foglio.jpg, poi: collaudo.py voto {n} "+" ".join(k+"=…" for k in VOCI)+" \"nota\"")
def voto(n,A):
    p=f"{L}/{n}/collaudo.json"; r=json.load(open(p)); V={k:int(v) for k,v in (x.split("=") for x in A if re.fullmatch(r"[a-z]+=[1-5]",x))}; assert set(V)==set(VOCI),"servono tutti i voti: "+", ".join(VOCI)
    r["voti"]=V; r["nota"]=next((x for x in A if not re.fullmatch(r"[a-z]+=[1-5]",x)),""); b=[k for k,v in V.items() if v<4]; r["passa"]=not b and not r["difetti"]; json.dump(r,open(p,"w"),ensure_ascii=False,indent=1)
    print("PASSA: si consegna" if r["passa"] else "DA RIFARE: "+"; ".join(r["difetti"]+[f"{k} sotto 4" for k in b]))
if __name__=="__main__":
    a=sys.argv[1:]
    if a[:1]==["misura"]: misura(a[1],a[2],"voce-pronta" in a)
    elif a[:1]==["voto"]: voto(a[1],a[2:])
    else: print(__doc__)
