# Macchina «da vicino» · codice (versione 0)

Aggiornato al 21 novembre 2026, ore 12:30 (regola dei nomi dei quartieri: `dati/account.yaml`, `codice/regole.py`, revisore del reel, template). Copia di sicurezza del codice della macchina finché non esiste il repository privato: chi riprende il lavoro ricrea i file da qui (stessi percorsi, a partire da una cartella `macchina/`). Il progetto è in `claude/macchina-da-vicino-progetto.md`, il diario in `claude/macchina-da-vicino-diario.md`.

Dipendenze: `ffmpeg`, `ffprobe`, Python 3 con `pyyaml`, `numpy`, `faster-whisper` (`pip install --break-system-packages faster-whisper`). La chiave Gemini è nelle istruzioni del progetto; il codice la legge da `GEMINI_API_KEY`.

Nota: con la versione di PyAV installata nell'ambiente, faster-whisper non apre i file direttamente (`metadata_errors`): l'audio si decodifica con ffmpeg e si passa come array, come fa `controlli.py`.

## Come si usa (giro di prova sui quiz)

```
# 1. controlli in codice e trascrizione (gratis)
python3 -I codice/controlli.py video lavoro/controlli
# 2. correzioni automatiche di volume e coda (gratis), poi misure sul video corretto
#    (vedi lo script inline nel diario: correzioni.correggi + controlli.probe/volume/fermi/tagli + schermo.fasce)
# 3. i due revisori sui 40 reel di taratura
ZONE=1 MISURE=lavoro/controlli_corr VIDEO=video_corr python3 -I codice/taratura.py giro3
```

## `codice/controlli.py`

```python
"""Controlli in codice sui reel (gratuiti): misure tecniche + trascrizione della voce.

Uso: python3 -I controlli.py <cartella_video> <cartella_uscita>
Per ogni video scrive <uscita>/<nome>.json con misure e trascrizione.
Si puo' rilanciare: salta i video gia' fatti.
"""
import json
import os
import re
import subprocess
import sys


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


def probe(path):
    out = run(["ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_streams", path]).stdout
    d = json.loads(out)
    v = next(s for s in d["streams"] if s["codec_type"] == "video")
    return {
        "durata_s": round(float(d["format"]["duration"]), 2),
        "larghezza": v["width"],
        "altezza": v["height"],
        "audio": any(s["codec_type"] == "audio" for s in d["streams"]),
    }


def volume(path):
    err = run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-af", "ebur128=peak=true", "-f", "null", "-"]).stderr
    lufs = re.findall(r"I:\s+(-?[\d.]+) LUFS", err)
    peak = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", err)
    return {
        "loudness_lufs": float(lufs[-1]) if lufs else None,
        "picco_dbfs": float(peak[-1]) if peak else None,
    }


def fermi(path, soglia_s=8.0):
    """Tratti in cui l'immagine resta ferma (freezedetect)."""
    err = run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-vf",
               f"freezedetect=n=-50dB:d={soglia_s}", "-map", "0:v:0", "-f", "null", "-"]).stderr
    starts = [float(x) for x in re.findall(r"freeze_start: ([\d.]+)", err)]
    durs = [float(x) for x in re.findall(r"freeze_duration: ([\d.]+)", err)]
    return [{"da_s": round(s, 1), "durata_s": round(d, 1)} for s, d in zip(starts, durs)]


def tagli(path):
    """Numero di cambi di scena (scdet)."""
    err = run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-vf", "scdet=threshold=12",
               "-map", "0:v:0", "-f", "null", "-"]).stderr
    return len(re.findall(r"lavfi.scd.time: ([\d.]+)", err))


_model = None


def trascrivi(path):
    global _model
    if _model is None:
        from faster_whisper import WhisperModel
        _model = WhisperModel("small", device="cpu", compute_type="int8")
    import numpy as np
    raw = subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-i", path, "-ac", "1", "-ar", "16000",
                          "-f", "f32le", "-"], capture_output=True).stdout
    audio = np.frombuffer(raw, dtype=np.float32)
    segs, _info = _model.transcribe(audio, language="it", vad_filter=True, beam_size=1)
    segs = list(segs)
    testo = " ".join(s.text.strip() for s in segs)
    return {
        "testo": testo,
        "segmenti": [{"da": round(s.start, 1), "a": round(s.end, 1), "t": s.text.strip()} for s in segs],
        "fine_voce_s": round(segs[-1].end, 1) if segs else None,
        "inizio_voce_s": round(segs[0].start, 1) if segs else None,
    }


def controlla(path):
    m = probe(path)
    m.update(volume(path))
    m["fermi_oltre_8s"] = fermi(path)
    m["tagli"] = tagli(path)
    m["voce"] = trascrivi(path)
    fv = m["voce"]["fine_voce_s"]
    m["coda_s"] = round(m["durata_s"] - fv, 1) if fv is not None else None
    m["tagli_al_minuto"] = round(m["tagli"] / (m["durata_s"] / 60), 1) if m["durata_s"] else None
    # avvisi oggettivi (diventano modifiche gratuite)
    avvisi = []
    if m["picco_dbfs"] is not None and m["picco_dbfs"] > -1.0:
        avvisi.append(f"picco audio {m['picco_dbfs']} dBFS: abbassare il volume (limite -1 dBFS)")
    if m["coda_s"] is not None and m["coda_s"] > 3.0:
        avvisi.append(f"coda finale di {m['coda_s']} s dopo la voce: accorciare sotto i 3 s")
    for f in m["fermi_oltre_8s"]:
        avvisi.append(f"immagine ferma {f['durata_s']} s da {f['da_s']} s: aggiungere movimento o un cambio")
    m["avvisi"] = avvisi
    return m


def main():
    src, dst = sys.argv[1], sys.argv[2]
    os.makedirs(dst, exist_ok=True)
    for name in sorted(os.listdir(src)):
        if not name.endswith(".mp4"):
            continue
        out = os.path.join(dst, name[:-4] + ".json")
        if os.path.exists(out):
            continue
        m = controlla(os.path.join(src, name))
        with open(out, "w") as fh:
            json.dump(m, fh, ensure_ascii=False, indent=1)
        print(name, m["durata_s"], "s", len(m["avvisi"]), "avvisi", flush=True)


if __name__ == "__main__":
    main()
```

