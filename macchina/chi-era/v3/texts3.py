# Chi era?, formato 3 (linee guida del 12 novembre 2026): aggancio in apertura con il nome della zona, targa, un solo episodio,
# legame locale e domanda sul luogo in chiusura. Fatti controllati sulle voci di Wikipedia in italiano salvate in data/wiki
# (la fonte di ogni fatto nuovo è annotata in FONTI).
T3 = {}
HOOK = {}      # testo dell'aggancio a schermo (righe)
ASK = {}       # domanda finale a schermo (righe); a voce è l'ultima frase del testo
FONTI = {}

T3["prati"] = ("A Prati c'è la strada di un uomo tradito dai suoi braccialetti d'oro. È via Cola di Rienzo. Ma chi era? "
    "Nicola di Lorenzo nasce a Roma nel 1313, figlio di un oste e di una lavandaia. Diventa notaio, e passa le giornate tra le rovine a leggere le iscrizioni antiche: sogna la grandezza di Roma. "
    "Nel 1347 sale in Campidoglio e governa la città come tribuno. Cacciato, fugge travestito da frate. Quando torna, nel 1354, il popolo gli si rivolta contro. "
    "Prova a scappare vestito da poveraccio, ma lo riconoscono dai braccialetti dorati, e lo uccidono. "
    "Nel 1911 il suo nome va alla strada principale del nuovo rione Prati: oggi una delle grandi vie dei negozi di Roma. E tu, che ricordo hai di via Cola di Rienzo?")
HOOK["prati"] = ["Tradito dai suoi", "braccialetti d'oro"]
ASK["prati"] = ["Che ricordo hai di", "via Cola di Rienzo?"]
FONTI["prati"] = "1911 e «strada principale», «una delle principali vie commerciali di Roma»: voce Prati (rione di Roma) (data/wiki/prati_rione.json)."

T3["prati_2"] = ("A Prati c'è la via di un uomo che per cinque anni viaggiò con il corpo della moglie. È via Pietro della Valle. Ma chi era? "
    "Un nobile romano, nato nel 1586. Nel 1614, dopo una delusione d'amore, parte per l'Oriente: Costantinopoli, il Cairo, Gerusalemme. "
    "A Baghdad sposa una donna cristiana, Sitti Maani, e con lei arriva in Persia. A Persepoli copia cinque segni di una scrittura misteriosa: è il primo europeo a descrivere il cuneiforme. "
    "Poi Maani muore. Lui la fa mummificare, e la porta con sé per cinque anni, fino a Roma, dove la seppellisce all'Aracoeli. "
    "Dall'Oriente porta in Europa anche i primi gatti d'Angora. E tu, ne hai mai visto uno, in via Pietro della Valle?")
HOOK["prati_2"] = ["Per cinque anni viaggiò", "con il corpo della moglie"]
ASK["prati_2"] = ["Hai mai visto un gatto d'Angora", "in via Pietro della Valle?"]
FONTI["prati_2"] = "Moglie mummificata e portata con sé per cinque anni fino a Roma, gatti d'Angora: voce Pietro Della Valle (data/wiki/dellavalle.json)."

T3["montesacro_2"] = ("A Montesacro c'è la via di un poeta sulla cui tomba Apollo è diventato Davide. È via Jacopo Sannazzaro. Ma chi era? "
    "Jacopo Sannazaro nasce a Napoli nel 1457. Alla corte aragonese scrive l'«Arcadia»: pastori felici, boschi, amori e malinconia. "
    "Quando il suo re è costretto a fuggire in Francia, lui lo segue in esilio. E proprio mentre è lontano, nel 1504, a Napoli stampano l'Arcadia a sua insaputa: "
    "diventa uno dei libri più letti d'Europa. Tornato a casa, fa costruire a Mergellina la chiesa dove riposa ancora oggi. "
    "Sulla sua tomba ci sono le statue di Apollo e Minerva. Nel Settecento, per renderle meno pagane, sotto ci incidono due nomi della Bibbia: Davide e Giuditta. "
    "E tu, in quale angolo di Montesacro ti metteresti a leggere?")
