"""Stato unico delle pagine «da vicino»: una riga per ogni uscita (giorno × pagina × posto).

Scrive due file nella cartella --out-dir (nel repository: stato/):
  calendario.csv   una riga per uscita: data, pagina, posto, rubrica prevista, stato, contenuto
  STATO.md         il riassunto che legge la regia: anticipo per pagina, cosa approvare, cosa manca, scorta

Non decide niente e non sposta niente: mette insieme le fonti che esistono già.
  --uscite, --programmazioni   il pacco uscite (ramo `uscite` di questo repository)
  --piano                      lancio.json della pagina-coda (il Piano)
  --coda                       coda.json della pagina-coda (che cosa aspetta l'approvazione)
  --decisioni                  le decisioni di Riccardo: un file {id: {...}} oppure la cartella con un file per id
  --registro, --usciti         macchina/registro/registro.json e macchina/lavoro/usciti.json
  --soggetti                   (facoltativo) cartella con i file dati/<pagina>-chi-era.json e -vip.json della ricerca
  --regole                     stato/regole.json: settimana tipo, calcio, doppia uscita, obiettivi
  --programmazioni-db          (facoltativo) le programmazioni che il turno ha segnato nel database della pagina-coda
                               (collezione `programmazioni`, un documento per post con id, data, account, stato, quando,
                               nota): un file {chiave: {...}} oppure la cartella con un file per documento. Si sommano a
                               programmazioni.json, che il turno non riesce a scrivere nel repository.

Stati di una riga:
  uscito          giorno passato, post programmato
  programmato     già in Business Suite: esce da solo
  approvato       approvato da Riccardo e nel pacco, non ancora in Business Suite
  da_approvare    prodotto e passato dai revisori, aspetta il sì di Riccardo nella coda
  in_produzione   assegnato a quel giorno ma da finire o da correggere
  da_fare         posto senza contenuto
  attesa_dati     rubrica che aspetta i dati del giorno (calcio): si prepara a ridosso, non conta nell'anticipo
  saltato         giorno passato in cui non è uscito niente
  non_segnato     giorno passato, nel pacco ma senza la riga della programmazione

  python3 strumenti/stato.py --uscite … --programmazioni … --piano … --coda … --decisioni … \
      --registro macchina/registro/registro.json --usciti macchina/lavoro/usciti.json --out-dir stato
"""
import argparse, csv, datetime as dt, glob, json, os, re, unicodedata

GG = ["lun", "mar", "mer", "gio", "ven", "sab", "dom"]
RUBRICHE_ID = [  # prefisso dell'id → nome; i più lunghi prima
    ("quiz-una-e-falsa", "Una è falsa"), ("quiz-quizzone", "Il Quizzone"), ("tutti-al-campo", "Tutti al campo"),
    ("dipinto-qui", "Dipinto qui"), ("scritto-qui", "Scritto qui"), ("il-weekend", "Il weekend"),
    ("schedina", "La schedina del quartiere"), ("chi-era", "Chi era?"), ("perche", "Perché…?"), ("vip", "I VIP del quartiere"),
]
RUBRICHE_REG = {"vip-del-quartiere": "I VIP del quartiere", "chi-era": "Chi era?", "dipinto-qui": "Dipinto qui",
                "scritto-qui": "Scritto qui", "una-e-falsa": "Una è falsa", "il-quizzone": "Il Quizzone", "il-weekend": "Il weekend"}
STATI_REG = {"confermato": "approvato", "da confermare": "da_approvare", "da modificare": "in_produzione",
             "da valutare": "in_produzione", "materiali": "in_produzione", "cestino": "da_fare"}
ESITI = {"approva": "approvato", "modifica": "in_produzione", "boccia": "da_fare"}
NOMI_STATO = {"uscito": "uscito", "programmato": "programmato", "approvato": "approvato", "da_approvare": "da approvare",
              "in_produzione": "in produzione", "da_fare": "da fare", "attesa_dati": "aspetta i dati", "saltato": "saltato",
              "non_segnato": "non segnato"}
