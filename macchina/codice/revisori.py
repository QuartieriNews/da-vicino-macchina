"""I due revisori della macchina «da vicino» (Gemini Flash, due chiamate separate).

- volto «contenuto»: legge testo della voce, titolo, didascalia, fonti. Non vede il video.
- volto «reel»: guarda il video con l'audio e le misure dei controlli in codice.
Nessuno dei due vede il voto dell'altro.

Uso come modulo: rivedi_contenuto(...), rivedi_reel(...).
La spesa di ogni chiamata si somma in lavoro/spesa.json; si ferma se supera il tetto.
"""
import base64
import json
import os
import time
import urllib.request
import urllib.error

import yaml

MODELLO = os.environ.get("REVISORE_MODELLO", "gemini-3.8-flash")
# Prezzi Gemini 3.8 Flash, in dollari per milione di token: promozione fino al 31/12/2026
PREZZO_IN = 0.75
PREZZO_OUT = 3.75
CAMBIO = 0.93  # 1 $ = 0,93 € (regola di claude/spese-strumenti.md)
TETTO_EUR = float(os.environ.get("TETTO_EUR", "1.5"))
SPESA_FILE = os.environ.get("SPESA_FILE", "lavoro/spesa.json")
URL = "https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent"

SCHEMA = {
    "type": "OBJECT",
    "properties": {
        "voto": {"type": "NUMBER", "description": "da 1 a 10, a mezzi punti"},
        "giudizio": {"type": "STRING", "enum": ["Molto interessante", "Interessante", "Medio", "Banale"]},
        "motivi": {"type": "ARRAY", "items": {"type": "STRING"}, "description": "al massimo 3, brevi"},
        "modifiche": {
            "type": "ARRAY",
            "items": {
                "type": "OBJECT",
                "properties": {
                    "cosa": {"type": "STRING"},
                    "tipo": {"type": "STRING", "enum": ["gratuita", "voce"]},
                    "priorita": {"type": "STRING", "enum": ["alta", "media", "bassa"]},
                },
                "required": ["cosa", "tipo", "priorita"],
            },
        },
        "fatti_senza_fonte": {"type": "ARRAY", "items": {"type": "STRING"}},
        "fatti_dubbi": {"type": "ARRAY", "items": {"type": "STRING"},
                        "description": "fatti detti nel reel che sembrano sbagliati o imprecisi, con il perché in breve"},
    },
    "required": ["voto", "giudizio", "motivi", "modifiche"],
}

SCALA = """Scala dei voti (a mezzi punti):
- 9-10: eccezionale, da far vedere come esempio
- 8-8,5: molto riuscito
- 7-7,5: buono, con piccoli difetti
- 6-6,5: medio, si regge ma non lascia il segno
- 5-5,5: debole
- fino a 4,5: banale o sbagliato
Sii severo e coerente: la maggior parte dei reel normali sta tra 5,5 e 7,5."""


def carica_rubrica(slug, cartella="rubriche"):
    with open(os.path.join(cartella, slug + ".yaml")) as fh:
        return yaml.safe_load(fh)


def _lista(titolo, voci):
    voci = [v for v in (voci or []) if v]
    if not voci:
        return ""
    return titolo + "\n" + "\n".join("- " + v for v in voci) + "\n"


def _spesa_leggi():
    if os.path.exists(SPESA_FILE):
        with open(SPESA_FILE) as fh:
            return json.load(fh)
    return {"chiamate": 0, "token_in": 0, "token_out": 0, "usd": 0.0, "eur": 0.0}


def _spesa_aggiungi(tin, tout):
    s = _spesa_leggi()
    usd = tin / 1e6 * PREZZO_IN + tout / 1e6 * PREZZO_OUT
    s["chiamate"] += 1
    s["token_in"] += tin
    s["token_out"] += tout
    s["usd"] = round(s["usd"] + usd, 5)
    s["eur"] = round(s["usd"] * CAMBIO, 4)
    os.makedirs(os.path.dirname(SPESA_FILE) or ".", exist_ok=True)
    with open(SPESA_FILE, "w") as fh:
        json.dump(s, fh, indent=1)
    return usd


