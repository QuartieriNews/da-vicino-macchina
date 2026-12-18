"""Pacco uscite 7-13 dicembre: file pronti e righe di uscite.json per i post approvati del Piano.
Uso: python3 pacco.py  (scrive /home/claude/pacco/<data>/<account>--<id>.(mp4|zip) e /home/claude/pacco/righe.json)"""
import json, re, os, glob, subprocess, zipfile, html as H
from PIL import Image
M = "/home/claude/macchina"; E = f"{M}/innesto/estratti"; OUT = "/home/claude/pacco"
L = json.load(open(f"{M}/coda/lancio.json")); R = json.load(open(f"{M}/registro/registro.json"))
C = {x["id"]: x for x in json.load(open(f"{M}/coda/coda.json"))}
ASSET = {"prati": "1537526532766844", "ostia": "1513398131854110", "monteverde": "1566182336569266",
         "garbatella": "1455531090982668", "centocelle": "2416500298392574", "montesacro": "186985518337675"}
ORA = {"prati": "18:30", "ostia": "18:35", "monteverde": "18:40", "garbatella": "18:45", "centocelle": "18:50", "montesacro": "18:55"}
GIORNI = {"lun 7/12": "2026-12-07", "mar 8/12": "2026-12-08", "mer 9/12": "2026-12-09", "gio 10/12": "2026-12-10",
          "ven 11/12": "2026-12-11", "sab 12/12": "2026-12-12", "dom 13/12": "2026-12-13"}
CHI_ERA = {"ostia": "chi-era-10-ostia", "monteverde": "chi-era-12-monteverde", "garbatella": "chi-era-08-garbatella",
           "centocelle": "chi-era-05-centocelle", "montesacro": "chi-era-03-montesacro", "prati": "chi-era-01-prati"}
# Didascalie dei quiz in reel: non c'erano (né in coda né nel registro); scritte il 4/12 sul modello dei caroselli approvati
QUIZ = {
 "quiz-quizzone-prati-2": "Il Quizzone del quartiere Prati: 1961, via Col di Lana.\n\nIn via Col di Lana, quartiere Della Vittoria, a due passi da Prati, un vecchio teatro diventa uno studio della Rai. Con quale programma debutta?\n\nScrivi A, B o C nei commenti, poi guarda la risposta nel video. E il raddoppio: chi aveva inaugurato il teatro durante la guerra?\n\nFonti: it.wikipedia: Teatro delle Vittorie.\n\n#Pratidavicino #ilquizzone #roma #quiz",
 "quiz-quizzone-ostia-2": "Il Quizzone di Ostia: 1923, la nuova borgata sul mare.\n\nLa nuova borgata sul mare cambia nome, per non confondersi con l'antica Ostia. Quale sceglie?\n\nScrivi A, B o C nei commenti, poi guarda la risposta nel video. E il raddoppio: che cosa vuol dire «Ostia» in latino?\n\nFonti: it.wikipedia: Ostia (Roma).\n\n#Ostiadavicino #ilquizzone #roma #quiz",
 "quiz-quizzone-ostia-4": "Il Quizzone di Ostia: 1933, la pineta di Castel Fusano.\n\nIl Governatorato di Roma ha comprato la pineta di Castel Fusano dai principi Chigi. Che cosa succede il 21 aprile 1933?\n\nScrivi A, B o C nei commenti, poi guarda la risposta nel video. E il raddoppio: nel 1713 una famiglia fece piantare i pini della pineta. Quale?\n\nFonti: it.wikipedia: Pineta di Castel Fusano.\n\n#Ostiadavicino #ilquizzone #roma #quiz",
 "quiz-una-e-falsa-monteverde-2": "Tre cose sul quartiere Monteverde. Due sono vere, una me la sono inventata.\n\nQuale è falsa? Scrivi 1, 2 o 3 nei commenti, poi guarda il video fino in fondo.\n\nFonti: it.wikipedia: Olimpia Maidalchini, Edward Jenner, Camillo de Lellis.\n\n#Monteverdedavicino #unaefalsa #roma #quiz",
 "quiz-una-e-falsa-garbatella-2": "Tre cose sul quartiere Garbatella. Due sono vere, una me la sono inventata.\n\nQuale è falsa? Scrivi 1, 2 o 3 nei commenti, poi guarda il video fino in fondo.\n\nFonti: it.wikipedia: Garbatella.\n\n#Garbatelladavicino #unaefalsa #roma #quiz",
 "quiz-una-e-falsa-centocelle-3": "Tre cose sul quartiere Centocelle. Due sono vere, una me la sono inventata.\n\nQuale è falsa? Scrivi 1, 2 o 3 nei commenti, poi guarda il video fino in fondo.\n\nFonti: it.wikipedia: Torpignattara, Mausoleo di Elena, Marcellino e Pietro.\n\n#Centocelledavicino #unaefalsa #roma #quiz",
}

