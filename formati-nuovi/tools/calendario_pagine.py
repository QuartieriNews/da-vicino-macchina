"""calendario_pagine.py [quartiere ...] : mette nel pacco i reel NUOVI consegnati, con data e ora. Dal 27/12 per tutte le pagine.

Da lanciare dentro il clone del ramo `uscite`, come raccogli.py; poi commit e push. SECCO=1 dice solo che cosa farebbe.
Così le pagine nuove entrano nello stesso flusso delle sei di prima: consegna della chat → pacco (`uscite.json`) →
turno «Programmazione Business Suite» (13:47 e 21:47), che programma su Facebook e Instagram i 10 giorni successivi.

Regole (decisione di Riccardo del 23/12, 23:51: «un unico flusso»):
- le pagine stanno in `pagine.json` (ramo `uscite`): una pagina entra solo con `asset_id` pieno
  (le pagine senza Facebook e Instagram aspettano: basta scrivere l'asset_id quando Riccardo le crea;
  «sospesa» nella pagina = non entra niente finché non si toglie, tools/sospendi.py);
- un reel al giorno per pagina, all'ora della pagina, **nel primo giorno vuoto** da domani in poi (dal 27/12: prima si riempiono
  i buchi, mai prima di `dal`); mai la stessa rubrica il giorno prima o il giorno dopo, se si può;
- **doppie uscite secondo le scorte** (Riccardo, 27/12, 9:54): quando la pagina ha i prossimi PRIMA giorni coperti, le rubriche con
  un buon vantaggio (almeno VANTAGGIO reel tra quelli già in calendario e quelli pronti) escono anche a pranzo, finché ogni
  settimana ha DOPPI giorni con due uscite (Il weekend del giovedì e le partite del venerdì contano già). Se le scorte non
  bastano non si raddoppia niente: ogni reel va prima nei giorni vuoti. Le pagine aperte da meno di 14 giorni aspettano;
- **dal 29/12 (Riccardo): almeno 10 uscite a settimana** per le pagine aperte da 14 giorni o più: 7 giorni + DOPPI (3) giorni con due uscite, weekend
  e partite compresi; la scorta è di 20 reel per pagina (piano/scorte.json), quindi si raddoppia già con PRIMA (8) giorni coperti;
- **mai più di MASSIMO (3) reel della stessa rubrica nella stessa settimana**, da lunedì a domenica, doppie uscite comprese
  (Riccardo, 27/12, 10:07). È una regola che non si forza: se restano solo reel di una rubrica già a 3, il reel aspetta una
  settimana libera e il giorno resta vuoto finché non c'è un reel di un'altra rubrica;
- **Perché…? tassativi** (Riccardo, 29/12, 19:01 e 19:16): 2 per pagina dall'1 al 7/1, 3 in ogni settimana dopo. Si sistemano per primi, nella prima
  settimana che non li ha, in un giorno vuoto o come secondo post del giorno (anche nelle pagine giovani), mai in due giorni di fila se si può;
- entrano solo le consegne con esito «si» e il video; ordine: quello della consegna (`quando`);
- un reel già programmato a mano (per esempio la prima uscita del 24/12, in `programmazioni.json`) entra con la sua data;
- il video non si scarica: la riga del pacco punta allo stesso file della consegna (stesso oggetto git), quindi il
  repository non cresce. Una versione nuova dello stesso reel (rilavorazione) la porta raccogli.py come per le sei pagine.
"""
import datetime as dt, json, os, subprocess, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "produzione"))
import turno

RUBRICHE = {"chi-era": "Chi era?", "scritto-qui": "Scritto qui", "una-e-falsa": "Una è falsa", "il-quizzone": "Il Quizzone",
            "vip-del-quartiere": "I VIP del quartiere", "perche": "Perché…?", "dipinto-qui": "Dipinto qui", "il-weekend": "Il weekend"}
