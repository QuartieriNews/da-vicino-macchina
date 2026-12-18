# Macchina «da vicino» · progetto (versione 0.2)

Aggiornato nella notte del 21 novembre 2026. Stato: **fasi 0 e 1 in corso**. Nasce dalle richieste di Riccardo del 17 novembre (flusso in 8 step) e del 20 novembre (22:32-22:45); la versione 0.2 aggiunge le decisioni del 21 novembre (regola dei nomi, calendario, fatti dubbi, ripasso dei reel già fatti). Chi costruisce un pezzo della macchina legge prima questo documento, poi il diario `claude/macchina-da-vicino-diario.md`. Il codice è in `claude/macchina-da-vicino-codice.md` (parte 1) e `claude/macchina-da-vicino-codice-2.md` (parte 2), la guida per gli account Meta in `claude/macchina-da-vicino-guida-meta.md`, l'accesso a GitHub in `claude/github-accesso.md`.

## 0. Modo di lavorare e scadenza (Riccardo, 20 novembre)

- Progetto snello e veloce, ma solido e sostenibile.
- **Di giorno** Riccardo e Claude lavorano insieme: Claude fa tutte le domande, raccoglie informazioni, accessi, chiavi, budget, cartelle e repository, e si risolvono i problemi.
- **Di notte** Claude sviluppa da solo, senza fermarsi, con le informazioni raccolte. Al mattino porta il resoconto e le domande nuove nel diario e in chat.
- **Obiettivo:** la macchina funzionante entro 7 giorni, cioè entro venerdì 27 novembre 2026.
- Valutazione di Claude: in 7 giorni sono realistiche le fasi 0 e 1 (macchina sui reel già fatti, revisori, coda, calendario, pubblicazione pronta ma scollegata) e la produzione automatica dei quiz. Le altre rubriche si aggiungono una alla volta subito dopo. Il punto che non dipende da Claude è la creazione degli account Meta.

## 1. Che cosa deve fare

- 15 account «<Quartiere> da vicino» separati, 7 rubriche: Chi era?, I VIP del quartiere, Il Quizzone, Una è falsa, Il weekend (eventi), Scritto qui, Dipinto qui.
- **All'inizio di ogni flusso c'è il template della rubrica** (Riccardo, 20 novembre, 22:45): un file con tutte le caratteristiche della rubrica. Per creare una rubrica nuova basta compilare un template nuovo e la macchina crea il flusso. Modello vuoto: `rubriche/_modello.yaml`; compilati: Il Quizzone e Una è falsa.
- Ogni reel passa da **due revisori separati**, uno per il contenuto e uno per la qualità del reel. I revisori chiedono le modifiche da soli e rimandano il reel in produzione.
- A Riccardo arriva solo ciò che ha **almeno 6,5 in entrambi i voti** e nessun blocco aperto, in **una coda unica** che si consulta dal telefono.
- **Pubblicazione costruita ma scollegata** (Riccardo, 20 novembre, 22:45): per ora il flusso si ferma al calendario.
- Costo sostenibile: **budget delle spese variabili 30 € al mese** (deciso il 20 novembre).
- I reel già prodotti **entrano a metà flusso** (innesto), senza rifare la prima parte, e **passano tutti dai revisori, anche quelli già approvati prima della macchina** (Riccardo, 21 novembre 20:29).
- Le rubriche con poca materia (VIP, Scritto qui, Dipinto qui) **si fermano da sole** quando per un quartiere non ci sono più soggetti; le altre, come i quiz, continuano e coprono i posti liberi.

## 2. Regola dei nomi dei quartieri (Riccardo, 21 novembre 11:55)

- All'inizio del reel, nella prima frase della voce e nella prima scritta, sette quartieri si nominano con «quartiere» davanti: **quartiere Prati, quartieri Trieste e Salario, quartiere Cinecittà, quartiere Torrino, quartiere Marconi, quartiere Aurelio, quartiere Cassia.** Dopo l'apertura basta il nome. Gli altri (Ostia, Montesacro e così via) vanno bene da soli.
- Il nome degli account non cambia («Marconi da vicino»).
- Dove è scritta: `dati/account.yaml` (campi `apertura`, `con_quartiere`, `nomi_ambigui`), template delle rubriche, revisore del reel (difetto grave se manca), controllo in codice sulla voce (`codice/regole.py`) e le «Linee guida reel · da vicino» lette dalle chat delle rubriche.
- È un **blocco**: un reel che non la rispetta va in modifica anche con i voti sopra 6,5. Sui 40 quiz di taratura la voce non la rispetta in 17.

