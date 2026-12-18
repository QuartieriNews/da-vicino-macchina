"""Elenco degli eventi di turismoroma.it (060608, Roma Capitale) per tipo, con date e luogo. Una richiesta al secondo."""
import json, re, time, sys, datetime as dt, requests
from bs4 import BeautifulSoup
UA = {"User-Agent": (__import__("os").environ.get("DAVICINO_UA") or open(__import__("os").path.expanduser("~/.config/davicino/user-agent")).read().strip())}
MESI = {m: i + 1 for i, m in enumerate(["gennaio","febbraio","marzo","aprile","maggio","giugno","luglio","agosto","settembre","ottobre","novembre","dicembre"])}
def data(t):
    m = re.search(r"(\d{1,2}) (\w+) (\d{4})", t.lower())
    return dt.date(int(m.group(3)), MESI[m.group(2)], int(m.group(1))).isoformat() if m and m.group(2) in MESI else None
out = {}
for tipo in sys.argv[1:]:
    p = 0
    while True:
        r = requests.get(f"https://www.turismoroma.it/it/tipo-evento/{tipo}?page={p}", headers=UA, timeout=30); time.sleep(1)
        s = BeautifulSoup(r.text, "html.parser")
        rows = s.select("div.view-content div.views-row")
        if not rows: break
        for row in rows:
            a = row.select_one(".snodo_titolo a")
            if not a: continue
            ini = row.select_one(".date-display-start"); fin = row.select_one(".date-display-end")
            single = row.select_one(".snodo_date .field-content")
            d0 = data(ini.text) if ini else (data(single.text) if single else None)
            d1 = data(fin.text) if fin else d0
            luogo = row.select_one(".snodo_luogo")
            out[a["href"]] = {"titolo": a.text.strip(), "url": "https://www.turismoroma.it" + a["href"], "tipo": tipo,
                              "dal": d0, "al": d1, "luogo": luogo.get_text(" ", strip=True) if luogo else ""}
        p += 1
        if p > 60: break
    print(tipo, p, "pagine", len(out), flush=True)
json.dump(out, open("tr-elenco.json", "w"), ensure_ascii=False, indent=1)
