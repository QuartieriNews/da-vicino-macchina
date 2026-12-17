"""Il weekend con gli eventi Facebook (23 nov 2026, sera): mette in coda i reel nuovi del 12-13 dicembre e il carosello
nuovo del 5-6 dicembre, rifà le strisce di tutti i caroselli del 5-6 (scheda finale corretta), aggiorna il calendario.
Uso: python3 innesto/weekend_fb_in_coda.py"""
import glob, json, os, sys, datetime as dt
os.chdir("/home/claude/macchina")
sys.path.insert(0, "codice"); sys.path.insert(0, "innesto")
from PIL import Image
import yaml
import registro as reg
import prepara_coda as PC

PC.NOMI["il-weekend"] = "Il weekend"
ACC = yaml.safe_load(open("dati/account.yaml"))
C = json.load(open("coda/coda.json"))
L = json.load(open("coda/lancio.json"))
R = reg.Registro()
by = {i["id"]: i for i in C}
COL = {i["account"]: i.get("colore") for i in C}
ORA = dt.datetime.now().strftime("%Y-%m-%d %H:%M")
B = yaml.safe_load(open("weekend/B.yaml"))
REEL = ["pietralata", "cinecitta", "montesacro"]
ORIG_R = "Il weekend: eventi del 12-13 dicembre dalle pagine Facebook degli organizzatori (Apify, 23 novembre), reel prodotti dalla macchina il 23 novembre"
ORIG_C = "caroselli prodotti dalla macchina il 23 novembre (eventi dalle pagine Facebook degli organizzatori)"
NOTA = "Eventi dalle pagine Facebook degli organizzatori, raccolti il 23 novembre: da ricontrollare martedì prima dell'uscita."


def metti(item):
    for k, x in enumerate(C):
        if x["id"] == item["id"]:
            C[k] = item; return
    C.append(item)


def libera(id_):
    """Una riserva tolta dal calendario torna libera."""
    if id_ in by:
        by[id_]["lancio"] = None; by[id_]["lancio_ord"] = None


def slot(acc, giorno, item, formato, titolo):
    for g in L[acc]["giorni"]:
        if g["giorno"] == giorno:
            vecchio = (g.get("slot") or {}).get("id")
            if vecchio and vecchio != item:
                libera(vecchio)
            g["slot"] = {"id": item, "rubrica": "il-weekend", "rubrica_nome": "Il weekend", "titolo": titolo, "formato": formato,
                         "livello": "prodotto" if formato == "carosello" else "da confermare", "stato_reel": "da confermare", "nota": ""}
            g["manca"] = None
            return vecchio
    raise KeyError(f"{acc} {giorno}")


# 1. reel del 12-13 dicembre
for acc in REEL:
    rid = f"il-weekend-{acc}-2026-12-12-reel"
    rev = json.load(open(f"innesto/revisioni/{rid}.json"))
    assert rev["esito"] == "coda", (rid, rev["esito"])
    m = json.load(open(f"innesto/misure/{rid}.json"))
    durata, corr = PC.anteprima(rev["file"], m, f"coda/v/{rid}.mp4", f"coda/p/{rid}.jpg")
    it = PC.scheda(rev, m, durata, corr)
    it.update({"sottotitolo": " · ".join(e["titolo"].replace("«", "").replace("»", "") for e in B["account"][acc]),
               "origine": ORIG_R, "lancio": "Esce gio 10/12", "lancio_ord": 20261210, "formato": "reel", "inserito": ORA})
    metti(it)
    v = slot(acc, "gio 10/12", rid, "reel", "Eventi del 12-13 dicembre (reel pronto)")
    print(rid, round(os.path.getsize(f"coda/v/{rid}.mp4") / 1e6, 1), "MB; tolto dal calendario:", v)
    if rid not in R.righe:
        R.aggiungi({"id": rid, "rubrica": "il-weekend", "account": acc, "formato": "reel", "stato": "da confermare",
                    "titolo": rev["titolo"], "voti": {"contenuto": rev["contenuto"]["voto"], "reel": rev["reel"]["voto"]},
                    "file": {"anteprima": f"coda/v/{rid}.mp4", "originale": rev["file"]}, "didascalia": it["didascalia"], "origine": ORIG_R})

# 2. strisce dei caroselli del 5-6 dicembre (tutti: la scheda finale è cambiata) e carosello nuovo di Cinecittà
for d in sorted(glob.glob("caroselli/out/il-weekend-2026-12-03/*")):
    acc = os.path.basename(d); cid = f"il-weekend-{acc}-2026-12-05-carosello"
    imgs = sorted(glob.glob(f"{d}/[0-9][0-9].jpg"))
    s = Image.new("RGB", (720 * len(imgs), 900))
    for k, f in enumerate(imgs):
        s.paste(Image.open(f).convert("RGB").resize((720, 900), Image.LANCZOS), (720 * k, 0))
    s.save(f"coda/cs/{cid}.jpg", "JPEG", quality=78, optimize=True)
    did = open(f"{d}/didascalia.txt").read()
    if cid in by:
        by[cid]["didascalia"] = did; by[cid]["schede"] = len(imgs); by[cid]["sottotitolo"] = f"Carosello · {len(imgs)} schede"
        continue
    it = {"id": cid, "rubrica": "Il weekend", "quartiere": ACC[acc]["nome"], "account": acc, "colore": COL.get(acc, "#2F3A4A"),
          "titolo": "Il weekend del 5-6 dicembre", "sottotitolo": f"Carosello · {len(imgs)} schede", "formato": "carosello",
          "copertina": None, "video": None, "voto_contenuto": None, "voto_reel": None, "motivi_contenuto": [NOTA],
          "suggerimenti_contenuto": [], "motivi_reel": [], "suggerimenti_reel": [], "correzioni_codice": [], "didascalia": did,
          "carosello": None, "stato": "da_confermare", "versione": 1, "lancio": "Esce gio 3/12 · carosello", "lancio_ord": 20261203,
          "inserito": ORA, "origine": ORIG_C, "striscia": f"cs/{cid}.jpg", "schede": len(imgs)}
    metti(it)
    v = slot(acc, "gio 3/12", cid, "carosello", "Eventi del 5-6 dicembre")
    print(cid, len(imgs), "schede; tolto dal calendario:", v)
    if cid not in R.righe:
        R.aggiungi({"id": cid, "rubrica": "il-weekend", "account": acc, "formato": "carosello", "stato": "da confermare",
                    "titolo": "Il weekend del 5-6 dicembre", "voti": {}, "file": {"schede": d}, "didascalia": did, "origine": ORIG_C})

R.salva()
json.dump(C, open("coda/coda.json", "w"), ensure_ascii=False, indent=1)
json.dump(L, open("coda/lancio.json", "w"), ensure_ascii=False, indent=1)
print("in coda:", len(C))
