"""Chi era?, puntate 5 e 6 (17 novembre 2026): testi letti, aggancio, domanda finale, fonti lette."""
T3, HOOK, ASK, FONTI = {}, {}, {}, {}

# ---------------------------------------------------------------- Prati
T3["prati_5"] = ("A Prati c'è la via del ragazzo che ha fatto nascere la parola telescopio. È via Federico Cesi. Ma chi era? "
    "Federico Cesi nasce a Roma nel 1585, in una famiglia nobile. Nel 1603, a diciotto anni, fonda con tre amici un'accademia di scienze. "
    "La chiama Accademia dei Lincei: come la lince, che secondo la leggenda ha la vista più acuta di tutti. "
    "Nel 1611 fa entrare nell'accademia Galileo Galilei, e il 14 aprile offre un banchetto in suo onore. "
    "Quella sera un matematico greco, Giovanni Demisiani, propone un nome nuovo per il cannocchiale di Galileo: telescopio, dal greco, guardare lontano. "
    "Il nome resta. Cesi muore nel 1630, a quarantacinque anni. L'accademia che ha fondato da ragazzo, invece, esiste ancora. "
    "E tu, da via Federico Cesi, che cosa vorresti guardare da lontano?")
HOOK["prati_5"] = ["Il ragazzo che fece nascere", "la parola telescopio"]
ASK["prati_5"] = ["Che cosa vorresti", "guardare da lontano?"]
FONTI["prati_5"] = ("Nascita a Roma nel 1585, Accademia dei Lincei fondata nel 1603 con van Heeck, Stelluti e De Filiis, Galileo associato nel 1611, morte nel 1630: voce Federico Cesi (scienziato) (data/wiki/cesi.json). "
    "Lince dalla vista acuta (leggenda): voce Accademia Nazionale dei Lincei (data/wiki/lincei.json). Parola telescopio coniata da Giovanni Demisiani il 14 aprile 1611 al banchetto di Cesi per Galileo: voce Telescopio (data/wiki/telescopio.json). Via Federico Cesi a Prati: OpenStreetMap.")

T3["prati_6"] = ("A Prati c'è la via di un romano che ha sfidato Mozart. È via Muzio Clementi. Ma chi era? "
    "Muzio Clementi nasce a Roma nel 1752, figlio di un argentiere. Diventa pianista e compositore, e gira l'Europa. "
    "La vigilia di Natale del 1781, a Vienna, l'imperatore Giuseppe II organizza per i suoi ospiti un duello: Clementi contro Mozart, al pianoforte. "
    "Tutti e due improvvisano e suonano le loro musiche. Sono così bravi che l'imperatore dichiara la parità. "
    "Ma Mozart non la prende bene. Al padre scrive che Clementi suona bene, soprattutto con la mano destra. Ma come gusto e sentimento non vale un soldo: è solo un tecnico. "
    "Clementi va avanti per la sua strada. Scrive studi per pianoforte ancora oggi suonati, e costruisce pianoforti. "
    "Sulla sua tomba, in Inghilterra, scrivono: padre del pianoforte. E tu, in via Muzio Clementi, hai mai sentito suonare un pianoforte da una finestra?")
HOOK["prati_6"] = ["Il romano che sfidò Mozart", "al pianoforte"]
ASK["prati_6"] = ["Hai mai sentito un pianoforte", "da una finestra?"]
FONTI["prati_6"] = ("Nascita a Roma nel 1752 da un argentiere, duello con Mozart davanti a Giuseppe II il 24 dicembre 1781 finito in parità, lettera di Mozart al padre del 12 gennaio 1782 («semplicemente un tecnico»), "
    "Gradus ad Parnassum, costruttore di pianoforti, morte a Evesham e iscrizione «Padre del Pianoforte»: voce Muzio Clementi (data/wiki/clementi.json). Via Muzio Clementi a Prati: OpenStreetMap.")

# ---------------------------------------------------------------- Trieste-Salario
T3["trieste_5"] = ("Al Salario passa la strada da cui è entrato il nemico, dopo ottocento anni. È via Salaria. Ma che cosa vuol dire? "
    "È la via del sale. La tracciarono i Sabini, forse prima ancora che nascesse Roma, per andare a prendere il sale, che serviva a conservare il cibo. "
    "Nel 410, però, da questa strada arriva qualcos'altro. Alarico, re dei Visigoti, assedia Roma. "
    "Il 24 agosto i Goti entrano in città dalla Porta Salaria. Da ottocento anni, dai tempi di Brenno, nessun nemico era riuscito a prendere Roma. "
    "Il saccheggio dura tre giorni. Le ville dell'Aventino bruciano, ma Alarico ordina di risparmiare le chiese. "
    "La notizia sconvolge tutto l'impero. E la porta? Non c'è più: fu demolita nel 1921, per fare spazio a piazza Fiume. "
    "E tu, quando passi da piazza Fiume, ci pensi mai?")
HOOK["trieste_5"] = ["Da qui entrò il nemico,", "dopo ottocento anni"]
ASK["trieste_5"] = ["Quando passi da piazza Fiume,", "ci pensi mai?"]
FONTI["trieste_5"] = ("Via del sale tracciata dai Sabini: voce Via Salaria (data/wiki/viasalaria.json). Ingresso di Alarico dalla Porta Salaria il 24 agosto 410, Roma inespugnata dal sacco di Brenno di 800 anni prima, tre giorni di saccheggio, ville dell'Aventino incendiate, chiese risparmiate: voce Sacco di Roma (410) (data/wiki/sacco410.json). "
    "Porta demolita nel 1921 per piazza Fiume: voce Porta Salaria (data/wiki/portasalaria.json).")

T3["trieste_6"] = ("Al Trieste c'è la via di una donna che ha dato il nome a un parco, e a una pagina di storia. È via di Villa Ada. Ma chi era Ada? "
    "Era la moglie del conte Giuseppe Telfener. Nel 1878 il conte compra questa villa dalla famiglia reale, a un prezzo di favore, e la intitola a lei. "
    "Nel 1904 il re Vittorio Emanuele Terzo se la ricompra, e le cambia nome: Villa Savoia. "
    "Il re ci abita per decenni. E il 25 luglio 1943, dopo il voto del Gran Consiglio, convoca qui Mussolini. "
    "Mussolini entra nella villa da capo del governo. Ne esce in arresto, portato via in un'ambulanza. "
    "Nel 1957 la parte verso la Salaria diventa pubblica. E il nome che usiamo oggi è di nuovo quello di Ada: è il quarto parco pubblico di Roma. "
    "E tu, da quale ingresso entri a Villa Ada?")
