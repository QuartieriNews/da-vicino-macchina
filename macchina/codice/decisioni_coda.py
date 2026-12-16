"""Porta nel registro le decisioni nuove di Riccardo dalla pagina-coda (file JSON esportato dalla collezione «decisioni»).
approva → confermato; modifica → da modificare con la nota; boccia → cestino.
`ripresenta`: decisioni nate da un difetto dell'anteprima (non del reel): il reel resta da confermare."""
import json, sys
sys.path.insert(0, "codice")
import registro as reg

def applica(path, ripresenta=()):
    dec = json.load(open(path))
    R = reg.Registro()
    esiti = {}
    for id_, d in dec.items():
        r = R.righe.get(id_)
        if not r or r["stato"] != "da confermare" or id_ in ripresenta:
            esiti[id_] = "saltato"
            continue
        if d["esito"] == "approva":
            R.cambia(id_, "confermato", "approvato da Riccardo nella coda", confermato_il=d["quando"])
        elif d["esito"] == "modifica":
            R.cambia(id_, "da modificare", "modifica chiesta da Riccardo nella coda", riapprovazione=True)
            R.righe[id_].setdefault("istruzioni", []).append({"da": "Riccardo", "cosa": d["nota"], "tipo": "voce"})
        elif d["esito"] == "boccia":
            R.cambia(id_, "cestino", "bocciato da Riccardo nella coda")
        esiti[id_] = d["esito"]
    R.salva()
    return esiti

if __name__ == "__main__":
    from collections import Counter
    e = applica(sys.argv[1], ripresenta=sys.argv[2:])
    print(Counter(e.values()))
    print(Counter(r["stato"] for r in reg.Registro().righe.values()))
