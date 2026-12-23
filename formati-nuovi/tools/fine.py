"""fine.py <nome> <da> <a>: energia ogni 20 ms (dB) della voce intera, per scegliere un taglio a mano"""
import sys,numpy as np,soundfile as sf
x,sr=sf.read(f"/home/claude/lab/voci/{sys.argv[1]}.wav"); a,b=float(sys.argv[2]),float(sys.argv[3]); h=int(.02*sr)
print(" ".join(f"{t:.2f}:{20*np.log10(np.sqrt(np.mean(x[int(t*sr):int(t*sr)+h]**2))+1e-9):.0f}" for t in np.arange(a,b,.04)))
