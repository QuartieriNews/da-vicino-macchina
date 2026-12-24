"""voci.py: scaletta di «Paparazzi» dalla voce tagliata (voci/papa e voci/papa2), mix.json e assets/tempi.js"""
import json
V="/home/claude/lab/voci"; R="/home/claude/lab/r10"; A=json.load(open(f"{V}/papa/righe.json")); B=json.load(open(f"{V}/papa2/righe.json"))
S=[("apri","papa",0,.20),("lingue","papa",1,.26),("scelta","papa",2,.50),("anno","papa",3,.24),("divi","papa",4,.34),("libro","papa",5,.26),("inglese","papa",6,.30),("papz","papa",7,.52),("film","papa",8,.42),("chi","papa2",0,1.42),("casa","papa",10,.40),("nome","papa",11,.62),("opere","papa2",1,.46),("dillo","papa2",2,.22),("roba","papa2",3,.46),("manda","papa2",4,.62)]
T={};du={};pa={};t=.10
for n,f,i,g in S: r=(A if f=="papa" else B)[i]; T[n]=round(t,3); du[n]=r["dur"]; pa[n]=r["parole"]; t+=r["dur"]+g
T["dur"]=round(round(t*30)/30,4); W=lambda n,i:T[n]+pa[n][i][1]
for n in pa: print(n,T[n],[(i,w[0],round(T[n]+w[1],2)) for i,w in enumerate(pa[n])])
T["cut"]=dict(ing=W("lingue",4)-.08,rus=W("lingue",6)-.08,gia=W("lingue",8)-.08,scelta=T["scelta"]-.12,monte=W("scelta",8)-.05,anno=T["anno"]-.16,divi=T["divi"]-.12,nonome=W("divi",9)-.06,libro=T["libro"]-.10,caso=W("libro",5)-.05,inglese=T["inglese"]-.12,cat=W("inglese",9)-.10,papz=T["papz"]-.14,nomep=W("papz",2)-.06,film=T["film"]-.14,giro=W("film",6)-.06,chi=T["chi"]-.16,casa=T["casa"]-.14,via=W("casa",2)-.10,num=W("casa",4)-.06,nome=T["nome"]-.06,opere=T["opere"]-.16,strega=W("opere",11)-.10,dillo=T["dillo"]-.12,roba=T["roba"]-.10,manda=T["manda"]-.12)
C={k:round(v,3) for k,v in T["cut"].items()}; C["s1"]=round(T["chi"]+du["chi"]+.10,3); C["s2"]=round(C["s1"]+.42,3); C["s3"]=round(C["s1"]+.84,3); T["cut"]=C
X=lambda f,t,g,**k:dict(f=f,t=round(max(0,t),3),g=g,**k)
fx=[X("scatto.wav",.0,-1),X("scatto.wav",.36,-9,rate=1.12),X("scatto.wav",C["ing"],-4),X("scatto.wav",C["rus"],-4,rate=.95),X("scatto.wav",C["gia"],-4,rate=1.05),X("vento.wav",C["scelta"]-.1,-9,dur=.8,rate=.8),X("penna1.wav",C["monte"],-6,dur=.8),X("sbam.wav",C["monte"]+.02,-9),
 X("avanza.wav",C["anno"]-.32,-2),X("avanza.wav",C["anno"]-.05,-5,rate=1.2),X("scatto.wav",C["divi"],-3),X("scatto.wav",C["divi"]+.75,-5,rate=1.1),X("scatto.wav",C["divi"]+1.25,-6,rate=.92),X("scotch.wav",C["nonome"]-.02,-5),X("penna0.wav",C["nonome"]+.5,-8,dur=.6),
 X("pagine.wav",C["libro"]+.05,-3),X("manata.wav",C["caso"]+.05,-6),X("carta.wav",C["inglese"],-7),X("scatto.wav",C["cat"],-8),X("vento.wav",C["papz"],-12,dur=.6),X("sfrega.wav",C["nomep"],-5,dur=.6),X("sbam.wav",C["nomep"]+.02,-6),X("carica.wav",C["film"]-.75,-19,dur=.75),
 X("scatto.wav",C["film"],-1),X("pellicola.wav",C["film"]+.1,-13,dur=1.7,fout=.3),X("strappo0.wav",C["giro"],-6),X("carta.wav",C["giro"]+.38,-7),X("carta.wav",C["giro"]+.62,-7,rate=1.1),X("carta.wav",C["giro"]+.86,-7,rate=.95),
 X("scatto.wav",C["chi"],-5),X("penna2.wav",C["chi"]+.25,-7,dur=.7),X("scatto.wav",C["s1"],-3),X("scatto.wav",C["s2"],-4,rate=1.06),X("scatto.wav",C["s3"],-4,rate=.96),X("scatto.wav",C["via"],-4,rate=.95),X("tic.wav",C["num"],-6),X("carica.wav",C["nome"]-.62,-17,dur=.6),
 X("scatto.wav",C["nome"],0),X("scatto.wav",C["nome"]+.52,-4,rate=1.05),X("sbam.wav",C["nome"]+.03,-5),X("chi-era-applausi-all-opera-01.mp3",C["nome"]+.1,-13,dur=2.2,fout=1.3),X("scatto.wav",C["opere"],-6),X("tic.wav",W("opere",5)-.05,-6),X("tic.wav",W("opere",8)-.05,-6,rate=1.1),X("carta.wav",C["strega"],-6),X("penna0.wav",W("opere",13)-.1,-7,dur=.9),
 X("scatto.wav",C["dillo"],-4),X("scatto.wav",C["dillo"]+1.5,-7,rate=1.1),X("vento.wav",C["roba"]-.25,-8,dur=.6),X("sbam.wav",C["roba"]+.02,-3),X("scatto.wav",C["roba"]+.05,-5),X("adesivo.wav",C["manda"]+.05,-3),X("vento.wav",T["dur"]-.35,-12,dur=.34)]
M=dict(dur=T["dur"],target=-14.5,fine=.05,voce=[dict(n=f,r=i,t=T[n]) for n,f,i,g in S],musica=[dict(f="vip-pop-cool-01.mp3",t=0,g=0,da=0.0,fin=.02,fout=.2)],sfx=fx)
json.dump(M,open(f"{R}/mix.json","w"),ensure_ascii=False,indent=1); T["du"]=du; T["pa"]=pa; open(f"{R}/assets/tempi.js","w").write("window.TT="+json.dumps(T,ensure_ascii=False)+";")
P=[[w[0],round(T[n]+w[1],3),round(T[n]+w[2],3)] for n,_,_,_ in S for w in pa[n]]; open(f"{R}/assets/parole.js","w").write("window.PAROLE="+json.dumps(P,ensure_ascii=False)+";"); print(T["dur"],C)
