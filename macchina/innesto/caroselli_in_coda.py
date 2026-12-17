"""Porta i caroselli prodotti nella pagina-coda (anteprime 720×900) e nel registro (stato «da confermare»).
id del carosello = id della storia + «-carosello» (così vale la regola dei 35 giorni con il reel della stessa storia)."""
import json, os, sys, glob, datetime as dt
from PIL import Image
sys.path.insert(0, "codice")
import registro as reg
import yaml
A = yaml.safe_load(open("dati/account.yaml"))
C = json.load(open("coda/coda.json"))
COL = {}
for it in C: COL.setdefault(it["account"], it.get("colore"))
P = json.load(open("lavoro/piano-2-settimane.json"))
quando = {}
for a, gg in P.items():
    for g in gg:
        s = g["slot"]
        if s and g["formato"] == "carosello": quando[s["id"]] = g["data"]
GG = ["lun", "mar", "mer", "gio", "ven", "sab", "dom"]
def etichetta(data):
    d = dt.date.fromisoformat(data); return f"Esce {GG[d.weekday()]} {d.day}/{d.month}"
R = reg.Registro()
NOMI = {"il-quizzone": "Il Quizzone", "una-e-falsa": "Una è falsa", "dipinto-qui": "Dipinto qui", "il-weekend": "Il weekend"}
def aggiungi(cid, rubrica, account, cartella, titolo, data, voti=None, nota=""):
    imgs = sorted(glob.glob(f"{cartella}/[0-9][0-9].jpg"))
    os.makedirs(f"coda/c/{cid}", exist_ok=True)
    rel = []
    for f in imgs:
        dst = f"coda/c/{cid}/{os.path.basename(f)}"
        Image.open(f).convert("RGB").resize((720, 900), Image.LANCZOS).save(dst, "JPEG", quality=80, optimize=True)
        rel.append(dst[5:])
    did = open(f"{cartella}/didascalia.txt").read() if os.path.exists(f"{cartella}/didascalia.txt") else ""
    item = {"id": cid, "rubrica": NOMI[rubrica], "quartiere": A[account]["nome"], "account": account, "colore": COL.get(account, "#2F3A4A"),
            "titolo": titolo, "sottotitolo": f"Carosello · {len(imgs)} schede", "formato": "carosello", "immagini": rel,
            "copertina": rel[0], "video": None, "voto_contenuto": (voti or {}).get("contenuto"), "voto_reel": None,
            "motivi_contenuto": [nota] if nota else [], "suggerimenti_contenuto": [], "motivi_reel": [], "suggerimenti_reel": [],
            "correzioni_codice": [], "didascalia": did, "carosello": None, "stato": "da_confermare", "versione": 1,
            "lancio": etichetta(data) if data else None, "lancio_ord": int(data.replace("-", "")) if data else None,
            "inserito": dt.datetime.now().strftime("%Y-%m-%d %H:%M"), "origine": "caroselli prodotti dalla macchina il 23 novembre"}
    for i, x in enumerate(C):
        if x["id"] == cid: C[i] = item; break
    else: C.append(item)
    if cid not in R.righe:
        R.aggiungi({"id": cid, "rubrica": rubrica, "account": account, "formato": "carosello", "stato": "da confermare",
                    "titolo": titolo, "voti": voti or {}, "file": {"schede": cartella}, "didascalia": did,
                    "origine": "caroselli prodotti dalla macchina il 23 novembre"})
    return len(imgs)
n = 0
for d in sorted(glob.glob("caroselli/out/il-weekend-*/*")):
    acc = os.path.basename(d); data = d.split("il-weekend-")[1].split("/")[0]
    sab = (dt.date.fromisoformat(data) + dt.timedelta(2)).isoformat()
    n += aggiungi(f"il-weekend-{acc}-{sab}-carosello", "il-weekend", acc, d, f"Il weekend del {int(sab[8:])}-{int(sab[8:])+1} dicembre", data,
                  nota="Eventi da 060608 Turismo Roma e RomaToday, raccolti il 23 novembre: da ricontrollare martedì prima dell'uscita.")
for d in sorted(glob.glob("caroselli/out/quiz/*")) + sorted(glob.glob("caroselli/out/dipinto/*")):
    id_ = os.path.basename(d); r = R.righe[id_]
    tit = r.get("titolo") or id_
    if r["rubrica"] == "dipinto-qui": tit = open(f"{d}/didascalia.txt").read().split("\n")[2].rstrip(".")
    n += aggiungi(id_ + "-carosello", r["rubrica"], r["account"], d, tit, quando.get(id_), voti={"contenuto": (r.get("voti") or {}).get("contenuto")},
                  nota="Testi presi dal reel (contenuto già passato dal revisore); grafica nuova, senza foto per i quiz.")
R.salva()
json.dump(C, open("coda/coda.json", "w"), ensure_ascii=False, indent=1)
print(sum(1 for x in C if x.get("formato") == "carosello"), "caroselli in coda,", n, "schede")