## `codice/correzioni.py`

```python
"""Correzioni automatiche in codice (gratuite), fatte prima del revisore del reel.

1. Volume: normalizzazione a -14 LUFS con picco massimo -1,5 dBTP (loudnorm a due passaggi).
2. Coda: se dopo l'ultima frase della voce restano più di 3 s, il video si taglia a fine voce + 2,5 s,
   con dissolvenza dell'audio nell'ultimo mezzo secondo.
Funzionano anche sui reel già finiti, senza i materiali di partenza.

Uso: python3 -I correzioni.py <video_in> <misure.json> <video_out>
"""
import json
import re
import subprocess
import sys

LUFS = -14.0
TP = -1.5
CODA_MAX = 3.0
CODA_TENUTA = 2.5


def misura_loudnorm(path):
    err = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-af",
                          f"loudnorm=I={LUFS}:TP={TP}:LRA=11:print_format=json", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    blocco = err[err.rfind("{"):err.rfind("}") + 1]
    return json.loads(blocco)


def correggi(src, misure, dst):
    fatto = []
    durata = misure["durata_s"]
    fine = misure.get("voce", {}).get("fine_voce_s")
    taglio = None
    if fine is not None and durata - fine > CODA_MAX:
        taglio = round(fine + CODA_TENUTA, 2)
        fatto.append(f"coda accorciata da {round(durata - fine, 1)} s a {CODA_TENUTA} s")
    ln = misura_loudnorm(src)
    af = (f"loudnorm=I={LUFS}:TP={TP}:LRA=11:measured_I={ln['input_i']}:measured_TP={ln['input_tp']}:"
          f"measured_LRA={ln['input_lra']}:measured_thresh={ln['input_thresh']}:offset={ln['target_offset']}:"
          f"linear=true")
    if taglio:
        af += f",afade=t=out:st={taglio - 0.5}:d=0.5"
    cmd = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-i", src]
    if taglio:
        cmd += ["-t", str(taglio)]
    cmd += ["-af", af, "-ar", "48000", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
            "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", dst]
    subprocess.run(cmd, check=True)
    fatto.append(f"volume portato a {LUFS} LUFS, picco {TP} dBTP (prima {ln['input_i']} LUFS, picco {ln['input_tp']})")
    return fatto


if __name__ == "__main__":
    src, mis, dst = sys.argv[1:4]
    print(json.dumps(correggi(src, json.load(open(mis)), dst), ensure_ascii=False))
```

