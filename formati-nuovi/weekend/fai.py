"""fai.py : reel di «Il weekend» nel formato «La pila dei boh», guidato da una scheda.
  python3 fai.py amici                     testi delle voci degli amici (una volta sola, si riusano in tutte le puntate)
  python3 fai.py testo  <scheda.json>      testo della voce della pagina, da leggere con tts.py (Vindemiatrix)
  python3 fai.py monta  <scheda.json>      cartella /home/claude/lab/<nome>: audio, fisica, pagina e scena
  python3 fai.py didascalia <scheda.json>  didascalia pronta
Nella scheda, nella voce, {19:30|sette e mezza} vuol dire: si scrive 19:30, si dice «sette e mezza»."""
import json,re,sys,os,shutil,glob,subprocess,unicodedata,hashlib
Q=os.path.dirname(os.path.abspath(__file__)); L="/home/claude/lab"; V=f"{L}/voci"; A=json.load(open(f"{Q}/amici.json",encoding="utf8"))
detto=lambda s:re.sub(r"\{[^|{}]*\|([^{}]*)\}",r"\1",s)
def norm(s): return re.sub(r"[^a-z0-9]+"," ",unicodedata.normalize("NFD",s.lower()).encode("ascii","ignore").decode()).strip()
piatto=lambda s:re.sub(r"\s+"," ",s.replace("//"," ").replace("|"," ")).strip()

def frasi_amici():
    F={"marta":[],"dario":[],"ilaria":[]}
    def più(c,s,volte=1):
        for _ in range(max(0,volte-sum(x==s for x in F[c]))): F[c].append(s)
    for a in A["aperture"].values():
        for c,s in a["chat"]:
            if "{q}" in s:
                for q in A["quartieri"].values(): più(c,piatto(s.replace("{q}",q[1])))
        n={}
        for c,s in [x for x in a["chat"] if "{q}" not in x[1]]+a["finale"]:
            k=(c,piatto(s)); n[k]=n.get(k,0)+1
        for (c,s),v in n.items(): più(c,s,v)
    for c,s in A["intermezzi"].values(): più(c,piatto(s))
    return F

VN=""
MA="/home/claude/da-vicino-materiali"; _M={}
def magazzino(f):
    """un file del magazzino com'e' adesso su GitHub, anche se il clone locale e' vecchio o leggero"""
    if "ref" not in _M:
        subprocess.run(["git","-C",MA,"fetch","-q","origin","main"],capture_output=True)
        _M["ref"]=next((x for x in("origin/main","FETCH_HEAD","HEAD") if subprocess.run(["git","-C",MA,"rev-parse","-q","--verify",x],capture_output=True).returncode==0),"HEAD")
    return subprocess.run(["git","-C",MA,"show",f"{_M['ref']}:{f}"],capture_output=True).stdout
def locale(f):
    """percorso di un file del magazzino: il clone leggero di una chat nuova non lo ha, allora lo scarica una volta sola"""
    p=f"{L}/magazzino/{f}"
    if not os.path.exists(p):
        b=magazzino(f)
        if not b: raise SystemExit(f"MANCA nel magazzino: {f}")
        os.makedirs(os.path.dirname(p),exist_ok=True); open(p,"wb").write(b)
    return p
def scheda_foto(f):
    """riga di catalogo di una foto del magazzino"""
    import csv,io
    for c in("il-weekend","dipinto-qui","chi-era","scritto-qui","vip","quiz","esperimento"):
        for r in csv.DictReader(io.StringIO(magazzino(f"immagini/catalogo-{c}.csv").decode("utf8"))):
            if r.get("file")==f: return r
    raise SystemExit(f"MANCA nel magazzino la riga di catalogo della foto {f}")
def credito(f):
    r=scheda_foto(f); a=re.sub(r" from .*| - http.*","",r["autore"]); a=re.sub(r"https?://\S+|\s+"," ",re.sub(r"\(.*?\)|^user:","",a,flags=re.I)).strip(" ,;-"); a=a if len(a)<34 else a[:32].rsplit(" ",1)[0]; l=r["licenza"].strip()
    return f"{a}, "+("pubblico dominio" if re.search("public domain|pubblico dominio",l,re.I) else l)
