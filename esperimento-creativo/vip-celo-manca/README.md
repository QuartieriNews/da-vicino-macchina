# «Celo, manca» (I VIP del quartiere, Montesacro)

L'album di figurine del quartiere. Una bustina si strappa: due figurine «celo», una «manca». Si legge il retro
(ruolo, esordio, trofei, squadra, in casa), poi la figurina si gira, finisce nell'album, e la chiusura chiede chi manca
ancora. **Non è produzione**: prima alternativa al «rapporto del marziano», scartato da Riccardo il 24/12.

- `voci.py` calcola la scaletta dalla voce tagliata (`voci/figu`, Gemini 3.1, voce Achird) e scrive `mix.json` e `assets/tempi.js`;
  l'audio si monta con `strumenti/mix2.py`. Nessun tempo è scritto a mano nella scena.
- `figure.py` ritaglia i ritratti (`strumenti/scontorna.py`, modello IS-Net di rembg, gratuito) e li porta a due inchiostri con un velo di retino.
  Le foto non stanno qui: sono nel magazzino privato, `immagini/esperimento-figurina-*.webp`, con fonte e licenza nel catalogo.
- `texture.js` disegna una volta sola banco, bustina, figurine (davanti e retro), album e targa; `scena.js` muove tutto. `costruisci.sh` li unisce.
- Il primo e l'ultimo fotogramma sono uguali: il reel riparte senza stacco.

Per farne un modello: una scheda con nome, ruolo, numero, foto, cinque righe del retro e la scenetta di ogni riga, le due figurine «celo»
(VIP già usciti dello stesso quartiere), la frase finale. Scenette pronte: treno, coppa con targhetta, pellicola a tre quadri, targa di marmo con civico.
