"""porta.py id=file ... : mette nel pacco le versioni corrette (sotto 10,4 MB) con le didascalie nuove"""
import json,sys,os,shutil,subprocess
os.chdir('/home/claude/uscite'); subprocess.run('git pull -q --rebase --autostash',shell=True,check=True)
f='uscite.json'; raw=open(f,encoding='utf8').read(); u=json.loads(raw); fin="\n" if raw.endswith("\n") else ""; ind=next(i for i in(1,2,None) if json.dumps(u,ensure_ascii=False,indent=i)+fin==raw)
F=[]
for a in sys.argv[1:]:
    i,src=a.split('='); r=[x for x in u if x['id']==i and x['data']>='2026-12-31']; assert len(r)==1,(i,len(r)); r=r[0]
    if not os.path.exists(r['file']): subprocess.run(['git','sparse-checkout','add','--skip-checks','/'+r['file']],check=True)
    if os.path.getsize(src)>10.45e6 and not i.startswith(('weekend','tutti')):
        du=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',src],capture_output=True,text=True).stdout); br=int(10.0e6*8/du/1000-200)
        for ps in(1,2): subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-c:v','libx264','-preset','medium','-b:v',f'{br}k','-pass',str(ps),'-passlogfile',f'/tmp/pp{os.getpid()}','-pix_fmt','yuv420p',*(['-an','-f','null','/dev/null'] if ps==1 else ['-c:a','copy','-movflags','+faststart',f'/tmp/pp{os.getpid()}.mp4'])],check=True,stderr=subprocess.DEVNULL)
        shutil.move(f'/tmp/pp{os.getpid()}.mp4',r['file'])
    else: shutil.copy(src,r['file'])
    r['corretto']='rione o quartiere giusto, 30/12/2026'; F.append(r['file']); print(i,r['data'],round(os.path.getsize(r['file'])/1e6,1),'MB')
open(f,'w',encoding='utf8').write(json.dumps(u,ensure_ascii=False,indent=ind)+fin)
subprocess.run(['git','add','--sparse',f,*F],check=True); subprocess.run(['git','commit','-q','-m',f'Rione o quartiere giusto: {len(F)} reel'],check=True); print(subprocess.run('git pull -q --rebase && git -c push.negotiate=true push -q origin HEAD:uscite && git log -1 --format=%h',shell=True,capture_output=True,text=True))
