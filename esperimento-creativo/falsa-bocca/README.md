# «La Bocca della Verità» (Una è falsa, Centocelle)

Tre mani giurano una cosa sul quartiere, una mente, la Bocca morde il bugiardo. **Non è produzione.**

- `pietra/maschera.c` calcola la Bocca come rilievo e la disegna a tratto d'incisione; `pietra/mano.c` fa le mani
  (1 ragazzo, 2 professore, 3 nonna; secondo parametro 1 = dita gonfie dopo il morso). `pietra/tutte.sh` fa i 24 stati
  (4 espressioni per l'apertura della bocca). Le immagini finite sono nel magazzino: `immagini/esperimento-bocca-*.webp`
  (qui dentro si chiamano `b0_p3.webp`, `m1.webp`… in `assets/img/`).
- `pietra/voci.py` taglia le quattro letture (Gemini 3.1, 24/12) sui silenzi misurati, senza mai fermarsi dentro una
  parola (le doppie come in «occhi» hanno un piccolo silenzio in mezzo), ricava i tempi delle parole da ogni clip, calcola tutta la scaletta dalla durata delle voci e scrive `mix.json`,
  `assets/tempi.js` e `assets/voce.js` (il volume della voce, che muove la bocca). `pietra/pagina.py` scrive `index.html`.
- `scena.js` non contiene tempi: li legge tutti da `tempi.js`. I testi della lapide sono nell'elenco `LAP`.
- L'indizio nascosto è nella funzione `rosso`: gli occhi si accendono sulla parola «papi», per circa un quarto di secondo.

Il modello a scheda è su `main`, `formati-nuovi/falsa-bocca/` (fatto dal laboratorio il 23/12). Qui resta il reel di prova.
L'audio si monta con `strumenti/mix2.py` (musica circa 21 LU sotto la voce).