class TettoSuperato(Exception):
    pass


def _chiama(parti, istruzioni, risoluzione=None, tentativi=4):
    if _spesa_leggi()["eur"] >= TETTO_EUR:
        raise TettoSuperato(f"spesa gia' a {_spesa_leggi()['eur']} €, tetto {TETTO_EUR} €")
    cfg = {
        "responseMimeType": "application/json",
        "responseSchema": SCHEMA,
        "thinkingConfig": {"thinkingLevel": "low"},
    }
    if risoluzione:
        cfg["mediaResolution"] = risoluzione
    corpo = {
        "systemInstruction": {"parts": [{"text": istruzioni}]},
        "contents": [{"role": "user", "parts": parti}],
        "generationConfig": cfg,
    }
    dati = json.dumps(corpo).encode()
    chiave = os.environ["GEMINI_API_KEY"]
    for n in range(tentativi):
        req = urllib.request.Request(URL.format(m=MODELLO), data=dati, method="POST",
                                     headers={"Content-Type": "application/json", "x-goog-api-key": chiave})
        try:
            with urllib.request.urlopen(req, timeout=300) as r:
                risp = json.loads(r.read())
            break
        except urllib.error.HTTPError as e:
            testo = e.read().decode()[:500]
            if e.code in (429, 500, 503) and n < tentativi - 1:
                time.sleep(20 * (n + 1))
                continue
            raise RuntimeError(f"Gemini {e.code}: {testo}")
    uso = risp.get("usageMetadata", {})
    tin = uso.get("promptTokenCount", 0)
    tout = uso.get("candidatesTokenCount", 0) + uso.get("thoughtsTokenCount", 0)
    usd = _spesa_aggiungi(tin, tout)
    testo = "".join(p.get("text", "") for p in risp["candidates"][0]["content"]["parts"] if not p.get("thought"))
    esito = json.loads(testo)
    esito["_uso"] = {"token_in": tin, "token_out": tout, "usd": round(usd, 5), "modello": MODELLO}
    return esito


_ACCOUNT = None


def account(slug):
    """Nome, municipio e zone dell'account (dati/account.yaml)."""
    global _ACCOUNT
    if _ACCOUNT is None:
        base = os.path.join(os.path.dirname(__file__), "..", "dati", "account.yaml")
        with open(base) as fh:
            _ACCOUNT = yaml.safe_load(fh)
    return _ACCOUNT[slug]


