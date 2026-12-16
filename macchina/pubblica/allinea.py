"""Allineamento del 4/12 sera (decisione di Riccardo delle 18:15): per una pagina, in programmazioni.json
toglie le chiavi dei caroselli sostituiti e dei post dell'11/12 (tolti da Business Suite) e aggiunge quelle
dei reel programmati al loro posto (7, 9 e 13/12). I post spostati al 19/12 non si segnano: li programma il turno.
Uso (nella cartella del clone del ramo uscite): python3 allinea.py <account>"""
import json, sys, datetime
acc = sys.argv[1]
U = json.load(open("uscite.json")); P = json.load(open("programmazioni.json"))
tolti = set(json.load(open("/home/claude/pacco/tolti.json")))
nuovi = {r["id"] for r in json.load(open("/home/claude/pacco/righe.json"))}
ora = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=1))).strftime("%Y-%m-%dT%H:%M")
via = [k for k in P if k.endswith("|" + acc) and (k.split("|")[0] in tolti or k.split("|")[1] == "2026-12-11")]
for k in via: del P[k]
add = []
for r in U:
    if r["account"] == acc and r["id"] in nuovi and r["data"] != "2026-12-19":
        k = f'{r["id"]}|{r["data"]}|{acc}'
        P[k] = {"stato": "programmato", "quando": ora,
                "nota": f'a mano dalla chat della macchina, Edge del PC PERSONALE, Facebook e Instagram alle {r["ora"]}; reel al posto del carosello (Riccardo, 4/12)'}
        add.append(k)
json.dump(P, open("programmazioni.json", "w"), ensure_ascii=False, indent=1)
print("tolte:", via); print("aggiunte:", add); print(len(P), "chiavi")
