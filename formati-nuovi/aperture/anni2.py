import json,subprocess,numpy as np
from faster_whisper import WhisperModel
import glob,os
d=glob.glob(os.path.expanduser('~/.cache/huggingface/hub/models--mobiuslabsgmbh--faster-whisper-large-v3-turbo/snapshots/*'))[0]
m=WhisperModel(d,compute_type='int8',cpu_threads=2); P=json.load(open('tagli.json'))
def au(f,b): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-t',str(b),'-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
for i in open('ordine.txt').read().split():
    if 'quizzone' not in i: continue
    e=[p for p in P[i] if p[0]<.05][0][1]; x=au(f'orig/{i}.mp4',e+2.2)
    w=[(w.word.strip(),round(float(w.start),2),round(float(w.end),2)) for s in m.transcribe(np.concatenate([x,np.zeros(4000,np.float32)]),language='it',word_timestamps=True,beam_size=1)[0] for w in s.words]
    h=80; en=np.array([(x[k*h:(k+1)*h]**2).mean() for k in range(len(x)//h)]); en=np.convolve(en,np.ones(5)/5,'same'); db=10*np.log10(en+1e-10)
    k=int(e*200); q=db[k-20:k+130]
    print(i[-22:],'e=%.2f'%e,[y for y in w if y[1]>e-1.4]); print('   ',' '.join('%d:%d'%(j*2.5-10,q[j:j+5].mean()) for j in range(0,len(q)-5,5)).replace('.0',''))
