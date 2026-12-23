# «Zitti tutti!» (La schedina del quartiere, Montesacro)

Pranzo della domenica visto dall'alto: la radiolina dà i risultati, il nonno li scrive sulla tovaglia di carta, la nonna
capisce fischi per fiaschi e la pasta si congela. **Non è produzione.**

- `sorgenti/tavola.js` disegna tovaglia, foglio, righe, pasta, radio, mani; le 13 partite sono nell'elenco `RI`
  (casa, ospite, risultato, segno, chi è del quartiere: `c`, `o` o `co` per il derby).
- `sorgenti/scena.js` ha l'inquadratura (`KA`), i fumetti (`URLI`) e il montaggio; `costruisci.sh` unisce tutto in `scena.js`.
- `sorgenti/voci.py` taglia le voci, calcola la scaletta e quando si scrive ogni riga (`RIGHE`).
- Audio con `strumenti/mix2.py`: la versione del laboratorio (voce davanti, musica 21 LU sotto) più l'effetto `radiolina`.
- Risultati: modello `calcio/modelli/schedina.index.html` (Montesacro, 27-30 novembre 2026, ufficiali LND al 4 dicembre).

Per farne un modello servono: `RI` e i testi della radio dai dati del calcio, un elenco di battute della nonna per nome di
squadra, 3-4 pranzi diversi, il caso con poche partite (Prati).
