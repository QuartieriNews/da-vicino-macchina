"""frasi.py <puntata> <nome> : dalle parole con i tempi della puntata scrive voci/<nome>.w.json e stampa le frasi con inizio e fine"""
import json,sys,re
P=json.load(open(f"/home/claude/da-vicino-macchina/perche/puntate/{sys.argv[1]}/parole.json"))["parole"]
json.dump([[w["w"],w["s"],w["e"]] for w in P],open(f"/home/claude/lab/voci/{sys.argv[2]}.w.json","w"),ensure_ascii=False)
F=[];c=[]
for w in P:
    c.append(w)
    if re.search(r"[.?!:]»?$",w["w"]): F.append(c); c=[]
if c: F.append(c)
print("##",sys.argv[1])
for i,f in enumerate(F): print(i,"%.2f-%.2f"%(f[0]["s"],f[-1]["e"])," ".join(w["w"] for w in f))
