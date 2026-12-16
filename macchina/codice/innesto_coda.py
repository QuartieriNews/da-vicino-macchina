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
