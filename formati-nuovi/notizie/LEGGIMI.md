# «Che è successo?» · le notizie del quartiere (dal 29/12/2026)

> **FERMO dal 29/12/2026, 19:16.** Riccardo ha visto i due stili («Dall'alto» e «La palina») e non gli piace nessuno dei due: «per il formato notizie aspetta». Nessun reel di notizie e nessuna attività di raccolta finché non sceglie uno stile nuovo con lui. I due stili restano qui solo come archivio: non si usano.


Riccardo, 29/12, 18:19 e 18:27: un reel che racconti **un paio di notizie della settimana del quartiere**; si parte con **tutte le pagine che escono**; un'attività programmata trova le notizie e scrive i testi.
**A che punto siamo:** la grafica è in attesa del sì di Riccardo. Finché non c'è, si scrivono **solo i testi**: nessuna voce, nessun video, niente nel pacco.

Attività: «Notizie di quartiere · testi». Ogni giro **due pagine**, quelle che dice `python3 notizie.py prossime` (la più indietro per prima). Ogni pagina torna circa una volta a settimana: un reel di notizie a settimana, non di più.

## Che cosa è una notizia per noi
Un cambiamento vero che chi abita lì può **vedere, usare o aspettare**: qualcosa che riapre, chiude, comincia, finisce, cambia strada, viene trovato, viene piantato, compie un traguardo. Successo negli ultimi 10 giorni, oppure che succede nei prossimi 14.
- **Sì:** cantieri, tram, bus e metro, parchi, scuole, biblioteche, mercati, piazze, scavi e restauri, botteghe storiche, sport del quartiere, animali e alberi, iniziative di chi ci abita, lavori che toccano la strada di casa.
- **No, mai:** cronaca nera, incidenti, processi, indagini; partiti, candidati, dichiarazioni di politici, polemiche; sanità di singole persone; minori; nomi di privati cittadini; accuse a negozi o società; pubblicità. Una decisione del Comune o del Municipio si racconta per quello che cambia, senza merito e senza colpa di nessuno. A Prati niente di giudiziario, neanche di striscio.
- Il posto è **nella zona della pagina** (`ricerca/pagine.json`, `ricerca.py dove "<quartiere>"`; con le coordinate `nuove/nuove.py dove <lat> <lon>`) e si dice con il suo quartiere preciso (`../NOMI-E-ZONE.md`).
- **Il cuore della notizia è il quartiere, non l'ente.** «Il Municipio ha approvato…» non è un gancio. «Il benzinaio chiuso da vent'anni ha riaperto. Senza benzina» sì.
- Meglio **una notizia bella che due così così**. Se in dieci giorni non è successo niente che meriti, si scrive la scheda con stato `nessuna notizia` e che cosa si è cercato: la pagina salta la settimana. Non si gonfia niente.

## Dove si cerca, in quest'ordine
1. **Chi fa la cosa**: Comune di Roma e romasitrasforma.it, Municipio, Roma Mobilità (anche «TM» in pdf), Atac, Astral, Anas, Acea, Soprintendenza e Musei Civici, Biblioteche di Roma, RomaNatura, scuole e università, società sportive, parrocchie, comitati di quartiere, associazioni.
2. **I giornali di zona**, come pista e come seconda fonte: Abitare a Roma, RomaToday, Il Faro Online, Canale Dieci, Roma H24, Il Messaggero, agenzie. Si prendono **i fatti, mai le frasi**; una notizia che esiste su un giornale solo, senza altra conferma, non entra. Niente pagine a pagamento, niente abbonamenti, niente giri intorno a un blocco.
3. Per ogni quartiere della zona: nome del quartiere + una parola («riapre», «inaugurato», «cantiere», «lavori», «chiusa», «parco», «biblioteca», «mercato», «metro», «scuola», «scavi», «alberi») + il mese. Poi le vie principali.

**Regole dei fatti:** quelle di `../ricerca/METODO.md` (due fonti aperte per notizia, ogni data controllata due volte, solo indirizzi usciti da WebSearch in questo giro, mai aggirare un blocco, Wikimedia solo con le API ufficiali). In più:
- **Le previsioni restano previsioni** («la fine dei lavori è prevista per dicembre»), con chi le ha dette e quando. Una data annunciata e già passata si controlla: è successo davvero?
- Se due fonti danno numeri o civici diversi, quel dettaglio non si dice.
- Tetto: **90 chiamate web per giro** in tutto (circa 40 per pagina e 10 per la verifica).

## La scheda: `schede/<aaaa-mm-gg>-<pagina>.json`
```json
{"id":"notizie-centocelle-2026-12-30","quartiere":"centocelle","scritta":"2026-12-30","vale_fino":"2027-01-12","stato":"testo pronto",
 "gancio":"la prima frase, quella detta nei primi 3 secondi",
 "gancio_schermo":["UN BENZINAIO","CHIUSO DA 20 ANNI","HA RIAPERTO."],
 "notizie":[{"titolo":"…","fatto":"3-5 frasi con i fatti in ordine","quartiere":"il quartiere preciso","luogo":"via o piazza","lat":41.8746,"lon":12.5680,
   "quando":"6 dicembre 2026","numeri":[{"grande":"20 ANNI","piccolo":"di abbandono"}],"che_cambia":"che cosa cambia per chi abita lì, una frase",
   "fonti":[{"nome":"Roma Mobilità","url":"https://…","data":"2026-12-18","tipo":"diretta","conferma":"…"}],"dubbi":""}],
 "testo":"tutto quello che dice la voce","domanda":"una domanda sola, sul loro quartiere?","didascalia":"…","verifica":"confermato"}
```
- `vale_fino`: il giorno dopo il quale il reel non si può più pubblicare così (di solito 10-14 giorni; meno se c'è una scadenza).
- `numeri`: da 2 a 4 per notizia, cortissimi: sono le scritte grandi. `lat`/`lon`: del posto vero, da una fonte aperta; se non ci sono, si lasciano vuoti e si scrive l'incrocio in `luogo`. Mai a occhio.
- `testo`: **100-135 parole**, frasi brevi, parlate, calme. Gancio (3-5 secondi) → la prima notizia fino al punto in cui viene voglia di sapere come va a finire → «ma prima segui la nostra pagina» → come va a finire e che cosa cambia → la seconda notizia → la domanda. Numeri scritti come si leggono. Il nome del luogo come in `NOMI-E-ZONE.md`.
- `domanda`: invita a raccontare che cosa è successo **da loro** (la via, la piazza, il portone).
- `didascalia`: gancio, le due notizie in due righe, la domanda, «Scrivilo nei commenti.», «Fonti: …» con i nomi di tutte le fonti, «Disegni: Quartieri News.», 3-5 hashtag. Mai dire come è stato fatto il contenuto.

## I passi del giro
1. `python3 notizie.py prossime` dice le due pagine, le loro zone e che cosa hanno già raccontato; `notizie.py prenota <pagina>` le blocca.
2. Si cercano almeno **6 piste** per pagina, si aprono le fonti delle migliori 3-4, si tengono le 2 più forti: prima la più sorprendente.
3. **Verifica separata**: un agente nuovo (strumento Agent) riceve solo la scheda e le regole dei fatti, riapre le fonti, controlla date, numeri, luogo e che la notizia non sia superata. `verifica`: «confermato», «confermato dopo la correzione: …» oppure «sbagliato: …» (la notizia si toglie). Se lo strumento non c'è, si rilegge tutto da capo.
4. `python3 notizie.py controlla <file>`: campi, parole, fonti, lunghezze. Poi `python3 notizie.py salva <file>` (push su main).
5. Se si è scoperta una fonte buona o una che non si apre, una riga in `FONTI.md`.

Quando la grafica avrà il sì: il reel si produce entro 2 giorni dal testo e si ricontrolla `vale_fino` prima di metterlo nel pacco.
