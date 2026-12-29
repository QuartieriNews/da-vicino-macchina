"""prepara le immagini d'archivio del reel (due tinte, ritaglio): dal magazzino a assets/img"""
import numpy as np
from PIL import Image, ImageFilter, ImageDraw
M="/home/claude/da-vicino-materiali/immagini/perche-pietralata-sarcofago-di-portonaccio-"; O="/home/claude/lab/pt-generale/assets/img/"
def due(i,g=1.0,lo=2,hi=98):
    a=np.asarray(i.convert("L")).astype(float); p,q=np.percentile(a,[lo,hi]); a=np.clip((a-p)/(q-p),0,1)**g
    K=[(0,(38,18,30)),(.35,(122,78,58)),(.7,(214,176,128)),(1,(255,246,224))]; o=np.zeros(a.shape+(3,))
    for c in range(3): o[...,c]=np.interp(a,[k[0] for k in K],[k[1][c] for k in K])
    return Image.fromarray(o.astype("uint8"))
a=Image.open(M+"intero.jpg").convert("RGB"); b=Image.open(M+"generale-senza-volto.jpg").convert("RGB")
# sarcofago intero ritagliato
s=1920/1400; pol=[(24,60),(34,24),(80,10),(112,28),(136,52),(146,10),(1000,4),(1276,10),(1284,52),(1306,30),(1345,24),(1388,48),(1390,120),(1382,205),(1376,232),(1370,300),(1366,420),(1362,520),(1354,820),(1372,848),(10,848),(34,816),(40,480),(30,300),(30,205),(22,170)]
m=Image.new("L",a.size,0); ImageDraw.Draw(m).polygon([(x*s,y*s) for x,y in pol],fill=255); m=m.filter(ImageFilter.GaussianBlur(1.2)); d=due(a,.95).convert("RGBA"); d.putalpha(m); d.resize((1500,int(1500*a.size[1]/a.size[0])),Image.LANCZOS).save(O+"sar.png")
due(a.crop((40,292,1880,1160)),.92).save(O+"bat.jpg",quality=88)
due(b,.80,1,99).save(O+"gen.jpg",quality=90)
c=a.crop((796,4,1046,276)); c=due(c,.9).resize((1000,1088),Image.LANCZOS).filter(ImageFilter.UnsharpMask(4,90,2)); c.save(O+"noz.jpg",quality=90)