HOOK["trieste_6"] = ["Ada, la donna che diede il nome", "alla villa del re"]
ASK["trieste_6"] = ["Da quale ingresso", "entri a Villa Ada?"]
FONTI["trieste_6"] = ("Vendita del 1878 al conte Giuseppe Telfener che la intitola alla moglie Ada, riacquisto di Vittorio Emanuele III nel 1904 e nome Villa Savoia fino al 1946, convocazione e arresto di Mussolini il 25 luglio 1943 dopo l'ordine del giorno Grandi, uscita in autoambulanza, "
    "parte pubblica dopo il contenzioso, quarto parco pubblico di Roma: voce Villa Ada (data/wiki/villaada.json). Via di Villa Ada al Trieste: OpenStreetMap.")

# ---------------------------------------------------------------- Montesacro
T3["montesacro_5"] = ("A Montesacro c'è un viale che porta il nome di una galleria, e di un uomo che non la vide finita. È viale Gottardo. Ma chi era? "
    "Il Gottardo è un passo delle Alpi svizzere. Sotto, nel 1872, comincia lo scavo di una galleria ferroviaria lunga quindici chilometri. "
    "L'appalto lo vince Louis Favre, figlio di un carpentiere di Ginevra, diventato ingegnere da autodidatta. "
    "Promette di finire in otto anni, e accetta una penale per ogni giorno di ritardo. Ma la roccia è più dura del previsto, e i lavori sono durissimi anche per gli operai. "
    "Il 19 luglio 1879 Favre muore d'infarto, durante un sopralluogo in cantiere. "
    "Sette mesi dopo cade l'ultimo diaframma di roccia tra le due metà del tunnel. E la compagnia ferroviaria fa causa ai suoi eredi, fino a rovinarli. "
    "E tu, da viale Gottardo, quale montagna vorresti attraversare?")
HOOK["montesacro_5"] = ["L'uomo che non vide finita", "la sua galleria"]
ASK["montesacro_5"] = ["Quale montagna", "vorresti attraversare?"]
FONTI["montesacro_5"] = ("Galleria del San Gottardo, lavori 1872-1882, 15 km, appalto all'impresa di Louis Favre, condizioni di lavoro pessime: voce Galleria ferroviaria del San Gottardo (data/wiki/gottardo.json). "
    "Figlio di un maestro carpentiere, ingegnere autodidatta, contratto del 1872 per otto anni con penale giornaliera, morte d'infarto il 19 luglio 1879 durante un sopralluogo, ultimo diaframma abbattuto il 29 febbraio 1880, causa della Compagnia agli eredi: voce Louis Favre (data/wiki/favre.json). Viale Gottardo a Montesacro: OpenStreetMap.")

T3["montesacro_6"] = ("A Montesacro c'è una piazza che ricorda una strada voluta da Napoleone. Che però lui non percorse mai. È piazza Sempione. Ma che cos'è il Sempione? "
    "È un passo delle Alpi, tra la Svizzera e l'Italia. Nel 1800 Napoleone Bonaparte decide di trasformare la vecchia mulattiera in una strada per le carrozze: "
    "il passaggio gli sembra più comodo del Gran San Bernardo. "
    "Nel maggio del 1805 si fa incoronare re d'Italia, e vuole tornare a Parigi proprio dal Sempione. Ma la strada non è pronta. "
    "Si inaugura solo il 9 ottobre 1805, con qualche mese di ritardo. E Napoleone, sul Sempione, non ci passerà mai. "
    "Un secolo dopo, nel 1906, sotto il passo si apre il traforo del Sempione: per settantasei anni, la galleria ferroviaria più lunga del mondo. "
    "E tu, piazza Sempione la attraversi di corsa, o ti fermi?")
HOOK["montesacro_6"] = ["La strada di Napoleone", "che lui non percorse mai"]
ASK["montesacro_6"] = ["Piazza Sempione: di corsa", "o ti fermi?"]
FONTI["montesacro_6"] = ("Decisione di Napoleone del 1800 di trasformare la mulattiera in strada carrozzabile, ritenuta più agevole del Gran San Bernardo, incoronazione a re d'Italia nel maggio 1805, inaugurazione in ritardo il 9 ottobre 1805, Napoleone non percorse mai il passo: voce Passo del Sempione (data/wiki/sempione.json). "
    "Traforo inaugurato il 19 maggio 1906, per 76 anni la galleria ferroviaria più lunga del mondo: voce Traforo del Sempione (data/wiki/trafsempione.json). Piazza Sempione a Montesacro: OpenStreetMap.")

# ---------------------------------------------------------------- Pietralata
T3["pietralata_5"] = ("Vicino a Pietralata c'è una via che porta il nome di un ponte. E il ponte, forse, quello di un'imperatrice. È via di Ponte Mammolo. Ma chi era Mammolo? "
    "Forse nessuno. Il ponte antico sull'Aniene si chiamava Pons Mammeus. Secondo un'ipotesi, per Giulia Mamea, la madre dell'imperatore Alessandro Severo, che lo avrebbe fatto restaurare. "
    "Secondo un'altra, il nome viene da marmoreus, perché il ponte era coperto di travertino. "
    "Di storie, questo ponte ne ha viste tante. Lo distrugge Totila, lo ricostruisce Narsete. Nel 1111, qui vicino, si incontrano l'imperatore Enrico Quinto e il papa. "
    "Nel 1849, durante l'assedio della Repubblica Romana, lo fanno saltare. Il ponte nuovo si costruisce quattrocento metri più a valle. "
    "Del vecchio restano i ruderi, su via degli Alberini, e sui suoi piloni oggi passa l'acquedotto dell'Acqua Marcia. "
    "E tu, li hai mai visti, i resti del vecchio Ponte Mammolo?")
HOOK["pietralata_5"] = ["Il ponte che forse porta", "il nome di un'imperatrice"]
ASK["pietralata_5"] = ["Hai mai visto i resti", "del vecchio Ponte Mammolo?"]
FONTI["pietralata_5"] = ("Pons Mammeus per il restauro di Giulia Mamea madre di Alessandro Severo, o da marmoreus, distruzione di Totila e ricostruzione di Narsete, incontro del 1111 tra Enrico V e Pasquale II sul ponte o nei pressi, ponte fatto saltare nel 1849 durante l'assedio della Repubblica Romana, nuovo ponte 400 metri più a valle (1853), "
    "ruderi su via degli Alberini con sopra l'acquedotto dell'Acqua Marcia: voce Ponte Mammolo (ponte) (data/wiki/pontemammolo.json). Giulia Mamea madre di Alessandro Severo: voce Giulia Mamea (data/wiki/mamea.json). Via di Ponte Mammolo, Municipio IV: OpenStreetMap.")

T3["pietralata_6"] = ("A Pietralata c'è la via di una dea che proteggeva gli schiavi liberati. È via Feronia. Ma chi era? "
    "Feronia era una dea dei popoli italici, protettrice dei boschi e dei raccolti. La pregavano i malati, e gli schiavi che erano riusciti a liberarsi. "
    "Il suo santuario più grande era un bosco sacro vicino a Capena, il Lucus Feroniae. Il suo culto arriva a Roma nel terzo secolo avanti Cristo, "
    "e Feronia ha un tempio anche in centro: nell'area sacra di Largo Argentina, il tempio che oggi chiamiamo tempio C. "
    "Il mito racconta che era la madre di Erilo, e che gli aveva procurato tre corpi e tre anime. Così, quando il re Evandro lo affrontò, dovette ucciderlo tre volte. "
    "A Pietralata, insieme a Feronia, ci sono le vie di molte altre divinità romane e greche. "
    "E tu, quale dio vorresti come vicino di casa?")