## `codice/schermo.py`

```python
"""Misura in codice quanto dello schermo è usato: per ogni fotogramma campionato, densità di dettaglio
(gradiente) nelle tre fasce orizzontali. Una fascia «vuota» ha quasi solo fondo uniforme."""
import subprocess
import numpy as np

W, H = 135, 240


def fotogrammi(path, n=16, durata=None):
    if durata is None:
        out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                             capture_output=True, text=True).stdout
        durata = float(out)
    fps = n / durata
    raw = subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-i", path, "-vf",
                          f"fps={fps:.5f},scale={W}:{H},format=gray", "-f", "rawvideo", "-"],
                         capture_output=True).stdout
    k = len(raw) // (W * H)
    return np.frombuffer(raw[:k * W * H], dtype=np.uint8).reshape(k, H, W).astype(np.float32)


def fasce(path, soglia=4.0):
    fr = fotogrammi(path)
    gy = np.abs(np.diff(fr, axis=1))[:, :, :-1]
    gx = np.abs(np.diff(fr, axis=2))[:, :-1, :]
    g = gx + gy
    t = g.shape[1] // 3
    dens = np.stack([g[:, :t].mean(axis=(1, 2)), g[:, t:2 * t].mean(axis=(1, 2)), g[:, 2 * t:].mean(axis=(1, 2))], 1)
    vuoto_basso = float((dens[:, 2] < soglia).mean())
    return {"dettaglio_fasce": dens.round(1).tolist(), "terzo_basso_vuoto_quota": round(vuoto_basso, 2)}
```

## `codice/revisori.py`

```python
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


def rivedi_contenuto(rubrica, quartiere, titolo, sottotitolo, testo_voce, didascalia="", fonti=None, zone=None):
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
                      "fatti_senza_fonte. Segnala però nei motivi un fatto che ti sembra sbagliato.")
    else:
        nota_fonti = ("Fonti allegate:\n" + "\n".join("- " + f for f in fonti) +
                      "\nMetti in fatti_senza_fonte ogni fatto detto nel reel che queste fonti non coprono.")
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
```

## `codice/taratura.py`

