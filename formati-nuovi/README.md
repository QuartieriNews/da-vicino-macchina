# Formati nuovi (laboratorio, dal 23/12/2026)

Reel disegnati tutti dal codice con HyperFrames 0.10.15 (`HYPERFRAMES_NO_TELEMETRY=1`). Qui solo codice: voci, musiche, effetti e immagini stanno nel magazzino `da-vicino-materiali`.

- `kit/`: `lab.js` (curve, sottotitoli parola per parola), `carta.js` (teatrino di carta: burattini, palazzi, strisce strappate, lettere ritagliate, `CARTA.avvia`), `libro.js` (libro pop-up: apertura, volta pagina, copertina), `base.css`; `sotto.js` (viaggio unico in verticale: terra, stanze, gallerie, telecamera, anni che scorrono).
- `tools/`: gli strumenti cercano tutto in `/home/claude/lab` (copiare qui dentro `kit`, `tools` e le cartelle di `reel`).
  - `crea.py <cartella> <QUARTIERE> <handle> <titolo>` pagina del reel; `crea_libro.sh` uguale, con `libro.js`
  - `voci_unite.py dividi <mp3 del magazzino> <nome>` rimette le righe di voce in `voci/<nome>/`
  - `mix.py <cartella>` audio e tempi delle parole; `rimonta.sh <nome>` rimette l'audio su un video già fatto senza rifare le immagini
  - `scatti.mjs` fotogrammi di prova, `coda.sh <nome> <secondo copertina>` render e controllo, uno alla volta
  - `frasi.py`, `righe.py`, `tempi.py`: dalle puntate di Perché…? alle righe di voce scelte e messe in fila; `effetti.py` i suoni; `crea_sotto.sh` la pagina; `allarga.py` cambia le pause e sposta con loro scene ed effetti
  - `prepara_giorno.py`, `pacco.py`: versione per il pacco, pezzi per il caricamento e riga di `uscite.json`
- `reel/`: una cartella per reel (`mix.json`, `scena.js`; per le nutrie `nutria.js` + `src.js`, da unire in `scena.js`).
- `voci/`: tempi delle righe di voce.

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
