#!/usr/bin/env python3
"""fai.py <scheda> <passo> : dalla scheda di un VIP al reel. Due formati: «fatto forte» (Paparazzi) e «prima» (Prima di essere famoso).
Passi: controlla | foto | voce | rileggi 3,7 | prova [secondi…] | video | didascalia | tutto
SENZA_VOCE=1 con «prova»: monta con tempi stimati, senza spendere niente. BOZZA=1 con «video»: video anche se manca la foto della persona. Guida: LEGGIMI.md"""
import copy, csv, difflib, glob, hashlib, json, os, re, shutil, subprocess, sys, unicodedata
import cv2, numpy as np
LAB="/home/claude/lab"; QUI=os.path.dirname(os.path.abspath(__file__)); V=f"{LAB}/voci"; MAG="/home/claude/da-vicino-materiali/immagini"; KIT="kit-vip-Umbriel"
INVITO="Te lo dico. Ma prima, segui la pagina!"; MANDA="Mandalo a un vicino che non lo sa."; CHI="Sai di chi parlo?"; CAPITO="Ci sei arrivato?"
PAUSA=dict(ritagli=.42,insieme=.46,premio=.46,richiamo=.22,gancio=.20,quartiere=.50,domanda=.34,invito=.16,strade=.40,luogo=.40,nome=.62,orgoglio=.46,provino=.62,documento=.52)
MUTI=("gancio","nome","orgoglio","provino","frase"); ORDINE=["gancio","domanda","invito","nome","orgoglio","provino"]; ORDINE_B=["indizi","mistero","ricordo","domanda","invito","nome","appello"]
LICENZE=("pubblico dominio","public domain","cc0","cc by","cc-by","di riccardo","uso proprio")
GESTI=dict(flash=("scatto.wav",("scatto.wav",)),fischio=("pallonata.wav",("fischio.wav","pallonata.wav")),ciak=("ciak.wav",("ciak.wav",)),timbro=("manata.wav",("manata.wav",)),nastro=("sintonia.wav",("sintonia.wav",)))
def n0(s): s=unicodedata.normalize("NFD",str(s).lower()); return re.sub(r"[^\w]","","".join(c for c in s if unicodedata.category(c)!="Mn"))
def sh(*a,**k): return subprocess.run(a,capture_output=True,text=True,**k)

