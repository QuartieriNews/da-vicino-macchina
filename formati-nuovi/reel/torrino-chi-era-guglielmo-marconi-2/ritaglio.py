from PIL import Image,ImageDraw,ImageFilter,ImageOps,ImageEnhance
import os,shutil
G="/home/claude/da-vicino-materiali/immagini"; O="/home/claude/lab/et-marconi/assets/img"; os.makedirs(O,exist_ok=True)
def tinta(c,a,b,m): return ImageOps.colorize(ImageOps.autocontrast(c.convert("L"),cutoff=1),a,b,mid=m)
# ritratto ritagliato
im=Image.open(f"{G}/chi-era-torrino-guglielmo-marconi-1908.jpg").convert("L"); k=1.826
P=[(63,578),(92,530),(150,482),(235,428),(258,404),(262,368),(247,330),(233,296),(224,266),(214,236),(214,206),(219,190),(215,150),(228,116),(262,92),(300,83),(340,82),(376,90),(408,114),(430,154),(438,208),(452,213),(457,238),(447,268),(430,287),(422,308),(421,346),(470,393),(540,428),(580,458),(592,490),(592,712),(60,712)]
W,H=im.size; m=Image.new("L",(W*2,H*2),0); ImageDraw.Draw(m).polygon([((x-63)*k*2,(y-6)*k*2) for x,y in P],fill=255); m=m.filter(ImageFilter.GaussianBlur(5)).point(lambda v:255 if v>127 else 0).resize((W,H),Image.LANCZOS)
c=ImageEnhance.Contrast(im.point(lambda v:min(255,int(v*1.15+14)))).enhance(1.05); col=tinta(c,"#2a1a2c","#fdf0d4","#b5764a")
pad=26; b=Image.new("L",(W+2*pad,H+2*pad),0); b.paste(m,(pad,pad)); big=b.filter(ImageFilter.MaxFilter(25)).filter(ImageFilter.GaussianBlur(1.2))
o=Image.new("RGBA",b.size,(253,246,230,0)); o.putalpha(big); t=Image.new("RGBA",b.size,(0,0,0,0)); t.paste(col,(pad,pad),m); o=Image.alpha_composite(o,t); o=o.crop((0,0,o.width,H+pad)); o=o.resize((800,int(o.height*800/o.width)),Image.LANCZOS); o.save(f"{O}/ritratto.png")
# carta: Atlantico
c=Image.open(f"{G}/chi-era-torrino-cavi-telegrafici-1901.png").convert("RGB").crop((300,250,900,850)).resize((1200,1200),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2,90,2)); c=ImageEnhance.Color(c).enhance(1.25); c.save(f"{O}/carta.jpg",quality=88)
# Coltano
a=Image.open(f"{G}/chi-era-torrino-centro-radio-di-coltano-antenne-1924.jpg").convert("L"); w,h=a.size; a=a.crop((int(w*.03),int(h*.08),int(w*.97),int(h*.75))); a=a.resize((1000,int(a.height*1000/a.width)),Image.LANCZOS); tinta(a,"#24365e","#fdeec8","#c98a5a").save(f"{O}/coltano.jpg",quality=88); print(o.size,a.size)
bg=Image.new("RGB",o.size,"#7ab"); bg.paste(o,(0,0),o); bg.save("/tmp/r1.jpg")
