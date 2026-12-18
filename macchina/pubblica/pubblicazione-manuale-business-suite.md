# Pubblicazione manuale da Business Suite · da vicino

Avviato il 1° dicembre 2026. Prima settimana di uscite fatte a mano (decisione di Riccardo del 30/11: gli account partono «manuali», poi si automatizza). Claude programma i post dal PC di Riccardo sempre acceso, in Edge (Claude in Chrome), in Meta Business Suite del portfolio Quartieri News (business_id 1502604111970311).

**Quale browser (3/12):** in Claude in Chrome ci sono due browser. Quello con Business Suite è il deviceId `4cf01c58-3399-4bf8-aff8-f195a1d00fad` (il 3/12 si chiamava «Browser 2»). L'altro (`c944defe-…`, «Browser 1») ha un Facebook che chiede la «Advanced Protection» di Meta Verified e non entra in Business Suite: non usarlo. Si sceglie con `select_browser`.

## Registro delle programmazioni

| Giorno | Contenuto | Pagine | Ora | Stato |
|---|---|---|---|---|
| mar 1/12 | Caroselli Chi era? (Prati 3, Ostia 3, Monteverde 3, Garbatella 4, Centocelle 3, Montesacro 3) | FB + IG, tutte e 6 (Instagram di Centocelle aggiunto a parte alle 20:20) | 21:00 | programmati |
| mer 2/12 | Reel Dipinto qui (Prati Ponte Regina Margherita, Ostia Regina Pacis, Monteverde Acqua Paola, Garbatella Fontana della Carlotta, Centocelle Acquedotto Alessandrino, Montesacro Ponte Nomentano) | FB + IG, tutte e 6 (Centocelle: FB e IG programmati separatamente) | 18:30 | usciti (controllato Prati il 3/12) |
| gio 3/12 | Caroselli Il weekend 5-6/12 (Prati, Ostia, Monteverde, Garbatella, Centocelle) e Il Quizzone Montesacro 1 | FB + IG, tutte e 6 | pubblicati alle 23:14-23:19 | pubblicati in ritardo: nessuna chat li aveva programmati (Riccardo: «Non ho visto post oggi»); pubblicati subito su sua scelta |
| ven 4/12 | Reel: Chi era? Prati 5, VIP Ostia Matteo Miceli, Dipinto qui Monteverde Porta San Pancrazio, Dipinto qui Garbatella Piazza Sant'Eurosia, VIP Centocelle Tazio Secchiaroli, VIP Montesacro Giorgio Bassani | FB + IG, tutte e 6 | 18:30, 18:35, 18:40, 18:45, 18:50, 18:55 (5 minuti tra le pagine) | programmati il 3/12 sera |
| sab 5/12 | Caroselli Una è falsa (Prati 2, Ostia 2, Monteverde 3, Garbatella 1, Centocelle 2, Montesacro 3) | FB + IG, tutte e 6 | 18:30, 18:35, 18:40, 18:45, 18:50, 18:55 | programmati il 3/12 sera |
| dom 6/12 | Reel: Chi era? Prati 2, Scritto qui Ostia 05, Monteverde 05, Centocelle 01, Montesacro 04, Dipinto qui Garbatella San Paolo fuori le Mura | FB + IG, tutte e 6 | 18:30, 18:35, 18:40, 18:45, 18:50, 18:55 | programmati il 4/12 alle 13:15-13:45 dalla chat della macchina (Edge, deviceId 4cf01c58…); conferma «Reel scheduled» per tutti e 6 |

Tutti i contenuti fino al 6/12 erano già approvati da Riccardo nella coda (decisioni del 23, 27 e 30 novembre).

**Dal 7/12 non si programma più a mano da questa chat.** Dal 4/12 i post li programma il turno automatico «Programmazione Business Suite» (13:47 e 21:47), che li prende solo dal pacco uscite (ramo `uscite` di `QuartieriNews/da-vicino-macchina`, file `uscite.json`) e scrive cosa ha fatto in `programmazioni.json`. Il registro delle uscite dal 7/12 è quindi `programmazioni.json`; qui sotto restano la tecnica e la storia della prima settimana. Regole in `claude/regia-da-vicino.md`, sezione «Il pacco uscite».

## Pagine in Business Suite (asset_id)

Prati 1537526532766844 · Ostia 1513398131854110 · Monteverde 1566182336569266 · Garbatella 1455531090982668 · Centocelle 2416500298392574 · Montesacro 186985518337675. Composer post: `business.facebook.com/latest/composer/?asset_id=…&business_id=1502604111970311`; reel: `…/latest/reels_composer/?asset_id=…`.

**Centocelle:** Instagram collegato anche in Business Suite dal 1/12 sera. Se ricompare il riquadro «Confirm your connection», va chiuso con la X prima di scrivere.

## Come si fa (tecnica che funziona, rivista il 3/12)

