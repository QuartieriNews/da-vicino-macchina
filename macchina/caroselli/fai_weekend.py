"""Rende i caroselli di Il weekend da un file di eventi (A.yaml / B.yaml)."""
import sys, yaml, json
sys.path.insert(0, "/home/claude/macchina/caroselli")
import weekend
sys.path.insert(0, "/home/claude/macchina/weekend")
import immagini_evento as IE, os
PREP = {"prati": "nel quartiere Prati e dintorni", "trieste-salario": "nei quartieri Trieste e Salario", "pietralata": "a Pietralata e dintorni",
        "centocelle": "a Centocelle e dintorni", "torre-angela": "a Torre Angela e dintorni", "garbatella": "alla Garbatella e dintorni",
        "torrino": "tra il quartiere Torrino e l'EUR", "ostia": "a Ostia", "monteverde": "a Monteverde e dintorni",
        "montesacro": "a Montesacro", "cinecitta": "nel quartiere Cinecittà", "marconi": "nel quartiere Marconi", "aurelio": "nel quartiere Aurelio",
        "primavalle": "a Primavalle", "cassia": "nel quartiere Cassia"}
A = yaml.safe_load(open("/home/claude/macchina/dati/account.yaml"))
DOMANDE = ["Quale scegli? Scrivilo nei commenti.", "Con chi ci vai? Taggalo nei commenti.", "Manca qualcosa? Segnalacelo nei commenti."]
def main(file, sigla, solo=None):
    D = yaml.safe_load(open(file)); out = {}
    for i, (acc, ev) in enumerate(D["account"].items()):
        if solo and acc not in solo: continue
        fonti = ", ".join(sorted({{"060608": "060608 Turismo Roma", "RomaToday": "RomaToday", "Facebook": "pagine Facebook degli organizzatori"}[e["fonte"]] for e in ev}))
        a = {"nome": A[acc]["nome"], "prep_apertura": PREP[acc]}
        sig = os.path.basename(file)[0]
        foto = [IE.immagine(sig, acc, e["titolo"]) for e in ev]
        g = " ".join(e["giorno"] for e in ev); sab, dom = D["weekend"]["giorni"].split("-")
        wk = dict(D["weekend"], etichetta=f"Sabato {sab}") if "Dom" not in g else dict(D["weekend"], etichetta=f"Domenica {dom}") if "Sab" not in g else D["weekend"]
        out[acc] = weekend.carosello(a, wk, ev, DOMANDE[i % 3], fonti, f"/home/claude/macchina/caroselli/out/il-weekend-{sigla}/{acc}", foto)
        print(acc, len(out[acc]), flush=True)
    return out
if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3:] or None)
