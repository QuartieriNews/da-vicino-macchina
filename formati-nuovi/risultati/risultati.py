"""risultati.py : i risultati ufficiali del weekend, quartiere per quartiere, dai comunicati del CR Lazio (comunicatilazio.it, MAI gare.lnd.it).

  python3 risultati.py leggi 2026-12-18           legge il weekend che comincia quel venerdì e scrive schede/<venerdì>-<quartiere>.json
  python3 risultati.py leggi 2026-12-18 prova     dice solo che cosa trova
  python3 risultati.py controlla [2026-12-18]     controlla i testi scritti (nomi, numeri, lunghezza)
  python3 risultati.py stato                      quante schede ci sono e a che punto

La scheda esce con le partite e con i campi da scrivere vuoti (gancio, testo, domanda, didascalia) e stato «da scrivere»: li scrive l'attività
«Calcio di quartiere · risultati» seguendo LEGGIMI.md. Una scheda già scritta non si perde: se cambiano i risultati torna «da ricontrollare»."""
import collections,datetime as dt,glob,json,os,re,sys
QUI=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(QUI,"../../calcio")); sys.argv,ARG=sys.argv[:1],sys.argv[1:]
import lnd,config
from nomi import bello as _b
from cu_programma import elenco,testo
from cu_risultati import righe_risultati
src=open(f"{QUI}/../../calcio/piano-mese/scelte.py",encoding="utf8").read(); ns={"re":re}; exec(src[src.index("def cat(s):"):src.index("W=[(")],ns); cat=ns["cat"]
src=open(f"{QUI}/../../calcio/quartieri_dati.py",encoding="utf8").read(); ns={}; exec(src[src.index("NOMI2 = {"):src.index("def bello(n)")],ns); NOMI2=ns["NOMI2"]
AC={'I':'prati','II':'trieste-salario','III':'montesacro','IV':'pietralata','V':'centocelle','VI':'torre-angela','VII':'cinecitta','VIII':'garbatella','IX':'torrino','X':'ostia','XI':'marconi','XII':'monteverde','XIII':'aurelio','XIV':'primavalle','XV':'cassia'}
N=lambda x:re.sub(r"[^A-Z0-9]","",x.upper()); sq=lambda n:N(lnd.pulisci(lnd.squadra(n)[0]))
SQ={N(r["Società"])[:14]:r for r in json.load(open(f"{QUI}/../../calcio/dati/societa-quartieri.json",encoding="utf8"))}
def bello(n): b=_b(n); return NOMI2.get(b,b)
def blocchi(t):
    """il titolo del campionato è la riga prima di «RISULTATI UFFICIALI»: cu_risultati.py da solo perde quelli in maiuscolo (Under 19, 18, 17…)"""
    if re.search(r"^\s*CAMPIONATO: \S",t,re.M): yield from righe_risultati(t); return
    L=t.split("\n"); I=[i for i,l in enumerate(L) if "RISULTATI UFFICIALI GARE" in l]; tit=""
    for n,i in enumerate(I):
        p=[x.strip() for x in L[max(0,i-8):i] if x.strip() and not re.search(r"\b\d+ ?(LND)?/ ?\d+$|^\(\d+\)|GIRONE|\s{2,}|Risultati|- ",x.strip())]
        if p: tit=p[-1]
        f=next((j for j in range(i,(I+[len(L)])[n+1]) if re.search(r"GIUDICE SPORTIVO|GIUSTIZIA SPORTIVA",L[j])),(I+[len(L)])[n+1])
        for r in righe_risultati("\n".join(L[i:f])): r["sezione"]=tit; yield r
