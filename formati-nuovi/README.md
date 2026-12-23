# Formati nuovi (laboratorio, dal 23/12/2026)

Reel disegnati tutti dal codice con HyperFrames 0.10.15 (`HYPERFRAMES_NO_TELEMETRY=1`). Qui solo codice: voci, musiche, effetti e immagini stanno nel magazzino `da-vicino-materiali`.

- `kit/`: `lab.js` (curve, sottotitoli parola per parola), `carta.js` (teatrino di carta: burattini, palazzi, strisce strappate, lettere ritagliate, `CARTA.avvia`), `libro.js` (libro pop-up: apertura, volta pagina, copertina), `base.css`.
- `tools/`: gli strumenti cercano tutto in `/home/claude/lab` (copiare qui dentro `kit`, `tools` e le cartelle di `reel`).
  - `crea.py <cartella> <QUARTIERE> <handle> <titolo>` pagina del reel; `crea_libro.sh` uguale, con `libro.js`
  - `voci_unite.py dividi <mp3 del magazzino> <nome>` rimette le righe di voce in `voci/<nome>/`
  - `mix.py <cartella>` audio e tempi delle parole; `rimonta.sh <nome>` rimette l'audio su un video già fatto senza rifare le immagini
  - `scatti.mjs` fotogrammi di prova, `coda.sh <nome> <secondo copertina>` render e controllo, uno alla volta
- `reel/`: una cartella per reel (`mix.json`, `scena.js`; per le nutrie `nutria.js` + `src.js`, da unire in `scena.js`).
- `voci/`: tempi delle righe di voce.

## Audio: la voce sta davanti (richiesta di Riccardo, 23/12)
`mix.py` misura e stampa: musica sotto la voce a circa -21 LU dalla voce, nelle pause vere a circa -13, effetti sotto la voce almeno -17, **tutto il sottofondo almeno 17-18 LU sotto la voce**. Volume finale -14,5 LUFS. Nella ricodifica per il pacco non usare `loudnorm` in un solo passaggio: rialza la musica nelle pause.

## Font
Pacchetti npm `@fontsource` (Abril Fatface, IM Fell Double Pica, Oswald, Instrument Serif, Alfa Slab One, Ultra, Passion One, Bowlby One, Bricolage Grotesque), file `.woff2` in `kit/font/`.
