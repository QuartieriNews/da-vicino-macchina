# Macchina «da vicino» · codice, parte 2

Aggiornato al 21 novembre 2026, notte. Si aggiunge a `claude/macchina-da-vicino-codice.md` (parte 1): stessa cartella di lavoro `/home/claude/macchina`, stesse dipendenze. Qui ci sono i file nuovi e quelli cambiati dopo la parte 1.

## Modifiche ai file della parte 1

- `codice/revisori.py`, schema del revisore del contenuto: nuovo campo `"fatti_dubbi": {"type": "ARRAY", "items": {"type": "STRING"}, "description": "fatti detti nel reel che sembrano sbagliati o imprecisi, con il perché in breve"}` accanto a `fatti_senza_fonte`.
- `codice/revisori.py`, `rivedi_contenuto(..., bugia=None)`: nella nota sulle fonti si chiede di mettere in `fatti_dubbi` ogni fatto che sembra sbagliato o impreciso; se `bugia` è data (Una è falsa) si aggiunge: «In questa rubrica una frase è falsa per gioco: «…». Non metterla in fatti_dubbi; controlla invece che le altre siano vere.»
- `rubriche/_modello.yaml`, campo `calendario.carosello`: la rubrica alterna reel e carosello settimana per settimana; distanza tra reel e carosello della stessa storia in `dati/settimana.yaml`.

## Come si usa

```
python3 codice/innesto_coda.py                       # registro dai quiz della pagina-coda (registro/registro.json)
python3 -c "import sys; sys.path.insert(0,'codice'); import registro, calendario, datetime as d, yaml; R=registro.Registro(); acc=list(yaml.safe_load(open('dati/account.yaml'))); print(calendario.pianifica(R, d.date(2026,11,30), 28, acc, prova=True)[0][:3])"
```

Il giro di `macchina.giro` chiama Gemini (a pagamento, circa 0,4 centesimi a reel): per le prove senza spesa si sostituiscono `revisori.rivedi_contenuto` e `revisori.rivedi_reel` con funzioni finte (vedi il diario, notte 2).

## `codice/regole.py`

Sostituisce la versione del documento 1: regola dei nomi, soglie, fatti dubbi (decisione del 21 novembre).