SIGLE = {"programmato": "P", "approvato": "A", "da_approvare": "c", "in_produzione": "m", "da_fare": "·", "attesa_dati": "~",
         "uscito": "U", "saltato": "x", "non_segnato": "?"}
MANUALE_FINO = dt.date(2026, 12, 6)  # fino a qui i post del Piano sono stati programmati a mano, prima del pacco


def rubrica_da_id(i):
    for k, nome in RUBRICHE_ID:
        if i.startswith(k):
            return nome
    return ""


def storia(i):
    return i[: -len("-carosello")] if i.endswith("-carosello") else i


def istante(s):
    """Data e ora in UTC da una stringa ISO; None se non si legge."""
    if not s:
        return None
    try:
        t = dt.datetime.fromisoformat(s.replace("Z", "+00:00"))
    except ValueError:
        return None
    return t if t.tzinfo else t.replace(tzinfo=dt.timezone.utc)


def data_piano(g):
    """«mar 8/12» → date; novembre e dicembre sono del 2026, il resto del 2027."""
    m = re.search(r"(\d{1,2})/(\d{1,2})", g)
    d, mo = int(m.group(1)), int(m.group(2))
    return dt.date(2026 if mo >= 11 else 2027, mo, d)


def prima_riga(t, n=80):
    r = next((x.strip() for x in (t or "").splitlines() if x.strip()), "")
    return r[:n] + ("…" if len(r) > n else "")


def corto(t, n=140):
    t = " ".join(str(t or "").split())
    return t[:n] + ("…" if len(t) > n else "")


def liscio(s):
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", " ", s).strip()


def leggi_decisioni(p):
    if not p or not os.path.exists(p):
        return {}
    if os.path.isdir(p):
        return {os.path.basename(f)[:-5]: json.load(open(f)) for f in glob.glob(os.path.join(p, "*.json"))}
    return json.load(open(p))


def gma(d):
    return f"{GG[d.weekday()]} {d.day}/{d.month}"


