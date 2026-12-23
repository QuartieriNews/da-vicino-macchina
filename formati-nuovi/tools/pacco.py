"""pacco.py <AAAA-MM-GG> <didascalie.json> <variante> <account>... : mette nel pacco i reel approvati, con i file in /home/claude/pubblica/<GG>/<account>/<id>.mp4"""
import json,sys,shutil,os
G,CJ,VA=sys.argv[1:4]; raw=open('uscite.json',encoding='utf8').read(); d=json.loads(raw); C=json.load(open(CJ)); assert json.dumps(d,ensure_ascii=False,indent=1)==raw
def w(o):
    if isinstance(o,dict):
        if o.get('data')==G and o.get('account') in sys.argv[4:] and 'didascalia' in o and '--mezzogiorno' not in sys.argv:
            a=o['account']; f=f"/home/claude/pubblica/{G[-2:]}/{a}/{o['id']}.mp4"
            if os.path.exists(f): o['didascalia']=C[a]; o['variante']=VA; o['rifatto_2027']='2026-12-23'; shutil.copy(f,o['file']); print('ok',a,o['id'])
        for v in o.values(): w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d); open('uscite.json','w',encoding='utf8').write(json.dumps(d,ensure_ascii=False,indent=1))
