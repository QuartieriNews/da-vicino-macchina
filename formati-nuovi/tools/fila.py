"""fila.py <cartella> <coda s> <musica> <voce:righe[+pausa]> ...  mette in fila righe di voci diverse e scrive mix.json
es: fila.py au-zola 2.4 vip-pianoforte-contemplativo-01.mp3 nq:0 au-zola:0+.12 au-zola:1+.5 au-zola:2-4  (pausa = silenzio prima della riga; di base 0,17 s, 0,12 dentro un intervallo)"""
import json,sys,re
d,coda,mus=sys.argv[1],float(sys.argv[2]),sys.argv[3]; t=.1; V=[]; R={}
for a in sys.argv[4:]:
    m=re.match(r"([\w-]+):(\d+)(?:-(\d+))?(?:\+([\d.]+))?$",a); n=m[1]; R.setdefault(n,json.load(open(f"/home/claude/lab/voci/{n}/righe.json")))
    for r in range(int(m[2]),int(m[3] or m[2])+1):
        P=R[n][r]["parole"]; x,y=P[0][1],P[-1][2]
        if V: t+=float(m[4]) if m[4] else .17
        V.append({"n":n,"r":r,"t":round(t-x,3)}); print("%6.2f"%t," ".join(p[0] for p in P)[:80]); t+=y-x
dur=round(t+coda,1); json.dump({"dur":dur,"target":-14.5,"limite":.72,"fine":.12,"voce":V,"musica":[{"f":mus,"t":0,"g":0,"da":0,"fin":.02,"fout":.4}],"sfx":[]},open(f"/home/claude/lab/{d}/mix.json","w")); print("fine voce %.2f durata %.1f"%(t,dur))
