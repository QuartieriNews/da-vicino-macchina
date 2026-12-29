"""effetti_quiz.py <cartella> TT0 TT1 O1 O2 O3 CO R RAD CTA DUR [extra: 'suono tempo dB' ...]: suoni del Quizzone sui manifesti (kit quizzone.js). Tempi in secondi, uguali a quelli passati a QUIZ.quizzone; stampa le righe e le passa a effetti.py"""
import os,sys,subprocess
d=sys.argv[1]; T0,T1,O1,O2,O3,CO,R,RAD,CTA,DUR=map(float,sys.argv[2:12]); CF=float(os.environ.get('CF') or R-.1); pa=(CF-CO)/5   # CF = fine del conto, quando dopo c'e' l'invito a voce (29/12)
S=["carta 0.05 -12",f"vento {T0-.5:.2f} -9",f"strappo1 {T0:.2f} -5",f"botto {T0+.3:.2f} -12",f"nota2 {T0+.55:.2f} -12",f"vento {T1-.5:.2f} -10",f"strappo2 {T1:.2f} -5",f"tonfo {T1+.35:.2f} -10",
 f"vento {O1-.55:.2f} -10",f"tonfo {O1-.05:.2f} -8",f"tonfo {O2-.05:.2f} -8",f"tonfo {O3-.05:.2f} -8",f"blob1 {O1+.15:.2f},{O2+.15:.2f},{O3+.15:.2f} -14",
 "tic "+",".join(f"{CO+k*pa:.2f}" for k in range(5))+" -6",f"battito {CO+3*pa:.2f},{CO+4*pa:.2f} -8",f"riser {R-1.2:.2f} -13",f"strappo3 {R+.1:.2f} -6",f"strappo4 {R+.38:.2f} -5",f"botto {R+.45:.2f} -8",f"nota3 {R+.5:.2f} -9",f"nota4 {R+.68:.2f} -8",f"spray {R+.5:.2f} -13",
 f"vento {R+.95:.2f} -11",f"vento {RAD-.55:.2f} -11",f"carta {RAD-.32:.2f} -6",f"botto {RAD+.05:.2f} -10",f"nota1 {RAD+.25:.2f} -10",f"blob2 {CTA:.2f},{CTA+.18:.2f},{CTA+.36:.2f} -11",f"carta {DUR-1.25:.2f} -6",f"tonfo {DUR-.65:.2f} -11"]+sys.argv[12:]
S=[s for s in S if float(s.split()[1].split(',')[0].split(':')[0])>=0]
subprocess.run([sys.executable,"/home/claude/lab/tools/effetti.py",d],input="\n".join(S),text=True,check=True)
