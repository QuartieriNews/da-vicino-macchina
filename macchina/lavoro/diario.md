# Macchina «da vicino» · diario

Una voce per ogni giornata o notte di lavoro: che cosa è fatto, che cosa no, le domande per Riccardo. Il progetto è in `claude/macchina-da-vicino-progetto.md`, il codice in `claude/macchina-da-vicino-codice.md`, la guida Meta in `claude/macchina-da-vicino-guida-meta.md`.

## Giorno 1 · 21 novembre 2026

### Le decisioni di Riccardo nella coda (mattina, 10:11-10:28)

Ha deciso tutti i 19 quiz: **16 approvati, 3 da modificare, nessuno bocciato** (corretto nella notte 2: prima avevo scritto 15 e 4). Le 3 modifiche chiedono tutte la stessa cosa, «quartiere» davanti al nome: Quizzone di Cassia 1, Una è falsa di Cassia 3 («Due cose sul quartiere Cassia»), Una è falsa di Marconi 3 («3 cose sul quartiere Marconi»). Primo segnale di taratura: nessun reel promosso dai revisori è stato bocciato.

### Regola dei nomi dei quartieri (Riccardo, 11:55)

- All'inizio del reel, nella prima frase della voce e nella prima scritta, sette quartieri si nominano con «quartiere» davanti: **quartiere Prati, quartieri Trieste e Salario, quartiere Cinecittà, quartiere Torrino, quartiere Marconi, quartiere Aurelio, quartiere Cassia.** Dopo l'apertura basta il nome. Gli altri vanno bene da soli.
- Il nome degli account non cambia («Marconi da vicino»).
- Dove è scritta: `dati/account.yaml` (campi `apertura`, `con_quartiere`, `nomi_ambigui`), template delle rubriche, revisore del reel (difetto grave se manca), controllo in codice sulla voce (`codice/regole.py`), e le «Linee guida reel · da vicino» lette dalle chat delle rubriche.
- È un **blocco**: un reel che non la rispetta va in modifica anche con i voti sopra 6,5.
- Prova sui 40 quiz di taratura: 17 non la rispettano nella voce (per esempio «Marconi, 1982…», «Tre cose su Cassia…», «Conosci davvero Aurelio?»); in uno (Una è falsa di Cinecittà 2) la trascrizione non riconosce il nome e decide il revisore del reel.
- Dei 16 approvati, 4 sono di quartieri con la regola: Quizzone di Marconi 2, Una è falsa di Trieste-Salario 1 e 3, Una è falsa di Torrino 2. Proposta: **correzione d'ufficio dell'apertura** (voce della prima frase e prima scritta), poi di nuovo il revisore del reel; se resta sopra 6,5 va in calendario senza chiedere di nuovo l'approvazione. **Approvata da Riccardo alle 20:21: si corregge solo l'apertura.**
- Peso sull'archivio: la regola tocca 7 account su 15, quindi circa metà dei reel già fatti; la macchina corregge solo quelli che nominano il quartiere in apertura. Costo di una frase riletta: meno di mezzo centesimo. Il lavoro vero è rifare l'apertura dal codice della rubrica (fase 2, prima i quiz).

### Da fare stanotte

- Riscrivere `claude/macchina-da-vicino-progetto.md` con la regola dei nomi e i risultati della coda (non fatto oggi per non riscrivere il documento due volte).
- Correzione d'ufficio dell'apertura dei 4 quiz approvati (Quizzone di Marconi 2, Una è falsa di Trieste-Salario 1 e 3, Una è falsa di Torrino 2), poi di nuovo il revisore del reel. La nuova voce è un materiale: serve l'accesso a `da-vicino-materiali` (alle 20:25 non è raggiungibile da questa chat; si vedono solo QN e ComitatoAciliaNord).
- Calendario e scorte, flusso di pubblicazione in n8n spento, `regole.py` nel giro della macchina.

### Stato delle domande (20:25)

- Domanda 1 (coda dal telefono): fatta, tutti i 19 quiz decisi.
- Domande 2-6: ancora aperte.

### Risposte di Riccardo (20:29)

- **Repository:** ci sta lavorando.
- **Calendario:** ogni rubrica alterna caroselli e reel; reel e carosello della stessa storia mai a meno di un certo numero di giorni, da definire. Nel codice: `regole.formato_del_giorno` (alternanza settimana per settimana da lunedì 30 novembre) e `regole.carosello_ammesso` con `DISTANZA_STORIA_GIORNI`. Proposta: 35 giorni, perché con l'alternanza settimanale il carosello può cadere solo a 1, 3, 5… settimane dal reel e 5 settimane è il primo valore sopra il mese della regola iniziale. Effetto: ogni settimana circa metà reel e metà caroselli (prima la proposta era 5 reel e 2 caroselli).
- **Fatti dubbi:** tornano in modifica. Nel codice: nuovo campo `fatti_dubbi` nel revisore del contenuto e `regole.blocchi_dai_fatti`, che li passa a `regole.esito` come blocchi.
- **Reel già fatti:** si ripassano tutti dai revisori, anche quelli già approvati prima della macchina. Circa 500 reel per 0,4 centesimi = circa 2 €, nel budget della macchina. Servono gli originali (zip recenti su Drive).
- **Email degli account:** chiede una ricerca, una email per quartiere o una sola per tutti, con rischi e opportunità. Fatta: sintesi e proposta nella guida Meta (`claude/macchina-da-vicino-guida-meta.md`, sezione «Le email degli account»).

## Giorno 3 · 23 novembre 2026

### La notte non c'è stata

La sera del 22 novembre ho scritto a Riccardo «stanotte li scarico e li passo dai revisori» e ho chiuso la risposta senza avviare niente: questa chat lavora solo mentre una risposta è in corso, e non c'era un'attività programmata. Alle 9:16 Riccardo ha chiesto «come è andata?»: niente era stato fatto. Lezione per le prossime volte: il lavoro «di notte» si fa dentro una risposta lunga (con i programmi in background e i controlli periodici), oppure con un'attività programmata; mai promettere lavoro dopo la fine di una risposta.

### Fatto in mattinata (9:16-11:55)

