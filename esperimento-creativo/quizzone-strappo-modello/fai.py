"""fai.py <scheda.json> [voce|prova|render|tutto] : dal foglio dati al reel «Lo strappo» del Quizzone.
Passi: 1 voce (Gemini, solo se manca; regola e chiusura si riusano), 2 tempi calcolati dalla voce, 3 immagine a retino,
4 suoni e montaggio audio, 5 pagina HyperFrames, 6 fogli di prova, 7 render e didascalia."""
import sys, json, os, re, shutil, subprocess, unicodedata, difflib
Q=os.path.dirname(os.path.abspath(__file__)); L=os.path.dirname(Q); V=f"{L}/voci"; MAG="/home/claude/da-vicino-materiali"; os.chdir(Q)
S=json.load(open(sys.argv[1])); passo=sys.argv[2] if len(sys.argv)>2 else "tutto"; ID=S["id"]; B=f"{Q}/build/{ID}"; nome=f"strappo-{ID}"
sh=lambda *a,**k: subprocess.run(a,check=True,**k)
INT=re.compile(r"^(Primo strappo|Secondo|Terzo|Quarto|Ultimo strappo): ")
def controlla():
    e=[]
    if len(S["indizi"])!=5: e.append("servono 5 indizi")
    if sorted(i["posto"] for i in S["indizi"])!=list("ABCDE"): e.append("i posti A B C D E vanno usati una volta ciascuno")
    n=unicodedata.normalize("NFD",(S["nome"]["parola"]).lower()); 
    for k,i in enumerate(S["indizi"]):
        if not INT.match(i["voce"]): e.append(f"indizio {k+1}: la frase deve cominciare con Primo strappo / Secondo / Terzo / Quarto / Ultimo strappo")
        if len(i["voce"].split())>13: e.append(f"indizio {k+1}: più di 13 parole")
        for w in S["nome"].get("vietate",[S["nome"]["parola"]]):
            if w.lower() in (i["voce"]+" ".join(map(str,i["scritte"]))).lower(): e.append(f"indizio {k+1}: contiene la risposta «{w}»")
    if len(S["nome"]["parola"])>9: e.append("nome troppo lungo per il manifesto (massimo 9 lettere; il resto va in «sopra»)")
    if not S["apertura"].lower().startswith("quartiere "): e.append("la prima frase deve cominciare con «Quartiere …»")
    if not S["testata"].upper().startswith("QUARTIERE"): e.append("la testata deve dire «QUARTIERE …»")
    if not S.get("fonti"): e.append("mancano le fonti")
    if not S["raddoppio"].get("risposta"): e.append("manca la risposta del raddoppio per la didascalia")
    if e: sys.exit("SCHEDA NON VALIDA\n- "+"\n- ".join(e))
def norm(s): return re.sub(r"[^a-z0-9 ]","","".join(c for c in unicodedata.normalize("NFD",s.lower()) if unicodedata.category(c)!="Mn"))
def voce():
    righe=[S["apertura"]]+[i["voce"] for i in S["indizi"]]+[S["nome"]["voce"],S["raddoppio"]["voce"]]
    if os.path.exists(f"{V}/{nome}.wav") and open(f"{V}/{nome}.txt").read().strip()=="\n".join(righe): print("voce già pronta")
    else:
        open(f"{V}/{nome}.txt","w").write("\n".join(righe)+"\n"); st=open(f"{V}/quiz.stile").read().replace("I Beatles!",S["nome"]["voce"]).replace("E sotto i Beatles…"," ".join(S["raddoppio"]["voce"].split()[:3])); open(f"{V}/{nome}.stile","w").write(st)
        sh("python3",f"{L}/tools/tts.py",nome,S.get("lettore","Puck"))
    r=subprocess.run(["python3",f"{L}/tools/align.py",f"{nome}::{S.get('glossario','')}"],capture_output=True,text=True,check=True).stdout; sent=norm(" ".join(r.split("\n")[1:])); att=norm(" ".join(righe)); print("sentito:",sent); print("somiglianza",round(difflib.SequenceMatcher(None,att.split(),sent.split()).ratio(),3))
    sh("python3",f"{L}/tools/cut.py",nome,str(S.get("velocita",1.06)))
