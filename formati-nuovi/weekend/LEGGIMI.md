# Il weekend · «La pila dei boh»

La chat che non decide mai: i fumetti si ammucchiano, la pagina dice «Ci penso io» e propone 2 o 3 cose vere del sabato e della domenica. Tutto è guidato da una **scheda**: `scena.js` non si tocca.

## Fare un reel
Tutti i passi stanno in `tools/kit_scheda.py` (dal lab, `cd /home/claude/lab`):
1. `python3 tools/kit_scheda.py lista <quartiere>`: le schede e a che punto sono. Per i weekend fino al 17 gennaio ci sono già (`schede/<giovedì di uscita>-<quartiere>.json`); per gli altri si copia `schede/prova-garbatella.json`.
2. Si rileggono le fonti (`_fonte`), si risolve la `_nota` e la si svuota. Poi `kit_scheda.py controlla <scheda>`.
3. `kit_scheda.py prova <scheda>`: monta senza voce e fa il foglio. Si guarda **accanto a quello del reel di prova** (il programma dice dov'è).
4. `kit_scheda.py pronta <scheda>`: la manda su `main`, pronta per la voce. **La voce la registra il laboratorio.**
5. Quando la voce c'è: `kit_scheda.py video <scheda>` (voci, montaggio, foglio, render, controllo di qualità).
   - Se `video` scrive solo «volume -15,…, deve essere -14,5» (31/12, Prati: il render esce 0,7 dB più basso del mix, non sempre), il video va bene: si alza l'audio di `out/<nome>-grezzo.mp4` della differenza (`ffmpeg -c:v copy -af volume=0.7dB`), poi `tools/finisci.sh <nome> <secondo copertina>`. Non serve un altro render.
   - Se `video` scrive «cambi di scena 25%» (2/1, Garbatella): le voci degli eventi sono troppo lunghe. Meglio restare sulle 24-28 parole per evento, con il reel sotto i 46 secondi. Se la voce è già registrata non se ne paga un'altra: si toglie una frase dalla scheda, poi `python3 tools/togli.py <voce> "<la frase, parola per parola>"`, `fai.py testo`, `align.py`, `cut.py <voce> 1.0 0.28`, `verifica_voce.py`, `kit_scheda.py carica <voce>` e di nuovo `video`.
   - Con due giorni e un orario lungo («8:30 – 13:30») si scrive `SAB 23 + DOM 24` senza GEN: se no le due etichette si toccano.
6. `python3 fai.py didascalia <scheda> > didascalia.txt`, poi `tools/consegna.py <nome> <quartiere> <id> didascalia.txt nuovo-boh attesa`. **Se il reel non è come la prova, `consegna.py` lo rifiuta** e dice perché.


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
- `foto` (con `foto_x`, `foto_y` da 0 a 1 per l'inquadratura e `foto_z` per ingrandire): **una foto del luogo per reel, come nella prova.** Un file del magazzino, cartella `immagini`, con la sua riga di catalogo: il credito va da solo nel video e in didascalia. Solo il posto vero dell'evento, mai uno simile. Le 30 trovate finora sono in `eventi/foto.json`.
- `intermezzo` + `risposta`: un amico interrompe («Quanto costa?») e la pagina risponde. `prima`: un amico introduce l'evento («E domenica?»). `dopo` (della scheda): l'ultima battuta di Ilaria.

## Gli eventi: regole
- **Varietà (dal 29/12):** al massimo uno tra teatro e mostra, almeno una cosa da fare, mai lo stesso posto due volte in 30 giorni. Regola intera in `../produzione/DATATI.md`, parte A; la controlla `varieta.py`.
- 2 o 3 eventi **veri** del sabato e della domenica dopo, nel quartiere o a pochi minuti. Giorno, ora, luogo, indirizzo e prezzo letti sulla pagina della fonte: turismoroma.it (060608), RomaToday eventi, siti e pagine dei teatri, delle biblioteche, dei parchi. Con Crawl4AI o WebSearch, mai a pagamento senza chiedere.
- Niente eventi cari, su invito, politici o religiosi di parte. Non due eventi nello stesso posto (se è lo stesso posto, una scheda sola con `righe`).
- Se sono tutti dello stesso giorno non dire «sabato e domenica».
- **Il controllo si rifà il giorno prima dell'uscita**: i programmi cambiano. Prima di 5-6 giorni dal weekend quasi niente è ancora pubblicato.
- Nella didascalia: gli organizzatori taggati quando si sa il nome giusto dell'account (`tag` dell'evento), le fonti, «Orari e programmi possono cambiare: controlla prima di andare».
- Esce il giovedì sera.
