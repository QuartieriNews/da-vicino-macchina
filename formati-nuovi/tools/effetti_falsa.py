"""effetti_falsa.py <cartella> t1 t2 t3 tQ tQt V1 V2 V3 falsa(0-2) tCi tSc tNu DUR [extra: 'suono tempo dB' ...]: suoni di «Una e' falsa» sui manifesti (kit quizzone.js, QUIZ.falsa). Tempi in secondi."""
import sys,subprocess
d=sys.argv[1]; t1,t2,t3,Q,QT,V1,V2,V3=map(float,sys.argv[2:10]); f=int(sys.argv[10]); CI,SC,NU,DUR=map(float,sys.argv[11:15]); pa=(V1-.55-QT)/4; V=[V1,V2,V3]
S=["carta 0.05 -12","blob1 0.3 -12","blob2 1.05 -12"]
for i,t in enumerate((t1,t2,t3)): S+=[f"vento {t-.95:.2f} -10",f"strappo{i+1} {t-.45:.2f} -5",f"tonfo {t-.1:.2f} -11"]
S+=[f"vento {Q-.42:.2f} -10",f"tonfo {Q:.2f},{Q+.1:.2f},{Q+.2:.2f} -10","tic "+",".join(f"{QT+k*pa:.2f}" for k in range(4))+" -6",f"battito {QT+2*pa:.2f},{QT+3*pa:.2f} -8",f"riser {V1-1.2:.2f} -14"]
for i,v in enumerate(V):
    S+=[f"strappo{(i+1)%4+1} {v-.1:.2f} -6"]
    S+=[f"botto {v+.25:.2f} -8",f"spray {v+.1:.2f} -14",f"nota4 {v+.3:.2f} -10"] if i==f else [f"nota{2+i%2} {v+.3:.2f} -10"]
S+=[f"vento {V[f]+.45:.2f} -12",f"botto {CI:.2f} -12",f"blob3 {SC:.2f} -11",f"blob2 {NU:.2f},{NU+.15:.2f},{NU+.3:.2f} -11",f"carta {DUR-1.2:.2f} -6",f"tonfo {DUR-.5:.2f} -11"]+sys.argv[15:]
S=[s for s in S if float(s.split()[1].split(',')[0].split(':')[0])>=0]
subprocess.run([sys.executable,"/home/claude/lab/tools/effetti.py",d],input="\n".join(S),text=True,check=True)