def leggi(ven,prova=False):
    d0=dt.date.fromisoformat(ven); assert d0.weekday()==4,"serve un venerdì"; al=(d0+dt.timedelta(3)).isoformat(); lav=os.path.join(config.LAVORO,"comunicati"); os.makedirs(lav,exist_ok=True)
    fine=min(dt.date.today(),d0+dt.timedelta(24)).isoformat()
    C=sorted(elenco((d0+dt.timedelta(2)).isoformat(),fine,filtro=r"risultat|giustizia"),key=lambda x:(x["publication_date"],x["id"])); P={}; fonti=collections.Counter()
    for x in C:
        t,nome=testo(x,lav)
        for r in blocchi(t):
            if not ven<=r["data"]<=al: continue
            c=cat(re.sub(r"\bPROVINC\.? ?-?RM-?","PROVINCIALI",r["sezione"] or "-")); g=re.match(r"(\d+)\s?[-–]\s?(\d+)$",r["ris"])
            if not c: continue
            h,a=SQ.get(sq(r["home"])[:14]),SQ.get(sq(r["away"])[:14])
            if not h and not a: continue
            P[(c[0],sq(r["home"]),sq(r["away"]))]=dict(categoria=c[0],rango=c[1],data=r["data"],casa=bello(r["home"]),ospite=bello(r["away"]),gol=[int(g[1]),int(g[2])] if g else None,nota="" if g else r["ris"],m=[h and h["Municipio"],a and a["Municipio"]],ig=[(h or {}).get("Instagram",""),(a or {}).get("Instagram","")],fonte=f"Comunicato {nome} del {x['publication_date'][:10]}"); fonti[nome]+=1
    print(len(C),"comunicati letti;",len(P),"partite con una squadra di Roma"); D=collections.defaultdict(list)
    for p in P.values():
        for k in (0,1):
            q=AC.get(p["m"][k])
            if not q: continue
            derby=p["m"][0]==p["m"][1]
            if derby and k: continue
            r={x:p[x] for x in("categoria","rango","data","casa","ospite","gol","nota","fonte")}; r["nostra"]="derby" if derby else "casa" if k==0 else "ospite"; r["instagram"]=[i for i in p["ig"] if i]
            if p["gol"] and not derby: n,l=p["gol"][k],p["gol"][1-k]; r["esito"]="vinta" if n>l else "persa" if n<l else "pari"
            D[q].append(r)
    for q in AC.values():
        L=sorted(D[q],key=lambda r:(r["rango"],r["data"])); G=[r for r in L if r["gol"]]; e=collections.Counter(r.get("esito","derby") for r in G); print(f"{q:16} {len(G):3} risultati ({e['vinta']} vinte, {e['pari']} pari, {e['persa']} perse, {e['derby']} derby), {len(L)-len(G)} senza punteggio")
        if prova or len(G)<3: continue
        f=f"{QUI}/schede/{ven}-{q}.json"; v=json.load(open(f,encoding="utf8")) if os.path.exists(f) else {}
        s=dict(id=f"risultati-{q}-{ven}",quartiere=q,weekend=[ven,al],stato="da scrivere",conta=dict(e),partite=L,gancio="",testo="",domanda="",didascalia="")
        for k in("gancio","testo","domanda","didascalia"): s[k]=v.get(k,"")
        if v.get("testo"): s["stato"]=v["stato"] if v["partite"]==L else "da ricontrollare"
        json.dump(s,open(f,"w",encoding="utf8"),ensure_ascii=False,indent=1)
def controlla(ven=""):
    ko=0
    for f in sorted(glob.glob(f"{QUI}/schede/{ven}*.json")):
        s=json.load(open(f,encoding="utf8")); G=[]; t=s["testo"]
        if not t: G.append("testo da scrivere")
        else:
            n=len(t.split()); 
            if not 70<=n<=140: G.append(f"{n} parole (servono 70-140)")
            if "segui" not in t.lower(): G.append("manca l'invito a seguire")
            if not s["domanda"].endswith("?"): G.append("la domanda finale")
            if "Scrivilo nei commenti" not in s["didascalia"] or "Fonti:" not in s["didascalia"]: G.append("didascalia: «Scrivilo nei commenti.» o «Fonti:»")
            if len(s["gancio"])<10 or not t.startswith(s["gancio"][:12]): G.append("il testo deve cominciare con il gancio")
            if s["stato"] in("da scrivere","da ricontrollare"): G.append("stato "+s["stato"])
        if G: ko+=1; print(os.path.basename(f)+":","; ".join(G))
    print("da sistemare:",ko)
if __name__=="__main__":
    a=ARG or ["stato"]
    if a[0]=="leggi": leggi(a[1],len(a)>2)
    elif a[0]=="controlla": controlla(*(a[1:2]))
    else:
        for (v,s),n in sorted(collections.Counter((os.path.basename(f)[:10],json.load(open(f,encoding="utf8"))["stato"]) for f in glob.glob(f"{QUI}/schede/*.json")).items()): print(v,s,n)
