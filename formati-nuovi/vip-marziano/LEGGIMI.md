# I VIP del quartiere · «Il rapporto del marziano»

Un disco volante con un occhio solo cerca un umano di qui, in una Roma in tre dimensioni fatta con i palazzi veri. Guidato da una **scheda**: `modello/scena.js` non si tocca.

## Fare un reel
1. Fatti: **gli stessi** del reel che si sostituisce. Mai inventare emozioni o battute della persona, viva o morta. Un fatto nuovo solo con la fonte in didascalia. Niente cronaca giudiziaria.
2. La città: `python3 citta.py <pagina-nome> <lat> <lon> [--via "Via X"]`. Il punto è il posto della storia (casa, targa, teatro, campo). `--via` accende la via; serve per la scena `viavai`. Se dice «pochi palazzi», scegliere un punto vicino più abitato.
3. Scheda: copiare `schede/prova-ostia-guido-calza.json` o `schede/prova-montesacro-flaiano.json`.
   - `titolo`: tre righe corte; il nome del quartiere sta nel titolo **e** nella prima frase (`cerca`).
   - `luogo.voce` finisce con «È qui.».
   - `persona.foto`: un ritratto del magazzino, con licenza. Senza ritratto compare una sagoma col punto interrogativo.
   - `scene`: da 3 a 6 (tabella sotto). `chiave` = la parola su cui la scena scatta; `righe` = targhetta (sopra piccolo, sotto grande); `righe_su` = la parola su cui compare.
   - `oggi`: una foto di oggi e una domanda in due righe. `domanda_su` = la parola con cui comincia la domanda.
   - `{1912|millenovecentododici}` = si scrive 1912, si dice per esteso.
   - `lotto`: nome comune alle puntate registrate insieme: **una sola richiesta di voce per tutto il lotto**.
4. `python3 fai.py testo <lotto> schede/….json …`, poi le righe stampate (`tts.py`, voce **Charon**).
5. `python3 fai.py monta schede/<…>.json`, `scatti.mjs`, `coda.sh <nome> <copertina>`, `python3 fai.py didascalia …`, `consegna.py … nuovo-marziano attesa`.

`PROVA=1 python3 fai.py monta …` prova le scene senza voce.

## Le scene
| tipo | che cosa si vede | campi |
|---|---|---|
| `numero` | un numero o un anno nel gettone | `numero`, `righe` |
| `foto` | una foto letta dal raggio | `foto`, `fuoco` [x,y], `verticale`, `righe`, `credito` |
| `foglio` | un foglio battuto a macchina | `data`, `testo` (1-3 righe) |
| `insegne` | da una a tre insegne luminose (film, dischi, libri) | `insegne`, `su` (una parola per insegna) |
| `folla` | `festa` (saltano; con `poi` se ne vanno), `via`, `nera` (sagome scure e uno rosso) | `modo`, `poi`, `chiave`, `righe` |
| `arrivo` | `treno` o `nave` | `mezzo`, `righe` |
| `viavai` | automobiline con un nome, sulla via accesa | `chi` (serve `--via`) |
| `rialza` | muri e archi che si ricompongono | `righe`, `intero` |
| `oggetti` | oggetti che salgono nel raggio | `cose`: musica, teatro, libri, sport, cinema, cibo, natura, mostra, bambini, festa |

## Voci fisse
Una volta sola per tutte le pagine: `python3 fai.py fisse` («Rapporto dalla Terra. …, Roma.» per i 15 quartieri e il saluto finale). Nel magazzino: `voci/marziano-fisse.mp3`.

La mappa è di OpenStreetMap: la scritta c'è già sullo schermo e nella didascalia.
