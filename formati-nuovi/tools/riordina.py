"""riordina.py <voce> <ordine: 0,1,2…> [riga:parola da cui partire …] : mette in un altro ordine le righe gia' tagliate (stessa lettura, nessuna voce nuova), toglie l'inizio di una riga o accorcia una pausa interna
   taglia=riga:indice  -> la riga (numero vecchio) comincia da quella parola ; stringi=riga:indice:secondi -> la pausa prima di quella parola scende a tot secondi"""
DA,A_=-.11,.14
import sys,json,os,shutil,numpy as np,soundfile as sf
n=sys.argv[1]; O=[int(x) for x in sys.argv[2].split(",")]; D=f"voci/{n}"; S=f"voci/{n}-prima"; R=json.load(open(f"{S}/righe.json")); op=[a.split("=") for a in sys.argv[3:]]; out=[]
for j,i in enumerate(O):
    r=json.loads(json.dumps(R[i])); x,sr=sf.read(f"{S}/{i:02d}.wav",always_2d=True); W=r["parole"]
    env=lambda a,b:np.sqrt(np.convolve((x[int(a*sr):int(b*sr)]**2).mean(1),np.ones(int(.008*sr))/int(.008*sr),"same"))
    for k,v in op:
        p=v.split(":")
        if int(p[0])!=i: continue
        q=int(p[1]); a,b=W[q-1][2],W[q][1]
        if k=="taglia":
            e=env(b-DA,b+A_); c=b-DA+np.argmin(e)/sr; c=max(0,c-.004); x=x[int(c*sr):].copy(); f=int(.006*sr); x[:f]*=np.linspace(0,1,f)[:,None]; r["parole"]=W=[[w[0],max(.0,w[1]-c),w[2]-c] for w in W[q:]]; r["testo"]=" ".join(w[0] for w in W); r["testo"]=r["testo"][0].upper()+r["testo"][1:]; W[0][0]=W[0][0][0].upper()+W[0][0][1:]; print("taglio riga",i,"a",round(c,3),"rms",round(float(e.min()),4))
        if k=="stringi":
            t=float(p[2]); e=env(a-.1,b+.02); zz=np.where(e<max(e.min()*3,.0035))[0]; A=a-.1+zz[0]/sr; B=a-.1+zz[-1]/sr; g=max(0,(B-A)-t)
            if g>0:
                m=A+(B-A)/2; i0,i1=int((m-g/2)*sr),int((m+g/2)*sr); f=int(.01*sr); y=x.copy(); mix=y[i0-f:i0]*np.linspace(1,0,f)[:,None]+y[i1-f:i1]*np.linspace(0,1,f)[:,None]; x=np.concatenate([y[:i0-f],mix,y[i1:]]); W=r["parole"]=[[w[0],w[1]-(g if w[1]>=m else 0),w[2]-(g if w[2]>m+g/2 or w[1]>=m else 0)] for w in W]
            print("riga",i,"pausa",round(B-A,2),"->",t)
    r["dur"]=round(len(x)/sr,3); sf.write(f"{D}/{j:02d}.wav",x,sr,subtype=sf.info(f"{S}/{i:02d}.wav").subtype); out.append(r)
for j in range(len(O),40):
    if os.path.exists(f"{D}/{j:02d}.wav"): os.remove(f"{D}/{j:02d}.wav")
json.dump(out,open(f"{D}/righe.json","w"),ensure_ascii=False); open(f"voci/{n}.txt","w").write("\n".join(r["testo"] for r in out)+"\n"); print("totale",round(sum(r["dur"] for r in out),2))
