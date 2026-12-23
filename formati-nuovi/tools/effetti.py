"""effetti.py <cartella> : legge da stdin righe 'suono tempo[,tempo...] dB [velocita]' e le mette in mix.json. Nomi brevi: vento carta tonfo botto blob1..4 nota1..4 tic blocco strappo1..4 scricchio riser tuffo spray battito vibra motore"""
import json,sys,re
d=sys.argv[1]; m=json.load(open(f"/home/claude/lab/{d}/mix.json")); F=[]
for r in sys.stdin.read().strip().splitlines():
    p=r.split(); n=p[0]; k=re.match(r"([a-z]+)(\d?)$",n); f=f"{k[1]}-0{k[2] or 1}.wav"; v=float(p[3]) if len(p)>3 else 1
    for t in p[1].split(","):
        if ":" in t: a,b,s=map(float,t.split(":")); x=a; L=[]
        else: L=[float(t)]
        if ":" in t:
            while x<b: L.append(x); x+=s
        F+=[dict(f=f,t=round(x,3),g=float(p[2]),**({"rate":v} if v!=1 else {})) for x in L]
m["sfx"]=F; json.dump(m,open(f"/home/claude/lab/{d}/mix.json","w")); print(len(F),"effetti")
