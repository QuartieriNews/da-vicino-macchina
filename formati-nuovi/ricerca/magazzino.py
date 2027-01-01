"""magazzino.py : quante storie pronte ha ogni pagina, rubrica per rubrica, e quali ricerche devono stare accese (Riccardo, 29/12/2026, 18:52:
«preoccupati tu di attivare e disattivare la ricerca delle storie a seconda del numero di storie che hai in magazzino per ogni quartiere»).

  python3 magazzino.py conta <cartella>     conta le storie libere (i file dati/<pagina>-<rubrica>.json della pagina «Soggetti da vicino», con qualsiasi nome) e scrive magazzino.json
  python3 magazzino.py ricerche             che cosa accendere e che cosa spegnere, dal magazzino.json appena scritto
  python3 magazzino.py tabella              la tabella
  python3 magazzino.py prossima             la pagina e la rubrica più vuota tra Chi era? e i VIP

Storia LIBERA = confermata dalla verifica, nella zona della pagina (NOMI-E-ZONE.md), mai usata, presa o in lista altrove. Più le righe di storie.csv ancora da fare.
Regola: una ricerca si ACCENDE quando almeno una pagina scende sotto «accendi»; si SPEGNE solo quando tutte sono arrivate a «spegni». Un reel a settimana per rubrica
(tre per Perché…?, regola fissa di Riccardo del 29/12) vuol dire circa due mesi di scorta quando si spegne, uno quando si riaccende. Scritto qui ha numeri più bassi: i libri sono pochi."""
import csv,datetime as dt,glob,json,os,re,subprocess,sys
Q=os.path.dirname(os.path.abspath(__file__)); F=os.path.dirname(Q); sys.path[:0]=[Q,f"{F}/produzione"]
import ricerca,turno
SOGLIE={"perche":(12,24),"quizzone":(5,10),"chi-era":(5,10),"vip":(5,10),"scritto-qui":(1,3)}     # accendi sotto, spegni da
RUBR={"perche":"perche","quizzone":"il-quizzone","chi-era":"chi-era","vip":"vip-del-quartiere","scritto-qui":"scritto-qui"}
# le attività programmate: (id, nome, rubriche, quante pagine devono essere sotto soglia per accenderla)
ATT=[("trig_01Ed2pi5BS3xjzEj6LBJ6KfP","Ricerca Perché…? · da vicino",["perche"],1),("trig_01WL7qpN6ww9NabxMNNKQJ3C","Ricerca Il Quizzone · da vicino",["quizzone"],1),("trig_017PBFuoRcrzQbRAbyXhhZtG","Ricerca Scritto qui · da vicino",["scritto-qui"],1),
 ("trig_01Edt2z8eaj4s86kWchd4pdD","Ricerca Chi era? e VIP · le pagine scoperte",["chi-era","vip"],1),
 ("trig_019v54gj4nvTSLgP8FmJxYLU","Ricerca Chi era? · un quartiere a notte",["chi-era"],5),("trig_01ByohzWsunZw7hdRJ9r1Zgm","Ricerca VIP del quartiere · un quartiere a notte",["vip"],5)]   # le due grandi (200 ricerche web e 10 agenti a notte) solo se si svuotano almeno 5 pagine
PRIMA={"perche":["ostia","prati","centocelle","monteverde"]}   # finche' hanno 2 storie libere o meno passano davanti, in quest'ordine (Riccardo, 1/1/2027: ricerca quattro volte al giorno, partendo da qui)
FILE=f"{Q}/magazzino.json"
def pagine():
    """le pagine delle ricerche (le 20 nuove hanno le loro schede in nuove/): {pagina: esce già?}. Aurelio no finché è fermo"""
    P=turno.raw("pagine.json")["pagine"]; return {q:bool(p.get("asset_id")) for q,p in P.items() if q!="aurelio" or not p.get("sospesa")}
def oggi(): return dt.datetime.now(dt.timezone(dt.timedelta(hours=1))).strftime("%d/%m")
def libere(S,q,rub,G):
    n=fuori=0
    for x in S:
        if not str(x.get("verifica","")).startswith("confermato") or x.get("nel_quartiere") is False or x.get("politico_in_carica") or "SENZA FOTO" in str(x.get("dubbi","")) or ricerca.usata(rub,x,G): continue
        if ricerca.altrove(q," · ".join(str(x.get(c) or "") for c in("legame","luogo","via","titolo"))): fuori+=1
        else: n+=1
    return n,fuori
