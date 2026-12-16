# Macchina «da vicino»: registro e codice

Copia del registro e del codice della chat della macchina (pagine «… da vicino» di Quartieri News), salvata il 16/12/2026 perché l'ambiente della chat scade intorno al 20/12. Le regole generali sono nel documento di progetto `claude/regia-da-vicino.md`; il codice è spiegato in `claude/macchina-da-vicino-codice-*.md` (il pacco uscite in `claude/macchina-da-vicino-codice-8.md`).

Il repository è pubblico: qui non ci sono chiavi né password. La chiave Gemini si legge da `~/.config/davicino/gemini.key`, le credenziali Wikimedia da `~/.wikimedia.env`, la firma Wikimedia (User-Agent, nelle istruzioni del progetto) da `~/.config/davicino/user-agent` o dalla variabile `DAVICINO_UA`.

## Cosa c'è

- `registro/registro.json`: lo stato di ogni contenuto (da modificare → da valutare → materiali → da confermare → confermato, più cestino), con voti dei revisori, istruzioni e storia. Si usa con `codice/registro.py`.
- `codice/`: la macchina. `decisioni_coda.py` porta nel registro le decisioni di Riccardo dalla pagina-coda; `piano3.py` ha fatto il Piano dal 15/12 al 10/1; `piano4.py` mette i nuovi approvati nelle caselle «manca»; `revisori.py` i due revisori; `wm.py` il client Wikimedia.
- `pubblica/pacco.py`: prepara file e righe del pacco uscite (ramo `uscite`) dai post del Piano approvati; `prepara.py`, `allinea.py`, `segna.py` gli strumenti della programmazione a mano.
- `lavoro/usciti.json` (contenuti già pubblicati sulle 6 pagine online) e `lavoro/perche-titoli.json` (titoli di «Perché…?»), che servono a `piano3.py`.

## Come si rimette in piedi

Gli script usano percorsi fissi: la cartella della macchina è `/home/claude/macchina` (con `registro/`, `codice/`, `coda/`, `lavoro/`), `pacco.py` sta in `/home/claude/pubblica/`, `usciti.json` in `/home/claude/pacco/`. In un ambiente nuovo:

```bash
git clone https://github.com/QuartieriNews/da-vicino-macchina /tmp/dvm
mkdir -p /home/claude/macchina /home/claude/pubblica /home/claude/pacco
cp -r /tmp/dvm/macchina/registro /tmp/dvm/macchina/codice /tmp/dvm/macchina/lavoro /home/claude/macchina/
cp /tmp/dvm/macchina/pubblica/*.py /home/claude/pubblica/
cp /tmp/dvm/macchina/lavoro/usciti.json /home/claude/pacco/
```

Poi il Piano (`coda/lancio.json`) e la coda (`coda/coda.json`) si scaricano dalla pagina-coda (slug `4a9fe448-ca84-4594-b040-d718f1572d72`). I video originali (cartelle `innesto/`, `storie/`, `caroselli/`) non sono qui: i post approvati sono nel ramo `uscite`, i materiali nel magazzino privato `QuartieriNews/da-vicino-materiali`.
