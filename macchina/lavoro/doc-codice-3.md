# Macchina «da vicino» · codice, parte 3

Aggiornato al 23 novembre 2026. Si aggiunge alle parti 1 e 2 (`claude/macchina-da-vicino-codice.md`, `claude/macchina-da-vicino-codice-2.md`): i template delle altre quattro rubriche e i programmi del ripasso dei reel già fatti.

## Modifiche ai file delle parti 1 e 2

- `codice/controlli.py`: il modello della trascrizione si sceglie con la variabile `WHISPER_MODELLO` (predefinito `small`; il ripasso del 23 novembre ha usato `base`, circa tre volte più veloce).
- `codice/revisori.py`, `rivedi_contenuto(..., trascrizione=False)`: con `trascrizione=True` il revisore sa che il testo è una trascrizione automatica e non mette in `fatti_dubbi` gli errori di ascolto (per esempio «dell'810» per «dell'Ottocento»).
- `coda/index.html`: la pagina legge anche il file `coda.json` pubblicato con la pagina (molti reel insieme, senza scrivere nel database); a parità di id valgono i documenti della collezione `coda`.
- Chiave Gemini: in `~/.config/davicino/gemini.key` (permessi 600), dalle istruzioni del progetto; si passa con `GEMINI_API_KEY=$(cat ~/.config/davicino/gemini.key)`.

## Come si rifà il ripasso

```
python3 innesto/inventario.py            # dopo aver scaricato e scompattato gli zip in innesto/estratti/
nohup python3 innesto/misura.py &        # controlli gratuiti, circa 20 s a reel su 2 processori
GEMINI_API_KEY=$(cat ~/.config/davicino/gemini.key) TETTO_EUR=4.5 nohup python3 innesto/rivedi_tutti.py &
python3 innesto/prepara_coda.py          # anteprime 540×960, poi ricodificate a 432×768 crf 32 per stare nei 256 MiB della pagina
```

