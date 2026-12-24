"""Calendario «da vicino»: compone calendario.json per la pagina «Calendario da vicino».

Unisce quattro fonti e dà a ogni casella (giorno × pagina) uno stato:
  uscito         giorno passato, post programmato o pubblicato
  programmato    già in Business Suite (programmazioni.json, o a mano fino a --manuale-fino)
  errore         il turno ha provato e non ci è riuscito (programmazioni.json)
  pronto         nel pacco uscite: approvato, file pronti, non ancora programmato
  approvato      approvato da Riccardo nella coda ma non ancora nel pacco
  da_modificare  Riccardo ha chiesto una modifica (con la sua nota)
  da_approvare   nel Piano, senza decisione
  previsto       dal --settimana-da in poi: la rubrica della settimana tipo, contenuto non ancora fatto
  bocciato       bocciato: il giorno va coperto con altro
  vuoto          niente previsto

  python3 calendario.py --uscite uscite.json --programmazioni programmazioni.json \
      --piano lancio.json --decisioni decisioni.json --out calendario.json [--oggi AAAA-MM-GG]

decisioni.json: {"<id>": {"esito": "approva|modifica|boccia", "nota": "...", "quando": "..."}} per gli id
del Piano che non sono nel pacco (e, per un carosello, anche per l'id del reel della stessa storia).
"""
import argparse, datetime as dt, json, os, re

PAGINE = [  # ordine e orari come nel registro delle programmazioni (3/12)
    ("prati", "Prati", "#8E3B46", "18:30"),
    ("ostia", "Ostia", "#1F6E9C", "18:35"),
    ("monteverde", "Monteverde", "#2F6B45", "18:40"),
    ("garbatella", "Garbatella", "#84406F", "18:45"),
    ("centocelle", "Centocelle", "#6A4C8C", "18:50"),
    ("montesacro", "Montesacro", "#4F6B3A", "18:55"),
]
# pagine nuove (dal 24/12, «un unico flusso»): nome e colore del kit degli account; compaiono quando hanno post nel pacco
NUOVE = {
    "pietralata": ("Pietralata", "#A1462F"), "torre-angela": ("Torre Angela", "#A05520"),
    "trieste-salario": ("Trieste-Salario", "#2F5D8A"), "marconi": ("Marconi", "#7E5A2E"),
    "primavalle": ("Primavalle", "#9C3F5E"), "cinecitta": ("Cinecittà", "#23434F"), "aurelio": ("Aurelio", "#7F6219"),
    "cassia": ("Cassia", "#4B4F7A"), "torrino": ("Torrino", "#3B7366"),
}
RUBRICHE = {
    "chi-era": "Chi era?", "dipinto-qui": "Dipinto qui", "scritto-qui": "Scritto qui", "vip": "I VIP del quartiere",
    "quiz-quizzone": "Il Quizzone", "quiz-una-e-falsa": "Una è falsa", "il-weekend": "Il weekend",
    "tutti-al-campo": "Tutti al campo", "schedina": "La schedina del quartiere",
}


# Settimana tipo (regia, sezione 6, decisa il 4/12): un'uscita al giorno per pagina, dal 14/12.
# Lunedì e domenica alternano a settimane: la prima settimana (14-20/12) Una è falsa e Dipinto qui,
# perché lunedì 7/12 è uscito Il Quizzone e domenica 13/12 Scritto qui.
SETTIMANA_TIPO = {
    0: ("Una è falsa", "Il Quizzone"),
    1: ("La schedina del quartiere",),
    2: ("Chi era?",),
    3: ("Il weekend",),
    4: ("Tutti al campo",),
    5: ("I VIP del quartiere",),
    6: ("Dipinto qui", "Scritto qui"),
}
# Avvisi per giorno, mostrati in evidenza su ogni casella di quel giorno (decisioni della regia non ancora nel pacco).
AVVISI = {
    "2026-12-11": "Tocca a Tutti al campo (partite del 12-13/12): lo prepara la chat del calcio giovedì 10/12. I post di questo giorno sono passati a sabato 19/12; quelli già programmati in Business Suite vanno cancellati.",
    "2026-12-15": "Prima La schedina (risultati del 12-14/12): la prepara la chat del calcio martedì mattina, uscita dalle 15:00.",
}
# Giorni del Piano che la regia ha dato a un'altra rubrica (decisione di Riccardo): il Piano di quel giorno non vale più.
RUBRICA_GIORNO = {"2026-12-11": "Tutti al campo"}
NOTA_CALCIO = "Se si gioca: nella pausa invernale della LND o se nel quartiere non ci sono partite, una rubrica di scorta."