```python
"""Taratura dei due revisori sui quiz che hanno già i voti del foglio voti.

Uso: python3 -I codice/taratura.py <giro> [risoluzione]
Scrive lavoro/taratura/<giro>/<id>.json e stampa il confronto con i voti esistenti.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import revisori as R  # noqa: E402

NOMI = {"prati": "Prati", "trieste-salario": "Trieste-Salario", "montesacro": "Montesacro", "pietralata": "Pietralata",
        "centocelle": "Centocelle", "torre-angela": "Torre Angela", "cinecitta": "Cinecittà", "garbatella": "Garbatella",
        "torrino": "Torrino", "ostia": "Ostia", "marconi": "Marconi", "monteverde": "Monteverde", "aurelio": "Aurelio",
        "primavalle": "Primavalle", "cassia": "Cassia", "trieste": "Trieste-Salario", "torreangela": "Torre Angela"}


def main():
    giro = sys.argv[1]
    ris = sys.argv[2] if len(sys.argv) > 2 else None
    solo = os.environ.get("SOLO")  # contenuto | reel | vuoto = entrambi
    out = f"lavoro/taratura/{giro}"
    os.makedirs(out, exist_ok=True)
    reels = {x["id"]: x for x in json.load(open("dati/quiz-data.json"))["reels"]}
    ids = json.load(open("dati/taratura-ids.json"))
    rub = {"Il Quizzone": R.carica_rubrica("il-quizzone"), "Una è falsa": R.carica_rubrica("una-e-falsa")}
    for i in ids:
        x = reels[i]
        f = os.path.join(out, i + ".json")
        prev = json.load(open(f)) if os.path.exists(f) else {}
        nome_file = os.path.basename(x["video"])[:-4]
        dir_m = os.environ.get("MISURE", "lavoro/controlli")
        dir_v = os.environ.get("VIDEO", "video")
        m = json.load(open(f"{dir_m}/{nome_file}.json"))
        r = rub["Il Quizzone" if x["ep"].startswith("Il Quizzone") else "Una è falsa"]
        q = NOMI.get(x["q"], x["q"])
        try:
            if solo in (None, "", "contenuto") and "contenuto" not in prev:
                slug_acc = {"trieste": "trieste-salario", "torreangela": "torre-angela"}.get(x["q"], x["q"])
                zone = R.account(slug_acc)["zone"] if os.environ.get("ZONE") else None
                prev["contenuto"] = R.rivedi_contenuto(r, q, x["title"], x["sub"], m["voce"]["testo"], zone=zone)
            if solo in (None, "", "reel") and "reel" not in prev:
                prev["reel"] = R.rivedi_reel(r, q, f"{dir_v}/{nome_file}.mp4", m, risoluzione=ris)
        except R.TettoSuperato as e:
            print("FERMO:", e)
            break
        prev["fable"] = x["fable"]
        prev["id"] = i
        prev["avvisi_codice"] = m["avvisi"]
        json.dump(prev, open(f, "w"), ensure_ascii=False, indent=1)
        print(i, "C", prev.get("contenuto", {}).get("voto"), "/", x["fable"]["c"],
              "R", prev.get("reel", {}).get("voto"), "/", x["fable"]["r"], flush=True)
    confronta(out)


def confronta(out):
    rows = [json.load(open(os.path.join(out, f))) for f in sorted(os.listdir(out)) if f.endswith(".json")]
    for chiave, fk in (("contenuto", "c"), ("reel", "r")):
        pares = [(r[chiave]["voto"], r["fable"][fk]) for r in rows if chiave in r]
        if not pares:
            continue
        n = len(pares)
        mae = sum(abs(a - b) for a, b in pares) / n
        media_g = sum(a for a, _ in pares) / n
        media_f = sum(b for _, b in pares) / n
        mg, mf = media_g, media_f
        cov = sum((a - mg) * (b - mf) for a, b in pares)
        va = sum((a - mg) ** 2 for a, _ in pares) ** 0.5
        vb = sum((b - mf) ** 2 for _, b in pares) ** 0.5
        corr = cov / (va * vb) if va and vb else float("nan")
        acc = sum((a >= 6.5) == (b >= 6.5) for a, b in pares) / n
        print(f"{chiave}: n={n} media gemini {mg:.2f} / foglio {mf:.2f}, scarto medio {mae:.2f}, "
              f"correlazione {corr:.2f}, accordo su soglia 6,5 {acc:.0%}")


if __name__ == "__main__":
    main()
```

## `rubriche/_modello.yaml`

