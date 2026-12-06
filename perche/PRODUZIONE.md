# Produzione «Perché…?» · 3 puntate per quartiere

Richiesta di Riccardo (5/12/2026, 22:19, poi 22:37): una puntata **finita** all'ora, a rotazione sui 6 quartieri, finché ognuno ne ha 3 (17 puntate, Centocelle n.1 già fatta). Voci Gemini **Umbriel** e **Vindemiatrix** alternate. Non cambiare modello; se mancano strumenti o la qualità cala, fermarsi e scrivere a Riccardo.

Ogni giro: programmare subito il giro dopo (send_later, 60 min) → storia (regola del taglio + controllo doppioni con `project_search`) → `testo.txt` con fonti verificate in `puntata.json` → `voce.py` (target 65–72 s di voce) → `allinea.py` → ancore, scene, effetti → `scene.js` → `costruisci.py` → lint → snapshot guardati → render → misura audio → voce nel magazzino (`voci/perche-<quartiere>-NN.mp3` + catalogo) → codice in `da-vicino-macchina/perche` → riga in `claude/spese-strumenti.md` → video a Riccardo → aggiornare questo file e `claude/rubrica-perche-formato.md`.

Chiave Gemini: solo come variabile d'ambiente `GEMINI_API_KEY` nel comando (dalle istruzioni del progetto), mai in un file.

## Decisioni di Riccardo (5/12, 23:21–23:25) · valgono sopra tutto il resto

- **Una puntata finita all'ora, a rotazione**, fino a 3 per quartiere (circa 18 ore). Niente giri di sole schede: il messaggio «GIRO 2 di 3 delle storie» delle 00:08 è superato, va solo ignorato (non è stato possibile cancellarlo).
- **Voci Gemini alternate uomo/donna**: Umbriel (uomo) e Vindemiatrix (donna), come nella rotazione qui sotto.
- **Qualità prima della quantità**: una storia sola per ora, verificata bene. Se un dettaglio non si verifica, si toglie dal copione, senza inventare e senza cambiare metodo.
- **Ricerche online approvate**: qualsiasi visita a siti web per le ricerche. Per Wikimedia valgono comunque le regole del progetto (API e firma).
- **Copioni**: Riccardo è offline fino alle 7:30 circa del 6/12. Si va fino al video **senza aspettare la sua approvazione**: i copioni li guarda insieme ai video.
- **Garbatella**: si fa la storia del bombardamento del 7 marzo 1944, con **tono sobrio**: musica lenta, nessun suono di esplosioni, niente scene cruente.
- **Consegna: in chat e anche verso la coda di revisione.** I file non possono andare su Drive dal connettore (limite 3 MB), quindi per ogni puntata si prepara anche la cartella-post secondo `claude/post-pronti-compito.md`: `<quartiere>--perche-<seguito>-<slug>--reel/` con `reel.mp4` (1080×1920, faststart), `copertina.jpg` (1080×1920, titolo dentro la zona 4:5) e `didascalia.txt`, e una riga in `/home/claude/consegna/perche-post/elenco-perche.csv`. Le cartelle-post vanno in `/home/claude/consegna/perche-post/`. All'ultimo giro prima del ritorno di Riccardo si fa uno zip (sotto i 380 MB, con `zip -0` per gli mp4) e glielo si manda. Lui lo carica in una cartella «Perché…?» dentro «Da vicino · post pronti» (cartella da creare: non esiste ancora) e dalla regia lo passa alla macchina. Le puntate non vanno né nel pacco uscite né in calendario.
- **Da sistemare al primo giro**: in `claude/spese-strumenti.md` manca la riga della voce di Montesacro 1 (circa 92 s scartati più 70 s usati, gemini-3.1-flash-tts-preview: circa 4.000 token audio, circa 0,08 $). Va aggiunta insieme a quella della puntata del giro.

**Schede pronte (5/12, 23:30)** nel documento di progetto `claude/rubrica-perche-storie.md`, con copia in `storie/rubrica-perche-storie.md`: domanda, angolo, fatti con le fonti, doppioni, cose da verificare, copione e scene per Ostia (lungomuro), Monteverde (Porta Portese), Prati (Cupolone), Garbatella (11:25) e Centocelle 2 (ville sepolte). Ogni puntata parte dalla sua scheda: prima si chiudono le voci «Da verificare», poi si fanno la voce e il resto. Le storie successive si scelgono a ogni giro con la regola del taglio, e la loro scheda si aggiunge al documento.

## Rotazione