def previsto(d, da, idx_pagina, ora):
    giro = (d - da).days // 7
    scelta = SETTIMANA_TIPO[d.weekday()]
    rub = scelta[giro % len(scelta)]
    c = {"stato": "previsto", "rubrica": rub, "ora": ora}
    if rub == "La schedina del quartiere":  # il pomeriggio, stesso ordine delle pagine dalle 15:00
        c["ora"] = f"15:{5 * idx_pagina:02d}" if idx_pagina < 12 else f"16:{5 * (idx_pagina - 12):02d}"
    if rub in ("La schedina del quartiere", "Tutti al campo"):
        c["nota"] = NOTA_CALCIO
    return c


def rubrica_da_id(i):
    for k in sorted(RUBRICHE, key=len, reverse=True):
        if i.startswith(k):
            return RUBRICHE[k]
    return ""


def titolo_da_didascalia(t):
    riga = next((r.strip() for r in (t or "").splitlines() if r.strip()), "")
    return riga[:90] + ("…" if len(riga) > 90 else "")


def data_piano(g, anno_rif):
    """«mar 8/12» → date; l'anno è quello di riferimento, +1 se il mese è prima di novembre (gennaio)."""
    m = re.search(r"(\d{1,2})/(\d{1,2})", g)
    d, mo = int(m.group(1)), int(m.group(2))
    anno = anno_rif + 1 if mo < 11 and anno_rif == 2026 else anno_rif
    return dt.date(anno, mo, d)


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--uscite", required=True)
    a.add_argument("--programmazioni", required=True)
    a.add_argument("--piano", required=True)
    a.add_argument("--decisioni", default=None)
    a.add_argument("--out", default=None)
    a.add_argument("--elenca-decisioni", action="store_true",
                   help="stampa solo gli id del Piano (da oggi) che non sono nel pacco, più i reel delle stesse storie: sono le decisioni da leggere")
    a.add_argument("--oggi", default=None)
    a.add_argument("--manuale-fino", default="2026-12-06", help="fino a questa data i post del Piano sono stati programmati a mano")
    a.add_argument("--inizio", default="2026-12-01")
    a.add_argument("--fine", default=None, help="di default l'ultimo giorno del Piano (18/12: il Piano si allunga da solo)")
    a.add_argument("--settimana-da", default="2026-12-14", help="da questa data le caselle senza contenuto prendono la rubrica della settimana tipo")
    x = a.parse_args()

    oggi = dt.date.fromisoformat(x.oggi) if x.oggi else dt.datetime.now(dt.timezone(dt.timedelta(hours=1))).date()
    manuale = dt.date.fromisoformat(x.manuale_fino)
    inizio = dt.date.fromisoformat(x.inizio)
    settimana_da = dt.date.fromisoformat(x.settimana_da)
    uscite = json.load(open(x.uscite))
    prog = json.load(open(x.programmazioni))
    piano = json.load(open(x.piano))
    dec = json.load(open(x.decisioni)) if x.decisioni and os.path.exists(x.decisioni) else {}
    fine = dt.date.fromisoformat(x.fine) if x.fine else max(data_piano(g["giorno"], 2026) for v in piano.values() for g in v.get("giorni", []))

    pagine = list(PAGINE)
    note = {p[0] for p in pagine}
    for u in uscite:  # account nuovi (gennaio): compaiono da soli
        if u["account"] not in note:
            note.add(u["account"])
            nome, col = NUOVE.get(u["account"], (u["account"].replace("-", " ").title(), "#555555"))
            pagine.append((u["account"], nome, col, u.get("ora", "18:30")))
    pagine = pagine[:len(PAGINE)] + sorted(pagine[len(PAGINE):], key=lambda p: p[3])  # le nuove in ordine di ora

    # 18/12: dall'8/1 i giorni del calcio hanno due uscite per pagina; la seconda è la casella del Piano con "seconda": true
    seconde_id = {}
    for acc_, v_ in piano.items():
        for g_ in v_.get("giorni", []):
            if g_.get("seconda") and (g_.get("slot") or {}).get("id"):
                seconde_id[(data_piano(g_["giorno"], 2026).isoformat(), acc_)] = g_["slot"]["id"]
    pacco, pacco2, per_k = {}, {}, {}
    for u in uscite:
        per_k.setdefault((u["data"], u["account"]), []).append(u)
    CALCIO_R = ("Tutti al campo", "La schedina del quartiere")
    for k_, righe_ in per_k.items():
        sec = next((u for u in righe_ if u["id"] == seconde_id.get(k_)), None)
        if sec is None and len(righe_) > 1:   # due righe senza seconda casella nel Piano: la seconda è quella che non è del calcio
            sec = next((u for u in righe_ if u.get("rubrica") not in CALCIO_R), righe_[-1])
        if sec is not None:
            pacco2[k_] = sec
        resto_ = [u for u in righe_ if u is not sec]
        if resto_:
            pacco[k_] = resto_[0]
    in_bs = {}  # (data, account) -> id programmati in Business Suite secondo programmazioni.json
    for kk, vv in prog.items():
        if vv.get("stato") == "programmato" and kk.count("|") == 2:
            i_, d_, a_ = kk.split("|")
            in_bs.setdefault((d_, a_), []).append(i_)
    slot, slot2 = {}, {}
    online = {}
    for acc, v in piano.items():
        online[acc] = v.get("online_dal")
        for g in v.get("giorni", []):
            d = data_piano(g["giorno"], 2026)
            if g.get("seconda"):
                slot2[(d.isoformat(), acc)] = g
            else:
                slot[(d.isoformat(), acc)] = g

    if x.elenca_decisioni:
        ids = []
        for (data, acc), g in [(k, v) for k, v in slot.items()] + [(k, v) for k, v in slot2.items()]:
            s = g.get("slot") or {}
            nel_pacco = (pacco2 if g.get("seconda") else pacco).get((data, acc), {}).get("id") == s.get("id")
            if acc in note and data not in RUBRICA_GIORNO and data >= max(oggi, manuale + dt.timedelta(days=1)).isoformat() and not g.get("chiusa") and s.get("id") and not nel_pacco:
                ids.append(s["id"])
                if s["id"].endswith("-carosello"):
                    ids.append(s["id"][: -len("-carosello")])
        print(json.dumps(sorted(set(ids))))
        return

    def casella(d, acc, ora, n_pag, u, g, prevedi):
        """Una casella (giorno × pagina × uscita): dal pacco, poi dal Piano, poi dalla settimana tipo."""
        c = {"stato": "vuoto"}
        if u:
            p = prog.get(f'{u["id"]}|{u["data"]}|{acc}', {})
            st = {"programmato": "programmato", "errore": "errore"}.get(p.get("stato"), "pronto")
            if d < oggi and st == "programmato":
                st = "uscito"
            c = {"stato": st, "id": u["id"], "rubrica": u.get("rubrica") or rubrica_da_id(u["id"]), "formato": u.get("formato", ""),
                 "titolo": titolo_da_didascalia(u.get("didascalia")), "ora": u.get("ora", ora)}
            if p.get("nota"):
                c["nota"] = p["nota"]
        elif prevedi and d.isoformat() in RUBRICA_GIORNO:
            c = {"stato": "previsto", "rubrica": RUBRICA_GIORNO[d.isoformat()], "ora": ora}
        elif g is not None and not g.get("chiusa"):
            s = g.get("slot") or {}
            ora_g = g.get("ora") or ora
            if s.get("id"):
                c = {"id": s["id"], "rubrica": s.get("rubrica_nome") or rubrica_da_id(s["id"]), "formato": s.get("formato", ""),
                     "titolo": s.get("titolo", ""), "ora": ora_g}
                if d <= manuale:
                    c["stato"] = "uscito" if d < oggi else "programmato"
                    c["nota"] = "programmato a mano"
                else:
                    e = dec.get(s["id"], {})
                    c["stato"] = {"approva": "approvato", "modifica": "da_modificare", "boccia": "bocciato"}.get(e.get("esito"), "da_approvare")
                    if e.get("nota"):
                        c["nota"] = e["nota"]
                    base = s["id"][: -len("-carosello")] if s["id"].endswith("-carosello") else None
                    if base and dec.get(base, {}).get("esito") == "approva" and c["stato"] != "approvato":
                        c["alternativa"] = "reel della stessa storia già approvato"
            elif g.get("seconda"):
                c = {"stato": "previsto", "rubrica": g.get("rubrica_giorno"), "ora": ora_g, "nota": g.get("nota", "")}
            elif g.get("manca"):
                c = {"stato": "vuoto", "nota": str(g["manca"])}
        elif prevedi and d >= settimana_da:
            c = previsto(d, settimana_da, n_pag, ora)
        return c

    giorni, conta = [], {}
    d = inizio
    while d <= fine:
        celle = {}
        for n_pag, (acc, nome, col, ora) in enumerate(pagine):
            k = (d.isoformat(), acc)
            c = casella(d, acc, ora, n_pag, pacco.get(k), slot.get(k), True)
            if d.isoformat() in AVVISI and not (c.get("rubrica") in ("Tutti al campo", "La schedina del quartiere") and c["stato"] != "previsto"):
                c["avviso"] = AVVISI[d.isoformat()]
            altri = [i for i in in_bs.get(k, []) if i not in (c.get("id"), (pacco2.get(k) or {}).get("id"))]
            if altri and d >= oggi:
                testo = "In Business Suite è ancora programmato " + ", ".join(altri) + ": va cancellato" + (" e sostituito con questo." if c.get("id") else ".")
                c["avviso"] = testo + (" " + c["avviso"] if c.get("avviso") else "")
            if k in pacco2 or k in slot2:
                c2 = casella(d, acc, ora, n_pag, pacco2.get(k), slot2.get(k), False)
                if c2.get("stato") != "vuoto" or c2.get("nota"):
                    c["seconda"] = c2
                    if d >= oggi:
                        conta[c2["stato"]] = conta.get(c2["stato"], 0) + 1
            celle[acc] = c
            if d >= oggi:
                conta[c["stato"]] = conta.get(c["stato"], 0) + 1
        giorni.append({"data": d.isoformat(), "celle": celle})
        d += dt.timedelta(days=1)

    out = {
        "aggiornato": dt.datetime.now(dt.timezone(dt.timedelta(hours=1))).strftime("%Y-%m-%dT%H:%M"),
        "oggi": oggi.isoformat(),
        "fine": fine.isoformat(),
        "pagine": [{"id": p[0], "nome": p[1], "colore": p[2], "ora": p[3]} for p in pagine],
        "conta_da_oggi": conta,
        "fonti": "Pacco uscite e programmazioni (ramo uscite di QuartieriNews/da-vicino-macchina), Piano e decisioni della pagina-coda; fino al "
                 + manuale.strftime("%d/%m") + " i post del Piano sono stati programmati a mano.",
        "giorni": giorni,
    }
    json.dump(out, open(x.out, "w"), ensure_ascii=False, separators=(",", ":"))
    print(json.dumps({"giorni": len(giorni), "conta_da_oggi": conta}, ensure_ascii=False))


if __name__ == "__main__":
    main()
