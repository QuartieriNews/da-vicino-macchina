"""genera.py: liste di lavoro per quartiere (formati nuovi). Scrive piano/<quartiere>.csv; rilanciarlo non cancella la colonna «stato» già compilata."""
import json,re,csv,os,sys,unicodedata,collections
REPO="/home/claude/da-vicino-macchina"; OUT=f"{REPO}/formati-nuovi/piano"; os.makedirs(OUT,exist_ok=True)
rows=json.load(open("/home/claude/uscite/uscite.json")); reg=json.load(open(f"{REPO}/macchina/registro/registro.json"))
voci=[f.split("/")[-1] for f in open("/tmp/k/voci.txt").read().split()]
def n(s): return re.sub(r"[^a-z0-9]+","-",unicodedata.normalize("NFKD",s).encode("ascii","ignore").decode().lower()).strip("-")
STOP=set("via viale piazza largo lungomare di del della delle dei da de la le il san sant santa e a chi era puntata".split())
def eta(f):
    m=re.search(r"rev(\d+)",f); r=int(m[1]) if m else 0
    v=re.search(r"-v(\d)\.",f); return (r+100 if r else 0) + (50 if re.search(r"-p\d+\.",f) else 0) + (int(v[1])*10 if v else 5) - (60 if "galleria" in f else 0)
# voci corrette a mano (il nome del file non bastava)
GIUSTE={"scritto-qui-garbatella-02-ras-tafari-e-il-fiore-reciso":"scritto-qui-garbatella-02-ras-tafari-e-il-fiore-reciso-vindemiatrix.mp3","chi-era-aurelio-3":"chi-era-aurelio-pio-v-v3.mp3"}
def voce(rub,acc,idd,tit):
    if idd in GIUSTE: return GIUSTE[idd]
    a=n(acc).replace("-","-?")
    if "perche" in idd: c=[f for f in voci if f.startswith("perche-"+idd.replace("perche-","")) and "chiusura" not in f and "-b" not in f.split(".")[0][-3:]]
    elif idd.startswith("vip"): k=idd[4:]; c=[f for f in voci if f.startswith("vip-"+k)]
    elif idd.startswith("scritto"): 
        m=re.match(r"scritto-qui-([a-z-]+?)-(\d\d)",idd); c=[f for f in voci if m and f.startswith(f"scritto-qui-{m[1]}-{m[2]}")]
        if not c and m: c=[f for f in voci if re.match(rf"scritto-qui-{m[1].split('-')[0]}.*-{m[2]}-",f)]
    elif "quizzone" in idd or "falsa" in idd:
        k="quizzone" if "quizzone" in idd else "falsa"; num=re.search(r"-(\d+)$",idd); q=acc.split("-")[0]
        c=[f for f in voci if k in f and q in f and num and re.search(rf"-{num[1]}(-|\.)",f)]
        l=[f for f in c if "lettura" in f]
        if not l and len(c)>1: return re.sub(r"-[ab]\d+.*","",c[0])+f"-*.mp3 ({len(c)} frasi)"
        c=l or c
    elif idd.startswith("chi-era"):
        num=re.search(r"-(\d+)$",idd); pre=("chi-era-"+n(acc),"chi-era-"+n(acc).replace("-",""),"chi-era-"+acc.split("-")[0])
        C=[f for f in voci if f.startswith(pre)]; t=[w for w in n(tit).split("-") if w not in STOP and not w.isdigit() and w not in n(acc).split("-") and len(w)>2]
        s=collections.Counter({f:sum(w in f for w in t)+(5 if num and re.search(rf"-p{num[1]}(-|\.)",f) else 0) for f in C}); mx=max(s.values()) if s else 0; c=[f for f in C if mx and s[f]==mx]
    else: c=[]
    return sorted(c,key=eta)[-1] if c else ""
def tit(r):
    v=reg.get(r["id"]); 
    if v and v.get("titolo") and not v["titolo"].startswith(("vip ","scritto qui ","dipinto")): return v["titolo"]
    return r.get("didascalia","").strip().split("\n")[0][:110]
def scrivi(q,L,campi):
    p=f"{OUT}/{q}.csv"; old={}
    if os.path.exists(p): old={r["id"]:r.get("stato","") for r in csv.DictReader(open(p))}
    for r in L: r["stato"]=old.get(r["id"]) or r["stato"]
    with open(p,"w",newline="") as f: w=csv.DictWriter(f,campi); w.writeheader(); w.writerows(L)
FATTI={"perche-prati-05","perche-ostia-04","perche-monteverde-04","perche-garbatella-05"}
O=["prati","ostia","monteverde","garbatella","centocelle","montesacro"]; miss=[]
for q in O:
    L=[]
    for r in sorted([r for r in rows if r["account"]==q and "2026-12-25"<=r["data"]<="2027-01-10"],key=lambda r:(r["data"],r["ora"])):
        cer=re.search(r"_era_",r["id"]); v=voce(r["rubrica"],q,r["id"],(reg.get(r["id"]) or {}).get("titolo") or r["didascalia"].split("\n")[0]+" "+r["didascalia"][:400])
        if not v: miss.append(r["id"])
        L.append(dict(data=r["data"],ora=r["ora"],rubrica=r["rubrica"],id=r["id"],titolo=tit(r),voce=v,stato="mandato a Riccardo" if r["id"] in FATTI else "da fare",nota="" if v else ("senza voce: farlo per ultimo" if "Dipinto" in r["rubrica"] else "voce da trovare nei cataloghi")))
    scrivi(q,L,["data","ora","rubrica","id","titolo","voce","stato","nota"]); print(q,len(L),"senza voce",sum(not r["voce"] for r in L))
print("mancano",miss)
N=["primavalle","marconi","pietralata","cinecitta","torre-angela","aurelio","trieste-salario","cassia","torrino"]
for q in N:
    L=[];S=collections.Counter()
    for k,v in reg.items():
        if v.get("account")!=q or v.get("formato")!="reel" or v["rubrica"] in("dipinto-qui","il-weekend"): continue
        S[v["stato"]]+=1
        if v["stato"]=="cestino": continue
        f=voce(v["rubrica"],q,k,v.get("titolo",k)); 
        if not f: S["senza voce"]+=1; continue
        ist=" | ".join(i.get("cosa","")[:220] for i in v.get("istruzioni",[])) if v["stato"]=="da modificare" else ""
        vv=v.get("voti") or {}; L.append(dict(priorita={"confermato":1,"in calendario":1,"da confermare":2,"da modificare":3}.get(v["stato"],4),rubrica=v["rubrica"],id=k,titolo=v.get("titolo",""),voce=f,registro=v["stato"],voto=vv.get("contenuto",""),stato="da fare",nota=ist))
    L.sort(key=lambda r:(r["priorita"],-(float(r["voto"] or 0)))); scrivi(q,L,["priorita","rubrica","id","titolo","voce","registro","voto","stato","nota"])
    print(q,len(L),dict(collections.Counter(r["priorita"] for r in L)),dict(S))
