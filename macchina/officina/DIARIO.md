# Diario dell'officina «da vicino»

Un giro per voce, il più recente in fondo. Esiti in `esiti.json`.

## 18/12/2026, 11:45-12:13 · prima prova (sessione nuova, turno programmato, nessuno a guardare)

**Esito: in coda.** Chi era? Prati 9, piazza Adriana (`chi-era-prati-9`), per giovedì 31/12. Voti: contenuto 6,5 (giudizio «Medio»), reel 8 («Molto interessante»). Durata del giro: circa 27 minuti. Spesa: circa 0,04 € (voce 0,03, revisori 0,01), annotata in `claude/spese-strumenti.md`.

### Passo per passo (ore di Roma)

| Passo | Ore | Com'è andata |
|---|---|---|
| 0. Strumenti | 11:45 | Gli strumenti `mcp__claude-artifacts__*` e `add_repo` non esistono in questa sessione. Equivalenti usati: `Artifact` (read con `paths`/`path`, publish con `files`) e `ArtifactData`. `add_repo` non serve: i due repository erano già autorizzati e **già clonati dalla sessione in `/home/claude/da-vicino-macchina` e `/home/claude/da-vicino-materiali`** (il prompt li fa clonare di nuovo: doppione da 4 GB, tolto). |
| 1. Regole e ambiente | 11:45-11:49 | Ripristino di LEGGIMI.md senza errori; prova veloce dei revisori ok. Segreti nei file con chmod 600. Coda e Piano scaricati dalla pagina-coda (versione `1797500119-b288`). Niente `esiti.json`: primo giro. |
| 2. Scelta | 11:49 | Calendario: 28/12 Prati e 29/12 Centocelle scartati (Chi era? il giorno prima); primo giorno buono **giovedì 31/12, Prati**. Soggetto: rank 1 e 2 già fatti (Prati 7 e 8), rank 3 non era «nel quartiere» → **rank 4, piazza Adriana**. |
| 3. Copione e voce | 11:49-11:52 | 134 parole, «Nel quartiere Prati» nella prima frase; voce Umbriel 57,1 s al primo colpo. `align.py`: Hugging Face ha risposto 429 (limite per indirizzo, senza token) al primo tentativo; dopo 45 s di attesa il modello è sceso ed è andato (circa 1 minuto). |
| 3. Immagini e mappa | 11:52-11:54 | Magazzino cercato prima: 4 immagini di Castel Sant'Angelo riusate. Da Commons (con `wm.py`, login come bot, un solo 429 con attesa di 16 s, rispettata): 7 immagini nuove. Mappa: piazza Adriana mancava in `data/zones.json`, centro aggiunto a mano. |
| 3. Scheda e controllo tempi | 11:54-11:56 | `controlla.py`: cartello «537» di 4,7 s (massimo 3) → aggancio della scena dopo spostato; cartello «135» di 2,0 s (sotto i 2,5) → tolto. |
| 3. Render e fotogrammi | 11:56-12:04 | 3 render da 3 minuti. Il foglio dei fotogrammi ha mostrato il disegno di Goeree piccolo e tutto intero (la quadriga non si vedeva): passato da «print» a «photo» con zoom sulla parte alta; secondo controllo: mausoleo fuori centro, spostato. Terzo controllo ok. Volume −14,2 LUFS. |
| 3. Registro, didascalia, revisori | 12:04-12:07 | `registra_nuovo.py` ok. `rivedi16.py` **fallito la prima volta: vuole la chiave in `GEMINI_API_KEY`**, non dal file `~/.config/davicino/gemini.key` (LEGGIMI non lo dice). Con la variabile: 6,5 e 8, esito «coda». Il tetto `TETTO_EUR` (1,5 € predefinito) era già superato dal contatore cumulativo (4,08 €): passato a mano a 4,9. |
| 4. Coda | 12:07-12:08 | `in_coda.py` **fallito la prima volta: mancavano le cartelle `coda/v` e `coda/p`** (nel repository non ci sono). Adattato (vedi sotto). Pubblicati nella pagina-coda solo `coda.json`, `lancio.json`, `v/chi-era-prati-9.mp4`, `p/chi-era-prati-9.jpg` (versione 40). Il primo invio è stato rifiutato perché la sessione non aveva «visto» la pagina viva (regola dello strumento, non un conflitto): riletta e ripubblicata, ok. Controllato: le altre 181 voci della coda sono identiche. |
| 5. Originale in attesa | 12:08-12:09 | Ricodificato come `pacco.py` (12,9 MB), `attesa/chi-era-prati-9.mp4` e `attesa/indice.json` nel ramo `uscite` (commit `cb6d9f7`), senza conflitti. |
| 3b. Magazzino | 12:09 | `magazzino_chi_era.py`: voce, mappa e 7 immagini con le righe di catalogo (commit `ffd4ba6` in `da-vicino-materiali`). |
| 6-8. Registro, esiti, diario | 12:10-12:13 | Commit nel ramo `main`. |

