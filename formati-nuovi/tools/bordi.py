"""bordi.py: confini veri di una riga di voce. bordi(x,sr,a,b,...) sposta inizio e fine (secondi) fino al silenzio vero, senza entrare nelle parole vicine.
Regola di Riccardo (23/12, 12:31 e 12:36): mai una parola o una cifra tagliata a meta' suono. Attenzione alle doppie: dentro «quattro» c'e' un silenzio di 60-120 ms prima di «tro»: serve una pausa di almeno 150 ms per dire che la parola e' finita."""
import numpy as np
def livelli(x,sr):
    h=int(sr*.01); n=len(x)//h; e=20*np.log10(np.sqrt(np.mean(x[:n*h].reshape(n,h)**2,axis=1)+1e-12)+1e-9); return e,e<np.percentile(e[e>-50],70)-26
def bordi(x,sr,a,b,fine_parola,inizio_parola,prima=0.0,dopo=None):
    e,q=livelli(x,sr); n=len(e); D=n*.01 if dopo is None else dopo; B=A=None
    i=int(max(0,fine_parola-.06)*100); lim=min(n,int((max(D,fine_parola)+.5)*100)); k=i
    while k<lim:
        if q[k]:
            j=k
            while j<n and q[j]: j+=1
            if j-k>=15 or j>=n: B=min(k*.01+.07,j*.01); break
            k=j
        k+=1
    if B is None: # parole attaccate: il silenzio piu' lungo, o il punto piu' basso, tra le due
        l0,l1=max(0,int((fine_parola-.03)*100)),min(n,int((max(D,fine_parola)+.10)*100)); r=[];k=l0
        while k<l1:
            j=k
            while j<n and q[j]: j+=1
            if j>k: r.append((j-k,k)); k=j
            k+=1
        B=(max(r)[1]*.01+min(.05,max(r)[0]*.01)) if r and max(r)[0]>=3 else (l0+int(np.argmin(e[l0:max(l0+2,l1)])))*.01+.005
    j=int((inizio_parola+.05)*100); lo=max(0,int((min(prima,inizio_parola)-.35)*100)); k=j
    while k>lo:
        if q[k-1]:
            m=k-1
            while m>0 and q[m-1]: m-=1
            if k-m>=12 or m==0: A=max(k*.01-.05,m*.01); break
            k=m
        k-=1
    if A is None:
        l0,l1=max(0,int((min(prima,inizio_parola)-.03)*100)),int((inizio_parola+.02)*100); r=[];k=l0
        while k<l1:
            m=k
            while m<n and q[m]: m+=1
            if m>k: r.append((m-k,m)); k=m
            k+=1
        A=(max(r)[1]*.01-min(.04,max(r)[0]*.01)) if r and max(r)[0]>=3 else (l0+int(np.argmin(e[l0:max(l0+2,l1)])))*.01
    return round(max(0,A),3),round(B,3)
