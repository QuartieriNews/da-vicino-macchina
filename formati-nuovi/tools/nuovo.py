"""nuovo.py <cartella> <voce> <QUARTIERE> <handle> <titolo> <musica> [crea_carta|crea_viaggio|crea_quizzone] : reel nuovo da una lettura intera (tts.py, align.py, cut.py gia' fatti).
Mette le righe in fila (pausa 0.26 s, PAUSE="i:secondi,j:secondi" prima delle righe i, j), scrive mix.json, copia nuovi/<cartella>.js in scena.js, monta la pagina e l'audio. CODA=secondi dopo l'ultima parola (1.35)."""
import json,os,re,sys,subprocess,shutil
L="/home/claude/lab"; d,v,q,h,t,mus=sys.argv[1:7]; sh=sys.argv[7] if len(sys.argv)>7 else "crea_carta"
R=json.load(open(f"{L}/voci/{v}/righe.json")); P={int(a.split(":")[0]):float(a.split(":")[1]) for a in os.environ.get("PAUSE","").split(",") if a}
D=f"{L}/{d}"; os.makedirs(D,exist_ok=True); x=.12; V=[]
for i,r in enumerate(R):
    a,b=r["parole"][0][1],r["parole"][-1][2]
    if i: x+=P.get(i,.26)
    V.append({"n":v,"r":i,"t":round(x-a,3)}); print("%2d %6.2f-%6.2f  %s"%(i,x,x+b-a,r["testo"])); x+=b-a
dur=round(x+float(os.environ.get("CODA","1.35")),1)
m=json.load(open(f"{D}/mix.json")) if os.path.exists(f"{D}/mix.json") else {}
S={"dur":dur,"target":-14.5,"limite":.72,"fine":.12,"voce":V,"musica":[{"f":mus,"t":0,"g":0,"da":float(os.environ.get("DA","0")),"fin":.02,"fout":.4}],"sfx":m.get("sfx",[])}
json.dump(S,open(f"{D}/mix.json","w"),ensure_ascii=False); print("durata",dur)
s=f"{L}/nuovi/{d}.js"
if os.path.exists(s): open(f"{D}/scena.js","w").write(open(s).read().replace("window.DURATA",str(dur)))
elif not os.path.exists(f"{D}/scena.js"): open(f"{D}/scena.js","w").write("")
subprocess.run([f"{L}/tools/{sh}.sh",d,q,h,t],cwd=L,check=True)
open(f"{D}/assets/carta.js","a").write("\n"+open(f"{L}/kit/pezzi.js").read())
if q in("CASSIA","EUR TORRINO","ROMA NORD","ACILIA","ROMA CENTRO","NOMENTANO BOLOGNA") or any(p["nome"].upper()==q and re.match(r"nei (quartieri|rioni)",p["a_voce"]) for p in json.load(open("/home/claude/da-vicino-macchina/formati-nuovi/ricerca/pagine.json",encoding="utf8"))["pagine"]):
    p=f"{D}/index.html"; z=open(p).read(); open(p,"w").write(z.replace("le storie del quartiere, ogni giorno","le storie dei quartieri, ogni giorno"))
subprocess.run([sys.executable,"tools/mix.py",d],cwd=L,check=True)
