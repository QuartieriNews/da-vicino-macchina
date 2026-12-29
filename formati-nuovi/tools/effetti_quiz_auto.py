"""effetti_quiz_auto.py <cartella> [extra...] : legge scena.js (tEd, tF1.., TT, tCO, tR, tRad, tCTA oppure t:[..], tQ, tQt, tV, tCi, tSc, tNu) e le parole del reel, calcola i tempi e chiama effetti_quiz.py / effetti_falsa.py, poi mix.py"""
import re,sys,json,subprocess
d=sys.argv[1]; L="/home/claude/lab"; s=open(f"{L}/{d}/scena.js").read(); w=re.search(r"PAROLE\s*=\s*(\[.*?\])\s*;?\s*(\n|$)",open(f"{L}/{d}/assets/parole.js").read(),re.S); W=json.loads(w[1]); dur=json.load(open(f"{L}/{d}/mix.json"))["dur"]
def A(x,n=0): return [q[1] for q in W if q[0].lower().startswith(x)][n]
V={"DUR":dur}
for k,q,x,n in re.findall(r"(t\w+)=A\((['\"])(.*?)\2(?:,(\d+))?\)",s): V[k]=A(x.replace("\\'","'"),int(n or 0))
for k,e in re.findall(r"\b(t[A-Z]\w*)=([\w.+*/ -]+?)(?=[,;])",s):   # tempi ricavati da altri (tE=t92-.26)
    if k not in V:
        try: V[k]=eval(e,{},V)
        except Exception: pass
def ev(e): return eval(e,{},V)
def pr(k): return re.search(r"[,{]"+k+r":(\[[^\]]*\]|[^,]+)",s[re.search(r"QUIZ\.(quizzone|falsa)\(\{",s).start():])[1]
if "QUIZ.quizzone(" in s:
    T=ev(pr("TT"));O=ev(pr("tO")); a=[*T,*O,ev(pr("tCO")),ev(pr("tR")),ev(pr("tRad")),ev(pr("tCTA")),dur]; p="effetti_quiz.py"
    if re.search(r"[,{]tCF:",s[re.search(r"QUIZ\.quizzone\(\{",s).start():]): import os; os.environ["CF"]=f"{ev(pr('tCF')):.2f}"
else:
    t=ev(pr("t")); a=[*t,ev(pr("tQ")),ev(pr("tQt")),*ev(pr("tV")),int(pr("falsa")),ev(pr("tCi")),ev(pr("tSc")),ev(pr("tNu")),dur]; p="effetti_falsa.py"
subprocess.run([sys.executable,f"{L}/tools/{p}",d,*[f"{x:.2f}" if isinstance(x,float) else str(x) for x in a],*sys.argv[2:]],check=True); subprocess.run([sys.executable,"tools/mix.py",d],cwd=L,check=True)
