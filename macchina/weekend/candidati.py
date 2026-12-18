import json, re, collections
from assegna import account
TR = json.load(open("tr-dettagli.json")); RT = json.load(open("rt-dettagli.json"))
G = {"A": ["2026-12-05", "2026-12-06"], "B": ["2026-12-12", "2026-12-13"]}
def rt_date(q):
    d = re.findall(r"(\d\d)/(\d\d)/(\d{4})", q or "")
    ds = [f"{y}-{m}-{g}" for g, m, y in d]
    return (ds[0], ds[-1]) if ds else (None, None)
ev = []
for k, e in TR.items():
    if e.get("lat"): ev.append(dict(fonte="060608", titolo=e["titolo"], dal=e["dal"], al=e["al"], luogo=e["luogo"], lat=e["lat"], lon=e["lon"], testo=e["testo"], url=e["url"], tipo=e["tipo"]))
for k, e in RT.items():
    dal, al = rt_date(e.get("quando"))
    if e.get("lat") and dal: ev.append(dict(fonte="RomaToday", titolo=e["titolo"], dal=dal, al=al, luogo=f'{e["luogo"]} · {e["indirizzo"]}', lat=e["lat"], lon=e["lon"],
                                            testo=f'QUANDO {e["quando"]} PREZZO {e["prezzo"]} · {e["testo"]}', url=e["url"], tipo="rt"))
out = collections.defaultdict(list)
for e in ev:
    acc, zona, d = account(e["lat"], e["lon"])
    if not acc: continue
    for w, gg in G.items():
        if any(e["dal"] <= g <= e["al"] for g in gg):
            out[f"{acc}|{w}"].append(dict(e, zona=zona, dist=d))
json.dump(out, open("candidati.json", "w"), ensure_ascii=False, indent=1)
for k in sorted(out): print(k, len(out[k]))
