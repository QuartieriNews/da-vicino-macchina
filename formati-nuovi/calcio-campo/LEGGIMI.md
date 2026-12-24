# Tutti al campo · «Ve la buco!»

Il pallone spacca il vetro di Nannina; lei litiga coi ragazzini e ripara il vetro con i foglietti delle partite. Guidato da una **scheda** con 1, 2 o 3 partite: `modello/scena.js` non si tocca.

## Fare un reel
Tutti i passi stanno in `tools/kit_scheda.py` (dal lab, `cd /home/claude/lab`):
1. Le schede fino al 29 gennaio ci sono già (`schede/<venerdì di uscita>-<quartiere>.json`), dai dati del calcio e con le regole di scelta di `claude/rubrica-calcio-lotto-quartieri.md`. `casa_detta`, `ospite_detto`, `via_detta` servono quando la voce deve dire diversamente da quello che si legge; una via con il numero ne ha sempre bisogno. L'ora detta la scrive il programma.
2. `python3 tools/kit_scheda.py controlla <scheda>`, poi `prova <scheda>`: monta senza voce e fa il foglio, da guardare **accanto a quello del reel di prova**.
3. `kit_scheda.py pronta <scheda>`: la manda su `main`, pronta per la voce. Passano solo le partite del programma ufficiale (`stato` = `ufficiale`): quelle da calendario si confermano il martedì. **La voce la registra il laboratorio** (`live.py`, Sulafat, 2-3 letture: il modello può cambiare le parole).
4. Quando la voce c'è: `kit_scheda.py video <scheda>`, poi `tools/consegna.py <nome> <quartiere> <id> didascalia.txt nuovo-buco attesa` (la didascalia è già nella scheda, campo `didascalia`). **Se il reel non è come la prova, `consegna.py` lo rifiuta** e dice perché.

## Mirko, il ragazzino
Si registra una volta sola (`python3 fai.py ragazzino`, voce **Zephyr**), poi `align.py`, `cut.py cm-ragazzino 1.0 0.22` e, su ogni riga, `rubberband=tempo=1.0:pitch=1.10:formant=shifted`. La cartella si chiama `cm-ragazzino`.

## Le quattro scenette (`aperture.json`)
`stadio` · `sugo` · `riposino` · `terzo-vetro`. La stessa pagina non ripete la scenetta prima di 4 settimane; lo stesso venerdì le pagine ne usano di diverse. Il cielo (tramonto, giorno, sera) cambia da solo o con `cielo` 0, 1, 2.

## Il romanesco
Si scrive come si pronuncia, mai in italiano con l'ordine «parla romano». Le voci romane dei modelli TTS sono state bocciate da Riccardo (23/12): solo Live.
