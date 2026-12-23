"""rinomina_sfx.py <cartella>…: nei mix.json delle altre chat alcuni effetti hanno il nome corto (toc-01.wav): qui diventano esperimento-toc-01.mp3, come nel magazzino."""
import json,sys,os,subprocess
G="/home/claude/da-vicino-materiali"; T={os.path.basename(x) for x in subprocess.run(["git","-C",G,"ls-tree","-r","--name-only","HEAD","effetti/"],capture_output=True,text=True).stdout.split("\n")}
for d in sys.argv[1:]:
    f=f"/home/claude/lab/{d}/mix.json"; m=json.load(open(f))
    for s in m["sfx"]:
        a="esperimento-"+s["f"].replace(".wav",".mp3")
        if s["f"] not in T and not os.path.exists(f"/home/claude/lab/kit/sfx/{s['f']}") and a in T: print(s["f"],"→",a); s["f"]=a
    json.dump(m,open(f,"w"),ensure_ascii=False)
