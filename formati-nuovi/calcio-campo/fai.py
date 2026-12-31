"""fai.py : «Tutti al campo» nel formato «Ve la buco!», guidato da una scheda con 1, 2 o 3 partite.
  python3 fai.py testo  <scheda.json>   battute di Nannina (voci/<voce>.txt, .personaggio, .stile) da dire con live.py
  python3 fai.py ragazzino              battute di Mirko, una volta sola per tutte le puntate
  python3 fai.py fisse                  battute fisse di Nannina, una volta sola: poi ogni settimana si registrano solo le partite
  python3 fai.py monta  <scheda.json>   cartella /home/claude/lab/<nome>  (PROVA=1: voci mute con tempi stimati)
Scheda: {"nome","quartiere","apertura","voce","partite":[{"giorno":"domenica 10","ore":"11:30","casa","ospite","via","casa_detta","ospite_detto","via_detta"}],"categoria":"di Promozione"}"""
import json,re,sys,os,shutil,glob,subprocess,hashlib,datetime as dt
Q=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,f"{Q}/../weekend"); import fai as W
L=W.L; V=W.V; A=json.load(open(f"{Q}/aperture.json",encoding="utf8")); CO=json.load(open(f"{Q}/cortili.json",encoding="utf8")); MA="/home/claude/da-vicino-materiali"
H="mezzanotte una due tre quattro cinque sei sette otto nove dieci undici dodici".split(); MI={0:"",5:"e cinque",10:"e dieci",15:"e 'n quarto",20:"e venti",30:"e mezza",35:"e trentacinque",40:"e quaranta",45:"e tre quarti",50:"e cinquanta"}
def ora(s):
    h,m=map(int,s.split(":")); h=h if h<13 else h-12; return (("mezzogiorno" if h==12 else H[h])+" "+MI[m]).strip()
maiu=lambda x:x[0].upper()+x[1:]
scritto=lambda s:re.sub(r"\{([^|{}]*)\|[^{}]*\}",r"\1",s)   # {scritto|detto}: sullo schermo
sd=lambda p,a,b:'{'+p[a]+'|'+p[b]+'}' if p.get(b) and p[b]!=p[a] else p[a]   # nei sottotitoli il nome scritto, nella voce quello detto
plur=lambda x,q: x.replace("nun è","nun so'") if q in A.get("plurale",[]) else x   # due quartieri insieme (Riccardo, 31/12)
def battute(S):
    q=A["quartieri"][S["quartiere"]]; a=[plur(x,S["quartiere"]).replace("{Q}",q[1]).replace("{A}",q[2]) for x in A["aperture"][S["apertura"]]]; P=S["partite"]; n=len(P); gg=[p["giorno"].split()[0] for p in P]; uno=len(set(gg))==1
    cs={1:"ce sta 'na partita.",2:"ce so' du' partite.",3:"ce so' tre partite."}[n]; R=[("aho",a[0]),("n2",a[1]),("n4",a[3]),("campo",a[5]),("giorno",(gg[0].capitalize() if uno else "'Sto fine settimana")+", "+cs)]
    for i,p in enumerate(P):
        o=ora(p["ore"]); al=("A " if o.startswith("mezz") else "All'" if o.startswith("una") else "Alle "); d="" if uno or (i and gg[i]==gg[i-1]) else gg[i].capitalize()+", "
        st=i and gg[i]==gg[i-1] and p["ore"]==P[i-1]["ore"]; t=(d+(al.lower() if d else "") if d else (("E sempre " if i==n-1 else "Sempre ")+al.lower() if st else "E "+al.lower() if i==n-1 and n>1 else "")); t=t+(o if t else o.capitalize()); mo=re.match(r"^(.*?)(\{?)$",t)
        R.append((f"p{i+1}",t.replace(o if o in t else o.capitalize(),"{"+p["ore"]+"|"+(o if o in t else o.capitalize())+"}")+f". {sd(p,'casa','casa_detta')}, {sd(p,'ospite','ospite_detto')}. {maiu(p.get('via_detta',p['via']))}."))
    c=A["chiusa"]["n1" if n==1 else "n"]; return a,R+[("fila",c[0]),("quale",c[1])]
