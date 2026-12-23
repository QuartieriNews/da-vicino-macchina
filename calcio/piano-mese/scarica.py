"""Comunicati ufficiali del CR Lazio (comunicatilazio.it, archivio pubblico): elenco, programmi gare e calendari di stagione.
Uso, dentro una cartella di lavoro:  python3 <qui>/scarica.py [pubblicati-dal AAAA-MM-GG, di solito due mesi prima]
Una richiesta ogni 1,2 secondi con la nostra firma; quello che c'è già non si riscarica."""
import json,subprocess,time,urllib.parse,os,re,sys
UA="DaVicinoBot/1.0 (Quartieri News; Riccardo Benvenuti; info@quartierinews.it) reel di quartiere"; DAL=sys.argv[1] if len(sys.argv)>1 else '2026-11-10'; BASE='https://comunicatilazio.it'
def curl(u,o=None):
    r=subprocess.run(['curl','-s','--max-time','120','-A',UA]+(['-o',o] if o else [])+[u],capture_output=True,text=not o); time.sleep(1.2); return r.stdout
def pagina(q):
    m=re.search(r'<script data-page="app" type="application/json">(.*?)</script>',curl(BASE+'/?'+urllib.parse.urlencode(q)),re.S); return json.loads(m[1])['props']['communications'] if m else None
def pdf(u,n):
    if not os.path.exists(n+'.pdf'): curl(BASE+urllib.parse.quote(u),n+'.pdf')
    subprocess.run(['pdftotext','-layout',n+'.pdf',n+'.txt'],capture_output=True)
for d in('prog','cu','all'): os.makedirs(d,exist_ok=True)
A=[]
for dep,sub in [(1,1),(1,3),(1,2),(2,4),(2,6),(2,5)]:   # Regionali: Dilettanti, SGS, Calcio a 5; Roma: Provinciali, SGS, Calcio a 5
    p=1
    while True:
        c=pagina(dict(season=10,department=dep,sub_department=sub,page=p))
        if not c: raise SystemExit(f'archivio non raggiungibile ({dep},{sub},{p}): riprovare più tardi')
        A+=c['data']
        if p>=c['meta']['last_page']: break
        p+=1
json.dump(A,open('comunicati.json','w'),ensure_ascii=False)
for x in A:
    s=x['summary'] or ''; b=f"{x['department']['name']}-{x['sub_department']['name']}-{x['number']}".replace(' ','_')
    if re.search(r'programma|variazion|recuper|calendar',s,re.I) and x['publication_date']>=DAL: pdf(x['document_url'],f"prog/{x['publication_date']}_{b}")
    if re.search(r'calendar',s,re.I): pdf(x['document_url'],'cu/'+b)
    for a in x.get('attachments') or []:
        if re.search(r'calendar',a.get('title') or '',re.I):
            for f in a['files']: pdf(f['url'],('all/'+b+'-'+a['title']).replace(' ','_').replace('all/','all§').replace('/','-').replace('all§','all/')[:110])
print(len(A),'comunicati in archivio;',len(os.listdir('prog'))//2,'programmi,',(len(os.listdir('cu'))+len(os.listdir('all')))//2,'calendari')
