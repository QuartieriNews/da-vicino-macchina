"""pacco5.py <id>...: mette nel pacco la versione con l'inizio forte (out5) e prepara i pezzi per Meta"""
import json,shutil,subprocess,sys,os,glob
os.chdir('/home/claude/uscite'); subprocess.run('git pull -q --rebase',shell=True,check=True)
U=json.load(open('uscite.json')); O='/home/claude/pubblica/sc'; os.makedirs(O,exist_ok=True); L='/home/claude/lab'
SP={'il-quizzone-ostia-7':'/home/claude/confr/Quizzone_Ostia_1932_NUOVO.mp4'}
for i in sys.argv[1:]:
    r=[u for u in U if u['id']==i and u['data']>='2026-12-28' and u['formato']=='reel']; assert len(r)==1,(i,len(r)); r=r[0]; src=SP.get(i,f'{L}/out5/{i}.mp4'); assert os.path.getsize(src)>1e6
    if os.path.getsize(src)>10.45e6:
        du=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',src],capture_output=True,text=True).stdout); br=int(10.0e6*8/du/1000-200)
        for ps in(1,2): subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-c:v','libx264','-preset','medium','-b:v',f'{br}k','-pass',str(ps),'-passlogfile','/tmp/p5','-pix_fmt','yuv420p',*(['-an','-f','null','/dev/null'] if ps==1 else ['-c:a','copy','-movflags','+faststart','/tmp/p5.mp4'])],check=True)
        shutil.move('/tmp/p5.mp4',r['file'])
    else: shutil.copy(src,r['file'])
    r['apertura']='primi 5 secondi, 27/12/2026'
    k=f"{r['data'][5:]}_{r['ora'].replace(':','')}_{r['account']}"; d=f'{O}/{k}'; shutil.rmtree(d,ignore_errors=True); os.makedirs(d); subprocess.run(['split','-b','3500000','-d','-a','2',r['file'],d+'/part_'],check=True); P=sorted(glob.glob(d+'/part_*')); a,m,g=r['data'].split('-'); h,mi=map(int,r['ora'].split(':'))
    json.dump({'c':r['didascalia'],'pag':r['account'].split('-')[-1].capitalize(),'d':f'{g}/{m}/{a}','dl':f"{int(g)} {'December' if m=='12' else 'January'} {a}",'h':h,'m':mi,'n':len(P),'peso':sum(map(os.path.getsize,P))},open(d+'/cap.json','w'),ensure_ascii=False)
    print(k,i,len(P),'pezzi',r['asset_id'],'|',r['didascalia'][:60].replace('\n',' '))
open('uscite.json','w').write(json.dumps(U,indent=1,ensure_ascii=False))
fs=[u['file'] for u in U if u['id'] in sys.argv[1:] and u['formato']=='reel' and u['data']>='2026-12-28']
subprocess.run(['git','add','--sparse','uscite.json',*fs],check=True); subprocess.run(['git','commit','-q','-m',f'Inizio forte nei primi 5 secondi: {len(fs)} reel'],check=True); print(subprocess.run('git -c push.negotiate=true push -q origin uscite && git log -1 --format=%h',shell=True,capture_output=True,text=True))