| # | Puntata | Voce | Stato | Storia |
|---|---|---|---|---|
| 1 | Montesacro 1 | Umbriel | ✅ consegnata 5/12 ~23:10 | PERCHÉ adesso? I platani di Prati Fiscali: cancro colorato, radici che si saldano, abbattuti anche i vicini, Vallis Clausa. 70,2 s, −16,5 LUFS |
| 2 | Ostia 1 | Vindemiatrix | ✅ consegnata 6/12 ~00:40 | PERCHÉ adesso? Le cabine smontate e il lungomuro: cabine stagionali, lettera del 20/10, controlli del 20/11 (2 stabilimenti segnalati alla Procura), recinzioni sotto 1,10 m. 74,8 s, −15,8 LUFS, picco −2,3 dBTP. Cartella-post fatta |
| 3 | Monteverde 1 | Umbriel | ✅ consegnata 6/12 ~01:40 | PERCHÉ qui? Porta Portese: nato nel 1945 dal mercato nero di Campo de' Fiori; gli hobbisti senza autorizzazione; albo 2026 (160 banchi 3×3, max 36 domeniche, precedenza all'anzianità), graduatoria di novembre: 144 ammessi. 76,8 s, −16,0 LUFS (alzato di 1,2 dB dopo il render), picco −1,2 dBTP. Cartella-post fatta |
| 4 | Garbatella 1 | Vindemiatrix | ✅ consegnata 6/12 ~02:40 | PERCHÉ alle 11:25? L'orologio dell'Albergo Rosso: 7 marzo 1944, scalo dell'Ostiense, seconda ondata poco dopo le 11, colpiti l'Albergo Bianco e la maternità (circa 50 morti secondo il parroco), lancette ferme per 56 anni (Cara Garbatella 2004), riacceso nel 2020, targa in piazza Biffi. Tono sobrio: musica `vip-violoncello-sobrio-01` (riuso, velocità 0,944), effetti ridotti, nessuna esplosione. 75,6 s, −15,7 LUFS, picco −2,2. Cartella-post fatta |
| 5 | Centocelle 2 | Umbriel | ✅ consegnata 6/12 ~03:55 | PERCHÉ sottoterra? Le ville romane del parco: tre ville, 1923 abbattuto quello che affiorava per la pista, foto degli operai che riempiono di macerie la vasca della Villa della Piscina (ENEA), vincolo 1992, scavi fine anni '90, circa 2 milioni per la musealizzazione «finiti altrove» nel 2025 secondo il comitato, lettera al sindaco del 30/11. Tolti: la risoluzione dell'11/6 (fonte solo audio, non verificata) e il terreno militare (nessuna fonte aperta). 76,9 s, −15,9 LUFS, picco −2,3. Cartella-post fatta |
| 6 | Prati 1 | Vindemiatrix | da fare | |
| 7 | Montesacro 2 | Umbriel | da fare | |
| 8 | Ostia 2 | Vindemiatrix | da fare | |
| 9 | Monteverde 2 | Umbriel | da fare | |
| 10 | Garbatella 2 | Vindemiatrix | da fare | |
| 11 | Centocelle 3 | Umbriel | da fare | |
| 12 | Prati 2 | Vindemiatrix | da fare | |
| 13 | Montesacro 3 | Umbriel | da fare | |
| 14 | Ostia 3 | Vindemiatrix | da fare | |
| 15 | Monteverde 3 | Umbriel | da fare | |
| 16 | Garbatella 3 | Vindemiatrix | da fare | |
| 17 | Prati 3 | Umbriel | da fare | |

## Piste per le storie (da verificare a ogni giro)

Già usate in altre rubriche, quindi **escluse** salvo angolo davvero nuovo: secessione della plebe e Neanderthal di Saccopastore (Chi era?, quiz), Albergo Rosso (Dipinto qui, Una è falsa), Villa Pamphilj tagliata dalla via Olimpica (Quizzone), Palazzaccio (Dipinto qui), difesa del Vascello 1849 (Chi era? via Daverio).