HOOK["pietralata_6"] = ["La dea degli schiavi", "che si erano liberati"]
ASK["pietralata_6"] = ["Quale dio vorresti", "come vicino di casa?"]
FONTI["pietralata_6"] = ("Dea italica dei boschi e delle messi, celebrata dai malati e dagli schiavi liberati, culto a Roma dal III secolo a.C., santuario principale al Lucus Feroniae presso Capena, tempio C di largo di Torre Argentina, madre di Erilo con tre corpi e tre anime ucciso tre volte da Evandro: voce Feronia (data/wiki/feronia.json). "
    "Vie dedicate a divinità della mitologia romana e greca a Pietralata: voce Pietralata (data/wiki/pietralata_q.json). Via Feronia, Municipio IV: OpenStreetMap.")

# ---------------------------------------------------------------- Centocelle
T3["centocelle_5"] = ("A Centocelle c'è una via che costeggia il primo aeroporto d'Italia. È via di Centocelle. Ma chi è passato di qui? "
    "Uno degli uomini che hanno inventato l'aereo. Il 15 aprile 1909, su questi prati, Wilbur Wright comincia le sue dimostrazioni con il Flyer, "
    "il primo velivolo a motore più pesante dell'aria che abbia mai volato. Con lui ci sono folle di personaggi importanti, venuti a vederlo. "
    "Wright qui insegna a volare al primo pilota italiano, l'ufficiale di marina Mario Calderara. È la prima scuola di volo d'Italia. "
    "Il 24 aprile, a Centocelle, si gira anche un film su di lui e sulla sua macchina volante. "
    "Il campo diventa il primo aeroporto italiano: nel 1920 da qui parte il raid Roma-Tokyo. Oggi, al posto delle piste, c'è il parco archeologico di Centocelle. "
    "E tu, se da qui potessi decollare, dove andresti?")
HOOK["centocelle_5"] = ["Qui ha volato l'uomo", "che ha inventato l'aereo"]
ASK["centocelle_5"] = ["Se da qui potessi decollare,", "dove andresti?"]
FONTI["centocelle_5"] = ("Dimostrazioni di Wilbur Wright dal 15 aprile 1909 con il Flyer, primo velivolo a motore più pesante dell'aria, primo pilota italiano Mario Calderara della Regia Marina, prima scuola di volo, primo aeroporto italiano, raid Roma-Tokyo del 1920, parco archeologico di Centocelle: voce Aeroporto di Roma-Centocelle (data/wiki/centocelle_aer.json). "
    "Folle di personaggi influenti, film «Wilbur Wright und seine Flugmaschine» girato a Centocelle il 24 aprile 1909: voce Fratelli Wright (data/wiki/wwright.json). Via di Centocelle lungo il parco: OpenStreetMap.")

T3["centocelle_6"] = ("A Centocelle passa la strada di un oracolo, dove il futuro lo pescava un bambino. È via Prenestina. Ma da dove viene il nome? "
    "All'inizio si chiamava via Gabina, perché arrivava solo fino a Gabii. Poi fu allungata fino a Praeneste, l'odierna Palestrina, e prese il nome che ha ancora oggi. "
    "Uscendo da Porta Maggiore, passa vicino a Villa Gordiani e va avanti fino a oltre Fiuggi. "
    "A Praeneste sorgeva un santuario enorme, dedicato alla Fortuna Primigenia. Arrivavano fedeli da ogni parte, per chiedere un responso alla dea. "
    "Le risposte erano incise su tavolette, le sorti. Ma i fedeli non potevano toccarle: a estrarle era un bambino, "
    "che rappresentava Giove bambino, molto venerato dalle madri di Praeneste. "
    "E tu, se lungo la Prenestina potessi chiedere qualcosa alla Fortuna, che cosa chiederesti?")
HOOK["centocelle_6"] = ["La strada dell'oracolo", "dove il futuro lo pescava un bambino"]
ASK["centocelle_6"] = ["Che cosa chiederesti", "alla Fortuna?"]
FONTI["centocelle_6"] = ("Antico nome via Gabina, prolungamento verso Praeneste (Palestrina), uscita da Porta Maggiore, passaggio presso Villa Gordiani, fine oltre Fiuggi: voce Via Prenestina (data/wiki/prenestina.json). "
    "Santuario della Fortuna Primigenia, oracolo con le sortes incise su tavolette estratte da un bambino che simboleggiava Iupiter Puer, venerato dalle madri di Preneste: voce Santuario della Fortuna Primigenia (data/wiki/fortuna.json). Via Prenestina a Centocelle: OpenStreetMap.")

# ---------------------------------------------------------------- Torre Angela
T3["torreangela_5"] = ("A Torre Angela c'è la via di un castello comprato all'asta, dopo un processo famoso. È via di Torrenova. Ma da dove viene il nome? "
    "Dalla tenuta di Torrenova, sulla Casilina. Nel 1562 la compra la famiglia Cenci, e Francesco Cenci la ingrandisce fino a oltre millesettecento ettari. "
    "Poi Francesco viene assassinato, e del delitto sono accusati i suoi familiari. Dopo l'esecuzione di Beatrice Cenci, nel 1599, i loro beni vengono confiscati e messi all'asta. "
    "Torrenova la compra Gian Francesco Aldobrandini, parente proprio di papa Clemente Ottavo, che aveva voluto la condanna. "
    "Attorno alla vecchia torre fa costruire un castello merlato, e una chiesa. Ma se lo gode poco. Parte per combattere contro i Turchi, in Ungheria, e lì muore nel 1601. "
    "E tu, passando da via di Torrenova, hai mai notato le merlature del castello?")
HOOK["torreangela_5"] = ["Il castello comprato all'asta", "dopo il processo ai Cenci"]
ASK["torreangela_5"] = ["Hai mai notato le merlature", "del castello?"]
FONTI["torreangela_5"] = ("Tenuta venduta nel 1562 a Cristoforo Cenci, ampliata da Francesco Cenci fino a 925 rubbia (oltre 1700 ettari) nel 1600, assassinio di Francesco e accusa ai familiari, esecuzione dell'11 settembre 1599, confisca e vendita all'asta, acquisto di Gian Francesco Aldobrandini parente di Clemente VIII che aveva decretato la condanna, "
    "castello merlato e chiesa di San Clemente, morte in Ungheria contro i Turchi il 17 settembre 1601: voce Castello di Torrenova (data/wiki/torrenova.json). Via di Torrenova, Municipio VI: OpenStreetMap.")

