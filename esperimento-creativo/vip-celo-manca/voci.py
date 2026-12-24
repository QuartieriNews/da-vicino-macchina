"""voci.py: scaletta di «Celo, manca» dalla voce tagliata (voci/figu), mix.json e assets/tempi.js"""
import json
V="/home/claude/lab/voci"; R="/home/claude/lab/r9"; RI=json.load(open(f"{V}/figu/righe.json"))
N=["apri","celo1","celo2","manca","retro","ruolo","esordio","treno","trofei","squadra","casa","chi","eccolo","abitato","targa","album"]; du={n:r["dur"] for n,r in zip(N,RI)}; pa={n:r["parole"] for n,r in zip(N,RI)}
T={}; t=.14
def m(n,g):
    global t
    T[n]=round(t,3); t+=du[n]+g
m("apri",.42); m("celo1",.34); m("celo2",.30); m("manca",.20); m("retro",.20); m("ruolo",.30); m("esordio",.26); m("treno",.42); m("trofei",.40); m("squadra",.36); m("casa",.40); m("chi",.92); m("eccolo",.34); m("abitato",.26); m("targa",.52); m("album",.50); T["dur"]=round(round((t+.30)*30)/30,4)
W=lambda n,i:T[n]+pa[n][i][1]; T["rip"]=round(W("apri",1)+.12,3); T["nome"]=round(W("eccolo",1)-.05,3); T["bimbo"]=round(W("treno",10)-.1,3)
T["cade"]=round(T["dur"]-.62,3); T["slot"]=round(T["abitato"]+.52,3); T["targa0"]=round(T["targa"]-.12,3); T["fuori"]=round(T["album"]-.30,3)
X=lambda f,t,g,**k:dict(f=f,t=round(t,3),g=g,**k)
fx=[X("carta.wav",.10,-16),X("strappo0.wav",T["rip"]-.05,0),X("strappo2.wav",T["rip"]+.12,-5,rate=1.15),X("vento.wav",T["rip"]+.42,-13,dur=.5),X("tic.wav",T["celo1"]-.1,-8),X("vento.wav",T["celo1"]+du["celo1"]+.02,-11,dur=.35,rate=1.3),X("carta.wav",T["celo1"]+du["celo1"]+.22,-9),X("tic.wav",T["celo2"]-.1,-8,rate=1.1),X("vento.wav",T["celo2"]+du["celo2"]+.02,-11,dur=.35,rate=1.3),X("carta.wav",T["celo2"]+du["celo2"]+.22,-9),
 X("manata.wav",T["manca"]-.03,-2),X("luccichio.wav",T["manca"]+.05,-8),X("vento.wav",T["retro"]-.1,-13,dur=.5),X("treno.wav",T["treno"]-.35,-6,dur=4.5,fout=.5),X("tonfo.wav",W("treno",10)-.02,-9,rate=1.3),
 X("adesivo.wav",W("trofei",2)+.10,-2),X("luccichio.wav",W("trofei",6)-.05,-9),X("pellicola.wav",W("squadra",4)-.1,-9,dur=3.5,fout=.4),X("adesivo.wav",W("casa",3)-.05,-2),X("adesivo.wav",W("casa",5)+.12,-3,rate=1.2),
 X("rullo.wav",T["chi"]+du["chi"]-.02,-6,dur=1.55,fout=.12),X("vento.wav",T["eccolo"]+.02,-7,dur=.7),X("vento.wav",T["eccolo"]+.45,-8,dur=.6,rate=1.2),X("sbam.wav",T["nome"]-.04,-3),X("luccichio.wav",T["nome"]+.02,-5),X("chi-era-applausi-all-opera-01.mp3",T["nome"]+.1,-9,dur=2.6,fout=1.5),
 X("vento.wav",T["abitato"]-.12,-11,dur=.6),X("adesivo.wav",T["slot"],1),X("adesivo.wav",T["targa0"]+.30,-1,rate=.85),X("vento.wav",W("targa",10)-.1,-12,dur=1.0,rate=.7),X("vento.wav",T["fuori"],-12,dur=.6),X("adesivo.wav",W("album",7)-.1,-4,rate=1.15),X("vento.wav",T["cade"]-.05,-9,dur=.45),X("manata.wav",T["cade"]+.30,-4)]
for n,i,k in(("ruolo",1,0),("esordio",2,1),("esordio",7,2),("trofei",2,0),("trofei",5,1),("squadra",3,2),("casa",4,0),("chi",0,1)): fx.append(X(f"penna{k}.wav",W(n,i)-.02,-9,dur=.8))
for k in range(5): fx.append(X("sfrega.wav",W("targa",5+k),-19,dur=.3))
M=dict(dur=T["dur"],target=-14.5,fine=.05,voce=[dict(n="figu",r=i,t=T[n]) for i,n in enumerate(N)],musica=[dict(f="vip-funk-gioioso-01.mp3",t=0,a=T["chi"]+.1,g=0,da=2.0,fin=.02,fout=.12),dict(f="vip-funk-gioioso-01.mp3",t=T["nome"]-.05,g=0,da=20.0,fin=.02,fout=.12)],sfx=fx)
json.dump(M,open(f"{R}/mix.json","w"),ensure_ascii=False,indent=1); T["du"]=du; T["pa"]=pa; open(f"{R}/assets/tempi.js","w").write("window.TT="+json.dumps(T,ensure_ascii=False)+";"); print({k:v for k,v in T.items() if k not in("du","pa")})
