#!/bin/bash
# copione.sh <nome>: riallinea la voce al copione esatto voci/<nome>.txt e riscrive voci/<nome>.w.json con i nomi giusti (poi righe.py). Stampa le frasi numerate.
cd /home/claude/lab; python3 tools/align.py "$1" >/dev/null 2>&1; python3 - "$1" <<'P'
import json,re,sys
n=sys.argv[1]; A=json.load(open(f"voci/{n}.json")); json.dump([[a["w"],a["s"],a["e"]] for a in A],open(f"voci/{n}.w.json","w"),ensure_ascii=False); F=[];c=[]
for a in A:
    c.append(a)
    if re.search(r"[.?!:]»?$",a["w"]): F.append(c); c=[]
if c: F.append(c)
for i,f in enumerate(F): print(i,"%.2f-%.2f"%(f[0]["s"],f[-1]["e"])," ".join(x["w"] for x in f)[:90])
P