T3["torreangela_6"] = ("A Torre Angela c'è la via di un ragazzo che volò troppo in alto. È via Icaro. Ma chi era? "
    "Nel mito greco, Icaro è il figlio di Dedalo, l'architetto che a Creta aveva costruito il labirinto del Minotauro. "
    "Il re Minosse, perché non ne svelino i segreti, li rinchiude tutti e due nel labirinto. "
    "Per scappare, Dedalo costruisce delle ali di penne, e le attacca ai loro corpi con la cera. Raccomanda al figlio di non volare troppo in alto. "
    "Ma Icaro si fa prendere dall'ebbrezza del volo, e si avvicina al sole. Il calore scioglie la cera, e il ragazzo cade in mare. "
    "Dedalo arriva in Sicilia, e lì dedica un tempio ad Apollo, in memoria del figlio. "
    "A Torre Angela, a pochi passi da via Icaro, c'è anche via Dedalo: padre e figlio, di nuovo vicini. "
    "E tu, da quale punto di Torre Angela ti piacerebbe volare?")
HOOK["torreangela_6"] = ["Il ragazzo che volò", "troppo vicino al sole"]
ASK["torreangela_6"] = ["Da dove ti piacerebbe", "volare?"]
FONTI["torreangela_6"] = ("Icaro figlio di Dedalo, labirinto costruito per Minosse, prigionia nel labirinto, ali di penne attaccate con la cera, avvertimento del padre, volo vicino al sole, caduta in mare, tempio di Dedalo ad Apollo in Sicilia: voce Icaro (data/wiki/icaro.json). "
    "Via Icaro e via Dedalo vicine, a Torre Angela, Municipio VI: OpenStreetMap (Nominatim).")

# ---------------------------------------------------------------- Cinecittà
T3["cinecitta_5"] = ("A Cinecittà c'è la via di un console che deve il nome a un uccello. È via Marco Valerio Corvo. Ma chi era? "
    "Siamo nel 349 avanti Cristo. Roma combatte contro i Galli, e un guerriero gigantesco sfida i Romani a duello. "
    "Si fa avanti un giovane tribuno militare, Marco Valerio. La tradizione racconta che vinse con l'aiuto di un corvo. "
    "Da quel giorno lo chiamano Corvo. L'anno dopo, a soli ventitré anni, è eletto console. "
    "Sarà console sei volte e due volte dittatore, e vincerà anche i Sanniti, in Campania. "
    "Augusto, secoli dopo, mette la sua statua nel proprio atrio, insieme a quelle degli eroi di Roma. "
    "E Valerio? Si ritira in campagna, e muore coltivando la sua terra, a cento anni. "
    "E tu, in via Marco Valerio Corvo, li hai mai visti i corvi?")
HOOK["cinecitta_5"] = ["Il console che deve il nome", "a un corvo"]
ASK["cinecitta_5"] = ["Li hai mai visti,", "i corvi?"]
FONTI["cinecitta_5"] = ("Tribuno militare nel 349 a.C. contro i Galli, duello vinto con l'aiuto di un corvo e cognomen Corvus, console a 23 anni nel 348 a.C., sei volte console e due volte dittatore, vittorie sui Sanniti in Campania (prima guerra sannitica), statua nell'atrio di Augusto, morte in campagna a 100 anni: "
    "voce Marco Valerio Corvo (data/wiki/corvo.json). Via Marco Valerio Corvo, quartiere Appio Claudio, Municipio VII: OpenStreetMap.")

T3["cinecitta_6"] = ("A Cinecittà c'è la via di un generale che fece perdere a Roma tre legioni. È via Quintilio Varo. Ma chi era? "
    "Publio Quintilio Varo è un uomo di fiducia di Augusto: è stato governatore in Africa e in Siria. "
    "Nel 7 dopo Cristo Augusto lo manda in Germania, per portare le leggi e le istituzioni di Roma tra il Reno e l'Elba. "
    "Varo si fida di Arminio, un principe dei Cherusci che comanda la cavalleria alleata. Ma Arminio lo tradisce. "
    "Nel settembre del 9, nella foresta di Teutoburgo, i Germani attaccano. Tre legioni vengono annientate. Varo, sconfitto, si toglie la vita. "
    "Svetonio racconta che quella sconfitta diventò un incubo per Augusto. Anche nel sonno ripeteva: Varo, Varo, rendimi le legioni! "
    "E tu, se potessi farti restituire qualcosa, che cosa sceglieresti?")
HOOK["cinecitta_6"] = ["Il generale che fece perdere", "tre legioni a Roma"]
ASK["cinecitta_6"] = ["Che cosa ti faresti", "restituire?"]
FONTI["cinecitta_6"] = ("Proconsole in Africa e legato in Siria, governatore in Germania nel 7 d.C., inganno di Arminio principe dei Cherusci a capo della cavalleria ausiliaria, sconfitta di Teutoburgo tra il 9 e l'11 settembre del 9 d.C. con tre legioni annientate, suicidio di Varo, "
    "Svetonio e il lamento «Vare, Vare, redde mihi legiones!»: voce Publio Quintilio Varo (data/wiki/varo.json). Diritto e istituzioni romane tra Reno ed Elba: voce Battaglia della foresta di Teutoburgo (data/wiki/teutoburgo.json). Via Quintilio Varo, Municipio VII: OpenStreetMap.")

# ---------------------------------------------------------------- Garbatella
T3["garbatella_5"] = ("Tra Garbatella e Tor Marancia c'è una via che era la strada dei pellegrini. È via delle Sette Chiese. Ma quali sono le sette chiese? "
    "Sono le quattro basiliche maggiori di Roma, più San Lorenzo, Santa Croce e San Sebastiano. "
    "Il giro si faceva già nel Medioevo. Nel Cinquecento lo rilancia san Filippo Neri, e dal 1552 diventa sempre più popolare. "
    "È un anello di circa venti chilometri. All'inizio ci voleva un giorno intero, poi lo si divise in due giornate. "
    "Questa via, che un tempo si chiamava via Paradisi, era un pezzo del percorso: collega San Paolo, sull'Ostiense, a San Sebastiano, sull'Appia, "
    "passando tra le catacombe di Commodilla, di Domitilla e di San Callisto. Ancora oggi, due volte l'anno, il giro si rifà di notte. "
    "E tu, quante delle sette chiese hai visto?")
HOOK["garbatella_5"] = ["La strada dei pellegrini,", "venti chilometri a piedi"]
ASK["garbatella_5"] = ["Quante delle sette chiese", "hai visto?"]
FONTI["garbatella_5"] = ("Giro delle Sette Chiese: pellegrinaggio dal Medioevo, rivitalizzato da san Filippo Neri nel XVI secolo, anello di circa 20 km fra le quattro basiliche papali e San Lorenzo, Santa Croce, San Sebastiano, un giorno poi due giornate, via delle Sette Chiese già via Paradisi tra San Paolo e San Sebastiano con le catacombe di Commodilla, Domitilla e San Callisto, "
    "fervore dal 1552, giro notturno due volte l'anno: voce Giro delle Sette Chiese (data/wiki/settechiese.json). Via delle Sette Chiese tra Garbatella e Tor Marancia, Municipio VIII: OpenStreetMap.")