Limiti della pagina-coda: al massimo 64 MiB e 256 file per pubblicazione, 256 MiB per versione. Con 147 reel le anteprime a 432×768 (circa 0,9 MB l'una) stanno in circa 170 MB.

## `rubriche/chi-era.yaml`

Template di Chi era? (23 novembre, dai documenti della rubrica).

```yaml
nome: "Chi era?"
slug: chi-era
stato: prova
promessa: "Passi ogni giorno sotto quella targa: ecco chi era, con un episodio che non ti aspetti e il suo legame con il quartiere."
pubblico: "chi abita nel quartiere o ci passa ogni giorno"

calendario:
  giorno: martedì
  riserva: false
  carosello: true

reel:
  durata_s: [55, 70]
  voce: "Gemini TTS (voce della rubrica)"
  modello_voce: gemini-3.1-flash-tts-preview
  musica: "dal catalogo chi-era del magazzino"
  struttura:
    - {momento: aggancio, da_s: 0, a_s: 2, cosa: "l'immagine più forte, il nome della zona in grande (con il nome di apertura di dati/account.yaml) e la frase-aggancio in due righe"}
    - {momento: targa e mappa, da_s: 2, a_s: 8, cosa: "la targa della via sopra la mappa vera (OpenStreetMap), via in oro, zona e municipio"}
    - {momento: episodio, da_s: 8, a_s: 50, cosa: "un solo episodio con una sorpresa, non la biografia in ordine di date; da 9 a 14 scene"}
    - {momento: chiusura, da_s: 50, a_s: 62, cosa: "torna al luogo, con una domanda sul luogo detta e scritta"}
    - {momento: uscita, da_s: 62, a_s: 65, cosa: "cartello finale, coda di 3 secondi"}
  stile: "Bebas Neue per i titoli, targa stradale, mappa OSM con la via in oro, cartellini che dicono che cosa si vede davvero"
  codice: "claude/chi-era-codice.md e claude/chi-era-codice-puntate-5-6.md"

soggetti:
  materia: limitata
  fonti:
    - "vie e piazze del quartiere intitolate a persone (OpenStreetMap, toponomastica di Roma Capitale)"
    - "Wikipedia in italiano e Wikidata (API ufficiali con la firma del progetto)"
    - "immagini con licenza libera su Wikimedia Commons e Openverse"
  regole:
    - "il legame della persona o della via con il quartiere sta in una fonte annotata"
    - "un episodio con una sorpresa, raccontabile in un minuto"
  esclusi:
    - "fotografie di persone"
    - "marchi"
    - "persone viventi e politici in carica"
  fatti_con_fonte: true
  esaurito_quando: "non restano vie del quartiere intitolate a persone con un episodio forte e una fonte"

revisore_contenuto:
  criteri:
    - "c'è un episodio con una sorpresa vera, non una biografia in ordine di date"
    - "il legame con il quartiere (la via, il luogo, la vita della persona) è chiaro e ha una fonte"
    - "chi abita lì impara qualcosa sulla via che vede ogni giorno"
    - "la domanda finale riguarda il luogo e invita a rispondere"
  esempi_buoni: []
  esempi_cattivi: []

revisore_reel:
  criteri:
    - "nei primi 2 secondi l'immagine più forte, il nome della zona e la frase-aggancio"
    - "la targa e la mappa fanno capire subito di quale via si parla"
    - "da 9 a 14 scene, nessuna immagine ferma oltre 8 secondi, nessun cartello di solo testo oltre 3"
    - "nessuna fotografia di persone, nessun marchio"
    - "i cartellini dicono che cosa si vede davvero"
    - "chiusura sul luogo con la domanda detta e scritta, coda di circa 3 secondi"
    - "tutto lo schermo è usato; audio senza picchi"
  difetti_noti: []

didascalia:
  modello: "Chi era? {persona}, {via}.\n{episodio in una riga}\n\n{domanda}\n\nFonti: {fonti}\n{crediti}"
  hashtag: []
  crediti: true

soglie:
  contenuto: 6.5
  reel: 6.5
```

## `rubriche/vip-del-quartiere.yaml`

Template dei VIP del quartiere.

```yaml
nome: "I VIP del quartiere"
slug: vip-del-quartiere
stato: prova
promessa: "Un personaggio famoso che è nato, cresciuto o ha vissuto proprio qui: dove, e la storia che lo lega al quartiere."
pubblico: "chi abita nel quartiere o ci passa ogni giorno"

calendario:
  giorno: venerdì
  riserva: false
  carosello: true

reel:
  durata_s: [40, 60]
  voce: "Gemini TTS (voce della rubrica)"
  modello_voce: gemini-3.1-flash-tts-preview
  musica: "dal catalogo vip del magazzino"
  struttura:
    - {momento: aggancio, da_s: 0, a_s: 2, cosa: "la frase o l'immagine più forte con il nome del quartiere (nome di apertura di dati/account.yaml), a schermo e a voce"}
    - {momento: storia, da_s: 2, a_s: 45, cosa: "chi è e il legame con un luogo preciso del quartiere, raccontato attraverso i luoghi della sua storia"}
    - {momento: chiusura, da_s: 45, a_s: 55, cosa: "una domanda detta e scritta"}
    - {momento: uscita, da_s: 55, a_s: 58, cosa: "al massimo 3 secondi dopo l'ultima parola"}
  stile: "luoghi veri della storia della persona, cartellini con il credito delle foto"
  codice: "claude/vip-del-quartiere-codice.md e claude/vip-del-quartiere-codice-16-novembre.md"

soggetti:
  materia: limitata
  fonti:
    - "elenco della rubrica (claude/vip-del-quartiere-elenco.md)"
    - "Wikipedia in italiano e Wikidata (API ufficiali con la firma del progetto)"
    - "immagini con licenza PD, CC0, CC BY o CC BY-SA (niente NC o ND)"
  regole:
    - "il legame con il quartiere è confermato da una fonte prima di scrivere: nato, cresciuto o vissuto lì, con un luogo preciso"
    - "chi ci ha solo lavorato o studiato non basta"
  esclusi:
    - "politici in carica (regola non ancora decisa: fino ad allora non se ne fanno)"
    - "immagini fatte con l'IA"
    - "foto o video della persona scaricati dal web (solo se li fornisce Riccardo, con autore e licenza)"
  fatti_con_fonte: true
  esaurito_quando: "non restano persone con un legame confermato da una fonte"

revisore_contenuto:
  criteri:
    - "il legame con il quartiere è preciso (una via, una casa, una scuola, un luogo) e ha una fonte"
    - "non basta che abbia lavorato o studiato lì"
    - "c'è un dettaglio o un episodio che sorprende anche chi conosce il personaggio"
    - "la domanda finale invita a rispondere"
  esempi_buoni: []
  esempi_cattivi: []

revisore_reel:
  criteri:
    - "nei primi 2 secondi il nome del quartiere e la frase o l'immagine più forte"
    - "i luoghi della storia si vedono, al posto di cartelli di solo testo"
    - "nessun cartello di solo testo oltre 3 secondi, stessa immagine al massimo 8"
    - "nessuna immagine fatta con l'IA"
    - "chiusura con una domanda detta e scritta, coda al massimo 3 secondi"
    - "tutto lo schermo è usato; audio senza picchi"
  difetti_noti:
    - "coda di circa 4,5 secondi nei reel fatti prima delle linee guida"

didascalia:
  modello: "{persona} e {quartiere}: {legame in una riga}\n\n{domanda}\n\nFonti: {fonti}\n{crediti}"
  hashtag: []
  crediti: true

soglie:
  contenuto: 6.5
  reel: 6.5
```

## `rubriche/scritto-qui.yaml`

Template di Scritto qui.

```yaml
nome: "Scritto qui"
slug: scritto-qui
stato: prova
promessa: "Un libro ha messo una storia proprio qui: riconosci il posto, e alla fine scopri quale libro è."
pubblico: "chi abita nel quartiere o ci passa ogni giorno"

calendario:
  giorno: domenica
  riserva: false
  carosello: true

reel:
  durata_s: [35, 50]
  voce: "Gemini TTS (voce della rubrica)"
  modello_voce: gemini-3.1-flash-tts-preview
  musica: "dal catalogo scritto-qui del magazzino"
  struttura:
    - {momento: aggancio, da_s: 0, a_s: 2, cosa: "il luogo del quartiere riconoscibile, con il nome di apertura di dati/account.yaml"}
    - {momento: episodio, da_s: 2, a_s: 32, cosa: "un solo episodio del libro raccontato con parole nostre, ambientato in un luogo preciso del quartiere"}
    - {momento: rivelazione, da_s: 32, a_s: 40, cosa: "solo alla fine titolo e autore"}
    - {momento: uscita, da_s: 40, a_s: 43, cosa: "una domanda o un invito a leggere, coda al massimo 3 secondi"}
  stile: "foto vere del luogo, rivelazione del libro in chiusura"
  codice: "claude/scritto-qui-codice.md e successivi"

soggetti:
  materia: limitata
  fonti:
    - "documenti dei libri (claude/scritto-qui-libri*.md, claude/scritto-qui-libri-pagine.md)"
    - "Google Books, schede editoriali, recensioni"
  regole:
    - "libro di narrativa ambientato in un luogo preciso del quartiere o delle sue zone (dati/account.yaml)"
    - "capitolo o pagina annotati che legano la storia al quartiere: senza, il reel non esce"
    - "la storia si racconta con parole nostre: niente citazioni lunghe dal libro"
  esclusi:
    - "libri in cui il quartiere è solo nominato"
    - "trame inventate o non verificate"
  fatti_con_fonte: true
  esaurito_quando: "non restano libri con un luogo preciso del quartiere e una pagina che lo conferma"

revisore_contenuto:
  criteri:
    - "il luogo del quartiere è preciso e riconoscibile da chi ci abita"
    - "l'episodio è raccontato con parole nostre e fa venire voglia di leggere il libro"
    - "titolo e autore arrivano solo alla fine"
    - "nessuna citazione lunga dal libro"
    - "il legame con il quartiere ha una fonte (capitolo o pagina)"
  esempi_buoni: []
  esempi_cattivi: []

revisore_reel:
  criteri:
    - "nei primi 2 secondi il luogo e il nome del quartiere"
    - "immagini del luogo vero, pertinenti alla storia"
    - "nessun cartello di solo testo oltre 3 secondi, stessa immagine al massimo 8"
    - "la rivelazione del libro è chiara e leggibile"
    - "coda al massimo 3 secondi; tutto lo schermo è usato; audio senza picchi"
  difetti_noti: []

didascalia:
  modello: "Scritto qui: {luogo}.\n{episodio in una riga}\n\n{titolo} di {autore}.\n\n{domanda}\n\n{crediti}"
  hashtag: []
  crediti: true

soglie:
  contenuto: 6.5
  reel: 6.5
```

## `rubriche/dipinto-qui.yaml`

Template di Dipinto qui.

```yaml
nome: "Dipinto qui"
slug: dipinto-qui
stato: prova
promessa: "Un luogo del quartiere che diventa un quadro alla maniera di un grande pittore: indovini il posto e il pittore?"
pubblico: "chi abita nel quartiere o ci passa ogni giorno"

calendario:
  giorno: mercoledì
  riserva: false
  carosello: true

reel:
  durata_s: [20, 30]
  voce: "nessuna"
  modello_voce: ""
  musica: "dipinto-qui-pianoforte-lento-01"
  struttura:
    - {momento: aggancio, da_s: 0, a_s: 2, cosa: "foglio vuoto e la domanda «Bella come un dipinto. Sì, ma di chi?»"}
    - {momento: il quadro nasce, da_s: 2, a_s: 13, cosa: "il quadro nasce a pezzi con il gesto del pittore; a metà «Indovina il posto. E il pittore.»"}
    - {momento: rivelazione, da_s: 14, a_s: 20, cosa: "il quadro in cornice su una parete da museo; il cartellino rivela il pittore, poi il luogo con anno e autore"}
    - {momento: dal vero, da_s: 20, a_s: 24, cosa: "metà quadro diventa la foto vera, con la domanda «Più bella dipinta o dal vero?»"}
  stile: "carta, gesto del pittore, cornice e cartellino da museo; niente voce, musica lenta"
  codice: "claude/dipinto-qui-codice-pittori.md"

soggetti:
  materia: limitata
  fonti:
    - "luoghi riconoscibili del quartiere con una foto libera (magazzino, Commons, Openverse)"
    - "Wikipedia in italiano per anno e autore del luogo"
  regole:
    - "il luogo si riconosce da chi abita nel quartiere"
    - "il pittore si sceglie per la forma del luogo (per esempio Matisse per forme nette, Seurat per verde e luce morbida)"
    - "lo stesso luogo con la stessa foto non torna con un altro pittore"
  esclusi:
    - "Mondrian e Warhol nei reel nuovi (decisione di Riccardo, 13 novembre)"
  fatti_con_fonte: true
  esaurito_quando: "non restano luoghi riconoscibili del quartiere con una foto libera"

revisore_contenuto:
  criteri:
    - "il luogo è riconoscibile e caratteristico del quartiere"
    - "il pittore scelto si adatta alla forma del luogo"
    - "il cartellino (luogo, anno, autore) è corretto"
    - "il luogo non ripete un reel già fatto"
  esempi_buoni: []
  esempi_cattivi: []

revisore_reel:
  criteri:
    - "nei primi 2 secondi la domanda e l'inizio del quadro"
    - "il quadro si compone in modo visibile e piacevole"
    - "il cartellino si legge"
    - "la foto vera finale corrisponde al quadro"
    - "musica lenta, senza picchi; tutto lo schermo è usato"
    - "regola dei nomi: in questa rubrica non c'è voce, vale per la prima scritta"
  difetti_noti:
    - "Seurat si nota poco sulle foto grigie"

didascalia:
  modello: "Dipinto qui: {luogo}, alla maniera di {pittore}.\nPiù bella dipinta o dal vero?\n\n{crediti}"
  hashtag: []
  crediti: true

soglie:
  contenuto: 6.5
  reel: 6.5
```

## `innesto/inventario.py`

Inventario dei reel estratti dagli zip di Drive.

```python
"""Inventario dei reel estratti dagli zip: id, rubrica, account, file. Per Chi era? tiene la versione più recente
di ogni storia (stesso quartiere e numero). I reel di Dipinto qui «fuori dal conteggio» restano fuori."""
import json, os, re, unicodedata, collections

BASE = "/home/claude/macchina/innesto/estratti"
ACC = ["trieste-salario", "torre-angela", "prati", "montesacro", "pietralata", "centocelle", "cinecitta", "garbatella",
       "torrino", "ostia", "marconi", "monteverde", "aurelio", "primavalle", "cassia"]
ALIAS = {"trieste": "trieste-salario", "torreangela": "torre-angela", "torre angela": "torre-angela"}


def norm(s):
    s = unicodedata.normalize("NFKD", s.lower())
    return "".join(c for c in s if not unicodedata.combining(c))


def account_di(testo):
    t = norm(testo).replace("_", "-")
    t = re.sub(r"torre[ -]?angela", "torre-angela", t)
    t = re.sub(r"trieste(-salario)?", "trieste-salario", t)
    pos = [(t.find(a), a) for a in ACC if a in t]
    return min(pos)[1] if pos else None


def slug(s):
    s = norm(os.path.splitext(s)[0])
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s.replace("-1080p", "")


righe, fuori = [], []
for zipdir in sorted(os.listdir(BASE)):
    rub = ("chi-era" if zipdir.startswith("chi-era") else "dipinto-qui" if zipdir.startswith("dipinto") else
           "vip-del-quartiere" if zipdir.startswith("vip") else "scritto-qui" if zipdir.startswith("scritto") else "quiz")
    for root, _, files in os.walk(os.path.join(BASE, zipdir)):
        for f in files:
            if not f.lower().endswith(".mp4"):
                continue
            path = os.path.join(root, f)
            rel = os.path.relpath(path, BASE)
            if "fuori-dal-conteggio" in rel:
                fuori.append(rel); continue
            acc = account_di(rel)
            r = rub
            if rub == "quiz":
                r = "il-quizzone" if "quizzone" in f else "una-e-falsa"
            s = slug(f)
            storia = None
            if rub == "chi-era":
                m = re.search(r"chi era - (.+?) (\d) - ", norm(f)) or re.search(r"^\d\d-(.+?)-(\d)-", norm(f))
                if m:
                    storia = f"chi-era-{acc}-{m.group(2)}"
            righe.append({"rubrica": r, "account": acc, "file": path, "zip": zipdir, "slug": s, "storia": storia,
                          "mtime": os.path.getmtime(path), "byte": os.path.getsize(path)})

# Chi era?: una sola versione per storia, la più recente
scelti, scartati = {}, []
for r in righe:
    k = r["storia"] if r["rubrica"] == "chi-era" else r["file"]
    if k in scelti:
        vecchio = scelti[k]
        if r["mtime"] > vecchio["mtime"]:
            scartati.append(vecchio); scelti[k] = r
        else:
            scartati.append(r)
    else:
        scelti[k] = r
finali = list(scelti.values())
PREFISSO = {"dipinto-qui": "dipinto-qui-", "vip-del-quartiere": "vip-", "scritto-qui": "scritto-qui-",
            "il-quizzone": "quiz-", "una-e-falsa": "quiz-"}
for r in finali:
    if r["rubrica"] == "chi-era":
        r["id"] = r["storia"] or f"chi-era-{r['slug']}"
    else:
        p = PREFISSO[r["rubrica"]]
        r["id"] = r["slug"] if r["slug"].startswith(p) else p + r["slug"]
ids = collections.Counter(r["id"] for r in finali)
assert all(c == 1 for c in ids.values()), [k for k, c in ids.items() if c > 1][:5]
json.dump(sorted(finali, key=lambda r: (r["rubrica"], r["account"] or "", r["id"])),
          open("/home/claude/macchina/innesto/inventario.json", "w"), ensure_ascii=False, indent=1)
print(collections.Counter(r["rubrica"] for r in finali))
print("senza account:", [r["file"] for r in finali if not r["account"]][:5])
print("versioni vecchie scartate (Chi era?):", len(scartati), "| fuori dal conteggio:", len(fuori))
```

## `innesto/misura.py`

Controlli gratuiti su tutti i reel (veloce: un solo passaggio video, trascrizione «base»).

```python
"""Controlli gratuiti su tutti i reel dell'inventario, in ordine (prima i quiz). Riprende da dove si è fermato.
Rispetto a controlli.controlla: immagini ferme e cambi di scena in un solo passaggio su video ridotto (più veloce),
trascrizione con il modello «base» (più veloce di «small»)."""
import json, os, re, subprocess, sys, time
os.environ.setdefault("WHISPER_MODELLO", "base")
sys.path.insert(0, "/home/claude/macchina/codice")
import controlli, schermo, regole, yaml

OUT = "/home/claude/macchina/innesto/misure"
os.makedirs(OUT, exist_ok=True)
ACC = yaml.safe_load(open("/home/claude/macchina/dati/account.yaml"))
ORDINE = {"il-quizzone": 0, "una-e-falsa": 0, "chi-era": 1, "vip-del-quartiere": 2, "scritto-qui": 3, "dipinto-qui": 4}


def fermi_e_tagli(path):
    err = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-threads", "2", "-i", path, "-map", "0:v:0", "-vf",
                          "scale=360:-2,freezedetect=n=-50dB:d=8,scdet=threshold=12", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    starts = [float(x) for x in re.findall(r"freeze_start: ([\d.]+)", err)]
    durs = [float(x) for x in re.findall(r"freeze_duration: ([\d.]+)", err)]
    return ([{"da_s": round(s, 1), "durata_s": round(d, 1)} for s, d in zip(starts, durs)],
            len(re.findall(r"lavfi.scd.time: ([\d.]+)", err)))


def misura(r):
    p = r["file"]
    m = controlli.probe(p)
    m.update(controlli.volume(p))
    m["fermi_oltre_8s"], m["tagli"] = fermi_e_tagli(p)
    m["voce"] = controlli.trascrivi(p)
    fv = m["voce"]["fine_voce_s"]
    m["coda_s"] = round(m["durata_s"] - fv, 1) if fv is not None else None
    m["tagli_al_minuto"] = round(m["tagli"] / (m["durata_s"] / 60), 1) if m["durata_s"] else None
    m["schermo"] = schermo.fasce(p)
    avvisi = []
    if m["picco_dbfs"] is not None and m["picco_dbfs"] > -1.0:
        avvisi.append(f"picco audio {m['picco_dbfs']} dBFS: abbassare il volume (limite -1 dBFS)")
    if m["loudness_lufs"] is not None and abs(m["loudness_lufs"] + 14) > 2:
        avvisi.append(f"volume medio {m['loudness_lufs']} LUFS: portarlo a -14")
    if m["coda_s"] is not None and m["coda_s"] > 3:
        avvisi.append(f"coda di {m['coda_s']} s dopo l'ultima frase: tagliarla a 2,5 s")
    for f in m["fermi_oltre_8s"]:
        avvisi.append(f"immagine ferma {f['durata_s']} s da {f['da_s']} s")
    m["avvisi"] = avvisi
    ok, perche = regole.nome_in_apertura(m, ACC[r["account"]])
    m["regola_nomi"] = {"ok": ok, "perche": perche}
    m["modello_voce"] = os.environ["WHISPER_MODELLO"]
    return m


if __name__ == "__main__":
    inv = json.load(open("/home/claude/macchina/innesto/inventario.json"))
    inv.sort(key=lambda r: (ORDINE[r["rubrica"]], r["id"]))
    fatti = 0
    for i, r in enumerate(inv):
        dst = f"{OUT}/{r['id']}.json"
        if os.path.exists(dst):
            continue
        t = time.time()
        try:
            m = misura(r)
            m["id"] = r["id"]
            json.dump(m, open(dst, "w"), ensure_ascii=False, indent=1)
            fatti += 1
            print(f"{time.strftime('%H:%M:%S')} {i + 1}/{len(inv)} {r['id']} {time.time() - t:.0f}s"
                  f" nomi={m['regola_nomi']['ok']} avvisi={len(m['avvisi'])}", flush=True)
        except Exception as e:
            print(f"{time.strftime('%H:%M:%S')} {i + 1}/{len(inv)} {r['id']} ERRORE {str(e)[:150]}", flush=True)
    print("FINE", fatti, flush=True)
```

## `innesto/rivedi_tutti.py`

I due revisori su tutti i reel.

```python
"""I due revisori su tutti i reel dell'inventario che hanno già le misure (prima i quiz).
Salta i 19 quiz già nel registro (decisi da Riccardo nella coda). Riprende da dove si è fermato.
Spesa: si ferma da solo al tetto TETTO_EUR (revisori.py), contato su lavoro/spesa.json."""
import json, os, re, sys, time
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, "/home/claude/macchina/codice")
os.chdir("/home/claude/macchina")
import revisori, regole, yaml

INV = json.load(open("innesto/inventario.json"))
MIS = "innesto/misure"
OUT = "innesto/revisioni"
os.makedirs(OUT, exist_ok=True)
ACC = yaml.safe_load(open("dati/account.yaml"))
GIA = set(json.load(open("registro/registro.json")))
QD = {r["id"]: r for r in json.load(open("dati/quiz-data.json"))["reels"]}
ORDINE = {"il-quizzone": 0, "una-e-falsa": 0, "chi-era": 1, "vip-del-quartiere": 2, "scritto-qui": 3, "dipinto-qui": 4}


def titoli(r):
    if r["id"] in QD:
        q = QD[r["id"]]
        bugia = None
        m = re.search(r"la bugia è la (\d)", q.get("sub", ""))
        if m:
            parti = q["title"].split(" · ")
            n = int(m.group(1))
            bugia = parti[n - 1] if 0 < n <= len(parti) else None
        return q["title"], q.get("sub", ""), bugia
    nome = os.path.splitext(os.path.basename(r["file"]))[0]
    nome = re.sub(r"^chi era - ", "", nome, flags=re.I).replace("-1080p", "")
    bugia = "la frase che il reel stesso rivela come bugia alla fine" if r["rubrica"] == "una-e-falsa" else None
    return nome.replace("-", " ") if "-" in nome and " " not in nome else nome, "", bugia


def uno(r):
    dst = f"{OUT}/{r['id']}.json"
    m = json.load(open(f"{MIS}/{r['id']}.json"))
    rub = revisori.carica_rubrica(r["rubrica"])
    acc = ACC[r["account"]]
    tit, sub, bugia = titoli(r)
    voce = " ".join(s["t"] for s in m["voce"]["segmenti"]).strip()
    with ThreadPoolExecutor(2) as ex:
        fc = ex.submit(revisori.rivedi_contenuto, rub, acc["nome"], tit, sub, voce or "(reel senza voce)", "",
                       None, acc.get("zone"), bugia=bugia, trascrizione=True)
        fr = ex.submit(revisori.rivedi_reel, rub, acc["nome"], r["file"], m,
                       apertura=acc["apertura"] if acc.get("con_quartiere") else None)
        rc, rr = fc.result(), fr.result()
    blocchi = []
    if m["regola_nomi"]["ok"] is False:
        blocchi.append(m["regola_nomi"]["perche"])
    blocchi += regole.blocchi_dai_fatti(rc)
    esito, motivi = regole.esito(rc["voto"], rr["voto"], 0, blocchi)
    out = {"id": r["id"], "rubrica": r["rubrica"], "account": r["account"], "file": r["file"], "titolo": tit,
           "contenuto": rc, "reel": rr, "blocchi": blocchi, "esito": esito, "motivi": motivi,
           "avvisi_codice": m["avvisi"], "quando": time.strftime("%Y-%m-%d %H:%M")}
    json.dump(out, open(dst, "w"), ensure_ascii=False, indent=1)
    return out


if __name__ == "__main__":
    todo = sorted([r for r in INV if r["id"] not in GIA], key=lambda r: (ORDINE[r["rubrica"]], r["id"]))
    while True:
        pronti = [r for r in todo if os.path.exists(f"{MIS}/{r['id']}.json") and not os.path.exists(f"{OUT}/{r['id']}.json")]
        resto = [r for r in todo if not os.path.exists(f"{OUT}/{r['id']}.json")]
        if not resto:
            break
        if not pronti:
            time.sleep(20); continue
        for r in pronti[:6]:
            try:
                o = uno(r)
                print(f"{time.strftime('%H:%M:%S')} {r['id']} contenuto {o['contenuto']['voto']} reel {o['reel']['voto']}"
                      f" → {o['esito']}{' (blocco)' if o['blocchi'] else ''}", flush=True)
            except revisori.TettoSuperato as e:
                print("TETTO", e, flush=True); sys.exit(0)
            except Exception as e:
                print(f"{time.strftime('%H:%M:%S')} {r['id']} ERRORE {str(e)[:200]}", flush=True)
                time.sleep(5)
    print("FINE", flush=True)
```

## `innesto/rivedi_fatti.py`

Ripasso del solo contenuto per i blocchi da fatti dubbi.

```python
"""Ripassa dal solo revisore del contenuto (con la nota sulla trascrizione automatica) i reel già rivisti
che avevano un blocco «fatto da verificare», e ricalcola l'esito."""
import json, glob, os, sys, time
sys.path.insert(0, "/home/claude/macchina/codice"); os.chdir("/home/claude/macchina")
import importlib.util
spec = importlib.util.spec_from_file_location("rt", "innesto/rivedi_tutti.py"); rt = importlib.util.module_from_spec(spec); spec.loader.exec_module(rt)
import revisori, regole
for f in sorted(glob.glob("innesto/revisioni/*.json")):
    o = json.load(open(f))
    if o.get("contenuto_v1") or not any(b.startswith("fatto da verificare") for b in o["blocchi"]):
        continue
    r = [x for x in rt.INV if x["id"] == o["id"]][0]
    m = json.load(open(f"innesto/misure/{o['id']}.json"))
    tit, sub, bugia = rt.titoli(r)
    voce = " ".join(s["t"] for s in m["voce"]["segmenti"]).strip()
    acc = rt.ACC[r["account"]]
    rc = revisori.rivedi_contenuto(revisori.carica_rubrica(r["rubrica"]), acc["nome"], tit, sub, voce, "", None,
                                   acc.get("zone"), bugia=bugia, trascrizione=True)
    blocchi = [b for b in o["blocchi"] if not b.startswith("fatto da verificare")] + regole.blocchi_dai_fatti(rc)
    esito, motivi = regole.esito(rc["voto"], o["reel"]["voto"], 0, blocchi)
    print(o["id"], o["esito"], "→", esito, "| fatti:", len(rc.get("fatti_dubbi", [])), flush=True)
    o.update(contenuto_v1=o["contenuto"], contenuto=rc, blocchi=blocchi, esito=esito, motivi=motivi)
    json.dump(o, open(f, "w"), ensure_ascii=False, indent=1)
print("FINE")
```

## `innesto/prepara_coda.py`

Anteprime, copertine e schede della pagina-coda (coda/coda.json).

```python
"""Porta nella pagina-coda i reel promossi dai revisori (esito «coda»): anteprima 540×960 con le correzioni
gratuite già applicate (volume a -14 LUFS, coda tagliata a 2,5 s dopo l'ultima frase), copertina, scheda in
coda/coda.json. Le stesse correzioni sull'originale 1080p si fanno al momento della pubblicazione."""
import json, os, subprocess, sys, glob
sys.path.insert(0, "/home/claude/macchina/codice")
os.chdir("/home/claude/macchina")
import yaml

ACC = yaml.safe_load(open("dati/account.yaml"))
NOMI = {"il-quizzone": "Il Quizzone", "una-e-falsa": "Una è falsa", "chi-era": "Chi era?",
        "vip-del-quartiere": "I VIP del quartiere", "scritto-qui": "Scritto qui", "dipinto-qui": "Dipinto qui"}
COLORI = {i["account"]: i["colore"] for i in json.load(open("lavoro/coda-items.json"))}


def anteprima(src, misure, dst_v, dst_p):
    af = ["loudnorm=I=-14:TP=-1.5:LRA=11"]
    durata = misure["durata_s"]
    fv = misure["voce"]["fine_voce_s"]
    t = None
    if fv is not None and misure.get("coda_s") is not None and misure["coda_s"] > 3:
        t = round(fv + 2.5, 2)
        af.append(f"afade=t=out:st={t - 0.6}:d=0.6")
    cmd = ["ffmpeg", "-v", "error", "-y", "-i", src]
    if t:
        cmd += ["-t", str(t)]
    cmd += ["-vf", "scale=540:960", "-af", ",".join(af), "-c:v", "libx264", "-preset", "veryfast", "-crf", "31",
            "-c:a", "aac", "-b:a", "96k", "-movflags", "+faststart", dst_v]
    subprocess.run(cmd, check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(min(2.0, durata / 3)), "-i", src, "-frames:v", "1",
                    "-vf", "scale=540:960", "-q:v", "4", dst_p], check=True)
    correzioni = ["volume portato a -14 LUFS, picco sotto -1,5 dBTP"]
    if t:
        correzioni.append(f"coda tagliata: da {misure['coda_s']} s a 2,5 s dopo l'ultima frase")
    return (t or durata), correzioni


def scheda(rev, misure, durata, correzioni):
    acc = ACC[rev["account"]]
    rc, rr = rev["contenuto"], rev["reel"]
    didascalia = ""
    for f in glob.glob(os.path.join(os.path.dirname(rev["file"]), "*.txt")):
        if "didascalia" in os.path.basename(f).lower():
            didascalia = open(f, encoding="utf-8", errors="ignore").read().strip()
    return {
        "id": rev["id"], "rubrica": NOMI[rev["rubrica"]], "quartiere": acc["nome"], "account": rev["account"],
        "colore": COLORI.get(rev["account"], "#2F3A4A"), "titolo": rev["titolo"], "sottotitolo": "",
        "durata_s": round(durata, 1), "video": f"v/{rev['id']}.mp4", "copertina": f"p/{rev['id']}.jpg",
        "voto_contenuto": rc["voto"], "voto_reel": rr["voto"],
        "motivi_contenuto": rc.get("motivi", []), "suggerimenti_contenuto": [m["cosa"] for m in rc.get("modifiche", [])],
        "motivi_reel": rr.get("motivi", []), "suggerimenti_reel": [m["cosa"] for m in rr.get("modifiche", [])],
        "correzioni_codice": correzioni, "didascalia": didascalia,
        "didascalia_nota": "" if didascalia else "La didascalia arriva con i materiali del post.",
        "carosello": None, "stato": "da_confermare", "versione": 1, "inserito": rev["quando"],
        "origine": "reel già fatti, ripassati dai revisori il 23 novembre",
    }


if __name__ == "__main__":
    os.makedirs("coda/v", exist_ok=True); os.makedirs("coda/p", exist_ok=True)
    path = "coda/coda.json"
    lista = {i["id"]: i for i in (json.load(open(path)) if os.path.exists(path) else [])}
    for f in sorted(glob.glob("innesto/revisioni/*.json")):
        rev = json.load(open(f))
        if rev["esito"] != "coda" or rev["id"] in lista:
            continue
        m = json.load(open(f"innesto/misure/{rev['id']}.json"))
        durata, corr = anteprima(rev["file"], m, f"coda/v/{rev['id']}.mp4", f"coda/p/{rev['id']}.jpg")
        lista[rev["id"]] = scheda(rev, m, durata, corr)
        json.dump(list(lista.values()), open(path, "w"), ensure_ascii=False, indent=1)
        print(rev["id"], round(os.path.getsize(f"coda/v/{rev['id']}.mp4") / 1e6, 1), "MB", flush=True)
    print("in coda:", len(lista))
```

## `innesto/indice.py`

Indice degli zip su Drive senza scaricarli (richieste parziali).

```python
"""Legge l'indice (central directory) degli zip su Drive con richieste parziali, senza scaricarli."""
import io, json, sys, time, zipfile, urllib.request

URL = "https://drive.usercontent.google.com/download?id={}&export=download&confirm=t"

class Remoto(io.RawIOBase):
    def __init__(self, fid):
        self.url, self.pos = URL.format(fid), 0
        req = urllib.request.Request(self.url, headers={"Range": "bytes=0-0"})
        with urllib.request.urlopen(req, timeout=60) as r:
            self.size = int(r.headers["Content-Range"].split("/")[-1])
    def seekable(self): return True
    def readable(self): return True
    def tell(self): return self.pos
    def seek(self, off, whence=0):
        self.pos = {0: off, 1: self.pos + off, 2: self.size + off}[whence]; return self.pos
    def read(self, n=-1):
        if n is None or n < 0: n = self.size - self.pos
        if n == 0 or self.pos >= self.size: return b""
        end = min(self.pos + n, self.size) - 1
        req = urllib.request.Request(self.url, headers={"Range": f"bytes={self.pos}-{end}"})
        with urllib.request.urlopen(req, timeout=120) as r:
            data = r.read()
        self.pos += len(data); return data
    def readinto(self, b):
        d = self.read(len(b)); b[:len(d)] = d; return len(d)

zips = json.load(open("zip-drive.json"))
out = {}
for nome, fid in sorted(zips.items()):
    try:
        z = zipfile.ZipFile(io.BufferedReader(Remoto(fid), buffer_size=1 << 20))
        nomi = z.namelist()
        mp4 = [n for n in nomi if n.lower().endswith(".mp4")]
        car = sorted({n.split("/")[-2] if "/" in n else "" for n in nomi if "carosello" in n.lower() and n.lower().endswith(".jpg")})
        elenchi = [n for n in nomi if n.lower().endswith(".csv")]
        out[nome] = {"mp4": mp4, "caroselli": car, "elenchi": elenchi, "file": len(nomi)}
        print(f"{nome}: {len(mp4)} mp4, {len(car)} caroselli, elenchi {elenchi[:2]}", flush=True)
    except Exception as e:
        out[nome] = {"errore": str(e)[:200]}
        print(f"{nome}: ERRORE {str(e)[:120]}", flush=True)
    time.sleep(0.5)
json.dump(out, open("indice-zip.json", "w"), ensure_ascii=False, indent=1)
```
