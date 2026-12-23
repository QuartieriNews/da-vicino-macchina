import sys,json,subprocess,numpy as np
from faster_whisper import WhisperModel
m=WhisperModel("small",device="cpu",compute_type="int8",cpu_threads=2)
G={'chiera':'Prenestina, Praeneste, Palestrina, Fortuna Primigenia, Centocelle, oracolo, sorti','falsa':'Garbatella, Commodilla, Adautto, Felice, Alvaro Amici','pasolini':'Monteverde, Donna Olimpia, Riccetto, Ponte Sisto, Marcello, Pasolini','pavese':'Ostia, Pablo, Torino, San Pietro, Pavese','zola':'Prati di Castello, Pierre, Zola','michele':'Alessandro Michele, Val Melaina, Tufello, Gucci, Fendi, Karl Lagerfeld, Valentino, Montesacro'}
for k in sys.argv[1:]:
    raw=subprocess.run(["ffmpeg","-v","error","-i",f"voci/{k}.wav","-ac","1","-ar","16000","-f","s16le","-"],capture_output=True).stdout
    x=np.frombuffer(raw,np.int16).astype(np.float32)/32768
    s,_=m.transcribe(x,language='it',initial_prompt=G.get(k),beam_size=3,word_timestamps=True); s=list(s)
    json.dump([[w.word.strip(),round(w.start,2),round(w.end,2)] for q in s for w in q.words],open(f'voci/{k}.w.json','w'),ensure_ascii=False)
    print('##',k,round(len(x)/16000,1)); print(' '.join(q.text.strip() for q in s)); print()
