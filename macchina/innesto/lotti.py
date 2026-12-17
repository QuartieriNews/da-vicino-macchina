"""Prepara i lotti da pubblicare nella pagina-coda: al massimo 60 MB e 250 file per chiamata.
Scrive lavoro/coda-pubblicata.json con le sole schede i cui file sono già pubblicati o nel lotto, e
lavoro/lotto-N.json con l'elenco dei file del lotto."""
import json, os, sys
os.chdir("/home/claude/macchina")
fatti = set(json.load(open("lavoro/pubblicati.json"))) if os.path.exists("lavoro/pubblicati.json") else set()
lista = json.load(open("coda/coda.json"))
nuovi = [i for i in lista if i["id"] not in fatti]
lotto, peso = [], 0
for i in nuovi:
    f = [f"coda/v/{i['id']}.mp4", f"coda/p/{i['id']}.jpg"]
    s = sum(os.path.getsize(x) for x in f)
    if peso + s > 60e6 or len(lotto) * 2 + 4 > 250:
        break
    lotto.append(i); peso += s
ids = fatti | {i["id"] for i in lotto}
json.dump([i for i in lista if i["id"] in ids], open("lavoro/coda-pubblicata.json", "w"), ensure_ascii=False, indent=1)
files = [{"as": "coda.json", "path": "/home/claude/macchina/lavoro/coda-pubblicata.json"}]
for i in lotto:
    files += [{"as": f"v/{i['id']}.mp4", "path": f"/home/claude/macchina/coda/v/{i['id']}.mp4"},
              {"as": f"p/{i['id']}.jpg", "path": f"/home/claude/macchina/coda/p/{i['id']}.jpg"}]
json.dump(files, open("lavoro/lotto.json", "w"))
json.dump(sorted(ids), open("lavoro/pubblicati-dopo.json", "w"))
print(len(lotto), "schede nel lotto,", round(peso / 1e6, 1), "MB;", len(nuovi) - len(lotto), "restano")
