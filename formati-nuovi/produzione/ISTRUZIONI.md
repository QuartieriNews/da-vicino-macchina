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
- **Invito a seguire**: la pillola «Segui» di `CARTA.avvia(..., {segui: secondo, max: 21})`, tra 8 e 20 secondi, dopo il primo colpo di scena. C'è in tutti i modelli: non toglierla.
- **Nomi** (`ricerca/pagine.json`, campo `a_voce`): «quartiere Prati», «quartiere Aurelio», «Nei quartieri lungo la Cassia» (mai «quartiere Cassia»), «Nei quartieri Eur e Torrino», «Ad Acilia», «A Roma Nord» (mai «quartiere»). Niente cronaca giudiziaria su Prati.
- Fatti solo con due fonti aperte; ogni anno controllato due volte; leggende dette come leggende; temi contesi con le due versioni; niente cronaca nera, malattie, processi, politici in carica.
- Mai dire o scrivere che il contenuto è fatto con l'IA. Mai immagini generate che sembrino foto vere. Mai disegnare personaggi di film o cartoni, marchi, copertine o opere protette: si disegnano le persone in burattino, e dei libri e dei film si dice il titolo. Mai «QN» in pubblico.
- Scritte importanti tra 288 e 1248 px di altezza. Una sola domanda alla fine, con «Scrivilo nei commenti».
- Se la storia è triste o dolorosa, tono sobrio e nessun effetto comico.

## 3. Testo e voce
1. `/home/claude/lab/voci/<n>.txt`: una frase per riga, 13-16 righe, 110-140 parole (Quizzone: come il `testo.txt` del modello). Prima riga = il gancio con il nome della pagina; ultima = la domanda. Frasi corte, italiano parlato, numeri in cifre come nei modelli. `<n>.stile` = `produzione/stili/racconto.stile` (o quello del quiz).
2. Rileggere il testo contro le fonti, parola per parola, **prima** di registrare.
3. **Se la voce c'è già** nel magazzino (righe «pronta»): `voce_da_mp3.py` o `voce.sh`, nessuna spesa.
4. Altrimenti: `python3 tools/tts.py <n> <voce>` (Umbriel e Vindemiatrix alternate; una sola lettura per reel, mai due voci) e subito `python3 …/produzione/turno.py voce <id> <token>`. **Tetto: 40 richieste al giorno per tutti i turni** (`scegli` dice a che punto siamo): se è finito si fanno solo storie con la voce pronta, altrimenti si chiude. Con un 429 del giorno: `lascia` con «limite voci» e fine. Una rilettura solo se una parola è davvero sbagliata.
5. `align.py <n>` → `stacca.py <n>` → `cut.py <n> 1.05 0.30` → `verifica_voce.py <n>` («FINE TAGLIATA» si corregge) → `ascolta_bene.py <n>`: nomi, anni e cifre devono essere interi e giusti.

## 4. Scena, montaggio, controlli
1. Aprire la scena del modello e scrivere la propria in `/home/claude/lab/nuovi/<n>.js`: parole con `CARTA.ancora`, pezzi già pronti in `kit/attrezzi.js` (AT) e `kit/pezzi.js` (PZ). Le regole di stile sono nel documento di progetto `claude/laboratorio-formati-nuovi.md`, sezione 9.1 (telecamera viva, tre piani, un cambio ogni 6-10 secondi, niente occhi sulle cose, il «sotto» che dice qualcosa della storia).
2. Musica dal magazzino (`musica/catalogo-*.csv`), adatta al tono e diversa dagli ultimi due reel della pagina. Immagini d'archivio: prima il magazzino; se servono da Commons, solo API ufficiali con la firma del progetto (`claude/wikimedia-accesso.md`), una richiesta al secondo.
3. `python3 tools/nuovo.py <n> <n> "<PAGINA>" <username> "<TITOLO>" <musica> <montaggio>`; `scatti.mjs` a 12-16 tempi e **guardare i fotogrammi con Read**; correggere scritte tagliate, sovrapposte o vuoti; `eventi.mjs <n>` per i suoni; di nuovo `nuovo.py` o `mix.py`.
   - **Immagini d'archivio** (`assets/img/`, prese in `prepara(I)`): le proporzioni si leggono con `naturalWidth` e `naturalHeight`, mai con `width` e `height`: la pagina le mostra a 2x2 pixel e il disegno esce deformato (28/12, Colosseo quadrato: rifatto).
   - **Voci già pronte** (`voci/<n>.json`): prima di montare controllare che ogni parola cominci dopo quella prima; se no i sottotitoli escono con le parole invertite (28/12: corretti `et-marconi` e `et-oreste`).
   - Il render si lancia da solo in una chiamata: `render.sh` fino a 5 minuti, poi `finisci.sh` e `foglio.sh` in quella dopo; `coda.sh` intero può passare i 10 minuti e viene interrotto.
