"""righe.py <nome> <vel> <pausa> <frasi>  es: 0,4,5,14<Repubblica (fino alla parola),1>davanti (dalla parola). Taglia la voce con taglia.py"""
import json,sys,re,subprocess
n,vel,pa,sp=sys.argv[1:5]; W=json.load(open(f"/home/claude/lab/voci/{n}.w.json")); F=[];c=[]
for i,w in enumerate(W):
    c.append(i)
    if re.search(r"[.?!:]»?$",w[0]): F.append(c); c=[]
if c: F.append(c)
R=[]
for s in sp.split(","):
    m=re.match(r"(\d+)(?:>([^<]+))?(?:<(.+))?$",s); f=F[int(m[1])]
    if m[2]: f=f[next(k for k,i in enumerate(f) if W[i][0].lower().startswith(m[2].lower())):]
    if m[3]: f=f[:next(k for k,i in enumerate(f) if W[i][0].lower().startswith(m[3].lower()))+1]
    a,b=W[f[0]][1],W[f[-1]][2]; pr=W[f[0]-1][2] if f[0] else 0; su=W[f[-1]+1][1] if f[-1]+1<len(W) else b+.3
    tx=" ".join(W[i][0] for i in f); R.append([round(max(a-.08,(a+pr)/2 if f[0] else 0),3),round(min(b+.14,(b+su)/2),3),tx])
subprocess.run([sys.executable,"/home/claude/lab/tools/taglia.py",n,vel,pa],input=json.dumps(R),text=True,check=True)