```yaml
# MODELLO DI RUBRICA · macchina «da vicino» (versione 0, 20 novembre 2026)
# Per creare una rubrica nuova: copia questo file con il nome della rubrica
# (per esempio la-mia-rubrica.yaml), compila i campi e salvalo nella cartella rubriche/.
# La macchina legge il file e crea il flusso: ricerca dei soggetti, produzione,
# due revisori, coda di conferma, calendario.
# I campi segnati «obbligatorio» servono per partire; gli altri migliorano il risultato.

nome: ""                      # obbligatorio. Come si vede in pagina, es. «Chi era?»
slug: ""                      # obbligatorio. Minuscolo con trattini, es. chi-era
stato: bozza                  # bozza | prova | attiva | ferma
promessa: ""                  # obbligatorio. In una frase: che cosa ottiene chi guarda
pubblico: "chi abita nel quartiere o ci passa ogni giorno"

calendario:
  giorno: ""                  # lunedì … domenica (la settimana tipo)
  riserva: false              # true se la rubrica copre i posti delle rubriche rimaste senza scorta
  carosello: true             # se dal reel si fa anche il carosello (esce almeno 30 giorni dopo)

reel:
  durata_s: [40, 60]          # minimo e massimo
  voce: Umbriel               # Umbriel (maschile) o Vindemiatrix (femminile), Gemini TTS
  modello_voce: gemini-3.1-flash-tts-preview
  musica: ""                  # etichetta del catalogo musica del magazzino (si riusa)
  struttura:                  # obbligatorio. I momenti del reel, in ordine, con i tempi
    - {momento: aggancio, da_s: 0, a_s: 2, cosa: "nome del quartiere e la sfida o la promessa"}
    # Nome del quartiere in apertura: si usa il campo «apertura» di dati/account.yaml
    # (per Prati, Trieste e Salario, Cinecittà, Torrino, Marconi, Aurelio, Cassia: «quartiere …»; poi basta il nome).
    - {momento: "", da_s: 0, a_s: 0, cosa: ""}
    - {momento: uscita, da_s: 0, a_s: 0, cosa: "una domanda vera a chi guarda"}
  stile: ""                   # aspetto grafico: caratteri, colori, elementi ricorrenti
  codice: ""                  # dove sta il codice di produzione nel repository della macchina

soggetti:
  materia: limitata           # limitata (si esaurisce per quartiere) | illimitata
  fonti: []                   # dove cercare i soggetti, in ordine (Wikidata, OpenStreetMap, …)
  regole: []                  # che cosa deve avere un soggetto per entrare
  esclusi: []                 # che cosa non si fa mai (es. persone viventi, cronaca, salute)
  fatti_con_fonte: true       # ogni fatto detto nel reel deve avere una fonte che si apre
  esaurito_quando: "la ricerca non trova soggetti nuovi che rispettano le regole"

revisore_contenuto:           # volto 1: legge testo, didascalia e fonti
  criteri: []                 # obbligatorio. Che cosa rende il contenuto interessante qui
  esempi_buoni: []            # reel o soggetti riusciti, con il perché
  esempi_cattivi: []          # reel o soggetti deboli, con il perché

revisore_reel:                # volto 2: guarda il video con l'audio
  criteri: []                 # obbligatorio. Che cosa rende il reel ben fatto qui
  difetti_noti: []            # errori già visti in questa rubrica da controllare sempre

didascalia:
  modello: ""                 # schema della didascalia, con {quartiere}, {titolo}, {fonti}
  hashtag: []
  crediti: true               # crediti delle immagini in fondo

soglie:                       # se mancano valgono quelle della macchina
  contenuto: 6.5
  reel: 6.5
```

## `rubriche/il-quizzone.yaml`

