"""materiali.py <cartella reel>…: scarica dal magazzino (sparse) musiche ed effetti citati in mix.json che qui mancano."""
import sys,json,os,subprocess
G="/home/claude/da-vicino-materiali"; T=subprocess.run(["git","-C",G,"ls-tree","-r","--name-only","HEAD","effetti/","musica/"],capture_output=True,text=True).stdout.split("\n"); add=[]
for d in sys.argv[1:]:
    m=json.load(open(f"/home/claude/lab/{d}/mix.json"))
    for f in {x["f"] for x in m["sfx"]+m["musica"]}:
        if os.path.exists(f"/home/claude/lab/{d}/sfx/{f}") or os.path.exists(f"/home/claude/lab/kit/sfx/{f}") or any(os.path.exists(f"{G}/{c}/{f}") for c in("effetti","musica")): continue
        p=[x for x in T if os.path.basename(x)==f]
        print(("prendo " if p else "NON TROVATO ")+f); add+=["/"+x for x in p[:1]]
if add: subprocess.run(["git","-C",G,"sparse-checkout","add","--skip-checks",*add],check=True)