def tempi():
    R=json.load(open(f"{V}/{nome}/righe.json")); F=json.load(open(f"{V}/quiz/righe.json")); W=lambda r,p,n=0:[w[1] for w in r["parole"] if norm(w[0]).startswith(p)][n]
    vo=[]; t=.1; vo.append((nome,0,t)); spia=t+W(R[0],"manifesto")-.16; t+=R[0]["dur"]+.07; regola=t; vo.append(("quiz",1,t)); angolo=t+F[1]["dur"]-.72; t+=F[1]["dur"]+.32
    st=[]
    for k in range(5): st.append(round(t-.07,3)); vo.append((nome,1+k,t)); t+=R[1+k]["dur"]+.40
    t+=.42; T6=round(t+W(R[6],norm(S["nome"]["ancora"]))-.22,3); vo.append((nome,6,t)); t+=R[6]["dur"]+1.05; vo.append((nome,7,t)); r8=R[7]
    sotto=t+W(r8,"altro")-.63; quale=t+W(r8,norm(S["raddoppio"]["ancora"]))-.05; radd=t+W(r8,"raddoppi")-.04; t+=r8["dur"]+.22; fine=t; vo.append(("quiz",9,t)); nuovo=t+W(F[9],"lunedi")-.17; dur=round((t+F[9]["dur"]+.2)*30)/30
    T=dict(dur=round(dur,4),spia=round(spia,3),regola=round(regola,3),angolo=round(angolo,3),strappi=st,nome=T6,sotto=round(sotto,3),quale=round(quale,3),raddoppi=round(radd,3),fine=round(fine,3),nuovo=round(nuovo,3),battuta=0,invito=[round(T6+1.0,3),round(min(T6+5.2,quale-.7),3)])
    X=lambda f,t,g,**k:dict(f=f,t=round(t,3),g=g,**k); fx=[X("carta.wav",.05,-14),X("strappo1.wav",spia-.04,-5),X("botto.wav",regola+.30,-7),X("tuffo.wav",angolo,-13)]
    for k,a in enumerate(st): fx+=[X(f"strappo{[0,2,3,0,2][k]}.wav",a-.02,-2,rate=[1,1,1,.92,.95][k]),X(f"nota{[3,2,1,0,0][k]}.wav",a+.18,-11,rate=[1,1,1,1,.8][k])]
    fx+=[X("riser.wav",T6-1.5,-9,dur=1.5),X("strappo1.wav",T6-.04,0,rate=.9),X("strappo3.wav",T6,-3),X("botto.wav",T6+.04,-2),X("chi-era-applausi-all-opera-01.mp3",T6+.09,-5,dur=3.0,fout=1.6),X("blob2.wav",T["invito"][0],-10),X("strappo0.wav",sotto-.03,0,rate=.8),X("strappo2.wav",sotto+.2,-2,rate=.8),X("tonfo.wav",sotto+1.4,-9),X("scricchio.wav",quale,-12),X("botto.wav",radd-.04,-7),X("chi-era-moneta-nel-sacco-01.mp3",radd+.01,-10,dur=1)]
    fx+=[X(f"blob{i%4}.wav",fine+.1+i*.085,-9) for i in range(6)]+[X("botto.wav",fine+.75,-11),X("carta.wav",nuovo-.02,-5,rate=.7),X("vento.wav",nuovo+.03,-14,dur=1.1),X("tonfo.wav",nuovo+1.0,-4),X("carta.wav",nuovo+1.03,-9)]
    M=dict(dur=T["dur"],target=-14.5,duck=-6,fine=.1,voce=[dict(n=n,r=r,t=round(t,3)) for n,r,t in vo],musica=[dict(f=S.get("musica","vip-swing-swing-01.mp3"),t=0,g=-3,da=S.get("musica_da",1.14),fin=.02,fout=.3)],musica_buchi=[[round(T6-1.36,2),T6,-12],[round(sotto-.05,2),round(sotto+.55,2),-8]],sfx=fx)
    return T,M
def retino(src,dst,crop,scuro="#1b2c56"):
    import cv2, numpy as np
    im=cv2.imread(src); h,w=im.shape[:2]; x0,y0,x1,y1=[int(v*k) for v,k in zip(crop,(w,h,w,h))]; im=im[y0:y1,x0:x1]; h,w=im.shape[:2]; r=250/293
    if w/h>r: c=int(h*r); o=int((w-c)*.5); im=im[:,o:o+c]
    else: c=int(w/r); o=int((h-c)*.5); im=im[o:o+c]
    g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY); g=cv2.resize(g,(1000,1172),interpolation=cv2.INTER_CUBIC if g.shape[1]<1000 else cv2.INTER_AREA); g=cv2.createCLAHE(2.5,(4,4)).apply(g); g=cv2.GaussianBlur(g,(0,0),2).astype(np.float32)/255; a,b=np.percentile(g,2),np.percentile(g,98); g=np.clip((g-a)/(b-a),0,1)
    y,x=np.mgrid[0:g.shape[0],0:g.shape[1]].astype(np.float32); p=8.5; q=np.pi/4; s=(np.cos((x*np.cos(q)+y*np.sin(q))*2*np.pi/p)+np.cos((-x*np.sin(q)+y*np.cos(q))*2*np.pi/p))/4+.5
    m=cv2.GaussianBlur(np.clip((g-s*.92-.02)*9+.5,0,1),(0,0),.7); al=((1-m)*255).astype(np.uint8); R,G,Bb=[int(scuro[i:i+2],16) for i in (1,3,5)]; cv2.imwrite(dst,np.dstack([np.full_like(al,Bb),np.full_like(al,G),np.full_like(al,R),al]))
