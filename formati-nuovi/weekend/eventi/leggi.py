"""leggi.py [-g parole] [-c righe intorno] [-n caratteri] <pagina> … : legge le pagine degli eventi con la firma del progetto e ne stampa il testo.
Tiene il conto in /tmp/eventi/chiamate.txt e si ferma a 90 (le ricerche web si aggiungono a mano: echo WebSearch >> /tmp/eventi/chiamate.txt).
Una pagina gia' letta non si riscarica: si puo' rileggere con altre parole senza spendere chiamate. Se un sito risponde 403 o 429 si lascia stare."""
import sys,re,os,hashlib,subprocess,html,time
D="/tmp/eventi"; os.makedirs(D+"/web",exist_ok=True); LOG=f"{D}/chiamate.txt"; TETTO=90
a=sys.argv[1:]; g=None; n=2500; ctx=1
while a and a[0] in("-g","-n","-c"):
    if a[0]=="-g": g=a[1]
    elif a[0]=="-n": n=int(a[1])
    else: ctx=int(a[1])
    a=a[2:]
def conta(): return sum(1 for _ in open(LOG)) if os.path.exists(LOG) else 0
for u in a:
    assert "facebook.com" not in u and "instagram.com" not in u and "gare.lnd.it" not in u
    f=f"{D}/web/{hashlib.md5(u.encode()).hexdigest()[:12]}.html"
    if not os.path.exists(f):
        if conta()>=TETTO: sys.exit("TETTO RAGGIUNTO")
        open(LOG,"a").write(u+"\n")
        r=subprocess.run(["curl","-sSL","-m","30","--compressed","-A","DaVicinoBot/1.0 (Quartieri News; Riccardo Benvenuti; info@quartierinews.it) eventi di quartiere","-o",f,"-w","%{http_code} %{url_effective}",u],capture_output=True,text=True)
        print(f"\n#### [{conta()}] {r.stdout} {r.stderr.strip()[:200]}"); time.sleep(.5)
        if not os.path.exists(f): continue
    else: print("\n#### (gia' letta)",u)
    h=open(f,encoding="utf8",errors="replace").read()
    ld=re.findall(r'<script[^>]*ld\+json[^>]*>(.*?)</script>',h,re.S)
    import lxml.html
    try:
        R=lxml.html.fromstring(h.encode("utf8"),parser=lxml.html.HTMLParser(encoding="utf8"))
        for x in R.xpath("//script|//style|//noscript|//template"): x.drop_tree()
        for x in R.iter():
            if isinstance(x.tag,str) and x.tag in("br","p","div","li","h1","h2","h3","h4","h5","tr","td","a","span","section","dd","dt"): x.tail="\n"+(x.tail or "")
        t=R.text_content()
    except Exception as ex: t=""; print("?",ex)
    L=[re.sub(r"\s+"," ",x).strip() for x in t.split("\n")]; L=[x for x in L if x]
    if g:
        K=set(); 
        for i,x in enumerate(L):
            if re.search(g,x,re.I): K|=set(range(max(0,i-ctx),min(len(L),i+ctx+1)))
        L=[L[i] for i in sorted(K)]
    if "turismoroma.it" in u and not g:
        j=next((k for k,x in enumerate(L) if x=="You are here"),0); L=L[j+3:]
        e=next((k for k,x in enumerate(L) if x.startswith("Media gallery")),len(L)); L=[x for x in L[:e] if not re.match(r"POINT|\d+° |, \d+° |Condividi|Locations|Il programma potrebbe|Informazioni$|Contatti$",x)]
        if len(" ".join(L))>1500: k=next((i for i,x in enumerate(L) if x=="Quando"),0); L=[" ".join(L[:k])[:700]]+L[k:]
    s="\n".join(L); print(s[:n])
    if ld and not g: print("LD:"," ".join(ld)[:700])
