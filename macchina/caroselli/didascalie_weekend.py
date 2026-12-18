import yaml, sys, re
sys.path.insert(0, ".")
from fai_weekend import PREP
import immagini_evento as IE, os
A = yaml.safe_load(open("/home/claude/macchina/dati/account.yaml"))
def tag(nome): return "#" + re.sub(r"[^A-Za-zÀ-ÿ]", "", nome.replace("à", "a").replace("è", "e")) + "davicino"
def scrivi(file, sigla):
    D = yaml.safe_load(open(file))
    for acc, ev in D["account"].items():
        righe = [f"Il weekend {PREP[acc]}: {len(ev)} cose da fare {D['weekend']['giorni']} {D['weekend']['mese']}.", ""]
        for e in ev:
            prezzo = f" · {e['prezzo']}" if e.get("prezzo") else ""
            righe.append(f"📍 {e['titolo'].replace('«','').replace('»','')} — {e['giorno']}, {e['ora']}, {e['luogo']} ({e['indirizzo']}){prezzo}")
        fonti = ", ".join(sorted({{"060608": "060608 Turismo Roma", "RomaToday": "RomaToday", "Facebook": "pagine Facebook degli organizzatori"}[e["fonte"]] for e in ev}))
        cr = []
        for e in ev:
            m = IE.immagine(os.path.basename(file)[0], acc, e["titolo"])
            if m and m["credito"] not in cr: cr.append(m["credito"])
        righe += ["", "Tu dove vai? Scrivilo nei commenti.", "", f"Fonti: {fonti}. Orari e programmi possono cambiare: controlla prima di andare."]
        if cr: righe += ["Immagini: " + "; ".join(c.split(": ", 1)[1] for c in cr) + "."]
        righe += ["",
                  f"{tag(A[acc]['nome'])} #ilweekend #roma #eventiroma"]
        open(f"/home/claude/macchina/caroselli/out/il-weekend-{sigla}/{acc}/didascalia.txt", "w").write("\n".join(righe))
if __name__ == "__main__":
    scrivi(sys.argv[1], sys.argv[2])