## 3. Il registro

Una riga per ogni contenuto: id, rubrica, account, formato (reel o carosello), storia, stato, versione, voti, giri di modifica, istruzioni aperte, file, fonti, didascalia, calendario, storico dei passaggi, blocco di chi ci lavora.

- **Codice:** `codice/registro.py` (stati e passaggi ammessi, blocco di 6 ore per chi lavora su una riga, così due attività non fanno lo stesso lavoro: sono i doppioni del 14-16 novembre).
- **Dove sta ora:** `registro/registro.json` nell'ambiente di lavoro. Si ricostruisce in ogni momento dalla pagina-coda (collezioni `coda` e `decisioni`) con `codice/innesto_coda.py`.
- **Dove andrà:** nel repository privato della macchina `QuartieriNews/da-vicino-macchina` (da creare), che leggono tutte le attività di Claude e n8n.
- Ogni file prodotto va subito nel magazzino o nello spazio file della macchina, mai solo nell'ambiente di una sessione.

## 4. Gli stati

`soggetto candidato` → `soggetto verificato` → `in produzione` → **`da valutare`** → (`da modificare`, al massimo 2 giri, e si torna a `da valutare`) → `materiali` (carosello, copertina, didascalie) → **`da confermare`** (la coda di Riccardo) → `confermato` → `in calendario` → `pubblicato` (finché la pubblicazione è scollegata il flusso si ferma a `in calendario`).

Uscite: `cestino` (sempre con il motivo); per i soggetti, `esaurito` (vedi sezione 9).

**Correzione d'ufficio** (Riccardo, 21 novembre 20:21): un reel già approvato che viola solo la regola dei nomi si corregge solo nell'apertura, ripassa dal revisore del reel e, se resta sopra 6,5, torna `confermato` senza una nuova approvazione (campo `riapprovazione: false` nel registro).

## 5. Innesto dei reel già fatti

- I reel già prodotti entrano direttamente in `da valutare`, con: file originale 1080p, rubrica, quartiere, soggetto, testo della voce, fonti, didascalia, copertina e carosello se esistono.
- Da dove si prendono: le cartelle «Da vicino · post pronti» su Google Drive (vedi `claude/post-pronti-compito.md`) e il foglio «Voti dei reel · da vicino» (vedi `claude/voti-reel-controllo.md`), per l'id e i voti già dati.
- Restano fuori i reel già bocciati e quelli in attesa di una decisione di Riccardo (per esempio i politici in carica dei VIP).
- **Tutti** passano dagli stessi due revisori, anche quelli già approvati: i voti già dati servono per tarare i revisori, non per saltare il controllo. Costo stimato: circa 2 € per circa 500 reel.
- **Correzioni automatiche in codice prima dei revisori** (provate il 20 novembre): volume a -14 LUFS con picco -1,5 dBTP, coda finale tagliata a 2,5 s dopo l'ultima frase. Funzionano anche sui reel finiti, senza i materiali di partenza.
- Limite: le altre modifiche (montaggio, immagini, voce, apertura) funzionano in automatico solo se i materiali del reel (testo, voce, immagini, tempi) e il codice della rubrica sono disponibili. Il magazzino ora è raggiungibile (21 novembre) e i materiali dei quiz stanno arrivando. Per i reel senza materiali: istruzioni alla chat della rubrica, oppure il reel si rifà dal testo, oppure va nel cestino.
- Stima: circa 500 reel già fatti (Quiz circa 130, VIP 129, Chi era? 90, Dipinto qui 90, Scritto qui 77).

## 6. I due revisori

**Prima dei revisori, controlli in codice (gratuiti):** durata, volume, coda finale, immagini ferme oltre 8 s, cambi di scena, quota del video con il terzo basso dello schermo vuoto, voce trascritta (faster-whisper), regola dei nomi sulla voce.

**Volto 1 · Contenuto** (Gemini 3.8 Flash, solo testo). Legge testo della voce, titolo, didascalia, fonti e le **zone dell'account** (`dati/account.yaml`). Giudica interesse, sorpresa e legame vero con il quartiere, con il principio della ricompensa. Mette in `fatti_dubbi` ogni fatto che gli sembra sbagliato o impreciso; in Una è falsa riceve la frase falsa voluta, così non la segnala.