T3["garbatella_6"] = ("Alla Garbatella c'è la via di un uomo che cominciò a scrivere la storia della sua città a vent'anni, e la consegnò a settanta. È via Caffaro. Ma chi era? "
    "Caffaro nasce verso il 1080, vicino a Genova. "
    "Il primo agosto del 1100, appena ventenne, si imbarca con i Genovesi per la Terrasanta, dove i crociati hanno appena conquistato Gerusalemme. "
    "E comincia ad annotare tutto: i fatti a cui assiste, e i nomi dei consoli della sua città. Lo fa di sua iniziativa, per mezzo secolo. "
    "Nel 1152, a più di settant'anni, porta il manoscritto ai consoli. Loro lo fanno ricopiare da un notaio, e lo conservano nell'archivio del Comune. "
    "Così i suoi Annali diventano la cronaca ufficiale di Genova: uno dei primi libri di storia scritti da un laico. "
    "E tu, se scrivessi gli annali della Garbatella, che cosa ci metteresti per primo?")
HOOK["garbatella_6"] = ["Cominciò a scrivere a vent'anni,", "consegnò il libro a settanta"]
ASK["garbatella_6"] = ["Che cosa metteresti per primo", "negli annali della Garbatella?"]
FONTI["garbatella_6"] = ("Nascita verso il 1080, generale, politico, crociato e diplomatico, imbarco del 1° agosto 1100 appena ventenne con la spedizione genovese in Terrasanta, annotazioni dei fatti e dei nomi dei consoli dall'età di vent'anni, scrittura di sua iniziativa, manoscritto presentato nel 1152 a oltre settant'anni al Consiglio dei consoli, "
    "trascrizione del notaio Guglielmo de Columba e conservazione nell'archivio pubblico, cronaca ufficiale della Repubblica, uno dei primi esempi di annalistica di un laico: voce Caffaro di Rustico da Caschifellone (data/wiki/caffaro.json). Via Caffaro alla Garbatella, Municipio VIII: OpenStreetMap.")

# ---------------------------------------------------------------- Torrino / EUR
T3["torrino_5"] = ("All'EUR c'è un viale che porta il nome di un mare, e di un re che ci si gettò dentro. È viale Egeo. Ma chi era? "
    "Nel mito greco, Egeo è il re di Atene. Ogni anno la città deve mandare a Creta sette ragazzi e sette ragazze, da sacrificare al Minotauro. "
    "Suo figlio Teseo parte per uccidere il mostro. Il padre gli chiede una cosa sola: se vinci, al ritorno issa le vele bianche. "
    "Teseo uccide il Minotauro, con l'aiuto di Arianna. Ma sulla via del ritorno si dimentica delle vele. "
    "Egeo vede avvicinarsi una nave con le vele nere. Crede che il figlio sia morto, e si getta in mare. "
    "Da allora, quel mare si chiama mar Egeo. "
    "E tu, su viale Egeo, di che colore metteresti le vele?")
HOOK["torrino_5"] = ["Il re che diede il nome", "a un mare"]
ASK["torrino_5"] = ["Di che colore", "metteresti le vele?"]
FONTI["torrino_5"] = ("Egeo re di Atene, tributo di sette giovani e sette fanciulle al Minotauro, Teseo e Arianna, accordo delle vele bianche, dimenticanza di Teseo, vele nere, Egeo che si getta in mare, nome del mar Egeo: voce Egeo (data/wiki/egeo.json). Viale Egeo all'EUR, Municipio IX: OpenStreetMap.")

T3["torrino_6"] = ("All'EUR c'è la via di un re che conquistò Babilonia, e lasciò un messaggio su un cilindro d'argilla. È via Ciro il Grande. Ma chi era? "
    "Ciro Secondo è il re di Persia che, nel sesto secolo avanti Cristo, unisce le tribù iraniche e costruisce un impero enorme. "
    "Nel 539 avanti Cristo prende Babilonia senza combattere, con un'abile propaganda. "
    "Per farsi accettare dai nuovi sudditi, fa scrivere un testo su un cilindro d'argilla, che viene sepolto nelle fondamenta di un edificio. "
    "Il cilindro lo ritrovano tra le rovine di Babilonia nel 1879. Oggi è al British Museum, a Londra. "
    "Di lui si ricorda il rispetto per i costumi e le religioni dei popoli conquistati. "
    "Muore nel 530 avanti Cristo, combattendo contro la regina Tomiri, ed è sepolto in una tomba di pietra a Pasargade. "
    "E tu, che messaggio lasceresti, a chi verrà dopo di te?")
HOOK["torrino_6"] = ["Il re che lasciò un messaggio", "in un cilindro d'argilla"]
ASK["torrino_6"] = ["Che messaggio lasceresti", "a chi verrà dopo?"]
FONTI["torrino_6"] = ("Ciro II unifica le tribù iraniche, conquista Babilonia nel 539 a.C. senza combattere con un'abile propaganda, rispetto dei costumi e delle religioni, morte nel 530 a.C. contro i massageti della regina Tomiri, tomba a Pasargade: voce Ciro II di Persia (data/wiki/ciro.json). "
    "Cilindro deposto come deposito di fondazione dopo la conquista del 539 a.C., per guadagnare il favore dei sudditi, scoperto nel 1879 a Babilonia, al British Museum: voce Cilindro di Ciro (data/wiki/cilindro.json). Via Ciro il Grande all'EUR, Municipio IX: OpenStreetMap.")

# ---------------------------------------------------------------- Ostia
T3["ostia_5"] = ("A Ostia c'è una piazza dedicata agli uomini che hanno fatto nascere il Lido. È piazza dei Ravennati. Ma chi erano? "
    "Erano braccianti della Romagna, rimasti senza lavoro per la crisi delle risaie. A Ravenna fondano un'associazione: la prima cooperativa di braccianti d'Italia. "
    "Nel 1884 vincono l'appalto per bonificare la costa di Roma. Partono in quattrocentoventi, uomini tra i diciotto e i trent'anni, guidati da Federico Bazzini. "
    "Quando arrivano, trovano solo acquitrini, pozzanghere e capanne con il tetto di paglia. E la malaria, che tra i braccianti uccide uno su cinque. "
    "Si stabiliscono a Ostia Antica con le famiglie, e cominciano a scavare canali e a prosciugare paludi. Dove c'erano le paludi, oggi c'è Ostia. "
    "E tu, quando passi da piazza dei Ravennati, ci pensi che lì c'era una palude?")
