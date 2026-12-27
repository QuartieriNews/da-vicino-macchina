import json,subprocess,numpy as np,cv2,sys
sys.path.insert(0,'/home/claude/lab'); from aperture import S
P=json.load(open('tagli.json')); R=json.load(open('rifare.json')); O={}; F={}
for i in S:
    a,b=P[i][0]; w,h=90,160; n=54
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',f'{max(0,a-.002):.3f}','-i','/home/claude/uscite/'+R[i]['file'],'-frames:v',str(n),'-vf',f'scale={w}:{h}','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout,np.uint8).reshape(-1,h,w,3).astype(np.float32)
    z=x.copy(); z[:,int(.605*h):int(.655*h)]=0   # senza sottotitoli
    d=np.array([np.abs(z[k+2]-z[k]).mean() for k in range(len(z)-2)]); F[i]=x
    lim=min(len(d),int(min(1.5,.55*(b-a))*30)); k=[q for q in range(lim) if d[q]>7]; de=(k[-1]+3)/30 if k else 0
    O[i]=round(de,3); print(i[-34:],'ritardo',O[i],'max %.1f'%d[:lim].max())
json.dump(O,open('ritardi.json','w'))
import os
G=[]
for n,i in enumerate(S):
    im=F[i][min(len(F[i])-1,int(round(O[i]*30)))].astype(np.uint8)[...,::-1].copy(); im=cv2.resize(im,(150,266)); cv2.putText(im,str(n+1),(3,18),0,.55,(0,0,255),2); G.append(im)
while len(G)%16: G.append(np.zeros_like(G[0]))
cv2.imwrite('/tmp/rit.jpg',np.vstack([np.hstack(G[k:k+16]) for k in range(0,len(G),16)]))
