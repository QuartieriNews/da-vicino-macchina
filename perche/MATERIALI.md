# Materiali della rubrica «Perché…?» (non sono in questo repository)

Stanno nel magazzino `QuartieriNews/da-vicino-materiali`, catalogo `catalogo-perche.csv` di ogni cartella:

- `musica/perche-tema-01.mp3` → `puntate/<puntata>/assets/audio/musica.mp3` (tema della rubrica; varianti 02-04)
- `voci/perche-<quartiere>-<NN>.mp3` → `puntate/<quartiere>-<NN>/assets/audio/voce.mp3`
- `effetti/perche-*.mp3`: gli stessi effetti di `kit/sfx/`, che si rigenerano identici con `python3 strumenti/suoni.py`

Dopo aver rimesso voce e musica: `python3 strumenti/costruisci.py puntate/<puntata>`.
