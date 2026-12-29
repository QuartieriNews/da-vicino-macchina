"""datati.py [quartiere ...] : (chi tiene il pacco) mette nel pacco i reel CON IL LORO GIORNO: Il weekend e Tutti al campo.

Da lanciare dentro il clone del ramo `uscite`, come raccogli.py; poi commit e push. SECCO=1 dice solo che cosa farebbe.
Giorno e ora stanno in `formati-nuovi/piano/datati.csv` (una riga per reel, tutte e 15 le pagine). Un reel datato non si sposta:
se il giorno è passato non entra piu'. Entrano solo le consegne con esito «si», e solo le pagine con asset_id in `pagine.json`.
Se la riga c'è già e la consegna è cambiata, la aggiorna raccogli.py come per tutte le altre.
**Prodotti prima, controllati prima di uscire (Riccardo, 27/12, 9:42).** I reel con il loro giorno si fanno appena si sa il calendario, ma entrano
nel pacco solo dopo il controllo: Tutti al campo quando tutte le partite della scheda hanno stato «ufficiale» o «confermata»; Il weekend, dalle
uscite del 21/1, quando la scheda ha `controllata` negli ultimi 4 giorni prima dell'uscita (lo scrive l'attività «Weekend e partite · controllo»)."""
import csv,datetime as dt,json,os,subprocess,sys
secco=os.environ.get("SECCO"); QUI=os.path.dirname(os.path.abspath(__file__))
def g(*a,**k): return subprocess.run(["git",*a],capture_output=True,check=True,**k).stdout
raw=open("uscite.json",encoding="utf8").read(); U=json.loads(raw); fin="\n" if raw.endswith("\n") else ""; assert json.dumps(U,ensure_ascii=False,indent=1)+fin==raw,"formato diverso"
PAG=json.loads(g("show","HEAD:pagine.json",text=True))["pagine"]; R=list(csv.DictReader(open(f"{QUI}/../piano/datati.csv",encoding="utf8"))); oggi=dt.date.today().isoformat(); n=0; manca=[]
def pronto(r):   # controllo fatto?
    try: S=json.load(open(f"{QUI}/../{r['scheda']}",encoding="utf8"))
    except Exception: return "scheda non trovata"
    if r["rubrica"]=="tutti-al-campo": return "" if all((p.get("_") or {}).get("stato") in("ufficiale","confermata") for p in S["partite"]) else "aspetta il programma ufficiale"
    if r["data"]<"2027-01-21": return ""
    return "" if (S.get("controllata") or "")[:10]>=(dt.date.fromisoformat(r["data"])-dt.timedelta(4)).isoformat() else "aspetta il controllo degli eventi"
NOMI={"il-weekend":"Il weekend","tutti-al-campo":"Tutti al campo"}; gia={(r["account"],r["id"]) for r in U}; occ={(r["account"],r["data"],r.get("ora")):r["id"] for r in U}; T={}
# formati gia' approvati da Riccardo: le loro consegne in «attesa» valgono come «si» (le chat consegnano sempre in attesa)
APPR=[x.split("#")[0].strip() for x in open(f"{QUI}/../piano/formati-approvati.txt",encoding="utf8") if x.split("#")[0].strip()]
for r in R:
    q=r["quartiere"]
    if sys.argv[1:] and q not in sys.argv[1:] or (q,r["id"]) in gia: continue
    if q not in T:
        try: g("fetch","-q","--depth","1","--filter=blob:none","origin",f"+refs/heads/nuovo-{q}:refs/remotes/origin/nuovo-{q}"); T[q]={l.split("\t")[1]:l.split("\t")[0].split()[2] for l in g("ls-tree","-r",f"origin/nuovo-{q}",text=True).splitlines()}
        except subprocess.CalledProcessError: T[q]={}
    v,j=r["id"]+".mp4",r["id"]+".json"
    if j not in T[q] or v not in T[q]: manca.append((r["data"],q,r["rubrica"])); continue
    c=json.loads(g("show",f"origin/nuovo-{q}:{j}",text=True))
    if (c.get("quando") or "")<PAG.get(q,{}).get("solo_dopo",""): print("da rimontare, non entra:",r["data"],q,r["id"]); continue
    if c.get("voce_provvisoria"): print("voce provvisoria, non entra:",r["data"],q,r["id"]); continue
    if c["esito"]!="si" and not (c["esito"]=="attesa" and c.get("variante") in APPR): print("aspetta il si':",r["data"],q,r["id"]); continue
    if r["data"]<oggi: print("SCADUTO, non entra:",r["data"],q,r["id"]); continue
    if PAG.get(q,{}).get("sospesa"): print("pagina sospesa:",q,r["id"]); continue
    if not PAG.get(q,{}).get("asset_id"): print("la pagina non c'e' ancora:",q,r["id"]); continue
    if (q,r["data"],r["ora"]) in occ: print("ORARIO OCCUPATO da",occ[(q,r["data"],r["ora"])],":",r["data"],r["ora"],q,r["id"]); continue
    if pronto(r): print(pronto(r)+":",r["data"],q,r["id"]); continue
    x={"data":r["data"],"account":q,"asset_id":PAG[q]["asset_id"],"ora":r["ora"],"id":r["id"],"rubrica":NOMI[r["rubrica"]],"formato":"reel","file":f"{r['data']}/{q}--{r['id']}.mp4","didascalia":c["didascalia"],"approvato_il":(c.get("quando") or oggi)[:10],"variante":c.get("variante","")}
    print("nel pacco:",x["data"],x["ora"],q,r["id"]); n+=1
    if secco: continue
    U.append(x); occ[(q,x["data"],x["ora"])]=x["id"]; g("update-index","--add","--cacheinfo",f"100644,{T[q][v]},{x['file']}"); g("update-index","--skip-worktree",x["file"])
if n and not secco: open("uscite.json","w",encoding="utf8").write(json.dumps(U,ensure_ascii=False,indent=1)+fin); g("add","--sparse","uscite.json")
da=sorted({m for m in manca if oggi<=m[0]<=(dt.date.today()+dt.timedelta(8)).isoformat()}); print(n,"righe; ancora da consegnare nei prossimi 8 giorni:",len(da)); [print("  manca:",*m) for m in da]
