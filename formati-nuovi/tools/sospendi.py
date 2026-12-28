"""sospendi.py <quartiere> "<motivo>" | riprendi <quartiere> : (dentro il clone del ramo uscite) ferma o fa ripartire una pagina.
Sospesa: i suoi reel non ancora programmati su Meta escono da uscite.json e aspettano in sospese.json, cosi' il turno di programmazione non li carica; quelli gia' programmati non si toccano.
Riprendi: tornano al loro posto quelli con la data ancora buona; gli altri li rimette calendario_pagine.py (produzione/pacco.sh) nel primo giorno vuoto. Poi commit e push."""
import datetime as dt,json,os,sys
leggi=lambda f,d:json.load(open(f,encoding="utf8")) if os.path.exists(f) else d
def scrivi(f,x): open(f,"w",encoding="utf8").write(json.dumps(x,ensure_ascii=False,indent=1)+("\n" if f!="uscite.json" or FIN else ""))
FIN=open("uscite.json",encoding="utf8").read().endswith("\n"); U=leggi("uscite.json",[]); S=leggi("sospese.json",[]); G=leggi("pagine.json",{}); P=leggi("programmazioni.json",{}); oggi=dt.date.today().isoformat()
if sys.argv[1]=="riprendi":
    q=sys.argv[2]; mie=[r for r in S if r["account"]==q]; ok=[r for r in mie if r["data"]>oggi]; U+=ok; S=[r for r in S if r["account"]!=q]; G["pagine"][q].pop("sospesa",None); print("tornano nel pacco",len(ok),"· da rimettere in calendario",len(mie)-len(ok))
else:
    q,m=sys.argv[1:3]; via=[r for r in U if r["account"]==q and r["data"]>=oggi and P.get(f"{r['id']}|{r['data']}|{q}",{}).get("stato")!="programmato"]; U=[r for r in U if r not in via]; S+=via; G["pagine"][q]["sospesa"]=m; print("in attesa",len(via),"reel:",*[r["data"]+" "+r["id"] for r in via],sep="\n  ")
for f,x in(("uscite.json",U),("sospese.json",S),("pagine.json",G)): scrivi(f,x)