- **Mai cliccare «Add photo/video» o «Add video» senza preparare la pagina:** apre la finestra di Windows, che Claude non può usare. Prima si esegue uno script che sostituisce `HTMLInputElement.prototype.click`: per i campo file salva l'elemento (`window.__qnInputs.push(this)`) e non apre la finestra.
- **Caroselli (post):** dopo il clic su «Add photo/video», l'elemento intercettato va **aggiunto al documento** (visibile, con un `aria-label`), poi si trova con `find` e si caricano le schede con `file_upload` direttamente su di lui (fino a 3,8 MB per chiamata: un carosello sta in una chiamata). Impostare i file con `DataTransfer` più `change` non funziona nel composer dei post.
- **Reel:** limite di 3,8 MB per caricamento. Il file si divide in pezzi da 3,5 MB (`split -b 3500000 -d -a 2`); un campo file nostro (`qn-chunk`, aggiunto al documento) riceve i pezzi uno alla volta con `file_upload` e li mette in un array. Poi clic su «Add video»; l'elemento intercettato **va lasciato fuori dal documento** (se lo si sposta, non funziona) e gli si passa `new File([...pezzi], nome, {type:'video/mp4'})` con `DataTransfer`, poi gli eventi `input` e `change`. Business Suite riceve il video intero.
- **Didascalie senza scriverle nella chiamata:** il file `caps.json` (id → didascalia) si carica nello stesso campo `qn-chunk` e si legge in pagina; poi si incolla con `ClipboardEvent('paste')` e `DataTransfer` di tipo `text/plain`, dopo aver cliccato nel campo testo. Il suggerimento degli hashtag si chiude cliccando sul titolo «Text».
- **Programmare un reel:** Next, Next (se il video sta ancora caricando, Next non risponde: aspettare), poi «Schedule» in «Scheduling options» (`find` e `scroll_to`, il ref cambia). Data predefinita: il giorno dopo. Per un altro giorno (4/12, finestra 1358×596): clic sul campo data Facebook (212,302), il calendario si apre sotto (domenica 6 dicembre a 128,436); clic sul campo data Instagram (212,378), il calendario si apre sopra (6 dicembre a 128,240). Controllo: `input[placeholder="dd/mm/yyyy"]` deve dire «6 December 2026». Ora: le caselle ore e minuti sono spinbutton; funziona solo il clic con il mouse sulle cifre e poi digitare (prima «18», poi un clic sui minuti e «30»); il focus da JavaScript non basta. Controllo: leggere `[role=spinbutton]` (`aria-valuenow`). Poi «Schedule» in basso e «Done».
- **Pubblicare subito un post:** «Publish», poi «Maybe later» sulla proposta di sponsorizzare (mai «Boost» né «Create ad»).
- Uscire da un composer con il video caricato apre «Leave site?»: navigare con `force: true` solo dopo aver programmato.
- Il fetch da altri siti dentro Business Suite è bloccato (CSP): i file passano dal caricamento del browser.

## Materiali

- **Caroselli:** gli originali 1080×1350 nell'ambiente della macchina (`caroselli/out/il-weekend-2026-12-03/<account>/`, `caroselli/out/quiz/<id>/`, `caroselli/out/racconti/<id>/`); didascalie da `coda/coda.json`.
- **Reel:** originali 1080×1920 (Chi era? rifatti in `innesto/rifatti/`, gli altri in `innesto/estratti/`), volume a −14 LUFS. Per stare in pochi pezzi: ricodifica H.264 CRF 24 (circa 12-14 MB per 45-65 s); i VIP solo con l'audio corretto (il video era già leggero). Preparazione: `/home/claude/pubblica/prepara.py`.
- **Didascalie dei reel:** Chi era? da `coda/coda.json`; VIP da `storie/vip/tutti.json`; Scritto qui da `storie/scritto/galleria.html`; Dipinto qui dalla pagina «Dipinto qui · 90 reel». Tolte le righe sull'IA («Voce sintetica, musica e montaggio realizzati con l'IA…», «Voce e musica realizzate con l'IA.», «Video e musica realizzati con l'IA.») e gli hashtag doppi; resta «Il quadro è una rielaborazione digitale alla sua maniera, non un'opera sua».

## Decisioni di Riccardo (1/12)

- **Etichetta IA:** non si usa, tranne quando ci sono avatar IA o deepfake. Tolta dalle didascalie dei reel la riga «Video e musica realizzati con l'IA»; resta «Il quadro è una rielaborazione digitale alla sua maniera, non un'opera sua».
- Il lancio dei caroselli del 1/12 è stato spostato alle 21.

## Lezione del 3/12

Nessuna chat programmava i post giorno per giorno: il 3/12 non è uscito niente fino alle 23. Da qui in poi si programmano più giorni in una volta (il 3/12 sera: venerdì, sabato e domenica).
