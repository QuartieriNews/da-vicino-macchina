"""varieta.py : gli eventi del weekend sono abbastanza diversi? E quali pagine tocca preparare adesso?

  python3 varieta.py                 le schede da oggi in poi: che cosa non va
  python3 varieta.py prossime [5]    le pagine da lavorare in questo giro, con il giovedì di uscita e il motivo
  python3 varieta.py posti <pagina>  i posti già usati dalla pagina negli ultimi 30 giorni e nei prossimi

Regola di Riccardo (29/12/2026, 18:21: «mi sembra che attingano sempre agli stessi tipi di eventi, teatro e mostre»):
1. tra gli eventi detti a voce al massimo UNO tra teatro e mostra;
2. almeno uno è una cosa DA FARE: mercatino, natura (passeggiata), sport, bambini (laboratorio), festa, cibo, befana, libri (se si partecipa);
3. mai lo stesso posto due volte in 30 giorni sulla stessa pagina.
Se una pagina davvero non ha una cosa da fare, si scrive il perché nella scheda, campo `_varieta`: la regola 2 allora passa."""
import collections,datetime as dt,glob,json,os,re,subprocess,sys
QUI=os.path.dirname(os.path.abspath(__file__)); FARE={"mercatino","natura","sport","bambini","festa","cibo","befana","libri"}; OGGI=dt.date.today()
g=lambda *a:subprocess.run(["git","-C",QUI,*a],capture_output=True,text=True)
def schede(): return {(s["esce"],s["quartiere"]):s for s in (json.load(open(f,encoding="utf8")) for f in glob.glob(f"{QUI}/schede/2*.json"))}
def pagine():
    """le pagine che escono: quelle con asset_id sul ramo uscite, non sospese"""
    g("fetch","-q","--depth","1","origin","+refs/heads/uscite:refs/remotes/origin/uscite"); P=json.loads(g("show","origin/uscite:pagine.json").stdout)["pagine"]
    return [q for q,p in P.items() if (p.get("asset_id") or p.get("creata"))]
def fatto(q,giov):
    if q not in fatto.c: g("fetch","-q","--depth","1","--filter=blob:none","origin",f"+refs/heads/nuovo-{q}:refs/remotes/origin/nuovo-{q}"); fatto.c[q]=g("ls-tree","-r","--full-tree","--name-only",f"origin/nuovo-{q}").stdout
    return f"weekend-{q}-{giov}.mp4" in fatto.c[q]
fatto.c={}
norma=lambda x:re.sub(r"[^a-z0-9]","",x.lower())
def difetti(S,k):
    s=S[k]; v=[e for e in s["eventi"] if not e.get("solo_didascalia")]; t=[e["tipo"] for e in v]; D=[]
    if sum(x in("teatro","mostra") for x in t)>1: D.append("più di uno tra teatro e mostra")
    if not FARE&set(t) and not s.get("_varieta"): D.append("nessuna cosa da fare ("+", ".join(t)+")")
    d=dt.date.fromisoformat(k[0])
    for (g2,q2),s2 in S.items():
        if q2==k[1] and 0<(d-dt.date.fromisoformat(g2)).days<=30:
            for e in v:
                if any(norma(e["luogo"])==norma(x["luogo"]) for x in s2["eventi"] if not x.get("solo_didascalia")): D.append(f"{e['luogo']} già il {g2}")
    return D
def giovedi(n=5):
    d=OGGI+dt.timedelta((3-OGGI.weekday())%7); return [(d+dt.timedelta(7*i)).isoformat() for i in range(n)]
if __name__=="__main__":
    a=sys.argv[1:]; S=schede()
    if a[:1]==["posti"]:
        for (gv,q),s in sorted(S.items()):
            if q==a[1] and gv>=(OGGI-dt.timedelta(35)).isoformat(): print(gv,"; ".join(f"{e['luogo']} ({e['tipo']})" for e in s["eventi"]))
    elif a[:1]==["prossime"]:
        n=int((a+["","5"])[1] or 5) if len(a)>1 else 5; out=[]
        for gv in giovedi():
            mancano=(dt.date.fromisoformat(gv)-OGGI).days
            if not 8<=mancano<=23: continue
            for q in pagine():
                if (gv,q) not in S: out.append((gv,0,q,"manca la scheda"))
                else:
                    D=difetti(S,(gv,q))
                    if D and not fatto(q,gv): out.append((gv,1,q,"da variare: "+"; ".join(D)))
            if len(out)>=n: break
        for gv,_,q,m in out[:n]: print(gv,q,"·",m)
        if not out: print("niente da fare: tutte le pagine hanno schede varie fino a",giovedi()[-1])
    else:
        for k in sorted(S):
            if k[0]>=OGGI.isoformat():
                D=difetti(S,k)
                if D: print(*k,"·","; ".join(D),"(reel già fatto)" if fatto(k[1],k[0]) else "")