def foto(f,D):
    d=f"{D}/assets/img/{f}"
    if not os.path.exists(d):
        b=magazzino(f"immagini/{f}")
        if not b: raise SystemExit(f"MANCA nel magazzino la foto {f}")
        import io; from PIL import Image,ImageOps
        m=ImageOps.exif_transpose(Image.open(io.BytesIO(b))).convert("RGB"); m.thumbnail((2000,2000)); m.save(d,quality=92)
class Voci:
    """trova una riga di voce dal testo; se la stessa frase e' stata letta piu' volte le usa a turno"""
    def __init__(s): s.r={}; s.usate={}
    def righe(s,n):
        if n not in s.r: s.r[n]=json.load(open(f"{V}/{n}/righe.json"))
        return s.r[n]
    def finta(s,n,testo):
        """PROVA=1: voce muta con tempi stimati, per vedere le scene prima di registrare"""
        import soundfile as sf,numpy as np
        d=f"{V}/prova-{n}"; os.makedirs(d,exist_ok=True); R=s.r.setdefault("prova-"+n,[]); t=.03; P=[]
        for w in testo.split(): x=.10+.055*len(w); P.append([w,round(t,3),round(t+x,3)]); t+=x+(.28 if w[-1] in ".:?!" else .12 if w[-1]=="," else .02)
        sf.write(f"{d}/{len(R):02d}.wav",np.random.default_rng(1).normal(0,.02,int((t+.05)*48000)).astype("float32"),48000); R.append(dict(testo=testo,dur=t,parole=P)); json.dump(R,open(f"{d}/righe.json","w")); return len(R)-1,R[-1]
    def trova(s,n,testo):
        if os.environ.get("PROVA"): return s.finta(n,testo)
        k=norm(testo); T=[i for i,r in enumerate(s.righe(n)) if norm(r["testo"])==k]
        if not T: raise SystemExit(f"MANCA la voce di {n}: «{testo}»")
        i=T[s.usate.get((n,k),0)%len(T)]; s.usate[(n,k)]=s.usate.get((n,k),0)+1; return i,s.r[n][i]

def nome_pagina(S,voce=0):   # il nome con cui la pagina si presenta («Sono … da vicino»); «nomi_pagina» in amici.json quando non e' quello del quartiere
    x=A.get("nomi_pagina",{}).get(S["quartiere"]); n=A["quartieri"][S["quartiere"]][2]; return x[voce] if x else n[0].upper()+n[1:]

def pagina_righe(S):
    q=A["quartieri"][S["quartiere"]]; a=A["aperture"][S["apertura"]]; R=[("saluto",S.get("saluto") or f"Ciao. Sono {nome_pagina(S,1)} da vicino. Ci penso io.")]
    for i,e in enumerate(S["eventi"]):
        R.append((f"e{i}",e["voce"])); 
        if e.get("risposta"): R.append((f"r{i}",e["risposta"]))
    R.append(("manda",S.get("manda_voce") or " ".join(a["manda"]))); return R

