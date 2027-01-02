"""genera.py <uno o piu' file con il risultato di Outstand list_posts> [giorni=10] : scrive programma.json per la pagina «Cosa esce nei prossimi 7 giorni».
Quartieri: uscite.json e programmazioni.json del ramo `uscite` (clone in /home/claude/uscite o variabile USCITE). Altre pagine: Outstand.
Una frase per post sta in frasi.json (chiave: id del reel, oppure «o:<id del post di Outstand>»). Se ne manca una, il programma la elenca e si ferma: aggiungerla e rilanciare."""
import json,os,sys,re,datetime as D
from zoneinfo import ZoneInfo
Q=os.path.dirname(os.path.abspath(__file__)); U=os.environ.get("USCITE","/home/claude/uscite"); Z=ZoneInfo("Europe/Rome")
O=[]; N=10
for a in sys.argv[1:]:
    if a.isdigit(): N=int(a); continue
    t=open(a,encoding="utf8").read(); O+=json.loads(t[t.index("{"):])["posts"]
assert O,"serve almeno un file di Outstand: senza, le altre pagine sembrerebbero vuote"
ora=D.datetime.now(Z); A=ora.date().isoformat(); B=(ora.date()+D.timedelta(days=N-1)).isoformat()
P=json.load(open(Q+"/pagine.json",encoding="utf8")); F=json.load(open(Q+"/frasi.json",encoding="utf8")); M={}; R=[]
def frase(k,testo):
    if k in F: return F[k]
    if k.startswith("tutti-al-campo"): return "Le partite del weekend"
    if k.startswith("weekend-"): return "Gli eventi del weekend"
    M[k]=" ".join(testo.split())[:260]; return ""
qui={p["id"] for p in P if not p.get("outstand")}; u=json.load(open(U+"/uscite.json",encoding="utf8")); pr=json.load(open(U+"/programmazioni.json",encoding="utf8"))
for r in u:
    if r["account"] in qui and A<=r["data"]<=B:
        s=pr.get(f"{r['id']}|{r['data']}|{r['account']}",{}).get("stato"); R.append(dict(p=r["account"],g=r["data"],o=r["ora"],r=r.get("rubrica","").replace("I VIP del quartiere","VIP"),f=frase(r["id"],r["didascalia"]),s="ok" if s=="programmato" else "pronto"))
acc={a:p["id"] for p in P for a in p.get("outstand",[])}; visti=set()
for x in O:
    if not x.get("scheduledAt"): continue
    w=D.datetime.fromisoformat(x["scheduledAt"].replace("Z","+00:00")).astimezone(Z); g=w.date().isoformat()
    if not A<=g<=B: continue
    testo=((x.get("containers") or [{}])[0].get("content") or "")
    for p in sorted({acc[a["id"]] for a in x["socialAccounts"] if a["id"] in acc}):
        err=any(a.get("error") for a in x["socialAccounts"]); k=(p,g,w.strftime("%H:%M"),testo[:60])
        if k in visti: continue
        visti.add(k); R.append(dict(p=p,g=g,o=w.strftime("%H:%M"),r="",f=frase("o:"+x["id"],testo),s="errore" if err else "bozza" if x["isDraft"] else "ok"))
if M:
    print("FRASI CHE MANCANO (al massimo 42 caratteri, in italiano, prese solo da questo testo):"); print(json.dumps(M,ensure_ascii=False,indent=1)); sys.exit(2)
lunghe={k:v for k,v in F.items() if len(v)>46}; assert not lunghe,lunghe
R.sort(key=lambda r:(r["p"],r["g"],r["o"])); pag=[{k:v for k,v in p.items() if k!="outstand"} for p in P]
with open(Q+"/programma.json","w",encoding="utf8") as h:
    h.write('{"aggiornato":"'+ora.strftime("%Y-%m-%dT%H:%M")+'","fino":"'+B+'",\n"pagine":[\n'+",\n".join(json.dumps(p,ensure_ascii=False) for p in pag)+'],\n"uscite":[\n'+",\n".join(json.dumps(r,ensure_ascii=False) for r in R)+"]}\n")
C=ora.date(); G=[(C+D.timedelta(days=i)).isoformat() for i in range(7)]; buchi=[(p["nome"],g) for p in P if not p.get("vuoto") and not p.get("cieca") for g in G if not any(r["p"]==p["id"] and r["g"]==g for r in R)]
print("scritto",len(R),"uscite fino al",B,"| caselle vuote nei 7 giorni:",len(buchi)); print(buchi)
