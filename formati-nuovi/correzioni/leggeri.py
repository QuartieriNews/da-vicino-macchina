import os,glob,json,subprocess
S='/home/claude/pubblica/sc'
for d in sorted(glob.glob(S+'/01-*')):
    P=sorted(glob.glob(d+'/part_*'))
    if len(P)<=3: continue
    t='/home/claude/pubblica/tmp.mp4'; o='/home/claude/pubblica/tmp2.mp4'
    with open(t,'wb') as f:
        for p in P: f.write(open(p,'rb').read())
    du=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',t],capture_output=True,text=True).stdout); br=int(9.7e6*8/du/1000-200)
    subprocess.run(['ffmpeg','-v','error','-y','-i',t,'-c:v','libx264','-preset','fast','-b:v',f'{br}k','-maxrate',f'{int(br*1.6)}k','-bufsize',f'{br*3}k','-pix_fmt','yuv420p','-c:a','copy','-movflags','+faststart',o],check=True)
    z=os.path.getsize(o)
    if z>10.49e6: print('grande',d,z,flush=True)
    N=d+'/n_'; subprocess.run(['split','-b','3500000','-d','-a','2',o,N],check=True); K=sorted(glob.glob(N+'*'))
    for p in P: os.remove(p)
    for k in K: os.rename(k,k.replace('/n_','/part_'))
    q=json.load(open(d+'/cap.json')); q['n']=len(K); q['peso']=z; json.dump(q,open(d+'/cap.json','w'),ensure_ascii=False); open(d+'/pronto','w').write('1'); print(os.path.basename(d),len(K),round(z/1e6,1),br,flush=True)
print('FINITO')
