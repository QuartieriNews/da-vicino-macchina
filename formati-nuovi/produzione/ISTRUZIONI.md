# Turno di produzione dei reel «da vicino» (dal 27/12/2026)

Richiesta di Riccardo (27/12, 9:42): reel nuovi di continuo, finché ci sono contenuti, partendo **dai buchi** (pagine e rubriche che ne hanno meno), nel modo migliore di oggi, pensati per i social: un fatto forte nei primi 3-5 secondi e l'invito a seguire la pagina dentro il reel. **Un turno all'ora, due reel per turno**, uno dopo l'altro (le attività programmate non possono girare più spesso di una volta all'ora). Meglio uno buono che due così così. Nessuno guarda: non si fanno domande, si decide.

## 0. Ambiente (circa 2 minuti)
1. `add_repo` con accesso push: `QuartieriNews/da-vicino-macchina` e `QuartieriNews/da-vicino-materiali`. Se uno dei due non si raggiunge: messaggio a Riccardo in una riga e fine.
2. `git clone -q --filter=blob:none https://github.com/QuartieriNews/da-vicino-macchina /home/claude/da-vicino-macchina` e `git clone -q --filter=blob:none --sparse https://github.com/QuartieriNews/da-vicino-materiali /home/claude/da-vicino-materiali`. Se le cartelle ci sono già: `git fetch && git reset --hard origin/main`. Mettere `user.name` «Turno produzione» e `user.email` «noreply@anthropic.com» in tutti e due.
3. `git -C /home/claude/da-vicino-materiali sparse-checkout set --no-cone '/*/catalogo-*.csv' '/riferimenti/*foglio*' '/musica/*'`, poi `bash /home/claude/da-vicino-macchina/formati-nuovi/ambiente.sh` e si lavora in `/home/claude/lab`.
4. La chiave di Gemini sta nelle istruzioni del progetto: va **solo** nel file `~/.config/davicino/gemini.key` (permessi 600), mai in un repository, in un documento o in un messaggio. I due repository vanno trattati come pubblici.

## 1. Scegliere: prima i buchi
`cd /home/claude/da-vicino-macchina/formati-nuovi/produzione && python3 turno.py scegli giri.json giri2.json` (i documenti delle collezioni `giri` e `giri2` della pagina «Soggetti da vicino», slug `105b9162-a76b-48a6-804d-ef11be241232`, presi con `db_query` e `as_file: true`; senza, funziona lo stesso ma non vede le schede della ricerca).
- Si prende la **prima riga** dell'elenco. Se dice «riga N», la storia è in `storie.csv`: `serve` dice che cosa manca. Se dice «N schede», si legge il file della pagina «Soggetti da vicino» con `read_file` e poi `python3 turno.py scheda <file> <quartiere> <rubrica>` mostra le prime tre non ancora usate: si sceglie la più forte nei primi 5 secondi.
- **Prima di prenotare, la zona** (Riccardo, 28/12: «la produzione di tutto Da vicino segue queste regole»): `python3 ../ricerca/ricerca.py dove "<quartiere della storia>"`. Si produce solo se il quartiere è nella zona della pagina. Vale anche per le schede della ricerca, che sono state scelte con le zone vecchie: per esempio Talenti, Fidene e Serpentara non sono più di Montesacro, Rebibbia e San Basilio di Pietralata, Pigneto e Torpignattara di Centocelle, Casal Palocco e Infernetto di Ostia, Montagnola e Tor Marancia di Garbatella, Magliana e Corviale di Marconi, Casalotti e Montespaccato di Aurelio, Balduina e Ottavia di Primavalle, Borghesiana e Ponte di Nona di Torre Angela, piazza Bologna di Trieste-Salario, il Flaminio di Roma Nord, Spinaceto e il Laurentino di Eur Torrino, Quarto Miglio e Romanina di Cinecittà.
  - `turno.py scheda` mette in fondo le schede che sembrano di un'altra zona e lo scrive («FORSE FUORI ZONA»): è un aiuto, il controllo con `dove` si fa sempre.
  - La storia è di un'altra pagina che si produce: si fa per quella pagina, con la sua formula.
  - La storia è di una pagina ancora da creare (`campagna: "nuove"` in `pagine.json`) o di una zona senza pagina: non si fa qui (le pagine nuove hanno il loro turno, `nuove/PIANO.md`), si passa a quella dopo. Se era una riga di `storie.csv`, il suo `stato` diventa `altra pagina: <id della pagina, o nome della zona>`, così `scegli` non la propone più.
  - I reel già consegnati o programmati e i rifacimenti chiesti da Riccardo (Eur Torrino, 28/12) restano dove sono.