HOOK["ostia_5"] = ["Senza di loro", "il Lido non esisterebbe"]
ASK["ostia_5"] = ["Ci pensi che lì", "c'era una palude?"]
FONTI["ostia_5"] = ("Braccianti ravennati senza lavoro per la crisi delle risaie, Associazione generale degli operai braccianti del Comune di Ravenna prima cooperativa di braccianti, appalto del 1884, missione di 420 uomini tra i 18 e i 30 anni guidata da Federico Bazzini, acquitrini, pozzanghere e tetti di paglia, mortalità per malaria del 20%, insediamento a Ostia Antica con le famiglie: "
    "voce Ostia (Roma) (data/wiki/lido.json). Piazza dei Ravennati a Ostia Levante, Municipio X: OpenStreetMap.")

T3["ostia_6"] = ("A Ostia c'è il lungomare del primo romano che vinse una battaglia in mare. È lungomare Duilio. Ma chi era? "
    "Gaio Duilio è console nel 260 avanti Cristo, durante la prima guerra punica. Cartagine domina il mare, e i Romani sanno combattere solo sulla terraferma. "
    "Allora Duilio fa montare su ogni nave un ponte mobile con degli uncini: lo chiamano corvo. "
    "A Milazzo, quando le flotte si avvicinano, i corvi si calano sulle navi nemiche e le agganciano. I Romani passano sui ponti, e la battaglia diventa un corpo a corpo, come a terra. "
    "Cartagine perde. Duilio ottiene il trionfo, e nel Foro gli dedicano una colonna costruita con i rostri delle navi nemiche. "
    "La colonna è perduta: nel Cinquecento ne ritrovano solo la base, con l'iscrizione. "
    "E tu, dal lungomare Duilio, quante navi vedi passare?")
HOOK["ostia_6"] = ["Il primo romano", "che vinse in mare"]
ASK["ostia_6"] = ["Quante navi", "vedi passare?"]
FONTI["ostia_6"] = ("Console nel 260 a.C., ponte mobile con uncini detto corvo su ogni nave, battaglia di Milazzo trasformata in corpo a corpo, primo romano a vincere in mare, trionfo e colonna nel Foro: voce Gaio Duilio (data/wiki/duilio.json). "
    "Colonna realizzata con i rostri delle navi nemiche, dispersa, base ritrovata nel XVI secolo con l'iscrizione: voce Colonna Duilia (data/wiki/colrostrata.json). Lungomare Duilio a Ostia Levante, Municipio X: OpenStreetMap.")

# ---------------------------------------------------------------- Marconi
T3["marconi_5"] = ("A Marconi c'è la via dell'uomo che inventò la prima macchina per scrivere, senza che nessuno glielo riconoscesse. È via Giuseppe Ravizza. Ma chi era? "
    "Giuseppe Ravizza nasce a Novara nel 1811. Si laurea in legge controvoglia, per accontentare il suo tutore. "
    "Ma la toga non la indossa quasi mai: poco più che ventenne, si mette a studiare come scrivere a macchina. "
    "Nel 1837 costruisce il primo prototipo, con i tasti di un pianoforte. Per questo lo chiama cembalo scrivano. "
    "Nel 1855 lo brevetta. L'anno dopo lo presenta all'esposizione di Torino, e vince la medaglia d'oro. "
    "Lo mette in vendita a duecento lire, ma lo comprano in pochi. E finché è vivo, nessuno gli riconosce di essere arrivato per primo. "
    "E tu, in via Ravizza, scrivi ancora qualcosa a mano?")
HOOK["marconi_5"] = ["La prima macchina per scrivere", "aveva i tasti di un pianoforte"]
ASK["marconi_5"] = ["Scrivi ancora", "qualcosa a mano?"]
FONTI["marconi_5"] = ("Nascita a Novara nel 1811, prima macchina per scrivere, laurea in legge controvoglia per il tutore, studio della scrittura a macchina poco più che ventenne, primo prototipo del 1837 con tasti di pianoforte detto cembalo scrivano, brevetto del 1855, medaglia d'oro all'Esposizione di Torino del 1856, prezzo di 200 lire e pochi acquirenti, priorità mai riconosciuta in vita: "
    "voce Giuseppe Ravizza (data/wiki/ravizza.json) e voce Cembalo scrivano (data/wiki/cembalo.json). Via Giuseppe Ravizza, Municipio XI: OpenStreetMap.")

T3["marconi_6"] = ("Alla Magliana c'è una via che porta a un castello dei papi. È via della Magliana. Ma che cosa c'era, alla Magliana? "
    "Un castello vicino al Tevere. Nell'undicesimo secolo appartiene al monastero di Santa Cecilia, in Trastevere. "
    "Poi i papi lo trasformano nella loro residenza di campagna. Sisto Quarto e Innocenzo Ottavo lo ricostruiscono, e Giulio Secondo chiama Giuliano da Sangallo per un palazzetto con il porticato. "
    "Ma il momento d'oro arriva con Leone Decimo, il papa Medici. Ci fa lavorare Bramante e Michelangelo, e la villa diventa un luogo di incontri letterari, concerti e spettacoli. "
    "Gli allievi di Raffaello affrescano la cappella: il loro Dio Padre benedicente oggi è al Louvre, a Parigi. "
    "Il castello c'è ancora, in via Luigi Ercole Morselli. E tu, sapevi che alla Magliana venivano in villeggiatura i papi?")
HOOK["marconi_6"] = ["Alla Magliana", "venivano in villeggiatura i papi"]
ASK["marconi_6"] = ["Sapevi che qui venivano", "in villeggiatura i papi?"]
FONTI["marconi_6"] = ("Castello della Magliana in via Luigi Ercole Morselli 13, possedimento del monastero di Santa Cecilia nell'XI secolo, residenza di campagna dei papi, lavori di Sisto IV e Innocenzo VIII, palazzetto di Giuliano da Sangallo per Giulio II, splendore con Leone X che vi chiamò Bramante e Michelangelo e vi tenne incontri letterari, concerti e spettacoli, "
    "Eterno Padre benedicente degli allievi di Raffaello oggi al Louvre: voce Castello della Magliana (data/wiki/magliana.json). Via della Magliana, Municipio XI: OpenStreetMap.")

# ---------------------------------------------------------------- Monteverde
T3["monteverde_5"] = ("A Monteverde c'è la via di un ragazzo di quattordici anni che ha dato il nome a una porta di Roma. È via di San Pancrazio. Ma chi era? "
    "Pancrazio nasce nel 289 in Frigia, nell'attuale Turchia. Rimasto orfano, lo zio lo porta a Roma, dove tutti e due diventano cristiani. "
    "Nel 303 l'imperatore Diocleziano scatena la persecuzione. Pancrazio rifiuta di offrire incenso agli dèi, e il 12 maggio del 304 viene ucciso sulla via Aurelia. "
    "Ha circa quattordici anni. La sua fama corre così in fretta che già nel sesto secolo la vicina Porta Aurelia cambia nome: diventa Porta San Pancrazio. "
    "Sulla sua tomba papa Simmaco costruisce una basilica, che c'è ancora, accanto a Villa Pamphilj. "
    "E tu, sei mai entrato nella basilica di San Pancrazio?")
