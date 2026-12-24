"""foto.py : scrive nelle schede del weekend le due scelte prese dal reel di prova: la foto del luogo (foto.json, una per reel) e i due eventi del video
(terzo.json: il terzo evento resta solo in didascalia). Va rilanciato se scelti.py riscrive le schede."""
import json,os
Q=os.path.dirname(os.path.abspath(__file__)); F=json.load(open(f"{Q}/foto.json",encoding="utf8")); T=json.load(open(f"{Q}/terzo.json",encoding="utf8")); n=m=0
for f in sorted(os.listdir(f"{Q}/../schede")):
    k=f[:-5]; p=f"{Q}/../schede/{f}"
    if not k.startswith("20"): continue
    S=json.load(open(p,encoding="utf8")); E=S["eventi"]
    for e in E: [e.pop(x,None) for x in("foto","foto_x","foto_y","foto_z","solo_didascalia")]
    if k in T: E[T[k]]["solo_didascalia"]=True; m+=1; next(e for e in E if not e.get("solo_didascalia")).pop("prima",None)
    if k in F: v=F[k]; e=E[v[0]]; assert not e.get("solo_didascalia"),k; e["foto"],e["foto_x"],e["foto_y"]=v[1:4]; e.update(dict(foto_z=v[4]) if len(v)>4 else {}); n+=1
    open(p,"w",encoding="utf8").write(json.dumps(S,ensure_ascii=False,indent=1))
print(n,"schede con la foto,",m,"con il terzo evento solo in didascalia")
