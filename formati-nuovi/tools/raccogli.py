"""raccogli.py [quartiere ...] : (solo laboratorio) porta nel pacco le consegne con esito «si» dei rami nuovo-<quartiere>.
Da lanciare dentro il clone del ramo uscite; poi commit e push a mano. Tocca solo le righe di uscite.json con lo stesso id e lo stesso account. SECCO=1 dice solo che cosa farebbe."""
import json,os,subprocess,sys,datetime
Q=sys.argv[1:] or (list(json.load(open("pagine.json",encoding="utf8"))["pagine"]) if os.path.exists("pagine.json") else "prati ostia monteverde garbatella centocelle montesacro".split()); secco=os.environ.get("SECCO")  # dal 23/12 anche le pagine nuove (pagine.json)
def g(*a,**k): return subprocess.run(["git",*a],capture_output=True,check=True,**k).stdout
raw=open("uscite.json",encoding="utf8").read(); U=json.loads(raw); fin="\n" if raw.endswith("\n") else ""; assert json.dumps(U,ensure_ascii=False,indent=1)+fin==raw,"formato diverso"; n=0
for q in Q:
    try: g("fetch","-q","--depth","1","--filter=blob:none","origin",f"+refs/heads/nuovo-{q}:refs/remotes/origin/nuovo-{q}")
    except subprocess.CalledProcessError: print(q,"nessun ramo"); continue
    T={l.split("\t")[1]:l.split("\t")[0].split()[2] for l in g("ls-tree","-r",f"origin/nuovo-{q}",text=True).splitlines()}
    for f in sorted(T):
        if not f.endswith(".json") or "/" in f: continue
        c=json.loads(g("show",f"origin/nuovo-{q}:{f}",text=True)); v=f[:-5]+".mp4"
        r=next((r for r in U if r.get("id")==c["id"] and r.get("account")==c["account"]),None)
        if not r: print("non e' nel pacco:",q,c["id"],c["esito"]); continue
        if c["esito"]!="si" or v not in T: print("aspetta:",q,r["data"],c["id"],c["esito"]); continue
        ora=g("ls-tree","HEAD",r["file"],text=True).split()
        if r.get("apertura") and c.get("quando","")[:16]<="2026-12-27T01:10" and not os.environ.get("ANCHE_APERTURE"): continue   # inizio rifatto direttamente nel pacco (26-27/12): la consegna vecchia non deve rimettere l'inizio debole
        if ora and ora[2]==T[v] and r.get("didascalia")==c["didascalia"] and r.get("variante")==c["variante"]: continue
        print("nel pacco:",r["data"],r["ora"],q,c["id"],c["variante"]); n+=1
        if secco: continue
        os.makedirs(os.path.dirname(r["file"]),exist_ok=True); open(r["file"],"wb").write(g("show",f"origin/nuovo-{q}:{v}"))
        r["didascalia"]=c["didascalia"]; r["variante"]=c["variante"]; r["rifatto_2027"]=datetime.date.today().isoformat(); g("add","--sparse",r["file"])
if n and not secco: open("uscite.json","w",encoding="utf8").write(json.dumps(U,ensure_ascii=False,indent=1)+fin); g("add","uscite.json")
print(n,"righe")
