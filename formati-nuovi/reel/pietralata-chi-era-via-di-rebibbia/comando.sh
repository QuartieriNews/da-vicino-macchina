cd /home/claude/lab
PAUSE="1:0.25,2:0.35,3:0.60,4:0.80,5:0.45,6:0.75,7:0.90,8:0.55,9:3.40,10:0.12,11:2.25" CODA=2.6 python3 tools/nuovo.py pt-rebibbia pt-rebibbia "PIETRALATA" pietralatadavicino "Chi era? Via di Rebibbia" chi-era-rinascimento-seicento-02.mp3 crea_carta
node tools/eventi.mjs pt-rebibbia; python3 nuovi/pt-rebibbia-suoni.py; python3 tools/materiali.py pt-rebibbia 2>/dev/null; python3 tools/mix.py pt-rebibbia