def u_i(sc,u): return next(i for i,x in enumerate(sc) if x is u)
class Reel:
    def __init__(s,f):
        s.S=json.load(open(f,encoding="utf8")); s.id=s.S["id"]; s.dir=f"{LAB}/vip-lavoro/{s.id}"; s.vn=f"vip-{s.id}"; s.out=f"vip-{s.id}"; s.q=s.S["quartiere"]; s.B=s.S.get("formato")=="prima"; s.z=s.S.get("zona",s.q)      # «zona»: il nome detto nel reel, se e' diverso dalla pagina (Torre Gaia su «Torre Angela da vicino»)
        s.umbriel=s.S.get("voce",{}).get("nome","Umbriel")=="Umbriel"; os.makedirs(f"{s.dir}/assets/img",exist_ok=True)
        if not os.path.exists(f"{V}/{KIT}/righe.json"):             # prima volta: le frasi fisse arrivano dal magazzino
            os.makedirs(f"{V}/{KIT}",exist_ok=True); K=json.load(open(f"{QUI}/modello/kit-voci.json"))
            for i,_ in enumerate(K): subprocess.run(["ffmpeg","-v","error","-y","-i",f"{MAG}/../voci/kit-vip-umbriel-{i+1:02d}.mp3","-ar","48000",f"{V}/{KIT}/{i:02d}.wav"],check=True)
            json.dump(K,open(f"{V}/{KIT}/righe.json","w"),ensure_ascii=False)
        k=f"{V}/{KIT}/righe.json"; s.kit={x["testo"] for x in json.load(open(k))} if os.path.exists(k) else set()
        s.righe=[]                      # una riga = una frase letta; una scena che comincia con «+» continua la frase di prima
        for i,c in enumerate(s.S["scene"]):
            if c["tipo"]=="invito": c.setdefault("dice",INVITO)
            if c["tipo"]=="domanda": c.setdefault("dice",CAPITO if s.B else CHI)
            if c["tipo"]=="provino": c.setdefault("dice",MANDA); c.setdefault("riga1","MANDALO A UN VICINO"); c.setdefault("riga2","che non lo sa")
            if c["tipo"]=="orgoglio": c.setdefault("sopra","È ROBA DI"); c.setdefault("sotto",("QUARTIERE " if s.q=="Prati" else "")+s.z.upper())
            c["pz"]=[]                  # pezzi di voce della scena: (riga, prima parola, ultima parola)
            for j,d in enumerate(x.strip() for x in c.get("dice","").split("|")):   # «|» = nella stessa scena, frase nuova dopo una pausa
                if d.startswith("+"): a=len(s.righe[-1]["testo"].split()); s.righe[-1]["testo"]+=" "+d[1:].strip()
                else: a=0; s.righe.append(dict(testo=d,scena=i,pezzo=j,kit=s.umbriel and d in s.kit))
                c["pz"].append([len(s.righe)-1,a,len(s.righe[-1]["testo"].split())])

    # ------------------------------------------------------------------ controllo
    def controlla(s):
        S,E,A=s.S,[],[]; sc=S["scene"]; tipi=[c["tipo"] for c in sc]; F=S["foto"]
        f=S.get("filtro",{})
        for k,d in (("fatto_noto","il fatto lo conosce anche chi non sa il nome?"),("legame","il legame con il quartiere ha una fonte?"),("foto_persona","c'è una foto della persona con licenza chiara?")):
            if not str(f.get(k,"")).strip(): E.append(f"filtro «{k}» vuoto: {d} Se la risposta è no, questo VIP non va in questo format")
        pos=-1
        ordine=ORDINE_B if s.B else ORDINE
        for t in ordine:
            if t not in tipi: E.append(f"manca la scena «{t}»"); continue
            if tipi.index(t)<pos: E.append(f"la scena «{t}» è fuori posto: l'ordine è {' → '.join(ordine)}")
            pos=tipi.index(t)
        if not s.B and not {"strade","luogo"}&set(tipi): E.append("servono le vie del quartiere: aggiungi «strade» o «luogo»")
        if tipi[0]!=ordine[0]: E.append(f"il reel comincia con «{ordine[0]}»")
        g=sc[0]; ap=" ".join([g.get("sotto","")]+[r["testo"] for r in s.righe[:3]])
        if n0(s.z) not in n0(g.get("sotto","")): E.append(f"«sotto» dell'aggancio deve nominare {s.z}: è il primo testo che si legge")
        if s.q=="Prati" and not("quartiere prati" in g.get("sotto","").lower() and "quartiere Prati" in ap): E.append("Prati: «quartiere Prati» nel primo testo e nella prima frase")
        nome=[n0(x) for x in S["persona"].split() if len(x)>3]; iN=tipi.index("nome") if "nome" in tipi else len(sc)
        for c in sc[:iN]:
            t=json.dumps({k:v for k,v in c.items() if k not in("foto","sfondo","carta")},ensure_ascii=False)
            if any(re.search(r"\b"+x+r"\b",unicodedata.normalize("NFD",t.lower())) for x in nome) and c["tipo"]!="luogo": E.append(f"il nome si legge o si sente prima della rivelazione (scena «{c['tipo']}»)")
        usate=set()
        for c in sc:
            for k in("foto","sfondo","carta","striscia"):
                if isinstance(c.get(k),str): usate.add(c[k])
            for q in c.get("vie",[])+c.get("pezzi",[]): usate.add(q[0])
            for q in c.get("lista",[]): usate.add(q["foto"])
        usate|={S.get("volto","")}-{""}
        for n in sorted(usate-set(F)): E.append(f"foto «{n}» usata ma non descritta in «foto»")
        for n,v in F.items():
            for k in("credito","fonte","licenza") if v.get("manca") else ("file","credito","fonte","licenza"):
                if not str(v.get(k,"")).strip(): E.append(f"foto «{n}»: manca «{k}»")
            if v.get("manca"): A.append(f"foto «{n}»: MANCA, c'è un segnaposto (il video finale non parte)"); continue
            if not s.percorso(v.get("file","")): E.append(f"foto «{n}»: il file non c'è ({v.get('file')})")
            l=v.get("licenza","").lower()
            if l and (not any(x in l for x in LICENZE) or re.search(r"\b(nc|nd)\b",l)): (A if "verificare" in l else E).append(f"foto «{n}»: licenza da controllare ({v['licenza']})")
        if len(F)<10: A.append(f"solo {len(F)} foto: ne servono 10-14, altrimenti il provino finale si ripete")
        if not S.get("fonti"): E.append("mancano le fonti dei fatti")
        tutto=" ".join(r["testo"] for r in s.righe)
        # 24 dicembre 2026, richieste di Riccardo: non confondersi con «Chi era?» e niente annate
        if re.search(r"\bchi (era|è|e')\b",tutto.lower()) and S.get("approvato")!="riccardo": E.append("«chi era» è l'altra rubrica: la domanda dei VIP è «Sai di chi parlo?»")
        if any(c["tipo"] in("strade","luogo") for c in sc[:tipi.index("domanda") if "domanda" in tipi else 0]): E.append("la via si vede solo dopo la domanda: un VIP parte dal fatto, non dalla strada")
        anni=re.compile(r"\b(mille\w+cento\w*|duemila\w*)\b"); visti=[r["testo"][:50] for r in s.righe if anni.search(r["testo"].lower())]+[str(c[k]) for c in sc for k in("grande","etichetta","sotto") if re.search(r"\b(1[5-9]|20)\d\d\b",str(c.get(k,"")))]
        if visti and S.get("approvato")!="riccardo": E.append(f"niente annate, stancano: {visti}. Al posto della data racconta una scena")
        if re.search(r"\b(IA|AI|intelligenza artificiale)\b",tutto): E.append("il testo parla di IA")
        for r in s.righe:
            if len(r["testo"].split())>26: A.append(f"frase lunga ({len(r['testo'].split())} parole): «{r['testo'][:60]}…»")
            if re.search(r"\d",r["testo"]): E.append(f"numeri in lettere nella voce: «{r['testo'][:60]}»")
        st=s.tempi(True)["dur"]
        if not 40<=st<=58: A.append(f"durata stimata {st:.0f} s: l'obiettivo è 45-55")
        print(f"{s.id}: {len(sc)} scene, {len(F)} foto, {len(tutto.split())} parole, circa {st:.0f} s"); [print("  ERRORE:",e) for e in E]; [print("  attenzione:",a) for a in A]
        return not E

    # ------------------------------------------------------------------ foto
    def percorso(s,f):
        for p in (f,f"{MAG}/{f}",f"{QUI}/foto/{f}",f"{s.dir}/foto/{f}",f"{LAB}/{f}"):
            if f and os.path.isfile(p): return p
    def foto(s):
        r=np.random.default_rng(4); log={}; lp=f"{s.dir}/foto.log.json"; old=json.load(open(lp)) if os.path.exists(lp) else {}
        def bn(a,g,gr):
            y=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY).astype(np.float32); p,q=np.percentile(y,(.8,99.3)); y=np.clip((y-p)/max(q-p,1),0,1)**g; y=y*y*(3-2*y)*.55+y*.45
            n=cv2.GaussianBlur(r.standard_normal(y.shape).astype(np.float32),(0,0),.9); y=np.clip(y*255+n*gr*1.6,0,255); return cv2.merge([np.clip(y*.965,0,255),np.clip(y*.99,0,255),y]).astype(np.uint8)
        for n,v in s.S["foto"].items():
            if v.get("manca"):
                o=f"{s.dir}/assets/img/{n}.webp"; a=np.full((1920,1200,3),(58,50,46),np.uint8); cv2.ellipse(a,(600,760),(250,330),0,0,360,(92,82,76),-1,cv2.LINE_AA); cv2.ellipse(a,(600,1760),(560,620),0,180,360,(92,82,76),-1,cv2.LINE_AA); cv2.putText(a,"QUI LA SUA FOTO",(235,520),cv2.FONT_HERSHEY_DUPLEX,2.6,(235,235,235),5,cv2.LINE_AA); cv2.imwrite(o,a); continue
            p=s.percorso(v["file"]); k=hashlib.md5((json.dumps(v,sort_keys=True)+str(os.path.getsize(p))).encode()).hexdigest(); o=f"{s.dir}/assets/img/{n}.webp"; log[n]=k
            if old.get(n)==k and os.path.exists(o): continue
            a=cv2.imread(p); h,w=a.shape[:2]
            if v.get("taglio"): x0,y0,x1,y1=[int(q*(w if i%2==0 else h)) if max(v["taglio"])<=1 else int(q) for i,q in enumerate(v["taglio"])]; a=a[y0:y1,x0:x1]
            h,w=a.shape[:2]; t=v.get("tono","bn"); m=max(h,w); z=2300/m if m>2300 else min(3.0,1500/m) if m<1100 and t in("bn","colore","caldo") else 1
            if t=="carta": z=max(1,min(2.2,560/w)) if w<560 else 1
            if z!=1: a=cv2.resize(a,None,fx=z,fy=z,interpolation=cv2.INTER_AREA if z<1 else cv2.INTER_LANCZOS4)
            if z>1.2 and t!="carta": a=cv2.addWeighted(a,1.35,cv2.GaussianBlur(a,(0,0),2.2),-.35,0)
            if t=="bn": a=bn(a,v.get("gamma",1.0),5 if z>1 else 7)
            elif t=="colore":
                H=cv2.cvtColor(a,cv2.COLOR_BGR2HSV).astype(np.float32); H[...,1]=np.clip(H[...,1]*v.get("satura",1.14),0,255); a=np.clip((cv2.cvtColor(H.astype(np.uint8),cv2.COLOR_HSV2BGR).astype(np.float32)-128)*1.06+130,0,255).astype(np.uint8)
            elif t=="caldo":                       # foto da album: colori scoloriti e caldi, neri alzati
                f=a.astype(np.float32); y=f.mean(2,keepdims=True); f=y+(f-y)*v.get("satura",.72); f=f*.80+np.array([26,38,52],np.float32); f*=np.array([.90,1.0,1.07],np.float32); a=np.clip(f+cv2.GaussianBlur(r.standard_normal(f.shape[:2]).astype(np.float32),(0,0),.9)[...,None]*7,0,255).astype(np.uint8)
            elif t=="carta": y=np.clip((cv2.cvtColor(a,cv2.COLOR_BGR2GRAY).astype(np.float32)-40)/185,0,1); a=np.stack([24+y*190,30+y*205,34+y*212],-1).clip(0,255).astype(np.uint8)
            elif t=="sagoma":
                M=(a.min(2)>v.get('soglia',236)).astype(np.uint8); ff=np.zeros((a.shape[0]+2,a.shape[1]+2),np.uint8); cv2.floodFill(M,ff,(2,2),2); al=cv2.GaussianBlur(cv2.erode(np.where(M==2,0,255).astype(np.uint8),np.ones((3,3),np.uint8)),(0,0),1.1)
                b=bn(a,.95,4) if v.get("bn",True) else a; ys,xs=np.where(al>40); a=np.dstack([b,al])[ys.min():ys.max()+1,xs.min():xs.max()+1]
            cv2.imwrite(o,a,[cv2.IMWRITE_WEBP_QUALITY,90]); print("  foto",n,f"{a.shape[1]}x{a.shape[0]}",t)
        json.dump(log,open(lp,"w"))
        for f in glob.glob(f"{s.dir}/assets/img/*.webp"):
            if os.path.basename(f)[:-5] not in s.S["foto"]: os.remove(f)

    # ------------------------------------------------------------------ voce
    def lette(s):
        p=f"{V}/{s.vn}/righe.json"; return json.load(open(p)) if os.path.exists(p) else []
    def voce(s,quali=None):
        L={i:r for i,r in enumerate(s.lette())}; T=[i for i,r in enumerate(s.righe) if not r["kit"] and (quali is not None and i in quali or quali is None and (i not in L or L[i]["testo"]!=s.righe[i]["testo"] or not os.path.exists(f"{V}/{s.vn}/{i:02d}.wav")))]
        if not T: print("voce già pronta: nessuna spesa"); return True
        if not s.controlla(): print("la scheda ha errori: non spendo"); return False
        k=1
        while os.path.exists(f"{V}/{s.vn}-g{k}.txt"): k+=1
        g=f"{s.vn}-g{k}"; vo=s.S.get("voce",{}); open(f"{V}/{g}.txt","w").write("\n".join(s.righe[i]["testo"] for i in T)+"\n")
        open(f"{V}/{g}.stile","w").write(open(f"{QUI}/modello/voce.stile").read()+"\n"+vo.get("stile","")+"\nPace: lively, no dragging; leave a clear one-second pause after each line.\n")
        r=sh("python3",f"{LAB}/tools/tts.py",g,vo.get("nome","Umbriel")); print(r.stdout.strip()[-300:])
        if r.returncode or not os.path.exists(f"{V}/{g}.wav"): print("lettura non riuscita: se è un 429 si riprova dopo le 9"); return False
        sh("python3",f"{LAB}/tools/align.py",g); sh("python3",f"{LAB}/tools/cut.py",g,str(vo.get("vel",1.12)),"0.20"); N=json.load(open(f"{V}/{g}/righe.json")); os.makedirs(f"{V}/{s.vn}",exist_ok=True)
        for j,i in enumerate(T): shutil.copy(f"{V}/{g}/{j:02d}.wav",f"{V}/{s.vn}/{i:02d}.wav"); L[i]=N[j]
        s.salva_righe(L); print("ricorda: segna la spesa in claude/spese-strumenti.md e la voce nel magazzino"); return s.riascolta(T)
    def salva_righe(s,L):
        out=[]
        for i,r in enumerate(s.righe):
            if r["kit"]:
                K=json.load(open(f"{V}/{KIT}/righe.json")); j=[x["testo"] for x in K].index(r["testo"]); shutil.copy(f"{V}/{KIT}/{j:02d}.wav",f"{V}/{s.vn}/{i:02d}.wav"); out.append(K[j])
            else: out.append(L[i])
        json.dump(out,open(f"{V}/{s.vn}/righe.json","w"),ensure_ascii=False,indent=0)
    def riascolta(s,quali=None):
        from faster_whisper import WhisperModel
        try: from num2words import num2words
        except ImportError: num2words=None
        m=WhisperModel("medium",device="cpu",compute_type="int8",cpu_threads=2); male=[]
        def pl(x):
            if num2words: x=re.sub(r"\d+",lambda q:num2words(int(q.group()),lang="it"),x)
            return n0(x)
        for i,r in enumerate(s.lette()):
            if quali is not None and i not in quali: continue
            x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f"{V}/{s.vn}/{i:02d}.wav","-af","adelay=200,apad=pad_dur=0.6","-ac","1","-ar","16000","-f","s16le","-"],capture_output=True).stdout,np.int16).astype(np.float32)/32768
            t=" ".join(q.text.strip() for q in m.transcribe(x,language="it",beam_size=5,condition_on_previous_text=False)[0]); k=difflib.SequenceMatcher(None,pl(r["testo"]),pl(t)).ratio(); ok=k>=.93
            print(f"  {i:2d} {'ok ' if ok else 'NO '}{k:.2f} | {r['testo']}"+("" if k>.985 else f"  →  {t}")); male+=[] if ok else [i]
        if male: print(f"  da controllare o rileggere: fai.py <scheda> rileggi {','.join(map(str,male))}")
        return True

    # ------------------------------------------------------------------ tempi: tutto parte dalla voce
    def tempi(s,stima=False):
        L=None if stima else s.lette(); righe=[]
        if not L or len(L)!=len(s.righe) or any(a["testo"]!=b["testo"] for a,b in zip(L,s.righe)):
            if not stima and not os.environ.get("SENZA_VOCE"): sys.exit("la voce non c'è o non corrisponde alla scheda: prima «voce» (oppure SENZA_VOCE=1 per una prova muta)")
            for r in s.righe:
                P=[];t=.05
                for w in r["testo"].split(): d=.065+.044*len(w); P.append([w,round(t,3),round(t+d*.94,3)]); t+=d+(.22 if w[-1] in ".:?!" else .08 if w[-1]=="," else 0)
                righe.append(dict(testo=r["testo"],dur=round(t+.02,3),parole=P))
            stima=True
        else: righe=L
        sc=copy.deepcopy(s.S["scene"]); t=.10; TR=[]
        for i,r in enumerate(righe):
            c=sc[s.righe[i]["scena"]]                                          # la scena che apre la frase
            if s.righe[i]["pezzo"]==0: t+=c.get("attesa",1.30 if c["tipo"]=="strade" else 0)
            TR.append(t); u=[x for x in sc if any(z[0]==i for z in x["pz"])][-1]; dentro=i+1<len(righe) and s.righe[i+1]["scena"]==u_i(sc,u) and s.righe[i+1]["pezzo"]>0
            t+=r["dur"]+(u.get("pausa_interna",.26) if dentro else u.get("pausa",PAUSA.get(u["tipo"],.28)))
        dur=round(round(t*30)/30,4)
        for i,c in enumerate(sc):
            c["i"]=i; c["parole"]=[[w[0],round(TR[z]+w[1],3),round(TR[z]+w[2],3)] for z,a,b in c["pz"] for w in righe[z]["parole"][a:b]]; a=c["parole"][0][1]
            c["fine_voce"]=c["parole"][-1][2]; c["t0"]=0 if i==0 else a-.12 if c["pz"][0][1]==0 else a-.09
        def q(c,k,d=None):
            """momento di una parola detta nella scena: «Roma», «Roma#2», «Roma+0.3»; un numero è un ritardo dall'inizio della scena"""
            if k is None: return d
            if isinstance(k,(int,float)): return c["t0"]+k
            m=re.match(r"^(.*?)(?:#(\d+))?([+-][\d.]+)?$",k); P=[w for w in c["parole"] if n0(w[0]).startswith(n0(m[1])) or n0(re.split("['’]",w[0])[-1]).startswith(n0(m[1]))]
            if not P: sys.exit(f"scena {c['i']} ({c['tipo']}): la parola «{k}» non è in «{' '.join(w[0] for w in c['parole'])}»")
            return P[min(int(m[2] or 1),len(P))-1][1]+float(m[3] or 0)-.06
        def trova(c,testo,d):
            if isinstance(testo,list): testo=testo[0]
            w=[x for x in c["parole"] if n0(testo.split()[0]) and n0(testo.split()[0]) in(n0(x[0]),n0(re.split("['’]",x[0])[-1]))]; return w[0][1]-.06 if w else d
        for i,c in enumerate(sc):
            if c.get("taglio_su"): c["t0"]=q(c,c["taglio_su"])-.02
            if c["tipo"]=="strade": f=sc[i-1]["fine_voce"]+.20; c["ts"]=[round(f+.42*j,3) for j in range(len(c["vie"]))]; c["t0"]=f
        for i,c in enumerate(sc):
            if c["tipo"]=="nome":
                p=sc[i-1]; r=c["parole"][0][1]-.06
                if p["tipo"]=="luogo" and p.get("nascondi"): p["svela"]=round(r,3); c["t0"]=r+.52
                else: c["t0"]=r
        for i,c in enumerate(sc): c["t0"]=round(max(0,c["t0"]),3); c["t1"]=round(sc[i+1]["t0"],3) if i+1<len(sc) else dur
        for i,c in enumerate(sc):
            t0,k=c["t0"],c["tipo"]
            if c.get("grande"): c["tg"]=q(c,c.get("grande_quando"),trova(c,c["grande"],t0))
            if c.get("etichetta"): c["te"]=q(c,c.get("etichetta_quando"),t0+.05)
            if c.get("nota"): c["tn"]=q(c,c["nota"].get("quando"),t0+.35)
            if c.get("cerchio") and k!="insieme" or c.get("cerchio_quando"): c["tk"]=q(c,c.get("cerchio_quando"),t0+.30)
            if k=="quartiere": c["tg"]=q(c,c.get("quando"),trova(c,s.z,t0+1.0)); c.setdefault("grande",s.z.upper())
            if k=="oggetto" and c.get("nastro"): c["tn"]=q(c,c["nastro"].get("quando"),t0+.4)
            if k=="pagine": c["tf"]=q(c,c.get("ferma"),t0+1.4)+.06
            if k=="documento": c["te"]=q(c,c.get("quando"),trova(c,c["evidenzia"].split()[-1],t0+.6))
            if k=="titolo": c["tr"]=[round(trova(c,x,t0+.35*j),3) for j,x in enumerate(c["righe"])]
            if k=="ritagli": c["tp"]=[round(t0+.38+.24*j,3) for j in range(len(c["pezzi"]))]
            if k=="domanda": c["tg"]=q(c,c.get("quando"),t0+.10)
            if k=="invito": c["tg"]=q(c,"Ma")+.04; c["tap"]=round(c["fine_voce"]-.12,3)
            if k=="strade": c["tg"]=c["parole"][0][1]-.04
            if k=="luogo": c["tn"]=q(c,c.get("via_quando"),trova(c,c["via"].split()[-1],t0+.3)); c["tk"]=q(c,c.get("civico_quando"),trova(c,"numero",t0+1.0)) if c.get("civico") else 0
            if k=="insieme": c["tt"]=[round(q(c,x[1]),3) for x in c.get("targhette",[])]; c["targhette"]=[x[0] for x in c.get("targhette",[])]
            if k=="premio": c["tw"]=[round(trova(c,x,t0+.3*j),3) for j,x in enumerate(c["parole_grandi"])]; c["parole_g"]=c["parole_grandi"]
            if c.get("lista"): c["tl"]=[round(max(t0,q(c,x.get("quando"),t0+.9*j)),3) if j else t0 for j,x in enumerate(c["lista"])]; [x.pop("quando",None) for x in c["lista"]]
            if k=="incontro": c["tf"]=round(q(c,c.get("fumetto_quando"),t0+.8),3)
            if k=="frase": c["tr"]=[round(q(c,x),3) for x in c["righe_quando"]] if c.get("righe_quando") else [round(trova(c,x,t0+.4*j),3) for j,x in enumerate(c["righe"])]
            if k=="appello": c["tb"]=round(q(c,c.get("casella_quando"),t0+1.0),3)
            if k=="orgoglio": c["tg"]=q(c,c.get("quando"),trova(c,s.z,t0+.5))
            if k=="istantanea" and c.get("cerchio_quando"): c["tk"]=q(c,c["cerchio_quando"])
            if k=="richiamo": c["tg"]=q(c,c.get("quando"),trova(c,s.S["scene"][0]["grande"],t0+.6))
            if s.S.get("stacchi",True) and k in("foto","istantanea","insieme","premio") and not c.get("fermo") and c["t1"]-t0>2.1:
                w=[x[1] for x in c["parole"] if t0+1.0<x[1]<c["t1"]-.8]                      # lo stacco cade sull'inizio di una parola, a circa meta'
                if w: c["tc"]=round(min(w,key=lambda x:abs(x-(t0+.5*(c["t1"]-t0))))-.05,3)
        muto=[[c["t0"]-.77,c["t0"]-.02] for c in sc if c.get("entra")=="riavvolgi"]
        for c in sc:
            if c.get("sottotitoli_da"): muto.append([c["t0"]-.02,q(c,c["sottotitoli_da"])-.01])
            elif c["tipo"]=="gancio": muto.append([0,c["fine_voce"]+.12])
            elif not c.get("sottotitoli",c["tipo"] not in MUTI): muto.append([c["t0"]-.02,c["t1"]-.02])
        b=[c for c in sc if (c["i"]==s.S["banner_scena"] if "banner_scena" in s.S else c["t0"]>=13 and c["tipo"] not in("documento","domanda","invito"))]; b=b[0] if b else sc[3]; ba=b.get("tf",b["t0"])+.25
        inv=next(c for c in sc if c["tipo"]=="domanda")["t0"]
        return dict(dur=dur,scene=sc,TR=TR,righe=righe,muto=[[round(x,3) for x in m] for m in muto],banner=[round(ba,3),round(min(ba+3.1,inv-.3),3)],stima=stima,parole=[[w[0],round(TR[i]+w[1],3),round(TR[i]+w[2],3)] for i,r in enumerate(righe) for w in r["parole"]])

    # ------------------------------------------------------------------ suoni
    def suoni(s,T):
        g=GESTI[s.S.get("gesto","flash")]; sc=T["scene"]; fx=[]; vary=[1,1.05,.95,1.08,.97]
        def X(f,t,v,**k): fx.append(dict(f=f,t=round(max(0,t),3),g=v,**k))
        def G(t,v,forte=False):
            for j,f in enumerate(g[1] if forte else (g[0],)): X(f,t,v-(4 if j else 0),rate=1 if forte else vary[len(fx)%5])
        G(0,-1,True); G(.36,-9)
        for i,c in enumerate(sc):
            k,t=c["tipo"],c["t0"]
            if i and c.get("entra")=="pellicola": X("avanza.wav",t-.32,-2); X("avanza.wav",t-.05,-5,rate=1.2)
            elif i and c.get("entra")=="riavvolgi": X("avanza.wav",t-.75,-3,rate=1.25); X("avanza.wav",t-.42,-4,rate=1.5); X("blocco.wav",t-.03,-5)
            elif i and k not in("pagine","documento","nome","orgoglio","invito","strade","quartiere"): G(t,-4)
            if c.get("tc"): G(c["tc"],-11)
            if k=="quartiere": X("vento.wav",t-.1,-9,dur=.8,rate=.8); X("penna1.wav",c["tg"],-6,dur=.8); X("sbam.wav",c["tg"]+.02,-9)
            if k=="foto" and c.get("grande") and c["tg"]>t+.2: X("sbam.wav",c["tg"],-10)
            if k=="oggetto":
                [G(t+q,-5) for q in c.get("scatti",[0,.75,1.25])[1:]]
                if c.get("nastro"): X("scotch.wav",c["tn"]-.02,-5); X("penna0.wav",c["tn"]+.5,-8,dur=.6)
            if k=="indizi": [ (G(z,-4),X("sbam.wav",z,-9)) for z in c["tl"][1:]]
            if k=="ricordo": [ (X("carta.wav",z+.02,-5),X("manata.wav",z+.15,-11)) for z in c["tl"]]
            if k=="incontro": X("blob1.wav",c["tf"],-6)
            if k=="frase": [X("sbam.wav",z,-8) for z in c["tr"]]
            if k=="appello": X("blob2.wav",c["tb"],-6); X("msg.wav",c["tb"]+.2,-12)
            if k=="istantanea": X("carta.wav",t+.02,-4); X("manata.wav",t+.16,-9); X("penna1.wav",c["tk"],-7,dur=.6) if c.get("tk") else None
            if k=="pagine": X("pagine.wav",t+.05,-3); X("manata.wav",c["tf"]-.01,-6)
            if k=="documento": X("carta.wav",t,-8); X("sfrega.wav",c["te"],-5,dur=.6); X("sbam.wav",c["te"]+.02,-6)
            if k=="titolo": [X("tic.wav",q,-7,rate=1+.05*j) for j,q in enumerate(c["tr"])]
            if k=="ritagli": X("strappo0.wav",t,-6); [X("carta.wav",q,-7,rate=vary[j%5]) for j,q in enumerate(c["tp"])]
            if k=="domanda": X("penna2.wav",c["tg"]+.05,-7,dur=.7)
            if k=="invito": X("battito.wav",t+.05,-9); X("tic.wav",c["tg"],-5); X("penna0.wav",c["tg"]+.3,-9,dur=.6); X("carica.wav",c["tap"]-1,-18,dur=1.0); G(c["tap"],0,True)
            if k=="strade": X("sbam.wav",c["ts"][0],-8); [G(q,-4) for q in c["ts"][1:]]
            if k=="luogo" and c.get("civico"): X("tic.wav",c["tk"],-6)
            if k=="nome":
                r=sc[i-1].get("svela"); X("carica.wav",(r or t)-.62,-17,dur=.6)
                if r: G(r,0,True); X("sbam.wav",r+.03,-6)
                G(t,-4 if r else 0,not r); X("sbam.wav",t+.03,-5); X("chi-era-applausi-all-opera-01.mp3",t,-13,dur=2.2,fout=1.3) if c.get("applausi",True) else None
            if k=="insieme": X("penna1.wav",t+.28,-9,dur=.6); [X("tic.wav",q,-6,rate=1+.1*j) for j,q in enumerate(c["tt"])]
            if k=="premio": X("carta.wav",t+.1,-6) if c.get("carta") else None; X("penna0.wav",c["tw"][0],-9,dur=.8)
            if k=="orgoglio": X("vento.wav",t-.25,-8,dur=.6); X("sbam.wav",t+.02,-3); G(t+.05,-5,True)
            if k=="provino": X("adesivo.wav",t+.05,-3); X("vento.wav",T["dur"]-.35,-12,dur=.34)
        return sorted(fx,key=lambda x:x["t"])

    # ------------------------------------------------------------------ montaggio
    def monta(s,stima=False):
        s.foto(); T=s.tempi(stima); S=s.S; m=S.get("musica",{"f":"vip-pop-cool-01.mp3"}); inv=next(c for c in T["scene"] if c["tipo"]=="invito"); rip=T["scene"][inv["i"]+1]["t0"]; da=m.get("da",0)
        M=dict(dur=T["dur"],target=-14.5,fine=.05,voce=[] if T["stima"] else [dict(n=s.vn,r=i,t=round(t,3)) for i,t in enumerate(T["TR"])],musica=[dict(f=m["f"],t=0,a=round(inv["t0"]+.05,3),g=0,da=da,fin=.02,fout=.18),dict(f=m["f"],t=round(rip-.02,3),g=0,da=round(da+inv["t0"],2),fin=.02,fout=.2)],sfx=s.suoni(T))
        json.dump(M,open(f"{s.dir}/mix.json","w"),ensure_ascii=False,indent=1); shutil.copytree(f"{QUI}/modello/assets",f"{s.dir}/assets",dirs_exist_ok=True); shutil.copy(f"{QUI}/modello/motore.js",f"{s.dir}/motore.js")
        for c in T["scene"]:
            if c["tipo"]=="premio": c["parole"]=c["parole_g"]
            for k in("dice","pz","parole_grandi","parole_g"): c.pop(k,None)
            if c["tipo"]!="premio": c.pop("parole",None)
        D=dict(formato="prima" if s.B else "fatto",colore=S.get("colore","#ff6238" if s.B else "#ffd21f"),id=s.id,quartiere=s.q,zona=s.z,handle=S["handle"],gesto=S.get("gesto","flash"),volto=S["volto"],nastro=S.get("nastro_foto",[]),dur=T["dur"],scene=T["scene"],muto=T["muto"],banner=T["banner"],parole=T["parole"],foto={n:{k:v[k] for k in("credito","c","tono","fuori") if k in v} for n,v in S["foto"].items()})
        open(f"{s.dir}/dati.js","w").write("window.VIP="+json.dumps(D,ensure_ascii=False)+";")
        im="".join(f'<img data-n="{n}" src="assets/img/{n}.webp">' for n in S["foto"]); h=open(f"{QUI}/modello/pagina.html").read()
        for k,v in(("@DUR@",str(T["dur"])),("@TITOLO@",f"{S['persona']} · {s.q}"),("@IMG@",im),("@QU@",s.q.upper()),("@HANDLE@",S["handle"]),("#ffd21f/*parola*/",D["colore"])): h=h.replace(k,v)
        open(f"{s.dir}/index.html","w").write(h); return T
    def prova(s,tt=()):
        T=s.monta(bool(os.environ.get("SENZA_VOCE")) and not s.lette()); tt=[float(x) for x in tt] or [round(min(c["t1"]-.12,max(c["t0"]+.55*(c["t1"]-c["t0"]),c.get("tg",0)+.3)),2) for c in T["scene"]]+[T["dur"]-.05]
        o=f"/tmp/prova-{s.id}.jpg"; r=sh("node",f"{LAB}/tools/scatti.mjs",s.dir,o,*map(str,tt)); print("\n".join(l for l in r.stdout.split("\n") if "ERR" in l)); print(o,f"durata {T['dur']} s","(tempi stimati)" if T["stima"] else ""); print([(c["tipo"],c["t0"]) for c in T["scene"]])
    def video(s):
        if not s.controlla() or not os.environ.get("BOZZA") and any(v.get("manca") for v in s.S["foto"].values()): print("manca una foto: niente video"); return False
        T=s.monta(); print(sh("python3",f"{LAB}/tools/mix2.py",s.dir).stdout.strip()[-260:]); l=sh("npx","hyperframes@0.10.15","lint",".",cwd=s.dir,env={**os.environ,"HYPERFRAMES_NO_TELEMETRY":"1"}); print((l.stdout+l.stderr).strip().split("\n")[-1])
        print(sh("bash",f"{LAB}/tools/render.sh",os.path.relpath(s.dir,LAB),s.out).stdout.strip()); print(sh("bash",f"{LAB}/tools/finisci.sh",s.out,"0.12",f"{s.dir}/assets/mix.wav").stdout.strip()[-120:]); s.misura(); s.didascalia()
    def misura(s):
        c=cv2.VideoCapture(f"{LAB}/out/{s.out}.mp4"); L=[]
        while True:
            ok,f=c.read()
            if not ok: break
            L.append(cv2.cvtColor(cv2.resize(f,(54,96)),cv2.COLOR_BGR2GRAY).mean())
        d=np.diff(L); up=[]
        for i in range(len(d)):
            if d[i]>22 and(not up or i/30-up[-1]>.09): up.append(i/30)
        k=max((sum(1 for u in up if t<=u<t+1) for t in np.arange(0,len(L)/30,.05)),default=0); print(f"lampi al secondo: {k}","(ok)" if k<=3 else "TROPPI: massimo 3, può dare fastidio agli occhi")
        r=sh("python3","/home/claude/da-vicino-macchina/formati-nuovi/tools/misura_stile.py",f"{LAB}/out/{s.out}.mp4").stdout; print(re.sub(r"\s+"," ",r)); sh("bash",f"{LAB}/tools/foglio.sh",f"{LAB}/out/{s.out}.mp4",f"/tmp/foglio-{s.id}.jpg","10","5"); print("foglio:",f"/tmp/foglio-{s.id}.jpg")
    def didascalia(s):
        S=s.S; us=[]
        for v in S["foto"].values():
            q=re.sub(r"^.*?foto(?: di)?:? ","",v["credito"]) if "foto" in v["credito"].lower() else v["credito"]
            if q not in us: us.append(q)
        t=S["didascalia"].strip()+"\n\nFoto: "+"; ".join(us)+".\nFonti: "+"; ".join(S["fonti"])+".\n"+("\n"+" ".join(S["hashtag"]) if S.get("hashtag") else ""); open(f"{LAB}/out/{s.out}.txt","w").write(t); print("didascalia:",len(t),"caratteri"+(" (troppo lunga: massimo 2200)" if len(t)>2200 else ""))

if __name__=="__main__":
    if len(sys.argv)<3: sys.exit(__doc__)
    f=sys.argv[1]; r=Reel(f if os.path.exists(f) else f"{QUI}/schede/{f}.json"); p=sys.argv[2]
    if p=="controlla": sys.exit(0 if r.controlla() else 1)
    elif p=="foto": r.foto()
    elif p=="voce": sys.exit(0 if r.voce() else 1)
    elif p=="rileggi": r.voce({int(x) for x in sys.argv[3].split(",")})
    elif p=="riascolta": r.riascolta()
    elif p=="prova": r.prova(sys.argv[3:])
    elif p=="video": r.video()
    elif p=="misura": r.misura()
    elif p=="didascalia": r.didascalia(); print(open(f"{LAB}/out/{r.out}.txt").read())
    elif p=="tutto": r.voce() and r.video()
    else: sys.exit(__doc__)
