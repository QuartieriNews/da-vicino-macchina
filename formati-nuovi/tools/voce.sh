#!/bin/bash
# voce.sh <file del magazzino, es. perche-prati-05.mp3> <nome> [puntata di Perché…?, es. prati-05] : porta la voce in lab/voci/<nome>.wav e stampa le frasi numerate per righe.py
# I quiz dell'officina sono a frasi (es. il-quizzone-prati-5-*.mp3): tra virgolette, vengono unite in ordine con 0,5 s di pausa.
set -e; M=/home/claude/da-vicino-materiali; L=/home/claude/lab; cd $M
git config core.sparseCheckout >/dev/null && git sparse-checkout add --skip-checks "voci/$1" 2>/dev/null || git checkout -q HEAD -- "voci/$1"
F=($(ls voci/$1 | sort -V)); if [ ${#F[@]} = 1 ]; then ffmpeg -v error -y -i ${F[0]} -ac 1 -ar 48000 $L/voci/$2.wav
else I=();C=""; for i in "${!F[@]}"; do I+=(-i ${F[$i]}); C+="[$i:a]aresample=48000,aformat=channel_layouts=mono,apad=pad_dur=0.5[a$i];"; done; for i in "${!F[@]}"; do C+="[a$i]"; done; ffmpeg -v error -y "${I[@]}" -filter_complex "${C}concat=n=${#F[@]}:v=0:a=1[o]" -map "[o]" $L/voci/$2.wav; fi
cd $L; if [ -n "$3" ]; then python3 tools/frasi.py $3 $2; else python3 tools/trascrivi.py $2 >/dev/null; python3 - "$2" <<'P'
import json,sys,re
W=json.load(open(f"voci/{sys.argv[1]}.w.json")); F=[];c=[]
for w in W:
    c.append(w)
    if re.search(r"[.?!:]»?$",w[0]): F.append(c); c=[]
if c: F.append(c)
for i,f in enumerate(F): print(i,"%.2f-%.2f"%(f[0][1],f[-1][2])," ".join(w[0] for w in f))
print("Whisper sbaglia i nomi: correggerli in voci/<nome>.w.json prima di righe.py")
P
fi
