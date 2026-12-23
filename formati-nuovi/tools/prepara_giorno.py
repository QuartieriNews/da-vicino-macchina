"""prepara_giorno.py <GG> nome:account:id ... : versione per il pacco e pezzi per il caricamento, in /home/claude/pubblica/<GG>/"""
import sys,subprocess,os,glob
G=sys.argv[1]; O=f"/home/claude/pubblica/{G}"
for a in sys.argv[2:]:
    n,acc,i=a.split(":"); d=f"{O}/{acc}"; os.makedirs(d,exist_ok=True); f=f"{d}/{i}.mp4"
    subprocess.run(["ffmpeg","-v","error","-y","-i",f"/home/claude/lab/out/{n}.mp4","-i",f"/home/claude/lab/{n}/assets/mix.wav","-map","0:v","-map","1:a","-c:v","libx264","-preset","veryfast","-crf","24","-maxrate","2600k","-bufsize","5200k","-pix_fmt","yuv420p","-c:a","aac","-b:a","128k","-ar","48000","-shortest","-movflags","+faststart",f],check=True)
    [os.remove(p) for p in glob.glob(f"{d}/part_*")]; subprocess.run(["split","-b","3500000","-d","-a","2",f,f"{d}/part_"],check=True)
    print(acc,os.path.getsize(f),len(glob.glob(f"{d}/part_*")),subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f],capture_output=True,text=True).stdout.strip())
