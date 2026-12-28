"""Regole della macchina: controllo del nome del quartiere in apertura ed esito di un reel.

Regola dei nomi (Riccardo, 21 novembre 2026): per Prati, Trieste e Salario, Cinecittà, Torrino, Marconi, Aurelio
e Cassia, la prima volta che il quartiere viene nominato all'inizio del reel (voce e prima scritta) si dice
«quartiere …» («quartieri Trieste e Salario»). Dopo basta il nome. Il nome dell'account non cambia.

Dal 28 dicembre 2026: se la storia è in un quartiere preciso della zona si nomina quello e si dice «vicino a» quello
della pagina, oppure il solo quartiere (regole complete in formati-nuovi/NOMI-E-ZONE.md).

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
    if "vicino" in prima:   # storia in un quartiere preciso: «A Don Bosco, vicino a Cinecittà» (Riccardo, 28/12/2026)
        return True, "la voce nomina il quartiere preciso e lo dice vicino a quello della pagina"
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
