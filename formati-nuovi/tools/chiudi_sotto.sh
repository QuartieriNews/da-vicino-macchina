#!/bin/bash
# chiudi_sotto.sh <nome lab> <quartiere> <id> <cartella reel>: un Perché…? rifatto in Sotto con la didascalia che ha gia' nel pacco: consegna (variante nuovo-sotto, si) e salva il codice in formati-nuovi/reel/<cartella>/ (senza audio: la voce e' quella del magazzino)
set -e; cd /home/claude/lab
python3 - "$1" "$2" "$3" <<'P'
import json,sys,urllib.request
n,q,i=sys.argv[1:]; U=json.load(urllib.request.urlopen("https://raw.githubusercontent.com/QuartieriNews/da-vicino-macchina/uscite/uscite.json")); U=U if isinstance(U,list) else U["reel"]
u=[x for x in U if x["id"]==i and x["account"]==q and x["formato"]=="reel"]; assert len(u)==1,(i,len(u)); d=u[0]["didascalia"].strip()
for k in ("Scrivilo nei commenti.","Disegni: Quartieri News."): assert k in d,k
assert "raddoppio" not in d.lower() and "con l'IA" not in d; __import__("os").makedirs("dida",exist_ok=True); open(f"dida/{n}.txt","w").write(d+"\n"); print(d)
P
python3 tools/consegna.py $1 $2 $3 dida/$1.txt nuovo-sotto si | tail -1
D=/home/claude/da-vicino-macchina/formati-nuovi/reel/$4; mkdir -p $D; cp $1/scena.js $1/mix.json $D/
python3 - "$1" "$D" <<'P'
import json,sys
n,D=sys.argv[1:]; m=json.load(open(f"{n}/mix.json")); V=[]
for v in m["voce"]:
    r=dict(json.load(open(f"voci/{v['n']}/righe.json"))[v["r"]]); r.update(n=v["n"],r=v["r"]); V.append(r)
json.dump(V,open(f"{D}/voce.json","w"),ensure_ascii=False)
P
echo SALVATO $D