secco = os.environ.get("SECCO")
PRIMA, VANTAGGIO, DOPPI, MASSIMO = 8, 2, 3, 3   # giorni coperti prima di raddoppiare; reel di scorta per rubrica; giorni doppi a settimana
GIORNI_DOPPI = [1, 6, 2, 5, 0, 3, 4]        # martedì, domenica, mercoledì, sabato, lunedì, poi giovedì e venerdì (già doppi con weekend e partite)
SECONDA = {"acilia": "14:15", "roma-nord": "14:20"}   # ora della seconda uscita: quella del weekend in datati.csv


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
_D = list(csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "piano", "datati.csv"), encoding="utf8")))
SECONDA.update({r["quartiere"]: r["ora"] for r in _D if r["rubrica"] == "il-weekend"})
DATATI = {r["id"] for r in _D}  # Il weekend e Tutti al campo: hanno il loro giorno, li mette datati.py
Q = sys.argv[1:] or list(PAG)
nuove = 0
for q in Q:
    p = PAG.get(q)
    if not p:
        print(q, "non è in pagine.json"); continue
    if p.get("sospesa"):
        print(q, "sospesa:", p["sospesa"]); continue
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
            if (c.get("quando") or "") < p.get("solo_dopo", ""): continue   # reel fatti prima di un cambio (Eur Torrino: nome utente vecchio): entrano solo dopo il rimontaggio
            c["_video"] = f[:-5] + ".mp4"
            C.append(c)
    if os.environ.get("ANTICIPA"):   # i Perché…? già nel pacco ma non ancora su Meta si rimettono in fila dalla prima settimana che non li ha
        su = {k.split("|")[0] for k, v in PROG.items() if k.endswith("|" + q) and v.get("stato") == "programmato"}
        togli = [r for r in U if r["account"] == q and r["rubrica"] == "Perché…?" and r["id"] not in su and r["data"] > oggi.isoformat() and r["id"] + ".json" in T]
        for r in togli:
            U.remove(r); print("tolto dal", r["data"], q, r["id"])
            if not secco: g("update-index", "--force-remove", r["file"])
    gia = {r["id"] for r in U if r["account"] == q}
    pronti = sorted([c for c in C if c.get("esito") == "si" and c["_video"] in T and c["id"] not in gia and c["id"] not in DATATI], key=lambda c: c.get("quando", ""))
    righe = []
    # prima i reel già programmati a mano (con la loro data)
    for c in list(pronti):
        k = next((k for k in PROG if k.startswith(c["id"] + "|") and k.endswith("|" + q) and PROG[k].get("stato") == "programmato"), None)
        if k:
            righe.append((k.split("|")[1], c)); pronti.remove(c)
    NOME = lambda c: RUBRICHE.get(c["rubrica"], c["rubrica"])
    # che cosa c'è in ogni giorno (Il weekend e Tutti al campo sono in più: non occupano il giorno)
    G = {r["data"]: r["rubrica"] for r in sorted(U, key=lambda r: r["ora"]) if r["account"] == q and r["id"] not in DATATI and r["rubrica"] not in ("Il weekend", "Tutti al campo", "La schedina del quartiere")}
    G.update({d: NOME(c) for d, c in righe})
    primo = max(dt.date.fromisoformat(p.get("dal", oggi.isoformat())), oggi + dt.timedelta(1))
    ORE = {}   # (data) -> ore occupate, tutto compreso: serve per contare i giorni doppi e non sovrapporre
    for r in U:
        if r["account"] == q: ORE.setdefault(r["data"], set()).add(r["ora"])
    for r in _D:   # weekend e partite di questa pagina, anche se non ancora nel pacco: il loro posto è tenuto
        if r["quartiere"] == q: ORE.setdefault(r["data"], set()).add(r["ora"])
    datata = {(r["data"], r["ora"]) for r in _D if r["quartiere"] == q}
    def ORA(d): return SECONDA[q] if (d, p["ora"]) in datata and q in SECONDA else p["ora"]   # il venerdì sera delle partite: l'altro reel va a pranzo
    for d, c in righe: ORE.setdefault(d, set()).add(p["ora"])
    oggi_s = oggi.isoformat(); adulta = p.get("dal", "2026-11-01") <= (oggi - dt.timedelta(14)).isoformat()
    scorta = lambda R: sum(1 for d, r in G.items() if d > oggi_s and r == R) + sum(1 for c in pronti if NOME(c) == R) + sum(1 for d, _, r in doppie if r == R)
    doppie = []   # (data, consegna, rubrica) della seconda uscita
    lunedi = lambda g_: g_ - dt.timedelta(g_.weekday())
    def posto(d, R):   # c'è ancora posto per la rubrica R nella settimana di d?
        l_ = lunedi(d); dentro = lambda s_: l_ <= dt.date.fromisoformat(s_) < l_ + dt.timedelta(7)
        return sum(1 for r in U if r["account"] == q and r["rubrica"] == R and dentro(r["data"])) + sum(1 for d2, c2 in righe if NOME(c2) == R and dentro(d2)) + sum(1 for d2, _, r2 in doppie if r2 == R and dentro(d2)) < MASSIMO
    def lontano(d, R): return all(G.get((d + dt.timedelta(k)).isoformat()) != R and (k == 0 or not any(x == (d + dt.timedelta(k)).isoformat() and r == R for x, _, r in doppie)) for k in (-1, 0, 1))
    def metti_perche():   # i Perché…? prima di tutto il resto: 2 dall'1 al 7/1, poi 3 a settimana (da venerdì a giovedì), anche come secondo post del giorno
        QUANDO = lambda r: r["data"] if isinstance(r, dict) else r
        def quanti(a, z): return sum(1 for r in U if r["account"] == q and r["rubrica"] == "Perché…?" and a <= r["data"] <= z) + sum(1 for d, c in righe if c["rubrica"] == "perche" and a <= d <= z) + sum(1 for d, _, r in doppie if r == "Perché…?" and a <= d <= z)
        for a_, z_, serve in turno.finestre(oggi, 9):
            giorni = [d for d in (a_ + dt.timedelta(k) for k in (4, 1, 6, 2, 5, 3, 0)) if d >= max(primo, oggi + dt.timedelta(1))]   # martedì, sabato, giovedì, domenica, mercoledì, lunedì, venerdì
            while quanti(a_.isoformat(), z_.isoformat()) < serve:
                c = next((c for c in pronti if c["rubrica"] == "perche"), None)
                if c is None: return
                vuoto = lambda d: d.isoformat() not in G
                seconda = lambda d: bool(SECONDA.get(q)) and not vuoto(d) and len(ORE.get(d.isoformat(), ())) < 2 and SECONDA[q] not in ORE.get(d.isoformat(), ())
                scelta = next(((d, f is seconda) for f, stretto in ((vuoto, 1), (seconda, 1), (vuoto, 0), (seconda, 0)) for d in giorni if f(d) and G.get(d.isoformat()) != "Perché…?" and posto(d, "Perché…?") and (not stretto or lontano(d, "Perché…?"))), None)
                if not scelta: break
                d, due = scelta; pronti.remove(c)
                if due: doppie.append((d.isoformat(), c, "Perché…?")); ORE.setdefault(d.isoformat(), set()).add(SECONDA[q])
                else: righe.append((d.isoformat(), c)); G[d.isoformat()] = "Perché…?"; ORE.setdefault(d.isoformat(), set()).add(ORA(d.isoformat()))
    metti_perche()
    while pronti:
        giorno = primo
        while giorno.isoformat() in G: giorno += dt.timedelta(1)
        coperti = (giorno - primo).days
        if coperti >= PRIMA and adulta and SECONDA.get(q):   # c'è margine: prima un giorno doppio, se manca
            fatto = False
            for s_ in range(4):
                lun = primo - dt.timedelta(primo.weekday()) + dt.timedelta(7 * s_)
                sett = [lun + dt.timedelta(k) for k in range(7)]
                if sum(len(ORE.get(d.isoformat(), ())) >= 2 for d in sett) >= DOPPI: continue
                for k in GIORNI_DOPPI:
                    d = sett[k]
                    if d < primo + dt.timedelta(1) or d.isoformat() not in G or len(ORE.get(d.isoformat(), ())) >= 2 or SECONDA[q] in ORE.get(d.isoformat(), ()): continue
                    c = next((c for c in sorted(pronti, key=lambda c: -scorta(NOME(c))) if scorta(NOME(c)) >= VANTAGGIO and lontano(d, NOME(c)) and posto(d, NOME(c))), None)
                    if c:
                        pronti.remove(c); doppie.append((d.isoformat(), c, NOME(c))); ORE.setdefault(d.isoformat(), set()).add(SECONDA[q]); fatto = True; break
                if fatto: break
            if fatto: continue
        vicine = {G.get((giorno + dt.timedelta(k)).isoformat()) for k in (-1, 1)}
        d_, c = giorno, next((c for c in pronti if NOME(c) not in vicine and posto(giorno, NOME(c))), None)
        for severo in (True, False):   # niente di adatto: un altro giorno vuoto entro 8 settimane; poi si accetta la stessa rubrica del giorno vicino, mai più di 3 a settimana
            if c is not None: break
            for k in range(0, 57):
                g_ = giorno + dt.timedelta(k)
                if g_.isoformat() in G: continue
                vic = {G.get((g_ + dt.timedelta(j)).isoformat()) for j in (-1, 1)} if severo else ()
                c = next((c for c in pronti if NOME(c) not in vic and posto(g_, NOME(c))), None)
                if c is not None: d_ = g_; break
        if c is None:
            print("aspettano una settimana libera:", q, [c["id"] for c in pronti]); break
        pronti.remove(c)
        righe.append((d_.isoformat(), c)); G[d_.isoformat()] = NOME(c); ORE.setdefault(d_.isoformat(), set()).add(ORA(d_.isoformat()))
    righe = [(d, c, ORA(d)) for d, c in righe] + [(d, c, SECONDA[q]) for d, c, _ in doppie]
    for d, c, ora_ in sorted(righe, key=lambda x: (x[0], x[2])):
        r = {"data": d, "account": q, "asset_id": p["asset_id"], "ora": ora_, "id": c["id"],
             "rubrica": RUBRICHE.get(c["rubrica"], c["rubrica"]), "formato": "reel", "file": f"{d}/{q}--{c['id']}.mp4",
             "didascalia": c["didascalia"], "approvato_il": (c.get("quando") or oggi.isoformat())[:10], "variante": c.get("variante", "")}
        print("nel pacco:", d, ora_, q, c["id"], r["rubrica"], r["variante"])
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
