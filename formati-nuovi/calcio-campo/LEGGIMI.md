# Tutti al campo · «Ve la buco!»

Il pallone spacca il vetro di Nannina; lei litiga coi ragazzini e ripara il vetro con i foglietti delle partite. Guidato da una **scheda** con 1, 2 o 3 partite: `modello/scena.js` non si tocca.

## Fare un reel
Tutti i passi stanno in `tools/kit_scheda.py` (dal lab, `cd /home/claude/lab`):
1. Le schede fino al 29 gennaio ci sono già (`schede/<venerdì di uscita>-<quartiere>.json`), dai dati del calcio e con le regole di scelta di `claude/rubrica-calcio-lotto-quartieri.md`. `casa_detta`, `ospite_detto`, `via_detta` servono quando la voce deve dire diversamente da quello che si legge; una via con il numero ne ha sempre bisogno. L'ora detta la scrive il programma.
2. `python3 tools/kit_scheda.py controlla <scheda>`, poi `prova <scheda>`: monta senza voce e fa il foglio, da guardare **accanto a quello del reel di prova**.
3. `kit_scheda.py pronta <scheda>`: la manda su `main`, pronta per la voce. Passano solo le partite del programma ufficiale (`stato` = `ufficiale`): quelle da calendario si confermano il martedì. **La voce la registra il laboratorio** (`tools/campo_voci.py`).
4. Quando la voce c'è: `kit_scheda.py video <scheda>`, poi `tools/consegna.py <nome> <quartiere> <id> didascalia.txt nuovo-buco attesa` (la didascalia è già nella scheda, campo `didascalia`). **Se il reel non è come la prova, `consegna.py` lo rifiuta** e dice perché.

## Mirko, il ragazzino
Tre battute registrate una volta sola il 23/12 (Gemini Live, voce **Zephyr**), alzate di tono dal codice: `cm-ragazzino`.

## Le due scenette (`aperture.json`)
**Solo due, uguali per tutti i quartieri** (Riccardo, 24/12, 18:45: «v'a buco e nun è 'no stadio, solo queste due varianti per tutti»). Si scrivono così: «nun è 'no stadio!» e «'A prossima vorta, v'a buco!» (non «ve 'a buco»). Non se ne aggiungono altre.
- `stadio`: «Ahó!» · «[Quartiere] nun è 'no stadio!» · «Scusi, signo'!» · «'A prossima vorta, v'a buco!» · «E 'ndo giocamo?» · «Ar campo!»
- `buco`: le stesse battute con le due frasi della nonna scambiate. Il ferro da calza esce sempre su «v'a buco!».

Una settimana l'una e una settimana l'altra; lo stesso venerdì metà pagine hanno la prima e metà la seconda. È già scritto nelle schede (`apertura`). Il cielo (tramonto, giorno, sera) cambia da solo o con `cielo` 0, 1, 2.

## La voce della nonna
Le battute fisse sono quelle registrate il 23/12 con Gemini 3.8 Live (voce Sulafat), approvate da Riccardo. Live però da questo ambiente non si raggiunge più (24/12): la frase con il nome del quartiere e le partite si registrano con Gemini TTS, **stessa voce Sulafat**, e il programma le riavvicina alle fisse (volume, altezza, ritmo di circa 10 lettere al secondo). Tutto in `tools/campo_voci.py`:
- `fisse`: una volta sola, già fatto (`cm-nonna`, `cm-nonna-stadio`, `cm-ragazzino`).
- `partite <venerdì di uscita>`: tre richieste per tutti e 15 i quartieri. Poi `verifica_voce.py`, `ascolta_bene.py`, `kit_scheda.py carica <voci>`.

Si scrive come si pronuncia, mai in italiano con l'ordine «parla romano».

## Un cortile per ogni quartiere, contro i doppioni (24/12)

- **Doppioni:** misurati con `tools/simili.py` (PDQ, l'algoritmo pubblicato da Meta). Con lo stesso cortile per tutti, due quartieri avevano fino al 68% di fotogrammi quasi uguali, anche con frasi diverse. Per questo ogni quartiere ha il suo cortile (`cortili.json`: palazzo, colori, lato, finestra, tende, gatto, vaso), e ogni settimana cambiano cielo, inquadratura, vetro rotto e colore dei fogli. La musica ruota fra cinque brani del magazzino. Dopo: 0% fra tutte le coppie dell'8/1 e fra le settimane della stessa pagina.
- Tutto si sceglie da solo da quartiere e data: **nella scheda non si scrive niente**. Un quartiere nuovo vuole la sua riga in `cortili.json`, poi si rimisura: `python3 tools/simili.py <cartelle montate o video>`.
