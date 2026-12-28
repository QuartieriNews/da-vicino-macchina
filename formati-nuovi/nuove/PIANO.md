# Le 24 pagine nuove: ricerca e reel senza sosta (dal 28/12/2026, 14:19, al 29/12, 17:00)

Richiesta di Riccardo (28/12, 14:19): per ogni pagina «da vicino» che ancora non esiste, un reel alla volta, **uno ogni 30-45 minuti, ogni volta di una rubrica diversa**, fino a domani alle 17. «La cosa importante innanzitutto è fare una ricerca approfondita e sistematizzata e di qualità»; poi reel di buona durata, con qualcosa di coinvolgente nei primi 3, massimo 5 secondi, l'invito a seguire la pagina a metà reel, e alla fine **ripassare sul reel: se la qualità non è alta, si rifà**. Se qualcosa blocca il lavoro, avviso urgente.

Le pagine sono quelle con `campagna: "nuove"` in `../ricerca/pagine.json`: le 20 che non avevano niente, più Acilia, Roma Nord, Primavalle Torrevecchia e Cinecittà. Nomi, zone e formule a voce: `../NOMI-E-ZONE.md`. Primo giro: un reel per pagina, nell'ordine di `coda.csv`. Dal secondo giro sceglie `nuove.py`: la pagina che ne ha meno, una rubrica che non ha ancora e diversa dall'ultima.

Alle 14:29 Riccardo ha chiesto di più: un reel all'ora per ogni quartiere, se la qualità regge. Non regge per tutte e 24 (100 voci al giorno, non abbastanza storie forti), quindi si va al massimo che la qualità permette: **4 reel all'ora**. Tre turni all'ora lavorano insieme: **la ricerca** (sezione 2) riempie `schede/<pagina>.json`; **i reel A e B** (sezione 1), ognuno con metà delle pagine, ne fanno due per turno. Il laboratorio riguarda ogni reel consegnato e boccia quelli che non sono all'altezza: tornano in cima a `prossima` con le note. Nessuno guarda: non si fanno domande, si decide.

**Rubriche:** Perché…?, I VIP del quartiere, Chi era?, Il Quizzone, Scritto qui. **Mai qui:** Dipinto qui (ritirata), Una è falsa, La schedina, i formati bocciati (marziano, Bocca della Verità, Zitti tutti) e quelle che non si fanno in anticipo (Il weekend, Tutti al campo).

## 1. Il turno dei reel
Ambiente: `../produzione/ISTRUZIONI.md`, sezione 0 (con `user.name` «Pagine nuove»). Le sue sezioni 2, 3, 4 e 5 valgono anche qui, con queste differenze.

1. **Scegliere:** `cd /home/claude/da-vicino-macchina/formati-nuovi/nuove && python3 nuove.py prossima <A o B>` (il messaggio del turno dice quale). Si fa il primo dell'elenco; se c'è «PRIMA DI TUTTO, DA RIFARE» si comincia da quello, seguendo le note. `nuove.py scheda <pagina> <id>` stampa storia e fonti.
2. **Controllare la storia prima di prenotare (5 minuti, vale più di tutto il resto):**
   - **La zona.** Le schede con `zona_da_controllare` sono state trovate con le zone vecchie. `ricerca.py dove "<quartiere>"`; se serve la mappa, `nuove.py dove <lat> <lon>` con le coordinate di una fonte (Wikipedia, scheda del monumento). Fuori zona: `nuove.py scarta <pagina> <id> "<motivo>"` e di nuovo `prossima`.
   - **I fatti.** Riaprire almeno due fonti della scheda: legame con il posto e fatto che sorprende. **Come si aprono:** l'indirizzo scritto nella scheda non si apre direttamente (fa partire una richiesta di ok a Riccardo, che ne riceve decine): si cerca la fonte con WebSearch, titolo o sito più argomento, e si apre il risultato. Se una pagina chiede l'ok o non si apre, si lascia e si usa un'altra fonte. Anni controllati due volte.
   - **Il gancio.** Che cosa sente chi scorre nei primi 3 secondi? Se la risposta è un luogo, una data o un nome sconosciuto, si gira la storia finché davanti c'è il fatto strano, la domanda o il nome noto.