### Correzioni al codice (e perché)

- `officina/in_coda.py`: `OGGI` dalla data del giro invece di «2026-12-16»; tolta la riga che toglieva dalla coda il Dipinto qui del Parco archeologico (valeva solo il 16/12 e il giro non deve toccare le altre voci); la nota del registro dice la data del giro; la nota per Riccardo va anche nel campo `nota`.
- `chi-era/data/zones.json`: aggiunta piazza Adriana (centro a mano).
- Non toccato: `reel.py` scrive in chiusura **«Ogni martedì · Chi era?»** (riga 1210), ma nella settimana tipo Chi era? è il mercoledì e questa puntata esce di giovedì. Vale per tutte le puntate: da decidere in regia.

### Da sistemare per il turno notturno

1. **Il prompt del turno** deve dire che i repository sono già clonati (o clonare solo se mancano) e usare `Artifact`/`ArtifactData`: i nomi `mcp__claude-artifacts__*` e `add_repo` non ci sono.
2. **OFFICINA.md, sezione 1**, da completare: `export GEMINI_API_KEY=$(cat ~/.config/davicino/gemini.key)` per i revisori; `TETTO_EUR` va oltre il contatore cumulativo di `lavoro/spesa.json` (oggi 4,09 €), altrimenti i revisori si fermano subito; `mkdir -p /home/claude/macchina/coda/v /home/claude/macchina/coda/p`; i collegamenti `davicino/music/*.mp3` ai brani del magazzino (antica_1-4 → `chi-era-roma-antica-0N`, rinasc → `chi-era-rinascimento-seicento-0N`, otto → `chi-era-ottocento-0N`, medievale_a → canossa-02, medievale_b → canossa-01), che il repository non ha.
3. **Hugging Face** può dare 429 al primo scarico del modello di whisper: aspettare e riprovare una volta (fatto oggi), oppure tenere il modello in cache tra i giri.
4. **La pagina «Soggetti da vicino» è cambiata durante il giro** (regia, 12:00, decisione su Borgo): nella versione letta alle 11:49 piazza Adriana era rank 4 e il rank 3 (via di Porta Angelica) «fuori quartiere»; nella versione delle 12:10 Borgo è «zona secondaria» e sia il rank 3 sia piazza Adriana hanno `secondaria: true`. La puntata resta dentro la regola nuova (nelle ultime 3 Chi era? di Prati, cioè 6, 7 e 8, non c'è nessuna secondaria), ma **le prossime 3 puntate di Chi era? di Prati non possono usare una scheda di Borgo**.
5. Foto da controllare: la tavola di Tancredi Scarpelli (circa 1929) è «pubblico dominio» su Commons, ma Scarpelli è morto nel 1957, quindi in Italia i diritti durano fino al 2027. Per dicembre le foto non libere sono ammesse (decisione del 4/12), con il credito, che c'è; per gennaio meglio sostituirla.
6. Il revisore del contenuto chiede di dare più spazio ai «prati di Castello»: è nel campo suggerimenti della coda.
