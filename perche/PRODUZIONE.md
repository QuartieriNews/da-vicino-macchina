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
| 6 | Prati 1 | Vindemiatrix | ✅ consegnata 6/12 ~04:15 | PERCHÉ così? Le strade di Prati e il Cupolone: 1873, Roma capitale da tre anni e il Papa che non riconosce lo Stato; la leggenda della Giunta (la riporta il Touring Club); nessun documento mai mostrato (né delibera né verbale); la griglia segue l'ansa e le testate dei ponti, la basilica resta di sbieco; eccezione via Ottaviano → piazza del Risorgimento. Tolta la parte dei nomi delle vie (doppione con «Una è falsa» Prati). 75,0 s, −15,9 LUFS (alzato di 0,5 dB), picco −2,4. Cartella-post fatta |
| 7 | Montesacro 2 | Umbriel | ✅ consegnata 6/12 ~05:20 | PERCHÉ senza tram? Il Viadotto dei Presidenti (viadotti Gronchi e Saragat): corsia centrale degli anni '90 per un tram mai entrato in esercizio, parte della tranvia tangenziale che passava anche per viale Togliatti; circa trent'anni di abbandono; l'idea della ciclabile da una tesi di due giovani architetti (associazione 2012, proposta 2013); inaugurata il 26/10/2026 (2,7 km, ciclabile, pedonale, atletica, PNRR 2,044 M€); la tranvia Togliatti è in costruzione, verso Fidene il PUMS prevede un filobus. Non detto il motivo dell'abbandono (nessuna fonte solida). 76,1 s, −15,9 LUFS (alzato di 0,4 dB), picco −2,3. Cartella-post fatta |
| 8 | Ostia 2 | Vindemiatrix | ✅ consegnata 6/12 ~06:25 | PERCHÉ i cancelli? La spiaggia libera di Castelporziano: negli anni del boom stabilimenti di Ostia a pagamento e a turni; la spiaggia della tenuta presidenziale raggiunta tagliando la rete con le cesoie; Saragat la cede al Comune (convenzione 14/7/1965); il Genio Militare la bonifica dagli ordigni, i Vigili del Fuoco la recintano con una rete e sette grandi cancelli, da cui il nome; inaugurazione 7/8/1965; oggi il progetto di abbattere chioschi e bagni in cemento e rifarli in legno, più vicini alla spiaggia. Esclusi per doppione: i Ravennati (Chi era?, Una è falsa), l'Idroscalo (Una è falsa), il pontile (Quizzone). 76,5 s, −15,9 LUFS (alzato di 0,9 dB), picco −1,6. Cartella-post fatta |
| 9 | Monteverde 2 | Umbriel | ✅ consegnata 6/12 ~07:20 | PERCHÉ il biscione? Le statue dei Visconti a Villa Sciarra: nel 1902 la villa (già Barberini e Sciarra) comprata da George Wurts e Henriette Tower; molte statue e fontane arrivano dalla villa Visconti di Brignano d'Adda, e il biscione si vede nella Fontana dei Satiri e in quella dei Putti (detta anche del Biscione); nel 1930 Henriette la dona allo Stato con la condizione del parco pubblico; oggi è del Comune, con i restauri PNRR. Scartato per non ripetere un mercato dopo Porta Portese: il trasloco del mercato di via Niccolini. Prima lettura (92 s) scartata. 75,9 s, −15,7 LUFS, picco −2,0. Cartella-post fatta (mandata a parte: `Perche_post_Monteverde_02.zip`) |
| 10 | Garbatella 2 | Vindemiatrix | ✅ consegnata 6/12 ~08:20 | PERCHÉ in piazza? I bagni pubblici di Sabbatini (lotto XIII, fine anni Venti) in piazza Bartolomeo Romano: famiglie numerose e niente doccia in casa; docce nella sala rotonda con le colonne, «come nelle terme», vasche lungo i corridoi; dagli anni Sessanta mobilificio (archi e mosaici nascosti per più di 40 anni); occupazione del 24/1/2014 contro la vendita ATER; biblioteca Moby Dick aperta l'8/11/2016. Lasciato fuori: le riunioni della Resistenza nei bagni (una sola fonte chiara). 74,3 s, −15,8 LUFS (abbassato di 0,8 dB), picco −2,5. Cartella-post fatta |
| 11 | Centocelle 3 | Umbriel | ✅ consegnata 6/12 ~09:25 | PERCHÉ senza fili? La tranvia Togliatti (8 km, Ponte Mammolo–Subaugusta, cantieri da ottobre 2024) passa sotto l'Acquedotto Alessandrino (Alessandro Severo, 226 d.C.): lì sottostruttura che assorbe le vibrazioni e tram a batteria senza linea aerea, ricarica sotto i fili e ai capolinea. Prima tratta: fine lavori a dicembre, passeggeri in primavera, linea intera fine 2027. Non detto: il motivo preciso dei fili tolti (le fonti dicono solo «punti particolarmente delicati») e il numero dei tram (20 o 24 secondo la fonte). Voce: 3 letture (Umbriel leggeva «per chi», «Centocende», «Centocelli»), montate la 1ª e la 2ª tra due frasi. 73,7 s, −16,3 LUFS (alzato di 0,8 dB), picco −1,2. Cartella-post fatta |
| 12 | Prati 2 | Vindemiatrix | da fare | |
| 13 | Montesacro 3 | Umbriel | da fare | |
| 14 | Ostia 3 | Vindemiatrix | da fare | |
| 15 | Monteverde 3 | Umbriel | da fare | |
| 16 | Garbatella 3 | Vindemiatrix | da fare | |
| 17 | Prati 3 | Umbriel | da fare | |