VK="cm-ragazzino"
MUS=[("vip-pianoforte-giocoso-01.mp3",1.07),("vip-swing-giocoso-02.mp3",.35),("vip-swing-giocoso-01.mp3",.53),("vip-mandolino-giocoso-01.mp3",1.70),("vip-jazz-giocoso-01.mp3",1.09)]   # si alternano fra quartieri e settimane; il secondo numero e' l'attacco
# Le battute fisse di Nannina si registrano UNA volta e si riusano sempre: quelle uguali per tutti (cm-nonna) e «<quartiere> nun e' 'no stadio!» (cm-nonna-stadio).
# Ogni settimana resta da registrare solo «chi gioca, a che ora, dove». Finche' le fisse non ci sono, la voce della settimana le contiene tutte come prima.
BANCA=["cm-nonna","cm-nonna-stadio"]
def frasi_n(v):
    if v=="cm-nonna":
        F=["Ahó!",A["aperture"]["stadio"][3],"Ar campo!"]+[g+", "+c for g in("Venerdì","Sabato","Domenica","'Sto fine settimana") for c in("ce sta 'na partita.","ce so' du' partite.","ce so' tre partite.") if not(g[0]=="'" and "sta" in c)]
        for c in("n1","n"): F+=[x for x in A["chiusa"][c] if x not in F]
        return F
    a=A["aperture"]["stadio"][1]; return [plur(a,k).replace("{Q}",q[1]).replace("{A}",q[2]) for k,q in A["quartieri"].items()]
def banca(): return [b for b in BANCA if os.path.exists(f"{Q}/../voci/{b}.json")]
def frasi_k(): 
    F=[]; [F.append(x) for a in A["aperture"].values() for x in(a[2],a[4]) if x not in F]; return F+[A["chiusa"]["k"]]

