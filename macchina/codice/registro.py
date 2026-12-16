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
