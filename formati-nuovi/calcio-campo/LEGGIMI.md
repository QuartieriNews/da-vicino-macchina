# Tutti al campo · «Ve la buco!»

Il pallone spacca il vetro di Nannina; lei litiga coi ragazzini e ripara il vetro con i foglietti delle partite. Guidato da una **scheda** con 1, 2 o 3 partite: `modello/scena.js` non si tocca.

## Fare un reel (giovedì, per il venerdì sera)
1. Partite dai dati del calcio, regole di scelta comprese (`claude/rubrica-calcio-lotto-quartieri.md`: in casa, nel municipio della pagina, al massimo 3, niente bambini). Il venerdì ricontrollare le variazioni.
2. Scheda: copiare `schede/prova-centocelle.json`. `casa_detta`, `ospite_detto`, `via_detta` servono quando la voce deve dire diversamente da quello che si legge («via di Centocelle, cento»). L'ora detta la scrive il programma.
3. `python3 fai.py testo schede/<…>.json`, poi la riga stampata (`live.py`, voce **Sulafat**, modello `gemini-3.8-live`): 2-3 letture, si tiene la più fluida. Trascrivere e confrontare: il modello può cambiare le parole.
4. `align.py <voce>`, `cut.py <voce> 1.15 0.22`, `verifica_voce.py`, `ascolta.py`.
5. `python3 fai.py monta schede/<…>.json`, `scatti.mjs`, `coda.sh <nome> <copertina>`, `consegna.py … nuovo-buco attesa`.

`PROVA=1 python3 fai.py monta …` prova le scene senza voci.

## Mirko, il ragazzino
Si registra una volta sola (`python3 fai.py ragazzino`, voce **Zephyr**), poi `align.py`, `cut.py cm-ragazzino 1.0 0.22` e, su ogni riga, `rubberband=tempo=1.0:pitch=1.10:formant=shifted`. La cartella si chiama `cm-ragazzino`.

## Le quattro scenette (`aperture.json`)
`stadio` · `sugo` · `riposino` · `terzo-vetro`. La stessa pagina non ripete la scenetta prima di 4 settimane; lo stesso venerdì le pagine ne usano di diverse. Il cielo (tramonto, giorno, sera) cambia da solo o con `cielo` 0, 1, 2.

## Il romanesco
Si scrive come si pronuncia, mai in italiano con l'ordine «parla romano». Le voci romane dei modelli TTS sono state bocciate da Riccardo (23/12): solo Live.