```yaml
nome: "Il Quizzone"
slug: il-quizzone
stato: prova
promessa: "Una domanda sul tuo quartiere in stile telequiz d'epoca: indovini prima dello scadere?"
pubblico: "chi abita nel quartiere o ci passa ogni giorno"

calendario:
  giorno: lunedì
  riserva: true
  carosello: true

reel:
  durata_s: [40, 60]
  voce: Umbriel
  modello_voce: gemini-3.1-flash-tts-preview
  musica: "vip-jazz-cool-01"
  struttura:
    - {momento: aggancio, da_s: 0, a_s: 2, cosa: "quartiere (con il nome di apertura di dati/account.yaml, es. «quartiere Marconi») e anno della domanda, televisore che si accende"}
    - {momento: sigla e ruota, da_s: 2, a_s: 8, cosa: "«Ed ecco a voi il Quizzone di …», la ruota sceglie il tema"}
    - {momento: domanda, da_s: 8, a_s: 15, cosa: "domanda con tre risposte A B C e cinque secondi di tempo"}
    - {momento: rivelazione, da_s: 15, a_s: 30, cosa: "risposta attaccata allo scadere, con immagine e una riga di spiegazione"}
    - {momento: raddoppio, da_s: 30, a_s: 45, cosa: "seconda domanda più difficile, risposta nei commenti"}
    - {momento: uscita, da_s: 45, a_s: 50, cosa: "invito a rispondere, coda sotto i 3 secondi"}
  stile: "pelle d'epoca decisa dall'anno della domanda (bianco e nero, seppia, videocassetta, studio TV), contatore dell'anno, tabellone con tre risposte, colore dell'account"
  codice: "da portare nel repository: claude/quiz-del-quartiere-codice.md e claude/quiz-del-quartiere-codice-serie.md"

soggetti:
  materia: illimitata
  fonti:
    - "fatti già verificati delle altre rubriche (Chi era?, VIP, Scritto qui, Dipinto qui)"
    - "Wikipedia in italiano e Wikidata (API ufficiali con la firma del progetto)"
    - "foto d'epoca con licenza libera su Wikimedia Commons e Openverse"
  regole:
    - "chi è di zona deve poter rispondere per esperienza o per curiosità del posto, non per cultura generale"
    - "la risposta sta in una riga"
    - "il legame con il quartiere si vede o si sente nei primi secondi"
  esclusi:
    - "persone viventi"
    - "cronaca e salute"
    - "domande che nascono solo dal nome di una via e chiedono cultura generale"
  fatti_con_fonte: true
  esaurito_quando: "mai: la materia è illimitata"

revisore_contenuto:
  criteri:
    - "la domanda riguarda qualcosa che chi abita nel quartiere vede, usa o ha sentito raccontare"
    - "non è cultura generale travestita da quiz di quartiere (es. un personaggio storico che dà il nome a una via, senza legame col posto)"
    - "la risposta giusta non è ovvia per un romano qualunque, ma non è impossibile per chi è di zona"
    - "la spiegazione dopo la risposta aggiunge un fatto curioso e locale"
    - "il raddoppio è più difficile ma sullo stesso tema"
  esempi_buoni:
    - "Montesacro 1: un cranio di Neanderthal in una cava sull'Aniene, a Saccopastore: sorpresa vera e locale (voto 8,5)"
    - "Centocelle 1: Wilbur Wright a Centocelle, primo aeroporto italiano (voto 8,5)"
    - "Monteverde 3: l'esplosione della polveriera del 1891, storia forte e poco nota (voto 8,5)"
  esempi_cattivi:
    - "Prati 1: «Palazzaccio» lo sa ogni romano, nessuna sfida per chi abita a Prati (voto 4,5)"
    - "Garbatella 2: Magellano e il primo giro del mondo, domanda da quiz scolastico (voto 3,5)"
    - "Pietralata 2: Mozart e il Miserere, quiz generico: di Pietralata c'è solo la targa della via (voto 4)"

revisore_reel:
  criteri:
    - "nei primi 2 secondi si capisce il quartiere e che è un quiz"
    - "la domanda arriva presto (entro circa 12 secondi)"
    - "immagini pertinenti alla domanda e alla risposta, non ripetute"
    - "nessun cartello di solo testo oltre 3 secondi, nessuna immagine ferma oltre 8"
    - "tutto lo schermo è usato"
    - "la risposta ha un'immagine sua"
    - "coda dopo l'ultima frase sotto i 3 secondi"
    - "audio senza picchi né frasi più forti delle altre"
  difetti_noti:
    - "la domanda arriva tra 19 e 23 secondi: apertura troppo lunga"
    - "coda media 3,8 secondi (30 reel su 45 sopra i 3)"
    - "6 risposte senza immagine"

didascalia:
  modello: "Il Quizzone di {quartiere}: {domanda}\nScrivi A, B o C nei commenti. E il raddoppio?\n\nFonti: {fonti}\n{crediti}"
  hashtag: []
  crediti: true

soglie:
  contenuto: 6.5
  reel: 6.5
```

## `rubriche/una-e-falsa.yaml`

