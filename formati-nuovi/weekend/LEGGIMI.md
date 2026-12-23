# Il weekend · «La pila dei boh»

La chat che non decide mai: i fumetti si ammucchiano, la pagina dice «Ci penso io» e propone 2 o 3 cose vere del sabato e della domenica. Tutto è guidato da una **scheda**: `scena.js` non si tocca.

## Fare un reel
1. **Eventi** (vedi sotto) e scheda. Per i weekend fino al 17 gennaio le schede sono già pronte: `schede/<giovedì di uscita>-<quartiere>.json`; si rileggono le fonti (`_fonte`), si risolve quello che manca (`_nota`) e si parte. Per le altre settimane: copiare `schede/prova-garbatella.json`.
2. `python3 fai.py testo schede/<…>.json` scrive `voci/<voce>.txt`; poi `tts.py <voce> Vindemiatrix` (una richiesta a Gemini), `align.py`, `cut.py <voce> 1.0 0.28`, `verifica_voce.py`, `ascolta.py`.
3. `python3 fai.py monta schede/<…>.json` prepara `/home/claude/lab/<nome>` (audio, fisica, pagina) e stampa la scaletta e il secondo buono per la copertina.
4. `node tools/scatti.mjs <nome> out/<nome>-prova.jpg 0.2 5 …`, guardare, poi `tools/coda.sh <nome> <copertina>`.
5. `python3 fai.py didascalia schede/<…>.json > didascalia.txt`, poi `tools/consegna.py <nome> <quartiere> <id> didascalia.txt nuovo-boh attesa`.

**Provare prima di registrare:** `PROVA=1 python3 fai.py monta …` usa voci mute con tempi stimati.

Se l'ambiente è stato preparato prima del 23/12 sera, rilanciare `ambiente.sh` (servono `matter-js` e il carattere Bricolage 600).

## Le voci
Marta (Leda), Dario (Fenrir), Ilaria (Aoede) si registrano **una volta sola**: `python3 fai.py amici` scrive i tre testi con tutte e quattro le aperture, i 15 quartieri e gli intermezzi. Stanno nel magazzino e si riusano gratis. Ogni settimana si paga solo la voce della pagina (circa 1 centesimo).

## Le quattro aperture (`amici.json`)
| Apertura | Gag | Finale |
|---|---|---|
| `boh` | nessuno decide | «Mandalo al gruppo che non decide mai» |
| `basta-che` | ognuno mette una condizione | «Mandalo a chi dice sempre: basta che» |
| `ci-sto` | tutti ci stanno, nessuno sa a cosa | «Mandalo a chi dice: ci sto. E poi sparisce» |
| `ti-dico-dopo` | tutti rispondono dopo | «Mandalo a quello che dice sempre: ti dico dopo» |

**Turno:** la stessa pagina non ripete l'apertura prima di 4 settimane; nello stesso giovedì le pagine ne usano di diverse.

## La scheda, voce per voce
- `voce` dell'evento: come si dice. `{19:30|sette e mezza}` = sullo schermo 19:30, a voce «sette e mezza». Numeri, ore e prezzi sempre così.
- `tipo` sceglie le cose che cadono: `mercatino musica teatro libri sport cinema cibo natura mostra bambini befana festa`.
- `quando` («SAB 9 GEN», «DOM 10 GEN», «SAB 9 + DOM 10 GEN»), `ore`, `titolo` (fino a due righe), `luogo`, `indirizzo`, `frase` (una riga sola: massimo 38 caratteri), `bollo` (prezzo: una, due o tre righe corte).
- `ancora` e `luogo_detto`: la parola detta che fa comparire titolo e luogo. `righe`: due appuntamenti nello stesso posto, al posto della frase.
- `intermezzo` + `risposta`: un amico interrompe («Quanto costa?») e la pagina risponde. `prima`: un amico introduce l'evento («E domenica?»). `dopo` (della scheda): l'ultima battuta di Ilaria.

## Gli eventi: regole
- 2 o 3 eventi **veri** del sabato e della domenica dopo, nel quartiere o a pochi minuti. Giorno, ora, luogo, indirizzo e prezzo letti sulla pagina della fonte: turismoroma.it (060608), RomaToday eventi, siti e pagine dei teatri, delle biblioteche, dei parchi. Con Crawl4AI o WebSearch, mai a pagamento senza chiedere.
- Niente eventi cari, su invito, politici o religiosi di parte. Non due eventi nello stesso posto (se è lo stesso posto, una scheda sola con `righe`).
- Se sono tutti dello stesso giorno non dire «sabato e domenica».
- **Il controllo si rifà il giorno prima dell'uscita**: i programmi cambiano. Prima di 5-6 giorni dal weekend quasi niente è ancora pubblicato.
- Nella didascalia: gli organizzatori taggati quando si sa il nome giusto dell'account (`tag` dell'evento), le fonti, «Orari e programmi possono cambiare: controlla prima di andare».
- Esce il giovedì sera.
