"""Inventario dei reel estratti dagli zip: id, rubrica, account, file. Per Chi era? tiene la versione più recente
di ogni storia (stesso quartiere e numero). I reel di Dipinto qui «fuori dal conteggio» restano fuori."""
import json, os, re, unicodedata, collections

BASE = "/home/claude/macchina/innesto/estratti"
ACC = ["trieste-salario", "torre-angela", "prati", "montesacro", "pietralata", "centocelle", "cinecitta", "garbatella",
       "torrino", "ostia", "marconi", "monteverde", "aurelio", "primavalle", "cassia"]
ALIAS = {"trieste": "trieste-salario", "torreangela": "torre-angela", "torre angela": "torre-angela"}


def norm(s):
    s = unicodedata.normalize("NFKD", s.lower())
    return "".join(c for c in s if not unicodedata.combining(c))


def account_di(testo):
    t = norm(testo).replace("_", "-")
    t = re.sub(r"torre[ -]?angela", "torre-angela", t)
    t = re.sub(r"trieste(-salario)?", "trieste-salario", t)
    pos = [(t.find(a), a) for a in ACC if a in t]
    return min(pos)[1] if pos else None


def slug(s):
    s = norm(os.path.splitext(s)[0])
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s.replace("-1080p", "")


righe, fuori = [], []
for zipdir in sorted(os.listdir(BASE)):
    rub = ("chi-era" if zipdir.startswith("chi-era") else "dipinto-qui" if zipdir.startswith("dipinto") else
           "vip-del-quartiere" if zipdir.startswith("vip") else "scritto-qui" if zipdir.startswith("scritto") else "quiz")
    for root, _, files in os.walk(os.path.join(BASE, zipdir)):
        for f in files:
            if not f.lower().endswith(".mp4"):
                continue
            path = os.path.join(root, f)
            rel = os.path.relpath(path, BASE)
            if "fuori-dal-conteggio" in rel:
                fuori.append(rel); continue
            acc = account_di(rel)
            r = rub
            if rub == "quiz":
                r = "il-quizzone" if "quizzone" in f else "una-e-falsa"
            s = slug(f)
            storia = None
            if rub == "chi-era":
                m = re.search(r"chi era - (.+?) (\d) - ", norm(f)) or re.search(r"^\d\d-(.+?)-(\d)-", norm(f))
                if m:
                    storia = f"chi-era-{acc}-{m.group(2)}"
            righe.append({"rubrica": r, "account": acc, "file": path, "zip": zipdir, "slug": s, "storia": storia,
                          "mtime": os.path.getmtime(path), "byte": os.path.getsize(path)})

# Chi era?: una sola versione per storia, la più recente
scelti, scartati = {}, []
for r in righe:
    k = r["storia"] if r["rubrica"] == "chi-era" else r["file"]
    if k in scelti:
        vecchio = scelti[k]
        if r["mtime"] > vecchio["mtime"]:
            scartati.append(vecchio); scelti[k] = r
        else:
            scartati.append(r)
    else:
        scelti[k] = r
finali = list(scelti.values())
PREFISSO = {"dipinto-qui": "dipinto-qui-", "vip-del-quartiere": "vip-", "scritto-qui": "scritto-qui-",
            "il-quizzone": "quiz-", "una-e-falsa": "quiz-"}
for r in finali:
    if r["rubrica"] == "chi-era":
        r["id"] = r["storia"] or f"chi-era-{r['slug']}"
    else:
        p = PREFISSO[r["rubrica"]]
        r["id"] = r["slug"] if r["slug"].startswith(p) else p + r["slug"]
ids = collections.Counter(r["id"] for r in finali)
assert all(c == 1 for c in ids.values()), [k for k, c in ids.items() if c > 1][:5]
json.dump(sorted(finali, key=lambda r: (r["rubrica"], r["account"] or "", r["id"])),
          open("/home/claude/macchina/innesto/inventario.json", "w"), ensure_ascii=False, indent=1)
print(collections.Counter(r["rubrica"] for r in finali))
print("senza account:", [r["file"] for r in finali if not r["account"]][:5])
print("versioni vecchie scartate (Chi era?):", len(scartati), "| fuori dal conteggio:", len(fuori))
