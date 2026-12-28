cd /home/claude/lab
PAUSE="1:0.35,2:0.60,3:0.95,4:0.45,5:1.75,6:0.32,7:0.75,8:0.65,9:0.60,10:0.80,11:0.65,12:0.85" CODA=2.6 python3 tools/nuovo.py ts-demauro ts-demauro "TRIESTE-SALARIO" triestesalariodavicino "Tullio De Mauro" vip-archi-curioso-01.mp3 crea_carta
node tools/eventi.mjs ts-demauro; python3 nuovi/ts-demauro-suoni.py; python3 tools/materiali.py ts-demauro 2>/dev/null; python3 tools/mix.py ts-demauro
