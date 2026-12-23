"""converti_viaggio.py <cartella vecchia> <cartella nuova> ['{"strada":930,"z0":.95,"cols":[...],"reperti":[...],"rinvia":["s"],"stanze":{"1":{"c1":"..","c2":"..","z":.9}}}']
Un Teatrino a scene (scena(t) con i passaggi a iride) diventa un viaggio «Sotto» (kit/viaggio.js): stesse scene disegnate, stessa voce, stessi tempi. La prima e l'ultima scena stanno in strada."""
import sys,re,json,shutil,os
v,n=sys.argv[1:3]; o=json.loads(sys.argv[3]) if len(sys.argv)>3 else {}; B="/home/claude/lab/"; os.makedirs(B+n,exist_ok=True); shutil.copy(f"{B}{v}/mix.json",f"{B}{n}/mix.json")
s=open(f"{B}{v}/scena.js",encoding="utf8").read(); a=s.index("function scena(t){"); b=s.index("function prepara(",a) if "function prepara(" in s[a:] else None
if b is None: b=s.index("C.avvia(",a)
corpo=s[a+len("function scena(t){"):b].rstrip(); assert corpo.endswith("}"); corpo=corpo[:-1]
k=corpo.index("var su="); testa,coda=corpo[:k],corpo[k:]
def fine(x,i):
    d=0; q=None
    while i<len(x):
        c=x[i]
        if q:
            if c=="\\": i+=1
            elif c==q: q=None
        elif c in "'\"": q=c
        elif c in "({[": d+=1
        elif c in ")}]":
            d-=1
            if d==0: return i
        i+=1
    raise SystemExit("parentesi")
# istruzioni «if(t...)» di primo livello
pre="";st=[];i=0
while i<len(testa):
    m=re.compile(r"\s*(//[^\n]*\n)?\s*if\(t").match(testa,i)
    if m:
        p=testa.index("(",m.end()-3); q=fine(testa,p); cond=testa[p+1:q]; j=q+1
        if testa[j]=="{": e=fine(testa,j)+1
        else:
            d=0;e=j;qq=None
            while True:
                c=testa[e]
                if qq:
                    if c=="\\": e+=1
                    elif c==qq: qq=None
                elif c in "'\"": qq=c
                elif c in "({[": d+=1
                elif c in ")}]": d-=1
                elif c==";" and d==0: e+=1; break
                e+=1
                if e>=len(testa): break
        st.append((cond,testa[j:e])); i=e
    else:
        e=testa.find("\n",i); e=len(testa) if e<0 else e+1
        # riga di preparazione: puo' contenere piu' istruzioni prima di un if
        riga=testa[i:e]; w=re.search(r";\s*if\(t",riga)
        if w: e=i+w.start()+1; riga=testa[i:e]
        pre+=riga; i=e
pre=re.sub(r"g\.fillStyle='[^']*';g\.fillRect\(0,0,1080,1920\);","",pre)
T=[]
for c,_ in st:
    m=re.search(r"t>=?([^&]+?)(?:&&|$)",c); T.append(m[1] if m else None)
print(len(st),"scene:",[c for c,_ in st]); print("preparazione:",pre.strip()[:600])
salta=o.get("salta",[]); N=len(st); q=[]
for i in range(N):
    z=o.get("stanze",{}).get(str(i),{}); su=z.get("su",1 if i in(0,N-1) else 0); extra="".join(f",{k}:{json.dumps(x)}" for k,x in z.items() if k!="su"); t="0" if i==0 else f"TAP[{i}]"
    if su and "z" not in z and "z0" in o: extra+=f",z:{o['z0']}"
    q.append(f"{{T:{t}{',su:1' if su else ''}{extra},f:function(t){{quadro({i},t)}}}}")
nuovo="function quadro(QI,t){"+pre+"\n"+"\n".join(f" if(QI==={i}){{{x[1]}}}" for i,x in enumerate(st))+"}\n"
nuovo+="var TAP=(function(t){"+pre+"return["+",".join("0" if not x else f"({x})+.3" for x in T)+"]})(0);\n"
glob={k:o[k] for k in("strada","cols","reperti","bordo","marciapiede","seme","talpa","scala") if k in o}
nuovo+="var VG=VIAGGIO.fai(Object.assign({DUR:DUR,tappe:["+",\n ".join(q)+"]},"+json.dumps(glob,ensure_ascii=False)+"));\n"
ri=o.get("rinvia",[])
nuovo+="function scena(t){"+("window.CODA=[];VG(t);g=C.K.g;var cc=window.CODA;window.CODA=null;cc.forEach(function(q){q[0].apply(null,q[1])});" if ri else "VG(t);g=C.K.g;")+pre+coda+"}\n"
if ri: nuovo+="window.CODA=null;\n"
s=s[:a]+nuovo+s[b:]
og=[f for f in ri if "." in f]; ri=[f for f in ri if "." not in f]
if og: s=s.replace("window.CODA=null;\n","window.CODA=null;["+",".join(f"[{f.rsplit('.',1)[0]},'{f.rsplit('.',1)[1]}']" for f in og)+"].forEach(function(q){var f=q[0][q[1]];q[0][q[1]]=function(){if(window.CODA)window.CODA.push([f,arguments]);else return f.apply(null,arguments)}});\n",1)
for f in ri:   # scritte disegnate dentro le scene: si rimandano a dopo, cosi' stanno sopra la stanza e non dentro
    assert f"function {f}(" in s,f; s=s.replace(f"function {f}(",f"function {f}(){{if(window.CODA)window.CODA.push([{f}_,arguments]);else {f}_.apply(null,arguments)}}\nfunction {f}_(",1)
# i passaggi a iride non servono piu'; gli zoom di uscita si fermano
s=re.sub(r"function iride\(cx,cy,r,f\)\{","function iride(cx,cy,r,f){f();return;",s,count=1); s=re.sub(r"function zo\(cx,cy,z,f(,\w+)?\)\{",lambda m:f"function zo(cx,cy,z,f{m[1] or ''}){{z=Math.min(z,{o.get('zmax',1.45)});",s,1)
s=re.sub(r"function cam\(x,y,z,f\)\{",f"function cam(x,y,z,f){{z=Math.min(z,{o.get('zmax',1.45)});",s,1)
if "SOTTO.terra(" not in s and "S.terra(" not in s: s=re.sub(r"function prepara\(\)\{",lambda m:m[0]+"SOTTO.terra(5);",s,count=1); assert "SOTTO.terra(" in s
open(f"{B}{n}/scena.js","w",encoding="utf8").write(s)
