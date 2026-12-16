"""Calendario della macchina «da vicino».

Ogni giorno, per ogni account attivo: la rubrica del giorno (dati/settimana.yaml) nel formato della settimana
(alternanza reel / carosello per rubrica), un contenuto confermato preso in ordine di conferma.
Reel e carosello della stessa storia mai a meno di 35 giorni. Se la rubrica non ha scorta: riserva.
Orari sfalsati tra le 18:00 e le 19:30, almeno 5 minuti tra un account e l'altro, Facebook 10-20 minuti dopo.
"""
import datetime as dt
import hashlib
import random

import yaml

import registro as reg

GIORNI = ["lunedì", "martedì", "mercoledì", "giovedì", "venerdì", "sabato", "domenica"]


def impostazioni(path="dati/settimana.yaml"):
    with open(path) as f:
        s = yaml.safe_load(f)
    s["epoca"] = s["epoca"] if isinstance(s["epoca"], dt.date) else dt.date.fromisoformat(s["epoca"])
    return s


def formato(data, imp):
    """Rubrica del giorno e formato: la rubrica alterna settimana per settimana; le rubriche partono sfasate."""
    giorno = data.weekday()
    rubrica = imp["giorni"][GIORNI[giorno]]
    settimana = (data - imp["epoca"]).days // 7
    return rubrica, ("reel" if (settimana + giorno) % 2 == 0 else "carosello")


def orari(data, account):
    """Orari del giorno: ordine e distanze cambiano ogni giorno ma sono ripetibili (stesso giorno, stesso esito)."""
    rng = random.Random(int(hashlib.sha256(data.isoformat().encode()).hexdigest(), 16))
    ordine = list(account)
    rng.shuffle(ordine)
    finestra, passo = 90, 5
    margine = max(0, finestra - passo * (len(ordine) - 1))
    pesi = [rng.random() for _ in range(len(ordine) + 1)]
    totale = sum(pesi)
    extra = [int(margine * p / totale) for p in pesi[:-1]]   # l'ultimo peso resta come spazio finale
    minuto, uscita = 0, {}
    for i, acc in enumerate(ordine):
        minuto += extra[i] + (passo if i else 0)
        ig = dt.datetime.combine(data, dt.time(18, 0)) + dt.timedelta(minutes=minuto)
        fb = ig + dt.timedelta(minutes=rng.randint(10, 20))
        uscita[acc] = (ig.strftime("%H:%M"), fb.strftime("%H:%M"))
    return uscita


def _date_della_storia(registro, storia, altro_formato):
    return [dt.date.fromisoformat(r["calendario"]["data"]) for r in registro.righe.values()
            if reg.storia_di(r["id"]) == storia and r.get("formato") == altro_formato
            and r.get("calendario") and r["stato"] in ("in calendario", "pubblicato")]


def _ammesso(registro, riga, data, distanza):
    altro = "carosello" if riga["formato"] == "reel" else "reel"
    return all(abs((data - d).days) >= distanza for d in _date_della_storia(registro, reg.storia_di(riga["id"]), altro))


def _candidati(registro, account, rubrica, formato_, data, distanza):
    righe = [r for r in registro.righe.values()
             if r["stato"] == "confermato" and r["account"] == account and r["rubrica"] == rubrica
             and r.get("formato") == formato_ and _ammesso(registro, r, data, distanza)]
    return sorted(righe, key=lambda r: (r.get("confermato_il", ""), r["id"]))


def scorta(registro, account):
    conta = {}
    for r in registro.righe.values():
        if r["stato"] == "confermato" and r["account"] == account:
            conta[r["rubrica"]] = conta.get(r["rubrica"], 0) + 1
    return conta


def pianifica(registro, dal, giorni, account, imp=None, prova=False):
    """Riempie il calendario da `dal` per `giorni` giorni. Con prova=True non cambia il registro."""
    imp = imp or impostazioni()
    distanza = imp["distanza_storia_giorni"]
    piano, buchi, ieri = [], [], {}
    for k in range(giorni):
        oggi = {}
        data = dal + dt.timedelta(days=k)
        rubrica, formato_ = formato(data, imp)
        ore = orari(data, account)
        for acc in account:
            scelta, riserva = None, False
            c = _candidati(registro, acc, rubrica, formato_, data, distanza)
            if c:
                scelta = c[0]
            else:
                per_scorta = sorted(scorta(registro, acc).items(), key=lambda x: -x[1])
                ordine = imp["riserva"] + [r for r, _ in per_scorta if r not in imp["riserva"]]
                domani = formato(data + dt.timedelta(days=1), imp)[0]
                ordine = [r for r in ordine if r not in (rubrica, ieri.get(acc), domani)]
                for r in ordine:            # prima i quiz, poi la rubrica con più scorta
                    for f in (formato_, "carosello" if formato_ == "reel" else "reel"):
                        c = _candidati(registro, acc, r, f, data, distanza)
                        if c:
                            scelta, riserva = c[0], True
                            break
                    if scelta:
                        break
            if not scelta:
                buchi.append({"data": data.isoformat(), "account": acc, "rubrica": rubrica, "formato": formato_})
                continue
            voce = {"data": data.isoformat(), "account": acc, "id": scelta["id"], "rubrica": scelta["rubrica"],
                    "formato": scelta["formato"], "ora_instagram": ore[acc][0], "ora_facebook": ore[acc][1],
                    "riserva": riserva, "rubrica_del_giorno": rubrica}
            piano.append(voce)
            oggi[acc] = scelta["rubrica"]
            # anche in prova la riga si segna, così non esce due volte nello stesso piano; poi si ripristina
            scelta["_stato_prima"] = scelta["stato"]
            registro.cambia(scelta["id"], "in calendario", "calendario",
                            calendario={"data": voce["data"], "ora_instagram": voce["ora_instagram"],
                                        "ora_facebook": voce["ora_facebook"], "riserva": riserva})
        ieri = oggi
    if prova:
        for v in piano:
            r = registro.righe[v["id"]]
            r["stato"] = r.pop("_stato_prima")
            r["storico"].pop()
            r.pop("calendario", None)
    else:
        for v in piano:
            registro.righe[v["id"]].pop("_stato_prima", None)
    return piano, buchi


def avvisi_scorta(registro, account, imp=None):
    imp = imp or impostazioni()
    out = []
    for acc in account:
        n = sum(scorta(registro, acc).values())
        if n < imp["scorta_minima_giorni"]:
            out.append(f"{acc}: {n} contenuti confermati, sotto la scorta minima di {imp['scorta_minima_giorni']} giorni")
    return out