HOOK["montesacro_2"] = ["Sulla sua tomba", "Apollo è diventato Davide"]
ASK["montesacro_2"] = ["In quale angolo di Montesacro", "ti metteresti a leggere?"]
FONTI["montesacro_2"] = "Nomi di David e Giuditta incisi nel XVIII secolo sotto Apollo e Minerva: voce Jacopo Sannazaro (data/wiki/sannazaro.json)."

T3["pietralata"] = ("A Casal Bruciato c'è la via di una principessa rapita dai Goti, che diventò la loro regina. È via Galla Placidia. Ma chi era? "
    "Figlia dell'imperatore Teodosio, nasce a Costantinopoli alla fine del quarto secolo. Nel 410 i Visigoti di Alarico saccheggiano Roma e la portano via come ostaggio. "
    "Poi il re Ataulfo la sposa: si veste alla romana, e come dono di nozze le restituisce parte del bottino di Roma. "
    "Rimasta vedova, i Goti la riconsegnano ai Romani in cambio di grano. Sposa il generale Costanzo, futuro imperatore, e diventa Augusta. "
    "E quando il figlio sale al trono da bambino, è lei a governare l'Impero d'Occidente. E tu, secondo te, la sua via è all'altezza di un'imperatrice?")
HOOK["pietralata"] = ["Rapita dai Goti,", "ne diventò la regina"]
ASK["pietralata"] = ["La sua via è all'altezza", "di un'imperatrice?"]
FONTI["pietralata"] = "Nozze con Ataulfo vestito alla romana, bottino restituito, riconsegna in cambio di grano: voce Galla Placidia (data/wiki/galla.json). Via a Casal Bruciato: nota della revisione e mappa OpenStreetMap."

T3["pietralata_2"] = ("Al Tiburtino Terzo c'è la via di un ragazzo che a quattordici anni copiò a memoria la musica segreta del papa. È via Mozart. Ma chi era? "
    "Wolfgang Amadeus Mozart nasce a Salisburgo nel 1756. A cinque anni compone, e prima dei sei suona già per le corti di Monaco e di Vienna. "
    "Nell'aprile del 1770 arriva a Roma con il padre. Nella Cappella Sistina ascolta il Miserere di Gregorio Allegri, un brano così sacro che il papa ne vieta le copie: "
    "chi lo esegue altrove rischia la scomunica. Mozart torna a casa e lo trascrive tutto a memoria, dopo averlo sentito appena due volte. "
    "Qualche mese dopo, il papa lo nomina cavaliere dello Speron d'oro. E tu, che musica ascolti passeggiando per via Mozart?")
HOOK["pietralata_2"] = ["A 14 anni copiò a memoria", "la musica segreta del papa"]
ASK["pietralata_2"] = ["Che musica ascolti", "passeggiando per via Mozart?"]
FONTI["pietralata_2"] = "Trascritto «a memoria dopo solo due ascolti», scomunica, Speron d'oro da Clemente XIV: voce Wolfgang Amadeus Mozart (data/wiki/mozart.json) e Miserere (data/wiki/miserere.json). Via al Tiburtino III: nota della revisione."

T3["centocelle_2"] = ("A Centocelle c'è la via dell'uomo che contò le piante del Colosseo. È via Domenico Panaroli. Ma chi era? "
    "Un medico e botanico romano, nato nel 1587. Papa Innocenzo Decimo gli affida l'insegnamento di botanica e anatomia alla Sapienza. "
    "Ma oggi lo ricordiamo per un lavoro che lui stesso considerava minore. Nel 1643 il Colosseo è un posto ben diverso da oggi: "
    "sotto le arcate ci sono case e botteghe, e dentro è un covo di ladri, pieno di vegetazione. "
    "Panaroli lo esplora e fa l'elenco delle piante che ci crescono: è il primo inventario della flora del Colosseo. "
    "E tu, quali piante sapresti riconoscere nel parco di Centocelle?")
