"""Segna in programmazioni.json i post programmati a mano. Uso: python3 segna.py AAAA-MM-GG [id ...] (senza id: tutto il giorno)"""
import json, sys, datetime
d = sys.argv[1]; ids = set(sys.argv[2:])
u = json.load(open("uscite.json")); p = json.load(open("programmazioni.json"))
ora = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=1))).isoformat(timespec="minutes")
n = 0
for x in u:
    if x["data"] == d and (not ids or x["id"] in ids):
        p[f"{x['id']}|{x['data']}|{x['account']}"] = {"stato": "programmato", "quando": ora,
            "nota": f"a mano dalla chat della macchina, Edge del PC PERSONALE, Facebook e Instagram alle {x['ora']}"}
        n += 1
json.dump(p, open("programmazioni.json", "w"), ensure_ascii=False, indent=1); open("programmazioni.json", "a").write("\n")
print(n, "segnati;", len(p), "in tutto")
