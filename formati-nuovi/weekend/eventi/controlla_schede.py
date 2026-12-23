import json,glob,re,sys,collections; sys.path.insert(0,'/home/claude/da-vicino-macchina/formati-nuovi/weekend')
import importlib.util
sp=importlib.util.spec_from_file_location('fai','/home/claude/da-vicino-macchina/formati-nuovi/weekend/fai.py'); 
import os; os.chdir('/home/claude/da-vicino-macchina/formati-nuovi/weekend'); F=importlib.util.module_from_spec(sp); sp.loader.exec_module(F)
D='/home/claude/da-vicino-macchina/formati-nuovi/weekend/schede'; tot=[]
for f in sorted(glob.glob(D+'/202*-*.json')):
    S=json.load(open(f)); n=os.path.basename(f)[:-5]; P=[]; par=0
    ints=[e['intermezzo'] for e in S['eventi'] if e.get('intermezzo')]
    if len(ints)>len(set(ints)): P.append('intermezzo ripetuto')
    for i,e in enumerate(S['eventi']):
        v=F.norm(F.detto(e['voce'])); par+=len(v.split())+len(F.norm(F.detto(e.get('risposta',''))).split())
        for k in('ancora','luogo_detto'):
            if e.get(k) and (' '+F.norm(e[k])+' ') not in ' '+v+' ': P.append(f"{e['titolo']}: {k} «{e[k]}» non è nella voce")
        for r in e.get('righe',[]):
            if len(r)>3 and (' '+F.norm(r[3])+' ') not in ' '+v+' ': P.append(f"{e['titolo']}: riga «{r[3]}»")
        if re.search(r'\d',re.sub(r'\{[^}]*\}','',e['voce'])): P.append(e['titolo']+': numero senza pronuncia')
        if len(e['titolo'])>34: P.append(f"titolo lungo {len(e['titolo'])}: {e['titolo']}")
        if len(e.get('frase',''))>38: P.append(f"frase lunga {len(e['frase'])}: {e['frase']}")
        if e.get('prima') and i==0: P.append('prima sul primo evento')
        if len(v.split())>34: P.append(f"{e['titolo']}: {len(v.split())} parole")
    tot.append((n,len(S['eventi']),par)); 
    if P: print(n,P)
print(len(tot),'schede; parole',min(t[2] for t in tot),max(t[2] for t in tot),'eventi',sum(t[1] for t in tot)); print([t for t in tot if t[2]>85 or t[2]<40])