HOOK["centocelle_2"] = ["Contò le piante", "del Colosseo"]
ASK["centocelle_2"] = ["Quali piante sapresti riconoscere", "nel parco di Centocelle?"]
FONTI["centocelle_2"] = "Lavoro considerato minore, 1643, case e botteghe, covo di ladri, primo inventario: voce Domenico Panaroli (data/wiki/panaroli.json)."

T3["torreangela"] = ("A Torre Gaia c'è la via di un pittore che dipingeva con due mani insieme. È via Amico Aspertini. Ma chi era? "
    "Un pittore del Rinascimento, nato a Bologna intorno al 1474, figlio e fratello di pittori. Giorgio Vasari lo descrive come un tipo eccentrico, così veloce da sembrare incredibile: "
    "era ambidestro, e dipingeva il chiaro con una mano e lo scuro con l'altra, nello stesso momento. "
    "Da giovane viene a Roma con il padre, e riempie taccuini interi di disegni dall'antico: sarcofagi, statue, rovine. Uno di questi taccuini, il Codice Wolfegg, è arrivato fino a noi. "
    "E tu, quale angolo di Torre Gaia faresti dipingere a un pittore come lui?")
HOOK["torreangela"] = ["Dipingeva con", "due mani insieme"]
ASK["torreangela"] = ["Quale angolo di Torre Gaia", "faresti dipingere?"]
FONTI["torreangela"] = "Ambidestro, chiaro e scuro con le due mani, viaggio a Roma con il padre, Codice Wolfegg: voce Amico Aspertini (data/wiki/aspertini.json)."

T3["torreangela_2"] = ("A Torre Gaia c'è la via di un artista che si è firmato dentro un mosaico, con il suo ritratto. È via Jacopo Torriti. Ma chi era? "
    "Un pittore e mosaicista del Duecento. Di lui sappiamo pochissimo: forse nasce a Torrita di Siena, e a Roma lavora vicino a Pietro Cavallini. "
    "Nel 1291 papa Niccolò Quarto gli affida il mosaico dell'abside di San Giovanni in Laterano. "
    "Lì, tra apostoli e martiri, mette un piccolo autoritratto e una firma: «Iacobus Torriti pictor hoc opus fecit». Da quel ritratto capiamo che era un frate francescano. "
    "Pochi anni dopo crea il suo capolavoro, l'Incoronazione della Vergine, nell'abside di Santa Maria Maggiore: figure solenni su un fondo d'oro. "
    "E tu, se Torre Gaia avesse un mosaico, che cosa ci metteresti?")
HOOK["torreangela_2"] = ["Si è firmato dentro un mosaico,", "con il suo ritratto"]
ASK["torreangela_2"] = ["Se Torre Gaia avesse un mosaico,", "che cosa ci metteresti?"]
FONTI["torreangela_2"] = "1291, Niccolò IV, autoritratto e firma nel mosaico lateranense, frate francescano, Santa Maria Maggiore: voce Jacopo Torriti (data/wiki/torriti.json)."

T3["cinecitta_2"] = ("All'Appio Claudio c'è un viale per lo schiavo che fece tremare Roma. È viale Spartaco. Ma chi era? "
    "Un guerriero della Tracia, l'odierna Bulgaria, catturato dai Romani e venduto a una scuola di gladiatori di Capua. "
    "Nel 73 avanti Cristo fugge con settanta compagni, armati di coltelli e spiedi presi alla mensa. Si rifugiano sul Vesuvio, e da lì sconfiggono le truppe mandate a catturarli. "
    "A loro si uniscono schiavi, pastori e contadini poveri: diventano un esercito che batte i Romani almeno nove volte. Solo nel 71 Crasso li ferma. "
    "Spartaco muore in battaglia, e moltissimi prigionieri vengono crocifissi lungo la via Appia, da Capua a Roma. "
    "Quella stessa Appia passa a meno di tre chilometri da qui. E tu, ci vai a camminare la domenica?")
