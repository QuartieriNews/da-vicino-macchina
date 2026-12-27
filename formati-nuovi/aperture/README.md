# Inizio forte: i primi 5 secondi (dal 27/12/2026)

Rifà l'inizio di un reel già finito, senza voce nuova e senza spesa: la frase forte che è già nel reel (stessa lettura) passa davanti con la sua scena, un cartello con il titolo resta in alto per circa 2 secondi, uno strappo di carta porta all'inizio di prima.

Ordine del Quizzone: domanda, anno, resto del contesto, risposte. Sigla e ruota del tema fuori.

1. `aperture.py`: per ogni id le parole di inizio e fine di ogni pezzo e il titolo del cartello.
2. `taglia.py` (silenzi con Silero VAD), poi `aggancia.py` (inizio esatto delle righe da `mix.json`): scrivono `tagli.json`.
   `fermi.json`: nei Quizzoni l'immagine si ferma sull'anno, prima che compaia la didascalia della frase dopo.
3. `ritardi.py`: secondi di fermo immagine all'inizio, quando la scena non è ancora pronta. Minimo 0,15.
4. `riapri.py <id>`: monta da `orig/<id>.mp4` (il video di prima, MAI quello già rifatto) a `out5/<id>.mp4`.
5. `controlla5.py foglio.jpg <id>…`: trascrive l'inizio e fa il foglio dei fotogrammi. Va guardato sempre.
6. `pacco5.py <id>…`: mette nel pacco (campo `apertura`) e prepara i pezzi per Meta. `segna5.py`: segna i post sostituiti.

## Controlli obbligatori
- **L'anno per intero.** L'anno sta dentro una riga di voce («Garbatella, 1978, una domanda…»), quindi il taglio non si aggancia da solo: il 27/12 in 16 Quizzoni su 27 l'ultima cifra era tagliata. `anni3.py` riascolta l'anno nel video finito, `anni2.py` mostra volume e parole attorno al taglio: la fine va nel minimo subito prima della parola dopo. Attenzione alle doppie (otto, quattro, sette): il silenzio della doppia sembra la fine della parola.
- **La prima parola.** La trascrizione deve cominciare con la prima parola del titolo parlato (a Tor Bella Monaca mancava «Cattivi»).
- **La didascalia del primo fotogramma** deve essere quella della frase forte, non della frase prima.
- **La frase forte sta in piedi da sola**: se la domanda dice «il suo vero nome», davanti ci vuole la frase che dice di chi si parla.
- I file `*.json` e i percorsi puntano alla cartella di lavoro `/home/claude/lab`: in una chat nuova vanno adattati.
