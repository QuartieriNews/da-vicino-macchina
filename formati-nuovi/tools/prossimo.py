"""prossimo.py <quartiere> [id] [--tre] : il prossimo reel «da fare» della lista piano/<quartiere>.csv, con didascalia attuale e note dei revisori.
Con --tre guarda solo Il Quizzone, Scritto qui e Chi era? (secondo giro del 23/12 sera) e in fondo elenca tutti quelli rimasti.
La lista si legge dal ramo main, gli avanzamenti dal ramo nuovo-<quartiere> (li scrive consegna.py): cosi' due chat non scrivono mai lo stesso file."""
import csv,json,os,re,subprocess,sys,urllib.request
R="/home/claude/da-vicino-macchina"; tre="--tre" in sys.argv; sys.argv=[a for a in sys.argv if a!="--tre"]; q=sys.argv[1]; voluto=sys.argv[2] if len(sys.argv)>2 else None
L=list(csv.DictReader(open(f"{R}/formati-nuovi/piano/{q}.csv",encoding="utf8")))
subprocess.run(["git","-C",R,"fetch","-q","origin",f"+refs/heads/nuovo-{q}:refs/remotes/origin/nuovo-{q}"],capture_output=True)
t=subprocess.run(["git","-C",R,"ls-tree","--name-only",f"origin/nuovo-{q}"],capture_output=True,text=True).stdout.split("\n"); fatti={x[:-5] for x in t if x.endswith(".json")}
online="data" in L[0]; P=[r for r in L if r["id"] not in fatti and r["stato"]=="da fare" and (not tre or r["rubrica"].lower().replace(" ","-").strip("?") in ("il-quizzone","scritto-qui","chi-era"))]
if tre: print("rimasti del secondo giro:",", ".join(r["id"] for r in P) or "nessuno")
print(f"## {q}: {len(L)} in lista, {len(fatti)} consegnati, {len(P)} da fare"+("" if online else "  (obiettivo: 10 reel)"))
r=next((x for x in L if x["id"]==voluto),None) if voluto else (P[0] if P else None)
if not r: sys.exit("niente da fare in questa lista")
for k,v in r.items():
    if v: print(f"{k}: {v}")
if online:
    u=json.load(urllib.request.urlopen("https://raw.githubusercontent.com/QuartieriNews/da-vicino-macchina/uscite/uscite.json"))
    x=next((x for x in u if x["id"]==r["id"] and x["account"]==q),None)
    if x:
        d=re.sub(r"Disegni realizzati dal codice[^\n]*","Disegni: Quartieri News.",x["didascalia"]); d=re.sub(r"[^\n]*(realizzat[ioae]|fatt[ioae]) con l'IA[^\n]*\n?","",d)
        print("\n--- didascalia attuale (gia' senza la frase sull'IA; ricontrollarla: domanda finale, «Scrivilo nei commenti.», «Disegni: Quartieri News.») ---\n"+d)
else: print("\ndidascalia: da scrivere, con le fonti (nei dati della rubrica in macchina/ o nei documenti di progetto della rubrica)")
f=f"{R}/macchina/innesto/revisioni/{r['id']}.json"
if os.path.exists(f):
    c=json.load(open(f,encoding="utf8")).get("contenuto",{}); print("\n--- revisori, contenuto: voto",c.get("voto"),"---")
    for m in c.get("modifiche",[]): print("modifica:",m.get("cosa"))
    for k in ("fatti_dubbi","fatti_senza_fonte"):
        for m in c.get(k,[]): print(k+":",m if isinstance(m,str) else json.dumps(m,ensure_ascii=False))
