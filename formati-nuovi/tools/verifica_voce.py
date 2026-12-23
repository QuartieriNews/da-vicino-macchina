"""verifica_voce.py <nome>... : controllo da fare per OGNI reel (Riccardo, 23/12, 12:31). Segnala le righe di voce che finiscono (o cominciano) mentre il suono e' ancora forte: parola o cifra tagliata a meta'."""
import sys,json,subprocess,numpy as np
SR=48000; V="/home/claude/lab/voci"; male=0
for n in sys.argv[1:]:
    R=json.load(open(f"{V}/{n}/righe.json")); X=[np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f"{V}/{n}/{i:02d}.wav","-ac","1","-ar",str(SR),"-f","f32le","-"],capture_output=True).stdout,np.float32) for i in range(len(R))]
    db=lambda x:20*np.log10(np.sqrt(np.mean(x**2)+1e-12)+1e-9); rif=db(np.concatenate(X)); out=[]
    for i,(r,x) in enumerate(zip(R,X)):
        c=db(x[-int(.045*SR):-int(.010*SR)])-rif; a=db(x[int(.008*SR):int(.030*SR)])-rif
        if c>-22: out.append(f"  riga {i}: FINE TAGLIATA ({c:.0f} dB) «…{' '.join(w[0] for w in r['parole'][-2:])}»"); male+=1
        if a>-8: out.append(f"  riga {i}: inizio secco ({a:.0f} dB) «{r['parole'][0][0]}…»")
    print(n,"ok" if not out else ""); print("\n".join(out)) if out else None
sys.exit(1 if male else 0)
