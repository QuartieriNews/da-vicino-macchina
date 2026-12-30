import sys,subprocess,numpy as np,re
from faster_whisper import WhisperModel
M=WhisperModel('small',device='cpu',compute_type='int8')
for f in sys.argv[1:]:
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32); s,_=M.transcribe(a,language='it',beam_size=3); t=' '.join(x.text.strip() for x in s)
    print('##',f.split('/')[-1],round(len(a)/16000,1),'|',t[:230],'| quartiere:',[t[max(0,m.start()-20):m.end()+18] for m in re.finditer('quartier',t,re.I)],flush=True)