def monta():
    shutil.rmtree(B,ignore_errors=True); shutil.copytree(f"{Q}/modello",B); T,M=tempi(); json.dump(M,open(f"{B}/mix.json","w"),ensure_ascii=False,indent=1); sh("python3",f"{L}/tools/mix2.py",B)
    I=S["immagine"]; retino(f"{MAG}/immagini/{I['file']}",f"{B}/assets/luogo.png",I.get("ritaglio",[0,0,1,1]),S["colori"].get("scuro","#1b2c56"))
    D=dict(t=T,testata=S["testata"],copertina=S["copertina"],colori=S["colori"],nome=S["nome"],raddoppio={k:v for k,v in S["raddoppio"].items() if k!="risposta"},ordine=[i["posto"] for i in S["indizi"]],posti={i["posto"]:(dict(righe=i["scritte"],icona=i.get("icona"),quante=i.get("quante")) if i["posto"]=="C" else i["scritte"]) for i in S["indizi"]},cifre=S.get("cifre",{}),seme=S.get("seme",2))
    open(f"{B}/assets/scheda.js","w").write("window.SCHEDA="+json.dumps(D,ensure_ascii=False)+";")
    h=open(f"{B}/index.html").read()
    for k,v in {"TITOLO":S["pagina"],"DUR":T["dur"],"PAGINA":S["pagina"].upper(),"ACCOUNT":S["account"],"INVITO":S.get("invito","un quiz sul tuo quartiere ogni settimana"),"FOGLIO":S["colori"]["foglio"],"SFONDO":S["colori"].get("muro",["#1b525b"])[0]}.items(): h=h.replace("{{%s}}"%k,str(v))
    open(f"{B}/index.html","w").write(h); r=subprocess.run(["npx","hyperframes@0.10.15","lint","."],cwd=B,capture_output=True,text=True,env={**os.environ,"HYPERFRAMES_NO_TELEMETRY":"1"}).stdout; print([x for x in r.split("\n") if "error" in x]); print("durata",T["dur"],T); return T
def prova(T):
    a=T["strappi"]; sh("node",f"{L}/tools/scatti.mjs",B,f"/tmp/prova-{ID}.jpg",*[str(round(x,2)) for x in (0,T["spia"]+.6,T["regola"]+.9,*[z+1.3 for z in a],T["nome"]-.15,T["nome"]+.9,T["nome"]+1.9,T["sotto"]+.35,T["quale"]-.8,T["quale"]+.5,T["raddoppi"]+.3,T["fine"]+1.1,T["nuovo"]+.45,T["dur"]-.02)],stdout=subprocess.DEVNULL)
def didascalia():
    r=S["raddoppio"]; n=f"{S['pagina'].replace(' ','').replace('-','')}davicino"; return f"""{S['didascalia']}

Quanti punti hai fatto? Scrivili nei commenti. E il raddoppio: {r['domanda']}

Fonti: {S['fonti']}.
Immagini: {S['immagine']['credito']}.

#{n} #ilquizzone #roma #quiz

Risposta del raddoppio: {r['risposta']}
"""
def render():
    sh("bash",f"{L}/tools/render.sh",f"strappo/build/{ID}",nome); sh("bash",f"{L}/tools/finisci.sh",nome,"0.1",f"{B}/assets/mix.wav"); sh("bash",f"{L}/tools/foglio.sh",f"{L}/out/{nome}.mp4",f"/tmp/foglio-{ID}.jpg","10","4"); open(f"{L}/out/{nome}.txt","w").write(didascalia())
controlla()
if passo in("voce","tutto"): voce()
if passo in("prova","monta","tutto"): prova(monta())
if passo in("render","tutto"): render()
