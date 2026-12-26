"""stacca.py <nome>... : dopo align.py e prima di cut.py. A ogni passaggio di riga cerca il silenzio vero (il piu' lungo tra l'inizio dell'ultima parola e la fine della prima parola dopo) e ci mette il confine: Whisper a volte attacca le due righe e cut.py taglia l'ultima parola («Stadio dei Cipressi», 26/12)."""
import sys,json,numpy as np,soundfile as sf
V="/home/claude/lab/voci"
for n in sys.argv[1:]:
    x,sr=sf.read(f"{V}/{n}.wav"); W=json.load(open(f"{V}/{n}.json")); h=int(sr*.01); m=len(x)//h; e=np.sqrt(np.mean(x[:m*h].reshape(m,h)**2,axis=1)+1e-12); db=20*np.log10(e+1e-9); q=db<max(-48,np.percentile(db,95)-34); S=[]; i=0
    while i<m:
        if q[i]:
            j=i
            while j<m and q[j]: j+=1
            if j-i>=20: S.append((i/100,j/100))
            i=j
        else: i+=1
    c=[]
    for a,b in zip(W,W[1:]):
        if a["r"]==b["r"]: continue
        L=[s for s in S if s[0]>a["s"]+.04 and s[1]<b["e"]-.02]
        if not L: c.append(f"{a['r']}|{b['r']} senza silenzio"); continue
        s=max(L,key=lambda s:s[1]-s[0])
        if abs(a["e"]-s[0])>.12 or abs(b["s"]-s[1])>.12: c.append(f"{a['r']}|{b['r']} {a['e']:.2f}/{b['s']:.2f} -> {s[0]:.2f}/{s[1]:.2f}")
        a["e"]=round(s[0],3); b["s"]=round(s[1],3)
    json.dump(W,open(f"{V}/{n}.json","w"),ensure_ascii=False); print(n,c)