1. **43 zip scaricati da Drive e scompattati** (circa 10 GB in 4 minuti), 451 reel: Chi era? 90 (tenuta la versione più recente di ogni storia, 34 versioni vecchie scartate), Dipinto qui 90 (i 20 «fuori dal conteggio» lasciati da parte), VIP 129, Scritto qui 41, quiz 101.
2. **Template delle altre quattro rubriche** (Chi era?, VIP, Scritto qui, Dipinto qui), dai documenti delle rubriche: senza, i revisori non avevano criteri. Esempi buoni e cattivi ancora vuoti: si riempiono con le decisioni di Riccardo nella coda.
3. **Controlli gratuiti su tutti i 451 reel** (circa 20 s a reel; trascrizione con il modello «base», più veloce).
4. **Due revisori su 432 reel** (i 19 quiz già decisi non ripassati). Spesa 2,82 € (registrata in `claude/spese-strumenti.md`).
5. **Correzione a metà strada:** la trascrizione automatica sbaglia numeri e nomi («dell'810» per «dell'Ottocento») e il revisore del contenuto li prendeva per fatti sbagliati. Aggiunta la nota sulla trascrizione al revisore e ripassati i 24 reel già bloccati per fatti dubbi.
6. **Pagina-coda con 147 reel nuovi** (più i 19 quiz di prima), con le correzioni gratuite già nelle anteprime. Le anteprime sono a 432×768 per stare nel limite di 256 MiB della pagina; la pagina ora legge anche il file `coda.json`.
7. **Registro:** 451 righe. 12 confermati, 147 da confermare, 207 da modificare, 85 nel cestino.

### Esito per rubrica

| Rubrica | In coda | Da modificare | Cestino |
|---|---|---|---|
| Chi era? (90) | 30 | 54 | 6 |
| Dipinto qui (90) | 59 | 21 | 10 |
| I VIP del quartiere (129) | 13 | 65 | 51 |
| Scritto qui (41) | 25 | 16 | 0 |
| Il Quizzone (44) | 8 | 20 | 16 |
| Una è falsa (38) | 12 | 24 | 2 |

Motivi delle 200 modifiche (un reel può averne più di uno): contenuto sotto 6,5 in 118, fatto dubbio in 75, reel sotto 6,5 in 64, regola dei nomi in 59.

### Scritto qui, zip B1-B4 (12:15-12:40)

Riccardo: «controlla gli scritto qui mancanti dovrebbero esserci». C'erano: 4 zip (`scritto-qui-reel-1080p-B1` … `B4`) caricati alle 11:06, dopo l'elenco delle 9:21. 34 reel nuovi: Scritto qui ora ha 75 reel su 77, mancano solo **Trieste-Salario 3 e 4**. Revisori: 22 in coda, 11 da modificare, 1 nel cestino (0,19 €). Pagina-coda: 169 reel da confermare in tutto. Registro: 485 righe.

### Da decidere con Riccardo

- **VIP: 50 nel cestino per il contenuto**, quasi tutti perché la persona «ci ha solo lavorato o studiato» (regola scritta nel documento del codice dei VIP: «Chi ci ha solo lavorato o studiato non basta»). Il 16 novembre 85 VIP erano stati promossi: o la regola resta e quei reel escono, o si allarga (per esempio «ci ha passato una parte importante della vita»).
- **Le 207 modifiche:** chi le fa. Le correzioni gratuite (volume, coda) sono già nelle anteprime; le altre (apertura con «quartiere», fatti da verificare, scritte) chiedono il codice di ogni rubrica e i materiali nel magazzino.

## Giorno 2 · 22 novembre 2026

### Risposte di Riccardo (10:44)

- Magazzino privato e repository della macchina: **si fanno dopo** (non richiederli fino ad allora).
- **I quiz avranno i caroselli**: l'alternanza vale per tutte le rubriche. I caroselli dei quiz vanno prodotti.
- **Settimana tipo confermata con VIP e Il weekend scambiati:** lunedì Quizzone, martedì Chi era?, mercoledì Dipinto qui, giovedì Il weekend, venerdì VIP, sabato Una è falsa, domenica Scritto qui. Aggiornati `dati/settimana.yaml` e il progetto (corsia veloce di Il weekend: produzione martedì, coda mercoledì, uscita giovedì).
- Originali dei reel: chiede se passarli in chat e quali mancano.

### Originali dei reel: che cosa c'è e che cosa manca (verificato alle 10:50)

