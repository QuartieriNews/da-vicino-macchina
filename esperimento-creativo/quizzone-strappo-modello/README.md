# «Lo strappo», modello a scheda

Dal foglio dati di una puntata al reel finito. Una scheda = una puntata; la grafica non si tocca.
**Non è produzione**: vive sul ramo `esperimento-creativo-dic26` finché Riccardo non decide se e quando provarlo.

## Come si usa

    python3 fai.py schede/<id>.json prova     # voce già fatta: monta, controlla, foglio di prova in /tmp/prova-<id>.jpg
    python3 fai.py schede/<id>.json render    # video, copertina e didascalia in lab/out/strappo-<id>.*
    python3 fai.py schede/<id>.json tutto     # tutto, compresa la voce (una lettura Gemini, 1-2 centesimi)

Se la scheda non rispetta le regole il programma si ferma prima di spendere.
La voce si rifà solo se il testo cambia o se si cancella `lab/voci/strappo-<id>.wav`.
`MODELLO_TTS` sceglie il modello di voce: senza niente usa `gemini-3.1-flash-tts-preview`, quello scelto da Riccardo.

## Come si scrive una scheda

- **Cinque indizi veri, dal più difficile al più facile.** Ognuno comincia con «Primo strappo: / Secondo: / Terzo: /
  Quarto: / Ultimo strappo:» e sta in 13 parole. Nessuno può contenere la risposta (elenco `vietate`).
- **La risposta è un nome**: al massimo 9 lettere in `parola`, il resto in `sopra`.
- **Ogni indizio ha un posto fisso sul manifesto**, usato una volta sola:
  A luogo (foto + 3 scritte), B riga unica, C icona + 2 scritte, D numero grande + 2 scritte, E fondo (2 scritte).
  L'ordine degli strappi è quello degli indizi, non quello dei posti.
- Icone pronte per C: microfono, stella, cuore, bandiera, aereo, libro, pallone, corona, treno.
- **Raddoppio**: una seconda domanda sullo stesso luogo. La risposta va solo in fondo alla didascalia, mai nel video.
- La prima frase e la testata dicono «Quartiere …». Le fonti sono obbligatorie.
- `colori.terza` è il colore della terza scritta di D: sul giallo e sull'arancio serve il rosso, il crema non si legge.
- `immagine.ritaglio` è la parte di foto da usare (sinistra, alto, destra, basso, da 0 a 1).

## Che cosa serve oltre a questi file

- `fai.py` cerca tutto in `/home/claude/lab`: va in `lab/strappo/`, gli `strumenti/` in `lab/tools/`.
- In `modello/assets/`: `lab.js` (in `kit/`), `gsap.min.js`, `grana.png` e i caratteri di Fontsource citati in `index.html`.
- Dal magazzino privato: la voce della puntata Beatles (regola e chiusura si riusano, gratis), effetti e musica
  con il prefisso `esperimento-`, e la foto del luogo.

## Schede

| Scheda | Risposta | A che serve |
|---|---|---|
| `prati-4` | i Beatles | controllo: deve ridare il reel dell'esperimento |
| `montesacro-4` | Simón Bolívar | prova; la storia è già nel pacco nel formato 2027 |
| `garbatella-5` | Giovanni Paolo II | prova; la storia è già nel pacco nel formato 2027 |
| `centocelle-1` | Wilbur Wright | prova; la storia è già uscita il 7 dicembre |

Sono dimostrazioni: non vanno pubblicate, sarebbero doppioni.
