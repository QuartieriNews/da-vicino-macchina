"""Per gli eventi attivi nei due fine settimana: coordinate (POINT), indirizzo, orari e testo dalla pagina dell'evento."""
import json, re, time, requests
from bs4 import BeautifulSoup
UA = {"User-Agent": (__import__("os").environ.get("DAVICINO_UA") or open(__import__("os").path.expanduser("~/.config/davicino/user-agent")).read().strip())}
E = json.load(open("tr-elenco.json"))
GIORNI = ["2026-12-05", "2026-12-06", "2026-12-12", "2026-12-13"]
sel = {k: e for k, e in E.items() if e["dal"] and e["al"] and any(e["dal"] <= g <= e["al"] for g in GIORNI)}
try: D = json.load(open("tr-dettagli.json"))
except Exception: D = {}
for k, e in sel.items():
    if k in D: continue
    try:
        r = requests.get(e["url"], headers=UA, timeout=30)
    except Exception as ex:
        print("errore", k, ex, flush=True); time.sleep(2); continue
    time.sleep(1)
    s = BeautifulSoup(r.text, "html.parser")
    m = re.search(r"POINT \(([\d.]+) ([\d.]+)\)", r.text)
    corpo = s.select_one(".field-name-body") or s.select_one("article") or s
    testo = corpo.get_text(" ", strip=True)[:2500]
    info = s.select_one(".group-informazioni") or s.find(string=re.compile("Informazioni"))
    blocco = " ".join(x.get_text(" ", strip=True) for x in s.select(".field-name-field-orari, .field-name-field-indirizzo, .field-name-field-luogo, .field-name-field-prezzo, .field-name-field-quando, .views-field"))[:1500]
    D[k] = dict(e, lon=float(m.group(1)) if m else None, lat=float(m.group(2)) if m else None, testo=testo, info=blocco)
    if len(D) % 25 == 0:
        json.dump(D, open("tr-dettagli.json", "w"), ensure_ascii=False, indent=1); print(len(D), flush=True)
json.dump(D, open("tr-dettagli.json", "w"), ensure_ascii=False, indent=1); print("fatto", len(D), flush=True)