```python
"""Regole della macchina: controllo del nome del quartiere in apertura ed esito di un reel.

Regola dei nomi (Riccardo, 21 novembre 2026): per Prati, Trieste e Salario, Cinecittà, Torrino, Marconi, Aurelio
e Cassia, la prima volta che il quartiere viene nominato all'inizio del reel (voce e prima scritta) si dice
«quartiere …» («quartieri Trieste e Salario»). Dopo basta il nome. Il nome dell'account non cambia.

- nome_in_apertura(misure, account): controllo in codice sulla voce trascritta (primi 10 secondi).
  La prima scritta la controlla il revisore del reel (vede il video).
- esito(voto_contenuto, voto_reel, giro, blocchi): coda | modifica | cestino, con le soglie decise il 20 novembre.
  Un blocco (regola dei nomi, fatto senza fonte) manda in modifica anche con i voti sopra soglia.
"""
import re
import unicodedata

FINESTRA_S = 10.0
SOGLIA = 6.5
CESTINO_SOTTO = 5.0
GIRI_MAX = 2


def _norm(t):
    t = unicodedata.normalize("NFKD", t.lower())
    t = "".join(c for c in t if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9 ]+", " ", t)


def nome_in_apertura(misure, account):
    """Restituisce (ok, dettaglio). ok è None se l'account non ha la regola o il nome non è detto all'inizio."""
    if not account.get("con_quartiere"):
        return None, "regola non necessaria per questo account"
    segmenti = misure.get("voce", {}).get("segmenti", [])
    testa = " ".join(s["t"] for s in segmenti if s["da"] < FINESTRA_S)
    t = " " + _norm(testa) + " "
    primo = None
    for nome in account.get("nomi_ambigui", [account["nome"]]):
        n = _norm(nome).strip()
        # whisper a volte separa le parole («cine citta»): si accetta anche la forma senza spazi
        for forma in {n, n.replace(" ", "")}:
            m = re.search(r" " + re.escape(forma) + r" ", t)
            if m and (primo is None or m.start() < primo[0]):
                primo = (m.start(), forma)
    if primo is None:
        return None, "il nome del quartiere non è detto nei primi 10 secondi: controlla il revisore del reel"
    prima = t[:primo[0]].split()[-2:]
    if any(w in ("quartiere", "quartieri") for w in prima):
        return True, "la voce dice «quartiere» davanti al nome"
    frase = testa.strip()[:80]
    return False, (f"la voce dice il nome senza «quartiere» all'inizio («{frase}…»): "
                   f"va detto «{account['apertura']}»")


def esito(voto_contenuto, voto_reel, giro=0, blocchi=None):
    """Esito di un passaggio dai revisori. giro = giri di modifica già fatti."""
    blocchi = [b for b in (blocchi or []) if b]
    if voto_contenuto < CESTINO_SOTTO or voto_reel < CESTINO_SOTTO:
        return "cestino", ["un voto è sotto 5"]
    if voto_contenuto >= SOGLIA and voto_reel >= SOGLIA and not blocchi:
        return "coda", []
    if giro >= GIRI_MAX:
        return "cestino", ["dopo 2 giri di modifica è ancora sotto 6,5 o ha un blocco aperto"] + blocchi
    motivi = []
    if voto_contenuto < SOGLIA:
        motivi.append(f"contenuto {voto_contenuto} sotto 6,5")
    if voto_reel < SOGLIA:
        motivi.append(f"reel {voto_reel} sotto 6,5")
    return "modifica", motivi + blocchi


# Decisione di Riccardo, 21 novembre 20:29: un fatto che il revisore del contenuto
# ritiene sbagliato o impreciso manda il reel in modifica (è un blocco, come la regola dei nomi).
def blocchi_dai_fatti(revisione_contenuto):
    return [f"fatto da verificare: {f}" for f in (revisione_contenuto or {}).get("fatti_dubbi", []) if f]

# Calendario (alternanza reel/carosello, distanza di 35 giorni tra reel e carosello della stessa storia):
# vedi dati/settimana.yaml e codice/calendario.py, unica fonte per queste regole.
```

## `codice/registro.py`

Nuovo. Il registro con gli stati e i passaggi ammessi, il blocco di chi lavora su una riga.

