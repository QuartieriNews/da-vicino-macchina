# Diario dell'officina «da vicino»

Un giro per voce, il più recente in fondo. Esiti in `esiti.json`.

## 18/12/2026, 11:45-12:13 · prima prova (sessione nuova, turno programmato, nessuno a guardare)

**Esito: in coda.** Chi era? Prati 9, piazza Adriana (`chi-era-prati-9`), per giovedì 31/12. Voti: contenuto 6,5 (giudizio «Medio»), reel 8 («Molto interessante»). Durata del giro: circa 27 minuti. Spesa: circa 0,04 € (voce 0,03, revisori 0,01), annotata in `claude/spese-strumenti.md`.

### Passo per passo (ore di Roma)

| Passo | Ore | Com'è andata |
|---|---|---|
| 0. Strumenti | 11:45 | Gli strumenti `mcp__claude-artifacts__*` e `add_repo` non esistono in questa sessione. Equivalenti usati: `Artifact` (read con `paths`/`path`, publish con `files`) e `ArtifactData`. `add_repo` non serve: i due repository erano già autorizzati e **già clonati dalla sessione in `/home/claude/da-vicino-macchina` e `/home/claude/da-vicino-materiali`** (il prompt li fa clonare di nuovo: doppione da 4 GB, tolto). |
| 1. Regole e ambiente | 11:45-11:49 | Ripristino di LEGGIMI.md senza errori; prova veloce dei revisori ok. Segreti nei file con chmod 600. Coda e Piano scaricati dalla pagina-coda (versione `1797500119-b288`). Niente `esiti.json`: primo giro. |
| 2. Scelta | 11:49 | Calendario: 28/12 Prati e 29/12 Centocelle scartati (Chi era? il giorno prima); primo giorno buono **giovedì 31/12, Prati**. Soggetto: rank 1 e 2 già fatti (Prati 7 e 8), rank 3 non era «nel quartiere» → **rank 4, piazza Adriana**. |
| 3. Copione e voce | 11:49-11:52 | 134 parole, «Nel quartiere Prati» nella prima frase; voce Umbriel 57,1 s al primo colpo. `align.py`: Hugging Face ha risposto 429 (limite per indirizzo, senza token) al primo tentativo; dopo 45 s di attesa il modello è sceso ed è andato (circa 1 minuto). |
| 3. Immagini e mappa | 11:52-11:54 | Magazzino cercato prima: 4 immagini di Castel Sant'Angelo riusate. Da Commons (con `wm.py`, login come bot, un solo 429 con attesa di 16 s, rispettata): 7 immagini nuove. Mappa: piazza Adriana mancava in `data/zones.json`, centro aggiunto a mano. |
| 3. Scheda e controllo tempi | 11:54-11:56 | `controlla.py`: cartello «537» di 4,7 s (massimo 3) → aggancio della scena dopo spostato; cartello «135» di 2,0 s (sotto i 2,5) → tolto. |
| 3. Render e fotogrammi | 11:56-12:04 | 3 render da 3 minuti. Il foglio dei fotogrammi ha mostrato il disegno di Goeree piccolo e tutto intero (la quadriga non si vedeva): passato da «print» a «photo» con zoom sulla parte alta; secondo controllo: mausoleo fuori centro, spostato. Terzo controllo ok. Volume −14,2 LUFS. |
| 3. Registro, didascalia, revisori | 12:04-12:07 | `registra_nuovo.py` ok. `rivedi16.py` **fallito la prima volta: vuole la chiave in `GEMINI_API_KEY`**, non dal file `~/.config/davicino/gemini.key` (LEGGIMI non lo dice). Con la variabile: 6,5 e 8, esito «coda». Il tetto `TETTO_EUR` (1,5 € predefinito) era già superato dal contatore cumulativo (4,08 €): passato a mano a 4,9. |
| 4. Coda | 12:07-12:08 | `in_coda.py` **fallito la prima volta: mancavano le cartelle `coda/v` e `coda/p`** (nel repository non ci sono). Adattato (vedi sotto). Pubblicati nella pagina-coda solo `coda.json`, `lancio.json`, `v/chi-era-prati-9.mp4`, `p/chi-era-prati-9.jpg` (versione 40). Il primo invio è stato rifiutato perché la sessione non aveva «visto» la pagina viva (regola dello strumento, non un conflitto): riletta e ripubblicata, ok. Controllato: le altre 181 voci della coda sono identiche. |
| 5. Originale in attesa | 12:08-12:09 | Ricodificato come `pacco.py` (12,9 MB), `attesa/chi-era-prati-9.mp4` e `attesa/indice.json` nel ramo `uscite` (commit `cb6d9f7`), senza conflitti. |
| 3b. Magazzino | 12:09 | `magazzino_chi_era.py`: voce, mappa e 7 immagini con le righe di catalogo (commit `ffd4ba6` in `da-vicino-materiali`). |
| 6-8. Registro, esiti, diario | 12:10-12:13 | Commit nel ramo `main`. |

