"""fai.py : «La schedina del quartiere» nel formato «Zitti tutti!», guidato da una scheda.
  python3 fai.py fisse                                battute di Otello e Nannina e l'«Attenzione!» della radio (una volta sola)
  python3 fai.py bozza <dati.json> <scheda.json>      scheda gia' pronta dai risultati (dati = calcio/quartieri_dati.py, un file per quartiere)
  python3 fai.py testo <scheda.json>                  testo della radio, da dire con live.py
  python3 fai.py monta <scheda.json>                  cartella /home/claude/lab/<nome>  (PROVA=1: voci mute con tempi stimati)
  python3 fai.py didascalia <scheda.json>
Nella radio «#» sta davanti alla squadra: e' il momento in cui il nonno scrive quella partita. {2-1|due a uno} = si scrive 2-1, si dice «due a uno»."""
import json,re,sys,os,shutil,glob,subprocess,hashlib,datetime as dt
import numpy as np
Q=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,f"{Q}/../weekend"); import fai as W
L=W.L; V=W.V; QU=W.A["quartieri"]; B=json.load(open(f"{Q}/battute.json",encoding="utf8")); MA="/home/claude/da-vicino-materiali"; LIVE="gemini-3.8-live"; VO=dict(o="sc-nonno",n="sc-nonna"); norm=W.norm
CIF="zero uno due tre quattro cinque sei sette otto nove dieci undici dodici tredici quattordici quindici sedici diciassette diciotto diciannove venti".split()
cif=lambda n:CIF[n] if n<21 else str(n)
er=lambda q:("er " if QU[q][2].startswith("quartiere") else "'a " if q=="garbatella" else "")+QU[q][2]
caso=lambda k,n:int(hashlib.md5(k.encode()).hexdigest(),16)%n
MESI="gennaio febbraio marzo aprile maggio giugno luglio agosto settembre ottobre novembre dicembre".split()
PERS=dict(o="""Tu sei Otello, 78 anni, romano da sempre. Parli SOLO romanesco vero, quello de casa: strascicato, bocca mezza chiusa, parole attaccate, finali mangiate. È la lingua tua da quanno sei nata la voce: nun stai a recità, nun stai a imità nessuno. Voce roca, da vecchio, piena de fiato quanno strilli.
Situazione: è domenica, state a tavola tutti insieme, tu c'hai 'a radiolina attaccata all'orecchia pe' sentì i risultati der calcio de quartiere. Se quarcuno parla, je strilli.
Quando te do le battute, le dici così come so' scritte, una dietro l'altra, senza aggiungere gnente prima né dopo.""".replace("da quanno sei nata la voce","da quanno sei nato"),
n="""Tu sei Nannina, 75 anni, romana. Parli SOLO romanesco vero, quello che se parla ar mercato: strascicato, bocca mezza chiusa, parole attaccate, finali mangiate, raddoppi ("a ccasa", "e tte"), "c" dolce che diventa "sc" ("Centoscelle", "diesci"), "r" scempia. È la lingua tua da quanno sei nata: nun stai a recità, nun stai a imità nessuno. Voce roca de chi ha fumato tutta la vita.
Situazione: è domenica, hai cucinato tutta la matina, porti i piatti a tavola e tu marito sta attaccato alla radiolina e nun te fila. Quanno senti i nomi strani delle squadre, capisci fischi pe fiaschi. Sei scocciata ma te viene da ride.
Quando te do le battute, le dici così come so' scritte, una dietro l'altra, senza aggiungere gnente prima né dopo.""",
r="""Sei un radiocronista sportivo italiano della domenica pomeriggio, anni Settanta, collegato dai campi. Italiano perfetto, dizione da radio, voce squillante e veloce, un po' affannata, entusiasta ma precisa: scandisci bene i nomi delle squadre e i numeri. Niente chiacchiere.
Quando ti do le battute, le dici esattamente come sono scritte, una dopo l'altra, senza aggiungere niente prima né dopo.""")
STI=dict(o="Di' ste battute. Fa' 'na pausa de un secondo tra 'na riga e l'altra. «Zitti tutti!», «Fermi tutti!» e «Silenzio!» so' strilli che fanno tremà er tavolo. «Daje!» è pieno de gioia. I gol so' stupore.",n="Di' ste battute, a tavola, a voce arta ma senza strillà daa finestra. Fa' 'na pausa de un secondo tra 'na riga e l'altra.",r="Leggi queste battute, con una pausa di un secondo tra una riga e l'altra.")
VL=dict(o="Algenib",n="Sulafat",r="Rasalgethi")
def scrivi(nome,R,chi): open(f"{V}/{nome}.txt","w").write("\n".join(R)+"\n"); open(f"{V}/{nome}.personaggio","w").write(PERS[chi]); open(f"{V}/{nome}.stile","w").write(STI[chi]+"\n"+"\n".join(R)); print("\n".join(R)); print(f"## {len(R)} righe -> live.py {LIVE} {VL[chi]} voci/{nome}.wav voci/{nome}.personaggio voci/{nome}.stile\n")
def fisse():
    F=dict(o=[],n=[]); su=lambda c,t:F[c].append(t) if t not in F[c] else None
    for a in B["aperture"].values(): su("o",a["zitti"])
    for q in QU: su("o",B["parla"].replace("{Q}",er(q)))
    for g in("vinte","pari","derby","donne","perse"): [su(c,t) for c,t,_ in B[g]]
    for g in("conta","gol"): [su("o",t) for t in B[g].values()]
    su("o",B["squadra"]); [su("n",a["nonna"]) for a in B["aperture"].values()]; [su("n",t[0]) for t in B["squadre"].values()]; [su("n",t) for t,_ in B["magna"]]; return F

