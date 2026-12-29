import subprocess,sys
M='/home/claude/da-vicino-materiali/'
def mix(video,mus,ss,dur,eff,out,vm=.42):
    inp=['-i',video,'-ss',str(ss),'-t',str(dur),'-i',M+'musica/'+mus+'.mp3']; f=[f'[1:a]aresample=48000,volume={vm},afade=t=in:d=0.15,afade=t=out:st={dur-1.4}:d=1.4[m]']; L='[m]'
    for i,(n,t,v) in enumerate(eff):
        e=M+'effetti/'+n; inp+=['-i',e if '.' in n else e+'.mp3']; f.append(f'[{i+2}:a]aresample=48000,volume={v},adelay={int(t*1000)}:all=1[e{i}]'); L+=f'[e{i}]'
    f.append(f'{L}amix=inputs={len(eff)+1}:normalize=0:duration=first,alimiter=limit=0.85,loudnorm=I=-15:TP=-1.5:LRA=9[a]')
    subprocess.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',';'.join(f),'-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-ar','48000','-t',str(dur),'-movflags','+faststart',out],check=True)
if sys.argv[1]=='palina':
    d='esperimento-decodifica-01'; b='esperimento-bip-01'
    mix('palina-muto.mp4','vip-funk-scherzoso-01',0,18.6,[(d,0,.5),('esperimento-sbam-01',2.35,.7),(d,4.05,.5),(d,5.6,.5),('vip-ding-01',5.75,.5),(d,7.15,.5),('esperimento-motore-01',8.0,.8),('perche-whoosh-a',8.7,.8),(b,11.45,.9),(b,11.6,.9),(b,12.65,.9),(b,12.8,.9),(b,13.85,.9),(b,14.0,.9),(d,15.5,.5),('vip-ding-02',16.4,.6)],'nuovo-stile-notizie-2-la-palina.mp4')
else:
    w='perche-whoosh-a'
    mix('alto-muto.mp4','vip-synth-moderno-01',0,20,[('esperimento-sbam-01',0,.35),('perche-whoosh-b',.9,.7),('esperimento-raggio-01',2.4,.7),(w,4.3,.6),(w,5.95,.6),('vip-ding-01',6.1,.45),(w,7.45,.6),('perche-whoosh-c',8.8,.8),(w,11.7,.6),('esperimento-raggio-01',10.6,.4),(w,13.2,.6),(w,14.7,.6),('esperimento-riser-01',15.2,.4),('esperimento-botto-01',16.8,.6),('vip-ding-02',17.7,.5)],'nuovo-stile-notizie-1-dall-alto.mp4')