HOOK["monteverde_5"] = ["Un ragazzo di quattordici anni", "che ha dato il nome a una porta"]
ASK["monteverde_5"] = ["Sei mai entrato", "in San Pancrazio?"]
FONTI["monteverde_5"] = ("Nascita in Frigia nel 289, orfano affidato allo zio Dionisio, trasferimento a Roma e battesimo, persecuzione di Diocleziano dal 303, rifiuto di offrire incenso, martirio sulla via Aurelia il 12 maggio 304 a circa 15 anni: voce San Pancrazio (data/wiki/pancrazio.json). "
    "Basilica di papa Simmaco sul sepolcro, martire a circa 14 anni, Porta Aurelia rinominata Porta San Pancrazio già alla metà del VI secolo, basilica presso Villa Doria Pamphilj: voce Basilica di San Pancrazio (data/wiki/basilpancrazio.json). Via di San Pancrazio a Monteverde, Municipio XII: OpenStreetMap.")

T3["monteverde_6"] = ("A Monteverde c'è la piazza di un patriota che partì per la Sicilia prima di Garibaldi. È piazza Rosolino Pilo. Ma chi era? "
    "Rosolino Pilo nasce a Palermo nel 1820, figlio di un conte. All'anagrafe è Rosolino, ma lui si firmerà sempre Rosalino. "
    "Da giovane protesta contro i Borboni, e deve lasciare la sua isola. "
    "Nel marzo del 1860 arrivano le voci di una spedizione di Garibaldi. Pilo non aspetta: con Giovanni Corrao si imbarca a Genova su una piccola barca a vela, e il 10 aprile sbarca a Messina. "
    "In Sicilia prepara il terreno, e quando Garibaldi marcia su Palermo attacca le truppe borboniche dall'altro lato. "
    "Il 21 maggio, a San Martino delle Scale, viene colpito alla testa. Sei giorni dopo Palermo insorge, e si libera. "
    "E tu, passando da piazza Rosolino Pilo, sapevi chi era?")
HOOK["monteverde_6"] = ["Partì per la Sicilia", "prima di Garibaldi"]
ASK["monteverde_6"] = ["Sapevi chi era", "Rosolino Pilo?"]
FONTI["monteverde_6"] = ("Nascita a Palermo nel 1820 dal conte di Capaci, registrato Rosolino ma firmato Rosalino, protesta antiborbonica del 1845 e allontanamento, partenza del 28 marzo 1860 da Genova con Giovanni Corrao sulla tartana Madonna del Soccorso, sbarco a Messina il 10 aprile, azioni diversive contro i borbonici durante la marcia di Garibaldi su Palermo, "
    "colpito alla testa il 21 maggio 1860 a San Martino delle Scale, sei giorni prima della conclusione dell'insurrezione di Palermo: voce Rosolino Pilo (data/wiki/pilo.json). Piazza Rosolino Pilo a Monteverde, Municipio XII: OpenStreetMap.")

# ---------------------------------------------------------------- Aurelio
T3["aurelio_5"] = ("All'Aurelio c'è la via di un professore che per primo studiò la cambiale. È via Baldo degli Ubaldi. Ma chi era? "
    "Baldo nasce a Perugia nel 1327, figlio di un medico. Studia con Bartolo da Sassoferrato, il più grande giurista del tempo, e diventa professore. "
    "Insegna a Bologna, a Perugia, a Pisa, a Firenze, a Padova e a Pavia. "
    "Fa anche da consulente ai mercanti di Perugia, e i suoi pareri diventano la base del diritto commerciale. A lui si deve il primo studio sulla cambiale. "
    "Nel 1390 lo chiamano a insegnare a Pavia, e ci resta fino alla morte, nel 1400. La sua grande lapide di marmo oggi è nel cortile dei Giuristi dell'università. "
    "A Roma, invece, oltre alla sua via, porta il suo nome anche una fermata della metro A. "
    "E tu, in via Baldo degli Ubaldi, quale lite vorresti far risolvere a lui?")
HOOK["aurelio_5"] = ["Il professore che per primo", "studiò la cambiale"]
ASK["aurelio_5"] = ["Quale lite", "gli faresti risolvere?"]
FONTI["aurelio_5"] = ("Nascita a Perugia nel 1327 dal medico Francesco, allievo di Bartolo da Sassoferrato, professore a Bologna, Perugia, Pisa, Firenze, Padova e Pavia, consultore dell'arte della mercanzia di Perugia con pareri alla base del diritto commerciale, primo studio sulla cambiale, chiamato a Pavia dieci anni prima della morte, morte nel 1400, "
    "lastra tombale nel cortile dei Giuristi dal 1787: voce Baldo degli Ubaldi (data/wiki/baldo.json). Via Baldo degli Ubaldi e stazione della metropolitana A, Municipio XIII: OpenStreetMap.")

T3["aurelio_6"] = ("All'Aurelio c'è la via di una porta, e di un assalto nella nebbia. È via di Porta Cavalleggeri. Ma chi erano i cavalleggeri? "
    "Erano la guardia a cavallo del papa. Quando Pio Quarto fa costruire qui vicino la loro caserma, la porta delle mura prende il loro nome. Prima si chiamava Porta del Torrione. "
    "Il 6 maggio del 1527, all'alba, l'esercito dell'imperatore assalta Roma. Una nebbia fitta copre i soldati che scendono dal Gianicolo, e i cannoni di Castel Sant'Angelo sparano alla cieca. "
    "A guidarli è Carlo di Borbone. Poche ore dopo muore, colpito da un'archibugiata. A rivendicare il colpo saranno almeno in sei: tra loro lo scultore Benvenuto Cellini. "
    "Poi i soldati scalano le mura di Santo Spirito, e comincia il Sacco di Roma. "
    "E tu, passando da Porta Cavalleggeri, hai mai guardato le mura?")
HOOK["aurelio_6"] = ["Un assalto nella nebbia,", "e un colpo conteso da sei"]
ASK["aurelio_6"] = ["Hai mai guardato", "le mura?"]
FONTI["aurelio_6"] = ("Nome dalla caserma della guardia dei Cavalleggeri costruita da Pio IV, nome precedente Porta Turrionis per il torrione, resti murati sul piazzale: voce Porta Cavalleggeri (data/wiki/cavalleggeri.json). "
    "Assalto all'alba del 6 maggio 1527 nella nebbia, truppe scese dal Gianicolo, artiglierie di Castel Sant'Angelo che sparano alla cieca, morte di Carlo III di Borbone poche ore dopo per un colpo d'archibugio rivendicato da almeno sei persone tra cui Benvenuto Cellini, mura del bastione di Santo Spirito scalate: voce Carlo III di Borbone-Montpensier (data/wiki/borbone.json). Via di Porta Cavalleggeri, Municipio XIII: OpenStreetMap.")