def main():
    a = argparse.ArgumentParser()
    for n in ("uscite", "programmazioni", "piano", "registro", "usciti"):
        a.add_argument("--" + n, required=True)
    a.add_argument("--coda", default=None)
    a.add_argument("--decisioni", default=None)
    a.add_argument("--soggetti", default=None)
    a.add_argument("--programmazioni-db", default=None)
    a.add_argument("--regole", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "stato", "regole.json"))
    a.add_argument("--out-dir", required=True)
    a.add_argument("--oggi", default=None)
    a.add_argument("--inizio", default="2026-12-01")
    a.add_argument("--giorni-avanti", type=int, default=45, help="fin dove arriva il calendario, in giorni da oggi")
    x = a.parse_args()

    ora = dt.datetime.now(dt.timezone(dt.timedelta(hours=1)))
    oggi = dt.date.fromisoformat(x.oggi) if x.oggi else ora.date()
    inizio = dt.date.fromisoformat(x.inizio)
    fine = oggi + dt.timedelta(days=x.giorni_avanti)
    fine += dt.timedelta(days=6 - fine.weekday())  # fino alla domenica

    regole = json.load(open(x.regole))
    uscite = json.load(open(x.uscite))
    prog = json.load(open(x.programmazioni))
    piano = json.load(open(x.piano))
    reg = json.load(open(x.registro))
    usciti = json.load(open(x.usciti))
    coda = json.load(open(x.coda)) if x.coda and os.path.exists(x.coda) else []
    dec = leggi_decisioni(x.decisioni)
    for d_ in leggi_decisioni(x.programmazioni_db).values():  # stessa forma: un documento per post
        if d_.get("id") and d_.get("data") and d_.get("account"):
            k = f'{d_["id"]}|{d_["data"]}|{d_["account"]}'
            if prog.get(k, {}).get("stato") != "programmato":
                prog[k] = {"stato": d_.get("stato", ""), "quando": d_.get("quando", ""), "nota": d_.get("nota", "")}

    pagine = regole["pagine"]
    ids_pagine = [p["id"] for p in pagine]
    tipo = regole["settimana_tipo"]
    tipo_da = dt.date.fromisoformat(tipo["da"])
    calcio = regole["calcio"]
    CALCIO = set(calcio["rubriche"])
    senza_calcio = set(calcio["senza_calcio"])
    doppia_dal = dt.date.fromisoformat(calcio["doppia_uscita_dal"])
    ferme = regole.get("non_in_produzione", {})
    ob = regole["obiettivi"]

    pacco = {}
    for u in uscite:
        pacco.setdefault((u["data"], u["account"]), []).append(u)
    slot_piano = {}
    for acc, v in piano.items():
        for g in v.get("giorni", []):
            slot_piano[(data_piano(g["giorno"]).isoformat(), acc)] = g
    in_coda = {c["id"]: c for c in coda}
    giorno_nel_pacco = {storia(u["id"]): u["data"] for u in uscite}

    usate = {storia(u["id"]) for u in uscite} | {storia(i) for i in usciti}
    for (d, acc), g in slot_piano.items():
        s = g.get("slot") or {}
        if s.get("id") and not g.get("chiusa") and dt.date.fromisoformat(d) <= MANUALE_FINO:
            usate.add(storia(s["id"]))

    def del_giro(scelte, d):
        return scelte[((d - tipo_da).days // 7) % len(scelte)]

    def stato_contenuto(i):
        """Stato di un contenuto che ha un giorno nel Piano ma non è nel pacco."""
        r, e = reg.get(i), dec.get(i)
        st, ultimo = None, None
        if r:
            st = STATI_REG.get(r.get("stato"), "in_produzione")
            ultimo = istante((r.get("storico") or [{}])[-1].get("quando"))
        if e and e.get("esito") in ESITI:
            q = istante(e.get("quando"))
            if st is None or (q and ultimo and q > ultimo):
                st = ESITI[e["esito"]]
        return st or ("da_approvare" if i in in_coda else "in_produzione")

    def titolo(i, altro=""):
        t = (reg.get(i) or {}).get("titolo") or (in_coda.get(i) or {}).get("titolo") or altro or ""
        if i and liscio(t) == liscio(i):  # il titolo è solo l'id con gli spazi: se ne ricava uno leggibile
            resto = i
            for k, _ in RUBRICHE_ID:
                if resto.startswith(k + "-"):
                    resto = resto[len(k) + 1:]
                    break
            for acc_ in sorted(piano, key=len, reverse=True):
                if resto.startswith(acc_ + "-"):
                    resto = resto[len(acc_) + 1:]
                    break
            resto = re.sub(r"^\d+-", "", resto).replace("-", " ")
            t = resto.title() if i.startswith(("vip", "dipinto-qui")) else resto.capitalize()
        return corto(t, 80)

    righe = []
    d = inizio
    while d <= fine:
        iso, wd = d.isoformat(), d.weekday()
        passato = d < oggi
        rub_calcio = {1: "La schedina del quartiere", 4: "Tutti al campo"}.get(wd)
        si_gioca = bool(rub_calcio) and d >= tipo_da and iso not in senza_calcio
        doppia = si_gioca and d >= doppia_dal
        for p in pagine:
            acc = p["id"]
            g = slot_piano.get((iso, acc))
            del_giorno = []

            def riga(posto, ora_, prevista, stato, i="", rub="", tit="", nota=""):
                del_giorno.append({"data": iso, "giorno": GG[wd], "pagina": acc, "posto": posto, "ora": ora_,
                                   "rubrica_prevista": prevista, "stato": stato, "id": i,
                                   "rubrica": rub or (rubrica_da_id(i) if i else ""), "titolo": tit, "nota": corto(nota)})

            # che cosa è previsto per il posto principale (o per la riserva, nei giorni di doppia uscita)
            if doppia:
                prevista = del_giro(calcio["riserva"][GG[wd]], d)
            elif g and g.get("rubrica_giorno"):
                prevista = g["rubrica_giorno"]
            elif d >= tipo_da:
                prevista = del_giro(tipo[GG[wd]], d)
                if prevista in CALCIO:
                    prevista = "scorta (niente calcio)"
            else:
                prevista = ""
            if prevista in ferme:
                prevista = f"scorta (al posto di {prevista})"

            # 1. ciò che è nel pacco
            coperti = set()
            for u in sorted(pacco.get((iso, acc), []), key=lambda r: r.get("ora", "")):
                rub = u.get("rubrica") or rubrica_da_id(u["id"])
                posto = "calcio" if rub in CALCIO else ("riserva" if doppia else "principale")
                pr = prog.get(f'{u["id"]}|{iso}|{acc}', {})
                if pr.get("stato") == "programmato":
                    st = "uscito" if passato else "programmato"
                elif pr.get("stato") == "errore":
                    st = "in_produzione"
                else:
                    st = "non_segnato" if passato else "approvato"
                nota = "errore del turno di programmazione: " + pr.get("nota", "") if pr.get("stato") == "errore" else ""
                riga(posto, u.get("ora", p["ora"]), rub if posto == "calcio" else prevista, st, u["id"], rub,
                     titolo(u["id"], prima_riga(u.get("didascalia"))), nota)
                coperti.add((posto, rub) if posto == "calcio" else posto)

            # 2. uscite in più decise per un giorno (regole: uscite_extra)
            for e in regole.get("uscite_extra", []):
                if e["data"] == iso and (e["slot"], e["rubrica"]) not in coperti:
                    riga(e["slot"], p.get(e["ora"], e["ora"]), e["rubrica"], "saltato" if passato else e.get("stato", "attesa_dati"),
                         rub=e["rubrica"], nota=e.get("nota", ""))
                    coperti.add((e["slot"], e["rubrica"]))

            # 3. i posti previsti che il pacco non copre
            if si_gioca and ("calcio", rub_calcio) not in coperti:
                ora_ = p["ora_schedina"] if wd == 1 else p["ora"]
                riga("calcio", ora_, rub_calcio, "saltato" if passato else "attesa_dati", rub=rub_calcio,
                     nota=regole.get("note_giorno", {}).get(iso, "") if passato else "si prepara a ridosso, con i dati LND")
            posto = "riserva" if doppia else ("principale" if not si_gioca else None)
            if posto and posto not in coperti:
                ora_ = p["ora_seconda_uscita"] if (doppia and wd == 4) else p["ora"]
                s = (g or {}).get("slot") or {}
                altrove = giorno_nel_pacco.get(storia(s.get("id") or ""))
                if altrove:  # il contenuto del Piano è nel pacco in un altro giorno: qui non c'è più
                    riga(posto, ora_, prevista, "saltato" if passato else "da_fare",
                         nota=f"il contenuto del Piano ({s['id']}) è nel pacco il {gma(dt.date.fromisoformat(altrove))}")
                elif g and not g.get("chiusa") and s.get("id"):
                    i = s["id"]
                    if passato:
                        st, nota = ("uscito", "programmato a mano") if d <= MANUALE_FINO else ("saltato", "nel Piano, mai entrato nel pacco")
                    else:
                        st = stato_contenuto(i)
                        c = in_coda.get(i) or {}
                        nota = {"approvato": "approvato ma non ancora nel pacco", "da_approvare": "in coda, aspetta il sì di Riccardo",
                                "in_produzione": "da correggere prima di tornare in coda", "da_fare": "bocciato: serve altro"}[st]
                        if "otto soglia" in (c.get("sottotitolo") or ""):
                            nota += "; sotto la soglia dei revisori"
                    riga(posto, ora_, prevista, st, i, s.get("rubrica_nome") or rubrica_da_id(i), titolo(i, s.get("titolo")), nota)
                elif d >= max(tipo_da, MANUALE_FINO + dt.timedelta(days=1)) or (g and not g.get("chiusa")):
                    nota = regole.get("note_giorno", {}).get(iso, "")
                    if not nota and prevista.startswith("scorta (al posto di"):
                        nota = next(iter(ferme.values()), "")
                    riga(posto, ora_, prevista, "saltato" if passato else "da_fare", nota=nota)
            righe.extend(del_giorno)
        d += dt.timedelta(days=1)

    os.makedirs(x.out_dir, exist_ok=True)
    campi = ["data", "giorno", "pagina", "posto", "ora", "rubrica_prevista", "stato", "id", "rubrica", "titolo", "nota"]
    with open(os.path.join(x.out_dir, "calendario.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=campi, lineterminator="\n")
        w.writeheader()
        w.writerows(righe)

    # ── anticipo per pagina ────────────────────────────────────────────────────────────────────
    domani = oggi + dt.timedelta(days=1)
    per = {}
    for r in righe:
        per.setdefault(r["pagina"], {}).setdefault(r["data"], []).append(r)

    def fino(acc, buoni):
        """Ultimo giorno, da domani, fino al quale ogni uscita che si può preparare prima è in uno stato «buono».
        Le uscite del calcio aspettano i dati del giorno e non contano."""
        ultimo, g = None, domani
        while g <= fine:
            rr = [r for r in per[acc].get(g.isoformat(), []) if r["posto"] != "calcio"]
            if any(r["stato"] not in buoni for r in rr):
                break
            ultimo, g = g, g + dt.timedelta(days=1)
        return ultimo

    def conta(da, a_, filtro=lambda r: True):
        c = {}
        for r in righe:
            if da.isoformat() <= r["data"] <= a_.isoformat() and filtro(r):
                c[r["stato"]] = c.get(r["stato"], 0) + 1
        return c

    anticipo = {}
    for acc in ids_pagine:
        v = {}
        for nome, buoni in (("programmato", {"programmato"}), ("approvato", {"programmato", "approvato"}),
                            ("con_coda", {"programmato", "approvato", "da_approvare"})):
            u = fino(acc, buoni)
            v[nome] = (u, (u - oggi).days if u else 0)
        anticipo[acc] = v

    f7, f28 = oggi + dt.timedelta(days=ob["caricamento_giorni"]), oggi + dt.timedelta(days=ob["scorta_giorni"])
    futuro = [r for r in righe if r["data"] >= domani.isoformat()]
    da_fare = [r for r in futuro if r["stato"] == "da_fare" and r["data"] <= f28.isoformat()]
    da_approvare = [r for r in futuro if r["stato"] == "da_approvare"]
    in_prod = [r for r in futuro if r["stato"] == "in_produzione"]
    non_progr = [r for r in futuro if r["stato"] == "approvato" and r["data"] <= f7.isoformat()]
    calcio_vicino = [r for r in futuro if r["posto"] == "calcio" and r["stato"] != "programmato" and r["data"] <= f7.isoformat()]

    # ── scorta: contenuti pronti che non hanno ancora un giorno ────────────────────────────────
    nel_cal = {storia(r["id"]) for r in righe if r["id"]}
    scorta = {acc: {"liberi": [], "da_approvare": [], "da_correggere": []} for acc in ids_pagine}
    for i, v in reg.items():
        if v.get("account") not in scorta or v.get("formato") != "reel" or storia(i) in usate or storia(i) in nel_cal:
            continue
        voce = {"confermato": "liberi", "da confermare": "da_approvare", "da modificare": "da_correggere"}.get(v.get("stato"))
        if voce:
            scorta[v["account"]][voce].append((RUBRICHE_REG.get(v.get("rubrica"), v.get("rubrica", "")), i))

    soggetti = {}
    if x.soggetti:
        for acc in ids_pagine:
            gia = " | ".join(liscio((v.get("titolo") or "") + " " + i) for i, v in reg.items() if v.get("account") == acc)
            for rub in ("chi-era", "vip"):
                f = os.path.join(x.soggetti, f"{acc}-{rub}.json")
                if not os.path.exists(f):
                    continue
                n = sec = 0
                schede = json.load(open(f))
                senza_zona = rub == "chi-era" and all(s.get("nel_quartiere") is None for s in schede)
                for s in schede:
                    if not str(s.get("verifica", "")).startswith("confermato") or s.get("nel_quartiere") is False:
                        continue
                    chiave = liscio(s.get("via")) if rub == "chi-era" else liscio(re.sub(r"\(.*?\)", "", s.get("persona") or ""))
                    if chiave and chiave in gia:
                        continue
                    if s.get("secondaria"):
                        sec += 1      # zona secondaria (Borgo per Prati): al massimo una puntata su quattro
                    else:
                        n += 1
                soggetti[(acc, rub)] = (f"fino a {n}" if senza_zona else n) if not sec else \
                    f"{n} + {sec} nelle zone secondarie (al massimo 1 su 4)"

    # Chi era?: storie del centro e delle zone secondarie, quota e mesi coperti (strumenti/quote_zone.py, regole del 18/12)
    quote = {}
    if x.soggetti:
        import sys as _sys
        _sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import quote_zone
        quote = quote_zone.calcola(x.soggetti, x.registro)
        for acc, q in quote.items():
            soggetti[(acc, "chi-era")] = (f"{q['centro']} centro + {q['secondarie']} secondarie · "
                                          f"quota {q['quota']} · {q['mesi']} mesi a 2 a settimana")
        json.dump(quote, open(os.path.join(x.out_dir, "chi-era-quote.json"), "w"), ensure_ascii=False, indent=1)

    # ── STATO.md ───────────────────────────────────────────────────────────────────────────────
    nomi = {p["id"]: p["nome"] for p in pagine}
    L = []
    w = L.append
    w("# Stato «da vicino»")
    w("")
    quando = f"Aggiornato {gma(oggi)} alle {ora.strftime('%H:%M')}" if oggi == ora.date() else \
        f"Generato {gma(ora.date())} alle {ora.strftime('%H:%M')}, calcolato come se fosse {gma(oggi)}"
    w(quando + ". File generato da `strumenti/stato.py`: non si corregge a mano. "
      "Le righe complete sono in `calendario.csv`, le regole in `regole.json`.")
    w("")
    avvisi = list(regole.get("avvisi", []))
    for acc, q in quote.items():
        if q["mesi"] < quote_zone.MESI_MINIMI:
            avvisi.append(f"Chi era? {acc}: storie per {q['mesi']} mesi anche con la quota massima ({q['quota']}): "
                          f"serve un ripasso della ricerca sulle vie del centro.")
    if avvisi:
        w("## Avvisi")
        w("")
        for t in avvisi:
            w("- " + t)
        w("")
    w("## Anticipo, pagina per pagina")
    w("")
    w(f"Obiettivi: post **programmati** per i prossimi {ob['caricamento_giorni']} giorni, contenuti **approvati** per i prossimi "
      f"{ob['scorta_giorni']}. Il calcio aspetta i dati del giorno e non conta.")
    w("")
    w(f"| Pagina | Programmato fino a | Approvato fino a | Con ciò che è in coda | Da fare entro {f28.day}/{f28.month} |")
    w("|---|---|---|---|---|")
    for acc in ids_pagine:
        v = anticipo[acc]

        def cella(k, ob_):
            u, n = v[k]
            return f"{gma(u)} · {n} g su {ob_}" if u else f"niente · 0 g su {ob_}"
        u, n = v["con_coda"]
        w(f"| {nomi[acc]} | {cella('programmato', ob['caricamento_giorni'])} | {cella('approvato', ob['scorta_giorni'])} | "
          f"{gma(u) + ' · ' + str(n) + ' g' if u else 'niente'} | {sum(1 for r in da_fare if r['pagina'] == acc)} |")
    w("")
    tot7 = conta(domani, f7, lambda r: r["posto"] != "calcio")
    tot28 = conta(domani, f28, lambda r: r["posto"] != "calcio")
    w(f"Prossimi {ob['caricamento_giorni']} giorni, tutte le pagine: " + ", ".join(f"{n} {NOMI_STATO[s]}" for s, n in sorted(tot7.items(), key=lambda kv: -kv[1])) + ".")
    w(f"Prossimi {ob['scorta_giorni']} giorni: " + ", ".join(f"{n} {NOMI_STATO[s]}" for s, n in sorted(tot28.items(), key=lambda kv: -kv[1])) + ".")
    w("")

    w("## Le prossime tre settimane")
    w("")
    w("P programmato · A approvato, nel pacco · c in coda da approvare · m in produzione · ~ aspetta i dati · · da fare. Due sigle = due uscite nello stesso giorno.")
    w("")
    w("| Giorno | " + " | ".join(nomi[a_] for a_ in ids_pagine) + " |")
    w("|---|" + "---|" * len(ids_pagine))
    g = oggi
    while g <= min(fine, oggi + dt.timedelta(days=20)):
        celle = []
        for acc in ids_pagine:
            rr = sorted(per[acc].get(g.isoformat(), []), key=lambda r: r["ora"])
            celle.append(" + ".join(f"{SIGLE[r['stato']]} {r['rubrica'] or r['rubrica_prevista']}" for r in rr) or "—")
        w(f"| {'**oggi** ' if g == oggi else ''}{gma(g)} | " + " | ".join(celle) + " |")
        g += dt.timedelta(days=1)
    w("")

    w("## Che cosa serve da Riccardo")
    w("")
    if da_approvare:
        w(f"**{len(da_approvare)} contenuti in coda da approvare** (pagina-coda), in ordine di uscita:")
        w("")
        for r in sorted(da_approvare, key=lambda r: (r["data"], ids_pagine.index(r["pagina"]))):
            gg = dt.date.fromisoformat(r["data"])
            w(f"- {gma(gg)} · {nomi[r['pagina']]} · {r['rubrica']} · {r['titolo']}" + (" · ⚠ sotto soglia" if "soglia" in r["nota"] else ""))
    else:
        w("Niente in coda da approvare.")
    w("")
    if non_progr:
        gg = sorted({r["data"] for r in non_progr})
        w(f"**{len(non_progr)} post approvati e non ancora in Business Suite** nei prossimi {ob['caricamento_giorni']} giorni "
          f"({', '.join(gma(dt.date.fromisoformat(d_)) for d_ in gg)}): li programma il turno, che oggi guarda solo 3 giorni avanti.")
        w("")
    if calcio_vicino:
        w("**Calcio dei prossimi giorni, da approvare appena pronto:** " + "; ".join(sorted({
            f"{gma(dt.date.fromisoformat(r['data']))} {r['rubrica']} ({NOMI_STATO[r['stato']]})" for r in calcio_vicino},
            key=lambda t: t)) + ".")
        w("")
    in_prod = [r for r in in_prod if r["posto"] != "calcio"]
    if in_prod:
        w(f"**{len(in_prod)} in produzione:** " + "; ".join(
            f"{gma(dt.date.fromisoformat(r['data']))} {nomi[r['pagina']]} {r['rubrica']}" for r in sorted(in_prod, key=lambda r: r["data"])[:12]) + ".")
        w("")

    w(f"## Che cosa manca fino a {gma(f28)}")
    w("")
    w(f"**{len(da_fare)} uscite senza contenuto** nei prossimi {ob['scorta_giorni']} giorni.")
    w("")
    rubs = sorted({r["rubrica_prevista"] for r in da_fare})
    if da_fare:
        w("| Pagina | Primo giorno vuoto | " + " | ".join(rubs) + " | Totale |")
        w("|---|---|" + "---|" * (len(rubs) + 1))
        for acc in ids_pagine:
            rr = [r for r in da_fare if r["pagina"] == acc]
            primo = gma(dt.date.fromisoformat(min(r["data"] for r in rr))) if rr else "—"
            w(f"| {nomi[acc]} | {primo} | " + " | ".join(str(sum(1 for r in rr if r["rubrica_prevista"] == rb) or "") for rb in rubs) + f" | {len(rr)} |")
        w("| **Totale** | | " + " | ".join(str(sum(1 for r in da_fare if r["rubrica_prevista"] == rb)) for rb in rubs) + f" | **{len(da_fare)}** |")
        w("")
        w("La rubrica è quella prevista per il giorno. «scorta» vuol dire una rubrica di scorta qualsiasi, purché diversa dal giorno prima e dal giorno dopo.")
    w("")

    w("## Scorta: contenuti pronti senza un giorno")
    w("")
    w("| Pagina | Approvati liberi | Da approvare | Da correggere | Soggetti verificati, Chi era? | Soggetti verificati, VIP |")
    w("|---|---|---|---|---|---|")
    for acc in ids_pagine:
        s = scorta[acc]
        w(f"| {nomi[acc]} | {len(s['liberi'])} | {len(s['da_approvare'])} | {len(s['da_correggere'])} | "
          f"{soggetti.get((acc, 'chi-era'), '—')} | {soggetti.get((acc, 'vip'), '—')} |")
    w("")
    liberi = [(acc, rb, i) for acc in ids_pagine for rb, i in scorta[acc]["liberi"]]
    if liberi:
        w("Approvati liberi: " + "; ".join(f"{nomi[acc]} · {rb} · `{i}`" for acc, rb, i in liberi) + ".")
        w("")
    w("«Da correggere» sono reel già fatti che i revisori o Riccardo hanno rimandato indietro. I soggetti sono le schede della ricerca "
      "(pagina «Soggetti da vicino») confermate e non ancora diventate un reel: dicono quanta materia c'è, non quanti reel sono pronti. "
      "«Fino a» dove la ricerca non ha ancora segnato quali vie sono dentro il quartiere.")
    w("")

    w("## Regole in vigore")
    w("")
    w("- Settimana tipo: " + "; ".join(f"{k} {' / '.join(tipo[k])}" for k in GG) + ".")
    w(f"- Calcio fermo nei giorni {', '.join(gma(dt.date.fromisoformat(s)) for s in sorted(senza_calcio))}: esce una rubrica di scorta.")
    w(f"- Doppia uscita nei giorni del calcio da {gma(doppia_dal)}: il calcio più una riserva programmata in anticipo "
      f"(martedì {' / '.join(calcio['riserva']['mar'])} all'ora solita; venerdì {' / '.join(calcio['riserva']['ven'])} alle {pagine[0]['ora_seconda_uscita']}). "
      "La riserva esce anche quando il calcio arriva in tempo.")
    for k, v in ferme.items():
        w(f"- {k}: {v}.")
    w("")
    w("## Come si aggiorna")
    w("")
    w("1. Pacco: clone leggero del ramo `uscite` (`uscite.json`, `programmazioni.json`).")
    w("2. Pagina-coda (slug `4a9fe448-ca84-4594-b040-d718f1572d72`): file `lancio.json` e `coda.json`, collezione `decisioni` del suo database.")
    w("3. `python3 strumenti/stato.py --uscite … --programmazioni … --piano lancio.json --coda coda.json --decisioni <cartella o file> "
      "--registro macchina/registro/registro.json --usciti macchina/lavoro/usciti.json --out-dir stato` "
      "(con `--soggetti <cartella dati della pagina «Soggetti da vicino»>` per le ultime due colonne della scorta).")
    w("4. Commit di `stato/calendario.csv` e `stato/STATO.md` sul ramo `main`.")
    w("")
    open(os.path.join(x.out_dir, "STATO.md"), "w", encoding="utf-8").write("\n".join(L))

    print(json.dumps({
        "righe": len(righe), "oggi": oggi.isoformat(), "fine": fine.isoformat(),
        "anticipo": {acc: {k: [u.isoformat() if u else None, n] for k, (u, n) in v.items()} for acc, v in anticipo.items()},
        "prossimi_7": tot7, "prossimi_28": tot28, "da_approvare": len(da_approvare), "da_fare_28": len(da_fare),
        "approvati_non_programmati_7": len(non_progr),
        "scorta_libera": {acc: len(scorta[acc]["liberi"]) for acc in ids_pagine},
    }, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
