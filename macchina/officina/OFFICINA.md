# Officina «da vicino»: il lavoro che può girare ogni notte

Preparato il 17/12 dalla chat della macchina (istruzione della regia approvata da Riccardo il 17/12, punto 5). **Il turno non è creato**: lo propone la regia a Riccardo. Questo file dice che cosa deve fare una sessione nuova, da sola, con questo repository.

## Regole del giro (decise da Riccardo il 18/12)

- **Un reel per giro.** Ogni giro è una sessione nuova che produce un solo reel, dall'inizio alla fine, e poi si chiude. Niente lavoro in parallelo: nessun agente che produce un altro reel nello stesso momento. Così ogni reel parte pulito, con in testa solo la scheda della rubrica e quella del soggetto.
- **Più giri nella notte, a distanza.** Il turno notturno parte più volte, un'ora dopo l'altra (proposta: dall'1 alle 6). L'ora di distanza serve anche ai limiti di Wikimedia e delle voci di Gemini.
- **Il cancello.** Un giro finisce solo quando il suo reel ha passato il controllo dei fotogrammi e i due revisori ed è in coda per Riccardo, oppure è scartato con il motivo scritto. Il giro dopo legge quell'esito prima di cominciare.
- **Lo stop.** Se gli ultimi **3** reel dell'officina sono stati scartati di fila, il giro non produce: scrive il perché e si ferma, e a Riccardo arriva il messaggio con i motivi. Si riparte dopo che la regia ha capito e corretto la causa.
- **Gli esiti** stanno in `officina/esiti.json`, una lista, il più recente per ultimo: `{"quando", "id", "pagina", "giorno", "esito": "in coda" | "scartato" | "fermo", "voti", "motivo"}`. Il diario dei giri, con tempi ed errori, sta in `officina/DIARIO.md`.
- **Gli originali in attesa.** Il video 1080 di un reel in coda si salva nel ramo `uscite`, cartella `attesa/<id>.mp4`, con la sua riga in `attesa/indice.json`: serve a metterlo nel pacco dopo il sì di Riccardo, quando la sessione che l'ha fatto non c'è più.

La sezione 2 qui sotto descrive il lavoro di una notte intera: con queste regole lo si fa un reel per giro.

## 1. Preparare l'ambiente (una volta per sessione)

1. Clonare questo repository (ramo `main`) e il magazzino privato `QuartieriNews/da-vicino-materiali` (immagini, voci, musiche, effetti, con i cataloghi). Il pacco uscite è il ramo `uscite` di questo repository (clone sparso: vedi `claude/regia-da-vicino.md`, «Il pacco uscite»).
2. Segreti, **mai nel repository** (il repository è pubblico): la chiave Gemini in `~/.config/davicino/gemini.key`; la firma per Wikimedia in `~/.config/davicino/user-agent` (testo nelle istruzioni del progetto); le credenziali del bot Wikimedia in `~/.wikimedia.env`. Le prende dalle istruzioni del progetto la sessione che gira.
3. Programmi: `ffmpeg`, Python con `pillow numpy opencv-python faster-whisper`, Demucs (`pip install demucs`) solo per le correzioni della voce.
4. Cartelle che il codice si aspetta: `macchina/chi-era/` va in `/home/claude/davicino/` (sottocartelle `scripts`, `material`, `work`, `out`, `data/img`, `data/maps`, `music` dal magazzino); `macchina/` (registro, codice, innesto, coda) in `/home/claude/macchina/`; `macchina/pubblica/` in `/home/claude/pubblica/`.
5. I video originali dei reel già fatti non sono nel repository: sono negli zip della cartella Drive «Da vicino · post pronti» (id `1aBB9rDOmLYk2ITTKukF5qmIzFuW2onvx`). L'elenco degli zip e di che cosa c'è dentro è in `innesto/zip-drive.json` e `innesto/indice-zip.json`; `innesto/inventario.py` e `innesto/indice.py` li ricostruiscono dopo lo scarico.

## 2. Il giro di ogni notte

1. **Decisioni di Riccardo** dalla pagina-coda: `codice/decisioni_coda.py` (registro, poi «letto»). Gli approvati vanno nel pacco nella stessa sessione: `pubblica/pacco.py` (vedi la regia, sezione 5). Chi cambia un post già programmato aggiorna anche Business Suite e `programmazioni.json`.
2. **Buchi del Piano** (`coda/lancio.json`, pubblicato nella pagina-coda): caselle senza contenuto da oggi a 21 giorni, prima la data più vicina. Regole di `codice/piano3.py`: mai la stessa rubrica del giorno prima o dopo; stesso tema ad almeno 10 giorni.
3. **Prima i difetti piccoli** dei reel «da modificare» delle pagine online (nome del quartiere in apertura, volume, coda, date, scritte): `ritocchi/ritocco.py` rifà una frase della voce (Demucs sulla finestra, Gemini TTS, scritte PNG); `quizfix/apertura.py` rifà l'apertura dei quiz; `codice/correzioni.py` volume e coda. Poi revisori: `codice/rivedi16.py <id> …` (risultati in `lavoro/rivedi16.json`).
4. **Puntate nuove di Chi era?** dalla pagina «Soggetti da vicino» (slug `105b9162-a76b-48a6-804d-ef11be241232`, file `dati/<pagina>-chi-era.json`): solo `verifica: confermato` e `nel_quartiere`, in ordine di `rank`, saltando quelli già nel registro e i temi a meno di 10 giorni. **Zone secondarie (decise da Riccardo il 18/12: Borgo per Prati, «accettabile ma non deve cannibalizzare le uscite»; poi «la stessa regola per gli altri quartieri, ad esempio Acilia esce spesso su Ostia»):** ogni pagina ha un centro e delle zone secondarie (elenco e regola nella pagina «Soggetti da vicino», `codice/zone-pagine.json` e `codice/zone_pagine.py`: Borgo per Prati; Acilia, Casal Palocco, Infernetto, Castel Fusano e Ostia Antica per Ostia; Casetta Mattei, Colli Portuensi e Bravetta per Monteverde; Tor Marancia, Navigatori e Montagnola per la Garbatella; Pigneto, Torpignattara e Villa Certosa per Centocelle; Serpentara, Fidene e Porta di Roma per Montesacro). Le schede con `secondaria: true` si usano con la **quota della pagina** e mai due di fila. La quota la calcola `python3 strumenti/quote_zone.py --dati <cartella con i dati/<pagina>-chi-era.json della pagina «Soggetti da vicino»> --registro macchina/registro/registro.json` (anche in `stato/chi-era-quote.json`): di norma 1 su 4; se con 1 su 4 la pagina non ha storie per **almeno 7 mesi a 2 puntate a settimana**, sale a 1 su 3 o 1 su 2 (decisione di Riccardo del 18/12), e torna giù da sola quando la ricerca aggiunge storie del centro. Con quota 1 su N si prende una secondaria solo se nelle ultime N−1 puntate di Chi era? della pagina (uscite, nel pacco o in coda) non ce n'è nessuna. **Chi era? esce 2 volte a settimana per pagina** (dal 18/12: mercoledì e venerdì, vedi `stato/regole.json`, voce `chi_era`): l'officina ne prepara 2 a settimana per pagina. Altrimenti si va avanti con le schede del centro, anche se la secondaria ha un `rank` migliore. **La stessa misura vale per tutte le rubriche della pagina** (VIP, Dipinto qui, Scritto qui, quiz): nelle uscite di una pagina, al massimo una su quattro ambientata in una zona secondaria; chi riempie il Piano e il pacco lo controlla. Per ogni puntata:
   1. copione di 125-135 parole dalla scheda (solo i fatti della scheda; i dubbi della scheda restano fuori o si dicono come dubbi), con il nome della pagina nella prima frase («Nel quartiere Prati c'è…» per Prati, obbligatorio);
   2. `davicino/scripts/voice.py <slug> <voce>` (Umbriel o Vindemiatrix) e `align.py <slug>`; se la voce supera i 60 s, `fit_voice.py <slug> 51.8 57.5`;
   3. immagini: `codice/wm.py` (`search`), poi `davicino/scripts/getimg.py "File:…"` (crediti in `data/img/credits.json`); mappa: `streetmap.py <slug> "<via>" <colore>` (se la via manca in `data/zones.json`, aggiungere il centro a mano);
   4. scheda della puntata in `officina/specs/<slug>.json` (esempio: `prati_7.json`), con gli agganci delle scene scritti come frasi del copione («@Proprio lì»); `officina/chi_era_nuovo.py specs/<slug>.json` scrive il materiale;
   5. `davicino/scripts/reel.py render material/<slug>.json` (scene di almeno 2,5 s; se dice «scene in ordine sbagliato o troppo brevi», spostare un aggancio), controllo su un foglio di fotogrammi;
   6. `officina/registra_nuovo.py`: registro, file in `innesto/rifatti/<id>/`, didascalia; poi revisori e coda (`officina/in_coda.py`).
5. **I VIP del quartiere, Il Quizzone, Una è falsa:** il codice di produzione non è in questo ambiente (stava nelle chat delle rubriche: `claude/vip-del-quartiere-codice.md`, `claude/quiz-del-quartiere-codice-serie.md`, `claude/hyperframes-prova-*.md`). Va riportato qui prima che l'officina possa farli da sola.
6. **Materiali nel magazzino:** voci, immagini e mappe nuove in `da-vicino-materiali` con la riga di catalogo (fonte, autore, licenza). Mai nel repository pubblico `QuartieriNews/QN`.
7. **Spese:** ogni voce e ogni giro di revisori in `claude/spese-strumenti.md`, dentro il budget della macchina (30 € al mese, contatore in `lavoro/spesa.json`).
8. **A Riccardo:** un messaggio solo se ci sono contenuti nuovi in coda (quanti e per quali giorni) o un blocco.

## 3. Limiti conosciuti

- Commons risponde spesso 429 a chi non è collegato: `wm.py` entra con la password per bot e rispetta Retry-After; mai aggirare un blocco.
- La mappa usa l'API di OpenStreetMap (raggiungibile); Overpass a volte no.
- Gemini TTS: 100 richieste al giorno per modello; a volte rifiuta una frase fatta solo di un nome (aggiungere contesto).
- La pagina-coda ha un limite di 256 MiB: anteprime 540×960, tolte quelle dei contenuti già usciti.
