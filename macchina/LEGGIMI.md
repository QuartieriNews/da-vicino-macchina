# Macchina «da vicino»: registro, dati e codice

Copia del registro, dei dati e del codice della chat della macchina (pagine «… da vicino» di Quartieri News), salvata tra il 16 e il 18/12/2026 perché l'ambiente della chat scade intorno al 20/12. Le regole generali sono nel documento di progetto `claude/regia-da-vicino.md`; il codice è spiegato in `claude/macchina-da-vicino-codice-*.md` (il pacco uscite in `claude/macchina-da-vicino-codice-8.md`).

Il repository è pubblico: qui non ci sono chiavi né password. La chiave Gemini si legge da `~/.config/davicino/gemini.key`, le credenziali Wikimedia da `~/.wikimedia.env`, la firma Wikimedia (User-Agent, nelle istruzioni del progetto) da `~/.config/davicino/user-agent` o dalla variabile `DAVICINO_UA`.

Che cosa è stato salvato il 18/12: `salvati-18dic.tsv` (percorso e peso, 1.846 file, 29 MB). Che cosa no e perché: `NON-SALVATI.md`.

## Cosa c'è

Nell'ambiente della macchina c'erano tre cartelle; qui stanno così:

| Qui | Nell'ambiente |
|---|---|
| `macchina/` (tutto tranne `pubblica/` e `chi-era/`) | `/home/claude/macchina/` |
| `macchina/pubblica/` | `/home/claude/pubblica/` |
| `macchina/chi-era/` | `/home/claude/davicino/` |

**Stato e regole**
- `registro/registro.json`: lo stato di ogni contenuto (da modificare → da valutare → materiali → da confermare → confermato, più cestino), con voti dei revisori, istruzioni e storia. Si usa con `codice/registro.py`.
- `rubriche/*.yaml`: le schede delle rubriche lette dai revisori (`revisori.carica_rubrica`, dalla cartella corrente) e dai motori.
- `dati/account.yaml` (nomi, municipi, zone e regole di apertura delle pagine, letto da `revisori.account`), `dati/settimana.yaml`, `dati/quiz-data.json`, `dati/taratura-ids.json`.
- `coda/coda.json` e `coda/lancio.json`: copia della pagina-coda (slug `4a9fe448-ca84-4594-b040-d718f1572d72`) del 18/12. La versione buona resta quella pubblicata nella pagina.

**Codice**
- `codice/`: la macchina. `decisioni_coda.py` porta nel registro le decisioni di Riccardo dalla pagina-coda; `piano3.py` ha fatto il Piano dal 15/12 al 10/1; `piano4.py` mette i nuovi approvati nelle caselle «manca»; `revisori.py` e `rivedi16.py` i due revisori; `wm.py` il client Wikimedia.
- `pubblica/`: `pacco.py` prepara file e righe del pacco uscite (ramo `uscite`); `prepara.py`, `allinea.py`, `segna.py` gli strumenti della programmazione a mano; `pacco-v1…v6.py` le versioni precedenti; `dipinto90.html` e `caps.json` le didascalie lette da `pacco.py`.
- `storie/`: dati delle storie che servono a `pacco.py` per le didascalie (`vip/tutti.json`, `scritto/galleria.html`), più `vip/specs.json`, `vip/materiali.json`, `specs34.py`, `texts34.py`, `carica34.py` e `chi-era-codice.md` (il codice di Chi era? del 24/11).
- `caroselli/`: il motore dei caroselli (`motore.py`, `quiz.py`, `dipinto.py`, `racconto.py`, `weekend.py`, `fai_*.py`), le schede `dati/*.yaml` e, in `out/`, didascalie e dati dei caroselli fatti (senza le pagine con le immagini).
- `weekend/`: ricerca e scelta degli eventi di «Il weekend» (`*_elenco.py`, `*_dettagli.py`, `*_geo.py`, `candidati.py`, `assegna.py`, `immagini_eventi.py`), `A.yaml`, `B.yaml`, `img/eventi.yaml`, `img/immagini.json`, `fb/` (eventi Facebook).
- `innesto/`: dagli zip di Drive alla coda (`indice.py`, `inventario.py`, `misura.py`, `rivedi_*.py`, `*_in_coda.py`), l'elenco degli zip (`zip-drive.json`, `indice-zip.json`), le misure e le revisioni di ogni reel (`misure/`, `revisioni/`), le didascalie degli zip (`estratti/*/didascalia.txt`) e i reel rifatti (`rifatti/<id>/`, senza video).
- `quizfix/` (aperture dei quiz), `ritocchi/` (difetti piccoli: nome del quartiere, volume, coda), `chi-era/` (Chi era? formato 3: `scripts/`, `data/zones.json`, `data/img/credits.json`, `material/<slug>.json`, `fonts/`).
- `officina/`: il lavoro notturno, con le istruzioni in `officina/OFFICINA.md` (decisioni, difetti piccoli, Chi era? nuovi dalle schede, revisori, coda, magazzino).
- `lavoro/`: file di lavoro della macchina: `usciti.json` (già pubblicati), `perche-titoli.json`, le copie di registro, coda e Piano fatte prima di ogni cambio (`*-prima-*.json`), le tarature e i controlli dei revisori (`taratura/`, `controlli*/`), `doc/` (bozze dei documenti di progetto).
- `n8n/pubblicazione.json`: il flusso n8n della pubblicazione automatica (spento), senza credenziali.

## Come si rimette in piedi

Gli script usano percorsi fissi (`/home/claude/macchina`, `/home/claude/pubblica`, `/home/claude/davicino`, `/home/claude/pacco`). In un ambiente nuovo:

```bash
git clone --depth 1 https://github.com/QuartieriNews/da-vicino-macchina /tmp/dvm
mkdir -p /home/claude/macchina /home/claude/pubblica /home/claude/davicino /home/claude/pacco
cd /tmp/dvm/macchina
cp -r $(ls -A | grep -v -e '^pubblica$' -e '^chi-era$') /home/claude/macchina/
cp -r pubblica/. /home/claude/pubblica/
cp -r chi-era/. /home/claude/davicino/
cp lavoro/usciti.json /home/claude/pacco/
pip install --break-system-packages pyyaml
```

Poi le chiavi nei file indicati sopra (le scrive Riccardo o la regia, mai nel repository). Prova veloce (provata il 18/12 in una cartella vuota): da `/home/claude/macchina`, `python3 -c "import sys; sys.path.insert(0,'codice'); import revisori; print(revisori.carica_rubrica('chi-era')['nome'], revisori.account('prati')['nome'])"` deve stampare il nome della rubrica e «Prati».

La coda e il Piano aggiornati si scaricano dalla pagina-coda; i post approvati sono nel ramo `uscite`; voci, musiche e immagini nel magazzino privato `QuartieriNews/da-vicino-materiali`; i reel originali negli zip di Drive. Per Chi era? serve anche ffmpeg e il resto indicato in `officina/OFFICINA.md`.
