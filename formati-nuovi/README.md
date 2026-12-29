# Formati nuovi (laboratorio, dal 23/12/2026)

Reel disegnati tutti dal codice con HyperFrames 0.10.15 (`HYPERFRAMES_NO_TELEMETRY=1`). Qui solo codice: voci, musiche, effetti e immagini stanno nel magazzino `da-vicino-materiali`.

> **Dal 27/12/2026 i reel nuovi li fa un turno automatico, a partire dai buchi:** istruzioni in `produzione/ISTRUZIONI.md`, storie in `produzione/storie.csv`, prenotazioni in `produzione/prese/`. Le ricerche delle rubriche che non ne avevano una: `ricerca/METODO.md`. Il pacco si aggiorna con `produzione/pacco.sh` (primo giorno vuoto di ogni pagina, poi doppie uscite dove c'è margine).

> **Dal 28/12/2026 nomi, zone e voce di tutte le pagine sono in `NOMI-E-ZONE.md`** (dati: `ricerca/pagine.json`): quali quartieri sono di ogni pagina, come la voce chiama il posto, quali pagine non si producono ancora. Vale per tutte le rubriche e per tutte le chat, e viene prima di ogni elenco di zone più vecchio.

## Cominciare da zero in una chat nuova
1. Collegare con `add_repo` (accesso push) `QuartieriNews/da-vicino-macchina` in `/home/claude/da-vicino-macchina` (ramo `main`, clone leggero `--filter=blob:none`: i video del repository pesano 5 GB) e `QuartieriNews/da-vicino-materiali` in `/home/claude/da-vicino-materiali` (`--filter=blob:none --sparse`).
2. `bash /home/claude/da-vicino-macchina/formati-nuovi/ambiente.sh` prepara `/home/claude/lab` (provato da zero il 23/12: 10 secondi).
3. `cd /home/claude/lab && python3 tools/prossimo.py <quartiere>` dice il prossimo reel della lista `piano/<quartiere>.csv`, con didascalia e note dei revisori.
4. `tools/voce.sh <file voce> <nome> [puntata]` porta qui la voce e stampa le frasi numerate; poi `righe.py`, `tempi.py`, `mix.py`, `crea_sotto.sh` (o `crea.py`, `crea_libro.sh`), `scena.js`, `scatti.mjs`, `effetti.py`, `mix.py` di nuovo, `verifica_voce.py`, `ascolta.py`, `coda.sh`.
5. Guardare `out/<nome>-foglio.jpg`, mandare `out/<nome>.mp4` a Riccardo, poi `python3 tools/consegna.py <nome> <quartiere> <id> <didascalia.txt> <variante> attesa|si|no`: mette video e scheda nel ramo `nuovo-<quartiere>`. Il ramo `uscite` lo scrive solo il laboratorio.

Modelli da aprire prima di disegnare la prima scena (cartelle in `reel/`): Teatrino `2026-12-25-garbatella-lotto-24` e `2026-12-25-prati-stemma`; Sotto `2026-12-25-montesacro-acqua-sacra` e `2027-01-02-montesacro-nutrie`; libro pop-up `2026-12-24-ostia-il-compagno`; Lo strappo `2026-12-24-garbatella-una-e-falsa-3`.

Burattini di `carta.js`: angolo 0 = braccio verso destra, 0,5 π = verso il basso, valori negativi = verso l'alto. A riposo `b1: PI*.6, b2: PI*.4`; braccia alzate `b1: -PI*.72, b2: -PI*.28`. `CARTA.ancora(w, n)` cerca parole che *cominciano* cosi': «per» trova anche «perché», «chi» anche «chiassosi».

Didascalie: se nel reel nuovo non c'è più nessuna foto, togliere i crediti delle foto e la frase sulla licenza CC BY-SA; le fonti dei fatti restano.

## I primi 5 secondi devono coinvolgere (quasi obbligatorio, Riccardo, 26/12/2026)
Vale per tutte le rubriche, **ma non deve storpiarle**: se una rubrica o una singola storia non si presta a un inizio forte, resta com'è. Nei primi 5 secondi, **a voce e nella prima schermata**, ci deve essere almeno un elemento che coinvolge: una domanda, un fatto curioso o strano, una persona nota, una sfida, oppure il tema, quando è il tema che interessa. Nome del quartiere, data e indirizzo ci possono essere, ma da soli non bastano.

| Rubrica | Si presta? | L'inizio | Che cosa non si tocca |
|---|---|---|---|
| Perché…? | sì | la domanda, senza «Siamo a…» davanti | la risposta non sta nella prima frase |
| Chi era? | sì | il fatto strano nella prima frase | via o piazza, targa, «Ma chi era?» |
| I VIP | sì | il nome, se è noto; altrimenti l'episodio | il legame con il quartiere; le storie dolorose si aprono con misura |
| Il Quizzone | sì | la domanda, a voce e a schermo; sigla, ruota e tema via | anno, manifesti che si strappano, A B C, raddoppio |
| Una è falsa | sì | la sfida, com'è oggi | — |
| Dipinto qui | sì, a schermo (non ha voce) | la domanda e il quadro che nasce | il ritmo lento |
| Il weekend, Tutti al campo | sì | la battuta, com'è oggi | il formato approvato |
| Scritto qui | **dipende dalla storia** | la cosa strana dell'episodio, poi luogo e data | titolo e autore solo alla fine; le pagine d'atmosfera restano lente, con il titolo forte a schermo |

**Prima di consegnare** si scrive in una riga qual è l'elemento e a che secondo arriva, oppure perché la storia non si presta.

Elenco dei reel con l'inizio debole, uno per uno: `piano/aperture-deboli.csv`.

## Che cosa c'è
- `kit/`: `lab.js` (curve, sottotitoli parola per parola), `carta.js` (teatrino di carta: burattini, palazzi, strisce strappate, lettere ritagliate, `CARTA.avvia`), `libro.js` (libro pop-up: apertura, volta pagina, copertina), `base.css`; `sotto.js` (viaggio unico in verticale: terra, stanze, gallerie, telecamera, anni che scorrono).
- `tools/`: gli strumenti cercano tutto in `/home/claude/lab` (copiare qui dentro `kit`, `tools` e le cartelle di `reel`).
  - `crea.py <cartella> <QUARTIERE> <handle> <titolo>` pagina del reel; `crea_libro.sh` uguale, con `libro.js`
  - `voci_unite.py dividi <mp3 del magazzino> <nome>` rimette le righe di voce in `voci/<nome>/`
  - `mix.py <cartella>` audio e tempi delle parole; `rimonta.sh <nome>` rimette l'audio su un video già fatto senza rifare le immagini
  - `clic.mjs <cartella>` mette il suono del clic sul bottone «Segui» (lo chiama `render.sh`)
  - `scatti.mjs` fotogrammi di prova, `coda.sh <nome> <secondo copertina>` render e controllo, uno alla volta
  - `frasi.py`, `righe.py`, `tempi.py`: dalle puntate di Perché…? alle righe di voce scelte e messe in fila; `effetti.py` i suoni; `crea_sotto.sh` la pagina; `allarga.py` cambia le pause e sposta con loro scene ed effetti
  - `prepara_giorno.py`, `pacco.py`: versione per il pacco, pezzi per il caricamento e riga di `uscite.json`
- `reel/`: una cartella per reel (`mix.json`, `scena.js`; per le nutrie `nutria.js` + `src.js`, da unire in `scena.js`).
- `voci/`: tempi delle righe di voce.
- `weekend/`: Il weekend, formato «La pila dei boh», guidato da una scheda (leggere `weekend/LEGGIMI.md`).
- `calcio-campo/`: Tutti al campo, formato «Ve la buco!», guidato da una scheda (`calcio-campo/LEGGIMI.md`).
- `calcio-schedina/`: La schedina del quartiere, formato «Zitti tutti!»; la scheda esce già pronta dai risultati (`calcio-schedina/LEGGIMI.md`).
- `falsa-bocca/`: Una è falsa, formato «La Bocca della Verità», guidato da una scheda (`falsa-bocca/LEGGIMI.md`).
- `vip-marziano/`: I VIP del quartiere, formato «Il rapporto del marziano», guidato da una scheda (`vip-marziano/LEGGIMI.md`).
- `meta/`: caricamento su Facebook e Instagram (solo il laboratorio).

## Un unico flusso per tutte le pagine (dal 23/12 sera)
Le pagine del pacco stanno in `pagine.json` nel ramo `uscite` (asset_id e ora di ognuna). Le consegne delle sei pagine di prima entrano con `tools/raccogli.py`, che sostituisce il video di una riga già nel pacco; quelle delle **pagine nuove** con `tools/calendario_pagine.py`, che dà a ogni reel nuovo il primo giorno libero della sua pagina (un reel al giorno all'ora della pagina, rubriche alternate) e non scarica i video. Tutti e due si lanciano dentro il clone di `uscite` (`SECCO=1` per la sola lista), poi commit e push. Dal pacco il turno «Programmazione Business Suite» (13:47 e 21:47) programma su Facebook e Instagram i 10 giorni successivi. Una pagina nuova entra quando in `pagine.json` c'è il suo asset_id.

**Reel con il loro giorno (Il weekend, Tutti al campo).** Giorno e ora di ognuno stanno in `piano/datati.csv`: giovedì a pranzo il weekend; venerdì le partite (sera sulle sei pagine di prima, pranzo sulle nuove e dove la sera è occupata). Le chat li consegnano con `consegna.py` come gli altri, con l'id scritto lì; nel pacco li mette `tools/datati.py`, da lanciare nel clone di `uscite` insieme a `raccogli.py` e `calendario_pagine.py` (che li salta). Un reel scaduto non entra più.

## Qualità
`tools/misura_stile.py <video>`: movimento, fermi e volume contro i video di riferimento di Riccardo (magazzino, cartella `riferimenti/`). Regole nel documento di progetto `claude/laboratorio-formati-nuovi.md`, sezione 9.

## Audio: la voce sta davanti (richiesta di Riccardo, 23/12)
`mix.py` misura e stampa: musica sotto la voce a circa -21 LU dalla voce, nelle pause vere a circa -13, effetti sotto la voce almeno -17, **tutto il sottofondo almeno 17-18 LU sotto la voce**. Volume finale -14,5 LUFS. Nella ricodifica per il pacco non usare `loudnorm` in un solo passaggio: rialza la musica nelle pause.

## Voce: nessuna parola tagliata (richiesta di Riccardo, 23/12, 12:31 e 12:36)
**Controllo da fare per ogni reel, prima di mandarlo.** L'ultima cifra di una data («1934», «1170», «1645») si sentiva a metà: Whisper dice che la parola finisce prima del vero e dentro le doppie («quattro», «otto») c'è un silenzio di 60-120 ms che sembra la fine. `bordi.py` cerca una pausa di almeno 150 ms; `righe.py` lo usa da solo.
1. `ricuci.py <voce> <velocità> <cartella>` ritaglia righe già scelte (con `DRY=1` dice solo quali erano corte; `SOLOFINE=1`, `RIGHE=1,2`);
2. `verifica_voce.py <voce>` segnala i tagli secchi; 3. `ascolta.py <voce>` riascolta ogni riga con Whisper e confronta l'ultima parola e tutte le cifre;
4. guardare anche l'ultimo mezzo secondo della voce: in quella di Alessandro Michele c'era un colpo a -6 dB dopo l'ultima parola.

## Font
Pacchetti npm `@fontsource` (Abril Fatface, IM Fell Double Pica, Oswald, Instrument Serif, Alfa Slab One, Ultra, Passion One, Bowlby One, Bricolage Grotesque), file `.woff2` in `kit/font/`.

## Ritmo (richiesta di Riccardo, 23/12, 12:19)
Tra una data e l'altra servono pause vere: circa 0,7-0,8 s prima della frase con l'anno nuovo, passaggio della telecamera di almeno 1 s, l'anno d'arrivo fermo sullo schermo per circa 1 s.

### Quizzone e «Una è falsa» con un solo file (23/12 sera)
- `tools/copione.sh <nome>`: riallinea la voce al testo esatto di `voci/<nome>.txt` e stampa le frasi numerate.
- `kit/quizzone.js` + `kit/stile-strappo.css`: motore dei manifesti strappati. `QUIZ.quizzone({...})` per il Quizzone, `QUIZ.falsa({...})` per «Una è falsa» (le opzioni sono nel commento sopra ogni funzione). Nella scena restano solo i disegni: due esempi completi in `reel/aurelio-09-quizzone-1` e `reel/aurelio-11-una-e-falsa-3`.
- `tools/crea_quizzone.sh <cartella> <QUARTIERE> <handle> <titolo>`: monta la pagina.
- `tools/effetti_quiz.py` e `tools/effetti_falsa.py`: mettono da soli i suoni nei tempi giusti.
- Le scritte dentro i fogli strappati vanno a y 120 o più in basso: più in alto le mangia il bordo strappato.

### Da Teatrino a Sotto (Perché…?)
Riccardo vuole la rubrica Perché…? solo in «Sotto» (23/12). Un reel già fatto a scene si converte tenendo voce, tempi e disegni:
- `kit/viaggio.js` (`VIAGGIO.fai`): strada con il tombino → galleria → stanze → di nuovo strada; talpa, verme, reperti.
- `tools/riprendi_voce.py` (reel con `voce.json` e voce in un solo mp3) oppure `tools/recupera_voce.py <reel> <nome> <puntata> <video finito> "<frasi>"` (ritaglia la voce dal magazzino e la confronta con il video finito): preparano la cartella del lab.
- `tools/materiali.py <cartella>`: scarica dal magazzino musiche ed effetti che mancano.
- la funzione `scena(t)` deve essere una fila di `if(t…){…}` seguita da `var su=`; poi `tools/converti_viaggio.py <vecchia> <nuova> '{"strada":900,"z0":0.95,"rinvia":["s"]}'` (`rinvia`: le funzioni che scrivono le strisce dentro le scene, così restano sopra la stanza) e `tools/crea_viaggio.sh`.
- `tools/chiudi_sotto.sh <nome> <quartiere> <id> <cartella reel>`: consegna con la didascalia del pacco e salva il codice.