def conta(cart):
    D={}
    for f in glob.glob(f"{cart}/**/*.json",recursive=True):
        try: S=json.load(open(f,encoding="utf8"))
        except Exception: continue
        if not isinstance(S,list) or not S or not isinstance(S[0],dict): continue
        m=re.match(r"([a-z-]+?)--(chi-era|vip|perche|quizzone|scritto-qui)--",str(S[0].get("id",""))) or re.search(r"([a-z-]+?)-(chi-era|vip|perche|quizzone|scritto-qui)\.json$",os.path.basename(f))
        if m: D[(m[1],m[2])]=S
    if len(D)<20: sys.exit(f"solo {len(D)} file di schede in {cart}: non conto, il magazzino resta com'era")
    ST=list(csv.DictReader(open(f"{F}/produzione/storie.csv",encoding="utf8"))); usate={str(r.get("riga")) for r in turno.prese() if turno.viva(r)}; M={}
    for q,esce in pagine().items():
        G=[t for _,t in ricerca.gia(q)]; M[q]=dict(esce=esce)
        for rub,r2 in RUBR.items():
            n,f=libere(D.get((q,rub),[]),q,rub,G); l=sum(1 for r in ST if r["quartiere"]==q and r["rubrica"]==r2 and r["n"] not in usate and not r["stato"].startswith(("laboratorio","altra pagina","RIFACIMENTO")))
            M[q][rub]=dict(schede=n,lista=l,libere=n+l,fuori_zona=f)
    json.dump(dict(quando=dt.datetime.now(dt.timezone(dt.timedelta(hours=1))).isoformat(timespec="minutes"),pagine=M),open(FILE,"w",encoding="utf8"),ensure_ascii=False,indent=1); tabella()
def leggi(): return json.load(open(FILE,encoding="utf8"))
def tabella():
    M=leggi(); print("magazzino del",M["quando"]); print(f"{'pagina':16}"+"".join(f"{r:>12}" for r in RUBR))
    for q,m in M["pagine"].items(): print(f"{q:16}"+"".join(f"{m[r]['libere']:>11}"+("*" if m[r]["libere"]<SOGLIE[r][0] else " ") for r in RUBR))
    print("* sotto la soglia di accensione:",{r:s[0] for r,s in SOGLIE.items()},"· si spegne da",{r:s[1] for r,s in SOGLIE.items()})
def scoperte(rub,accesa=True):
    """le pagine da servire: prima quelle che escono, la più vuota per prima. Con la ricerca accesa si riempie fino a «spegni», da spenta conta solo chi è sotto «accendi»"""
    M=leggi()["pagine"]; s=SOGLIE[rub][1 if accesa else 0]; T=PRIMA.get(rub,[])
    L=sorted((not m["esce"],T.index(q) if q in T and m[rub]["libere"]<=2 else 99,m[rub]["libere"],q) for q,m in M.items() if m[rub]["libere"]<s); return [(n,q) for _,_,n,q in L]
def ricerche():
    for i,nome,R,min_ in ATT:
        a=[f"{q} {r} ({n})" for r in R for n,q in scoperte(r,False)]; b=[f"{q} {r} ({n})" for r in R for n,q in scoperte(r,True)]
        print(("ACCESA  " if len(a)>=min_ else "SPENTA  " if not b or min_>1 else "COM'È   ")+i+" · "+nome+" · "+("sotto soglia: "+", ".join(a[:8]) if a else "tutte le pagine sono piene" if not b else "nessuna sotto soglia, da riempire ancora: "+", ".join(b[:8]))+(f" (si accende da {min_} pagine)" if min_>1 else ""))
def prossima():
    """per «Chi era? e VIP · le pagine scoperte»: pagina e rubrica più vuota"""
    M=leggi()["pagine"]; L=sorted((not M[q]["esce"],n,q,r) for r in("chi-era","vip") for n,q in scoperte(r)); print(*L[0][2:],f"(storie libere: {L[0][1]})") if L else print("None magazzino pieno: chiudere il giro")
if __name__=="__main__":
    a=sys.argv[1:] or ["tabella"]; {"conta":lambda:conta(a[1]),"ricerche":ricerche,"tabella":tabella,"prossima":prossima}[a[0]]()