```python
"""Registro della macchina «da vicino»: una riga per ogni contenuto, con il suo stato.

Stati (progetto, sezione 3):
soggetto candidato → soggetto verificato → in produzione → da valutare → (da modificare, max 2 giri)
→ materiali → da confermare → confermato → in calendario → pubblicato.  Uscite: cestino, esaurito.

Il file vive in registro/registro.json; quando ci sarà il repository QuartieriNews/da-vicino-macchina
si sposta lì, così lo leggono tutte le attività di Claude e n8n.
"""
import datetime as dt
import json
import os

STATI = ["soggetto candidato", "soggetto verificato", "in produzione", "da valutare", "da modificare",
         "materiali", "da confermare", "confermato", "in calendario", "pubblicato", "cestino", "esaurito"]

PASSI = {
    "soggetto candidato": {"soggetto verificato", "cestino", "esaurito"},
    "soggetto verificato": {"in produzione", "cestino"},
    "in produzione": {"da valutare", "cestino"},
    "da valutare": {"da modificare", "materiali", "cestino"},
    "da modificare": {"in produzione", "da valutare", "cestino"},
    "materiali": {"da confermare", "cestino"},
    "da confermare": {"confermato", "da modificare", "cestino"},
    "confermato": {"in calendario", "da modificare", "cestino"},
    "in calendario": {"pubblicato", "confermato", "da modificare", "cestino"},
    "pubblicato": set(),
    "cestino": set(),
    "esaurito": {"soggetto candidato"},
}

FILE = os.environ.get("REGISTRO", os.path.join(os.path.dirname(__file__), "..", "registro", "registro.json"))
BLOCCO_ORE = 6


def adesso():
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")


class Registro:
    def __init__(self, path=FILE):
        self.path = path
        self.righe = {}
        if os.path.exists(path):
            with open(path) as f:
                self.righe = json.load(f)

    def salva(self):
        os.makedirs(os.path.dirname(self.path), exist_ok=True)
        tmp = self.path + ".tmp"
        with open(tmp, "w") as f:
            json.dump(self.righe, f, ensure_ascii=False, indent=1, sort_keys=True)
        os.replace(tmp, self.path)

    def aggiungi(self, riga):
        assert riga["id"] not in self.righe, f"id già nel registro: {riga['id']}"
        assert riga["stato"] in STATI
        riga.setdefault("storico", []).append({"quando": adesso(), "a": riga["stato"], "motivo": "inserito"})
        riga.setdefault("giro", 0)
        riga.setdefault("istruzioni", [])
        self.righe[riga["id"]] = riga
        return riga

    def cambia(self, id_, nuovo, motivo, **campi):
        r = self.righe[id_]
        if nuovo not in PASSI[r["stato"]]:
            raise ValueError(f"{id_}: passaggio non ammesso {r['stato']} → {nuovo}")
        r["storico"].append({"quando": adesso(), "da": r["stato"], "a": nuovo, "motivo": motivo})
        r["stato"] = nuovo
        r.update(campi)
        return r

    # Chi lavora su una riga la blocca, così due attività non fanno lo stesso lavoro.
    def prendi(self, id_, chi):
        r = self.righe[id_]
        b = r.get("blocco")
        ora = dt.datetime.now(dt.timezone.utc)
        if b and b["chi"] != chi and dt.datetime.fromisoformat(b["fino"]) > ora:
            return False
        r["blocco"] = {"chi": chi, "fino": (ora + dt.timedelta(hours=BLOCCO_ORE)).isoformat(timespec="seconds")}
        return True

    def lascia(self, id_):
        self.righe[id_].pop("blocco", None)

    def dove(self, **filtri):
        return [r for r in self.righe.values() if all(r.get(k) == v for k, v in filtri.items())]


def storia_di(id_):
    """La storia è il soggetto: reel e carosello della stessa storia condividono questo id."""
    for suffisso in ("-carosello", "-reel"):
        if id_.endswith(suffisso):
            return id_[: -len(suffisso)]
    return id_
```

## `codice/innesto_coda.py`

Nuovo. Porta nel registro i 19 quiz della pagina-coda con le decisioni di Riccardo.

```python
"""Porta nel registro i contenuti della pagina-coda e le decisioni di Riccardo.

Approvato e in regola → confermato.  Approvato ma con la regola dei nomi violata in apertura → da modificare
con «correzione d'ufficio» (Riccardo, 21 novembre 20:21: si corregge solo l'apertura e, se resta sopra 6,5,
va in calendario senza nuova approvazione).  Modifica → da modificare con la nota di Riccardo, poi di nuovo in coda.
"""
import json, sys, yaml
sys.path.insert(0, "codice")
import registro as reg, regole

RUBRICHE = {"Il Quizzone": "il-quizzone", "Una è falsa": "una-e-falsa"}
MISURE = {"quizzone": "q", "una-e-falsa": "f"}

def file_misure(id_):
    corpo = id_.removeprefix("quiz-")
    rub = "quizzone" if corpo.startswith("quizzone") else "una-e-falsa"
    resto = corpo.removeprefix(rub + "-")
    acc, n = resto.rsplit("-", 1)
    nome = {"trieste-salario": "trieste", "torre-angela": "torreangela"}.get(acc, acc)
    pref = MISURE[rub] + ("" if n == "1" else n)
    return f"lavoro/controlli/{pref}-{nome}.json"

def main():
    account = yaml.safe_load(open("dati/account.yaml"))
    items = {i["id"]: i for i in json.load(open("lavoro/coda-items.json"))}
    dec = json.load(open("lavoro/decisioni.json"))
    R = reg.Registro()
    for id_, it in items.items():
        if id_ in R.righe:
            continue
        R.aggiungi({"id": id_, "rubrica": RUBRICHE[it["rubrica"]], "account": it["account"], "formato": "reel",
                    "stato": "da confermare", "versione": it.get("versione", 1),
                    "voti": {"contenuto": it["voto_contenuto"], "reel": it["voto_reel"]},
                    "titolo": it["titolo"], "file": {"reel": it["video"], "copertina": it["copertina"]},
                    "didascalia": it.get("didascalia"), "origine": "taratura del 20 novembre (pagina-coda)"})
        d = dec.get(id_)
        if not d:
            continue
        if d["esito"] == "approva":
            ok, perche = regole.nome_in_apertura(json.load(open(file_misure(id_))), account[it["account"]])
            if ok is False:
                R.cambia(id_, "da modificare", "correzione d'ufficio: regola dei nomi in apertura",
                         riapprovazione=False, approvato_il=d["quando"])
                R.righe[id_]["istruzioni"].append({"da": "regola dei nomi", "cosa": perche, "tipo": "voce"})
            else:
                R.cambia(id_, "confermato", "approvato da Riccardo nella coda", confermato_il=d["quando"])
        elif d["esito"] == "modifica":
            R.cambia(id_, "da modificare", "modifica chiesta da Riccardo nella coda", riapprovazione=True)
            R.righe[id_]["istruzioni"].append({"da": "Riccardo", "cosa": d["nota"], "tipo": "voce"})
        elif d["esito"] == "boccia":
            R.cambia(id_, "cestino", "bocciato da Riccardo nella coda")
    R.salva()
    from collections import Counter
    print(Counter(r["stato"] for r in R.righe.values()))

if __name__ == "__main__":
    main()
```