```yaml
nome: "Una è falsa"
slug: una-e-falsa
stato: prova
promessa: "Tre fatti sul tuo quartiere, uno è inventato: lo scopri prima della fine?"
pubblico: "chi abita nel quartiere o ci passa ogni giorno"

calendario:
  giorno: sabato
  riserva: true
  carosello: true

reel:
  durata_s: [40, 60]
  voce: Vindemiatrix
  modello_voce: gemini-3.1-flash-tts-preview
  musica: "vip-basso-giocoso-03"
  struttura:
    - {momento: aggancio, da_s: 0, a_s: 2, cosa: "quartiere (con il nome di apertura di dati/account.yaml, es. «tre cose sul quartiere Cassia») e sfida: «tre fatti, uno è falso»"}
    - {momento: carte, da_s: 2, a_s: 25, cosa: "tre carte, ognuna con un fatto, un'immagine e il numero"}
    - {momento: domanda, da_s: 25, a_s: 30, cosa: "«Quale è falsa? Quattro secondi»"}
    - {momento: verdetti, da_s: 30, a_s: 45, cosa: "timbri vero, vero, falso e la correzione della bugia"}
    - {momento: uscita, da_s: 45, a_s: 50, cosa: "«Ci sei cascato?» e invito a dire il numero nei commenti"}
  stile: "carte di carta con il numero, timbri vero e falso, colore dell'account"
  codice: "da portare nel repository: claude/quiz-del-quartiere-codice.md e claude/quiz-del-quartiere-codice-serie.md"

soggetti:
  materia: illimitata
  fonti:
    - "fatti già verificati delle altre rubriche"
    - "Wikipedia in italiano e Wikidata (API ufficiali con la firma del progetto)"
  regole:
    - "i due fatti veri sono locali e sorprendenti, con fonte"
    - "la bugia è verosimile: si smaschera solo sapendo qualcosa del quartiere"
    - "la correzione della bugia insegna un fatto vero"
  esclusi:
    - "persone viventi"
    - "cronaca e salute"
    - "bugie troppo facili (una data impossibile, un errore che sa chiunque)"
  fatti_con_fonte: true
  esaurito_quando: "mai: la materia è illimitata"

revisore_contenuto:
  criteri:
    - "i tre fatti sono del quartiere, non di Roma in generale"
    - "i fatti veri sono sorprendenti per chi ci abita"
    - "la bugia è verosimile e non si scopre per cultura generale"
    - "la correzione della bugia aggiunge un fatto vero e interessante"
  esempi_buoni:
    - "Cinecittà 3: Quadraro da una torre quadrata, la cupola di Don Bosco, gli sfollati negli studi che bruciano l'archivio per scaldarsi (voto 8)"
    - "Cassia 2: il pallone di Napoleone sulla Tomba di Nerone, l'origine del nome Labaro (voto 8)"
  esempi_cattivi:
    - "Marconi 1: «Marconi era nato a Roma», bugia troppo facile (voto 5,5)"
    - "Prati 1: la bugia è un numero di rione, pignoleria e non sorpresa (voto 5)"

revisore_reel:
  criteri:
    - "nei primi 2 secondi si capisce il quartiere e la sfida"
    - "le carte si leggono anche senza audio"
    - "tutto lo schermo è usato: niente metà bassa vuota"
    - "la tabella finale non resta ferma oltre 8 secondi"
    - "il «Ci sei cascato?» o una chiusura equivalente c'è"
    - "coda dopo l'ultima frase sotto i 3 secondi"
    - "audio senza picchi né frasi più forti delle altre"
  difetti_noti:
    - "metà bassa dello schermo vuota"
    - "tabella finale ferma 8-12 secondi in 13 reel"
    - "«Ci sei cascato?» presente solo in 2 reel"

didascalia:
  modello: "Una è falsa, a {quartiere}: quale? Scrivi 1, 2 o 3 nei commenti.\n\nFonti: {fonti}\n{crediti}"
  hashtag: []
  crediti: true

soglie:
  contenuto: 6.5
  reel: 6.5
```

## `dati/account.yaml`

