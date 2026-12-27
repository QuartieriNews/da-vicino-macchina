# sposta i tagli sull'inizio esatto delle righe di voce (mix.json della scena), dove c'e'
import json,sys,os
sys.path.insert(0,'/home/claude/lab'); from mappa import N; from aperture import S
N['chi-era-cassia-4']='cassia-via-fausta-una-voce'
B='/home/claude/da-vicino-macchina/formati-nuovi/reel/'; P=json.load(open('tagli.json')); fuori=[]; stretti=[]
for i in S:
    M=json.load(open(B+N[i]+'/mix.json')); dv=M['dur']; f=B+N[i]; V=next((json.load(open(f+'/'+q)) for q in('voce.json','righe.json') if os.path.exists(f+'/'+q)),None)
    t=[v['t'] for v in M['voce']]; fine=[(v['t']+(V[k]['parole'][-1][2] if V and len(V)==len(t) else 0)) for k,v in enumerate(M['voce'])]
    ini=[(v['t']+(V[k]['parole'][0][1] if V and len(V)==len(t) else 0)) for k,v in enumerate(M['voce'])]
    dur_f=P[i][-1][1]
    for s in P[i]:
        for q in(0,1):
            c=s[q]
            if c<.05 or c>dur_f-.05: continue
            d=[(abs(c-x),k) for k,x in enumerate(ini)]; d.sort()
            if d[0][1]>0 and (d[0][0]<=.45 or (q==0 and 0<ini[d[0][1]]-c<=.8)):
                k=d[0][1]; n=ini[k]-.045
                if V: 
                    n=max(ini[k]-.09,min(ini[k]-.03,(ini[k]+fine[k-1])/2 if ini[k]-fine[k-1]<.18 else ini[k]-.09))
                    if ini[k]-fine[k-1]<.06: stretti.append((i[-30:],round(c,2),round(ini[k]-fine[k-1],2)))
                s[q]=round(round(n*30)/30,4)
            else: fuori.append((i[-34:],'ab'[q],round(c,2),'riga piu vicina %.2f'%ini[d[0][1]]))
json.dump(P,open('tagli.json','w')); print('fuori riga:'); [print(' ',x) for x in fuori]; print('stretti',stretti)
