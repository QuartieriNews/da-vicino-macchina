"""Pacco uscite: file pronti e righe di uscite.json per i post del Piano (coda/lancio.json) approvati da Riccardo
(stato «confermato» nel registro). Regola di Riccardo del 4/12: ogni contenuto approvato va nel pacco appena si
prendono in carico le sue decisioni; quindi, dopo codice/decisioni_coda.py, si lancia questo script.
Uso: python3 pacco.py [--dal AAAA-MM-GG] [--al AAAA-MM-GG] [--uscite <clone>/uscite.json]
Scrive /home/claude/pacco/<data>/<account>--<id>.(mp4|zip), righe.json (solo righe nuove) e fuori.json (non approvati).
Le righe già presenti in uscite.json (stesso id, data e account) si saltano."""
import json, re, os, sys, glob, subprocess, zipfile, datetime, html as H
from PIL import Image
M = "/home/claude/macchina"; E = f"{M}/innesto/estratti"; OUT = "/home/claude/pacco"
L = json.load(open(f"{M}/coda/lancio.json")); R = json.load(open(f"{M}/registro/registro.json"))
C = {x["id"]: x for x in json.load(open(f"{M}/coda/coda.json"))}
ASSET = {"prati": "1537526532766844", "ostia": "1513398131854110", "monteverde": "1566182336569266",
         "garbatella": "1455531090982668", "centocelle": "2416500298392574", "montesacro": "186985518337675"}
ORA = {"prati": "18:30", "ostia": "18:35", "monteverde": "18:40", "garbatella": "18:45", "centocelle": "18:50", "montesacro": "18:55"}
def arg(k, d=None):
    return sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d
DAL = arg("--dal", (datetime.date.today() + datetime.timedelta(days=1)).isoformat()); AL = arg("--al", "2099-12-31")
GIA = {(x["id"], x["data"], x["account"]) for x in json.load(open(arg("--uscite")))} if arg("--uscite") else set()
def iso(giorno):  # «lun 7/12» → 2026-12-07 (dicembre 2026 - gennaio 2027)
    d, m = (int(x) for x in giorno.split()[1].split("/"))
    return f"{2026 if m in (11, 12) else 2027}-{m:02d}-{d:02d}"
GIORNI = {g["giorno"]: iso(g["giorno"]) for v in L.values() for g in v["giorni"] if DAL <= iso(g["giorno"]) <= AL}
CHI_ERA = {"ostia": "chi-era-10-ostia", "monteverde": "chi-era-12-monteverde", "garbatella": "chi-era-08-garbatella",
           "centocelle": "chi-era-05-centocelle", "montesacro": "chi-era-03-montesacro", "prati": "chi-era-01-prati"}
