# «Ve la buco!» (Tutti al campo, Centocelle)

Una pallonata spacca il vetro della nonna; lei ripara il vetro con tre foglietti, le tre partite di casa. **Non è produzione.**

- `scena.js` disegna tutto (cortile, pallone, vetro, gatto, foglietti). Le partite sono nell'elenco `FO`: ora, squadre, via.
- `sorgenti/voci.py` taglia le due voci, calcola la scaletta e scrive `mix.json` e `assets/tempi.js`.
- Le mani vengono da `falsa-bocca/pietra/mano.c` (tipo 3; ultimo parametro 1 = pugno). Le immagini sono nel magazzino:
  `esperimento-bocca-m3.webp` (qui `assets/img/mano.webp`) ed `esperimento-nonna-pugno.webp` (qui `assets/img/pugno.webp`).

Per farne un modello: `FO` e i testi in una scheda presa dai dati del calcio (`calcio/`), il caso con 1 o 2 partite (Prati),
e 4-5 scenette d'apertura da alternare, perché la stessa battuta ogni venerdì stanca.