HOOK["cinecitta_2"] = ["Lo schiavo che fece", "tremare Roma"]
ASK["cinecitta_2"] = ["Ci vai a camminare,", "la domenica, sull'Appia?"]
FONTI["cinecitta_2"] = "Crocifissioni lungo la via Appia da Capua a Roma: voce Spartaco (data/wiki/spartaco.json). Distanza viale Spartaco–Appia Antica: misurata su OpenStreetMap (2,7 km in linea d'aria)."

T3["garbatella"] = ("Garbatella. Il quartiere è nato il 18 febbraio 1920, con una prima pietra. "
    "La posò il re in questa piazza: piazza Benedetto Brin. Ma chi era? Torinese, classe 1833, era un ingegnere navale. "
    "Progettò le corazzate Duilio e Dandolo, armate con cannoni da cento tonnellate, così potenti da allarmare la marina britannica. "
    "Poi fu il primo al mondo a dare alle corazzate uno scafo d'acciaio. E volle le acciaierie a Terni, lontano dal mare, dove le navi nemiche non potevano colpirle. "
    "Fu ministro della Marina, e anche degli Esteri. La Garbatella nacque per i lavoratori di un porto sul Tevere: per questo tante sue strade ricordano il mare. "
    "E tu, qual è il tuo lotto preferito della Garbatella?")
HOOK["garbatella"] = ["Nata il 18 febbraio 1920,", "con una prima pietra"]
ASK["garbatella"] = ["Qual è il tuo lotto", "preferito della Garbatella?"]
FONTI["garbatella"] = "Prima pietra posata dal re a piazza Benedetto Brin il 18 febbraio 1920; lavoratori portuali; strade intitolate al mondo marittimo: voce Garbatella (data/wiki/garbatella.json)."

T3["garbatella_2"] = ("Alla Garbatella c'è la via dell'uomo che, facendo il giro del mondo, perse un giorno. È via Francesco Antonio Pigafetta, verso l'Ostiense. Ma chi era? "
    "Nasce a Vicenza intorno al 1492. Nel 1519 si imbarca, come passeggero, nella spedizione di Ferdinando Magellano, e annota tutto, giorno per giorno. "
    "Nelle Filippine Magellano viene ucciso in battaglia. Nel 1522 rientra in Spagna una sola nave, la Victoria, con diciotto superstiti: è il primo giro del mondo, e Pigafetta è tra loro. "
    "Al ritorno scoprono che il calendario di bordo è indietro di un giorno, anche se il suo diario non ha errori: girando la Terra verso occidente, un giorno è sparito. "
    "E tu, in quale via della Garbatella abiti, o vorresti abitare?")
HOOK["garbatella_2"] = ["Fece il giro del mondo", "e perse un giorno"]
ASK["garbatella_2"] = ["In quale via della Garbatella", "abiti, o vorresti abitare?"]
FONTI["garbatella_2"] = "Diario giorno per giorno; circumnavigando verso occidente i viaggiatori restano indietro di un giorno; diciotto superstiti: voce Antonio Pigafetta (data/wiki/pigafetta.json)."

T3["torrino"] = ("Al Torrino c'è un viale per un poeta citato da Shakespeare. Ma molti pensarono a Virgilio. È viale Beato Battista Spagnoli. Ma chi era? "
    "Battista Spagnoli, detto il Mantovano, nasce a Mantova nel 1448 e diventa frate carmelitano: nel 1513 guiderà tutto l'ordine. "
    "Scrive più di cinquantamila versi in latino. Lutero ricorderà che fu il primo poeta che lesse da bambino, ed Erasmo lo chiama il Virgilio cristiano. "
    "E in Pene d'amor perdute un personaggio di Shakespeare cita il primo verso di una sua ecloga, attribuendolo al «vecchio Mantovano». "
    "Diversi lettori hanno pensato a Virgilio, il più celebre dei mantovani. Invece era lui. E tu, che cosa cambieresti di viale Spagnoli?")