def monta(S):
    pr="prova-" if os.environ.get("PROVA") else ""; W.VN=pr; n=S["nome"]; D=f"{L}/{n}"; os.makedirs(f"{D}/assets/font",exist_ok=True); os.makedirs(f"{D}/assets/img",exist_ok=True); X=W.Voci(); q=A["quartieri"][S["quartiere"]]; a,R=battute(S); RD=dict(R); P=S["partite"]; N=len(P)
    mix=[]; T={}; PA={}; t=.42; pi=W.piatto; ba=[] if pr else banca()
    def m(k,testo,g,rag=False):
        nonlocal t; x_=pi(W.detto(testo)); vo=VK if rag else next((b for b in ba if any(W.norm(q["testo"])==W.norm(x_) for q in X.righe(b))),S["voce"]); r,z=X.trova(vo,x_); w0=z["parole"][0][1]; T[k]=round(t,3); mix.append(dict(n=pr+vo,r=r,t=round(t-w0+.02,3),g=-2.5 if rag else 1,**(dict(fx="cortile") if rag else {}))); PA[k]=[[w,round(t+.02+x-w0,3),round(t+.02+y-w0,3)] for w,x,y in z["parole"]]; t=PA[k][-1][2]+g
    m("aho",RD["aho"],.03); m("n2",RD["n2"],.08); m("k1",a[2],.10,1); m("n4",RD["n4"],.12); m("k2",a[4],.16,1); m("campo",RD["campo"],.14); m("giorno",RD["giorno"],.16)
    for i in range(N): T[f"f{i+1}"]=round(t,3); t+=.10; m(f"p{i+1}",RD[f"p{i+1}"],.14 if i<N-1 else .26); t=max(t,T[f"f{i+1}"]+(3.6 if N>1 else 5.5))
    m("k3",A["chiusa"]["k"],.12,1); m("fila",RD["fila"],.12); m("quale",RD["quale"],.55 if N<3 else .35); T["palla"]=round(t,3); DUR=round(round((t+.42)*30)/30,4)
    did=[]
    for k in ["giorno"]+[f"p{i+1}" for i in range(N)]+["k3","fila","quale"]:
        tok=re.findall(r"\{[^{}]*\}[,.;:!?]*|\S+",RD[k] if k in RD else A["chiusa"]["k"]); j=0
        for x in tok:
            z=re.match(r"\{([^|{}]*)\|([^{}]*)\}([,.;:!?]*)",x); c=len(z[2].split()) if z else 1; did.append([z[1]+z[3] if z else x,PA[k][j][1],PA[k][min(j+c,len(PA[k]))-1][2]]); j+=c
    pp=[]
    for i,p in enumerate(P):
        k=f"p{i+1}"; w=[W.norm(x) for x in pi(W.detto(RD[k])).split()]; ca=len(p.get("casa_detta",p["casa"]).split()); os_=len(p.get("ospite_detto",p["ospite"]).split()); vi=len(p.get("via_detta",p["via"]).split()); i0=len(w)-vi-os_-ca
        pp.append(dict(ore=p["ore"],giorno=p["giorno"],a=p["casa"],b=p["ospite"],via=p["via"],t=T[f"f{i+1}"],ta=PA[k][i0][1],tb=PA[k][i0+ca][1]))
    co={**CO[S["quartiere"]],**S.get("cortile",{})}; sett=(dt.date.fromisoformat(S["esce"])-dt.date(2027,1,8)).days//7 if S.get("esce") else 0   # il cortile e' del quartiere; ogni settimana cambiano cielo, lato, inquadratura, vetro e fogli
    w=sett%4; co.update(sp=co["sp"]^(w%2),zo=[1,1.12,1.3,1.2][w],zx=[0,34,-46,60][w],cx=[co["cx"],1080-co["cx"],co["cx"]-60,1140-co["cx"]][w],cy=co["cy"]+[0,-50,40,-20][w],seme=co["seme"]+sett*3,sca=co["sca"]*[1,-1,1,-1][w] or [0,40,-40,34][w],carte=co["carte"][w%3:]+co["carte"][:w%3])
    mu,mda=(S["musica"],S.get("musica_da",0)) if S.get("musica") else MUS[(list(CO).index(S["quartiere"])+sett)%len(MUS)]
    ago="n2" if S["apertura"]=="buco" else "n4"   # dove dice «v'a buco!»: li' esce il ferro da calza
    piano=dict(dur=DUR,q=q[0],handle=q[3],T=T,ago=ago,ult=PA[ago][-1][1],fine={k:v[-1][2] for k,v in PA.items()},conta=PA["giorno"][min(1,len(PA["giorno"])-1)][1],urli={k:scritto(x) for k,x in zip(("aho","n2","k1","n4","k2"),a)},data=S["data"],etichetta=("1 partita" if N==1 else f"{N} partite")+(" "+S["categoria"] if S.get("categoria") else " in casa"),partite=pp,did=did,cortile={k:v for k,v in co.items() if k!="cielo"},cielo=S.get("cielo",(co["cielo"]+sett)%4))
    open(f"{D}/assets/piano.js","w").write("window.PIANO="+json.dumps(piano,ensure_ascii=False)+";")
    e=lambda f,t,g,**k:dict(f=f if f.endswith("wav") else f"esperimento-{f}-01.mp3",t=round(max(0,t),3),g=g,**k)
    fx=[e("vetro",.03,1),e("pallonata",.03,0),e("gomma",.62,-13),e("sassi",.4,-15),e("rondini",1.5,-17),e("blob-03.wav",.12,-12),e("vento-01.wav",T[ago]-.1,-13,dur=.5),e("nota-03.wav",PA[ago][-1][1],-14,rate=1.5),e("vento-01.wav",T["campo"]-.08,-11,dur=.5),e("botto-01.wav",T["campo"]+.05,-4),e("tonfo-01.wav",T["campo"]+.05,-6),e("boato",T["campo"]+.05,-13)]
    for i in range(N): f=T[f"f{i+1}"]; fx+=[e("carta-01.wav",f-.16,-9,rate=1.1),e("manata",f,0),e("scotch",f+.22,-12),e("botto-01.wav",f+.01,-12)]
    fx+=[e("boato",T["fila"]+.45,-9),e("blob-01.wav",T["fila"]+.35,-8)]+[e("tic-01.wav",T["quale"]+.15+i*.22,-9,rate=.8+.15*i) for i in range(N)]+[e("vento-01.wav",T["palla"]-.12,-3,dur=.55,rate=.9),e("riser-01.wav",T["palla"]-.5,-13,da=.7,dur=.85)]
    json.dump(dict(dur=DUR,target=-14.5,fine=.03,voce=mix,musica=[dict(f=mu,t=T["campo"]+.02,g=-3,da=mda,fin=.02,fout=.06)],musica_buchi=[[T["palla"]-.02,DUR,-14]],sfx=sorted(fx,key=lambda s:s["t"])),open(f"{D}/mix.json","w"),ensure_ascii=False,indent=1)
    for f in glob.glob(f"{L}/kit/font/*.woff2"):
        if re.search("bangers|permanent|caveat|bricolage|oswald|instrument",f): shutil.copy(f,f"{D}/assets/font/")
    shutil.copy("/home/claude/da-vicino-macchina/perche/kit/gsap.min.js",f"{D}/assets/"); shutil.copy(f"{L}/kit/lab.js",f"{D}/assets/"); shutil.copy(f"{Q}/modello/scena.js",f"{D}/scena.js"); shutil.copy(sys.argv[2],f"{D}/scheda.json"); shutil.copy(W.locale("immagini/esperimento-bocca-m3.webp"),f"{D}/assets/img/mano.webp"); shutil.copy(W.locale("immagini/esperimento-nonna-pugno.webp"),f"{D}/assets/img/pugno.webp")
    if not os.path.exists(f"{D}/assets/grana.png"):
        import numpy as np; from PIL import Image
        Image.fromarray(np.clip(np.random.default_rng(3).normal(200,34,(960,540)),0,255).astype("uint8")).resize((1080,1920)).convert("RGB").save(f"{D}/assets/grana.png")
    h=open(f"{Q}/modello/index.html",encoding="utf8").read()
    for k,v in dict(DUR=DUR,QUARTIERE=q[0],HANDLE=q[3],TITOLO=f"Tutti al campo · {q[0].title()}").items(): h=h.replace("%"+k+"%",str(v))
    open(f"{D}/index.html","w",encoding="utf8").write(h); subprocess.run([sys.executable,f"{L}/tools/mix.py",D],check=True)
    print(f"{n}: {DUR} s; "+", ".join(f"{k} {v:.1f}" for k,v in T.items())+f"; copertina {T['campo']+.8:.1f}")

