"""tempi.py <cartella> <nome voce> <coda s> <musica> [riga:gap ...]  mette le righe una dopo l'altra (gap di base 0,17 s) e scrive mix.json"""
import json,sys
d,n,coda,mus=sys.argv[1],sys.argv[2],float(sys.argv[3]),sys.argv[4]; G=dict((int(a.split(":")[0]),float(a.split(":")[1])) for a in sys.argv[5:])
R=json.load(open(f"/home/claude/lab/voci/{n}/righe.json")); t=.1; V=[]
for k,r in enumerate(R):
    P=r["parole"]; a,b=P[0][1],P[-1][2]
    if k: t+=G.get(k,.17)
    V.append({"n":n,"r":k,"t":round(t-a,3)}); t+=b-a
dur=round(t+coda,1); json.dump({"dur":dur,"target":-14.5,"limite":.72,"fine":.12,"voce":V,"musica":[{"f":mus,"t":0,"g":0,"da":0,"fin":.02,"fout":.4}],"sfx":[]},open(f"/home/claude/lab/{d}/mix.json","w")); print("fine voce %.2f durata %.1f"%(t,dur))