HOOK["torrino"] = ["Citato da Shakespeare.", "Tutti pensavano a Virgilio"]
ASK["torrino"] = ["Che cosa cambieresti", "di viale Spagnoli?"]
FONTI["torrino"] = "Oloferne in Love's Labour's Lost, IV, 2, cita il primo verso della prima ecloga attribuendolo all'«old Mantuan»; lettori che pensarono a Virgilio; Lutero, Erasmo, 50.000 versi: voce Battista Spagnoli (data/wiki/spagnoli.json)."

T3["torrino_2"] = ("Al Torrino c'è la via di un ragazzaccio fiorentino diventato santo. È via Sant'Andrea Corsini. Ma chi era? "
    "Andrea nasce a Firenze nel 1301, in una famiglia nobile, e da giovane fa una vita dissoluta. Poi cambia strada, e diventa frate carmelitano. "
    "Nel 1349 lo eleggono vescovo di Fiesole, e lui non vuole. Secondo la leggenda, a convincerlo è la Madonna, che gli appare e gli fa promettere di accettare. "
    "Poi il papa lo manda a Bologna, a mettere pace tra le fazioni della città in lotta tra loro. Il ragazzo dissoluto è diventato un paciere. "
    "Si ammala celebrando la messa di Natale, e muore il giorno dell'Epifania del 1374. E tu, al Torrino, chi chiameresti a mettere pace nel tuo condominio?")
HOOK["torrino_2"] = ["Un ragazzaccio fiorentino", "diventato santo"]
ASK["torrino_2"] = ["Chi chiameresti a mettere pace", "nel tuo condominio?"]
FONTI["torrino_2"] = "Giovinezza dissoluta, vescovo di Fiesole nel 1349 «seppur riluttante», leggenda della Vergine, legato a Bologna per pacificare le fazioni, morte all'Epifania del 1374: voce Andrea Corsini (data/wiki/corsini.json)."

T3["ostia_2"] = ("A Ostia c'è la piazza di un papa che, da cardinale, costruì questo castello. È piazza Giuliano della Rovere, al Lido. Ma chi era? "
    "Nasce in Liguria nel 1443, nipote di papa Sisto Quarto, e diventa cardinale. Nel 1483 fa costruire il castello di Ostia, per proteggere la costa di Roma e i suoi rifornimenti di cibo. "
    "Anni dopo, quando teme per la sua vita, è proprio a Ostia che cerca rifugio. Nel 1503 diventa papa: è Giulio Secondo. "
    "Chiama Michelangelo e Raffaello, avvia la nuova basilica di San Pietro, fonda i Musei Vaticani. "
    "Il suo castello, invece, ha un destino strano: nel 1557 una piena sposta il corso del Tevere, e intorno restano solo paludi. "
    "E tu, sei mai entrato nel castello di Ostia Antica?")
HOOK["ostia_2"] = ["Da cardinale,", "costruì questo castello"]
ASK["ostia_2"] = ["Sei mai entrato", "nel castello di Ostia Antica?"]
FONTI["ostia_2"] = "Piena del 1557 che devia il fiume e trasforma l'area in paludi: voce Castello di Giulio II (data/wiki/castellogiulio.json); il resto come nella puntata 2 (data/wiki/giulio2.json)."

T3["marconi"] = ("A Marconi c'è la via di un artista che Dante incontrò in Purgatorio. È via Oderisi da Gubbio. Ma chi era? "
    "Un miniatore del Duecento: decorava a mano, con oro e colori, le pagine dei libri. Nasce a Gubbio intorno al 1240, e muore a Roma nel 1299. "
    "Dante lo incontra tra i superbi, piegati sotto massi pesanti, e lo saluta come l'onore di Gubbio. Ma Oderisi, ormai umile, risponde che le pagine di Franco Bolognese sono più belle delle sue, "
    "e che la gloria passa in fretta: «Credette Cimabue ne la pittura tener lo campo, e ora ha Giotto il grido». "
    "In questa via, al numero 18, ha vissuto per oltre trent'anni Mario Brega: dal 2023 c'è una targa. E tu, ti sei mai fermato a leggerla?")