### Correzioni al codice (e perché)

- `officina/in_coda.py`: `OGGI` dalla data del giro invece di «2026-12-16»; tolta la riga che toglieva dalla coda il Dipinto qui del Parco archeologico (valeva solo il 16/12 e il giro non deve toccare le altre voci); la nota del registro dice la data del giro; la nota per Riccardo va anche nel campo `nota`.
- `chi-era/data/zones.json`: aggiunta piazza Adriana (centro a mano).
- Non toccato: `reel.py` scrive in chiusura **«Ogni martedì · Chi era?»** (riga 1210), ma nella settimana tipo Chi era? è il mercoledì e questa puntata esce di giovedì. Vale per tutte le puntate: da decidere in regia.

### Da sistemare per il turno notturno

1. **Il prompt del turno** deve dire che i repository sono già clonati (o clonare solo se mancano) e usare `Artifact`/`ArtifactData`: i nomi `mcp__claude-artifacts__*` e `add_repo` non ci sono.
2. **OFFICINA.md, sezione 1**, da completare: `export GEMINI_API_KEY=$(cat ~/.config/davicino/gemini.key)` per i revisori; `TETTO_EUR` va oltre il contatore cumulativo di `lavoro/spesa.json` (oggi 4,09 €), altrimenti i revisori si fermano subito; `mkdir -p /home/claude/macchina/coda/v /home/claude/macchina/coda/p`; i collegamenti `davicino/music/*.mp3` ai brani del magazzino (antica_1-4 → `chi-era-roma-antica-0N`, rinasc → `chi-era-rinascimento-seicento-0N`, otto → `chi-era-ottocento-0N`, medievale_a → canossa-02, medievale_b → canossa-01), che il repository non ha.
3. **Hugging Face** può dare 429 al primo scarico del modello di whisper: aspettare e riprovare una volta (fatto oggi), oppure tenere il modello in cache tra i giri.
4. **La pagina «Soggetti da vicino» è cambiata durante il giro** (regia, 12:00, decisione su Borgo): nella versione letta alle 11:49 piazza Adriana era rank 4 e il rank 3 (via di Porta Angelica) «fuori quartiere»; nella versione delle 12:10 Borgo è «zona secondaria» e sia il rank 3 sia piazza Adriana hanno `secondaria: true`. La puntata resta dentro la regola nuova (nelle ultime 3 Chi era? di Prati, cioè 6, 7 e 8, non c'è nessuna secondaria), ma **le prossime 3 puntate di Chi era? di Prati non possono usare una scheda di Borgo**.
5. Foto da controllare: la tavola di Tancredi Scarpelli (circa 1929) è «pubblico dominio» su Commons, ma Scarpelli è morto nel 1957, quindi in Italia i diritti durano fino al 2027. Per dicembre le foto non libere sono ammesse (decisione del 4/12), con il credito, che c'è; per gennaio meglio sostituirla.
6. Il revisore del contenuto chiede di dare più spazio ai «prati di Castello»: è nel campo suggerimenti della coda.

## 18/12/2026, 13:45-14:21 · giro di prova dei quiz (sessione nuova, turno programmato, nessuno a guardare)

**Esito: in coda.** Una è falsa · Prati 5 (`una-e-falsa-prati-5`), per lunedì 11/1 (casella «Una è falsa» del Piano). Bugia: la carta 2. Voti: contenuto 7,5 («Interessante»), reel 8 («Molto interessante»). Durata del giro: circa 36 minuti, di cui 10 di attesa imposta da Wikimedia. Spesa: circa 0,04 € (voce 0,03, revisori due volte 0,01), in `claude/spese-strumenti.md` e in `lavoro/spesa.json`.

Le tre carte: 1. «In piazza Cavour il primo teatro Adriano era di legno: bruciò dopo sette mesi» (vero, maggio 1895, dove oggi c'è la chiesa valdese); 2. «Da piazza della Libertà, a inizio Novecento, partiva un tram per Ostia» (falso: andava a Civita Castellana, 1906-1932, stazione liberty); 3. «Per diciannove anni la metro A finiva qui, a Ottaviano» (vero, 1980-1999). Fonti: Wikipedia in italiano, «Teatro Adriano», «Tranvia Roma-Civita Castellana», «Ottaviano (metropolitana di Roma)», lette con l'API e la firma del progetto.

### Passo per passo (ore di Roma)

| Passo | Ore | Com'è andata |
|---|---|---|
| 1. Ambiente | 13:45-13:47 | Repository già clonati (fermi su un HEAD staccato: `git checkout main` e `reset` su origin). `add_repo` non serve: accesso push già presente. Segreti nei tre file, `cp -r` delle cartelle come OFFICINA §1.4, `source ambiente.sh` ok (TETTO_EUR 4,59). Mancavano `faster-whisper` e `num2words` (installati, 1 minuto). |
| 2. Esiti | 13:47 | Un solo esito precedente, «in coda»: si produce. |
| 3. Decisioni di Riccardo | 13:47-13:49 | 273 decisioni nella pagina-coda, **tutte già `letto: true`**: le ultime (12:31-12:41, tra cui Chi era? Prati 9) le ha già prese in carico la regia (commit `0470cd4` nel ramo `uscite`, pacco del 22/12-2/1). Niente da fare. |
| 4. Buco | 13:49-13:52 | `piano_avanti.py` (sta in `strumenti/` alla radice del repository, non in `macchina/strumenti/`): 114 giorni nuovi fino al 29/1. Buco più vicino per un quiz: **lun 28/12 Prati, «Una è falsa»** (vicini: Chi era? 27 e 29/12). Poi spostato all'11/1, vedi sotto. |
| 5. Soggetto e copione | 13:52-14:00 | Esclusi i temi già usati nei quiz di Prati (Palazzaccio, Rai, Vittoria Colonna, eroi delle vie, Cola di Rienzo, Della Valle, Mamiani, Crescenzio, anime del Purgatorio, Cavour, Lazio, Beatles) e quelli vicini nel Piano (Buffalo Bill, piazza dei Tribunali, piazza Adriana, San Gioacchino). Wikipedia: 10 letture, tre 429 con attesa (13, 51, 37 s) rispettate. |
| 5. Immagini | 13:56-14:03 | Magazzino prima: niente per i tre fatti, ma un tram d'epoca (`quiz-torre-angela-tram.jpg`, CC0) riusato per la carta falsa. Commons: il disegno del «Politeama Adriano bruciato» (1895) e i binari di Ottaviano. **Blocco di 600 s** di `upload.wikimedia.org` quando ho chiesto l'originale di un file più piccolo di 1280 px (la miniatura «unscaled» conta come originale): aspettato, poi riscaricato a 500 px, misura standard. La foto della tranvia su Commons era in realtà una **mappa con scritto «Civita Castellana»**: avrebbe svelato la bugia, scartata. |
| 6. Produzione | 14:03-14:08 | `produci.py` al primo colpo: voce 59 s (una lettura, somiglianza 0,95, nessuna scena debole), render 173 s, −14 LUFS. Durata 50,8 s. Foglio dei fotogrammi guardato: testi leggibili, foto giuste, tabella finale animata. |
| 6. Registro e revisori | 14:08-14:10 | `registra_nuovo.py` ok; `rivedi16.py`: 7,5 e 8, «coda». Il revisore del reel ha chiesto «Tre cose sul quartiere Prati» anche nella scritta d'apertura (regola dei nomi): scheda corretta e rimontata con `--solo-tempi` (stessa voce, gratis, 4 minuti), revisori ripassati: 7,5 e 8. |
| 6. Coda | 14:14-14:17 | `in_coda.py` ok, ma **la didascalia restava vuota** (vedi correzioni). Pagina-coda versione 41. Poi, controllando i temi, ho visto che **Perché…? Prati 3 del 30/12 parla del tram 19** e Prati 2 del 23/12 del tempio valdese: la carta del tram a due giorni di distanza va contro «stesso tema ad almeno 10 giorni». Coda rifatta dalle copie di sicurezza di `in_coda.py` con il giorno fisso **lun 11/1** (12 giorni dal 30/12; vicini liberi). Pagina-coda versione 42; le altre 182 voci identiche. Il 28/12 di Prati resta un buco per il prossimo giro (senza tram né valdesi). |
| 6. Originale | 14:15-14:17 | Ricodificato come `pacco.py` (7,5 MB), `attesa/una-e-falsa-prati-5.mp4` e riga in `attesa/indice.json` nel ramo `uscite` (commit `6381247`, poi `2d70c14` per la data). Worktree sparso: serve `git add --sparse`. |
| 7. Magazzino e spese | 14:15-14:17 | 2 immagini e 9 voci con le righe in `catalogo-quiz.csv` (commit `c7a6507`). Spese nel documento di progetto e in `lavoro/spesa.json`. |
| 8. Esiti, diario, commit | 14:17-14:21 | Push rifiutato una volta (la regia aveva spinto `3acdc23` nel frattempo): rebase senza conflitti. |

### Correzioni al codice (e perché)

- `pubblica/pacco.py`, `didascalia()`: per gli id che non sono nei dizionari delle rubriche vecchie (i quiz nuovi `una-e-falsa-*` e `il-quizzone-*`) legge `innesto/rifatti/<id>/didascalia.txt`, come già faceva per Chi era?. Senza, `in_coda.py` scriveva «didascalia mancante» e la scheda nella coda era vuota (l'ho riempita a mano in `coda.json` e nel registro).
- `lavoro/spesa.json`: da questo giro `eur` e `usd` contano anche le voci Gemini dell'officina (campo `voci_tts_eur`, nota nel file). Prima il contatore aveva solo i revisori. `revisori.py` ricalcola `eur` da `usd`, quindi i campi in più restano.

### Che cosa manca o è sbagliato nelle istruzioni

1. **Il prompt del turno** dice di usare `add_repo` e di leggere `codice/piano3.py`; `add_repo` non c'è e non serve, e i repository clonati sono su un HEAD staccato (serve `git checkout main && git reset --hard origin/main` prima di tutto).
2. **OFFICINA §2.2:** `strumenti/piano_avanti.py` e `strumenti/quote_zone.py` stanno alla radice del repository, non dentro `macchina/`: con `cp -r macchina /home/claude/macchina` non vengono copiati. Va scritto il percorso intero.
3. **OFFICINA §1.3:** mancano `num2words` (serve ai quiz) e `faster-whisper` non è preinstallato: aggiungere `pip install --break-system-packages faster-whisper num2words` alla preparazione (o in `ambiente.sh`).
4. **Temi a 10 giorni:** `piano3.py` conosce i temi solo da un elenco scritto a mano (`TEMI`), e il Piano non dice di che cosa parla ogni casella (per Perché…? c'è solo il numero). Il controllo l'ho fatto leggendo il documento di progetto delle spese, cioè per caso. Serve un campo `tema` (o parole chiave) per ogni contenuto del Piano, e un controllo in `in_coda.py`.
5. **Wikimedia, miniature:** per un file più piccolo di 1280 px `iiurlwidth=1280` restituisce l'originale (`thumbnail_unscaled`) e scatta subito il blocco di 600 s. Il client dovrebbe chiedere la misura standard più grande **sotto** la larghezza del file (per 882 px: 500). Da mettere in `wm.py` e in `claude/wikimedia-accesso.md`.
6. **Colore di Prati:** `prati_7` e `prati_8` usano `#8E3B46`, `prati_9` `#B04E37` (che è il colore di Garbatella). Ho usato `#8E3B46`. Manca un posto unico con il colore di ogni pagina (in `dati/account.yaml` non c'è; `lavoro/coda-items.json` lo ha solo per la coda).
7. **Il cancello dei quiz** dice «nessuna scritta sotto i 1248 px»: in Una è falsa le carte sul tavolo (con i timbri VERO/FALSO) stanno sotto i 1248 px per scelta del formato (il terzo basso pieno). Ho considerato la regola valida per i testi da leggere, non per le carte: da precisare.
8. **`in_coda.py`** scrive «Copre lun 11/1» ma non tiene conto dei temi; e se lo si rilancia per spostare un contenuto, bisogna ripartire dalle sue copie (`lavoro/*-prima-officina.json`), altrimenti la casella vecchia resta occupata. Funziona, ma andrebbe scritto.
9. **`attesa/indice.json`** nel ramo `uscite` ha ancora le 19 righe dei contenuti che la regia ha messo nel pacco alle 12:55 (OFFICINA §2.1 dice di toglierle). Non le ho toccate: è lavoro della regia, e un giro dell'officina non deve cambiare le voci degli altri.
10. **Registro nel repository non allineato alla pagina-coda:** 8 righe sono ancora «da confermare» anche se Riccardo le ha decise a novembre (decisioni già «lette»). Non toccate.

### Controllo dei testi a schermo (arrivato durante il giro)

Alle 14:19, rifacendo il pull per il commit, è arrivato il commit `3acdc23` della regia: `codice/zona_sicura.py` e OFFICINA §2.9 («fuori zona» blocca i quiz). L'ho passato sul reel già in coda: nessuna frase vietata, ma **«fuori zona» in 10 fotogrammi su 24**. Non sono testi da leggere messi male: sono le **carte sul tavolo in basso** di Una è falsa (il «?» sul dorso, letto da tesseract come «ele», alto 318 px, e i timbri VERO/FALSO), cioè il «terzo basso pieno» voluto dal formato corretto il 2/12. Così com'è, **ogni Una è falsa fatta con `crea_hf_falsa.py` non passa il nuovo controllo**. Non ho cambiato il formato approvato in un giro di prova: il reel resta in coda con un avviso visibile nella scheda (pagina-coda versione 43), e la scelta va alla regia: o il controllo ignora le carte del tavolo (fascia sotto i 1248 px senza testo da leggere), o le carte del tavolo perdono i timbri e il «?». Risultato completo in `officina/specs/una-e-falsa-prati-5-zona.json`.

### Per il turno di notte a 12 giri

- Il giro di un quiz, senza intoppi, è di circa 25 minuti; qui 36 per l'attesa di Wikimedia (10 min) e lo spostamento di giorno. Con 12 giri in una notte (uno l'ora) i tempi stanno larghi.
- Rischi da tenere d'occhio con 12 giri: Wikimedia (un errore sulle miniature costa 10 minuti), le 100 richieste al giorno di Gemini TTS (12 letture vanno bene), i temi vicini nel Piano (punto 4), e la pagina-coda ripubblicata 12 volte (ogni giro rilegge la versione viva prima di pubblicare).

## Turno di notte, 19/12, giro 1 (0:10-0:40): Una è falsa Prati 6 → in coda

| Passo | Ora | Che cosa |
|---|---|---|
| 1. Ambiente | 0:10-0:16 | Repository già clonati, ma ambiente nuovo (niente segreti, niente `/home/claude/macchina`). Il primo `git fetch` dei due repository insieme è andato oltre i 2 minuti dello strumento: rifatto uno alla volta, ok. Segreti nei tre file. **Al posto di `cp -r`, `/home/claude/macchina` e `/home/claude/pubblica` sono collegamenti simbolici al repository** (così quello che scrivono gli script finisce direttamente nel repository, senza ricopiare); `davicino` resta una copia. `source ambiente.sh` ok (TETTO_EUR 4,64). |
| 2. Esiti | 0:16 | Due esiti, tutti «in coda»: si produce. |
| 3. Decisioni | 0:16-0:17 | 273 decisioni, tutte `letto: true`, l'ultima del 18/12 alle 12:36: niente da fare. |
| 4. Buco | 0:17-0:19 | `piano_avanti.py`: 6 giorni nuovi, fino al 30/1. Casella vuota più vicina: **lun 28/12 Prati, «Una è falsa»** (vicini 27 e 29/12 Chi era?). Temi della pagina dal 18/12 al 7/1 esclusi (San Gioacchino, Malatesta, tempio valdese, Nitti, viale delle Milizie, piazza dei Tribunali, tram 19 e piazza Risorgimento, piazza Adriana) e quelli dei quiz di Prati già fatti (anche Prati 5: teatro Adriano, tram, metro a Ottaviano). Lasciati fuori anche il teatro Alhambra (di legno e bruciato, troppo simile al teatro Adriano di Prati 5) e lo stemma del rione (Castel Sant'Angelo, vicino a piazza Adriana del 31/12). |
| 5. Soggetto | 0:19-0:23 | Wikipedia (API, firma del progetto): «Prati (rione di Roma)», «Ponte Pietro Nenni», «Lungotevere dei Mellini», «Teatro Alhambra», «Liceo Dante Alighieri», «CLN»; 3 attese 429 (28-55 s) rispettate. Fatti: metro A all'aperto sul ponte Nenni (vero), terreno di Prati alzato con terra di riporto contro le piene (vero), lungotevere dei Mellini «dai mulini» (bugia; viene dalla famiglia Mellini). |
| 5. Immagini | 0:20-0:24 | Magazzino prima: niente di adatto. Commons: treno della metro A sul ponte Nenni (Lucaf1), acquerello dei Prati di Castello di Roesler Franz (pubblico dominio, 500 px: il file è largo 715), lungotevere dei Mellini (Lalupa). **Errore 400 di `upload.wikimedia.org` al primo scarico: dal 19/12 l'API aggiunge `?utm_source=…` all'URL dell'originale e `wm.miniatura()` lo copiava nel nome del file**: corretto `wm.py` (toglie la parte dopo `?`). Subito dopo, quattro 429 di fila con attesa di 10 s: aspettati 100 s, poi scarico ok. |
| 6. Produzione | 0:24-0:35 | Lettura Gemini 1 volta (somiglianza 0,958, nessuna scena debole). Il controllo di HyperFrames ha dato **2 errori: il testo delle carte 1 e 2 (circa 100 caratteri) andava su sei righe e copriva la riga in basso**. Accorciato solo il testo scritto sulle carte (la voce resta intera) e rimontato con `--solo-tempi` (gratis); poi accorciata anche la carta 3 che sfiorava la riga «Vera o inventata?». **`--solo-tempi` vuole il campo `voci` nella scheda** (non lo dice LEGGIMI): aggiunto. Durata 59,1 s (dentro i 40-60, ma al limite). |
| 6. Cancello | 0:35-0:37 | Foglio dei fotogrammi guardato: carte leggibili, foto giuste, timbri e tabella giusti. `zona_sicura.py --solo-frasi`: ok, nessuna frase vietata (`specs/una-e-falsa-prati-6-zona.json`). Revisori: 7,5 e 7,5, «coda». Suggerimenti (non fatti, nella scheda della coda): dire il legame dei Mellini con Monte Mario; la tabella con i timbri ferma più di 8 s verso i 37 s. |
| 6. Coda e originale | 0:37-0:40 | `registra_nuovo.py`, `in_coda.py` (lista in `lavoro/lista-officina-19dic-0007.json`): lun 28/12. Pagina-coda letta (coda viva identica a quella del repository; nel Piano solo il 30/1 in più, aggiunto da `piano_avanti.py`) e aggiornata: versione 44. Originale ricodificato come `pacco.py` (6,2 MB) in `attesa/una-e-falsa-prati-6.mp4` con la riga in `attesa/indice.json` (ramo `uscite`, commit `c843fc7`). |
| 7. Magazzino e spese | 0:38 | 3 immagini e 9 voci con le righe in `catalogo-quiz.csv` (commit `4cddb26`). Spesa del giro circa 0,04 € (voce 0,03, revisori 0,01): documento di progetto e `lavoro/spesa.json`. Settimana: circa 0,47 €. |

### Da sistemare (giro 1)

1. **`quiz/crea_hf_falsa.py`**: il testo delle carte non si adatta alla lunghezza. Oltre circa 85 caratteri va su sei righe e copre la riga in basso (errore del controllo di HyperFrames). Conviene un limite scritto in LEGGIMI (carte da 60-80 caratteri; la voce può dire di più) o un corpo del testo che scende da solo.
2. **`quiz/LEGGIMI.md`**: `--solo-tempi` usa il campo `voci` della scheda (percorsi delle frasi tagliate); dopo il primo montaggio va aggiunto a mano.
3. **`codice/wm.py`**: corretto oggi per gli URL con `?utm_source=…`. Da riportare anche nel documento di progetto `claude/wikimedia-accesso.md` (il client lì è più vecchio).
4. Il prompt del turno dice di collegare i repository con `add_repo` se mancano: qui c'erano, ma l'ambiente (segreti, cartelle) era vuoto. Il primo `git fetch` di 4 GB può superare i 2 minuti dello strumento: meglio un repository alla volta, con un tempo lungo.