## `codice/macchina.py`

Nuovo. Il giro della macchina su una riga del registro.

```python
"""Il giro della macchina su un contenuto del registro.

controlli in codice → correzioni gratuite (volume, coda) → revisore del contenuto → revisore del reel
→ regole (soglie, regola dei nomi, fatti dubbi) → coda / da modificare / cestino.

Al secondo giro si ripassa solo dal revisore sotto 6,5 (progetto, sezione 5).
Le righe con riapprovazione=False (correzione d'ufficio) che passano vanno dritte a «confermato».
"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import controlli
import correzioni
import registro as reg
import regole
import revisori

SOGLIA = regole.SOGLIA


def giro(R, id_, video, testo=None, fonti=None, bugia=None, chi="officina", cartella="lavoro/giro"):
    riga = R.righe[id_]
    if not R.prendi(id_, chi):
        return "occupato", []
    try:
        os.makedirs(cartella, exist_ok=True)
        misure = controlli.controlla(video)
        corretto = os.path.join(cartella, os.path.basename(video))
        if correzioni.correggi(video, misure, corretto):
            video, misure = corretto, controlli.controlla(corretto)
        rubrica = revisori.carica_rubrica(riga["rubrica"])
        acc = revisori.account(riga["account"])
        voce = testo or " ".join(s["t"] for s in misure["voce"]["segmenti"])
        voti = riga.get("voti", {})
        primo = riga.get("giro", 0) == 0

        rc = None
        if primo or voti.get("contenuto", 0) < SOGLIA or riga.get("riapprovazione"):
            rc = revisori.rivedi_contenuto(rubrica, acc["nome"], riga.get("titolo", ""), riga.get("sottotitolo", ""),
                                           voce, riga.get("didascalia", ""), fonti, acc.get("zone"), bugia=bugia)
            voti["contenuto"] = rc["voto"]
        rr = revisori.rivedi_reel(rubrica, acc["nome"], video, misure,
                                  apertura=acc["apertura"] if acc.get("con_quartiere") else None)
        voti["reel"] = rr["voto"]

        blocchi = []
        ok, perche = regole.nome_in_apertura(misure, acc)
        if ok is False:
            blocchi.append(perche)
        blocchi += regole.blocchi_dai_fatti(rc)

        esito, motivi = regole.esito(voti["contenuto"], voti["reel"], riga.get("giro", 0), blocchi)
        riga["voti"] = voti
        riga["ultima_revisione"] = {"contenuto": rc, "reel": rr, "misure_avvisi": misure.get("avvisi", [])}
        riga["file"]["reel_corretto"] = video
        if riga["stato"] != "da valutare":
            R.cambia(id_, "da valutare", "giro della macchina")
        if esito == "coda":
            if riga.get("riapprovazione") is False:
                R.cambia(id_, "materiali", "sopra 6,5 dopo la correzione d'ufficio")
                R.cambia(id_, "da confermare", "correzione d'ufficio: non serve una nuova approvazione")
                R.cambia(id_, "confermato", "correzione d'ufficio approvata da Riccardo il 21 novembre",
                         confermato_il=reg.adesso())
            else:
                R.cambia(id_, "materiali", "sopra 6,5 in entrambi i voti")
        elif esito == "modifica":
            mod = [m for x in (rc, rr) if x for m in x.get("modifiche", [])]
            riga["istruzioni"] = [{"da": "regole", "cosa": b, "tipo": "voce"} for b in blocchi] + \
                                 [{"da": "revisori", "cosa": m["cosa"], "tipo": m["tipo"]} for m in mod]
            R.cambia(id_, "da modificare", "; ".join(motivi), giro=riga.get("giro", 0) + 1)
        else:
            R.cambia(id_, "cestino", "; ".join(motivi))
        return esito, motivi
    finally:
        R.lascia(id_)
        R.salva()
```

