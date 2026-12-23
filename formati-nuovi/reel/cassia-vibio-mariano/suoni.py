"""Effetti del reel «Tomba di Nerone»: nomi brevi di effetti.py + file interi del magazzino."""
import json,subprocess
E1="""scricchio .15,.95,1.55,2.2 -14 1.2
blob3 1.42 -10
vento 2.45 -9
blob4 2.98 -7
carta 5.85,5.97,6.09,6.21 -9 1.1
blocco 6.72 -14
tonfo 6.78 -10 1.2
vento 7.3 -9 .8
nota1 7.56 -9
nota2 7.66 -9
nota3 7.76 -9
nota4 7.88 -8
vento 8.45 -8 .9
scricchio 8.74 -8
vento 8.78 -5 1.3
tonfo 8.98 -9
strappo1 9.42 -8
scricchio 11.6 -9 .8
tonfo 12.05 -8
blob1 12.1 -10
blob2 15.0 -9
nota2 15.1 -13
blob3 16.7 -10
germoglio2,germoglio 17.2 -14
strappo2 18.12 -8
vento 20.4 -7 .6
tic 20.55:21.85:.09 -17 .8
botto 21.98 -7
riser 22.3 -16
blocco 23.76 -14
battito 24.0 -9
vento 25.1 -8 .8
tonfo 26.44 -7 1.1
strappo3 27.14 -9
vento 28.05 -9 .7
germoglio1 29.35 -13
germoglio2 29.5 -13
germoglio3 29.65 -13
germoglio4 29.8 -13
germoglio5 29.95 -13
germoglio6 30.1 -13
germoglio7 30.25 -13
germoglio8 30.4 -13
botto 28.45,29.95,31.3 -17 1.5
nota4 31.15 -9
strappo4 31.92 -8
vento 32.3 -8 .6
tic 32.45:33.75:.1 -18 1.1
riser 33.4 -8
tonfo 34.98 -3
vento 35.95 -8 1.2
blob1 36.66 -6
nota3 36.7 -10
scricchio 36.95 -12
spray 36.75,37.3 -12 .8
tuffo 38.0 -6 1.3
blob2 38.35 -9
strappo1 38.78 -8
botto 39.3 -7 .7
botto 39.84 -8 .8
blob3 40.12 -10
blob4 40.25 -10
strappo2 41.02 -8
blocco 41.4 -14
carta 42.85 -8
blob1 42.95 -8
nota1 43.0 -10
nota3 43.12 -10
nota4 43.24 -9
carta 43.75,43.95,44.35 -10""".replace("germoglio2,germoglio 17.2 -14","germoglio3 17.2,17.35,17.5 -14")
subprocess.run(["python3","tools/effetti.py","vibio"],input=E1,text=True,check=True,cwd="/home/claude/lab")
f="/home/claude/lab/vibio/mix.json"; m=json.load(open(f))
m["sfx"]+=[dict(f="chi-era-pallone-che-si-schianta-01.mp3",t=34.90,g=-4,dur=1.9,fout=.4),
 dict(f="chi-era-vento-tra-le-rovine-04.mp3",t=18.3,g=-10,dur=3.4,fin=.3,fout=.8),
 dict(f="chi-era-rullo-di-tamburo-01.mp3",t=25.2,g=-13,dur=1.35,fin=.1,fout=.15),
 dict(f="quiz-fanfara-stacco-01.mp3",t=26.45,g=-12),
 dict(f="chi-era-applausi-all-opera-01.mp3",t=27.6,g=-15,dur=4.2,fin=.4,fout=.8),
 dict(f="chi-era-vento-tra-le-rovine-01.mp3",t=32.0,g=-15,dur=3.0,fin=.4,fout=.3)]
json.dump(m,open(f,"w")); print(len(m["sfx"]))