- **Nella macchina:** solo i 40 quiz della taratura (Quizzone e Una è falsa, puntate 1-3), e solo come anteprime 540×960, non gli originali 1080×1920.
- **Su Drive, «Da vicino · post pronti»:** le cinque cartelle delle rubriche esistono ma sono **vuote** (controllato con il connettore Drive, che vede gli altri file di Riccardo).
- **Mancano quindi tutti gli originali.** Zip consegnati il 16 novembre secondo `claude/post-pronti-compito.md`: Quiz puntate 1-2 (3 zip, 34 reel), VIP (4 zip, 85), Scritto qui (8 zip, 58), Dipinto qui (prima serie 1 zip, 11; sette pittori 2 zip, 39): 18 zip, 227 reel; più gli zip dei 227 caroselli della chat dei caroselli. Dopo il 16 novembre: Chi era? puntate 5-6, Scritto qui 62-78, Quiz puntate 3-4. Di Chi era? non risulta nessuno zip consegnato prima.
- **Come passarli:** non in chat (gli zip pesano 100-370 MB l'uno). Prova fatta: dalla macchina un file di Drive condiviso «chiunque abbia il link» si scarica direttamente (risposta 206, file mp4 valido), senza il limite di 3 MB del connettore. Quindi: zip così come sono nella cartella «post pronti», cartella condivisa con link finché la macchina li scarica, poi si può richiudere.

### Zip caricati da Riccardo su Drive (controllo delle 20:00)

43 zip nelle cartelle «post pronti», letti dalla macchina dall'indice di ogni zip senza scaricarli (la condivisione con link funziona). Elenco con gli id: `innesto/zip-drive.json`; contenuto: `innesto/indice-zip.json`.

| Rubrica | Zip | Reel | Stato |
|---|---|---|---|
| Chi era? | 19 | 124 file, 90 storie | completo (alcune storie in due versioni: si prende la più recente) |
| Dipinto qui | 5 | 90 + 20 «fuori dal conteggio» | completo |
| I VIP del quartiere | 5 | 129 | completo |
| Quiz (Quizzone e Una è falsa, puntate 1-4) | 8 | 101 | completo (la puntata 4 ha 11 reel; Una è falsa di Ostia 4 non è mai stata finita) |
| Scritto qui | 6 | 41 | **mancano 36**: i reel della prima chat, zip `scritto-qui-reel-parte4.zip` … `parte8.zip` del 16 novembre (numeri 1-2 di quasi tutti i quartieri) |
| Caroselli | 0 | 0 | **mancano tutti** (227, dalla chat dei caroselli del 16 novembre) |

## Notte 2 · 21 novembre 2026 (dalle 21:05)

Riccardo: «calendario ok 35», e il magazzino è sbloccato. Nessuna spesa a pagamento stanotte (prove dei revisori con risposte finte).

### Fatto

1. **Magazzino collegato** con scrittura (`QuartieriNews/da-vicino-materiali`, 1,2 GB, 1.503 file). È ancora **pubblico**. I materiali dei quiz stanno arrivando (cataloghi `catalogo-quiz.csv` in effetti e immagini).
2. **Conteggio della coda corretto:** 16 approvati e 3 modifiche, non 15 e 4.
3. **Registro** (`codice/registro.py`, `codice/innesto_coda.py`): stati, passaggi ammessi, blocco di chi ci lavora. Dentro i 19 quiz: **12 confermati, 7 da modificare** (3 modifiche di Riccardo, che tornano in coda; 4 correzioni d'ufficio, che non tornano in coda). Le 19 decisioni nella pagina-coda sono segnate `letto: true`.
4. **Correzioni d'ufficio pronte nel registro** (testi nuovi):
   - Quizzone di Marconi 2: voce «Quartiere Marconi, 1982. Un primato che pochi conoscono.»; titolo «QUARTIERE MARCONI» sopra l'anno.
   - Una è falsa di Trieste-Salario 1 e 3: voce e scritta «Tre cose sui quartieri Trieste e Salario».
   - Una è falsa di Torrino 2: voce e scritta «Tre cose sul quartiere Torrino».
   - Non rifatte stanotte: le scritte sono disegnate dalla pagina del quiz e il reel va rifatto con il codice dei quiz (Chrome fotogramma per fotogramma, poi missaggio), con i file dei quiz che stanno arrivando nel magazzino. Prossima notte.
5. **Giro della macchina** (`codice/macchina.py`): controlli → correzioni → revisori → regole → coda, modifica o cestino. Provato con revisori finti: Torrino 2 va in modifica per la regola dei nomi; un fatto dubbio manda in modifica anche con 7,5.
6. **Fatti dubbi:** il revisore del contenuto li mette in `fatti_dubbi`; in Una è falsa riceve la frase falsa voluta, così non la segnala come errore. Caso di prova: «Il Pineto, secondo parco di Roma» (Una è falsa di Primavalle 2, approvato) ha una fonte: il sito del Ministero della Cultura lo dice secondo per grandezza dopo l'Appia Antica. Resta confermato; la fonte va allegata.
7. **Calendario** (`codice/calendario.py`, `dati/settimana.yaml`): alternanza reel/carosello per rubrica (sfasata tra le rubriche), 35 giorni tra reel e carosello della stessa storia, riserva (prima i quiz, mai la stessa rubrica del giorno prima o dopo), orari 18:00-19:30 con almeno 5 minuti tra gli account e Facebook 10-20 minuti dopo, avvisi di scorta. Prova su 10 settimane: nessuna violazione. Con i 12 quiz confermati tutti gli account sono sotto la scorta minima.
8. **Flusso di pubblicazione in n8n**, spento e senza credenziali: «Da vicino · pubblicazione (SPENTO, scollegato)», id `eXDrfXO34XyWs6jb`. Interruttore interno su «spento». Fa i reel su Instagram; caroselli e Facebook sono segnaposto. Gli altri flussi non toccati (57 in tutto, 10 attivi).
9. **Documenti:** progetto riscritto (versione 0.2), codice parte 2 (`claude/macchina-da-vicino-codice-2.md`), guida Meta con la sezione sulle email.

### Domande per Riccardo (22 novembre) — risposte nella voce «Giorno 2»

1. **Magazzino privato:** lo rendi privato dalle impostazioni del repository?
2. **Repository della macchina:** crei `QuartieriNews/da-vicino-macchina` (privato, con un README) e lo aggiungi all'app Claude? Lì vanno registro e calendario.
3. **Quiz e caroselli:** i quiz hanno anche il carosello? Se no, nelle loro settimane di carosello esce la riserva (un'altra rubrica).
4. **Settimana tipo:** confermi lunedì Quizzone, martedì Chi era?, mercoledì Dipinto qui, giovedì VIP, venerdì Il weekend, sabato Una è falsa, domenica Scritto qui?
5. **Originali dei reel** su Drive (zip recenti), per il ripasso di tutti i reel già fatti.

## Notte 1 · 20-21 novembre 2026 (22:44-00:45)

Lavoro in questa chat, dopo il via di Riccardo alle 22:48. Spesa: 0,78 € di Gemini 3.8 Flash (registrata in `claude/spese-strumenti.md`; settimana a 4,77 €).

### Fatto

1. **Template di rubrica** (richiesta di Riccardo delle 22:45): modello vuoto `rubriche/_modello.yaml`, compilato per Il Quizzone e Una è falsa. Contiene promessa, calendario, struttura a tempi, stile, voce e musica, regole e fonti dei soggetti, se la materia è limitata o illimitata, criteri dei due revisori con esempi buoni e cattivi, didascalia, soglie. I revisori leggono i criteri direttamente dal template.
2. **Controlli e correzioni in codice, gratuiti:** misure (durata, volume, immagini ferme, cambi di scena, voce trascritta con faster-whisper, quota del video con il terzo basso dello schermo vuoto); correzioni automatiche di volume (-14 LUFS, picco -1,5 dBTP) e coda (2,5 s dopo l'ultima frase), che funzionano anche sui reel già finiti.
3. **I due revisori** (Gemini 3.8 Flash, due chiamate separate, nessuno vede il voto dell'altro): contenuto (solo testo, con le zone dell'account) e reel (video con audio, voto con un conto fisso da 8 in giù per difetti gravi e lievi).
4. **Taratura su 40 quiz** (20 Quizzone, 20 Una è falsa, scelti su tutta la scala dei voti del foglio), in tre giri:
   - Giro 1: contenuto troppo severo sul legame con il quartiere (non sapeva che l'account copre tutto il municipio: per esempio Corviale per Marconi, EUR per Torrino); reel senza conto fisso, voti tutti a 6,5-7.
   - Giro 2: aggiunte le zone dell'account e il principio della «ricompensa». Contenuto: correlazione 0,78 con il foglio, accordo sulla soglia 6,5 nell'82% dei casi, Gemini più severo di circa 0,7.
   - Giro 3: aggiunte al revisore del reel le misure del codice sullo schermo vuoto (il revisore da solo non lo vedeva sempre: controllato a mano sui fotogrammi di Una è falsa a Cassia). Prova di stabilità: rifatti 10 reel, scarto medio 0,1.
   - Esito: 19 in coda, 14 da modificare, 7 nel cestino (tabella sotto).
5. **Pagina-coda** «Coda da confermare»: https://claude.ai/artifact/ADU8TQP9z2ak7ZVDFdDo5s, con i 19 quiz che passano. Video corretti, i due voti, motivi e suggerimenti dei revisori, didascalia, pulsanti Approva / Modifica / Boccia. Le decisioni restano nel database della pagina.
6. **Guida per gli account Meta:** `claude/macchina-da-vicino-guida-meta.md`.
7. **n8n raggiungibile** da qui con la chiave nelle istruzioni del progetto (50 flussi esistenti, 8 attivi, non toccati).
8. **Progetto aggiornato** con le decisioni del 20 novembre, i risultati e i costi rivisti: i revisori costano molto meno del previsto, circa 0,4 centesimi a reel (0,8 dal 1° gennaio). A regime la macchina costa circa 15 € al mese, dentro il budget di 30 €.

### Che cosa è emerso

- **Due difetti di formato, non del singolo reel.** Il Quizzone fa arrivare la domanda a 15-16 s: sigla e ruota sono troppo lunghe. Una è falsa, e molti Quizzone, lasciano vuoto il terzo basso dello schermo per più di metà video. Si correggono una volta nel codice della rubrica, non reel per reel.
- **Il revisore del contenuto trova possibili errori.** Esempio: Una è falsa a Primavalle 2 dice che il Pineto è il «secondo parco di Roma» e il revisore lo segnala come impreciso. Con le fonti allegate (fase 0) questi casi diventano blocchi.
- **I voti del foglio sul reel non servono per tarare:** erano dati prima delle correzioni di volume e coda.

### Non fatto (resta per le prossime notti)

- Repository privato e registro (manca il repository).
- Innesto dei circa 500 reel (servono gli originali su Drive e un posto per i file raggiungibile da Claude e da n8n).
- Flusso di pubblicazione in n8n, spento e scollegato.
- Calendario con le scorte.
- Template delle altre 5 rubriche.

### Domande per Riccardo (21 novembre)

1. **Guarda la coda dal telefono** e decidi almeno 5 quiz (Approva, Modifica o Boccia): le tue decisioni sono la taratura vera dei revisori.
2. **Repository:** crei `QuartieriNews/da-vicino-macchina` (privato, vuoto) e dai il permesso di scrittura su `da-vicino-materiali`?
3. **Account Meta:** quando cominci? Per le email degli account Instagram puoi creare alias su quartierinews.it con Aruba?
4. **Originali dei reel:** puoi mettere su Drive, nelle cartelle «post pronti», gli zip più recenti (Chi era? 5-6, Scritto qui 62-78, Quiz 3-4)?
5. **Ritmo:** confermi 5 reel e 2 caroselli a settimana per account, con la settimana tipo del progetto?
6. **Fatti dubbi:** quando il revisore segnala un fatto che gli sembra sbagliato, il reel va in modifica (proposta) o resta in coda con un avviso?

### Tabella della taratura (giro 2 per il contenuto, giro 3 per il reel)

| Reel | Contenuto | Reel | Foglio contenuto | Foglio reel | Esito |
|---|---|---|---|---|---|
| quizzone-cassia-1 | 7 | 7 | 8.5 | 6.5 | coda |
| quizzone-centocelle-3 | 6 | 6.5 | 5.5 | 6 | modifica |
| quizzone-cinecitta-3 | 8.5 | 5.5 | 8.5 | 7 | modifica |
| quizzone-garbatella-3 | 3.5 | 5 | 4.5 | 6 | cestino |
| quizzone-marconi-1 | 6.5 | 5.5 | 8 | 7 | modifica |
| quizzone-marconi-2 | 6.5 | 7 | 7 | 7.5 | coda |
| quizzone-montesacro-2 | 6.5 | 6.5 | 8 | 6.5 | coda |
| quizzone-montesacro-3 | 6.5 | 6 | 7 | 6.5 | modifica |
| quizzone-monteverde-1 | 6.5 | 6.5 | 6.5 | 6 | coda |
| quizzone-monteverde-2 | 6.5 | 6.5 | 7.5 | 6.5 | coda |
| quizzone-ostia-1 | 6.5 | 6.5 | 6.5 | 7 | coda |
| quizzone-ostia-3 | 6.5 | 6.5 | 6.5 | 6.5 | coda |
| quizzone-pietralata-3 | 4.5 | 6.5 | 5.5 | 6.5 | cestino |
| quizzone-prati-3 | 3.5 | 5.5 | 4.5 | 6.5 | cestino |
| quizzone-primavalle-3 | 3.5 | 6 | 3.5 | 6.5 | cestino |
| quizzone-torre-angela-1 | 5 | 6 | 6 | 6 | modifica |
| quizzone-torrino-2 | 4.5 | 6.5 | 7.5 | 7 | cestino |
| quizzone-torrino-3 | 3.5 | 6 | 3.5 | 6 | cestino |
| quizzone-trieste-salario-1 | 5.5 | 7 | 7.5 | 6.5 | modifica |
| quizzone-trieste-salario-2 | 3.5 | 6 | 4.5 | 6 | cestino |
| una-e-falsa-aurelio-1 | 5 | 7 | 5.5 | 6.5 | modifica |
| una-e-falsa-cassia-1 | 5 | 6.5 | 5 | 6.5 | modifica |
| una-e-falsa-cassia-3 | 8 | 6.5 | 7.5 | 6 | coda |
| una-e-falsa-centocelle-3 | 6.5 | 7 | 6.5 | 6.5 | coda |
| una-e-falsa-cinecitta-2 | 5.5 | 7 | 6 | 6.5 | modifica |
| una-e-falsa-garbatella-2 | 5.5 | 7 | 6.5 | 6.5 | modifica |
| una-e-falsa-marconi-2 | 5 | 6.5 | 7 | 6.5 | modifica |
| una-e-falsa-marconi-3 | 7 | 6.5 | 8 | 6 | coda |
| una-e-falsa-montesacro-2 | 5.5 | 7 | 6 | 6 | modifica |
| una-e-falsa-montesacro-3 | 7 | 6.5 | 7 | 6 | coda |
| una-e-falsa-monteverde-1 | 5 | 7 | 7.5 | 7 | modifica |
| una-e-falsa-ostia-1 | 6 | 7 | 7 | 6 | modifica |
| una-e-falsa-pietralata-1 | 6.5 | 7 | 7.5 | 6.5 | coda |
| una-e-falsa-pietralata-3 | 7 | 7 | 7.5 | 6 | coda |
| una-e-falsa-primavalle-2 | 7.5 | 6.5 | 7.5 | 6 | coda |
| una-e-falsa-torre-angela-2 | 6.5 | 7 | 7.5 | 6.5 | coda |
| una-e-falsa-torre-angela-3 | 7 | 7 | 6.5 | 6 | coda |
| una-e-falsa-torrino-2 | 7 | 6.5 | 7 | 6 | coda |
| una-e-falsa-trieste-salario-1 | 7 | 6.5 | 8 | 6.5 | coda |
| una-e-falsa-trieste-salario-3 | 7 | 7 | 6 | 6.5 | coda |

Note: «Foglio» sono i voti del foglio «Voti dei reel · da vicino» del 17 novembre. Il voto «Reel» della macchina è dato dopo le correzioni di volume e coda, quello del foglio prima.

## Giorno 3, sera (23 novembre): piano di lancio

- **Decisioni di Riccardo lette** (33, tutte segnate «letto»): 30 approvati → confermati; 2 in modifica con la sua nota (Scritto qui Garbatella 03: domanda finale e immagini; Scritto qui Montesacro 01: nell'originale la voce sintetica dice «1900 quarono» invece di 1943, va rigenerata con l'anno in lettere). Registro: 42 confermati, 137 da confermare, 220 da modificare, 86 cestino. Script: `codice/decisioni_coda.py`.
- **Errore mio, corretto:** le 169 anteprime della coda avevano l'audio a 96 kHz con 64 kbit/s (loudnorm alza la frequenza e non l'avevo riportata a 48 kHz): suonavano male. Gli originali sono a posto. Rifatto l'audio di tutte dagli originali (48 kHz, 80 kbit/s, video copiato): `innesto/rifai_audio.py`; `prepara_coda.py` ora ha `-ar 48000`. La nota di Riccardo «l'audio si sente male» sul Dipinto qui di Centocelle (chiesa Dio Padre Misericordioso) veniva da questo: la scheda è tornata da confermare (versione 2, con avviso).
- **Piano di lancio** (`codice/lancio.py` → `lavoro/lancio.json`, pagina `coda/lancio.json`): lunedì 30 novembre si parte; i primi 4 giorni del calendario sono reel Quizzone, carosello Chi era?, reel Dipinto qui, carosello Il weekend (non c'è: riserva) = i 2 reel e 2 caroselli per account chiesti da Riccardo. Caroselli scelti per primi (pochi), storie mai ripetute nel lancio (regola dei 35 giorni). 59 caselle su 60 coperte; manca il secondo carosello di Prati. Reel: 6 confermati, 21 da approvare, 3 correzioni d'ufficio (Marconi Quizzone 2, Trieste-Salario Una è falsa 3, Torrino Una è falsa 2). Caroselli: 15 con reel già confermato, 14 con reel da approvare; i file non ci sono ancora (zip «caroselli-<quartiere>.zip» del 16 novembre); 9 di VIP e Scritto qui sono «probabili» (da verificare negli zip).
- **Pagina-coda:** nuova scheda «Lancio» con i 15 account e i 4 giorni, stato aggiornato dalle decisioni; i reel del lancio hanno l'etichetta «Lancio · giorno» e stanno in cima a «Da confermare». Versione `1795450354-2118`.
- **Collo di bottiglia trovato:** 57 reel hanno entrambi i voti sopra 6,5 ma sono fermi; 29 solo per la regola dei nomi («quartiere» in apertura), 23 per un fatto da verificare, 5 per note di Riccardo. Prati, Torrino e Aurelio sono gli account più scoperti per questo.

## Giorno 3, notte (23 novembre, 18-19:30): Il weekend e galleria dei caroselli

- **Caroselli nella coda.** Riccardo (18:12): «i caroselli non si swypano». Lo scorrimento del browser non funziona dentro l'app di Claude: la galleria ora si muove con lo swipe gestito dal codice, frecce ai lati, pallini e contatore; le strisce si caricano solo vicino allo schermo. La galleria è stata provata da sola su un iPhone simulato (swipe avanti e indietro, frecce, pagina che scorre in verticale), non dentro la pagina-coda. Pubblicato.
- **Indirizzi corretti** nei caroselli di Il weekend del 3/12: Teatro di Villa Torlonia (via Lazzaro Spallanzani 1/a), Palazzo dello Sport (piazzale dello Sport 1), Teatro Villa Pamphilj (largo 3 Giugno 1849, 1). Rifatti i caroselli di Trieste-Salario, Torrino e Monteverde.
- **Il weekend, reel di giovedì 10/12** (eventi del 12-13 dicembre): 8 reel per Prati, Trieste-Salario, Centocelle, Garbatella, Torrino, Monteverde, Aurelio, Cassia. Motore nuovo (`caroselli/weekend_reel.py`): scene animate in HTML fotografate a 25 fotogrammi al secondo, una lettura Gemini (Vindemiatrix) tagliata per scena con whisper, musiche VIP riusate, effetti dal magazzino, striscia rossa che scorre in basso per usare tutto lo schermo. Durate 29-38 s.
- **Revisori.** Primo giro: 6 in coda, Aurelio (Teatro Ghione considerato fuori quartiere, due spettacoli nello stesso teatro) e Cassia (tutto al Teatro Ciak) da modificare. Aurelio rifatto con «Caro mercato» da Snodo (via della Stazione Aurelia) e «Note di Cinema» all'Auditorium Albergotti; Cassia prima con il basket al PalaTiziano (bocciato: è al Flaminio), poi con «Antigoni», lo spettacolo degli abitanti del Municipio XV alla cooperativa Petroselli di via Inverigo, più il Teatro Ciak in una sola scheda. Alla fine tutti e 8 in coda, con «Esce gio 10/12».
- **Nuovo:** scheda della rubrica `rubriche/il-weekend.yaml`; `innesto/weekend_in_coda.py` (controlli, revisori, coda, registro). Codice in `claude/macchina-da-vicino-codice-4.md`. Le 8 voci sono nel magazzino (`voci/catalogo-il-weekend.csv`).
- **Spesa:** circa 0,21 € (voci 0,16, revisori 0,05). Settimana a 3,22 €; budget della macchina a novembre 4,00 € su 30.
- **Immagini degli eventi (20:20-21:00).** Riccardo: «vorrei che ci fossero i banner o elementi dell'evento stesso»; scelta: immagini ufficiali senza persone, con credito, e per gli altri la foto del luogo con licenza libera; poi «usa apify e scarica gli eventi». Apify (Facebook Events, 0,07 €) ha dato 2 locandine; altre 5 immagini ufficiali da RomaToday e dai siti degli organizzatori; 11 foto dei luoghi da Wikimedia Commons. Le foto con persone riconoscibili (artisti, attori) non si usano. Risultato: 12 eventi su 18 del 12-13 dicembre e 10 su 23 del 5-6 dicembre hanno un'immagine, con il credito sull'immagine e nella didascalia. Rifatti gli 8 reel e i 9 caroselli, ripubblicati in coda. Le foto di Commons sono nel magazzino (`immagini/catalogo-il-weekend.csv`); le 7 immagini ufficiali no, perché il magazzino è ancora pubblico: sono in `weekend/img/` della macchina, da caricare quando il magazzino diventa privato.
- **Restano** per le prime due settimane: le aperture dei quiz (correzioni d'ufficio di Marconi Quizzone 2, Trieste-Salario Una è falsa 1 e 3, Torrino Una è falsa 2), 6 caroselli (2 Dipinto qui, 3 Quizzone, 1 Una è falsa), 6 reel che mancano (sabato 12 di Prati, Torrino, Marconi, Aurelio, Primavalle; martedì 8 di Torrino), il ricontrollo degli eventi martedì 1/12 (per il 3/12) e martedì 8/12 (per il 10/12), gli zip del 16 novembre.

## Giorno 3, tardi (23 novembre, 22:07-23:00): eventi da Facebook

- **Da dove.** Riccardo ha salvato da Edge la pagina degli eventi di Facebook con l'intervallo di date (735 link, `weekend/fb/eventi-facebook-23nov.txt`). Tenuti i 176 dei due weekend (5-6 e 12-13 dicembre) e passati ad Apify (`alfalfa/facebook-events-scraper`, 0,49 €): 174 eventi con coordinate, locandina e descrizione. Assegnati agli account con `weekend/fb/assegna_fb.py` (zona più vicina entro 1,6 km): elenco in `weekend/fb/assegnati.tsv`. Attenzione: alcune coordinate di Facebook sono sbagliate (l'Ara Pacis messa al Pigneto, l'Isola Tiberina a Tor Vergata, il Collegio Nazareno a Tiburtino): l'indirizzo va sempre letto nella descrizione.
- **Reel nuovi del 10/12** (12-13 dicembre), tutti in coda con «Esce gio 10/12»:
  - **Pietralata:** baratto di Natale alla Stazione Tiburtina (sab 10-14) e «Spirito allegro» al Teatro della Visitazione (sab 21, 12 €, ridotto 10). Contenuto 6,5, reel 8. Il revisore aveva bloccato la frase «sabato e domenica» con due eventi del sabato: ora il codice dice solo «sabato 12» quando gli eventi sono tutti dello stesso giorno (voce e etichetta).
  - **Cinecittà:** Retake al Parco dei Fauni (sab 9:30), i Maniac al Chattanooga Saloon Appia (sab 21), «Natale insieme ai bambini», corteo di auto e moto con i regali per i bambini in ospedale dalle Capannelle (dom 9; regali nuovi in viale Spartaco 145 entro venerdì 11). Contenuto 7,5, reel 8.
  - **Montesacro:** Peso666, Shockproof e Dethroner al Defrag (sab 21:30, con tessera) e «Un attimo di vita», libro su Franco Califano alla libreria Sinestetica (dom 18:30, gratis su prenotazione). Contenuto 7, reel 7.
  - Al loro posto sono uscite dal calendario tre riserve, tornate libere: Una è falsa di Pietralata 2, Scritto qui di Cinecittà 04 (che era da correggere) e Scritto qui di Montesacro 05.
- **Carosello nuovo del 3/12** (5-6 dicembre): **Cinecittà**, con la camminata da Porta Furba ai murales di Torpignattara (dom 9:30, 16 €), «Il Pifferaio Magico» al Teatro Furio Camillo (dom 17) e la milonga del Tango Bar al Bar Coppi del Quadraro (dom 17:30, 10 €, soci). Sostituisce in calendario il Quizzone di Cinecittà 3, tornato riserva.
- **Corretto in tutti i caroselli del 5-6 dicembre:** nella scheda finale il biglietto rosso copriva la riga delle fonti; spostato in alto. Rifatte e ripubblicate le 10 strisce.
- **Immagini:** 8 locandine ufficiali senza persone (credito «Immagine: <organizzatore>»); di «Spirito allegro» solo il titolo, perché sotto c'è la foto degli attori. Scartate le locandine con persone riconoscibili (Califano, gli attori, i giocatori del torneo, i bambini del corteo): per il corteo c'è la foto del parcheggio delle Capannelle da Wikimedia Commons (Carlo Dani, CC BY-SA 4.0), messa nel magazzino. Le locandine ufficiali restano in `weekend/img/` della macchina finché il magazzino è pubblico.
- **Non fatti, per mancanza di eventi adatti:** reel di Primavalle (indirizzi del pub e del torneo di Selva Candida non trovati), Marconi, Torre Angela e Ostia (un solo evento ciascuno); caroselli del 5-6 di Aurelio, Marconi e Montesacro (un solo evento).
- **Codice:** `weekend/fb/` (link, coordinate, assegnazione, locandine), fonte «Facebook» nelle didascalie e per i revisori (con il link dell'evento), `innesto/weekend_fb_in_coda.py` (coda, strisce, calendario, registro).
- **Spesa:** 0,62 € (Apify 0,49, voci 0,10, revisori 0,03). Settimana a 3,91 €; budget della macchina a novembre circa 4,69 € su 30.
- **Pagina-coda:** versione `1795470930-2767`.

## Giorno 4 (24 novembre, 15:06-16:00): i caroselli delle prime due settimane

- **Richiesta di Riccardo (15:06):** usare il resto del piano del mese per la produzione pesante.
- **Buco trovato:** le 56 caselle di carosello del piano di lancio segnate «zip del 16/11» non avevano file (gli zip della chat dei caroselli non sono mai arrivati). La macchina li ha rifatti tutti e 56, dai testi e dalle immagini dei reel, e li ha messi in coda «da confermare» con «Esce <giorno> · carosello»:
  - **Chi era?**, 15, martedì 1/12: copertina con la targa, fino a 7 schede di storia con le frasi della voce, scheda finale con domanda e crediti.
  - **Il Quizzone** puntata 1, 7: giovedì 3/12 Montesacro, Aurelio, Cassia; lunedì 7/12 Pietralata, Centocelle, Ostia, Monteverde.
  - **Una è falsa** puntata 1, 5: sabato 5/12 Trieste-Salario, Pietralata, Garbatella, Primavalle; lunedì 7/12 Torre Angela.
  - **I VIP del quartiere**, 14, venerdì 11/12: copertina con l'aggancio del reel e «Chi è?», scheda col nome, fino a 6 schede di storia (foto del reel o cartello di testo), scheda finale con domanda e crediti; didascalia del reel adattata al carosello.
  - **Scritto qui**, 15, domenica 13/12: copertina con il luogo e la frase d'apertura, tre pagine di racconto (il testo della didascalia del reel) con le foto usate nel reel (solo autori presenti nei crediti del reel), scheda del libro con «dove lo dice il libro», domanda finale.
  - La regola dei nomi vale anche qui: «quartiere» davanti al nome nella prima riga per i sette account.
- **Primo giorno di Marconi e Cassia.** Lunedì 30/11 avevano due Una è falsa da correggere (apertura), quindi non pubblicabili. Cassia: al loro posto Scritto qui 02 «Quella notte a Saxa Rubra» (7 e 7), la Una è falsa 4 torna riserva. Marconi: Scritto qui 05 «Il principe della Marsiliana» (6,5 e 6,5) spostato dal 10/12 al 30/11; la Una è falsa 2 va al suo giorno, sabato 12/12, e va corretta entro allora; giovedì 10/12 resta vuoto.
- **Caselle vuote, errore mio corretto subito:** avevo coperto le 6 caselle vuote con reel di Dipinto qui rimasti fuori calendario, ma erano fuori apposta: i loro caroselli escono il 7-9/12 (regola dei 35 giorni). Annullato. Restano vuote 6 caselle: sabato 12/12 di Prati, Torrino, Aurelio, Primavalle; martedì 8/12 di Torrino; giovedì 10/12 di Marconi. Non ci sono riserve libere per questi account: servono reel corretti.
- **Correzioni:** copertina di Una è falsa con il nome giusto; frasi con abbreviazioni («Umberto D.», «a.C.») non più spezzate; «Unknown author» di Commons scritto «autore sconosciuto (pubblico dominio)»; regola dei nomi solo su parole intere (prima «la Cassia» diventava «lnel quartiere Cassia»).
- **Pagina-coda:** 280 schede. Era vicina al limite: tolte 38 anteprime orfane dei 19 quiz già decisi; ora 238,8 MiB su 256. Versione `1795530986-af5f`.
- **Magazzino:** 3 immagini di Wikimedia Commons usate nei VIP (Trieste-Salario, Aurelio, Torre Angela) con il catalogo, commit `6a8c2a1`.
- **Spesa:** nessuna (caroselli fatti in codice, immagini gratuite).
- **Codice:** `caroselli/racconto.py` (Chi era?, VIP, Scritto qui) e `innesto/racconti_in_coda.py` (coda, strisce, calendario, registro), in `claude/macchina-da-vicino-codice-5.md`.
- **Restano:**
  - 8 reel in calendario «da correggere (apertura)»: Prati 2/12, 4/12, 6/12, 8/12; Trieste-Salario 12/12; Cinecittà 8/12; Torrino 6/12; Marconi 12/12. Rifarli chiede il codice di ogni rubrica (per Chi era? è in `claude/chi-era-codice.md`, 8.000 righe; per i quiz in `claude/quiz-del-quartiere-codice-serie.md`) e una voce nuova per la prima frase. Provato un rattoppo diretto sul video dei quiz (nuova prima frase sopra il vecchio missaggio): non va, perché la musica nel missaggio non si ritrova nel file del magazzino.
  - Le locandine ufficiali degli eventi, finché il magazzino è pubblico.
  - Il ricontrollo degli eventi martedì 1/12 e martedì 8/12.

## Giorno 4, dopo (24 novembre, 16:10-16:30): terza settimana

- **Richiesta di Riccardo (16:10):** altro lavoro pesante nell'ultima ora del piano.
- **Regola dei nomi per Trieste-Salario, errore mio corretto:** nei caroselli scrivevo «quartiere Trieste», ma `dati/account.yaml` dice «quartieri Trieste e Salario». Corretto il codice e rifatti il Chi era? del 1/12 e lo Scritto qui del 13/12 (la targa e il Una è falsa del 5/12 erano già giusti).
- **9 caroselli della settimana 3**, in coda «da confermare» con «Esce … · carosello (settimana 3)» (il piano di lancio copre solo due settimane, quindi non sono nella scheda «Lancio»):
  - **Chi era?, martedì 15/12:** Trieste-Salario 3 (via di Priscilla), Garbatella 3 (via di Sant'Adautto), Monteverde 4 (via Francesco Daverio), Cassia 4 (via Fausta), Torre Angela 4 (viale Duilio Cambellotti). Sono storie i cui reel sono fermi per un «fatto da verificare»: nel carosello il fatto è corretto. Priscilla: «considerata la più antica immagine della Madonna con il Bambino» invece di «Natività». Commodilla: «una delle più antiche scritte in volgare». Daverio: muore nella battaglia per il Casino dei Quattro Venti di Villa Corsini (fonte: Wikipedia, voce Francesco Daverio). Fausta: «fatta uccidere, secondo le fonti antiche, dallo stesso Costantino». Torre Angela: testo invariato (il revisore lo trovava solo vago).
  - **Una è falsa, sabato 19/12:** Cassia 3 (Grottarossa, la tomba «di Ovidio», Saxa Rubra), Pietralata 2 (Sordi nella marana, il Cinema Lux, le vie dei minerali), Trieste-Salario 4 (Sedia del Diavolo), Centocelle 1 (Forte Prenestino, il nome, la «Dolce vita» a Tor de' Schiavi, confermata da L'Adige). Le carte sono trascritte dai reel e controllate sui fotogrammi. Nuove righe in `caroselli/dati/una-e-falsa.yaml`.
  - Restano senza Chi era? della settimana 3 Montesacro, Pietralata e Centocelle (le puntate 3 e 4 sono già nelle prime due settimane) e gli account le cui storie libere hanno voti sotto 6,5.
- **Codice:** `CORREZIONI_TESTO` in `caroselli/racconto.py`; `innesto/racconti_in_coda.py` legge la data di uscita dall'`info.json` del carosello quando non c'è una casella nel piano. Documento aggiornato: `claude/macchina-da-vicino-codice-5.md`.
- **Spesa:** nessuna. **Pagina-coda:** 289 schede, circa 244 MiB su 256, versione `1795533444-17fc`.

## Giorno 7 (27 novembre, 21:47-23:00): i fermi delle 5 pagine del 30 novembre

- **Richiesta di Riccardo (21:47):** «vogliamo continuare con la creazione di altri reels? Così portiamo avanti le rubriche.» Scelte: correggere i reel fermi delle 5 pagine che partono il 30/11 (Ostia, Prati, Monteverde, Garbatella, Centocelle); rubriche Chi era?, Scritto qui, quiz.
- **Chi era?, motore rimesso in piedi** in questa chat (come in `claude/macchina-da-vicino-codice-6.md`). Rifatti 6 reel con voce nuova:
  - Prati 2, 3, 5, 6: «Nel quartiere Prati c'è la via…» e domande finali nuove. Prati 3 corretto anche nel fatto: «catturato e decapitato sugli spalti: il suo corpo viene appeso a Monte Mario». Prati 6 accelerato del 5% (era 71 s).
  - Garbatella 3: «una delle più antiche scritte in volgare che conosciamo».
  - Monteverde 4: muore il 3 giugno 1849 nella battaglia per il Casino dei Quattro Venti di Villa Corsini; quasi nelle stesse ore cade Enrico Dandolo.
  - Revisori: tutti e 6 in coda (contenuto da 6,5 a 8, reel da 6,5 a 8). `innesto/rifatti27.py`.
- **Sbloccati 5 reel** fermi per un «fatto da verificare» che era un falso allarme (trascrizione o revisore), controllati su fotogrammi, audio e web: Una è falsa di Centocelle 1, Scritto qui Garbatella 04 (l'autrice Livia Ottomani), Ostia 04, Centocelle 05, Chi era? Centocelle 6 (la voce dice la domanda intera; la versione rifatta non serviva). `innesto/sblocca27.py`.
- **Didascalie:** tolta la riga «Carosello realizzato con l'IA…» da 29 caroselli (decisione del 26/11). Nella scheda finale dei reel di Chi era? resta in piccolo «Voce e video realizzati con l'IA da fonti aperte»: chiesto a Riccardo se togliere anche quella.
- **Decisioni di Riccardo lette (errore mio: dal 23/11 pomeriggio nessuna chat le aveva lette):** 78, segnate «letto». 67 approvate, 10 modifiche, 1 bocciata (VIP Ostia, Luca Serianni). Registro: 109 confermati, 188 da confermare, 221 da modificare, 87 nel cestino. Modifiche:
  - fatte oggi: caroselli Chi era? di Garbatella 4 (foto girata: raddrizzata anche nel magazzino, commit `c601eca`), Ostia 3, Primavalle 4 e Torrino 3 (domande nuove, `DOMANDE_NUOVE` in `caroselli/racconto.py`); Il weekend di Centocelle del 3/12 ripresentato (la locandina di Fra' era già stata aggiunta la sera del 23/11);
  - da fare: carosello Chi era? di Torre Angela 3 (schede 7 e 8 senza immagine: manca la mappa di via di Torrenova, Nominatim ha risposto 629), reel Chi era? di Primavalle 4 (domanda finale debole, serve una voce nuova) e di Torre Angela 3 («1317» letto male), Dipinto qui Montesacro Ponte Tazio (immagine «una macchia»), Scritto qui Torrino 02 («viale Pasteur» letto male).
- **Piano:** Prati mer 2/12 Dipinto qui Ponte Regina Margherita e ven 4/12 Chi era? Prati 5 (al posto di Scritto qui 04 e 05, fermi); Prati mar 8/12 Chi era? 6 e dom 6/12 Chi era? 2 ora da approvare; Prati resta vuoto solo sabato 12/12. Ostia ven 4/12: VIP Matteo Miceli al posto di Serianni. Le caselle dei reel prendono lo stato dal registro.
- **Pagina-coda:** tolte le schede dei 30 contenuti approvati il 23/11 e già presi in carico (nel piano restano «pronto»), per stare nel limite: 270 schede, circa 224 MiB su 256. Versione `1795816054-3c21`.
- **Magazzino:** 6 voci nuove e la mappa di via di Sant'Adautto con le Catacombe di Commodilla (commit `0ef9993`), foto della Garbatella raddrizzata (commit `c601eca`).
- **Non fatto:** Scritto qui e quiz. I loro motori non sono stati ricostruiti in questa chat: il codice è in 5 e più documenti e alcuni dati erano solo negli zip di novembre. Serve una chat dedicata (prima i quiz, che hanno più reel fermi).
- **Da sapere:** il piano dà a tutte le 15 pagine uscite dal 30/11, ma 10 pagine vanno online dopo (calendario di apertura in `claude/account-da-vicino-kit.md`): il piano va spostato per account.
- **Spesa:** 0,27 € (voci 0,23, revisori 0,04). Settimana 4,18 €; budget della macchina a novembre circa 4,96 € su 30.

## Giorno 8 (29 novembre, 21:22-22:35): le cose rimaste dal 27

Richiesta di Riccardo: «Sistema ora le altre cose», cioè i punti aperti del 27 novembre.

- **Piano per data di apertura:** ogni account ha `attivo_dal` (in `dati/account.yaml`) e «online dal» nel piano; i giorni prima dell'apertura sono chiusi (`chiusa`) e non contano. I contenuti liberati dai giorni chiusi sono andati a riempire caselle vuote o ferme, rispettando la rubrica dei giorni vicini e i 35 giorni tra reel e carosello della stessa storia. Copie: `lavoro/lancio-prima-aperture-29nov.json` e le altre `*-prima-29nov`.
- **Chi era?:** Primavalle 4 (domanda finale nuova, sulla Pineta Sacchetti) e Torre Angela 3 («un uomo, e non una suora»; anno letto per esteso) rifatti con voce nuova, passati dai revisori, in coda. Carosello di Torre Angela 3 rifatto. Mappe nuove nel magazzino (commit `3ef9286`).
- **Quiz (prima volta senza rimontare tutto il reel):** i 5 quiz fermi per la regola dei nomi sono corretti solo nell'apertura. La voce vecchia si toglie dalla base con Demucs (gratuito), la frase nuova si legge con la stessa voce, la scena d'apertura di Una è falsa si ridisegna dal codice (tavolo, tre dorsi, due righe), nel Quizzone si aggiunge «QUARTIERE» sopra il nome; dal primo stacco in poi il reel resta quello di prima. Fatti: Una è falsa Marconi 2, Torrino 2, Trieste-Salario 1 e 3 («Tre cose sui quartieri Trieste e Salario. Una è falsa.»), Il Quizzone Prati 2. Tutti e 5 passano i revisori e sono in coda «da confermare». Codice: `quizfix/apertura.py`, `quizfix/quizzone_apertura.py`, `innesto/quiz29.py`.
- **Piano:** Prati e Torrino sab 12/12 ora hanno il quiz corretto; Marconi sab 12/12 tiene Una è falsa 2 corretta; Cinecittà mar 8/12: Una è falsa Cinecittà 3 (già approvata) al posto di Scritto qui Cinecittà 5, fermo. Trieste-Salario 1 e 3 restano di riserva (i loro caroselli non sono nel piano).
- **Non fatto:** Scritto qui. Sette reel sono fermi solo per l'apertura senza «quartiere» (Cinecittà 2, 4, 5, Marconi 3, Prati 3, 4, 5): si possono correggere con lo stesso metodo dei quiz (voce della prima frase nuova sulla base senza voce, sottotitoli della prima frase ridisegnati), ma il motore di Scritto qui non è in questo ambiente. Gli altri fermi di Scritto qui hanno voti bassi o fatti da verificare. Il Quizzone Marconi 2 non è stato corretto: il suo carosello esce il 7/12, quindi il reel non può uscire prima di metà gennaio. Ponte Tazio (Dipinto qui) non è più nel piano.
- **Pagina-coda:** 279 schede, circa 234 MiB su 256. Versione `1795986897-b79e`.
- **Magazzino:** 5 voci dei quiz (commit `2b23889`).
- **Spesa:** circa 0,14 € (voci 0,10, revisori 0,04). Settimana 4,32 €; budget della macchina a novembre circa 5,10 € su 30.
- **Domanda ancora aperta a Riccardo:** togliere dal cartello finale di Chi era? la riga «Voce e video realizzati con l'IA da fonti aperte»?