# ---------------------------------------------------------------- Primavalle
T3["primavalle_5"] = ("A Primavalle c'è la via di un cardinale che aprì una delle prime biblioteche pubbliche d'Europa. È via Federico Borromeo. Ma chi era? "
    "Federico Borromeo nasce a Milano nel 1564, nella potente famiglia dei Borromeo. Perde il padre a otto anni, e cresce sotto la guida del cugino, il cardinale Carlo Borromeo. "
    "Nel 1595 diventa arcivescovo di Milano. E appena torna in città, manda i suoi uomini in giro per l'Italia e per l'Europa, a raccogliere manoscritti e libri. "
    "Con quei libri fonda la Biblioteca Ambrosiana: una delle prime biblioteche pubbliche e gratuite d'Europa. Nel milleseicentodiciotto ci aggiunge una pinacoteca, e le regala i suoi quadri. "
    "Due secoli dopo, Alessandro Manzoni lo fa entrare nei Promessi sposi. "
    "E tu, qual è l'ultimo libro che hai preso in biblioteca?")
HOOK["primavalle_5"] = ["Aprì una biblioteca", "gratis, per tutti"]
ASK["primavalle_5"] = ["Qual è l'ultimo libro", "preso in biblioteca?"]
FONTI["primavalle_5"] = ("Nascita a Milano il 18 agosto 1564, padre morto quando aveva otto anni, guida del cugino Carlo Borromeo, arcivescovo di Milano dal 1595, emissari a raccogliere manoscritti e stampati in Europa, Biblioteca Ambrosiana tra le prime biblioteche pubbliche gratuite d'Europa, pinacoteca del 1618 con la sua collezione, presenza nei Promessi sposi: "
    "voce Federico Borromeo (data/wiki/fborromeo.json). Via Federico Borromeo a Primavalle, Municipio XIV: OpenStreetMap.")

T3["primavalle_6"] = ("A Primavalle c'è la via di un papa rapito dall'uomo che doveva incoronare. È via Pasquale Secondo. Ma chi era? "
    "Pasquale Secondo è papa dal 1099. È l'epoca della lotta per le investiture: papa e imperatore si contendono il diritto di nominare i vescovi. "
    "Nel 1111 sembra tutto risolto. Il re di Germania, Enrico Quinto, scende a Roma per farsi incoronare imperatore, e firma un accordo. "
    "Il 12 febbraio i due si incontrano a San Pietro. Ma i vescovi tedeschi protestano: l'accordo toglierebbe loro i beni. Enrico annuncia che non vale più. "
    "Il papa risponde: allora niente incoronazione. E gli uomini del re lo sequestrano, lo trascinano fuori dalla basilica e lo portano prigioniero in Sabina. "
    "Roma si ribella, ma il papa resta in mano al re per due mesi. "
    "E tu, al posto del papa, che cosa avresti fatto?")
HOOK["primavalle_6"] = ["Il papa rapito dall'uomo", "che doveva incoronare"]
ASK["primavalle_6"] = ["Al posto del papa,", "che cosa avresti fatto?"]
FONTI["primavalle_6"] = ("Papa dal 1099, lotta per le investiture, accordo con Enrico V del febbraio 1111 in vista dell'incoronazione, incontro del 12 febbraio a San Pietro, protesta dei vescovi tedeschi per la spoliazione dei beni, accordo annullato, incoronazione negata, sequestro del papa portato fuori dalla basilica con la forza, Roma in rivolta, prigionia nel castello di Tribuco in Sabina, "
    "nuovo accordo del 12 aprile 1111: voce Papa Pasquale II (data/wiki/pasquale2.json). Via Pasquale II, Municipio XIV: OpenStreetMap.")

# ---------------------------------------------------------------- Cassia
T3["cassia_5"] = ("A Grottarossa c'è la strada di una città etrusca presa passando sotto terra. È via Veientana. Ma da dove viene il nome? "
    "Da Veio, la grande città etrusca a nord di Roma, rivale per secoli. "
    "Nel 396 avanti Cristo, dopo anni di assedio, Roma nomina dittatore Marco Furio Camillo. "
    "Camillo fa scavare in segreto un tunnel sotto le mura. I soldati sbucano all'improvviso dentro il tempio di Giunone, sulla cittadella di Veio, e aprono le porte della città. "
    "Il bottino è enorme. E la statua di Giunone Regina viene portata a Roma, dove le dedicano un tempio sull'Aventino. Roma festeggia per quattro giorni. "
    "Camillo sarà dittatore cinque volte, e lo chiameranno il secondo fondatore di Roma. "
    "E tu, sulla Veientana, qual è la tua scorciatoia segreta?")
HOOK["cassia_5"] = ["La città presa", "passando sotto terra"]
ASK["cassia_5"] = ["Qual è la tua", "scorciatoia segreta?"]
FONTI["cassia_5"] = ("Dittatura di Camillo nel 396 a.C. durante l'assedio di Veio, tunnel scavato in segreto, irruzione nel tempio di Giunone sulla cittadella e apertura delle porte, bottino, statua di Giunone Regina portata a Roma con tempio sull'Aventino, quattro giorni di feste, cinque dittature, titolo di secondo fondatore di Roma: voce Marco Furio Camillo (data/wiki/camillo.json). "
    "Veio città etrusca: voce Veio (data/wiki/veio.json). Via Veientana a Grottarossa, Municipio XV: OpenStreetMap.")

T3["cassia_6"] = ("A Ponte Milvio c'è il ponte dove Cicerone trovò le prove di una congiura. È piazzale di Ponte Milvio. Ma chi era Milvio? "
    "Il ponte, all'inizio di legno, prende il nome da chi lo costruì: probabilmente un Molvio, di una famiglia romana. "
    "Nel 109 avanti Cristo il censore Marco Emilio Scauro lo ricostruisce in muratura. "
    "Nel 63 avanti Cristo, a Roma, il console Cicerone sospetta una congiura: quella di Catilina. Proprio su questo ponte fa arrestare Tito Volturcio, e gli prende le lettere che porta con sé. "
    "Sono la prova. Il giorno dopo Cicerone denuncia la congiura in Senato. "
    "Nel Medioevo il ponte lo chiameranno ponte Mollo. E del ponte romano, oggi, restano le tre arcate centrali. "
    "E tu, quando attraversi Ponte Milvio, guardi mai le arcate?")
HOOK["cassia_6"] = ["Il ponte dove Cicerone", "trovò le prove della congiura"]
ASK["cassia_6"] = ["Guardi mai", "le arcate?"]
FONTI["cassia_6"] = ("Ponte in legno attribuito a un Molvius della gens Molvia, ricostruzione in muratura del censore Marco Emilio Scauro nel 110-109 a.C., arresto di Tito Volturcio con le lettere intercettate da Cicerone che il giorno dopo denuncia la congiura di Catilina in Senato, nome medievale ponte Mollo, tre arcate centrali romane: "
    "voce Ponte Milvio (data/wiki/pontemilvio.json). Congiura del 63 a.C.: voce Lucio Sergio Catilina (data/wiki/catilina.json). Piazzale di Ponte Milvio, Municipio XV: OpenStreetMap.")