HOOK["marconi"] = ["Dante lo incontrò", "in Purgatorio"]
ASK["marconi"] = ["Ti sei mai fermato", "a leggere la targa?"]
FONTI["marconi"] = "Targa del 2023 al numero 18 di via Oderisi da Gubbio, dove Mario Brega visse per oltre trent'anni: voce Mario Brega (data/wiki/brega.json). Oderisi: voce Oderisi da Gubbio e Purgatorio XI."

T3["marconi_2"] = ("A Marconi c'è la via dell'uomo che inventò l'antenato del pianoforte. È via Bartolomeo Cristofori. Ma chi era? "
    "Nasce a Padova nel 1655 e costruisce clavicembali. Verso il 1688 il principe Ferdinando de' Medici lo porta a Firenze, a curare la sua collezione di strumenti. "
    "E gli chiede qualcosa di nuovo: uno strumento che non pizzichi le corde, ma le percuota. Cristofori inventa una meccanica a martelletti: è il fortepiano, l'antenato del pianoforte. "
    "Nel suo unico ritratto tiene in mano proprio il disegno di quella meccanica. Dei suoi fortepiani ne restano tre, e uno, del 1722, è qui a Roma, al Museo degli strumenti musicali. "
    "E tu, da quale finestra di Marconi hai sentito suonare un pianoforte?")
HOOK["marconi_2"] = ["Inventò l'antenato", "del pianoforte"]
ASK["marconi_2"] = ["Da quale finestra di Marconi", "hai sentito suonare un pianoforte?"]
FONTI["marconi_2"] = "Inventore del fortepiano, principale precursore del pianoforte: voce Bartolomeo Cristofori (data/wiki/cristofori.json)."

T3["primavalle_2"] = ("A Primavalle c'è la via di un uomo che parlava settantotto lingue. È via Giuseppe Mezzofanti. Ma chi era? "
    "Nasce a Bologna nel 1774, figlio di un falegname, e ha una memoria fuori dal comune. A scuola conosce dei gesuiti stranieri in esilio, e parlando con loro impara lo svedese, il tedesco, lo spagnolo, "
    "e alcune lingue dei nativi d'America. Diventa prete e professore di ebraico, arabo e greco. Il cinese gli resiste quattro mesi. "
    "Lord Byron lo chiama «un mostro delle lingue»: ne parla quasi alla perfezione trentotto, e altre quaranta un po' meno, senza mai uscire dall'Italia. Nel 1838 diventa cardinale. "
    "E tu, quante lingue senti parlare oggi, per le strade di Primavalle?")
HOOK["primavalle_2"] = ["Parlava", "settantotto lingue"]
ASK["primavalle_2"] = ["Quante lingue senti parlare", "per le strade di Primavalle?"]
FONTI["primavalle_2"] = "78 idiomi, cinese in quattro mesi, Byron «un mostro delle lingue», cardinale: voce Giuseppe Mezzofanti (data/wiki/mezzofanti.json)."

# ---------------------------------------------------------------- le tre seconde puntate ancora senza voce, già nel formato 3
T3["monteverde_2"] = ("A Monteverde c'è la via di un medico che trovò nelle mucche l'arma contro il vaiolo. È via Edoardo Jenner. Ma chi era? "
    "Edward Jenner è un medico di campagna inglese, nato nel 1749. Il suo nemico è il vaiolo. "
    "Jenner nota che i mungitori che prendono il vaiolo bovino, una forma leggera, poi non si ammalano di quello umano. "
    "Nel 1796 fa la prova: prende il pus dalla mano di una donna contagiata da una mucca e lo inietta a James Phipps, il figlio di nove anni del suo giardiniere. "
    "Poi espone il bambino al vaiolo vero: e il bambino non si ammala. È la vaccinazione. In pochi anni Napoleone la rende obbligatoria per il suo esercito. "
    "E tu, per andare dove passi da via Jenner?")