- Una storia «da correggere» si corregge davvero (due fonti aperte). Se in 10 minuti non si risolve: `lascia` con il motivo e si passa alla riga dopo.
- **Si prenota prima di lavorare:** `python3 turno.py prenota <quartiere> <rubrica> <id> "<titolo>" [N]`. Id: `chi-era-<q>-<slug>`, `vip-<q>-<slug>`, `perche-<q>-<slug>`, `quiz-quizzone-<q>-<slug>`, `scritto-qui-<q>-<slug>` (quello vecchio, se in lista c'è `id`). Se risponde «GIA' PRESA» si sceglie un'altra.
- **Il weekend e le partite:** se `scegli` stampa «CON IL LORO GIORNO, entro 10 giorni» si fanno quelli per primi (fino a 4 nel turno, il kit è già pronto: `DATATI.md`, parte B). Quelli «più avanti» uno per turno, dopo il primo reel dell'elenco.
- Se non c'è niente da fare: si chiude senza messaggio.

## 2. Formati e regole fisse
| Rubrica | Formato, variante | Modello da copiare (`formati-nuovi/reel/`) | Montaggio |
|---|---|---|---|
| Chi era?, I VIP | Teatrino di carta, `nuovo-teatrino` | `acilia-chi-era-malafede`, `acilia-vip-enrico-brignano`, `roma-nord-chi-era-federico-caprilli` | `crea_carta` |
| Perché…? | **solo** Sotto, `nuovo-sotto` | `acilia-perche-ficana`, `roma-nord-perche-corso-francia` | `crea_viaggio` |
| Il Quizzone, Una è falsa | Lo strappo, `nuovo-strappo` | `acilia-quizzone-1`, `acilia-una-e-falsa-1` | `crea_quizzone` |
| Scritto qui | libro pop-up, `nuovo-popup` | `acilia-scritto-qui-nel-regno-di-acilia` | `crea_carta` + `C.nelLibro` (vedi il modello) |

- **Mai:** Dipinto qui, il marziano, la Bocca della Verità, «Zitti tutti!», La schedina. Una è falsa solo dalle righe «pronta».
- **Primi 5 secondi**, a voce e nella prima schermata: una domanda, un fatto strano, un nome noto o una sfida. Luogo, data e nome del quartiere da soli non bastano. Se la storia non si presta (pagine d'atmosfera di Scritto qui) si lascia com'è e lo si scrive.
- **Invito a seguire** (Riccardo, 28/12, 14:19: «a metà reel»): la pillola «Segui» di `CARTA.avvia(..., {segui: secondo, max: 21})`, tra il 40% e il 55% della durata, dopo un colpo di scena; nel Quizzone resta dov'è nel modello. C'è in tutti i modelli: non toglierla.
- **Nomi a voce** (Riccardo, 28/12; tutte le formule in `NOMI-E-ZONE.md`, dati in `ricerca/pagine.json`). Valgono per la voce e per la prima scritta di tutte le rubriche:
  - storia di tutta la zona o del quartiere che dà il nome: si apre con la formula `a_voce` («Nel quartiere Prati…», «Nei quartieri Eur e Torrino…», «Nei quartieri lungo la Cassia…»); dopo bastano le forme brevi `dopo`;
  - **storia in un quartiere preciso della zona: si nomina quello e si dice che è vicino al quartiere della pagina** (`vicino`): «A Don Bosco, vicino a Cinecittà…». Nelle pagine con due nomi si cita il più vicino dei due. Se la frase diventa troppo lunga basta il quartiere: «A Don Bosco…»;
  - Cassia e Roma Nord non sono quartieri: «A La Storta, lungo la Cassia», «A Labaro, a Roma Nord»; mai «quartiere Cassia», mai «quartiere Roma Nord»; mai «a Trieste», che è la città.
  - Il gancio dei primi 5 secondi resta: il nome sta dentro la frase, non al suo posto. Un testo già pronto con la formula vecchia si corregge prima di registrare; una voce già registrata si tiene.
- **Etichetta a schermo:** il nome della pagina in `pagine.json`. Per Primavalle ora è «PRIMAVALLE TORREVECCHIA»; l'utente resta @primavalledavicino finché Riccardo non ne sceglie un altro.
- Niente cronaca giudiziaria su Prati.
- Fatti solo con due fonti aperte; ogni anno controllato due volte; leggende dette come leggende; temi contesi con le due versioni; niente cronaca nera, malattie, processi, politici in carica.
- Mai dire o scrivere che il contenuto è fatto con l'IA. Mai immagini generate che sembrino foto vere. Mai disegnare personaggi di film o cartoni, marchi, copertine o opere protette: si disegnano le persone in burattino, e dei libri e dei film si dice il titolo. Mai «QN» in pubblico.
- Scritte importanti tra 288 e 1248 px di altezza. Una sola domanda alla fine, con «Scrivilo nei commenti».
- Se la storia è triste o dolorosa, tono sobrio e nessun effetto comico.

## 3. Testo e voce
1. `/home/claude/lab/voci/<n>.txt`: una frase per riga, 13-16 righe, 110-140 parole (Quizzone: come il `testo.txt` del modello). Prima riga = il gancio con il nome del posto, come dice la regola dei nomi a voce (sezione 2); ultima = la domanda. Frasi corte, italiano parlato, numeri in cifre come nei modelli. `<n>.stile` = `produzione/stili/racconto.stile` (o quello del quiz).
2. Rileggere il testo contro le fonti, parola per parola, **prima** di registrare.
3. **Se la voce c'è già** nel magazzino (righe «pronta»): `voce_da_mp3.py` o `voce.sh`, nessuna spesa.
4. Altrimenti: `python3 tools/tts.py <n> <voce>` (Umbriel e Vindemiatrix alternate; una sola lettura per reel, mai due voci) e subito `python3 …/produzione/turno.py voce <id> <token>`. **Tetto: 40 richieste al giorno per tutti i turni** (`scegli` dice a che punto siamo): se è finito si fanno le storie con la voce pronta o si usa la voce di riserva (qui sotto). Con un 429 del giorno si passa alla voce di riserva (qui sotto). Una rilettura solo se una parola è davvero sbagliata.
   - **Voce di riserva, ElevenLabs** (Riccardo, 28/12, 14:40): si usa **solo** quando Gemini si blocca (429 del giorno, 402) o il tetto del turno è finito. Provata il 28/12, passa tutta la catena. Crediti già compresi nel piano (circa 330 a reel): nessuna spesa in più.
     1. ToolSearch `select:mcp__ElevenLabs__creative_generate_speech,mcp__ElevenLabs__creative_get_flow_run_status`.
     2. `creative_generate_speech` con `model_id` `eleven_v4`, `generations_count` 1, `voice_id` `Ky4JjWnQ6TMuZOTx9GPQ` (Ste, uomo) o `mT0eqrjKfAPl6gQBlfBa` (Chiara, donna), alternate; `prompt` = il testo di `voci/<n>.txt` su una riga sola, parola per parola, con al massimo 3-4 indicazioni di tono in inglese tra parentesi quadre (`[curious]`, `[warmly]`, `[surprised]`, `[short pause]`): **mai nel file .txt**, solo nel prompt. Una sola generazione: ripetere la chiamata consuma altri crediti.
     3. Dopo una decina di secondi `creative_get_flow_run_status` (flow_id e session_ids): l'indirizzo è `media[0].url`. Poi `python3 tools/voce_eleven.py <n> "<indirizzo>"`, che scrive `voci/<n>.wav`, e `turno.py voce <id> <crediti> eleven`.
     4. Il resto è uguale. Una voce sola per reel, dall'inizio alla fine: mai metà Gemini e metà ElevenLabs. In `salva.py` la nota dice «voce Ste (ElevenLabs), una lettura».
5. `align.py <n>` → `stacca.py <n>` → `cut.py <n> 1.05 0.30` → `verifica_voce.py <n>` («FINE TAGLIATA» si corregge) → `ascolta_bene.py <n>`: nomi, anni e cifre devono essere interi e giusti.

## 4. Scena, montaggio, controlli
1. Aprire la scena del modello e scrivere la propria in `/home/claude/lab/nuovi/<n>.js`: parole con `CARTA.ancora`, pezzi già pronti in `kit/attrezzi.js` (AT) e `kit/pezzi.js` (PZ). Le regole di stile sono nel documento di progetto `claude/laboratorio-formati-nuovi.md`, sezione 9.1 (telecamera viva, tre piani, un cambio ogni 6-10 secondi, niente occhi sulle cose, il «sotto» che dice qualcosa della storia).
2. Musica dal magazzino (`musica/catalogo-*.csv`), adatta al tono e diversa dagli ultimi due reel della pagina. Immagini d'archivio: prima il magazzino; se servono da Commons, solo API ufficiali con la firma del progetto (`claude/wikimedia-accesso.md`), una richiesta al secondo.
3. `python3 tools/nuovo.py <n> <n> "<PAGINA>" <username> "<TITOLO>" <musica> <montaggio>`; `scatti.mjs` a 12-16 tempi e **guardare i fotogrammi con Read**; correggere scritte tagliate, sovrapposte o vuoti; `eventi.mjs <n>` per i suoni; di nuovo `nuovo.py` o `mix.py`.
   - **Immagini d'archivio** (`assets/img/`, prese in `prepara(I)`): le proporzioni si leggono con `naturalWidth` e `naturalHeight`, mai con `width` e `height`: la pagina le mostra a 2x2 pixel e il disegno esce deformato (28/12, Colosseo quadrato: rifatto).
   - **Voci già pronte** (`voci/<n>.json`): prima di montare controllare che ogni parola cominci dopo quella prima; se no i sottotitoli escono con le parole invertite (28/12: corretti `et-marconi` e `et-oreste`).
   - Il render si lancia da solo in una chiamata: `render.sh` fino a 5 minuti, poi `finisci.sh` e `foglio.sh` in quella dopo; `coda.sh` intero può passare i 10 minuti e viene interrotto.
4. `bash tools/coda.sh <n> <secondo copertina>` (in primo piano, fino a 10 minuti), poi guardare `out/<n>-foglio.jpg` con Read. Durata 35-55 secondi, voce davanti alla musica.
5. **L'esame** (dal 28/12, per ogni reel): `python3 tools/collaudo.py misura <n> <rubrica>`, correggere i difetti, guardare `out/<n>-inizio.jpg` e `out/<n>-foglio.jpg`, poi `collaudo.py voto <n> gancio=… chiarezza=… disegno=… ritmo=… fatti=… finale=… "nota"` (da 1 a 5, onesto): sotto 4 anche in una sola voce si rifà quella parte. **Rivedere come chi non l'ha fatto:** i primi 5 secondi tengono? si capisce senza audio? i fatti sono quelli delle fonti? c'è qualcosa di brutto o confuso? Un difetto grave si corregge, al massimo due volte; poi `lascia` con il motivo e niente consegna.

## 5. Consegna e pacco
1. Didascalia come nei modelli: la domanda o il gancio, la storia in 4-6 frasi, la domanda finale, «Scrivilo nei commenti.», «Fonti: …», eventuali crediti, «Disegni: Quartieri News.», hashtag. Per il Quizzone anche il raddoppio e la sua risposta in fondo.
2. `python3 tools/consegna.py <n> <quartiere> <id> didascalia.txt <variante> si`, poi `python3 tools/salva.py <n> <quartiere>-<rubrica>-<slug> "<Rubrica>" "<Quartiere · titolo>" "voce <nome>, una lettura"` e copiare in quella cartella `testo.txt` con le fonti, poi `turno.py fatto <id>`.
3. **Nel pacco:** `bash /home/claude/da-vicino-macchina/formati-nuovi/produzione/pacco.sh`. Dà a ogni reel il primo giorno vuoto della sua pagina e, dove c'è margine, le doppie uscite (regola in `tools/calendario_pagine.py`: 4 giorni doppi a settimana, **mai più di 3 reel della stessa rubrica nella stessa settimana**). **Mai `raccogli.py`** nei turni, mai toccare a mano `uscite.json`, mai `--force`. Le pagine senza Facebook e Instagram aspettano da sole. Anche una pagina `sospesa` in `pagine.json` aspetta (Aurelio dal 28/12, in revisione da Instagram): i reel si producono lo stesso, nel pacco entrano quando Riccardo dà l'ok. **Eur Torrino** (`creata` il 28/12) si produce come le pagine che escono: voce «Nei quartieri Eur e Torrino», etichetta «EUR TORRINO», utente @eurtorrinodavicino.
4. Mai aprire browser, Facebook o Instagram: su Meta programma il suo turno.
5. Spesa: basta `turno.py voce` (la conta nel repository). **Non aprire `claude/spese-strumenti.md`: è lunghissimo.** Il turno delle 20 scrive il totale dei giorni finiti in `claude/spese-turni.md` con le righe di `turno.py spese` (anche se il messaggio del turno nomina ancora l'altro documento, vale questo).

## 6. Messaggi a Riccardo
Nessun messaggio per ogni reel: li vede nella pagina «Calendario da vicino». `SendUserMessage` solo se: un repository non si raggiunge; la voce risponde «credito finito» (402) e non funziona neanche la voce di riserva; tre storie di fila lasciate; oppure se il turno parte **tra le 20:00 e le 20:59 di Roma**: riepilogo del giorno in 6 righe (`turno.py oggi`): quanti reel, per quali pagine e rubriche, quali lasciati e perché, voci usate e spesa. Italiano semplice.
