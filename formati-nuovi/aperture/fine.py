"""fine.py: per ogni taglio controlla con il VAD se cade nel parlato (suono coperto prima/dopo il taglio)"""
import json,subprocess,numpy as np,sys
from faster_whisper.vad import get_vad_model
VM=get_vad_model(); P=json.load(open('tagli.json')); R=json.load(open('rifare.json')); T=json.load(open('trascritti.json'))
ids=sys.argv[1:] or open('ordine.txt').read().split()
for i in ids:
    src=subprocess.run(['git','-C','/home/claude/uscite','log','--format=%H','--','uscite.json'],capture_output=True) if False else None
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','/home/claude/lab/orig/'+i+'.mp4','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
    n=len(x)//512*512; p=np.asarray(VM(x[:n].copy())).reshape(-1); F=.032; D=len(x)/16000
    for a,b in P[i]:
        for t,lab in((a,'inizio'),(b,'fine')):
            if t<.05 or t>D-.3: continue
            k=int(t/F); q=p[max(0,k-3):k+4]
            if q.min()>.35: print(i,lab,round(t,2),'VAD',' '.join('%.1f'%v for v in p[max(0,k-12):k+13]),[w for w in T[i] if abs(w[1]-t)<.7 or abs(w[2]-t)<.7])
