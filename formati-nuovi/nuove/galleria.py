"""galleria.py : prepara /home/claude/galleria (pagina «Reel delle pagine nuove»): per ogni reel finito della campagna un video leggero, una copertina e la riga in reel.json.
Va lanciato nel laboratorio. I video interi stanno nei rami nuovo-<pagina>. index.html e' in nuove/galleria.html.
Pagina: https://claude.ai/artifact/U6tjKVqjANyuXMMu5xTnXf (slug db795799-d2d8-4afe-b163-93f5700d3a46). Per aggiornarla: galleria.py, poi publish_files (patch) con reel.json, i p/ e v/ nuovi, al massimo 60 MB per volta e 256 MB in tutto (nella stessa volta si tolgono i p/ e v/ vecchi); nuove/galleria-file.txt = file gia' caricati."""
import json,glob,os,subprocess,hashlib,csv,datetime as dt,shutil,sys
F="/home/claude/da-vicino-macchina/formati-nuovi"; V="/home/claude/rivedi"; G="/home/claude/galleria"
P={p["id"]:p["nome"] for p in json.load(open(f"{F}/ricerca/pagine.json"))["pagine"]}
RUB={"chi-era":"Chi era?","scritto-qui":"Scritto qui","il-quizzone":"Il Quizzone","vip-del-quartiere":"I VIP del quartiere","perche":"Perché…?"}
buoni={r["id"] for r in csv.DictReader(open(f"{F}/nuove/ricontrollati.csv")) if r["esito"]=="buono"}
L=[json.load(open(f)) for f in glob.glob(f"{F}/produzione/prese/*.json")]; L=[r for r in L if r.get("campagna")=="nuove" and r["stato"]=="fatto"]; L.sort(key=lambda r:r["chiusa"])
out=[]; VEC={x["id"]:x for x in json.load(open(f"{G}/reel.json",encoding="utf8"))} if os.path.exists(f"{G}/reel.json") and "tutti" not in sys.argv else {}
for r in L:
    i,q=r["id"],r["quartiere"]; m=f"{V}/{i}.mp4"
    if i in VEC and not os.path.exists(m) and os.path.exists(f"{G}/v/{VEC[i]['file']}.mp4") and VEC[i]["fatto"]==(dt.datetime.fromisoformat(r["chiusa"])+dt.timedelta(hours=1)).strftime("%Y-%m-%d %H:%M"): out.append(dict(VEC[i],ok=i in buoni)); continue   # gia' in galleria e non cambiato: non si riscarica
    if not os.path.exists(m) or "tutti" in sys.argv: subprocess.run(["bash",f"{V}/r.sh",q,i],check=True,stdout=subprocess.DEVNULL)
    h=hashlib.sha256(open(m,"rb").read()).hexdigest()[:10]; v=f"{G}/v/{h}.mp4"; p=f"{G}/p/{h}.jpg"
    if not os.path.exists(v): subprocess.run(["ffmpeg","-v","error","-y","-i",m,"-vf","scale=496:-2","-c:v","libx264","-preset","slow","-tune","animation","-crf","30","-maxrate","290k","-bufsize","900k","-pix_fmt","yuv420p","-c:a","aac","-b:a","56k","-movflags","+faststart",v+".tmp.mp4"],check=True); os.rename(v+".tmp.mp4",v)
    if not os.path.exists(p): subprocess.run(["ffmpeg","-v","error","-y","-ss","2.6","-i",m,"-frames:v","1","-vf","scale=360:-2","-q:v","5",p],check=True)
    d=json.load(open(f"{V}/{i}.json")); s=float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",m],capture_output=True,text=True).stdout)
    out.append(dict(id=i,pagina=P[q],rubrica=RUB[r["rubrica"]],titolo=r["titolo"],file=h,sec=round(s),fatto=(dt.datetime.fromisoformat(r["chiusa"])+dt.timedelta(hours=1)).strftime("%Y-%m-%d %H:%M"),ok=i in buoni,testo=d.get("didascalia","")))
open(f"{G}/reel.json","w",encoding="utf8").write("[\n"+",\n".join(json.dumps(x,ensure_ascii=False) for x in out)+"\n]\n")
if os.path.exists(f"{F}/nuove/galleria.html"): shutil.copy(f"{F}/nuove/galleria.html",f"{G}/index.html")
print(len(out),"reel ·",sum(os.path.getsize(f"{G}/v/{x['file']}.mp4") for x in out)//1024//1024,"MB")
