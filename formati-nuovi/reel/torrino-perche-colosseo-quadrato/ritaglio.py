from PIL import Image,ImageDraw,ImageFilter,ImageOps
im=Image.open("/home/claude/da-vicino-materiali/immagini/esperimento-colosseo-facciata-1778.jpg").convert("L"); s=im.width/1400
P=[(201,650),(203,600),(205,480),(209,420),(232,372),(258,336),(300,282),(340,243),(385,205),(440,166),(500,133),(560,108),(620,94),(690,84),(714,93),(722,114),(805,118),(812,92),(860,97),(920,108),(985,124),(1049,150),(1051,308),(1064,328),(1062,430),(1080,428),(1081,380),(1150,394),(1219,433),(1222,520),(1221,622),(1140,655),(1062,688),(900,702),(700,706),(520,698),(400,688),(300,676)]
bx=(190,74,1234,716); W=1500; k=W/(bx[2]-bx[0]); H=int((bx[3]-bx[1])*k)
c=im.crop([int(v*s) for v in bx]).resize((W,H),Image.LANCZOS); c=ImageOps.autocontrast(c,cutoff=1)
col=ImageOps.colorize(c,"#4a2a22","#fbeed0",mid="#c98a5a")
m=Image.new("L",(W*2,H*2),0); ImageDraw.Draw(m).polygon([((x-bx[0])*k*2,(y-bx[1])*k*2) for x,y in P],fill=255); m=m.resize((W,H),Image.LANCZOS)
pad=30; b=Image.new("L",(W+2*pad,H+2*pad),0); b.paste(m,(pad,pad)); big=b.filter(ImageFilter.MaxFilter(23)).filter(ImageFilter.GaussianBlur(1.2))
o=Image.new("RGBA",b.size,(253,246,230,0)); o.putalpha(big); t=Image.new("RGBA",b.size,(0,0,0,0)); t.paste(col,(pad,pad),m); o=Image.alpha_composite(o,t)
o=o.resize((1000,int(o.height*1000/o.width)),Image.LANCZOS); o.save("/home/claude/lab/et-quadrato/assets/img/colosseo.png"); print(o.size)
bg=Image.new("RGB",o.size,"#7ab"); bg.paste(o,(0,0),o); bg.save("/tmp/rit.jpg")