## `codice/calendario.py`

Nuovo. Calendario con alternanza, distanza di 35 giorni, riserva, orari sfalsati, avvisi di scorta.

```python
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
```

## `dati/settimana.yaml`

Nuovo. Settimana tipo e regole del calendario.

```yaml
# Settimana tipo di ogni account e regole del calendario.
# Settimana: proposta del 20 novembre (martedì Chi era? deciso); il resto da confermare con Riccardo.
# Alternanza e distanza: decise da Riccardo il 21 novembre 2026 (20:29 e 21:05).

giorni:
  lunedì: il-quizzone
  martedì: chi-era
  mercoledì: dipinto-qui
  giovedì: vip-del-quartiere
  venerdì: il-weekend
  sabato: una-e-falsa
  domenica: scritto-qui

# Ogni rubrica alterna: una settimana il reel, quella dopo il carosello.
# Le rubriche partono sfasate (lunedì reel, martedì carosello, mercoledì reel…),
# così ogni settimana un account ha circa metà reel e metà caroselli.
alternanza: settimanale
epoca: 2026-11-30            # lunedì da cui si contano le settimane

# Reel e carosello della stessa storia: mai a meno di 35 giorni (Riccardo, 21 novembre 21:05).
distanza_storia_giorni: 35

# Quando la rubrica del giorno non ha scorta per l'account: prima i quiz,
# poi la rubrica con più scorta per quell'account. Mai la stessa rubrica due giorni di fila.
riserva: [il-quizzone, una-e-falsa]

# Scorta minima per account, in giorni coperti da contenuti confermati.
scorta_minima_giorni: 14

orari:
  da: "18:00"
  a: "19:30"
  minuti_tra_account: 5      # almeno
  facebook_dopo: [10, 20]    # minuti dopo Instagram
```

## `n8n/pubblicazione.json`

Nuovo. Il flusso n8n creato spento (id eXDrfXO34XyWs6jb), senza credenziali.