3. **Prenotare:** `nuove.py prenota <pagina> <rubrica> <id reel> "<titolo>" <id scheda>`. Id: `perche-<pagina>-<slug>`, `vip-<pagina>-<slug>`, `chi-era-<pagina>-<slug>`, `quiz-quizzone-<pagina>-<slug>`, `scritto-qui-<pagina>-<slug>`. Poi `turno.py voce`, `fatto`, `lascia` come sempre.
4. **Testo:** 11-14 righe, 90-120 parole: **il reel dura 35-50 secondi**. La prima riga è il fatto (entro 5 secondi) con il nome del posto dentro la frase; ogni 2-3 righe una sorpresa nuova; almeno **tre fatti che non si trovano nella prima frase di Wikipedia**; niente elenchi di date. L'ultima è una domanda facile, a cui un abitante risponde con un ricordo suo.
5. **Voce:** una sola lettura (Umbriel e Vindemiatrix alternate). Tetto di questo turno: **65 richieste Gemini al giorno** per A e B insieme; quando sono finite, o se Gemini si blocca, voce di riserva ElevenLabs (sezione 4) (il contatore riparte alle 9 di Roma), diviso da quello del turno di prima.
6. **Pagina del reel:** `nuovo.py <n> <n> "<NOME DELLA PAGINA IN MAIUSCOLO>" "<Nome della pagina> da vicino" "<titolo>" <musica> <montaggio>`. **Lo username non esiste ancora: mai scrivere una @** nel video o nella didascalia; con il nome e gli spazi la pillola diventa «Segui San Giovanni da vicino».
7. **L'invito a seguire si dice a voce, a metà reel, tra una domanda e la sua risposta** (Riccardo, 28/12, 23:47: «vorrei che tra una domanda e una risposta uscisse qualcosa tipo "ma prima segui la nostra pagina" e poi la risposta»). Vale per ogni reel con la voce ancora da registrare, di tutte le rubriche:
   - **Nel testo, tre righe di fila** tra il 35% e il 55% della durata: la domanda che chi guarda vuole sciogliere («E chi c'era dietro quella porta?»), poi **una riga da sola** con l'invito, poi **subito la risposta vera**, che è il colpo di scena più bello. Mai una domanda finta, mai far aspettare la risposta oltre la riga dopo.
   - Le frasi, da alternare: «Ma prima, segui la nostra pagina!» · «Te lo diciamo subito. Ma prima, segui la nostra pagina!» · «La risposta arriva: ma prima, segui la nostra pagina!» · «Ma prima di scoprirlo, segui la nostra pagina!». Al massimo due secondi, tono allegro e leggero, non da pubblicità. La parola «pagina» ci deve essere.
   - **Quizzone:** dopo il conto alla rovescia e prima della risposta: «Cinque secondi!» … «Ma prima, segui la nostra pagina!» «Un elefante!». In `QUIZ.quizzone({…})`: `tCO` inizio del conto (la pausa scende a circa 4 secondi), `tCF` = `segui` = inizio dell'invito (il conto si ferma lì), `prima:1`, `parla:` durata della frase, `tR` = inizio della risposta.
   - **Sullo schermo:** `CARTA.avvia(…, {segui: <inizio della frase dell'invito>, prima: 1, parla: <durata della frase>, max: 21})`. Compaiono «ma prima…» e la pillola rossa grande con il tocco, poi la pillola torna piccola in alto. Mentre la voce lo dice, la fascia tra 290 e 600 px resta libera: i titoli fatti con `et` spariscono da soli, le altre strisce no. Il personaggio può indicare la pillola o aspettare con il punto interrogativo; la scena della risposta parte dopo.
   - L'esame controlla che la frase ci sia, che venga dopo una domanda e che la pillola parta con la voce.
8. **Prima schermata:** titolo grande di 2-5 parole, un disegno che si muove già al primo fotogramma, niente pagina ferma con il solo nome del quartiere.
9. **Varietà:** nello stesso turno i due reel non usano lo stesso modello, la stessa musica né gli stessi fondali; se un reel somiglia a uno già fatto (`ls ../reel | grep <rubrica>`), si cambia scena d'apertura.
10. **L'esame** (sezione 3), poi `consegna.py … si` (senza esame passato si rifiuta), `salva.py`, `turno.py fatto`. `pacco.sh` non serve: le pagine non esistono ancora e i reel aspettano nel ramo `nuovo-<pagina>`.
11. Il secondo reel, dal punto 1, se sono passati meno di 45 minuti dall'inizio del turno.

**Dal controllo del laboratorio (28/12, 16:20, primi quattro reel: tutti approvati, sono il livello da tenere).** Modelli da guardare: `ponte-di-nona-lunghezza-perche-sassi-toto-peppino`, `san-giovanni-vip-marcello-mastroianni`, `roma-centro-chi-era-porta-pia`, `borghesiana-finocchio-perche-valle-della-morte`. Da migliorare nei prossimi:
- **Nei primi 2-3 secondi succede qualcosa**, non solo il titolo sopra una scena quasi ferma: il vetro che si rompe dei sassi di Totò va bene; il biglietto della «Dolce vita» che si strappa al quinto secondo arriva tardi.
- **La striscia dei sottotitoli (y 1150-1250) non copre i volti:** i burattini si mettono più in alto o più in basso.
- Le strisce dei titoli lasciano almeno 60 px per lato: se toccano i bordi si accorcia la frase.
- La scena mostra la cosa mentre la voce la dice, non dopo che la telecamera è già partita.
- `salva.py` deve finire con due «ok» (macchina e materiali): se dice «NON SALVATO» si rifà.

## 2. Il turno della ricerca
Metodo, regole dei fatti, campi e punteggi: `../ricerca/METODO.md` (leggerlo tutto). Qui cambia solo il giro.

1. `python3 nuove.py ricerca` dà **due pagine** e che cosa manca a ognuna (di solito 2 Perché…?, 2 Quizzone, 1 Scritto qui) e le prenota.
2. Per ogni pagina, in quest'ordine:
   - **La mappa della pagina** (5 minuti): i quartieri della zona, che cosa vede ogni giorno chi ci abita, che cosa c'è di strano sotto, dietro o prima. Si parte da lì, non da un elenco di monumenti.
   - **Le fonti:** siti di quartiere e comitati, Sovrintendenza, Turismo Roma, Archivio Capitolino, giornali con cronaca locale, musei e università, editori e recensioni per i libri; Wikipedia solo con le API e la firma del progetto (`claude/wikimedia-accesso.md`).
   - **Più candidati di quanti ne servono** (almeno il doppio), poi si tengono i migliori. Domanda da farsi per ognuno: un abitante lo manderebbe a un amico con «ma lo sapevi?». Se no, fuori.
   - Quello che ha portato follower finora (`claude/analisi-reel-follower.md`): cose che si vedono ogni giorno, una stranezza che sta in una frase, qualcosa da discutere, memoria comune del quartiere. La fama da sola porta visualizzazioni, non follower.
3. **Verifica separata:** un agente nuovo riceve solo le schede **e la regola «Quali pagine aprire» di METODO.md** (le fonti si ritrovano con WebSearch, non si aprono dall'indirizzo scritto nel file), riapre le fonti e scrive `verifiche.jsonl`. Senza conferma la scheda non entra.
4. `python3 nuove.py unisci <pagina> <rubrica> nuove.jsonl verifiche.jsonl` (una rubrica alla volta): tiene solo schede confermate, con due fonti e almeno 7 punti, e fa il push. **Una rubrica appena finita si salva subito:** il turno dei reel la sta aspettando.
5. **Tetto: 90 chiamate web per turno**, agente compreso. Meglio 3 schede forti che 5 così così: se una pagina non dà uno Scritto qui serio, si lascia vuoto.

## 3. L'esame di ogni reel (non si salta)
1. `python3 tools/collaudo.py misura <n> <rubrica>`: durata, movimento, cambi, tratti fermi, volume, primi 3 secondi, prima frase, invito a metà, domanda finale, e riascolta il video finito. Ogni difetto si corregge.
2. **Guardare con Read** `out/<n>-inizio.jpg` (i primi 5 secondi) e `out/<n>-foglio.jpg`, e almeno 3 fotogrammi grandi dove c'è più testo. Scritte tagliate o coperte, burattini storti, vuoti, sovrapposizioni con i sottotitoli: si correggono.
3. **Il voto**, come chi lo vede per la prima volta e non l'ha fatto, da 1 a 5: `gancio` (mi fermo nei primi 3 secondi?), `chiarezza` (si capisce senza audio?), `disegno` (è bello e curato quanto i modelli?), `ritmo` (vivo ma non ansioso: qualcosa di nuovo ogni 5-6 secondi, ogni scritta ferma il tempo di leggerla, nessuno scossone continuo; di solito movimento tra 6 e 11, cambi tra 35 e 65%), `fatti` (ogni frase è nelle fonti?), `finale` (viene voglia di rispondere?). `collaudo.py voto <n> gancio=… … "nota"`. **Sotto 4 anche in una sola voce si rifà** la parte debole e si rimisura. Il voto è onesto: 5 solo se è meglio dei modelli.
4. Al massimo due rifacimenti; se non basta, `turno.py lascia <id> "<motivo>"` e si passa a un'altra storia. Un reel mediocre non si consegna.

## 4. Se qualcosa si blocca: avviso urgente
**Subito** `PushNotification` («URGENTE da vicino: …», una riga con che cosa serve) e `SendUserMessage` con due righe in più, quando: un repository non si raggiunge; non funzionano né Gemini né la voce di riserva; il render o l'ambiente non partono dopo due tentativi; due reel di fila non passano l'esame. Un avviso solo per problema: prima di mandarlo guardare `avvisi.txt` in questa cartella (una riga con data e ora per ogni avviso già mandato, con push) e non ripeterlo entro 3 ore. Mai aggirare un blocco. **La voce Gemini finita (429, 402 o tetto raggiunto) non è più un blocco**, anche se il messaggio del turno la nomina ancora: si usa ElevenLabs (Riccardo, 28/12, 14:40), con i passi di `../produzione/ISTRUZIONI.md`, sezione 3, «Voce di riserva», e si va avanti senza avvisi.

## 5. Fine
Dalle 17:00 del 29/12 `nuove.py prossima` risponde FINE: non si comincia niente, si finisce solo il reel in corso. Il riepilogo a Riccardo lo manda il laboratorio. Nessun messaggio per i singoli reel.