def bozza(D,uscita):
    """raggruppa i risultati: la vittoria piu' importante, le altre vittorie, il derby, i pareggi, le sconfitte"""
    q=D["slug"]; R=D["martedi"]; assert R,"nessun risultato"; g=[dt.date.fromisoformat(x) for x in D["finestra_martedi"]]; dd=[dt.date.fromisoformat(r["data"]) for r in R]; g0,g1=min(dd+[g[0]+dt.timedelta(1)]),max(dd+[g[0]+dt.timedelta(2)])
    data=f"{g0.day}-{g1.day} {MESI[g1.month-1]}" if g0.month==g1.month else f"{g0.day} {MESI[g0.month-1]} - {g1.day} {MESI[g1.month-1]}"
    for r in R:
        n=(r["gh"],r["ga"]); c=r["ms"][0] if len(r["ms"])==1 else "d"; a,b=n if c!="a" else n[::-1]; r.update(c=c,mio=r["ospite"] if c=="a" else r["casa"],a=a,b=b,e="D" if c=="d" else "V" if a>b else "N" if a==b else "P",fem="femminile" in r["cat"].lower(),c5="calcio a 5" in r["cat"].lower(),gio=(re.search(r"Under (\d+)",r["cat"]) or [0,0])[1])
    def dico(r,pre):
        p=("Calcio a cinque: " if r["c5"] else "Calcio femminile: " if r["fem"] else f"Under {{{r['gio']}|{cif(int(r['gio']))}}}: " if r["gio"] else "") if pre else ""; return p,(f"#{r['casa']}, {r['ospite']}: {{{r['gh']}-{r['ga']}|{cif(r['gh'])} a {cif(r['ga'])}}}" if r["c"]=="d" else f"#{r['mio']}, {{{r['a']}-{r['b']}|{cif(r['a'])} a {cif(r['b'])}}}")
    def tipo(r): return "c5" if r["c5"] else "f" if r["fem"] else "u" if r["gio"] else "a"
    def frase(G,inizio=""):
        s=inizio; ult="a"
        for i,r in enumerate(G): p,x=dico(r,tipo(r)!=ult or bool(r["gio"])); ult=tipo(r); s+=("" if not i else ". ")+p+x
        return s+"!"
    X={e:[r for r in R if r["e"]==e] for e in "VNPD"}; gr=[]
    if X["V"]:
        gr.append((X["V"][:1],"vinte","")); r=X["V"][1:]; k=4 if len(r)>8 else 3; m=-(-len(r)//k)
        for i in range(m): gr.append((r[i*len(r)//m:(i+1)*len(r)//m],"vinte",""))
    gr+=[([d],"derby","Derby! ") for d in X["D"]]
    r=X["N"]
    while r: gr.append((r[:3],"pari","Pari: ")); r=r[3:]
    bl=[]; usate=set(); ultV=max([i for i,z in enumerate(gr) if z[1]=="vinte"],default=-1); nV=len(X["V"])
    for i,(G,t,ini) in enumerate(gr):
        b=dict(radio=frase(G,ini),partite=G); chiavi=[(k,r) for r in G for k in B["squadre"] if k in norm(r["mio"])+" "+(norm(r["ospite"]) if r["c"]=="d" else "") and k not in usate]; gol=max(G,key=lambda r:r["gh"]+r["ga"]); ng=gol["gh"]+gol["ga"]
        if chiavi: k,r=chiavi[0]; usate.add(k); s=B["squadre"][k]; re_=dict(chi="n",testo=s[0],urlo=s[1],gag=s[2],riga=G.index(r))
        elif i==ultV and nV>2 and str(nV) in B["conta"]: re_=dict(chi="o",testo=B["conta"][str(nV)],urlo=["*"+B["conta"][str(nV)].upper().replace("'","’")])
        elif ng>=7 and str(ng) in B["gol"] and "gol" not in usate: usate.add("gol"); re_=dict(chi="o",testo=B["gol"][str(ng)],urlo=["*"+B["gol"][str(ng)].upper()],gag="palle",n=ng)
        elif any(r["fem"] and r["e"]!="P" for r in G) and "donne" not in usate: usate.add("donne"); c,s,u=B["donne"][0]; re_=dict(chi=c,testo=s,urlo=u)
        else:
            P=[z for z in B[t] if z[1] not in usate] or B[t]; c,s,u=P[caso(q+data+str(i),len(P))]; usate.add(s); re_=dict(chi=c,testo=s,urlo=u)
        b["reazione"]=re_; bl.append(b)
    r=X["P"]
    if r:
        nomi=["#"+x["mio"] for x in r]; m=5; K=[(r[i:i+m],nomi[i:i+m]) for i in range(0,len(r),m)]
        for i,(G,z) in enumerate(K):
            b=dict(radio=("Perdono " if i else "Perde " if len(r)==1 else "Perdono ")+(", ".join(z[:-1])+" e "+z[-1] if len(z)>1 else z[0])+".",partite=G)
            if i==len(K)-1: c,s,u=B["perse"][caso(q+data,2)]; b["reazione"]=dict(chi=c,testo=s,urlo=u)
            bl.append(b)
    ap=list(B["aperture"]); S=dict(nome=f"la-schedina-{q}-{g0.isoformat()}",quartiere=q,apertura=ap[(g0.isocalendar()[1]+list(QU).index(q))%len(ap)],voce=f"sc-radio-{q}-{g0.strftime('%m%d')}",data=data,finale=caso(data+q,len(B["magna"])),blocchi=[])
    for b in bl: S["blocchi"].append(dict(radio=b["radio"],partite=[dict(casa=r["casa"],ospite=r["ospite"],ris=f"{r['gh']}-{r['ga']}"+("*" if r["stato"]=="referto" else ""),segno="1" if r["gh"]>r["ga"] else "2" if r["gh"]<r["ga"] else "X",chi={"h":"c","a":"o","d":"co"}[r["c"]],ig=[x for x in r.get("ig",[]) if x]) for r in b["partite"]],**({"reazione":b["reazione"]} if b.get("reazione") else {})))
    json.dump(S,open(uscita,"w"),ensure_ascii=False,indent=1); print(f"{uscita}: {len(R)} partite in {len(bl)} blocchi, apertura {S['apertura']}"); [print("-",b["radio"],"->",b.get("reazione",{}).get("testo","")) for b in S["blocchi"]]

def monta(S):
    PR=bool(os.environ.get("PROVA")); pr="prova-" if PR else ""; n=S["nome"]; q=QU[S["quartiere"]]; D=f"{L}/{n}"; os.makedirs(f"{D}/assets/font",exist_ok=True); os.makedirs(f"{D}/assets/img",exist_ok=True); X=W.Voci(); A=B["aperture"][S["apertura"]]; T={}; mix=[]; did=[]; rad=[]; RG=[]; BL=[]; t=.10
    def m(testo,chi,g,liv=0,dida=False):
        nonlocal t; nv=S["voce"] if chi=="r" else "sc-radio" if chi=="R" else VO[chi]; te=testo.replace("#",""); d=W.detto(te)
        if chi in "on" and not PR and not any(norm(r["testo"])==norm(d) for r in X.righe(nv)): nv=S["voce"]+("-nonno" if chi=="o" else "-nonna")
        r,z=X.trova(nv,d); w0=z["parole"][0][1]; ini=max(0,t-w0+.02); mix.append(dict(n=pr+nv,r=r,t=round(ini,3),g=liv,**(dict(fx="radiolina") if chi in "rR" else {}))); P=[]; j=0; cx=[]
        for x in re.findall(r"#?\{[^{}]*\}[,.;:!?]*|\S+",testo):
            c=x.startswith("#"); x=x.lstrip("#"); y=re.match(r"\{([^|{}]*)\|([^{}]*)\}([,.;:!?]*)",x); k=len(y[2].split()) if y else len(x.split()); a=z["parole"][j:j+k] or z["parole"][-1:]; w=[(y[1]+y[3]) if y else x,round(ini+a[0][1],3),round(ini+a[-1][2],3)]; j+=k; P.append(w); cx.append(c)
        a=t; t=P[-1][2]+g
        if dida: did.extend(P)
        return a,P,cx
    T["zitti"]=t; m(A["zitti"],"o",.0,1.5); T["parla"]=round(t,3); m(B["parla"].replace("{Q}",er(S["quartiere"])),"o",.02,.8); T["fredda"]=round(t,3); m(A["nonna"],"n",.08,.8); t+=.12
    zam=my=None
    for bi,b in enumerate(S["blocchi"]):
        i0=len(RG); a,P,cx=m(b["radio"],"r",.0,0,True); f=P[-1][2]; rad.append([round(a,3),round(f,3)]); ii=[i for i,c in enumerate(cx) if c]
        if len(ii)!=len(b["partite"]): raise SystemExit(f"nella radio «{b['radio']}» ci sono {len(ii)} «#» ma {len(b['partite'])} partite")
        for k,(i,p) in enumerate(zip(ii,b["partite"])): fin=P[ii[k+1]][1] if k+1<len(ii) else f+.35; RG.append(dict(casa=p["casa"],ospite=p["ospite"],ris=p["ris"],segno=p["segno"],chi=p["chi"],t=P[i][1],d=round(max(.36,min(1.2,fin-P[i][1]-.06)),3)))
        z=dict(t=round(a,3),t1=round(f,3),i0=i0,i1=len(RG)-1); re_=b.get("reazione")
        if zam is True: zam=round(a+.45,3); z["gatto"]=1
        t=f+.02
        if re_:
            ra,rp,_=m(re_["testo"],re_["chi"],.04,1.5 if re_["chi"]=="o" else .8); gag=re_.get("gag","") 
            if gag=="maritozzo" and (zam is not None or bi==len(S["blocchi"])-1): gag="indica"
            if gag=="maritozzo": zam=True
            z["re"]=dict(chi=re_["chi"],t=round(ra,3),t1=rp[-1][2],urlo=re_["urlo"],gag=gag,n=re_.get("n",0),riga=i0+re_.get("riga",0),tg=rp[min(2,len(rp)-1)][1]); t=max(t,ra+.75)
        else: t+=.10
        BL.append(z)
    N=len(RG); PAS=min(86,648/max(1,N-1)); mi=next((b["i1"] for b in BL if b.get("re",{}).get("gag")=="maritozzo"),0); my=round(min(1090,max(760,356+196+(mi+1.6)*PAS)))
    T["chiusa"]=round(t,3); T["squadra"]=round(t+.04,3); t+=.04; m(B["squadra"],"o",.40,.8); T["magna"]=round(t,3); mg=B["magna"][S.get("finale",0)]; m(mg[0],"n",.12,.8); T["toc"]=round(t-.06,3); t+=.55; T["att"]=round(t,3); a,P,_=m(B["attenzione"],"R",0); rad.append([round(a,3),P[-1][2]]); DUR=round(round((t+.02)*30)/30,4)
    ha=S.get("handle") or q[3]; b=max(BL,key=lambda b:b["t1"]-b["t"]); z=lambda s:s.upper().replace("'","’")
    g0=BL[min(1,len(BL)-1)]["t"]; zit=z(A["zitti"]).split(" ",1) if " " in A["zitti"] and "," not in A["zitti"] else [z(A["zitti"])]
    piano=dict(dur=DUR,T=T,q=q[2].upper(),breve=q[0],grida=z(er(S["quartiere"]))+"!",data="WEEKEND "+S["data"].upper(),quadri=A["quadri"],piatto=A["piatto"],zitti=zit,urlo_nonna=A["urlo"],magna=mg[1],righe=RG,blocchi=BL,radio=rad,did=did,gelo=[round(g0,3),round(max(g0+2,T["squadra"]-.1),3)],zampa=zam if isinstance(zam,float) else 0,my=my,segui=[round(b["t"]+.5,3),round(min(b["t"]+3.4,b["t1"]+.6),3)] if ha else None)
    open(f"{D}/assets/piano.js","w").write("window.PIANO="+json.dumps(piano,ensure_ascii=False)+";")
    x_=lambda f,t,g,**k:dict(f=f if f.endswith(("wav","mp3")) else f"esperimento-{f}-01.mp3",t=round(max(0,t),3),g=g,**k)
    fx=[x_("sbam",0,2),x_("piatto",T["fredda"]+.02,-7),x_("sintonia",BL[0]["t"]-.34,-8),x_("sintonia",T["att"]-.28,-9),x_("blob-01.wav",T["squadra"]+.35,-8),x_("toc",T["toc"],1),x_("riser-01.wav",T["att"]-.25,-12,dur=.9)]+[x_("gelo",g0+(T["squadra"]-g0)*k,-10) for k in(.3,.6,.9)]+[x_(f"penna-carta-0{i%3+1}",r["t"]+.02,-9,dur=min(.95,r["d"])) for i,r in enumerate(RG)]
    fx=[dict(y,f=y["f"].replace("-01-01.mp3","-01.mp3").replace("-02-01.mp3","-02.mp3").replace("-03-01.mp3","-03.mp3")) for y in fx]
    for i,b in enumerate(BL):
        r=b.get("re"); 
        if i and i%2==0: fx.append(x_("sintonia",b["t"]-.16,-15))
        if r and r["chi"]=="o": fx+=[x_("botto-01.wav",r["t"]+.03,-10)]+([x_("boato",r["t"]-.1,-13)] if r["gag"]!="palle" else [])
        if r and r["gag"]=="maritozzo": fx.append(x_("piatto",r["tg"]+.10,-9))
    if piano["zampa"]: fx+=[x_("zampa",piano["zampa"]+.4,-7),x_("vento-01.wav",piano["zampa"]+.35,-14,dur=.5)]
    for r in RG:
        if r["chi"]=="co": fx.append(x_("tonfo-01.wav",r["t"]+r["d"]+.12,-8,rate=1.3))
    json.dump(dict(dur=DUR,target=-14.5,fine=.03,voce=mix,musica=[dict(f=S.get("musica","vip-swing-giocoso-01.mp3"),t=round(T["parla"]+.35,3),g=0,da=S.get("musica_da",.2),fin=.05,fout=.08)],sfx=sorted(fx,key=lambda s:s["t"])),open(f"{D}/mix.json","w"),ensure_ascii=False,indent=1)
    for f in glob.glob(f"{L}/kit/font/*.woff2"):
        if re.search("bangers|permanent|caveat|bricolage|oswald|instrument",f): shutil.copy(f,f"{D}/assets/font/")
    shutil.copy("/home/claude/da-vicino-macchina/perche/kit/gsap.min.js",f"{D}/assets/"); shutil.copy(f"{L}/kit/lab.js",f"{D}/assets/"); shutil.copy(f"{Q}/modello/scena.js",f"{D}/scena.js"); shutil.copy(sys.argv[2],f"{D}/scheda.json"); [shutil.copy(W.locale(f"immagini/esperimento-{c}-pugno.webp"),f"{D}/assets/img/{c}.webp") for c in("nonno","nonna")]
    if not os.path.exists(f"{D}/assets/grana.png"):
        from PIL import Image
        Image.fromarray(np.clip(np.random.default_rng(3).normal(200,34,(960,540)),0,255).astype("uint8")).resize((1080,1920)).convert("RGB").save(f"{D}/assets/grana.png")
    h=open(f"{Q}/modello/index.html",encoding="utf8").read()
    for k,w in dict(DUR=DUR,QUARTIERE=q[0],INVITO=f"Segui @{ha}",TITOLO=f"Zitti tutti! · La schedina, {q[2]}").items(): h=h.replace("%"+k+"%",str(w))
    open(f"{D}/index.html","w",encoding="utf8").write(h); subprocess.run([sys.executable,f"{L}/tools/mix.py",D],check=True)
    print(f"{n}: {DUR} s, {N} partite; "+", ".join(f"{b['t']:.1f}"+(f"/{b['re']['t']:.1f} {b['re']['gag'] or b['re']['chi']}" if b.get("re") else "") for b in BL)+f"; squadra {T['squadra']:.1f}, magna {T['magna']:.1f}, toc {T['toc']:.1f}; copertina {T['squadra']+1:.1f}")
    if DUR>52: print("!! piu' di 52 secondi: togliere qualche partita giovanile o una reazione")

def didascalia(S):
    q=QU[S["quartiere"]]; P=[p for b in S["blocchi"] for p in b["partite"]]; ig=[]; [ig.append(x) for p in P for x in p.get("ig",[]) if x not in ig]; ast=any("*" in p["ris"] for p in P)
    R=[f"La schedina del quartiere: i risultati delle squadre {({'garbatella':'della Garbatella'}).get(S['quartiere'],'di '+q[2] if not q[2].startswith('quartiere') else 'del '+q[2])}, weekend {S['data']}.",""]+[f"{p['casa']} - {p['ospite']} {p['ris']}" for p in P]
    if ast: R.append("* risultato da referto, in attesa del giudice sportivo")
    return "\n".join(R+["","E la squadra tua, che ha fatto? Scrivilo nei commenti.",""]+([" ".join("@"+x.lstrip("@") for x in ig[:20]),""] if ig else [])+["Risultati: LND, Comitato regionale Lazio.","Disegni: Quartieri News.","","#"+re.sub(r"[^a-z]","",norm(q[0]))+"davicino #laschedina #calciodilettanti #roma"])

if __name__=="__main__":
    az=sys.argv[1]
    if az=="fisse": F=fisse(); scrivi("sc-nonno",F["o"],"o"); scrivi("sc-nonna",F["n"],"n"); scrivi("sc-radio",[B["attenzione"]],"r")
    elif az=="bozza": bozza(json.load(open(sys.argv[2],encoding="utf8")),sys.argv[3])
    else:
        S=json.load(open(sys.argv[2],encoding="utf8"))
        if az=="testo":
            scrivi(S["voce"],[W.detto(b["radio"].replace("#","")) for b in S["blocchi"]],"r"); F=fisse(); E={c:[b["reazione"]["testo"] for b in S["blocchi"] if b.get("reazione") and b["reazione"]["chi"]==c and b["reazione"]["testo"] not in F[c]] for c in "on"}
            for c,nm in(("o","-nonno"),("n","-nonna")): 
                if E[c]: print("battute nuove, non ancora registrate:"); scrivi(S["voce"]+nm,E[c],c)
        elif az=="monta": monta(S)
        else: print(didascalia(S))