```yaml
# I 15 account «<Quartiere> da vicino»: zone che ogni account copre.
# Fonte: elenco delle zone usato per Scritto qui (claude/scritto-qui-prompt-chatgpt.md, punto 1).
# Un fatto che succede in una di queste zone è «del quartiere» per l'account.
# apertura: come si nomina il quartiere la prima volta, all'inizio del reel (voce e prima scritta).
# Regola di Riccardo del 21 novembre 2026: sette nomi da soli fanno pensare ad altro e vanno con «quartiere»;
# dopo l'apertura basta il nome. Il nome dell'account non cambia («Marconi da vicino»).
prati: {nome: Prati, apertura: "quartiere Prati", con_quartiere: true, nomi_ambigui: [Prati], municipio: I, zone: [Prati, Della Vittoria, Mazzini, piazza Cavour, via Cola di Rienzo, piazza Risorgimento, Trionfale basso, lungotevere]}
trieste-salario: {nome: Trieste-Salario, apertura: "quartieri Trieste e Salario", con_quartiere: true, nomi_ambigui: [Trieste, Salario], municipio: II, zone: [Trieste, Salario, Coppedè, Africano (viale Libia), Nomentano, Villa Ada, Villa Torlonia, Villa Paganini, Parioli solo al confine]}
montesacro: {nome: Montesacro, apertura: "Montesacro", municipio: III, zone: [Città Giardino, Talenti, Tufello, Val Melaina, Vigne Nuove, Serpentara, Nuovo Salario, Fidene, Bufalotta, Conca d'Oro, Ponte Tazio, Ponte Nomentano]}
pietralata: {nome: Pietralata, apertura: "Pietralata", municipio: IV, zone: [Pietralata, Tiburtino, Casal Bruciato, Ponte Mammolo, Rebibbia, Casal de' Pazzi, San Basilio, Portonaccio]}
centocelle: {nome: Centocelle, apertura: "Centocelle", municipio: V, zone: [Centocelle, Alessandrino, Quarticciolo, Tor Tre Teste, Gordiani, Prenestino, Villa De Sanctis, Torpignattara, Pigneto]}
torre-angela: {nome: Torre Angela, apertura: "Torre Angela", municipio: VI, zone: [Torre Angela, Tor Bella Monaca, Torre Maura, Torre Gaia, Giardinetti, Borghesiana, Finocchio, Ponte di Nona, Lunghezza, Tor Vergata]}
cinecitta: {nome: Cinecittà, apertura: "quartiere Cinecittà", con_quartiere: true, nomi_ambigui: [Cinecittà, Cine Città], municipio: VII, zone: [Cinecittà, Don Bosco, Tuscolano, Quadraro, Quarto Miglio, Appio Claudio, Lamaro, Romanina, Parco degli Acquedotti, Capannelle]}
garbatella: {nome: Garbatella, apertura: "Garbatella", municipio: VIII, zone: [Garbatella, Ostiense, San Paolo, Montagnola, Tor Marancia, Navigatori]}
torrino: {nome: Torrino, apertura: "quartiere Torrino", con_quartiere: true, nomi_ambigui: [Torrino], municipio: IX, zone: [Torrino, Mostacciano, Spinaceto, Tor de' Cenci, Decima, Vitinia, EUR, Laurentino, Fonte Ostiense, Mezzocammino]}
ostia: {nome: Ostia, apertura: "Ostia", municipio: X, zone: [Ostia Lido, Ostia Antica, Acilia, Casal Palocco, Infernetto, Castel Fusano, Idroscalo, Dragona, Axa]}
marconi: {nome: Marconi, apertura: "quartiere Marconi", con_quartiere: true, nomi_ambigui: [Marconi], municipio: XI, zone: [viale Marconi, Portuense, Magliana, Trullo, Corviale, Pian Due Torri, Villa Bonelli, ponte Marconi]}
monteverde: {nome: Monteverde, apertura: "Monteverde", municipio: XII, zone: [Monteverde Vecchio e Nuovo, Donna Olimpia, Gianicolense, Villa Pamphilj, Villa Sciarra, Colli Portuensi, Gianicolo]}
aurelio: {nome: Aurelio, apertura: "quartiere Aurelio", con_quartiere: true, nomi_ambigui: [Aurelio], municipio: XIII, zone: [Aurelio, Boccea, Valle Aurelia, Baldo degli Ubaldi, Gregorio VII, Cornelia, Casalotti, Montespaccato, Villa Carpegna]}
primavalle: {nome: Primavalle, apertura: "Primavalle", municipio: XIV, zone: [Primavalle, Torrevecchia, Monte Mario, Balduina, Trionfale, Ottavia, Pineta Sacchetti, Torresina, Santa Maria della Pietà]}
cassia: {nome: Cassia, apertura: "quartiere Cassia", con_quartiere: true, nomi_ambigui: [Cassia], municipio: XV, zone: [Cassia, Ponte Milvio, Vigna Clara, Corso Francia, Tor di Quinto, Tomba di Nerone, Grottarossa, Saxa Rubra, Prima Porta, Labaro, La Giustiniana, La Storta]}
```

## `codice/regole.py`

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
```

## Pagina-coda

La pagina è l'artefatto «Coda da confermare» (slug `4a9fe448-ca84-4594-b040-d718f1572d72`): il codice si legge con `read_file` (`index.html`). Dichiarazione: `db` con regole `""` read view / write interact e `coda` read view / write admin, più `user`. Collezioni: `coda/<id>` (scritta dalla macchina, un documento per contenuto) e `decisioni/<id>` (scritta dalla pagina: `esito` approva | modifica | boccia, `nota`, `quando`, `versione`, `letto`). La macchina legge le decisioni con `db_list` e, quando le prende in carico, scrive `letto: true`.