4. `bash tools/coda.sh <n> <secondo copertina>` (in primo piano, fino a 10 minuti), poi guardare `out/<n>-foglio.jpg` con Read. Durata 40-65 secondi, voce davanti alla musica.
5. **Rivedere come chi non l'ha fatto:** i primi 5 secondi tengono? si capisce senza audio? i fatti sono quelli delle fonti? c'è qualcosa di brutto o confuso? Un difetto grave si corregge, al massimo due volte; poi `lascia` con il motivo e niente consegna.

## 5. Consegna e pacco
1. Didascalia come nei modelli: la domanda o il gancio, la storia in 4-6 frasi, la domanda finale, «Scrivilo nei commenti.», «Fonti: …», eventuali crediti, «Disegni: Quartieri News.», hashtag. Per il Quizzone anche il raddoppio e la sua risposta in fondo.
2. `python3 tools/consegna.py <n> <quartiere> <id> didascalia.txt <variante> si`, poi `python3 tools/salva.py <n> <quartiere>-<rubrica>-<slug> "<Rubrica>" "<Quartiere · titolo>" "voce <nome>, una lettura"` e copiare in quella cartella `testo.txt` con le fonti, poi `turno.py fatto <id>`.
3. **Nel pacco:** `bash /home/claude/da-vicino-macchina/formati-nuovi/produzione/pacco.sh`. Dà a ogni reel il primo giorno vuoto della sua pagina e, dove c'è margine, le doppie uscite (regola in `tools/calendario_pagine.py`: 4 giorni doppi a settimana, **mai più di 3 reel della stessa rubrica nella stessa settimana**). **Mai `raccogli.py`** nei turni, mai toccare a mano `uscite.json`, mai `--force`. Le pagine senza Facebook e Instagram aspettano da sole. Anche una pagina `sospesa` in `pagine.json` aspetta (Aurelio dal 28/12, in revisione da Instagram): i reel si producono lo stesso, nel pacco entrano quando Riccardo dà l'ok. **Eur Torrino** (`creata` il 28/12) si produce come le pagine che escono: voce «Nei quartieri Eur e Torrino», etichetta «EUR TORRINO», utente @eurtorrinodavicino.
4. Mai aprire browser, Facebook o Instagram: su Meta programma il suo turno.
5. Spesa: basta `turno.py voce` (la conta nel repository). **Non aprire `claude/spese-strumenti.md`: è lunghissimo.** Il turno delle 20 scrive il totale dei giorni finiti in `claude/spese-turni.md` con le righe di `turno.py spese` (anche se il messaggio del turno nomina ancora l'altro documento, vale questo).

## 6. Messaggi a Riccardo
Nessun messaggio per ogni reel: li vede nella pagina «Calendario da vicino». `SendUserMessage` solo se: un repository non si raggiunge; la voce risponde «credito finito» (402); tre storie di fila lasciate; oppure se il turno parte **tra le 20:00 e le 20:59 di Roma**: riepilogo del giorno in 6 righe (`turno.py oggi`): quanti reel, per quali pagine e rubriche, quali lasciati e perché, voci usate e spesa. Italiano semplice.
