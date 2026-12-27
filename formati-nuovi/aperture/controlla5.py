import sys,re,json,subprocess,os,numpy as np
from faster_whisper import WhisperModel
m=WhisperModel('small',device='cpu',compute_type='int8',cpu_threads=1)
log=open('riapri.log').read(); V='/home/claude/lab/verifica5.json'; Q=json.load(open(V)) if os.path.exists(V) else {}
def fr(i,t,o): subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{t:.2f}','-i',f'out5/{i}.mp4','-frames:v','1','-vf','scale=200:-2',o])
rows=[]
for i in sys.argv[2:]:
    l=[x for x in log.split('\n') if x.startswith(i[:46])][-1]; g=json.loads(re.search(r'giunti (\[.*?\])',l).group(1)); g1=g[0]; T=[0,1.2,min(g1-.3,2.6),g1-.35,g1-.12,g1+.05,g1+.25,g1+1.2]
    for h in g[1:3]: T+=[h-.3,h+.05,h+.3]
    T+=[T[-1]+2]*(14-len(T)); T=T[:14]
    fs=[]
    for k,t in enumerate(T): o=f'/tmp/c5-{k:02d}.jpg'; fr(i,t,o); fs.append(o)
    r=f'/tmp/riga-{len(rows)}.jpg'; subprocess.run(['montage',*fs,'-tile','14x1','-geometry','+2+2',r]); rows.append(r)
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-t',str(max(g)+4.5),'-i',f'out5/{i}.mp4','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32); s,_=m.transcribe(a,language='it',beam_size=2,condition_on_previous_text=False); t=' '.join(x.text.strip() for x in s); Q[i]=t; print(l[:200].split(' durata')[0][-40:],'|',re.search(r'giunti.*LUFS\S* \S+',l).group(0),'\n   ',t,flush=True)
json.dump(Q,open(V,'w'),ensure_ascii=False); subprocess.run(['convert',*rows,'-append',sys.argv[1]])
