"""Caroselli che aspettavano gli zip del 16 novembre, rifatti dalla macchina (24 novembre): Chi era? (puntate 3 e 4),
Il Quizzone e Una è falsa (puntata 1), poi VIP e Scritto qui. Didascalie dei quiz, strisce per la pagina-coda, schede,
calendario (la casella «zip del 16/11» passa al carosello prodotto), registro.
Uso: python3 innesto/racconti_in_coda.py"""
import glob, json, os, sys, datetime as dt
os.chdir("/home/claude/macchina")
sys.path.insert(0, "codice")
from PIL import Image
import yaml
import registro as reg

A = yaml.safe_load(open("dati/account.yaml"))
C = json.load(open("coda/coda.json"))
L = json.load(open("coda/lancio.json"))
R = reg.Registro()
by = {i["id"]: i for i in C}
COL = {}
for it in C:
    if it.get("colore"):
        COL.setdefault(it["account"], it["colore"])
ORA = dt.datetime.now().strftime("%Y-%m-%d %H:%M")
GG = ["lun", "mar", "mer", "gio", "ven", "sab", "dom"]
NOMI = {"il-quizzone": "Il Quizzone", "una-e-falsa": "Una è falsa", "chi-era": "Chi era?", "vip-del-quartiere": "I VIP del quartiere", "scritto-qui": "Scritto qui"}
ORIG = "carosello rifatto dalla macchina il 24 novembre (gli zip del 16 novembre non sono mai arrivati): testi e immagini del reel"


def tag(acc):
    import re, unicodedata
    return "#" + re.sub(r"[^A-Za-z]", "", unicodedata.normalize("NFKD", A[acc]["nome"]).encode("ascii", "ignore").decode()) + "davicino"


def acc_di(id_):
    for a in sorted(A, key=len, reverse=True):
        if f"-{a}-" in id_:
            return a
    if "-trieste-" in id_:
        return "trieste-salario"


def didascalie_quiz():
    qz = yaml.safe_load(open("caroselli/dati/quizzone.yaml")); uf = yaml.safe_load(open("caroselli/dati/una-e-falsa.yaml"))
    for d in glob.glob("caroselli/out/quiz/*"):
        id_ = os.path.basename(d)
        if os.path.exists(f"{d}/didascalia.txt"):
            continue
        acc = acc_di(id_); a = A[acc]
        if id_ in qz:
            q = qz[id_]
            chi = f"del {a['apertura']}" if a.get("con_quartiere") else f"di {a['nome']}"
            o = q["opzioni"]
            t = (f"Il Quizzone {chi}: {q['anno']}, {q['luogo']}.\n\n{q['domanda']}\nA) {o[0]}  B) {o[1]}  C) {o[2]}\n\n"
                 f"Scorri per la risposta, poi rispondi al raddoppio nei commenti.\n\nFonti: {q['fonti']}.\n\n{tag(acc)} #ilquizzone #roma #quiz")
        else:
            u = uf[id_]
            su = f"sui {a['apertura']}" if a["apertura"].startswith("quartieri") else (f"sul {a['apertura']}" if a.get("con_quartiere") else f"su {a['nome']}")
            t = (f"Tre cose {su}. Due sono vere, una me la sono inventata.\n\nQuale è falsa? Scrivi 1, 2 o 3 nei commenti, poi scorri fino in fondo.\n\n"
                 f"Fonti: {u['fonti']}.\n\n{tag(acc)} #unaefalsa #roma #quiz")
        open(f"{d}/didascalia.txt", "w").write(t)


def striscia(cartella, cid):
    imgs = sorted(glob.glob(f"{cartella}/[0-9][0-9].jpg"))
    s = Image.new("RGB", (720 * len(imgs), 900))
    for k, f in enumerate(imgs):
        s.paste(Image.open(f).convert("RGB").resize((720, 900), Image.LANCZOS), (720 * k, 0))
    s.save(f"coda/cs/{cid}.jpg", "JPEG", quality=78, optimize=True)
    return len(imgs)


