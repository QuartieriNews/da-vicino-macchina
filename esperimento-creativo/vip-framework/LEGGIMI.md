# Framework dei VIP: una scheda, un reel

Due formati, lo stesso motore. Si scrive una scheda in `schede/`, la grafica non si tocca.
**Non è produzione** finché Riccardo non dà il sì: vive sul ramo `esperimento-creativo-dic26`.

| | A. «Fatto forte» (Paparazzi) | B. «Prima di essere famoso» |
|---|---|---|
| Quando | il fatto lo conosce anche chi non sa il nome | la persona è famosa, ma il fatto forte non c'è |
| Parte da | la cosa famosa (una parola, un film) | un indovinello su chi è oggi |
| Cuore | la storia dietro la cosa | il nastro torna indietro: il lavoro, la scuola, il campetto |
| Domanda fissa | «Sai di chi parlo?» | «Ci sei arrivato?» |
| Finale | «è roba di …», «Mandalo a un vicino che non lo sa» | «Chi di voi se lo ricorda?», nei commenti |
| Colori | passato in bianco e nero, quartiere a colori, titoli gialli | foto a colori, ricordi da album, titoli bianchi e corallo |
| Nella scheda | niente | `"formato": "prima"` |

## I passi

    python3 fai.py <scheda> controlla      # regole, durata stimata: gratis
    SENZA_VOCE=1 python3 fai.py <scheda> prova   # foglio di fotogrammi con tempi stimati: gratis
    python3 fai.py <scheda> voce           # una lettura Gemini (circa 3 centesimi), riascoltata frase per frase
    python3 fai.py <scheda> rileggi 3,7    # solo le frasi lette male
    python3 fai.py <scheda> prova          # foglio con i tempi veri, in /tmp/prova-<id>.jpg
    python3 fai.py <scheda> video          # video, misure, foglio finale, didascalia con crediti e fonti

La spesa va scritta in `claude/spese-strumenti.md`, voce e foto nuove nel magazzino con il catalogo.

## Le regole di Riccardo che il programma controlla

- **Il VIP non è «Chi era?»**: niente «chi era» nella voce; nel formato A la via si vede solo dopo la domanda, come prova.
  Chi è morto e ha una via nel quartiere va in «Chi era?».
- **Niente annate** (24 dicembre 2026: «hanno stancato»), né a voce né grandi a schermo. Al loro posto una scena.
- Il quartiere nel primo testo a schermo; Prati è sempre «quartiere Prati».
- L'invito a seguire a voce, subito prima di svelare il nome. Il nome non esce mai prima.
- Tre domande prima di cominciare (`filtro`): fatto noto, legame con una fonte, foto della persona con licenza chiara.
- Ogni foto con file, credito, fonte e licenza. Le foto delle persone le mette Riccardo nella cartella Drive
  «Da vicino · foto VIP»; finché manca, `"manca": true` monta un segnaposto e il video finale non parte.
- 45-55 secondi, frasi sotto le 26 parole, numeri scritti in lettere nella voce, mai più di 3 lampi al secondo.

## Come si scrive una scena

`dice` è la frase letta. Se comincia con `+` continua la frase della scena prima; `|` separa due frasi nella stessa scena.
Gli elementi si agganciano a una parola: `"grande_quando": "Oscar"`, `"foto+0.3"` (0,3 s dopo), `"Era#2"` (la seconda volta).
Le frasi lunghe hanno uno stacco automatico a metà scena; `"fermo": true` lo toglie.

- **A:** `gancio, foto, quartiere, oggetto, istantanea, pagine, documento, titolo, ritagli, domanda, invito, strade, luogo, nome, insieme, premio, richiamo, orgoglio, provino`
- **B:** `indizi, mistero, quartiere, ricordo, incontro, foto, voce, domanda, invito, nome, frase, appello`
- `"entra": "pellicola"` (A) e `"entra": "riavvolgi"` (B) portano nel passato.
- `gesto` è il rumore e il movimento dei tagli: `flash`, `ciak`, `fischio`, `timbro`, `nastro`.
- `zona` è il nome detto nel reel quando è diverso dalla pagina (Torre Gaia su «Torre Angela da vicino»).

Il modo più veloce: copiare la scheda più simile e cambiare fatti, foto e parole.

## Schede

| Scheda | Formato | Stato |
|---|---|---|
| `montesacro-ennio-flaiano` | A | rifà il reel approvato da Riccardo il 24/12 (fotogrammi quasi identici, stessa durata) |
| `torre-angela-lamberto-maggiorani` | A | seconda prova, in attesa del parere di Riccardo |
| `ostia-luca-ward` | B | bozza, manca la foto |

## Che cosa serve oltre a questi file

Tutto cerca in `/home/claude/lab`: questa cartella va in `lab/vip/`, gli `strumenti/` in `lab/tools/`. In `modello/assets/`:
`gsap.min.js`, `lab.js`, `grana.png`, i caratteri in `font/`. Dal magazzino: foto, musiche, effetti (`suoni-framework.py` rifà ciak
e fischietto) e le frasi fisse `voci/kit-vip-umbriel-*.mp3`. Il controllo a orecchio resta a Riccardo: qui ci sono solo misure e trascrizione.