# Didascalie dei quiz in reel: non c'erano (né in coda né nel registro); scritte il 4/12 sul modello dei caroselli approvati
QUIZ = {
 "quiz-una-e-falsa-ostia-1": "Tre cose su Ostia. Due sono vere, una me la sono inventata.\n\nQuale è falsa? Scrivi 1, 2 o 3 nei commenti, poi guarda il video fino in fondo.\n\nFonti: it.wikipedia: Ostia (Roma), Ostia antica, Stanza dell'Incendio di Borgo.\n\n#Ostiadavicino #unaefalsa #roma #quiz",
 "quiz-quizzone-monteverde-3": "Il Quizzone di Monteverde: 1891, la polveriera.\n\n23 aprile 1891: un boato scuote Roma e il sismografo del Collegio Romano lo registra come un terremoto. Che cosa era successo?\n\nScrivi A, B o C nei commenti, poi guarda la risposta nel video. E il raddoppio: un conte arrivò con la macchina fotografica e documentò tutto. Come si chiamava?\n\nFonti: it.wikipedia: Monteverde (Roma), Giuseppe Primoli.\n\n#Monteverdedavicino #ilquizzone #roma #quiz",
 "quiz-una-e-falsa-monteverde-4": "Tre cose sul quartiere Monteverde. Due sono vere, una me la sono inventata.\n\nQuale è falsa? Scrivi 1, 2 o 3 nei commenti, poi guarda il video fino in fondo.\n\nFonti: it.wikipedia: Faro del Gianicolo, Ragazzi di vita.\n\n#Monteverdedavicino #unaefalsa #roma #quiz",
 "quiz-una-e-falsa-garbatella-4": "Tre cose sul quartiere Garbatella. Due sono vere, una me la sono inventata.\n\nQuale è falsa? Scrivi 1, 2 o 3 nei commenti, poi guarda il video fino in fondo.\n\nFonti: it.wikipedia: Centrale Montemartini, Gazometro (Roma), Caro diario.\n\n#Garbatelladavicino #unaefalsa #roma #quiz",
 "quiz-quizzone-centocelle-2": "Il Quizzone di Centocelle: 1587, piazza San Felice.\n\nFino al 1587 il frate di piazza San Felice gira Roma a chiedere l'elemosina, ripetendo sempre due parole. Quali?\n\nScrivi A, B o C nei commenti, poi guarda la risposta nel video. E il raddoppio: oggi Felice riposa in una cripta famosa di via Veneto. Quale?\n\nFonti: it.wikipedia: Felice da Cantalice, Santa Maria della Concezione dei Cappuccini.\n\n#Centocelledavicino #ilquizzone #roma #quiz",
 "quiz-quizzone-prati-2": "Il Quizzone del quartiere Prati: 1961, via Col di Lana.\n\nIn via Col di Lana, quartiere Della Vittoria, a due passi da Prati, un vecchio teatro diventa uno studio della Rai. Con quale programma debutta?\n\nScrivi A, B o C nei commenti, poi guarda la risposta nel video. E il raddoppio: chi aveva inaugurato il teatro durante la guerra?\n\nFonti: it.wikipedia: Teatro delle Vittorie.\n\n#Pratidavicino #ilquizzone #roma #quiz",
 "quiz-quizzone-ostia-2": "Il Quizzone di Ostia: 1923, la nuova borgata sul mare.\n\nLa nuova borgata sul mare cambia nome, per non confondersi con l'antica Ostia. Quale sceglie?\n\nScrivi A, B o C nei commenti, poi guarda la risposta nel video. E il raddoppio: che cosa vuol dire «Ostia» in latino?\n\nFonti: it.wikipedia: Ostia (Roma).\n\n#Ostiadavicino #ilquizzone #roma #quiz",
 "quiz-quizzone-ostia-4": "Il Quizzone di Ostia: 1933, la pineta di Castel Fusano.\n\nIl Governatorato di Roma ha comprato la pineta di Castel Fusano dai principi Chigi. Che cosa succede il 21 aprile 1933?\n\nScrivi A, B o C nei commenti, poi guarda la risposta nel video. E il raddoppio: nel 1713 una famiglia fece piantare i pini della pineta. Quale?\n\nFonti: it.wikipedia: Pineta di Castel Fusano.\n\n#Ostiadavicino #ilquizzone #roma #quiz",
 "quiz-una-e-falsa-monteverde-2": "Tre cose sul quartiere Monteverde. Due sono vere, una me la sono inventata.\n\nQuale è falsa? Scrivi 1, 2 o 3 nei commenti, poi guarda il video fino in fondo.\n\nFonti: it.wikipedia: Olimpia Maidalchini, Edward Jenner, Camillo de Lellis.\n\n#Monteverdedavicino #unaefalsa #roma #quiz",
 "quiz-una-e-falsa-garbatella-2": "Tre cose sul quartiere Garbatella. Due sono vere, una me la sono inventata.\n\nQuale è falsa? Scrivi 1, 2 o 3 nei commenti, poi guarda il video fino in fondo.\n\nFonti: it.wikipedia: Garbatella.\n\n#Garbatelladavicino #unaefalsa #roma #quiz",
 "quiz-quizzone-ostia-3": "Il Quizzone di Ostia: 1904, viale Paolo Orlando.\n\nIntorno al 1904 l'ingegnere di viale Paolo Orlando vuole Roma città di mare e fonda un comitato con un nome che dice tutto. Quale?\n\nScrivi A, B o C nei commenti, poi guarda la risposta nel video. E il raddoppio: prima di occuparsi di Ostia, dove aveva cominciato a lavorare?\n\nFonti: it.wikipedia: Paolo Orlando, Ostia (Roma).\n\n#Ostiadavicino #ilquizzone #roma #quiz",
 "quiz-quizzone-monteverde-2": "Il Quizzone di Monteverde: il cannone del Gianicolo.\n\nOgni giorno a mezzogiorno dal Gianicolo spara un cannone. Ma chi aveva voluto la cannonata?\n\nScrivi A, B o C nei commenti, poi guarda la risposta nel video. E il raddoppio: dal 1847 al 1903, da dove sparava il cannone?\n\nFonti: it.wikipedia: Cannone del Gianicolo.\n\n#Monteverdedavicino #ilquizzone #roma #quiz",
 "quiz-una-e-falsa-garbatella-3": "Tre cose sulla Garbatella. Due sono vere, una me la sono inventata.\n\nQuale è falsa? Scrivi 1, 2 o 3 nei commenti, poi guarda il video fino in fondo.\n\nFonti: it.wikipedia: Catacombe di Commodilla, Felice e Adautto, Alvaro Amici.\n\n#Garbatelladavicino #unaefalsa #roma #quiz",
 "quiz-quizzone-centocelle-3": "Il Quizzone di Centocelle: 238 d.C., via dei Gordiani.\n\nNel 238 il primo dei Gordiani, che avevano una villa sulla Prenestina, diventa imperatore a quasi 80 anni. Quanto dura il suo regno?\n\nScrivi A, B o C nei commenti, poi guarda la risposta nel video. E il raddoppio: gli storici antichi raccontano il portico della villa. Di quante colonne?\n\nFonti: it.wikipedia: Gordiano I, Villa dei Gordiani.\n\n#Centocelledavicino #ilquizzone #roma #quiz",
 "quiz-una-e-falsa-centocelle-1": "Tre cose su Centocelle. Due sono vere, una me la sono inventata.\n\nQuale è falsa? Scrivi 1, 2 o 3 nei commenti, poi guarda il video fino in fondo.\n\nFonti: it.wikipedia: Forte Prenestino, Centocelle, La dolce vita.\n\n#Centocelledavicino #unaefalsa #roma #quiz",
 "quiz-quizzone-montesacro-2": "Il Quizzone di Montesacro: 1948, Ponte Tazio.\n\nVicino a Ponte Tazio un grande regista gira alcune scene di un capolavoro. Quale?\n\nScrivi A, B o C nei commenti, poi guarda la risposta nel video. E il raddoppio: Ponte Tazio porta il nome di un re. Chi era?\n\nFonti: it.wikipedia: Ladri di biciclette, Ponte Tazio.\n\n#Montesacrodavicino #ilquizzone #roma #quiz",
 "quiz-una-e-falsa-centocelle-3": "Tre cose sul quartiere Centocelle. Due sono vere, una me la sono inventata.\n\nQuale è falsa? Scrivi 1, 2 o 3 nei commenti, poi guarda il video fino in fondo.\n\nFonti: it.wikipedia: Torpignattara, Mausoleo di Elena, Marcellino e Pietro.\n\n#Centocelledavicino #unaefalsa #roma #quiz",
 "quiz-quizzone-ostia-1": "Il Quizzone di Ostia: 1940, Lungomare di Ostia.\n\nSul lungomare di Ostia si inaugura un simbolo della città. Quale?\n\nScrivi A, B o C nei commenti, poi guarda la risposta nel video. E il raddoppio: qual è lo stabilimento balneare più antico di Ostia?\n\nFonti: it.wikipedia: Pontile di Ostia, Ostia (Roma).\n\n#Ostiadavicino #ilquizzone #roma #quiz",
 "quiz-quizzone-monteverde-1": "Il Quizzone di Monteverde: 1960, Villa Doria Pamphilj.\n\nVilla Pamphilj viene tagliata in due. Da cosa?\n\nScrivi A, B o C nei commenti, poi guarda la risposta nel video. E il raddoppio: quanti ettari è grande il parco di Villa Pamphilj?\n\nFonti: it.wikipedia: Villa Doria Pamphilj.\n\n#Monteverdedavicino #ilquizzone #roma #quiz",
 "quiz-quizzone-garbatella-4": "Il Quizzone del quartiere Garbatella: 1823, San Paolo.\n\nNotte del 15 luglio: la basilica di San Paolo, quasi intatta da più di 1.400 anni, viene distrutta in gran parte. Da che cosa?\n\nScrivi A, B o C nei commenti, poi guarda la risposta nel video. E il raddoppio: nella basilica ci sono i ritratti di tutti i papi. Secondo la leggenda, che cosa succederà quando non ci sarà più posto?\n\nFonti: it.wikipedia: Basilica di San Paolo fuori le mura.\n\n#Garbatelladavicino #ilquizzone #roma #quiz",
 "quiz-quizzone-centocelle-1": "Il Quizzone di Centocelle: 1909, Centocelle.\n\nUn pioniere del volo arriva a Centocelle con il suo aereo. Chi è?\n\nScrivi A, B o C nei commenti, poi guarda la risposta nel video. E il raddoppio: chi fu il primo pilota italiano, allievo di Wright?\n\nFonti: it.wikipedia: Aeroporto di Roma-Centocelle.\n\n#Centocelledavicino #ilquizzone #roma #quiz",
 "quiz-una-e-falsa-ostia-2": "Tre cose su Ostia. Due sono vere, una me la sono inventata.\n\nQuale è falsa? Scrivi 1, 2 o 3 nei commenti, poi guarda il video fino in fondo.\n\nFonti: it.wikipedia: Monica di Ippona, Castello di Giulio II, Ferrovia Roma-Lido.\n\n#Ostiadavicino #unaefalsa #roma #quiz",
 "quiz-una-e-falsa-monteverde-3": "Tre cose sul quartiere Monteverde. Due sono vere, una me la sono inventata.\n\nQuale è falsa? Scrivi 1, 2 o 3 nei commenti, poi guarda il video fino in fondo.\n\nFonti: it.wikipedia: Villa Sciarra, Carlo Forlanini, Robert Koch, Stazione di Roma Trastevere.\n\n#Monteverdedavicino #unaefalsa #roma #quiz",
 "quiz-una-e-falsa-garbatella-1": "Tre cose sul quartiere Garbatella. Due sono vere, una me la sono inventata.\n\nQuale è falsa? Scrivi 1, 2 o 3 nei commenti, poi guarda il video fino in fondo.\n\nFonti: it.wikipedia: Garbatella, Teatro Palladium.\n\n#Garbatelladavicino #unaefalsa #roma #quiz",
 "quiz-una-e-falsa-montesacro-3": "Tre cose sul quartiere Montesacro. Due sono vere, una me la sono inventata.\n\nQuale è falsa? Scrivi 1, 2 o 3 nei commenti, poi guarda il video fino in fondo.\n\nFonti: it.wikipedia: Tufello, Talenti (Roma).\n\n#Montesacrodavicino #unaefalsa #roma #quiz",
 "quiz-quizzone-montesacro-3": "Il Quizzone di Montesacro: 1925, piazza Sempione.\n\nIn piazza Sempione apre la chiesa dei Santi Angeli Custodi. Il nome ricorda un'altra chiesa di Roma che stava per essere demolita. Dove si trovava?\n\nScrivi A, B o C nei commenti, poi guarda la risposta nel video. E il raddoppio: il papa di allora aiutò a costruirla. Con quanto?\n\nFonti: it.wikipedia: Santi Angeli Custodi (Roma), Gustavo Giovannoni.\n\n#Montesacrodavicino #ilquizzone #roma #quiz",
 "quiz-una-e-falsa-prati-2": "Tre cose sul quartiere Prati. Due sono vere, una me la sono inventata.\n\nQuale è falsa? Scrivi 1, 2 o 3 nei commenti, poi guarda il video fino in fondo.\n\nFonti: it.wikipedia: Prati (Roma), Pietro Della Valle, Liceo ginnasio statale Terenzio Mamiani.\n\n#Pratidavicino #unaefalsa #roma #quiz",
 "quiz-quizzone-prati-4": "Il Quizzone del quartiere Prati: 1965, piazza Cavour.\n\nAl Teatro Adriano, in piazza Cavour, un gruppo suona nella sua unica serie di concerti in Italia. Chi è?\n\nScrivi A, B o C nei commenti, poi guarda la risposta nel video. E il raddoppio: il teatro era stato inaugurato nel 1898 con un'opera lirica. Quale?\n\nFonti: it.wikipedia: The Beatles, Teatro Adriano.\n\n#Pratidavicino #ilquizzone #roma #quiz",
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
    if i.startswith("vip-") and not i.endswith("-carosello"):
        f = f"{M}/innesto/rifatti/{i}/didascalia.txt"  # 18/12: VIP rimontati o nuovi dell'officina (HyperFrames)
        if os.path.exists(f): return open(f).read()
        if C.get(i, {}).get("didascalia"): return C[i]["didascalia"]
        T = {x["slug"]: x for x in json.load(open(f"{M}/storie/vip/tutti.json"))}
        return T[i]["caption"]
    if i.startswith("scritto-qui-") and not i.endswith("-carosello") and not C.get(i, {}).get("didascalia"):
        acc_, n, slug = re.match(r"scritto-qui-(.+?)-0?(\d+)-(.+)$", i).groups()
        g = open(f"{M}/storie/scritto/galleria.html").read()
        return H.unescape(re.search(r'<pre id="cap-' + re.escape(f"{acc_}-{n}-{slug}") + r'">(.*?)</pre>', g, re.S).group(1))
    if i.startswith("dipinto-qui-") and not i.endswith("-carosello"):
        f = f"{M}/innesto/rifatti/{i}/didascalia.txt"  # 19/12: Dipinto qui rimontati su HyperFrames
        if os.path.exists(f): return open(f).read()
        g = "/home/claude/pubblica/dipinto90.html"
        s = open(g if os.path.exists(g) else os.path.join(os.path.dirname(os.path.abspath(__file__)), "dipinto90.html")).read()
        return H.unescape(re.search(r'<pre id="cap-' + re.escape(i) + r'">(.*?)</pre>', s, re.S).group(1))
    f = f"{M}/innesto/rifatti/{i}/didascalia.txt"  # 18/12: quiz nuovi dell'officina (una-e-falsa-*, il-quizzone-*)
    if os.path.exists(f): return open(f).read()
    return C.get(i, {}).get("didascalia") or R[i]["didascalia"]

def sorgente_reel(i):
    f = f"{M}/innesto/rifatti/{i}/{i}.mp4"
    if os.path.exists(f): return f
    o = R[i]["file"].get("originale")
    if o and os.path.exists(o): return o
    g = glob.glob(f"{E}/*/{i}.mp4") + glob.glob(f"{E}/*/*/{i}.mp4")
    assert g, i
    return g[0]

def reel(src, dst, copia=False):
    if os.path.exists(dst): return
    tmp = dst + ".tmp.mp4"
    if copia:  # VIP: il video è già leggero (circa 13 MB); si corregge solo l'audio, come in prepara.py
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000",
                        "-c:v", "copy", "-c:a", "aac", "-b:a", "128k", "-ar", "48000", "-movflags", "+faststart", tmp], check=True)
        os.rename(tmp, dst); return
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
        if g.get("chiusa"): continue
        s = g.get("slot") or {}; i = s.get("id"); data = GIORNI[g["giorno"]]
        if i and i not in R:
            fuori.append({"data": data, "account": acc, "id": i, "rubrica": g["rubrica_giorno"], "stato": "non nel registro"}); continue
        if not i: fuori.append({"data": data, "account": acc, "id": None, "rubrica": g["rubrica_giorno"], "stato": "buco"}); continue
        r = R[i]
        if (i, data, acc) in GIA: continue
        if r["stato"] != "confermato":
            fuori.append({"data": data, "account": acc, "id": i, "rubrica": g["rubrica_giorno"], "stato": r["stato"]}); continue
        os.makedirs(f"{OUT}/{data}", exist_ok=True)
        formato = r["formato"]; ext = "mp4" if formato == "reel" else "zip"
        rel = f"{data}/{acc}--{i}.{ext}"
        if formato == "reel":
            src_ = sorgente_reel(i)  # VIP: solo audio se il video è già leggero (zip di Drive); i VIP rifatti si ricodificano (18/12)
            reel(src_, f"{OUT}/{rel}", copia=i.startswith("vip-") and os.path.getsize(src_) < 20 * 2**20)
        else:
            carosello(f"{M}/{r['file']['schede']}", f"{OUT}/{rel}")
        righe.append({"data": data, "account": acc, "asset_id": ASSET[acc], "ora": g.get("ora") or ORA[acc], "id": i,  # 18/12: la seconda uscita del giorno ha la sua ora
                      "rubrica": g["rubrica_giorno"] if s.get("rubrica_nome") is None else s["rubrica_nome"],
                      "formato": formato, "file": rel, "didascalia": pulisci(didascalia(i, acc)),
                      "approvato_il": (r.get("confermato_il") or "2026-11-30")[:10]})
        print(rel, os.path.getsize(f"{OUT}/{rel}") // 2**10, "KB", flush=True)
righe.sort(key=lambda x: (x["data"], x["ora"]))
json.dump(righe, open(f"{OUT}/righe.json", "w"), ensure_ascii=False, indent=1)
json.dump(fuori, open(f"{OUT}/fuori.json", "w"), ensure_ascii=False, indent=1)
print(len(righe), "nel pacco,", len(fuori), "fuori")