def metti(story, rubrica, cartella, titolo, nota):
    """story = id del reel; il carosello è story + «-carosello». Va nella casella del calendario che aspettava lo zip."""
    acc = acc_di(story); cid = story + "-carosello"
    giorno = None
    for g in L[acc]["giorni"]:
        s = g.get("slot") or {}
        if g.get("formato") == "carosello" and s.get("id") in (story, cid):
            giorno = g; break
    n = striscia(cartella, cid)
    did = open(f"{cartella}/didascalia.txt").read()
    voto = (R.righe.get(story, {}).get("voti") or {}).get("contenuto")
    if giorno:
        d, m = giorno["giorno"].split()[1].split("/")
        lancio, ordn = f"Esce {giorno['giorno']} · carosello", int(f"2026{int(m):02d}{int(d):02d}")
        giorno["slot"] = {"id": cid, "rubrica": rubrica, "rubrica_nome": NOMI[rubrica], "titolo": titolo, "formato": "carosello",
                          "livello": "prodotto", "stato_reel": R.righe.get(story, {}).get("stato"), "nota": ""}
        giorno["manca"] = None
    else:
        lancio, ordn = None, None
        try:  # uscita fuori dal piano di lancio (settimana 3 e oltre), scritta nell'info.json del carosello
            inf = json.load(open(f"{cartella}/info.json"))
            lancio, ordn = inf.get("lancio"), inf.get("lancio_ord")
            if inf.get("nota_correzioni"):
                nota = nota + " " + inf["nota_correzioni"]
        except (OSError, ValueError):
            pass
    it = {"id": cid, "rubrica": NOMI[rubrica], "quartiere": A[acc]["nome"], "account": acc, "colore": COL.get(acc, "#2F3A4A"),
          "titolo": titolo, "sottotitolo": f"Carosello · {n} schede", "formato": "carosello", "copertina": None, "video": None,
          "voto_contenuto": voto, "voto_reel": None, "motivi_contenuto": [nota], "suggerimenti_contenuto": [], "motivi_reel": [],
          "suggerimenti_reel": [], "correzioni_codice": [], "didascalia": did, "carosello": None, "stato": "da_confermare", "versione": 1,
          "lancio": lancio, "lancio_ord": ordn, "inserito": ORA, "origine": ORIG, "striscia": f"cs/{cid}.jpg", "schede": n}
    for k, x in enumerate(C):
        if x["id"] == cid:
            C[k] = it; break
    else:
        C.append(it)
    if cid not in R.righe:
        R.aggiungi({"id": cid, "rubrica": rubrica, "account": acc, "formato": "carosello", "stato": "da confermare", "titolo": titolo,
                    "voti": {"contenuto": voto} if voto else {}, "file": {"schede": cartella}, "didascalia": did, "origine": ORIG})
    return cid, n, (giorno or {}).get("giorno")


if __name__ == "__main__":
    didascalie_quiz()
    fatti = []
    for d in sorted(glob.glob("caroselli/out/racconti/chi-era-*")):
        info = json.load(open(f"{d}/info.json"))
        tit = "Chi era? " + open(f"{d}/didascalia.txt").read().split("\n")[0].replace("Chi era? ", "").rstrip(".")
        fatti.append(metti(info["id"], "chi-era", d, tit, "Testi della voce del reel (puntate 3 e 4 di Chi era?), immagini e crediti del reel; "
                           "per i sette quartieri «quartiere» davanti al nome nella prima frase."))
    for d in sorted(glob.glob("caroselli/out/racconti/vip-*")) + sorted(glob.glob("caroselli/out/racconti/scritto-qui-*")):
        info = json.load(open(f"{d}/info.json"))
        fatti.append(metti(info["id"], info["rubrica"], d, info["titolo"], info["nota"]))
    qz = yaml.safe_load(open("caroselli/dati/quizzone.yaml")); uf = yaml.safe_load(open("caroselli/dati/una-e-falsa.yaml"))
    # puntata 1 (prime due settimane) e quiz con info.json (settimana 3 e oltre: data di uscita nell'info.json)
    altri = [k for k in list(qz) + list(uf) if os.path.exists(f"caroselli/out/quiz/{k}/info.json")]
    for id_ in dict.fromkeys([k for k in qz if k.endswith("-1")] + [k for k in uf if k.endswith("-1")] + altri):
        d = f"caroselli/out/quiz/{id_}"
        if not os.path.exists(d):
            continue
        tit = qz[id_]["domanda"] if id_ in qz else " · ".join(c.rstrip(".") for c in uf[id_]["carte"])
        nota = ("Testi del reel del quiz (carte trascritte dal reel e controllate sul video); grafica senza foto."
                if id_ in altri else "Testi della puntata 1 del quiz (schede del 14 novembre, dopo le correzioni del revisore); grafica senza foto.")
        fatti.append(metti(id_, "il-quizzone" if id_ in qz else "una-e-falsa", d, tit, nota))
    R.salva()
    json.dump(C, open("coda/coda.json", "w"), ensure_ascii=False, indent=1)
    json.dump(L, open("coda/lancio.json", "w"), ensure_ascii=False, indent=1)
    for f in fatti:
        print(*f)
    print(len(fatti), "caroselli; in coda:", len(C))
