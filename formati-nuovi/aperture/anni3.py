import json,subprocess,numpy as np,re,sys
from faster_whisper import WhisperModel
m=WhisperModel('small',compute_type='int8'); log=open('riapri.log').read().split('\n')
for i in (sys.argv[1:] or open('ordine.txt').read().split()):
    if 'quizzone' not in i: continue
    g=json.loads(re.search(r'giunti (\[.*?\])',[x for x in log if x.startswith(i[:46])][-1]).group(1))
    # pezzo dell'anno: dopo il primo giunto fino al secondo
    a,b=g[0]-.05,g[1]-.02
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-t',str(b-a),'-i',f'out5/{i}.mp4','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
    print(i[-24:],'|',' '.join(s.text.strip() for s in m.transcribe(np.concatenate([np.zeros(3000,np.float32),x,np.zeros(8000,np.float32)]),language='it')[0]))