**Volto 2 · Reel** (Gemini 3.8 Flash, video con audio). Voto con un conto fisso: si parte da 8, meno 1 per ogni difetto grave (domanda o sfida dopo 12 s, terzo basso vuoto per oltre metà del video secondo la misura del codice, passaggio chiave senza immagine, immagini non pertinenti, scritte illeggibili, voce che storpia, quartiere non chiaro nei primi 2 s, **regola dei nomi non rispettata nella prima scritta o nella prima frase**), meno 0,5 per ogni difetto lieve, più 0,5 per idee visive memorabili.

**Regole comuni:** due chiamate separate, nessuno vede il voto dell'altro; modello diverso da chi produce; ogni modifica segnata come gratuita o a pagamento (voce); al secondo giro si ripassa solo dal volto sotto 6,5; le decisioni di Riccardo nella coda diventano esempi per i revisori.

**Taratura della notte del 20 novembre (40 quiz):** contenuto con correlazione 0,78 con il foglio e accordo sulla soglia nell'82% dei casi (Gemini più severo di circa 0,7); reel stabile (scarto medio 0,1 rifacendo 10 reel). Esito: 19 in coda, 14 da modificare, 7 nel cestino. Due difetti di formato dei quiz da correggere nel codice della rubrica: nel Quizzone la domanda arriva a 15-16 s; in Una è falsa, e in molti Quizzone, il terzo basso dello schermo è vuoto per più di metà video.

## 7. Regole di passaggio

- Contenuto almeno 6,5 **e** reel almeno 6,5 **e** nessun blocco → `materiali` → coda di Riccardo.
- **Blocchi** (mandano in modifica anche sopra 6,5): regola dei nomi non rispettata; **fatto dubbio segnalato dal revisore del contenuto** (Riccardo, 21 novembre 20:29: torna in modifica). La modifica di un fatto dubbio comincia con la verifica: se una fonte affidabile lo conferma, si allega la fonte e il blocco cade.
- Uno dei due voti sotto 5 → `cestino`.
- Voti tra 5 e 6,4 o blocco aperto → `da modificare`, al massimo 2 giri. Dopo il secondo giro, se è ancora sotto 6,5 o con un blocco → `cestino`.
- Nella coda: **Approva** → calendario. **Modifica** con una nota → torna in produzione e ripassa dai revisori, poi di nuovo in coda. **Boccia** → cestino.
- Il cestino tiene il motivo. Se una rubrica scarta più di un terzo dei reel, si corregge il formato, non il singolo reel.
- Codice: `codice/regole.py` (`esito`, `nome_in_apertura`, `blocchi_dai_fatti`) e `codice/macchina.py` (il giro completo), provati la notte del 21 novembre con revisori finti, senza spesa.

## 8. La coda di Riccardo (pagina-coda)

- Pagina «Coda da confermare»: https://claude.ai/artifact/ADU8TQP9z2ak7ZVDFdDo5s (slug `4a9fe448-ca84-4594-b040-d718f1572d72`), privata.
- Per ogni contenuto: reel, i due voti, «Perché questi voti», didascalia e carosello, tre pulsanti (Approva / Modifica con nota / Boccia, con conferma). Una decisione si può cambiare finché la macchina non l'ha presa in carico (`letto: true`).
- Dati: collezione `coda` (scritta solo dalla macchina) e collezione `decisioni` (scritta dalla pagina).
- **Prima prova, 21 novembre mattina:** Riccardo ha deciso tutti i 19 quiz: **16 approvati, 3 da modificare, nessuno bocciato.** Le 3 modifiche chiedono «quartiere» davanti al nome, da cui la regola della sezione 2. Dei 16 approvati, 4 violano la regola in apertura e vanno in correzione d'ufficio (Quizzone di Marconi 2, Una è falsa di Trieste-Salario 1 e 3, Una è falsa di Torrino 2). Nel registro: 12 confermati, 7 da modificare. Le decisioni sono prese in carico (`letto: true`).

## 9. Calendario e scorte

