import subprocess, numpy as np, os, sys, json, shutil
SR=48000
def load(f,a=None,b=None,tempo=None):
    cmd=["ffmpeg","-v","error"]
    if a is not None: cmd+=["-ss",str(a)]
    if b is not None: cmd+=["-to",str(b)]
    cmd+=["-i",f]
    if tempo: cmd+=["-af",f"atempo={tempo}"]
    cmd+=["-f","f32le","-ac","1","-ar",str(SR),"-"]
    return np.frombuffer(subprocess.run(cmd,capture_output=True).stdout,np.float32).copy()
def rms(x):
    y=x[np.abs(x)>0.01]; return float(np.sqrt(np.mean(y**2))) if len(y) else 1e-6
def join(parts,xf=int(0.03*SR)):
    parts=[p for p in parts if len(p)>xf]; out=parts[0]
    for p in parts[1:]:
        r=np.linspace(1,0,xf); out=np.concatenate([out[:-xf], out[-xf:]*r+p[:xf]*(1-r), p[xf:]])
    return out
def save(x,f):
    t=f+".f32"; open(t,"wb").write(x.astype(np.float32).tobytes())
    subprocess.run(["ffmpeg","-v","error","-y","-f","f32le","-ar",str(SR),"-ac","1","-i",t,"-c:a","libmp3lame","-b:a","192k",f],check=True); os.remove(t)
# ops: list of [a,b,None] (cut) or [a,b,donor,da,db,tempo] (replace); times in seconds, in increasing order
ep=sys.argv[1]; ops=json.loads(sys.argv[2])
d=f"/home/claude/Perche/puntate/{ep}"; os.makedirs(f"{d}/scartate",exist_ok=True)
orig=f"{d}/scartate/voce-pre-revisione.mp3"
if not os.path.exists(orig): shutil.copy(f"{d}/assets/audio/voce.mp3",orig)
a=load(orig); parts=[]; prev=0.0
for op in ops:
    s,e=op[0],op[1]
    parts.append(a[int(prev*SR):int(s*SR)])
    if len(op)>2 and op[2]:
        don=load(op[2],op[3],op[4],op[5] if len(op)>5 else None)
        ctx=a[int(max(0,s-8)*SR):int(s*SR)]
        don=don*(rms(ctx)/rms(don)); parts.append(don)
    prev=e
parts.append(a[int(prev*SR):])
out=join(parts); save(out,f"{d}/assets/audio/voce.mp3")
print(ep,"da",round(len(a)/SR,2),"a",round(len(out)/SR,2))