def monta(S):
    if os.environ.get("PROVA"): S=dict(S); global VN; VN="prova-"
    n=S["nome"]; D=f"{L}/{n}"; q=A["quartieri"][S["quartiere"]]; a=A["aperture"][S["apertura"]]; W=Voci(); vp=S["voce"]; NP=S.get("voci_amici") or A.get("voci_amici",{}).get(S["quartiere"],"wk-"); mix=[]; sfx=[]
    os.makedirs(f"{D}/assets/font",exist_ok=True); os.makedirs(f"{D}/assets/img",exist_ok=True)
    NOMI={"marta":"Marta","dario":"Dario","ilaria":"Ilaria"}
    # --- la chat
    X=[540,300,740,360,650,240,820,470,620]; AN=[0,-.2,.18,-.12,.14,.2,-.25,.1,.3]; chat=[]; t=.1; fine=0
    for i,(c,s) in enumerate(a["chat"]):
        r,R=W.trova(NP+c,S["prima_frase"] if i==0 and S.get("prima_frase") else piatto(s.replace("{q}",q[1])))
        if i: t=max(t+.38,fine+(.10 if i<4 else -.12 if i<6 else -.28))
        w0=R["parole"][0][1]; mix.append(dict(n=VN+NP+c,r=r,t=round(max(0,t-w0),3))); fine=t-w0+R["parole"][-1][2]
        b=(S["prima_frase"].replace(", ",",|").replace(" che","|che") if i==0 and S.get("prima_frase") else s.replace("{q}",re.sub(r"(quartier[ei]) ",r"\1|",q[1]) if len(q[1])>20 else q[1])).replace(",|",", ").split("|"); m=max(map(len,b)); fs=min(104 if len(b)<3 else 96,int(900/(m*.545+1.25))); fs=max(70,min(120 if m<7 else 104,fs))
        chat.append(dict(t=round(t,3),cade=round(t-.05,3),chi=c,nome=NOMI[c],s="\n".join(b),fs=fs,x=X[i%9],y=-140,vy=30,a=AN[i%9])); sfx.append(dict(f="blob-0%d.wav"%(i%4+1),t=round(t+.42,3) if i else .06,g=-9,rate=[.65,.9,.72,.8][i%4] if i else 1))
    chat[0].update(y=720,vy=.01,a=0,va=.012,primo=1,cade=round(chat[1]["t"]-.13,3))
    pio=dict(da=round(chat[min(5,len(chat)-1)]["t"]+.1,3),a=round(max(fine+.35,chat[min(5,len(chat)-1)]["t"]+1.6),3),n=S.get("pioggia",52),frasi=a["pioggia"])
    for i in range(16): sfx.append(dict(f="blob-0%d.wav"%(i%4+1),t=round(pio["da"]+.35+(pio["a"]-pio["da"])*i/16,3),g=-16,rate=round(.7+.45*((i*7)%10)/10,2)))
    def pag(k,t):
        testo=dict(PR)[k]; r,R=W.trova(vp,detto(testo)); mix.append(dict(n=VN+vp,r=r,t=round(t,3))); return [[w,round(t+x,3),round(t+y,3)] for w,x,y in R["parole"]]
    PR=pagina_righe(S); tT=pio["a"]-.1; sal=pag("saluto",tT+.42); dopo=lambda P:P[-1][2]
    ci=next(w[1] for w in reversed(sal) if norm(w[0])=="ci"); sono=next(w[1] for w in sal if norm(w[0])=="sono")
    sfx+=[dict(f="bip-01.wav",t=round(tT+.05,3),g=-12),dict(f="botto-01.wav",t=round(sal[0][1]-.03,3),g=-9),dict(f="vento-01.wav",t=round(ci-.22,3),g=-10,dur=.5),dict(f="botto-01.wav",t=round(ci,3),g=-1),dict(f="tonfo-01.wav",t=round(ci+.01,3),g=0),dict(f="tuffo-01.wav",t=round(ci+.2,3),g=-8)]
    # --- gli eventi
    did=[]; PAG=[("saluto",sal)]; pop=[]; EV=[]; t=dopo(sal)+.28; N=len(S["eventi"]); BG=S.get("sfondi") or ["#ff5a3c","#2b1465","#0f7f63","#c2246e"]
    def ami(k,t,x,y,rot,g=1.0,togli=.45):
        c,s=A["intermezzi"][k]; r,R=W.trova(NP+c,piatto(s)); w0=R["parole"][0][1]; mix.append(dict(n=VN+NP+c,r=r,t=round(t-w0+.05,3))); f=t+.05+R["parole"][-1][2]-w0
        p=dict(s=s.replace("|","\n"),chi=c,nome=NOMI[c],da=round(t,3),a=round(f+togli,3),x=x,y=y,rot=rot,fs=92 if len(s)<16 else 84,k=g); pop.append(p); sfx.append(dict(f="blob-0%d.wav"%(len(pop)%4+1),t=round(t-.02,3),g=-8)); return f,p
    for i,e in enumerate(S["eventi"]):
        da=t; P=pag(f"e{i}",da+.16); PAG.append((f"e{i}",P)); f=dopo(P); E={k:v for k,v in e.items() if k not in("voce","risposta","intermezzo","prima")}; tb=None
        cerca=lambda s:next((w[1] for j,w in enumerate(P) if norm(" ".join(x[0] for x in P[j:j+len(norm(s).split())]))==norm(s)),None)
        E["t"]=dict(da=round(da,3),titolo=round(min(cerca(e["ancora"]) or 99 if e.get("ancora") else 99,da+1.15),3)); E["t"]["luogo"]=round(min(cerca(e["luogo_detto"]) or 99 if e.get("luogo_detto") else 99,E["t"]["titolo"]+1.1),3); E["t"]["frase"]=round(E["t"]["luogo"]+.8,3)
        for j,rg in enumerate(E.get("righe",[])): rg_t=cerca(rg[3]) if len(rg)>3 else None; rg[3:]=[round(rg_t if rg_t else da+1.6+j*1.4,3)]
        if e.get("intermezzo"):
            f,p=ami(e["intermezzo"],f+.18,335,640,-.06,1.0)
            if e.get("risposta"): R2=pag(f"r{i}",f+.12); PAG.append((f"r{i}",R2)); tb=R2[0][1]+.35; f=dopo(R2); p["a"]=round(tb-.12,3)
        if e.get("bollo"): E["t"]["bollo"]=round(tb or max(E["t"]["frase"]+.3,f-.9),3); sfx+=[dict(f="tonfo-01.wav",t=E["t"]["bollo"],g=-5),dict(f="nota-03.wav",t=round(E["t"]["bollo"]+.05,3),g=-10)]
        fin=max(f+.45,da+5.4); nx=S["eventi"][i+1] if i+1<N else None
        if nx and nx.get("prima"): f2,p=ami(nx["prima"],fin-.15,540,1130,-.03,1.05,.12); fin=max(fin,f2+.05); p["a"]=round(fin+.1,3)
        if not nx and S.get("dopo"): f2,p=ami(S["dopo"],fin-.1,560,1120,-.04,1.05,.3); fin=f2+.35; p["a"]=round(fin,3)
        E["W1"]=(776 if e.get("indirizzo") else 824)-(84 if len(e["titolo"])>17 else 0) if e.get("righe") else 812 if len(e["titolo"])>17 else 866
        if e.get("foto"): E["credito"]=credito(e["foto"]); foto(e["foto"],D)
        E["t"]["a"]=round(fin,3); E["bg"]=BG[i%len(BG)]; EV.append(E); t=fin
        sfx+=[dict(f="tuffo-01.wav",t=round(da-.03,3),g=-9),dict(f="botto-01.wav",t=E["t"]["titolo"],g=-10),dict(f="nota-01.wav",t=round(da+.5,3),g=-14)]+[dict(f="tonfo-01.wav",t=round(da+.55+j*.14,3),g=-13,rate=round(1.5-j*.045,2)) for j in range(9)]
    # --- finale
    tDec=t+.05; fin=[]; cur=tDec+.12
    for i,(c,s) in enumerate(a["finale"]):
        r,R=W.trova(NP+c,piatto(s)); B=[b.strip() for b in s.split("//")]; w0=R["parole"][0][1]; ult=i==len(a["finale"])-1
        if ult: cur=max(cur+.35,cur)
        mix.append(dict(n=VN+NP+c,r=r,t=round(cur-w0,3))); k=0
        for b in B:
            tb=cur-w0+R["parole"][k][1]; k+=len(piatto(b).split()); fin.append(dict(s=b.replace("|","\n"),chi=c,nome=NOMI[c],t=round(tb-.05,3),ult=ult)); sfx.append(dict(f="blob-04.wav" if ult else "botto-01.wav",t=round(tb-.04,3),g=-4 if ult else -7,rate=.7 if ult else 1))
        cur=cur-w0+R["parole"][-1][2]+.12
    tV=fin[1]["t"] if len(fin)>2 else fin[0]["t"]+.6; tP=fin[-1]["t"]; sfx+=[dict(f="nota-02.wav",t=round(tV+.02,3),g=-9),dict(f="nota-03.wav",t=round(tV+.15,3),g=-9)]
    M=pag("manda",cur+.22); PAG.append(("manda",M)); righe=[]; k=0
    for j,rg in enumerate(a["manda"]): righe.append([rg.upper() if j in(0,3) else rg,round(M[min(k,len(M)-1)][1]-.05,3)]); k+=len(rg.split()); sfx.append(dict(f=["blob-01.wav","blob-02.wav","blob-03.wav","botto-01.wav"][j],t=righe[-1][1],g=-8))
    tLoop=dopo(M)+.35; DUR=round(tLoop+.55,2); sfx+=[dict(f="vento-01.wav",t=round(righe[0][1]+.2,3),g=-13,dur=1.4),dict(f="tuffo-01.wav",t=round(tLoop-.05,3),g=-11)]
    # --- didascalie sullo schermo (la frase finale e' gia' scritta in grande)
    for k,P in PAG:
        if k=="manda": continue
        tok=re.findall(r"\{[^{}]*\}[,.;:!?]*|\S+",dict(PR)[k]); j=0
        for x in tok:
            m=re.match(r"\{([^|{}]*)\|([^{}]*)\}([,.;:!?]*)",x); c=len(m[2].split()) if m else 1
            did.append([(m[1]+m[3]) if m else x,P[j][1],P[min(j+c,len(P))-1][2]]); j+=c
    seg0=EV[-1]["t"]["da"]+.6 if N>1 else EV[0]["t"]["da"]+1
    piano=dict(dur=DUR,q=q[0],nome=nome_pagina(S),handle=S.get("handle") or q[3],conta=a["contatore"],fila=a["fila"],chat=chat,pioggia=dict(da=pio["da"],a=pio["a"]),punti=round(tT,3),ciao=round(sal[0][1]-.05,3),sono=round(sono-.05,3),ci=round(ci,3),eventi=EV,pop=pop,dec=round(tDec,3),fin=fin,ven=round(tV,3),manda=righe,loop=round(tLoop,3),did=did,segui=[round(seg0,3),round(seg0+3.2,3)] if (S.get("handle") or q[3]) else None)
    open(f"{D}/assets/piano.js","w").write("window.PIANO="+json.dumps(piano,ensure_ascii=False)+";")
    json.dump(dict(seme=int(hashlib.md5(n.encode()).hexdigest()[:6],16)%997,boom=ci,pavimento=1560,chat=chat,pioggia=pio,eventi=[dict(tipo=e["tipo"],da=round(e["t"]["da"]+.12,3),a=round(e["t"]["a"]+.4,3),n=e.get("n",16),scala=1.0,box=dict(x0=110,x1=970,y1=e["W1"])) for e in EV]),open(f"{D}/dati.json","w"),ensure_ascii=False)
    MU=["vip-funk-gioioso-01.mp3","vip-swing-giocoso-01.mp3","vip-pop-giocoso-01.mp3","vip-swing-giocoso-02.mp3","vip-funk-scherzoso-01.mp3"]; m2=S.get("musica") or MU[int(hashlib.md5(n.encode()).hexdigest(),16)%len(MU)]; t1=EV[0]["t"]["da"]
    json.dump(dict(dur=DUR,target=-14.5,fine=.1,voce=mix,musica=[dict(f="vip-basso-giocoso-03.mp3",t=0,a=round(t1+.1,2),g=-5,da=.65,fin=.02,fout=.15),dict(f=m2,t=round(t1,2),g=-3,da=S.get("musica_da",0),fin=.05,fout=.4)],sfx=sorted(sfx,key=lambda s:s["t"]),musica_buchi=[[round(tT+.1,2),round(ci,2),-12],[round(tP-.12,2),round(righe[0][1]-.05,2),-26]]),open(f"{D}/mix.json","w"),ensure_ascii=False,indent=1)
    for f in glob.glob(f"{L}/kit/font/*.woff2"):
        if re.search("bowlby|bricolage|oswald|instrument",f): shutil.copy(f,f"{D}/assets/font/")
    shutil.copy("/home/claude/da-vicino-macchina/perche/kit/gsap.min.js",f"{D}/assets/"); shutil.copy(f"{L}/kit/lab.js",f"{D}/assets/"); shutil.copy(f"{Q}/modello/oggetti.js",f"{D}/assets/"); shutil.copy(f"{Q}/modello/scena.js",f"{D}/scena.js"); shutil.copy(sys.argv[2],f"{D}/scheda.json")
    if not os.path.exists(f"{D}/assets/grana.png"):
        import numpy as np; from PIL import Image
        Image.fromarray(np.clip(np.random.default_rng(3).normal(200,34,(960,540)),0,255).astype("uint8")).resize((1080,1920)).convert("RGB").save(f"{D}/assets/grana.png")
    h=open(f"{Q}/modello/index.html",encoding="utf8").read()
    for k,v in dict(DUR=DUR,QUARTIERE=q[0],HANDLE=piano["handle"],TITOLO=f"Il weekend · {nome_pagina(S)}").items(): h=h.replace("%"+k+"%",str(v))
    if S["quartiere"] in ("cassia","torrino","trieste-salario","primavalle"): h=h.replace("le storie del quartiere, ogni giorno","le storie dei quartieri, ogni giorno")   # Cassia non e' un quartiere (Riccardo, 26/12)
    open(f"{D}/index.html","w",encoding="utf8").write(h)
    subprocess.run([sys.executable,f"{L}/tools/mix.py",D],check=True); subprocess.run(["node",f"{Q}/modello/sim.cjs",D],check=True)
    print(f"{n}: {DUR} s; saluto {sal[0][1]:.1f}; "+"; ".join(f"evento {i+1} {e['t']['da']:.1f}-{e['t']['a']:.1f}" for i,e in enumerate(EV))+f"; finale {tDec:.1f}; copertina consigliata {EV[0]['t']['a']-.6:.1f}")