- **Ostia:** il lungomuro e il piano degli arenili (adesso); il caso Pasolini riaperto a novembre 2026 (adesso, delicato); la bonifica con i braccianti ravennati (qui).
- **Monteverde:** il Vascello comprato in rovina da Giacomo Medici nel 1877, oggi sede del Grande Oriente (qui); il mercato di via Niccolini che trasloca (adesso).
- **Garbatella:** chi abitava negli «alberghi» (verificare le fonti in disaccordo); ex Mercati Generali fermi (adesso); i bagni pubblici di Sabbatini.
- **Centocelle:** le ville romane che restano sepolte (adesso); il Forte Prenestino; i parcheggi di scambio della tranvia Togliatti.
- **Prati:** «dalle strade non si vede il Cupolone» (leggenda o verità); nato da una speculazione e dalle piene del Tevere; il capolinea provvisorio del tram 19.
- **Montesacro 2-3:** borgata del Tufello (1939-40); amianto misurato dopo la tromba d'aria; ex Detroit al Tufello.

## Note tecniche

- **Giro 2 (Ostia 1), 6/12 00:00–00:45:** ricerca e verifiche ~20 min, voce 1 sola lettura (72 s), scene ~15 min, render 5 min 40 s. Il messaggio «GIRO 2 di 3 delle storie» è arrivato alle 00:08 ed è stato ignorato, come deciso.
- **Spese:** le righe di Montesacro 1, Ostia 1, del tema musicale e della voce di Centocelle 1 (stime) sono in `claude/spese-strumenti.md` dal 6/12 00:40. Le righe delle puntate successive si aggiungono **a gruppi** (al giro delle ~04:00 e all'ultimo giro prima delle 7:30), annotandole intanto qui sotto in «Spese da riportare».
- **Cartelle-post** in `/home/claude/consegna/perche-post/`: Montesacro 1 e Ostia 1 fatte (copertina = fotogramma della domanda completa, ~4,1 s). Centocelle 1 è nell'elenco come esclusa: ha la testata vecchia («PERCHÉ QUI?» tutto in grassetto). Si può ricostruire gratis (stessa voce, `costruisci.py` + render) in un giro con tempo libero.
- **Regola dei nomi** della macchina «da vicino»: per Prati l'apertura (prima scritta e prima frase della voce) deve dire «quartiere Prati» (vale anche per Trieste-Salario, Cinecittà, Torrino, Marconi, Aurelio, Cassia). Monteverde, Garbatella, Ostia, Montesacro, Centocelle: basta il nome.
- **Controllo della voce** (dal giro 3): trascrivere con Whisper `large-v3-turbo` le frasi chiave (domanda iniziale, «Perché qui/adesso, allora?», chiusura). Se una parola chiave è letta male, rifare la lettura (circa 4 centesimi): con Umbriel a Monteverde la prima lettura diceva «per chi» invece di «Perché».
- **Durata:** se la voce supera i 76 s, accorciare prima le pause lunghe (oltre 0,52 s) col codice, gratis, invece di rileggere o accelerare.
- **Volume:** se il video esce sotto −16,5 LUFS, alzare l'audio con `ffmpeg -c:v copy -af volume=…` tenendo il picco sotto −1 dBTP.
- **Coda finale** del video: la macchina taglia a 2,5 s dopo l'ultima frase; `allinea.py` propone voce + 2,6 s, va bene così.

### Spese da riportare in `claude/spese-strumenti.md`

- 6/12, 00:55-01:05 · Monteverde n.1 · Gemini TTS (gemini-3.1-flash-tts-preview) · 2 letture con Umbriel: la prima (80 s) scartata perché Whisper large-v3-turbo sentiva «per chi» al posto di «Perché» due volte e «ammissi»; la seconda (79 s) usata, con le pause oltre 0,52 s accorciate dal codice (74 s). 2.014 + 1.997 = 4.011 token audio (contati dall'API) ≈ 0,08 $ ≈ 0,07 €. Musica, effetti e grafica riusati o dal codice. Voce nel magazzino.
- 6/12, 02:05-02:15 · Garbatella n.1 · Gemini TTS (gemini-3.1-flash-tts-preview) · 2 letture con Vindemiatrix: la prima (92,8 s) troppo lenta e con «fermano» letto male; la seconda (79,7 s, testo un po' più corto) usata, con le pause oltre 0,58 s accorciate (73 s). 2.337 + 1.998 = 4.335 token audio (contati dall'API) ≈ 0,09 $ ≈ 0,08 €. Musica riusata dalla libreria VIP. Voce nel magazzino.


- Voce Gemini troppo lunga al primo giro di Montesacro (92 s, scartata): stare intorno a 170 parole.
- Dal giro 2 `voce.py` porta la voce a −17,5 LUFS (picco −3): il mix dovrebbe uscire intorno a −15,5 LUFS.
- Il tema `perche-tema-01` si adatta da solo alla durata (`velocita_musica: auto`, tra 0,85 e 1,15).
