"""calendario_pagine.py [quartiere ...] : mette nel pacco i reel consegnati delle PAGINE NUOVE, con data e ora.

Da lanciare dentro il clone del ramo `uscite`, come raccogli.py; poi commit e push. SECCO=1 dice solo che cosa farebbe.
Così le pagine nuove entrano nello stesso flusso delle sei di prima: consegna della chat → pacco (`uscite.json`) →
turno «Programmazione Business Suite» (13:47 e 21:47), che programma su Facebook e Instagram i 10 giorni successivi.

Regole (decisione di Riccardo del 23/12, 23:51: «un unico flusso»):
- le pagine stanno in `pagine.json` (ramo `uscite`): una pagina entra solo con `nuova: true` e `asset_id` pieno
  (le pagine senza Facebook e Instagram aspettano: basta scrivere l'asset_id quando Riccardo le crea);
- un reel al giorno per pagina, all'ora della pagina, dal giorno dopo l'ultimo reel che la pagina ha già nel pacco
  (mai prima di `dal`); mai la stessa rubrica due giorni di fila, se si può;
- entrano solo le consegne con esito «si» e il video; ordine: quello della consegna (`quando`);
- un reel già programmato a mano (per esempio la prima uscita del 24/12, in `programmazioni.json`) entra con la sua data;
- il video non si scarica: la riga del pacco punta allo stesso file della consegna (stesso oggetto git), quindi il
  repository non cresce. Una versione nuova dello stesso reel (rilavorazione) la porta raccogli.py come per le sei pagine.
"""
import datetime as dt, json, os, subprocess, sys

RUBRICHE = {"chi-era": "Chi era?", "scritto-qui": "Scritto qui", "una-e-falsa": "Una è falsa", "il-quizzone": "Il Quizzone",
            "vip-del-quartiere": "I VIP del quartiere", "perche": "Perché…?", "dipinto-qui": "Dipinto qui", "il-weekend": "Il weekend"}
secco = os.environ.get("SECCO")


def g(*a, **k):
    return subprocess.run(["git", *a], capture_output=True, check=True, **k).stdout


raw = open("uscite.json", encoding="utf8").read()
U = json.loads(raw)
fin = "\n" if raw.endswith("\n") else ""
assert json.dumps(U, ensure_ascii=False, indent=1) + fin == raw, "formato diverso"
PAG = json.load(open("pagine.json", encoding="utf8"))["pagine"]
PROG = json.load(open("programmazioni.json", encoding="utf8"))
oggi = dt.date.today()
import csv
DATATI = {r["id"] for r in csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "piano", "datati.csv"), encoding="utf8"))}  # Il weekend e Tutti al campo: hanno il loro giorno, li mette datati.py
Q = sys.argv[1:] or [q for q, p in PAG.items() if p.get("nuova")]
nuove = 0
for q in Q:
    p = PAG.get(q)
    if not p or not p.get("nuova"):
        print(q, "non è una pagina nuova: le sue consegne le porta raccogli.py"); continue
    if not p.get("asset_id"):
        print(q, "senza asset_id: la pagina non c'è ancora, aspetta"); continue
    try:
        g("fetch", "-q", "--depth", "1", "--filter=blob:none", "origin", f"+refs/heads/nuovo-{q}:refs/remotes/origin/nuovo-{q}")
    except subprocess.CalledProcessError:
        print(q, "nessun ramo"); continue
    T = {l.split("\t")[1]: l.split("\t")[0].split()[2] for l in g("ls-tree", "-r", f"origin/nuovo-{q}", text=True).splitlines()}
    C = []
    for f in sorted(T):
        if f.endswith(".json") and "/" not in f:
            c = json.loads(g("show", f"origin/nuovo-{q}:{f}", text=True))
            c["_video"] = f[:-5] + ".mp4"
            C.append(c)
    gia = {r["id"] for r in U if r["account"] == q}
    pronti = sorted([c for c in C if c.get("esito") == "si" and c["_video"] in T and c["id"] not in gia and c["id"] not in DATATI], key=lambda c: c.get("quando", ""))
    righe = []
    # prima i reel già programmati a mano (con la loro data)
    for c in list(pronti):
        k = next((k for k in PROG if k.startswith(c["id"] + "|") and k.endswith("|" + q) and PROG[k].get("stato") == "programmato"), None)
        if k:
            righe.append((k.split("|")[1], c)); pronti.remove(c)
    date = sorted([r["data"] for r in U if r["account"] == q and r["id"] not in DATATI] + [d for d, _ in righe])
    giorno = max(dt.date.fromisoformat(date[-1]) + dt.timedelta(1) if date else dt.date.fromisoformat(p.get("dal", oggi.isoformat())),
                 dt.date.fromisoformat(p.get("dal", oggi.isoformat())), oggi + dt.timedelta(1))
    prima = next((RUBRICHE.get(c["rubrica"], c["rubrica"]) for d, c in sorted(righe, key=lambda x: x[0])[-1:]), None)
    while pronti:
        c = next((c for c in pronti if RUBRICHE.get(c["rubrica"], c["rubrica"]) != prima), pronti[0])
        pronti.remove(c)
        righe.append((giorno.isoformat(), c))
        prima = RUBRICHE.get(c["rubrica"], c["rubrica"])
        giorno += dt.timedelta(1)
    for d, c in sorted(righe, key=lambda x: x[0]):
        r = {"data": d, "account": q, "asset_id": p["asset_id"], "ora": p["ora"], "id": c["id"],
             "rubrica": RUBRICHE.get(c["rubrica"], c["rubrica"]), "formato": "reel", "file": f"{d}/{q}--{c['id']}.mp4",
             "didascalia": c["didascalia"], "approvato_il": (c.get("quando") or oggi.isoformat())[:10], "variante": c.get("variante", "")}
        print("nel pacco:", d, p["ora"], q, c["id"], r["rubrica"], r["variante"])
        nuove += 1
        if secco:
            continue
        U.append(r)
        g("update-index", "--add", "--cacheinfo", f"100644,{T[c['_video']]},{r['file']}")
        g("update-index", "--skip-worktree", r["file"])   # il file resta fuori dalla cartella: niente download
if nuove and not secco:
    open("uscite.json", "w", encoding="utf8").write(json.dumps(U, ensure_ascii=False, indent=1) + fin)
    g("add", "--sparse", "uscite.json")
print(nuove, "righe")