def scrivi(nome,righe,chi,de=""):
    open(f"{V}/{nome}.txt","w").write("\n".join(righe)+"\n"); open(f"{V}/{nome}.personaggio","w").write(A["personaggio"][chi].replace("{DE}",de)); open(f"{V}/{nome}.stile","w").write(A["stile"][chi]+"\n"+"\n".join(righe)); print("\n".join(righe))
if __name__=="__main__":
    az=sys.argv[1]
    if az=="ragazzino": scrivi(VK,frasi_k(),"k"); print(f"-> live.py gemini-3.8-live Zephyr voci/{VK}.wav voci/{VK}.personaggio voci/{VK}.stile")
    elif az=="fisse":   # le battute fisse di Nannina, una volta sola: cm-nonna e una lettura per ogni scenetta
        for v in BANCA: scrivi(v,[W.piatto(W.detto(x)) for x in frasi_n(v)],"n","de Roma"); print(f"-> live.py gemini-3.8-live Sulafat voci/{v}.wav voci/{v}.personaggio voci/{v}.stile\n")
    else:
        S=json.load(open(sys.argv[2],encoding="utf8"))
        if az=="testo": fisse={W.norm(W.piatto(W.detto(x))) for b in banca() for x in frasi_n(b)}; scrivi(S["voce"],[y for y in(W.piatto(W.detto(x)) for _,x in battute(S)[1]) if W.norm(y) not in fisse],"n",A["quartieri"][S["quartiere"]][4]); print(f"-> live.py gemini-3.8-live Sulafat voci/{S['voce']}.wav voci/{S['voce']}.personaggio voci/{S['voce']}.stile")
        else: monta(S)