## Piste per le storie (da verificare a ogni giro)

Già usate in altre rubriche, quindi **escluse** salvo angolo davvero nuovo: secessione della plebe e Neanderthal di Saccopastore (Chi era?, quiz), Albergo Rosso (Dipinto qui, Una è falsa), Villa Pamphilj tagliata dalla via Olimpica (Quizzone), Palazzaccio (Dipinto qui), difesa del Vascello 1849 (Chi era? via Daverio).

- **Ostia 3:** il caso Pasolini riaperto a novembre 2026 (adesso, delicato: meglio evitare). Esclusi per doppione: i Ravennati (Chi era? piazza dei Ravennati, Una è falsa), l'Idroscalo (Una è falsa), il pontile e Castel Fusano (Quizzone), Paolo Orlando e la Roma-Lido (Chi era?, Quizzone). Ostia 1 lungomuro e Ostia 2 Cancelli fatti.
- **Monteverde 3:** il mercato di via Niccolini che trasloca tra via Federico Torre e via Alberto Mario, con una piazza al suo posto (adesso; delibera dell'Assemblea capitolina di giugno 2026, Gambero Rosso 15/6/2026; fine lavori prevista nel secondo trimestre 2026: verificare lo stato). Il Vascello e Plautilla Bricci sono già in Chi era?. Monteverde 1 Porta Portese e Monteverde 2 Villa Sciarra fatti.
- **Garbatella 3:** ex Mercati Generali fermi (adesso; sono all'Ostiense, nella zona dell'account); chi abitava negli «alberghi» (fonti in disaccordo). Garbatella 1 orologio e Garbatella 2 bagni pubblici fatti.
- **Centocelle:** fatti i 3 (ville sepolte, ecc.; n.3 tram senza fili sotto l'acquedotto). Il Forte Prenestino resta come pista per il futuro.
- **Prati:** «dalle strade non si vede il Cupolone» (leggenda o verità); nato da una speculazione e dalle piene del Tevere; il capolinea provvisorio del tram 19.
- **Montesacro 3:** borgata del Tufello (1939-40; attenzione: «Una è falsa» ha già usato il nome dal tufillo); amianto misurato dopo la tromba d'aria; ex Detroit al Tufello. (Montesacro 2 fatto: Viadotto dei Presidenti.)

## Note tecniche

- **Zip delle cartelle-post:** i giri partono alle ~06:03 e ~07:03 di Roma. Il giro delle 07:03 è l'ultimo prima delle 7:30: mandare lo zip **all'inizio** di quel giro (con le puntate fatte fino lì), poi la puntata nuova con la sua cartella a parte.
- **Giro 2 (Ostia 1), 6/12 00:00–00:45:** ricerca e verifiche ~20 min, voce 1 sola lettura (72 s), scene ~15 min, render 5 min 40 s. Il messaggio «GIRO 2 di 3 delle storie» è arrivato alle 00:08 ed è stato ignorato, come deciso.
- **Spese:** le righe di Montesacro 1, Ostia 1, del tema musicale e della voce di Centocelle 1 (stime) sono in `claude/spese-strumenti.md` dal 6/12 00:40. Le righe delle puntate successive si aggiungono **a gruppi** (al giro delle ~04:00 e all'ultimo giro prima delle 7:30), annotandole intanto qui sotto in «Spese da riportare».
- **Cartelle-post** in `/home/claude/consegna/perche-post/`: Montesacro 1 e Ostia 1 fatte (copertina = fotogramma della domanda completa, ~4,1 s). Centocelle 1 è nell'elenco come esclusa: ha la testata vecchia («PERCHÉ QUI?» tutto in grassetto). Si può ricostruire gratis (stessa voce, `costruisci.py` + render) in un giro con tempo libero.
- **Regola dei nomi** della macchina «da vicino»: per Prati l'apertura (prima scritta e prima frase della voce) deve dire «quartiere Prati» (vale anche per Trieste-Salario, Cinecittà, Torrino, Marconi, Aurelio, Cassia). Monteverde, Garbatella, Ostia, Montesacro, Centocelle: basta il nome.
- **Controllo della voce** (dal giro 3): trascrivere con Whisper `large-v3-turbo` le frasi chiave (domanda iniziale, «Perché qui/adesso, allora?», chiusura). Se una parola chiave è letta male, rifare la lettura (circa 4 centesimi): con Umbriel a Monteverde la prima lettura diceva «per chi» invece di «Perché».
- **Durata:** se la voce supera i 76 s, accorciare prima le pause lunghe (oltre 0,52 s) col codice, gratis, invece di rileggere o accelerare.
- **Volume:** se il video esce sotto −16,5 LUFS, alzare l'audio con `ffmpeg -c:v copy -af volume=…` tenendo il picco sotto −1 dBTP.
- **Coda finale** del video: la macchina taglia a 2,5 s dopo l'ultima frase; `allinea.py` propone voce + 2,6 s, va bene così.

### Spese da riportare in `claude/spese-strumenti.md`

Riportate il 6/12 alle 04:00 le righe di Monteverde 1, Garbatella 1 e Centocelle 2 (totale settimana 1,49 €). Da qui: annotare qui sotto e riportare all'ultimo giro prima delle 7:30.

- 6/12 · Gemini TTS · voce Prati 1 (Vindemiatrix, 1 lettura, 1.818 token audio) · circa 0,04 $ ≈ 0,03 €
- 6/12 · Gemini TTS · voce Montesacro 2 (Umbriel, 1 lettura, 1.970 token audio) · circa 0,04 $ ≈ 0,04 €
- 6/12 · Gemini TTS · voce Ostia 2 (Vindemiatrix, 1 lettura, 1.975 token audio) · circa 0,04 $ ≈ 0,04 €
- 6/12 · Gemini TTS · voce Monteverde 2 (Umbriel, 2 letture, 4.213 token audio) · circa 0,08 $ ≈ 0,08 €

**Riportate il 6/12 alle 07:15 in `claude/spese-strumenti.md` le righe di Prati 1, Montesacro 2, Ostia 2 e Monteverde 2 (totale settimana 1,68 €).** Da qui: annotare qui sotto e riportare a gruppi.

- 6/12 · Gemini TTS · voce Garbatella 2 (Vindemiatrix, 1 lettura, 2.008 token audio) · circa 0,04 $ ≈ 0,04 €
- 6/12 · Gemini TTS · voce Centocelle 3 (Umbriel, 3 letture, 5.578 token audio) · circa 0,11 $ ≈ 0,10 €


- **Zip mandato a Riccardo il 6/12 alle 07:05** (`Perche_post_pronti_6dic.zip`, 8 cartelle + elenco, 257 MB), con le istruzioni per la cartella «Perché…?» in «Da vicino · post pronti». Monteverde 2 mandato a parte alle 07:20 (`Perche_post_Monteverde_02.zip`, con l'elenco aggiornato). Le cartelle successive si mandano una per una o in un nuovo zip.