def pulisci(c):
    c = c.replace("\r", "")
    for x in ["Voce sintetica, musica e montaggio realizzati con l'IA da fonti aperte.",
              "Voce, musica e video realizzati con l'IA da fonti aperte.",
              "Voce e musica realizzate con l'IA.", "Video e musica realizzati con l'IA.",
              "Voce e video realizzati con l'IA, musica generata con l'IA."]:
        c = c.replace(x + " ", "").replace(x, "")
    c = "\n".join(l.strip() for l in c.strip().split("\n"))
    c = re.sub(r"\n{3,}", "\n\n", c)
    def dd(line):
        if not line.startswith("#"): return line
        seen, out = set(), []
        for t in line.split():
            if t.lower() not in seen: seen.add(t.lower()); out.append(t)
        return " ".join(out)
    c = "\n".join(dd(l) for l in c.split("\n")).strip()
    assert not re.search(r"\bIA\b", c) and "intelligenza artificiale" not in c.lower(), c
    return c

def didascalia(i, acc):
    if i in QUIZ: return QUIZ[i]
    if i.startswith("chi-era-") and not i.endswith("-carosello"):
        f = f"{M}/innesto/rifatti/{i}/didascalia.txt"
        if os.path.exists(f): return open(f).read()
        if C.get(i, {}).get("didascalia"): return C[i]["didascalia"]
        s = open(glob.glob(f"{E}/{CHI_ERA[acc]}/Didascalie*.txt")[0]).read()
        n = i.rsplit("-", 1)[1]
        return re.search(r"=== [^\n]*? " + n + r" · [^\n]*===\n(.*?)(?=\n=== |\Z)", s, re.S).group(1)
    if i.startswith("dipinto-qui-") and not i.endswith("-carosello"):
        s = open("/home/claude/pubblica/dipinto90.html").read()
        return H.unescape(re.search(r'<pre id="cap-' + re.escape(i) + r'">(.*?)</pre>', s, re.S).group(1))
    return C.get(i, {}).get("didascalia") or R[i]["didascalia"]

def sorgente_reel(i):
    f = f"{M}/innesto/rifatti/{i}/{i}.mp4"
    if os.path.exists(f): return f
    o = R[i]["file"].get("originale")
    if o and os.path.exists(o): return o
    g = glob.glob(f"{E}/*/{i}.mp4") + glob.glob(f"{E}/*/*/{i}.mp4")
    assert g, i
    return g[0]

def reel(src, dst):
    if os.path.exists(dst): return
    tmp = dst + ".tmp.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000",
                    "-vf", "scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2,setsar=1",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "24", "-maxrate", "2600k", "-bufsize", "5200k",
                    "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-ar", "48000", "-movflags", "+faststart", tmp], check=True)
    os.rename(tmp, dst)

def carosello(cartella, dst):
    schede = sorted(f for f in os.listdir(cartella) if re.fullmatch(r"\d\d\.jpg", f))
    assert schede and schede[0] == "01.jpg", cartella
    for s in schede:
        assert Image.open(f"{cartella}/{s}").size == (1080, 1350), (cartella, s)
    with zipfile.ZipFile(dst, "w", zipfile.ZIP_STORED) as z:
        for s in schede: z.write(f"{cartella}/{s}", s)
    return len(schede)

righe, fuori = [], []
for acc in ["prati", "ostia", "monteverde", "garbatella", "centocelle", "montesacro"]:
    for g in L[acc]["giorni"]:
        if g["giorno"] not in GIORNI: continue
        s = g["slot"]; i = s["id"]; r = R[i]; data = GIORNI[g["giorno"]]
        if r["stato"] != "confermato":
            fuori.append({"data": data, "account": acc, "id": i, "rubrica": g["rubrica_giorno"], "stato": r["stato"]}); continue
        os.makedirs(f"{OUT}/{data}", exist_ok=True)
        formato = r["formato"]; ext = "mp4" if formato == "reel" else "zip"
        rel = f"{data}/{acc}--{i}.{ext}"
        if formato == "reel":
            reel(sorgente_reel(i), f"{OUT}/{rel}")
        else:
            carosello(f"{M}/{r['file']['schede']}", f"{OUT}/{rel}")
        righe.append({"data": data, "account": acc, "asset_id": ASSET[acc], "ora": ORA[acc], "id": i,
                      "rubrica": g["rubrica_giorno"] if s.get("rubrica_nome") is None else s["rubrica_nome"],
                      "formato": formato, "file": rel, "didascalia": pulisci(didascalia(i, acc)),
                      "approvato_il": r.get("confermato_il") or "2026-11-30"})
        print(rel, os.path.getsize(f"{OUT}/{rel}") // 2**10, "KB", flush=True)
righe.sort(key=lambda x: (x["data"], x["ora"]))
json.dump(righe, open(f"{OUT}/righe.json", "w"), ensure_ascii=False, indent=1)
json.dump(fuori, open(f"{OUT}/fuori.json", "w"), ensure_ascii=False, indent=1)
print(len(righe), "nel pacco,", len(fuori), "fuori")