HOOK["monteverde_2"] = ["Trovò nelle mucche", "l'arma contro il vaiolo"]
ASK["monteverde_2"] = ["Per andare dove", "passi da via Jenner?"]
FONTI["monteverde_2"] = "Mungitori e vaiolo bovino, esperimento su James Phipps (1796) e successiva esposizione al vaiolo umano senza effetti, Napoleone e l'obbligo per l'esercito: voce Edward Jenner (data/wiki/jenner.json)."

T3["aurelio_2"] = ("All'Aurelio c'è la via di una cantante che cantava perfino i ruoli da tenore. È via Maria Malibran. Ma chi era? "
    "Maria Malibran nasce a Parigi nel 1808, figlia del tenore Manuel García. Ha una voce fuori dal comune: più di tre ottave, dal grave del contralto agli acuti del soprano. "
    "In una tournée a New York conosce un banchiere di ventisette anni più vecchio, e lo sposa: da lui prende il cognome con cui diventerà famosa. "
    "A Venezia va a cantare alla Fenice in gondola, con un gondoliere vestito con un costume disegnato da lei. "
    "Nel luglio del 1836 cade da cavallo. Rifiuta il medico e continua a cantare: muore a Manchester a settembre, a soli ventotto anni. "
    "E tu, che musica si dovrebbe sentire in via Malibran?")
HOOK["aurelio_2"] = ["Cantava perfino", "i ruoli da tenore"]
ASK["aurelio_2"] = ["Che musica si dovrebbe", "sentire in via Malibran?"]
FONTI["aurelio_2"] = "Oltre tre ottave e ruoli da tenore, banchiere Eugène Malibran di 27 anni più vecchio conosciuto a New York, gondola alla Fenice con il costume da lei disegnato, caduta del luglio 1836, rifiuto del medico, morte a Manchester: voce Maria Malibran (data/wiki/malibran.json)."

T3["cassia_2"] = ("A Ponte Milvio passa la strada di un console morto nella nebbia, contro Annibale. È via Flaminia. Ma chi era? "
    "Flaminia viene da Flaminio: Gaio Flaminio, un politico romano del terzo secolo avanti Cristo, l'uomo del popolo contro il Senato. "
    "Nel 220 avanti Cristo, da censore, avvia la strada che porta il suo nome: da Roma, per Ponte Milvio, fino a Rimini. "
    "Nel 217 è console, mentre Annibale scende in Italia. Per non farsi trattenere dal Senato, parte di nascosto verso il suo esercito. "
    "Ma al lago Trasimeno, ostacolati dalla nebbia, i Romani cadono in una terribile imboscata, e Flaminio muore. "
    "Più di ventidue secoli dopo, la sua strada passa ancora da Ponte Milvio. E tu, che ricordo hai di Ponte Milvio?")
HOOK["cassia_2"] = ["Un console morto", "nella nebbia, contro Annibale"]
ASK["cassia_2"] = ["Che ricordo hai", "di Ponte Milvio?"]
FONTI["cassia_2"] = "Gaio Flaminio popolare contro il Senato, partenza di nascosto, nebbia e imboscata al Trasimeno: voce Gaio Flaminio Nepote (data/wiki/flaminio.json); via avviata nel 220 a.C., da Roma per Ponte Milvio fino a Rimini: voce Via Flaminia (data/wiki/flaminia.json)."


if __name__ == "__main__":
    import re
    for k, v in T3.items():
        n = len(re.findall(r"[\wÀ-ÿ']+", v))
        print(f"{k:14s} {n:4d} parole  ~{n / 2.05:4.1f} s")
