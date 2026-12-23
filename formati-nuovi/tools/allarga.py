"""allarga.py <cartella> <voce> <coda s> [riga:gap ...] : ridistribuisce le righe con pause nuove e sposta con loro effetti e invito a seguire. Se <voce>/righe.vecchie.json esiste (voce ritagliata a un'altra velocita') lo usa per i tempi di prima."""
import json,sys,os,re,bisect
d,n,coda=sys.argv[1],sys.argv[2],float(sys.argv[3]); G=dict((int(a.split(":")[0]),float(a.split(":")[1])) for a in sys.argv[4:]); B="/home/claude/lab"
m=json.load(open(f"{B}/{d}/mix.json")); R=json.load(open(f"{B}/voci/{n}/righe.json")); pv=f"{B}/voci/{n}/righe.vecchie.json"; Q=json.load(open(pv)) if os.path.exists(pv) else R
A=[(0,0)]; t=.1; V=[]
for k,(r,q,v) in enumerate(zip(R,Q,m["voce"])):
    a,b=r["parole"][0][1],r["parole"][-1][2]; oa,ob=v["t"]+q["parole"][0][1],v["t"]+q["parole"][-1][2]; og=oa-(A[-1][0] if k else 0)
    if k: t+=G.get(k,max(.17,og))
    A+=[(oa,t),(ob,t+b-a)]; V.append({"n":n,"r":k,"t":round(t-a,3)}); t+=b-a
A.append((m["dur"],t+coda)); dur=round(t+coda,1)
def f(x):
    i=max(1,min(len(A)-1,bisect.bisect_left([p[0] for p in A],x))); (x0,y0),(x1,y1)=A[i-1],A[i]; return y1 if x1==x0 else y0+(y1-y0)*(x-x0)/(x1-x0)
for s in m["sfx"]: s["t"]=round(f(s["t"]),3)
od=m["dur"]; m["voce"]=V; m["dur"]=dur; json.dump(m,open(f"{B}/{d}/mix.json","w")); p=f"{B}/{d}/scena.js"; s=open(p).read()
s=s.replace(f"DUR={od}",f"DUR={dur}"); s=re.sub(r"segui:([\d.]+)",lambda z:"segui:%.1f"%f(float(z[1])),s); open(p,"w").write(s); print(d,od,"->",dur,re.search(r"DUR=[\d.]+",s)[0],re.search(r"segui:[\d.]+",s)[0])