def rivedi_contenuto(rubrica, quartiere, titolo, sottotitolo, testo_voce, didascalia="", fonti=None, zone=None, bugia=None, trascrizione=False):
    r = rubrica
    rc = r.get("revisore_contenuto", {})
    so = r.get("soggetti", {})
    perimetro = ""
    if zone:
        perimetro = (f"L'account «{quartiere} da vicino» copre queste zone: {', '.join(zone)}. "
                     f"Un fatto che riguarda una di queste zone è del quartiere a pieno titolo; "
                     f"un fatto di Roma in generale o di un'altra zona no.\n\n")
    istruzioni = (
        f"Sei il revisore dei CONTENUTI delle pagine Instagram e Facebook «<Quartiere> da vicino», "
        f"pagine di quartiere di Roma. Giudichi solo che cosa si racconta: quanto interessa, sorprende e "
        f"riguarda davvero chi abita nel quartiere. Non giudichi il video, il montaggio o la voce.\n\n"
        f"Rubrica: {r['nome']}. Promessa a chi guarda: {r['promessa']}\n"
        f"Pubblico: {r.get('pubblico', '')}\n\n"
        + perimetro +
        "Principio: conta la ricompensa per chi guarda. Una domanda o un fatto facili si salvano se la "
        "risposta o la spiegazione regala qualcosa di sorprendente e locale; un fatto noto a tutti i romani, "
        "senza nulla in più, vale poco. Il legame con il quartiere deve essere vero, non solo il nome di una via.\n\n"
        + _lista("Regole dei soggetti:", so.get("regole"))
        + _lista("Mai:", so.get("esclusi"))
        + _lista("Criteri di questa rubrica:", rc.get("criteri"))
        + _lista("Esempi riusciti (per tarare il voto):", rc.get("esempi_buoni"))
        + _lista("Esempi deboli (per tarare il voto):", rc.get("esempi_cattivi"))
        + "\n" + SCALA + "\n\n"
        "Modifiche: concrete e brevi, che migliorino il contenuto (per esempio cambiare la domanda, "
        "rendere la bugia più verosimile, aggiungere un fatto locale). Tipo «voce» se serve rileggere il testo, "
        "«gratuita» se basta cambiare scritte, immagini o montaggio. Se il contenuto va bene, nessuna modifica.\n"
        "Scrivi in italiano semplice."
    )
    if fonti is None:
        nota_fonti = ("Le fonti non sono allegate in questa prova: non valutare le fonti e lascia vuoto "
                      "fatti_senza_fonte. Metti in fatti_dubbi ogni fatto che ti sembra sbagliato o impreciso.")
    else:
        nota_fonti = ("Fonti allegate:\n" + "\n".join("- " + f for f in fonti) +
                      "\nMetti in fatti_senza_fonte ogni fatto detto nel reel che queste fonti non coprono, "
                      "e in fatti_dubbi ogni fatto che ti sembra sbagliato o impreciso (anche se una fonte lo riporta).")
    if trascrizione:
        nota_fonti += ("\nIl testo della voce è una trascrizione automatica: numeri, nomi e parole possono essere "
                       "sbagliati per un errore di ascolto (per esempio «dell'810» al posto di «dell'Ottocento»). "
                       "Non mettere in fatti_dubbi un errore che sembra di trascrizione e non giudicare la forma delle frasi: "
                       "in fatti_dubbi vanno solo fatti che, detti come li dice il reel, sono sbagliati o imprecisi.")
    if bugia:
        nota_fonti += (f"\nIn questa rubrica una frase è falsa per gioco: «{bugia}». Non metterla in fatti_dubbi; "
                       "controlla invece che le altre siano vere.")
    materiale = (
        f"Quartiere: {quartiere}\n"
        f"Titolo o domanda: {titolo}\n"
        f"Sottotitolo: {sottotitolo}\n"
        f"Testo della voce (trascrizione automatica, può avere qualche parola sbagliata):\n{testo_voce}\n\n"
        f"Didascalia: {didascalia or '(non disponibile)'}\n\n{nota_fonti}"
    )
    return _chiama([{"text": materiale}], istruzioni)