```json
{
  "name": "Da vicino · pubblicazione (SPENTO, scollegato)",
  "settings": {"executionOrder": "v1", "timezone": "Europe/Rome", "saveDataErrorExecution": "all"},
  "nodes": [
    {
      "id": "a1", "name": "Ogni 5 minuti, 17:55-20:00", "type": "n8n-nodes-base.scheduleTrigger", "typeVersion": 1.2,
      "position": [0, 0],
      "parameters": {"rule": {"interval": [{"field": "cronExpression", "expression": "*/5 17-19 * * *"}]}}
    },
    {
      "id": "a2", "name": "Impostazioni", "type": "n8n-nodes-base.set", "typeVersion": 3.4, "position": [220, 0],
      "parameters": {
        "assignments": {"assignments": [
          {"id": "s1", "name": "interruttore", "type": "string", "value": "spento"},
          {"id": "s2", "name": "calendario_url", "type": "string", "value": "DA COMPILARE: indirizzo di calendario/oggi.json nel repository privato della macchina"},
          {"id": "s3", "name": "file_base_url", "type": "string", "value": "DA COMPILARE: indirizzo pubblico da cui Meta scarica i video e le immagini"},
          {"id": "s4", "name": "graph", "type": "string", "value": "https://graph.facebook.com/v24.0"}
        ]},
        "options": {}
      }
    },
    {
      "id": "a3", "name": "Interruttore acceso?", "type": "n8n-nodes-base.if", "typeVersion": 2, "position": [440, 0],
      "parameters": {"conditions": {"options": {"caseSensitive": true, "typeValidation": "strict"}, "combinator": "and",
        "conditions": [{"id": "c1", "leftValue": "={{ $json.interruttore }}", "rightValue": "acceso", "operator": {"type": "string", "operation": "equals"}}]},
        "options": {}}
    },
    {
      "id": "a4", "name": "Leggi il calendario di oggi", "type": "n8n-nodes-base.httpRequest", "typeVersion": 4.2, "position": [660, -100],
      "parameters": {"url": "={{ $json.calendario_url }}", "options": {"response": {"response": {"responseFormat": "json"}}}}
    },
    {
      "id": "a5", "name": "Uscite di questi 5 minuti", "type": "n8n-nodes-base.code", "typeVersion": 2, "position": [880, -100],
      "parameters": {"jsCode": "// Il calendario della macchina: [{data, account, id, formato, ora_instagram, ora_facebook, ig_user_id, page_id, video, immagini[], didascalia}]\nconst imp = $('Impostazioni').first().json;\nconst ora = new Date(new Date().toLocaleString('en-US', {timeZone: 'Europe/Rome'}));\nconst oggi = ora.toISOString().slice(0, 10);\nconst minuti = ora.getHours() * 60 + ora.getMinutes();\nconst mm = s => { const [h, m] = s.split(':').map(Number); return h * 60 + m; };\nconst voci = ($json.uscite || $input.first().json.uscite || []);\nreturn voci\n  .filter(v => v.data === oggi && !v.pubblicato && mm(v.ora_instagram) <= minuti && minuti < mm(v.ora_instagram) + 5)\n  .map(v => ({ json: { ...v, graph: imp.graph, base: imp.file_base_url } }));"}
    },
    {
      "id": "a6", "name": "Reel o carosello?", "type": "n8n-nodes-base.if", "typeVersion": 2, "position": [1100, -100],
      "parameters": {"conditions": {"options": {"caseSensitive": true, "typeValidation": "strict"}, "combinator": "and",
        "conditions": [{"id": "c2", "leftValue": "={{ $json.formato }}", "rightValue": "reel", "operator": {"type": "string", "operation": "equals"}}]},
        "options": {}}
    },
    {
      "id": "a7", "name": "Instagram · contenitore del reel", "type": "n8n-nodes-base.httpRequest", "typeVersion": 4.2, "position": [1320, -220],
      "parameters": {"method": "POST", "url": "={{ $json.graph }}/{{ $json.ig_user_id }}/media",
        "authentication": "genericCredentialType", "genericAuthType": "httpQueryAuth",
        "sendQuery": true, "queryParameters": {"parameters": [
          {"name": "media_type", "value": "REELS"},
          {"name": "video_url", "value": "={{ $json.base }}/{{ $json.video }}"},
          {"name": "caption", "value": "={{ $json.didascalia }}"},
          {"name": "share_to_feed", "value": "true"}]},
        "options": {}}
    },
    {
      "id": "a8", "name": "Aspetta l'elaborazione (3 min)", "type": "n8n-nodes-base.wait", "typeVersion": 1.1, "position": [1540, -220],
      "parameters": {"amount": 3, "unit": "minutes"}
    },
    {
      "id": "a9", "name": "Instagram · stato del contenitore", "type": "n8n-nodes-base.httpRequest", "typeVersion": 4.2, "position": [1760, -220],
      "parameters": {"url": "={{ $('Uscite di questi 5 minuti').item.json.graph }}/{{ $json.id }}",
        "authentication": "genericCredentialType", "genericAuthType": "httpQueryAuth",
        "sendQuery": true, "queryParameters": {"parameters": [{"name": "fields", "value": "status_code"}]}, "options": {}}
    },
    {
      "id": "a10", "name": "Pronto?", "type": "n8n-nodes-base.if", "typeVersion": 2, "position": [1980, -220],
      "parameters": {"conditions": {"options": {"caseSensitive": true, "typeValidation": "strict"}, "combinator": "and",
        "conditions": [{"id": "c3", "leftValue": "={{ $json.status_code }}", "rightValue": "FINISHED", "operator": {"type": "string", "operation": "equals"}}]},
        "options": {}}
    },
    {
      "id": "a11", "name": "Instagram · pubblica", "type": "n8n-nodes-base.httpRequest", "typeVersion": 4.2, "position": [2200, -300],
      "parameters": {"method": "POST", "url": "={{ $('Uscite di questi 5 minuti').item.json.graph }}/{{ $('Uscite di questi 5 minuti').item.json.ig_user_id }}/media_publish",
        "authentication": "genericCredentialType", "genericAuthType": "httpQueryAuth",
        "sendQuery": true, "queryParameters": {"parameters": [{"name": "creation_id", "value": "={{ $json.id }}"}]}, "options": {}}
    },
    {
      "id": "a12", "name": "Errore: video non pronto", "type": "n8n-nodes-base.stopAndError", "typeVersion": 1, "position": [2200, -140],
      "parameters": {"errorMessage": "={{ 'Instagram non ha finito di elaborare ' + $('Uscite di questi 5 minuti').item.json.id + ' (stato ' + $json.status_code + ')' }}"}
    },
    {
      "id": "a13", "name": "Carosello · da costruire", "type": "n8n-nodes-base.noOp", "typeVersion": 1, "position": [1320, 20],
      "parameters": {},
      "notes": "Carosello: un contenitore per ogni immagine (is_carousel_item=true), poi un contenitore CAROUSEL con children, poi media_publish. Si completa quando i caroselli hanno le immagini su un indirizzo pubblico."
    },
    {
      "id": "a14", "name": "Facebook · reel della pagina (da costruire)", "type": "n8n-nodes-base.noOp", "typeVersion": 1, "position": [2420, -300],
      "parameters": {},
      "notes": "Facebook esce all'ora_facebook (10-20 minuti dopo): /{page_id}/video_reels con upload_phase start, caricamento del file, upload_phase finish con video_state=PUBLISHED. Limite: 30 reel in 24 ore per pagina."
    },
    {
      "id": "a15", "name": "Spento: non fa niente", "type": "n8n-nodes-base.noOp", "typeVersion": 1, "position": [660, 120], "parameters": {}
    }
  ],
  "connections": {
    "Ogni 5 minuti, 17:55-20:00": {"main": [[{"node": "Impostazioni", "type": "main", "index": 0}]]},
    "Impostazioni": {"main": [[{"node": "Interruttore acceso?", "type": "main", "index": 0}]]},
    "Interruttore acceso?": {"main": [[{"node": "Leggi il calendario di oggi", "type": "main", "index": 0}], [{"node": "Spento: non fa niente", "type": "main", "index": 0}]]},
    "Leggi il calendario di oggi": {"main": [[{"node": "Uscite di questi 5 minuti", "type": "main", "index": 0}]]},
    "Uscite di questi 5 minuti": {"main": [[{"node": "Reel o carosello?", "type": "main", "index": 0}]]},
    "Reel o carosello?": {"main": [[{"node": "Instagram · contenitore del reel", "type": "main", "index": 0}], [{"node": "Carosello · da costruire", "type": "main", "index": 0}]]},
    "Instagram · contenitore del reel": {"main": [[{"node": "Aspetta l'elaborazione (3 min)", "type": "main", "index": 0}]]},
    "Aspetta l'elaborazione (3 min)": {"main": [[{"node": "Instagram · stato del contenitore", "type": "main", "index": 0}]]},
    "Instagram · stato del contenitore": {"main": [[{"node": "Pronto?", "type": "main", "index": 0}]]},
    "Pronto?": {"main": [[{"node": "Instagram · pubblica", "type": "main", "index": 0}], [{"node": "Errore: video non pronto", "type": "main", "index": 0}]]},
    "Instagram · pubblica": {"main": [[{"node": "Facebook · reel della pagina (da costruire)", "type": "main", "index": 0}]]}
  }
}
```
