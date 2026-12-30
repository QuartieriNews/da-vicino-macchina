"""prepara_pubblica.py [fino-al AAAA-MM-GG]: dentro il ramo uscite. Elenca i reel nuovi del pacco non ancora su Meta e prepara in /home/claude/pubblica/sc/<MM-GG_HHMM_account>/ i pezzi da 3,5 MB, cap.json e motore.js"""
import json,subprocess,os,glob,re,sys,shutil,datetime
u=json.load(open('uscite.json')); p=json.load(open('programmazioni.json')); FINO=sys.argv[1] if len(sys.argv)>1 else '2027-01-10'; OGGI=datetime.date.today().isoformat(); ADESSO=(datetime.datetime.now()+datetime.timedelta(minutes=40)).strftime('%H:%M'); RIFAI={a[6:] for a in sys.argv[2:] if a.startswith('rifai=')}; FUORI=set(sys.argv[2:])   # rifai=<id>: versione nuova di un reel già su Meta
fatto=lambda r:'formato nuovo' in p.get(f"{r['id']}|{r['data']}|{r['account']}",{}).get('nota','')
R=[r for r in sorted(u,key=lambda r:(r['data'],r['ora'])) if OGGI+' '+ADESSO<r['data']+' '+r['ora'] and r['data']<=FINO and (r.get('variante')or'').startswith('nuovo') and r['formato']=='reel' and (r['id'] in RIFAI if RIFAI else not fatto(r)) and r['id'] not in FUORI]
if R: subprocess.run(['git','sparse-checkout','add','--skip-checks']+['/'+r['file'] for r in R],check=True)
PAG={'cinecitta':'Cinecittà','torre-angela':'Angela','trieste-salario':'Salario'}   # come lo legge compositore.js: l'ultima parola del nome della pagina
O='/home/claude/pubblica/sc'; shutil.rmtree(O,ignore_errors=True); os.makedirs(O); Q=os.path.dirname(os.path.abspath(__file__))
for r in R:
    k=f"{r['data'][5:]}_{r['ora'].replace(':','')}_{r['account']}"; d=f"{O}/{k}"; os.makedirs(d)
    subprocess.run(['split','-b','3500000','-d','-a','2',r['file'],d+'/part_'],check=True); P=sorted(glob.glob(d+'/part_*')); a,m,g=r['data'].split('-'); h,mi=map(int,r['ora'].split(':'))
    json.dump({'c':r['didascalia'],'pag':PAG.get(r['account'],r['account'].capitalize()),'d':f'{g}/{m}/{a}','dl':f"{int(g)} {'December' if m=='12' else 'January'} {a}",'h':h,'m':mi,'n':len(P),'peso':sum(map(os.path.getsize,P))},open(d+'/cap.json','w'),ensure_ascii=False); shutil.copy(Q+'/motore.js',d)
    w=[x for x in ['Disegni: Quartieri News','Scrivilo nei commenti'] if x not in r['didascalia']]+(['QN!'] if re.search(r'\bQN\b',r['didascalia']) else [])
    print(k,r['id'],len(P),r['asset_id'],w)
