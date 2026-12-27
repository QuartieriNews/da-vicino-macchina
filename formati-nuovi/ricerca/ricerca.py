"""ricerca.py : attrezzi della ricerca dei soggetti (METODO.md). Niente rete a parte due file pubblici del pacco.
  gia <account>                                    tutto quello che la pagina ha gia' raccontato o ha in lista
  prossimo <giri.json> <rubrica>                   il prossimo quartiere (giri.json = i documenti della collezione «giri2»)
  unisci <account> <rubrica> <vecchio.json|-> <nuove.jsonl> <verifiche.jsonl|-> <uscita.json>"""
import csv,glob,json,os,re,sys,unicodedata,urllib.request
Q=os.path.dirname(os.path.abspath(__file__)); F=os.path.dirname(Q); R=os.path.dirname(F)
PAG=json.load(open(f"{Q}/pagine.json",encoding="utf8")); ID=[p["id"] for p in PAG["pagine"]]
CAMPO={"perche":"perche","quizzone":"quizzone","scritto-qui":"scritto","chi-era":"chi_era","vip":"vip"}
OBBL={"perche":["domanda","risposta","dettaglio","sotto"],"quizzone":["domanda","a","b","c","giusta","spiegazione","raddoppio","raddoppio_risposta"],"scritto-qui":["libro","autore","anno","scena","luogo","cosa_strana","pagina"],"chi-era":["via","persona"],"vip":["persona","luogo"]}
def slug(s): return re.sub(r"[^a-z0-9]+","-",unicodedata.normalize("NFD",s.lower()).encode("ascii","ignore").decode()).strip("-")[:60]
def leggi(p):
    T=open(p,encoding="utf8").read().strip()
    if T.startswith("["): return json.loads(T)
    return [json.loads(l) for l in T.splitlines() if l.strip().startswith("{")]
def gia(q):
    """lista di (rubrica, titolo) senza doppioni"""
    V=[]
    try:
        for x in json.load(urllib.request.urlopen("https://raw.githubusercontent.com/QuartieriNews/da-vicino-macchina/uscite/uscite.json",timeout=60)):
            if x["account"]==q: V.append((x["rubrica"],re.sub(r"\s+"," ",x["didascalia"].split("\n")[0])[:150]+"  ["+x["id"]+"]"))
    except Exception as e: print("(pacco non letto:",e,")",file=sys.stderr)
    p=f"{F}/piano/{q}.csv"
    if os.path.exists(p): V+=[(r["rubrica"],r["titolo"]+"  ["+r["id"]+"]") for r in csv.DictReader(open(p,encoding="utf8"))]
    V+=[(r["rubrica"],r["storia"]+"  (in lista)") for r in csv.DictReader(open(f"{F}/produzione/storie.csv",encoding="utf8")) if r["quartiere"]==q]
    for f in glob.glob(f"{F}/produzione/prese/*.json"):
        r=json.load(open(f,encoding="utf8"))
        if r["quartiere"]==q and r["stato"]!="lasciata": V.append((r["rubrica"],r["titolo"]+"  ["+r["id"]+"]"))
    p=f"{R}/macchina/registro/registro.json"
    if os.path.exists(p): V+=[(v["rubrica"],(v.get("titolo") or k)+"  ["+k+"]") for k,v in json.load(open(p,encoding="utf8")).items() if v.get("account")==q and v.get("stato")!="cestino"]
    o=[]; visti=set()
    for r,t in V:
        k=re.findall(r"\[(.*?)\]$",t); k=k[0] if k else t
        if k not in visti: visti.add(k); o.append((r,t))
    return sorted(o)
def prossimo(G,rub):
    c=CAMPO[rub]; D={d["id"]:d.get("data",d) for d in G}; O=PAG["ordine_primo_giro"][rub]
    for q in O:
        if D.get(q,{}).get(c+"_stato") not in("fatto","esaurito"): return q,"primo giro"
    v=[(D[q].get(c,0),D[q].get(c+"_data",""),q) for q in O if D.get(q,{}).get(c+"_stato")!="esaurito"]
    return (min(v)[2],"ripasso") if v else (None,"tutti esauriti")
if __name__=="__main__":
    a=sys.argv[1:]
    if a[0]=="gia":
        for r,t in gia(a[1]): print(f"{r} · {t}")
    elif a[0]=="prossimo": print(*prossimo(leggi(a[1]),a[2]))
    elif a[0]=="unisci":
        q,rub,vec,nuo,ver,out=a[1:7]; assert q in ID and rub in OBBL
        V=[] if vec=="-" else json.load(open(vec,encoding="utf8")); N=leggi(nuo); W={slug(x["titolo"]):x for x in (leggi(ver) if ver!="-" else [])}
        noti={x["id"] for x in V}; te={slug(x.get("titolo") or x.get("gancio","")) for x in V}; ok=[]; no=[]
        for x in N:
            t=x.get("titolo") or x.get("domanda") or x.get("persona") or ""; w=W.get(slug(t),{}); x.update(w.get("correzioni") or {}); x["verifica"]=w.get("verifica") or x.get("verifica") or "da rivedere: non verificata"
            e=[k for k in OBBL[rub] if not str(x.get(k,"")).strip()]+[k for k in("gancio","storia","legame") if not str(x.get(k,"")).strip()]; f=[y for y in x.get("fonti",[]) if str(y.get("url","")).startswith("http")]
            if e: no.append((t,"mancano "+", ".join(e))); continue
            if len(f)<2: no.append((t,"meno di due fonti")); continue
            if re.match(r"sbagliat|fals",x["verifica"],re.I): no.append((t,x["verifica"])); continue
            if rub=="quizzone" and (x["giusta"] not in "abc" or len(x["domanda"])>95): no.append((t,"risposta o domanda fuori misura")); continue
            for k,d in(("S",7),("L",7),("E",7)): x.setdefault(k,d)
            x["punteggio"]=round(.4*x["S"]+.35*x["L"]+.25*x["E"],2)
            if x["punteggio"]<7: no.append((t,f"punteggio {x['punteggio']}")); continue
            i=f"{q}--{rub}--{slug(t)}"
            if i in noti or slug(t) in te: no.append((t,"doppione")); continue
            noti.add(i); x.update(id=i,account=q,rubrica=rub,titolo=t); ok.append(x)
        ok.sort(key=lambda x:(not x["verifica"].startswith("confermato"),-x["punteggio"])); V+=ok
        for i,x in enumerate(V): x["rank"]=i+1
        json.dump(V,open(out,"w",encoding="utf8"),ensure_ascii=False,indent=1)
        print(f"{len(ok)} schede nuove ({sum(x['verifica'].startswith('confermato') for x in ok)} confermate), {len(V)} in tutto -> {out}"); [print("  fuori:",t,"·",m) for t,m in no]