def rivedi_reel(rubrica, quartiere, video_path, misure, anteprima=True, risoluzione=None, apertura=None):
    r = rubrica
    rr = r.get("revisore_reel", {})
    struttura = "\n".join(
        f"- {m['momento']} ({m['da_s']}-{m['a_s']} s): {m['cosa']}" for m in r.get("reel", {}).get("struttura", [])
    )
    istruzioni = (
        f"Sei il revisore della QUALITÀ DEI REEL delle pagine Instagram e Facebook «<Quartiere> da vicino». "
        f"Guardi il video con l'audio e giudichi solo come è fatto: aggancio dei primi secondi, ritmo, "
        f"pertinenza e varietà delle immagini, leggibilità delle scritte, uso dello schermo, voce e audio, chiusura. "
        f"Non giudichi quanto è interessante l'argomento: lo fa un altro revisore.\n\n"
        f"Rubrica: {r['nome']}. Durata prevista: {r.get('reel', {}).get('durata_s')} secondi.\n"
        f"Struttura prevista:\n{struttura}\n"
        f"Stile: {r.get('reel', {}).get('stile', '')}\n\n"
        + _lista("Criteri di questa rubrica:", rr.get("criteri"))
        + _lista("Difetti già visti in questa rubrica, da controllare:", rr.get("difetti_noti"))
        + (f"\nRegola dei nomi: in questo account, la prima volta che il quartiere compare all'inizio del reel "
           f"(nella prima scritta e nella prima frase della voce) va chiamato «{apertura}», perché il nome da solo fa "
           f"pensare ad altro. Dopo l'apertura basta il nome. Se la prima scritta o la prima frase dicono solo il nome, "
           f"è un difetto GRAVE e va nelle modifiche come prima voce.\n" if apertura else "")
        + "\nCome si calcola il voto (segui questo conto e scrivilo nei motivi):\n"
        "- Parti da 8.\n"
        "- Togli 1 punto per ogni difetto GRAVE: la sfida o la domanda arriva dopo 12 secondi; metà dello schermo "
        "vuota per gran parte del video (vale la misura del codice sul terzo basso); una risposta, una carta o un passaggio chiave senza un'immagine sua; "
        "immagini che non c'entrano con ciò che dice la voce; scritte che non si leggono; voce che storpia parole o nomi; "
        "nei primi 2 secondi non si capisce di che quartiere si parla.\n"
        "- Togli mezzo punto per ogni difetto LIEVE: cartello di solo testo oltre 3 secondi; immagine ferma oltre 8 secondi; "
        "stessa immagine ripetuta; un tratto lento; chiusura senza invito a rispondere.\n"
        "- Aggiungi mezzo punto (fino a 9,5) per ogni idea visiva che rende il reel memorabile.\n"
        "- Volume e coda finale sono già stati corretti dal codice: non contano.\n"
        "- Ogni difetto contato deve essere uno che vedi davvero, con il secondo.\n\n"
        "Modifiche: concrete, con il secondo del video a cui si riferiscono (per esempio «a 21 s la domanda "
        "arriva tardi: accorciare la sigla»). Tipo «voce» se serve rileggere il testo, «gratuita» se basta "
        "cambiare montaggio, immagini, scritte, volume o pause. Se il reel va bene, nessuna modifica.\n"
        "Scrivi in italiano semplice."
    )
    m = misure
    misure_txt = (
        f"Misure fatte dal codice (sono esatte, usale): durata {m.get('durata_s')} s; "
        f"inizio voce {m.get('voce', {}).get('inizio_voce_s')} s; fine voce {m.get('voce', {}).get('fine_voce_s')} s; "
        f"coda dopo la voce {m.get('coda_s')} s; picco audio {m.get('picco_dbfs')} dBFS; "
        f"loudness {m.get('loudness_lufs')} LUFS; cambi di scena {m.get('tagli')}; "
        f"immagini ferme oltre 8 s: {m.get('fermi_oltre_8s') or 'nessuna'}."
    )
    if m.get("terzo_basso_vuoto_quota") is not None:
        q = m["terzo_basso_vuoto_quota"]
        misure_txt += (f" Il terzo basso dello schermo è vuoto (solo fondo) nel {round(q * 100)}% del video"
                       + (": conta come difetto GRAVE (schermo usato a metà)." if q > 0.5 else "."))
    if anteprima:
        misure_txt += " Il video è un'anteprima compressa a 540×960: non penalizzare la nitidezza."
    with open(video_path, "rb") as fh:
        b64 = base64.b64encode(fh.read()).decode()
    parti = [
        {"inline_data": {"mime_type": "video/mp4", "data": b64}},
        {"text": f"Quartiere: {quartiere}.\n{misure_txt}"},
    ]
    return _chiama(parti, istruzioni, risoluzione=risoluzione)
