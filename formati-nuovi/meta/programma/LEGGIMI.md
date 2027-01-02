# Cosa esce nei prossimi 7 giorni

Pagina di Riccardo (2/1/2027): tutte le pagine social in riga, i prossimi sette giorni in colonna, una frase brevissima per post, «Niente» dove non c'è.
- `index.html`: la pagina. Le colonne avanzano da sole; legge `programma.json`. Non si tocca a ogni giro.
- `pagine.json`: le righe. Pagina nuova = una riga in più (con `outstand` se i post stanno su Outstand).
- `frasi.json`: una frase per post (al massimo 42 caratteri). Chiave: id del reel, oppure `o:<id Outstand>`.
- `genera.py <risultato di Outstand list_posts>`: scrive `programma.json`; se manca una frase la elenca e si ferma.
- Dopo ogni caricamento su Meta o Outstand conviene rilanciare `genera.py` e ripubblicare solo `programma.json`.