- **Ritmo:** 1 post al giorno per account. Settimana tipo (decisa da Riccardo il 22 novembre): lunedì Il Quizzone, martedì Chi era?, mercoledì Dipinto qui, **giovedì Il weekend**, **venerdì I VIP del quartiere**, sabato Una è falsa, domenica Scritto qui. File: `dati/settimana.yaml`.
- **Anche i quiz hanno il carosello** (Riccardo, 22 novembre): tutte le rubriche alternano reel e carosello. I caroselli dei quiz non esistono ancora: vanno prodotti (fase 3).
- **Alternanza** (Riccardo, 21 novembre 20:29): ogni rubrica alterna reel e carosello, una settimana l'uno e la settimana dopo l'altro. Le rubriche partono sfasate, così ogni settimana un account ha circa metà reel e metà caroselli.
- **Distanza** (Riccardo, 21 novembre 21:05): reel e carosello della stessa storia mai a meno di **35 giorni**. Con l'alternanza settimanale il carosello di una storia può cadere solo a 1, 3, 5… settimane dal reel: 5 settimane è il primo valore sopra il mese. Vale in tutte e due le direzioni (il carosello può uscire prima del reel).
- **Scorte e riserva.** Ogni giorno la macchina prende, per ogni account, il contenuto confermato più vecchio della rubrica del giorno nel formato della settimana. Se manca: riserva, prima i quiz, poi la rubrica con più scorta per quell'account, mai la stessa rubrica del giorno prima o del giorno dopo; dentro la riserva si preferisce il formato della settimana.
- **Scorta minima:** 14 giorni di contenuti confermati per account. Sotto quella soglia, la produzione dà la precedenza a quell'account.
- **Soggetti esauriti:** quando la ricerca non trova più riferimenti per una rubrica in un quartiere, la coppia diventa `esaurito`. La produzione si ferma lì e va avanti con le altre; la ricerca riprova una volta al mese.
- **Il weekend** ha una corsia veloce: produzione il martedì, in coda il mercoledì, pubblicazione il giovedì. Se non è confermato entro mercoledì sera, il posto passa alla riserva.
- **Orari:** ogni account esce a un orario diverso tra le 18:00 e le 19:30, con almeno 5 minuti tra un account e l'altro; ordine e orari cambiano ogni giorno. Facebook esce 10-20 minuti dopo Instagram.
- Codice: `codice/calendario.py`, provato la notte del 21 novembre: nessuna violazione dei 35 giorni né della stessa rubrica due giorni di fila su 10 settimane di prova. Con i 12 quiz confermati di oggi il calendario si riempie solo per pochi giorni: tutti i 15 account sono sotto la scorta minima.

## 10. Pubblicazione (costruita ma scollegata)

