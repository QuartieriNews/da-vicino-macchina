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
