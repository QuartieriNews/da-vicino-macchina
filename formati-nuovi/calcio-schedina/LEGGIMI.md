# La schedina del quartiere · «Zitti tutti!»

Pranzo della domenica visto dall'alto: la radiolina dà i risultati, Otello li scrive sulla tovaglia di carta, Nannina capisce fischi per fiaschi e la pasta si congela. Guidato da una **scheda**: `modello/scena.js` non si tocca.

## Fare i reel del martedì
1. I risultati, con le regole di sempre (`claude/rubrica-calcio-lotto-quartieri.md`, `calcio/README.md`): `calcio/quartieri_dati.py` scrive un file per quartiere.
2. `python3 fai.py bozza <dati>/<quartiere>.json schede/<…>.json`: la scheda esce **già pronta**. Mette prima le vittorie, poi derby, pareggi e sconfitte; sceglie le battute e il piatto. Leggerla e correggere i nomi che la radio direbbe male.
3. `python3 fai.py testo schede/<…>.json`, poi la riga stampata (`live.py`, voce **Rasalgethi**): si registra **solo la radio**, una richiesta a pagina. Le altre voci ci sono già.
4. `align.py <voce>`, `cut.py <voce> 1.36 0.05`, `verifica_voce.py`: ogni numero va confrontato con il risultato.
5. `python3 fai.py monta schede/<…>.json`, `scatti.mjs`, `coda.sh <nome> <copertina>`, `python3 fai.py didascalia …`, `consegna.py … nuovo-zitti attesa`.

`PROVA=1 python3 fai.py monta …` prova le scene senza voci. Regge da 2 a 13 partite (con 2, come a Prati, dura circa 18 secondi).

## La scheda
- `apertura`: `rigatoni`, `bucatini`, `gnocchi`, `carbonara` (cambiano strillo, battuta, piatto e tovaglia; girano da sole ogni settimana).
- `blocchi`: una frase della radio, le sue partite e una `reazione`. Nella frase «#» sta davanti alla squadra: lì Otello scrive la riga. I «#» sono tanti quante le partite.
- La radio dice prima i gol **della squadra del quartiere**; sul foglio il risultato è casa-ospite. `chi`: `c` di casa, `o` ospite, `co` derby.
- `*` nel risultato = solo da referto (la didascalia lo spiega da sola).
- `gag`: `indica` (Nannina col dito sulla riga), `maritozzo` (con il gatto), `palle` (`n` palloni, per le partite con 7 gol o più).

## Voci fisse e battute
`python3 fai.py fisse`: tutte le battute di `battute.json` (Otello **Algenib**, Nannina **Sulafat**, «Attenzione!» **Rasalgethi**), una volta sola, con `gemini-3.8-live`. Cartelle `sc-nonno`, `sc-nonna`, `sc-radio`; `cut.py` a 1.15 per loro. Una battuta nuova si aggiunge a `battute.json` e si registra da sola: `testo` avvisa se manca.
I nomi storpiati di Nannina stanno in `squadre`: scherzano sul **nome**, mai sulla squadra o sulle persone.