- **Flusso n8n creato il 21 novembre, spento:** «Da vicino · pubblicazione (SPENTO, scollegato)», id `eXDrfXO34XyWs6jb`, 15 nodi, senza credenziali. Doppia sicura: il flusso non è attivo e l'interruttore nelle impostazioni del flusso è su «spento».
- Fa: ogni 5 minuti nella fascia serale legge il calendario del giorno, prende le uscite di quei 5 minuti, crea il contenitore del reel su Instagram, aspetta l'elaborazione, pubblica; se il video non è pronto si ferma con un errore. Da completare: caroselli, Facebook, avviso in caso di errore, scrittura dell'esito nel registro, letture dei dati dopo 48 ore e 7 giorni.
- Da compilare al collegamento: indirizzo del calendario nel repository della macchina, indirizzo pubblico dei file, credenziale con il token dell'utente di sistema.
- Limiti: Instagram 100 post via API in 24 ore per account (una sezione della guida Meta dice 50); Facebook 30 reel via API in 24 ore per pagina. A noi ne serve uno al giorno.
- Accesso: utente di sistema del portfolio business, app in accesso standard (nessuna revisione dell'app per account propri). Passi ed **email degli account** (proposta: un indirizzo per account, tutti su una sola casella) in `claude/macchina-da-vicino-guida-meta.md`.
- Nello spazio n8n ci sono altri flussi di altri lavori (57 il 21 novembre sera, 10 attivi): non si toccano.

## 11. Dove gira ogni pezzo

- **Officina:** un'attività di Claude, di notte. Fa l'innesto dei reel nuovi, le correzioni in codice, chiama i revisori, fa le modifiche, prepara i materiali, aggiorna la coda, legge le decisioni di Riccardo e scrive il calendario.
- **Magazzino:** `QuartieriNews/da-vicino-materiali`, lettura e scrittura dal 21 novembre sera (vedi `claude/github-accesso.md`). **È ancora pubblico:** Riccardo lo rende privato dalle impostazioni del repository.
- **Pubblicazione:** n8n legge il calendario dal repository privato della macchina, prende i file e pubblica (quando sarà collegata).
- **File:** da decidere con una prova. Serve un posto raggiungibile sia dalle attività di Claude sia da n8n, e un indirizzo pubblico da cui Meta scarica i video. Opzioni: le release del repository privato, oppure Drive con n8n come tramite. Il connettore Drive di Claude non va bene per gli originali (solo file sotto i 3 MB circa).

## 12. Costi

| Voce | Stima |
|---|---|
| Voci Gemini 3.1 TTS | circa 3 centesimi a reel nuovo |
| Revisori (due volti) | circa 0,4 centesimi a reel fino al 31 dicembre, circa 0,8 dal 1° gennaio 2027 (circa 1 centesimo con i secondi giri) |
| Correzioni in codice, controlli, trascrizioni, caroselli, calendario, pubblicazione | 0 |
| Musica, effetti (riuso dal 10 dicembre), immagini | circa 0 |
| A regime (circa 320 reel nuovi al mese) | **circa 15 € al mese** (voci circa 10 €, revisori circa 4 €, qualche brano nuovo) |
| Revisione una tantum dei circa 500 reel già fatti | circa 2 € a dicembre, circa 4 € dopo |
| Già pagati, non aggiuntivi | n8n Starter, abbonamento Claude |
| Eventuale | spazio Drive (circa 2 € al mese) se i file restano su Drive |

**Budget della macchina: 30 € al mese** (Riccardo, 20 novembre), al posto del tetto di 5 € a settimana delle istruzioni del progetto, che resta per le chat manuali. Le spese a pagamento della macchina si fermano quando il budget del mese è finito. Ogni spesa si registra in `claude/spese-strumenti.md`. Possibile risparmio: la Batch API di Gemini costa la metà.

Limite tecnico: Gemini TTS sul piano Tier 1 ha 100 richieste al giorno per modello, condivise con le chat manuali.

## 13. Che cosa serve da Riccardo

Accessi:
1. **Gli originali dei reel già fatti** (adesso il passo che serve): gli zip così come sono, senza scompattarli, nella cartella «Da vicino · post pronti» su Drive, condivisa «chiunque abbia il link» finché la macchina li scarica (poi si può richiudere). Verificato il 22 novembre: dalla macchina i file di Drive condivisi con link si scaricano direttamente, senza il limite di 3 MB del connettore; le cartelle «post pronti» oggi sono vuote.
2. Account Meta, seguendo la guida, pochi al giorno; email degli account (proposta nella guida).
3. Credito Gemini sufficiente.
4. **Più avanti** (Riccardo, 22 novembre: «si farà dopo»): magazzino privato e repository `QuartieriNews/da-vicino-macchina`. Fino ad allora il registro resta nell'ambiente di lavoro e si ricostruisce dalla pagina-coda.

Decisioni prese: pagina-coda; regole di passaggio; budget 30 €; template all'inizio del flusso; pubblicazione scollegata; regola dei nomi; correzione d'ufficio; alternanza reel e carosello con 35 giorni di distanza, anche per i quiz; settimana tipo; fatti dubbi in modifica; ripasso di tutti i reel già fatti.

Da decidere: partenza a gradini seguendo la creazione degli account; restano aperte da prima la regola sui politici in carica nei VIP e le opere di Cambellotti in Chi era?.

## 14. Fasi

- **Fase 0 (quasi fatta):** revisori e taratura (fatto, quiz); pagina-coda (fatto, provata da Riccardo); template (fatto per i quiz); regole e giro della macchina (fatto); registro (fatto, in attesa del repository); calendario con le scorte (fatto); innesto dei circa 500 reel (servono gli originali).
- **Fase 1:** flusso di pubblicazione in n8n spento (fatto in parte: reel su Instagram); caroselli, Facebook e avvisi; prova di sola lettura sugli account quando ci sono.
- **Fase 2:** modifiche automatiche nell'officina con il codice di ogni rubrica e i materiali del magazzino. Prime da fare: correzione d'ufficio dei 4 quiz (testi pronti nel registro), poi i due difetti di formato dei quiz (domanda entro 12 s, schermo pieno).
- **Fase 3:** produzione automatica dei reel nuovi (prima i quiz) e ricerca dei soggetti per rubrica e quartiere, con le scorte e gli esauriti.
- **Fase 4:** i dati di Instagram e Facebook che tornano nei template; la corsia veloce di Il weekend.
