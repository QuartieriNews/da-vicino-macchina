"""consegna.py <nome> <quartiere> <id> <didascalia.txt> <variante> [si|attesa|no] : consegna un reel finito al laboratorio.
Mette <id>.mp4 e <id>.json nel ramo nuovo-<quartiere> (solo di questa chat) e fa il push. Per cambiare solo l'esito, rilanciarlo uguale con «si» o «no».
variante: nuovo-teatrino, nuovo-popup, nuovo-sotto, nuovo-strappo, nuovo-boh (Il weekend), nuovo-buco (Tutti al campo), nuovo-zitti (La schedina), nuovo-bocca (Una e' falsa), nuovo-marziano (VIP). Esito «si» = approvato da Riccardo o formato gia' approvato."""
import csv,json,os,re,subprocess,sys,datetime
n,q,i,df,va=sys.argv[1:6]; es=sys.argv[6] if len(sys.argv)>6 else "attesa"; assert es in("si","attesa","no") and re.fullmatch(r"nuovo-[a-z]+",va)
R="/home/claude/da-vicino-macchina"; D=f"/home/claude/consegna-{q}"; B=f"nuovo-{q}"; L=f"/home/claude/lab"
def g(*a,ok=True): return subprocess.run(["git","-C",D,*a],check=ok,capture_output=True,text=True)
_c=f"{R}/formati-nuovi/piano/{q}.csv"; rr={r["id"]:r for r in csv.DictReader(open(_c,encoding="utf8"))} if os.path.exists(_c) else {}; rr.update({r["id"]:r for r in csv.DictReader(open(f"{R}/formati-nuovi/piano/datati.csv",encoding="utf8")) if r["quartiere"]==q})
_p=f"{R}/formati-nuovi/produzione/prese/{i}.json"   # storie prese dal turno di produzione (dal 27/12): non stanno nel piano
if i not in rr and os.path.exists(_p): x=json.load(open(_p,encoding="utf8")); assert x["quartiere"]==q; rr[i]=dict(id=i,rubrica=x["rubrica"],titolo=x["titolo"])
assert i in rr,f"{i} non e' nella lista di {q} e non e' prenotata (produzione/turno.py prenota)"
c=open(df,encoding="utf8").read().strip()
_n=next((p for p in json.load(open(f"{R}/formati-nuovi/ricerca/pagine.json",encoding="utf8"))["pagine"] if p["id"]==q),{})
if es=="si" and _n.get("campagna")=="nuove" and va not in("nuovo-boh","nuovo-buco"):   # pagine nuove (28/12): senza esame passato non si consegna
    _e=f"{L_}/{n}/collaudo.json" if (L_:="/home/claude/lab") else ""; _x=json.load(open(_e,encoding="utf8")) if os.path.exists(_e) else {}
    if not _x.get("passa") or os.path.getmtime(_e)<os.path.getmtime(f"{L_}/out/{n}.mp4"): sys.exit("NON CONSEGNATO: manca l'esame passato su questo video (tools/collaudo.py misura, poi voto)")
for vietata in ("IA da fonti","con l'IA","intelligenza artificiale","realizzati dal codice"," QN "): assert vietata not in c,f"didascalia: togliere «{vietata}»"
assert "Disegni: Quartieri News." in c and "Scrivilo nei commenti" in c,"didascalia: mancano «Disegni: Quartieri News.» o «Scrivilo nei commenti»"
sys.path.insert(0,f"{R}/formati-nuovi/ricerca"); import rioni   # Prati, Monti, Testaccio… sono rioni, non quartieri (Riccardo, 30/12/2026)
_t=[c]+[open(f"{L}/{n}/{x}",encoding="utf8").read() for x in("scena.js","assets/parole.js") if os.path.exists(f"{L}/{n}/{x}")]; _t=[re.sub(r'", [\d.]+, [\d.]+(?:, "[^"]*")?\], \["'," ",t) for t in _t]
_z=[e for t in _t for e in rioni.errori(t)]; assert not _z,"NOME DEL POSTO SBAGLIATO (un rione non e' un quartiere; due quartieri si nominano tutti e due), correggere didascalia, voce o scritte: "+" | ".join(_z[:4])
if not os.path.isdir(D):
    url=subprocess.run(["git","-C",R,"remote","get-url","origin"],capture_output=True,text=True).stdout.strip()
    if subprocess.run(["git","-C",R,"ls-remote","--exit-code","--heads","origin",B],capture_output=True).returncode==0: subprocess.run(["git","clone","-q","--depth","1","--single-branch","--branch",B,url,D],check=True)
    else: os.makedirs(D); g("init","-q","-b",B); g("remote","add","origin",url); g("config","remote.origin.fetch",f"+refs/heads/{B}:refs/remotes/origin/{B}")
    for k in("user.name","user.email"):
        v=subprocess.run(["git","-C",R,"config",k],capture_output=True,text=True).stdout.strip()
        if v: g("config",k,v)
g("pull","-q","--rebase","origin",B,ok=False)   # prima si allinea al ramo: un'altra chat puo' aver consegnato intanto (26/12: conflitto sulle consegne con la voce provvisoria)
f=f"{D}/{i}.mp4"; src=f"{L}/out/{n}.mp4"
KIT=va in("nuovo-boh","nuovo-buco")
prov=os.path.exists(f"{L}/{n}/voce-provvisoria")   # lo scrive kit_scheda.py video: la voce vera deve ancora arrivare
if prov and es=="si": es="attesa"; print("voce provvisoria: consegnato con «attesa»")
if KIT and es!="no":   # reel fatti da una scheda: passano solo se sono come il reel di prova (soglie in kit_scheda.py)
    sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import kit_scheda; E=kit_scheda.qualita(n,va)
    if E: sys.exit("NON CONSEGNATO, da correggere:\n- "+"\n- ".join(E))
if os.path.exists(f): os.remove(f)   # 28/12: sempre dal video appena fatto. Prima confrontava le date e, nel clone appena scaricato, teneva il video vecchio con lo stesso id
if True:
    subprocess.run(["ffmpeg","-v","error","-y","-i",src,"-i",f"{L}/{n}/assets/mix.wav","-map","0:v","-map","1:a",*(["-c:v","copy"] if KIT else ["-c:v","libx264","-preset","veryfast","-crf","24","-maxrate","2600k","-bufsize","5200k","-pix_fmt","yuv420p"]),"-c:a","aac","-b:a","128k","-ar","48000","-shortest","-movflags","+faststart",f],check=True)
r=rr[i]; json.dump(dict(id=i,account=q,data=r.get("data",""),ora=r.get("ora",""),rubrica=r["rubrica"],titolo=r["titolo"],nome=n,variante=va,esito=es,**(dict(voce_provvisoria=True) if prov else {}),quando=datetime.datetime.now().isoformat(timespec="minutes"),didascalia=c),open(f"{D}/{i}.json","w",encoding="utf8"),ensure_ascii=False,indent=1)
g("add","-A"); x=g("commit","-q","-m",f"{q}: {i} ({es})",ok=False)
for _ in range(3):
    p=g("push","-q","-u","origin",B,ok=False)
    if p.returncode==0: break
    g("pull","-q","--rebase","origin",B,ok=False)
else: sys.exit("push non riuscito: "+p.stderr[-400:])
print("CONSEGNATO",B,i,es,f"{os.path.getsize(f)/1e6:.1f} MB")
