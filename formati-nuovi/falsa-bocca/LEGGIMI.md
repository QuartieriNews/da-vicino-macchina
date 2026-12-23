# Una è falsa · «La Bocca della Verità»

Tre mani giurano una cosa sul quartiere dentro la Bocca della Verità. Una mente, e la Bocca morde. Guidato da una **scheda**: `modello/scena.js` non si tocca.

## Fare un reel
1. Fatti: **gli stessi** del reel che si sostituisce (due veri, uno falso con la correzione). Un fatto nuovo solo con la fonte in didascalia.
2. Scheda: copiare `schede/prova-ostia.json`.
   - `lotto`: nome comune alle puntate registrate insieme. Le voci costano una richiesta per personaggio **a lotto**, non a puntata: preparare 5-10 puntate e registrarle in una volta.
   - `giuramenti`: tre, nell'ordine 1, 2, 3. `mano`: 1 ragazzo, 2 professore, 3 nonna (tutte e tre diverse; cambiare ordine da una puntata all'altra). `voce` finisce con «Giuro!» o «Lo giuro!». `lapide`: tre righe, al massimo 24 caratteri; «TESTO|parola» = la riga compare su quella parola.
   - `falsa`: quale dei tre mente (cambiarla ogni volta). `indizio`: la parola su cui gli occhi si accendono per un quarto di secondo.
   - `domanda`: quello che la Bocca chiede allo svelamento. `perche` e `lapide_perche`: la spiegazione dei due veri.
   - `smentita`: due righe che dicono com'è andata davvero.
   - I tre giuramenti insieme stanno sotto le 45 parole; il reel sotto i 50 secondi.
3. `python3 fai.py testo <lotto> schede/*.json`, poi per ogni testo stampato `tts.py <nome> <voce>`, `align.py`, `cut.py` (tempi e tono nella riga stampata; il quarto numero è il tono, .94 per la Bocca), `verifica_voce.py`, `ascolta.py`.
4. `python3 fai.py monta schede/<…>.json`, `scatti.mjs`, `coda.sh <nome> <copertina>`, `python3 fai.py didascalia …`, `consegna.py … nuovo-bocca attesa`.

`PROVA=1 python3 fai.py monta …` prova le scene senza voci.

## Voci fisse
Si registrano una volta sola per tutte le pagine: `python3 fai.py fisse` (nomi dei 15 quartieri, conto alla rovescia, mugugni, i tre urli). Nel magazzino: `voci/bocca-fisse.mp3`, `voci/bocca-ahi-1/2/3.mp3`.

## Immagini
Nel magazzino, `immagini/esperimento-bocca-*.webp`: 24 stati della Bocca, tre mani, tre mani morse. Si rifanno con `pietra/tutte.sh` (`maschera.c`, `mano.c`).
