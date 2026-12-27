import json,datetime,sys,subprocess,os
os.chdir('/home/claude/uscite'); U=json.load(open('uscite.json')); raw=open('programmazioni.json',encoding='utf8').read(); d=json.loads(raw); q=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=1))).strftime('%Y-%m-%dT%H:%M+01:00')
for i in sys.argv[1:]:
    r=[u for u in U if u['id']==i and u['data']>='2026-12-28' and u['formato']=='reel'][0]; d[f"{i}|{r['data']}|{r['account']}"]={'stato':'programmato','quando':q,'nota':"versione con l'inizio forte (primi 5 secondi), formato nuovo; quella di prima spostata in bozze"}
open('programmazioni.json','w',encoding='utf8').write(json.dumps(d,ensure_ascii=False,indent=1)+('\n' if raw.endswith('\n') else ''))
subprocess.run(['git','add','--sparse','programmazioni.json'],check=True); subprocess.run(['git','commit','-q','-m',f'Programmati con inizio forte: {len(sys.argv)-1}'],check=True); print(subprocess.run('git pull -q --rebase && git -c push.negotiate=true push -q origin uscite && git log -1 --format=%h',shell=True,capture_output=True,text=True))