def didascalia(S):
    q=A["quartieri"][S["quartiere"]]; G=" ".join(e["quando"] for e in S["eventi"]); n=len(S["eventi"]); N={1:"una cosa",2:"due cose",3:"tre cose"}[n]
    gg=[g for k,g in(("VEN","venerdì"),("SAB","sabato"),("DOM","domenica")) if k in G]; gg="da venerdì a domenica" if len(gg)==3 else " e ".join(gg)
    R=[f"Il weekend {'nel rione Prati e nei quartieri vicini' if S['quartiere']=='prati' else q[1]}: {N} da fare {gg}, {S['date']}.",""]
    for e in S["eventi"]: R.append(f"📍 {e['titolo_didascalia'] if e.get('titolo_didascalia') else e['titolo']}: {e['quando_didascalia']}, {e['luogo']}"+(f" ({', '.join(x for x in (e.get('indirizzo'),e.get('zona')) if x)})" if e.get("indirizzo") or e.get("zona") else "")+(f". {e['prezzo']}" if e.get("prezzo") else "")+(f" {e['tag']}" if e.get("tag") else ""))
    cr=[credito(e["foto"]) for e in S["eventi"] if e.get("foto")]
    R+=["","Tu dove vai? Scrivilo nei commenti.","",f"Fonti: {S['fonti']}. Orari e programmi possono cambiare: controlla prima di andare.",*(["Foto: "+"; ".join(cr)+", via Wikimedia Commons."+(" Video con licenza CC BY-SA." if any("BY-SA" in c for c in cr) else "")] if cr else []),"Disegni: Quartieri News.","","#"+re.sub(r"[^a-z]","",norm(q[0]))+"davicino #ilweekend #roma #eventiroma"]
    return "\n".join(R)

if __name__=="__main__":
    az=sys.argv[1]
    if az=="amici":
        for c,F in frasi_amici().items():
            open(f"{V}/wk-{c}.txt","w").write("\n\n".join(F)+"\n"); open(f"{V}/wk-{c}.stile","w").write(A["stile"]["amici"]+A["stile"][c]); print(c,A["voci"][c],len(F),"frasi,",sum(len(f.split()) for f in F),"parole")
    else:
        S=json.load(open(sys.argv[2],encoding="utf8"))
        if az!="didascalia": S["eventi"]=[e for e in S["eventi"] if not e.get("solo_didascalia")]
        if az=="testo":
            R=[detto(t) for _,t in pagina_righe(S)]; open(f"{V}/{S['voce']}.txt","w").write("\n\n".join(R)+"\n"); open(f"{V}/{S['voce']}.stile","w").write(A["stile"]["pagina"]); print("\n".join(R)); print(f"-> tts.py {S['voce']} {A['voci']['pagina']}; align.py {S['voce']}; cut.py {S['voce']} 1.0 0.28; verifica_voce.py {S['voce']}")
        elif az=="monta": monta(S)
        elif az=="didascalia": print(didascalia(S))
