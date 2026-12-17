# Chi era?, puntate 3 e 4 (formato 3, linee guida del 12 novembre 2026). Una via con un legame vero con il quartiere,
# un solo episodio con una sorpresa, domanda sul luogo in chiusura. Fatti presi dalle voci di Wikipedia in italiano salvate
# in data/wiki (citate in FONTI); la posizione delle vie da OpenStreetMap/Nominatim (data/zones.json).
T3 = {}
HOOK = {}      # testo dell'aggancio a schermo (righe)
ASK = {}       # domanda finale a schermo (righe); a voce è l'ultima frase del testo
FONTI = {}

# ---------------------------------------------------------------- Trieste-Salario
T3["trieste_3"] = ("Al Trieste, sotto una via, c'è una delle Madonne dipinte più antiche del mondo. È via di Priscilla. Ma chi era? "
    "Priscilla è una donna romana: forse la padrona del terreno, forse la fondatrice del cimitero che porta il suo nome. "
    "Un'iscrizione la lega agli Acilii, una famiglia di senatori. "
    "Dal secondo secolo, sotto i suoi campi, i cristiani scavano nel tufo tredici chilometri di gallerie: le catacombe di Priscilla, sulla via Salaria. "
    "Sulle pareti dipingono l'Adorazione dei Magi, Lazzaro che risorge, Daniele tra i leoni. "
    "E nel soffitto di una nicchia, nel terzo secolo, una Madonna seduta, con il Bambino sulle ginocchia, e un profeta che indica una stella. "
    "È una delle immagini della Natività più antiche che conosciamo. "
    "E tu, sei mai sceso nelle catacombe di Priscilla?")
HOOK["trieste_3"] = ["Sotto questa via,", "una delle Madonne più antiche"]
ASK["trieste_3"] = ["Sei mai sceso", "nelle catacombe di Priscilla?"]
FONTI["trieste_3"] = "Priscilla fondatrice o donatrice del terreno, iscrizione legata agli Acilii, scavo dal II secolo, 13 km di gallerie, affreschi, Madonna del III secolo con il profeta che indica la stella: voce Catacombe di Priscilla (data/wiki/priscilla_catac.json). Via di Priscilla presso le catacombe: voce Trieste (Roma) (data/wiki/q_trieste.json)."

T3["trieste_4"] = ("Al Trieste c'è la via di una principessa che è diventata santa per una leggenda. È via di Santa Costanza. Ma chi era? "
    "Si chiamava Costantina: figlia dell'imperatore Costantino. Sposa il cugino Annibaliano, che il padre nomina re dei re, ma resta presto vedova. "
    "Poi sposa il cesare Gallo, e muore nel 354, in viaggio, in Bitinia. "
    "Verso il 340 si era fatta costruire un mausoleo sulla Nomentana, accanto alla tomba di sant'Agnese: un edificio rotondo, con le volte coperte di mosaici. "
    "Poi nasce una leggenda: Costanza, malata senza speranza, sarebbe guarita pregando sulla tomba di Agnese. "
    "Così il suo mausoleo diventa una chiesa, Santa Costanza, e lei una santa. Il suo sarcofago di porfido, invece, oggi è ai Musei Vaticani. "
    "E tu, sei mai entrato in Santa Costanza?")
HOOK["trieste_4"] = ["Una principessa diventata santa", "per una leggenda"]
ASK["trieste_4"] = ["Sei mai entrato", "in Santa Costanza?"]
FONTI["trieste_4"] = "Figlia di Costantino, nozze con Annibaliano «re dei re» e con Gallo, morte in Bitinia nel 354, mausoleo del 340-345 presso la tomba di Agnese, leggenda della guarigione, venerazione come santa, sarcofago di porfido ai Musei Vaticani: voci Costantina (data/wiki/costantina.json) e Mausoleo di Santa Costanza (data/wiki/santacostanza.json)."

# ---------------------------------------------------------------- Prati
T3["prati_3"] = ("A Prati c'è la via di un uomo che si fece padrone di Roma, e finì assediato a Castel Sant'Angelo. È via Crescenzio. Ma chi era? "
    "Crescenzio è il capo dei nobili romani alla fine del decimo secolo. L'imperatore, Ottone Terzo, è ancora un bambino, e lui ne approfitta: "
    "si proclama patrizio dei Romani e governa la città come un sovrano. "
    "Quando l'imperatore, cresciuto, scende in Italia, Crescenzio si ribella e fa eleggere un antipapa. "
    "Nel 998 Ottone torna a Roma. L'antipapa scappa, Crescenzio si chiude dentro Castel Sant'Angelo. "
    "Resiste per settimane, ma ad aprile il castello cade: Crescenzio viene catturato e ucciso. "
    "La via che porta il suo nome finisce proprio lì, a due passi dal castello. "
    "E tu, sei mai salito in cima a Castel Sant'Angelo?")
HOOK["prati_3"] = ["Si fece padrone di Roma.", "Finì assediato in quel castello"]
ASK["prati_3"] = ["Sei mai salito in cima", "a Castel Sant'Angelo?"]
FONTI["prati_3"] = "Patricius Romanorum durante la minore età di Ottone III, rivolta e antipapa Giovanni XVI, ritorno di Ottone nel febbraio 998, assedio di Castel Sant'Angelo, espugnato a fine aprile, cattura e decapitazione: voce Crescenzio Nomentano (data/wiki/crescenzio.json). Via Crescenzio a Prati: OpenStreetMap."

T3["prati_4"] = ("A Prati c'è la piazza di un uomo che disse: Roma deve essere la capitale d'Italia. Ma non visse abbastanza per vederlo. È piazza Cavour. Ma chi era? "
    "Camillo Benso, conte di Cavour, nasce a Torino nel 1810. È lui a guidare il governo del Piemonte negli anni in cui nasce il Regno d'Italia. "
    "Il 25 marzo 1861 dice in Parlamento che la capitale deve essere Roma, che allora è ancora del papa. "
    "Due giorni dopo pronuncia il suo motto più famoso: libera Chiesa in libero Stato. "
    "Il 6 giugno 1861, a Torino, muore, ad appena cinquant'anni. "
    "A Roma la sua statua arriva molto dopo: la cominciano nel 1885 e la finiscono dieci anni più tardi, al centro di questa piazza, davanti al Palazzaccio. "
    "E tu, ti sei mai seduto nei giardini di piazza Cavour?")
HOOK["prati_4"] = ["Volle Roma capitale.", "Non fece in tempo a vederla"]
ASK["prati_4"] = ["Ti sei mai seduto", "nei giardini di piazza Cavour?"]
FONTI["prati_4"] = "Nascita a Torino nel 1810, morte a Torino il 6 giugno 1861, discorso del 25 marzo 1861 su Roma capitale, motto del 27 marzo: voce Camillo Benso, conte di Cavour (data/wiki/cavour.json). Monumento di Stefano Galletti iniziato nel 1885 e completato nel 1895, Palazzaccio sulla piazza: voce Piazza Cavour (Roma) (data/wiki/piazzacavour.json)."

# ---------------------------------------------------------------- Montesacro
T3["montesacro_3"] = ("A Montesacro c'è una via che non porta il nome di una persona. Eppure qui hanno trovato una donna vissuta molto prima di Roma. È via di Sacco Pastore. Ma chi era? "
    "Sacco Pastore è il nome di una località lungo l'Aniene. Nel 1929, in una cava di ghiaia, gli operai trovano un cranio umano. "
    "Lo portano all'antropologo Giuseppe Sergi: è un Neanderthal. "
    "Nel 1935, nella stessa cava, ne trovano un secondo, a soli tre metri di profondità. "
    "Insieme ai crani escono ossa di elefanti dalle zanne dritte, di ippopotami e di rinoceronti: qui, allora, c'era un'altra natura. "
    "Solo nel 1941 si capisce che il primo cranio era di una giovane donna. "
    "Oggi quella località è inglobata nel quartiere di Montesacro, lungo la Nomentana. "
    "E tu, sapevi che qui vivevano gli elefanti?")
HOOK["montesacro_3"] = ["Qui hanno trovato una donna", "vissuta molto prima di Roma"]
ASK["montesacro_3"] = ["Sapevi che qui", "vivevano gli elefanti?"]
FONTI["montesacro_3"] = "Cranio trovato nel 1929 nella cava di ghiaia di Sacco Pastore, portato a Giuseppe Sergi, attribuito a Neanderthal e nel 1941 a una giovane donna; secondo cranio nel 1935 a 3 metri; ossa di elefante dalle zanne dritte, ippopotamo e rinoceronte; località oggi inglobata nel quartiere Monte Sacro lungo la Nomentana: voce Uomo di Saccopastore (data/wiki/uomosacco.json)."

T3["montesacro_4"] = ("A Talenti c'è una piazza dedicata a un uomo che non ha mai visto il quartiere. È piazza Pier Carlo Talenti. Ma chi era? "
    "Pier Carlo Talenti è un ingegnere, il fratello maggiore di Achille. "
    "Nel 1925 muore giovane, in un incidente d'automobile. "
    "La sua famiglia ha una grande tenuta a nord di Montesacro: negli anni Cinquanta ci sono ancora i pastori con le pecore al pascolo. "
    "Poi, nei primi anni Sessanta, il Comune permette di costruire su quei terreni. "
    "È Achille Talenti, ingegnere e costruttore, a progettare il nuovo quartiere: palazzi di quattro o cinque piani, con i giardini a terra, e strade dedicate agli scrittori. "
    "Il quartiere prende il nome della famiglia, e la piazza principale quello del fratello scomparso quarant'anni prima. "
    "E tu, che cosa fai in piazza Talenti?")
HOOK["montesacro_4"] = ["La piazza di un uomo che", "non ha mai visto il quartiere"]
ASK["montesacro_4"] = ["Che cosa fai", "in piazza Talenti?"]
FONTI["montesacro_4"] = "Quartiere intitolato alla famiglia proprietaria della tenuta; piazza principale intitolata a Pier Carlo Talenti, ingegnere morto nel 1925 in un incidente automobilistico, fratello maggiore di Achille; pastori negli anni Cinquanta; autorizzazione nei primi anni Sessanta; palazzi di 4-5 piani con giardini; strade dedicate a letterati: voce Talenti (Roma) (data/wiki/talenti_q.json)."

# ---------------------------------------------------------------- Pietralata (Municipio IV)
T3["pietralata_3"] = ("A Rebibbia il nome viene da un uomo da cui discendono quasi tutti i vescovi del mondo. È via di Rebibbia. Ma chi era? "
    "Il nome richiama la famiglia del cardinale Scipione Rebiba, che qui, attorno a Ponte Mammolo, aveva una grande tenuta. "
    "Rebiba nasce in Sicilia nel 1504, studia legge, e a Roma entra al servizio del cardinale Carafa. "
    "Quando Carafa diventa papa, con il nome di Paolo Quarto, lo nomina governatore di Roma e poi cardinale. "
    "Ma la sorpresa arriva secoli dopo. Ogni vescovo è consacrato da un altro vescovo, in una catena che si può ricostruire. "
    "Risalendo quella catena, più del novantotto per cento dei vescovi di oggi arriva a lui, papa compreso. Oltre Rebiba, non si riesce ad andare. "
    "E tu, che cosa racconteresti di Rebibbia a chi non la conosce?")
HOOK["pietralata_3"] = ["Da lui discendono quasi", "tutti i vescovi del mondo"]
ASK["pietralata_3"] = ["Che cosa racconteresti di Rebibbia", "a chi non la conosce?"]
FONTI["pietralata_3"] = "Nome dal casato del cardinale Scipione Rebiba, proprietario della tenuta attorno a Ponte Mammolo: voce Rebibbia (data/wiki/rebibbia.json). Nascita nel 1504, studi giuridici, servizio presso il cardinale Carafa, governatore di Roma e cardinale con Paolo IV, oltre il 98% dei vescovi viventi lo ha al vertice della propria genealogia episcopale compreso il papa, impossibile risalire oltre: voce Scipione Rebiba (data/wiki/rebiba.json)."

T3["pietralata_4"] = ("A Casal de' Pazzi c'è il nome di una famiglia che Firenze provò a cancellare. È via di Casal de' Pazzi. Ma chi erano? "
    "I Pazzi sono banchieri fiorentini. Nel Quattrocento restaurano un casale qui, a nord di Pietralata: è da loro che la zona prende il nome. "
    "A Firenze però comandano i Medici, e i Pazzi organizzano una congiura. "
    "Il 26 aprile 1478 attaccano Lorenzo il Magnifico e suo fratello Giuliano: Giuliano muore, Lorenzo si salva. "
    "La vendetta è totale: i Pazzi vengono arrestati o esiliati, perdono tutti i beni. "
    "E poi la condanna della memoria: il loro nome non deve più comparire nei documenti, e i loro stemmi vengono cancellati dalla città, perfino dalle monete. "
    "Firenze li ha cancellati. Roma, invece, li ricorda ancora, su una via e su un casale. "
    "E tu, hai mai visto la torre di Casal de' Pazzi?")
HOOK["pietralata_4"] = ["Il nome di una famiglia che", "Firenze provò a cancellare"]
ASK["pietralata_4"] = ["Hai mai visto la torre", "di Casal de' Pazzi?"]
FONTI["pietralata_4"] = "Nome dal casale restaurato dalla famiglia fiorentina dei Pazzi nel XV secolo, casale-torre su via Zanardini: voce Casal de' Pazzi (data/wiki/casaldepazzi.json). 26 aprile 1478, Giuliano ucciso e Lorenzo ferito, arresti, esili, confische, divieto del nome nei documenti e stemmi cancellati anche dai fiorini: voce Congiura dei Pazzi (data/wiki/congiurapazzi.json)."

# ---------------------------------------------------------------- Centocelle (Municipio V)
T3["centocelle_3"] = ("Ai Gordiani c'è la via di un imperatore che salì al trono a ottant'anni e regnò venti giorni. È via dei Gordiani. Ma chi erano? "
    "Sono tre imperatori del terzo secolo: nonno, figlio e nipote, tutti di nome Gordiano. "
    "Il primo, Gordiano, ha già circa ottant'anni quando lo mandano a governare l'Africa. "
    "Nel 238 lì lo proclamano imperatore, insieme al figlio. Ma il figlio muore in battaglia, e il loro regno finisce dopo appena venti giorni. "
    "La famiglia aveva una villa sulla Prenestina. Gli storici antichi raccontano un portico di duecento colonne, di quattro marmi diversi, e terme tra le più belle di Roma. "
    "Oggi i suoi resti sono un parco, a due passi da Centocelle: Villa Gordiani. "
    "E tu, che cosa fai a Villa Gordiani?")
HOOK["centocelle_3"] = ["Imperatore a ottant'anni,", "durò venti giorni"]
ASK["centocelle_3"] = ["Che cosa fai", "a Villa Gordiani?"]
FONTI["centocelle_3"] = "Gordiano I proconsole in Africa a circa 80 anni, regno di soli venti giorni dopo la morte del figlio: voce Gordiano I (data/wiki/gordiano1.json). Villa sulla Prenestina attribuita ai tre Gordiani, portico di duecento colonne di quattro marmi e terme secondo la Historia Augusta, parco archeologico, borgata Gordiani: voce Villa Gordiani (data/wiki/villagordiani.json)."

T3["centocelle_4"] = ("A Tor Pignattara c'è una via che porta a un quartiere chiamato così per delle pentole. È via di San Marcellino. Ma chi era? "
    "Marcellino è un prete romano, ucciso nel 304, durante le persecuzioni di Diocleziano, insieme all'esorcista Pietro. "
    "Li seppelliscono qui, nelle catacombe sulla via Labicana, nella grande tenuta imperiale chiamata ai Due Allori, che arrivava fino a Centocelle. "
    "Sopra quelle tombe Costantino costruisce una basilica, e accanto un mausoleo: ci verrà sepolta sua madre, Elena. "
    "Per alleggerire la cupola, i costruttori mettono nel cemento delle anfore di terracotta, le pignatte. Da lì il nome: Tor Pignattara. "
    "E le reliquie dei due santi? Nel nono secolo partono per la Francia, e finiscono in un'abbazia in Germania. "
    "E tu, sei mai entrato nel mausoleo di Elena?")
HOOK["centocelle_4"] = ["Un quartiere che prende il nome", "dalle pentole"]
ASK["centocelle_4"] = ["Sei mai entrato", "nel mausoleo di Elena?"]
FONTI["centocelle_4"] = "Marcellino presbitero e Pietro esorcista martiri nel 304 sotto Diocleziano, sepolti ad Duas Lauros sulla Labicana, basilica, reliquie mandate in Francia da Gregorio IV e traslate a Seligenstadt da Eginardo (IX secolo): voce Marcellino e Pietro (data/wiki/marcellinopietro.json). Mausoleo costruito da Costantino, sepolcro di Elena, accesso da via di San Marcellino, Ad Duas Lauros fino a Centocelle: voce Mausoleo di Elena (data/wiki/mausoleoelena.json). Anfore («pignatte») nella cupola e nome Torpignattara: voce Torpignattara (data/wiki/torpignattara.json)."

# ---------------------------------------------------------------- Torre Angela (Municipio VI)
T3["torreangela_3"] = ("A Tor Bella Monaca la monaca non è mai esistita. È via di Tor Bella Monaca. Ma chi era? "
    "La zona prende il nome da una torre, citata per la prima volta nel 1317. Il proprietario? Un certo Pietro Monaca: un uomo, non una suora. "
    "Un altro della famiglia la fa chiamare torre di Paolo Monaco. "
    "Nel Cinquecento la torre passa alla basilica di Santa Maria Maggiore, e il nome comincia a cambiare: torre Pala monacha, poi, nel Seicento, Torre Bella Monica, Torre Belle Monache. "
    "Da queste parole storpiate nasce una leggenda: qui si sarebbe fermata santa Rita da Cascia, in viaggio verso Roma per il giubileo del 1450. "
    "La torre esiste ancora, su via di Torrenova. Nel Novecento l'hanno inglobata in una villa privata. "
    "E tu, la conoscevi la storia del nome di Tor Bella Monaca?")
HOOK["torreangela_3"] = ["A Tor Bella Monaca", "la monaca non è mai esistita"]
ASK["torreangela_3"] = ["La conoscevi la storia", "del nome di Tor Bella Monaca?"]
FONTI["torreangela_3"] = "Torre citata nel 1317, proprietà di Pietro Monaca, torre di Paolo Monaco, possesso di Santa Maria Maggiore nel XVI secolo, torre Pala monacha, Torre Bella Monica e Torre Belle Monache nel XVII secolo, leggenda della sosta di santa Rita per il giubileo del 1450, torre inglobata nel 1923 in una villa privata: voce Tor Bella Monaca (data/wiki/torbellamonaca.json). Torre su via di Torrenova: voce Torre Angela (data/wiki/torreangela_q.json)."

T3["torreangela_4"] = ("A Torre Angela c'è un viale per un artista che, invece di decorare palazzi, aprì scuole per i contadini. È viale Duilio Cambellotti. Ma chi era? "
    "Duilio Cambellotti nasce a Roma nel 1876. Non frequenta scuole d'arte: di sé dirà, sono un autodidatta. "
    "Disegna mobili, vetrate, manifesti, scene per il teatro. E nei suoi lavori torna sempre la stessa cosa: la spiga di grano. "
    "Perché la sua passione è la campagna: l'Agro romano, come si chiamava questa zona prima delle case. "
    "Nel 1905, con la scrittrice Sibilla Aleramo, Giovanni Cena e altri amici, apre le prime scuole per i contadini, ai margini delle paludi del Lazio. "
    "E nel 1911 porta a una grande mostra di Roma il lavoro di quelle scuole. "
    "Oggi su viale Cambellotti c'è una chiesa di Torre Angela. E tu, che cosa ci impari, nel tuo quartiere?")
HOOK["torreangela_4"] = ["Invece di decorare palazzi,", "aprì scuole per i contadini"]
ASK["torreangela_4"] = ["Che cosa ci impari,", "nel tuo quartiere?"]
FONTI["torreangela_4"] = "Autodidatta, mobili, vetrate, teatro, spiga di grano, scuole per i contadini dal 1905 con Marcucci, Cena, Balla e Sibilla Aleramo, mostra delle Scuole dell'Agro nel 1911: voce Duilio Cambellotti (data/wiki/cambellotti.json). Torre Angela zona dell'Agro romano, chiesa di Santa Maria Madre del Redentore su viale Duilio Cambellotti: voce Torre Angela (data/wiki/torreangela_q.json)."

# ---------------------------------------------------------------- Cinecittà (Municipio VII)
T3["cinecitta_3"] = ("All'Appio Claudio il quartiere porta il nome di un uomo cieco che, con un solo discorso, fermò la pace con un re. È viale Appio Claudio. Ma chi era? "
    "Appio Claudio è un politico romano del quarto secolo avanti Cristo. Da censore, nel 312, apre il Senato anche ai figli degli schiavi liberati. "
    "A lui si devono il primo acquedotto di Roma, l'Aqua Appia, e la via Appia. "
    "Da vecchio diventa cieco: la leggenda dice per l'ira degli dèi. "
    "Nel 280 avanti Cristo il re Pirro, dopo aver battuto i Romani, propone la pace. Appio Claudio si fa portare in Senato, e con un discorso la fa respingere. "
    "Secondo Cicerone, quel discorso è il primo testo latino mai trascritto e conservato. "
    "E tu, che cosa chiederesti, per l'Appio Claudio?")
HOOK["cinecitta_3"] = ["Cieco, con un solo discorso", "fermò la pace con un re"]
ASK["cinecitta_3"] = ["Che cosa chiederesti", "per l'Appio Claudio?"]
FONTI["cinecitta_3"] = "Quartiere Appio Claudio intitolato ad Appio Claudio Cieco: voce Appio Claudio (Roma) (data/wiki/q_appioclaudio.json). Censore nel 312 a.C., senato aperto ai figli di liberti, Aqua Appia, via Appia, cecità attribuita dalla leggenda all'ira degli dèi, orazione del 280 a.C. contro la pace con Pirro, primo testo letterario latino trascritto e conservato secondo Cicerone: voce Appio Claudio Cieco (data/wiki/appioclaudio_p.json)."

T3["cinecitta_4"] = ("A Tor Fiscale una torre alta trenta metri porta il nome di un mestiere. È via di Torre del Fiscale. Ma chi era il Fiscale? "
    "La torre è del Duecento, costruita da una famiglia ricca per controllare le sue terre, proprio dove si incrociano due acquedotti romani, il Claudio e il Marcio. "
    "Passa di mano in mano per secoli, finché nel Seicento la compra Filippo Foppi, tesoriere del papa. "
    "Il tesoriere, allora, si chiamava il fiscale: da quel momento la torre e la tenuta diventano del Fiscale. "
    "Duemila anni fa, qui passavano sei acquedotti. E dagli anni Trenta ai primi anni Settanta, sotto quegli archi, vivevano in baracche centinaia di famiglie venute dal Sud. "
    "Per loro, nel 1969, un prete, Roberto Sardelli, aprì una scuola dentro una baracca: la Scuola 725. "
    "E tu, sei mai passato sotto la Torre del Fiscale?")
HOOK["cinecitta_4"] = ["Una torre di trenta metri", "con il nome di un mestiere"]
ASK["cinecitta_4"] = ["Sei mai passato sotto", "la Torre del Fiscale?"]
FONTI["cinecitta_4"] = "Torre del XII-XIII secolo all'incrocio degli acquedotti Claudio e Marcio, alta circa 30 metri, costruita per il controllo dei possedimenti di una famiglia, acquistata nel Seicento da Filippo Foppi tesoriere pontificio detto «fiscale», sei acquedotti, baraccopoli dell'Acquedotto Felice (650 famiglie tra il 1936 e il 1973), Scuola 725 del 1969: voce Tor Fiscale (data/wiki/torrefiscale.json)."

# ---------------------------------------------------------------- Garbatella
T3["garbatella_3"] = ("Tra la Garbatella e San Paolo c'è la via di un santo di cui nessuno conosce il nome. È via di Sant'Adautto. Ma chi era? "
    "Una leggenda del settimo secolo racconta che, mentre il prete Felice viene ucciso, uno sconosciuto esce dalla folla e chiede di morire con lui. "
    "Di quell'uomo nessuno sa il nome: lo chiamano Adautto, dal latino adauctus, l'aggiunto. Ma un carme più antico, di papa Damaso, dice che erano fratelli, e preti tutti e due. "
    "Li seppelliscono insieme, qui vicino, nelle catacombe di Commodilla, che prendono il nome da una donna che forse donò il terreno. "
    "Nella cripta dei due santi, qualcuno graffia sul muro un avviso per i preti: non dicere ille secrita a bboce, non dire le preghiere segrete ad alta voce. "
    "È la più antica scritta che conosciamo in volgare, l'antenato dell'italiano. "
    "L'ingresso delle catacombe è nel parco di Commodilla, alla Garbatella. E tu, ci sei mai stato?")
HOOK["garbatella_3"] = ["Un santo di cui", "nessuno conosce il nome"]
ASK["garbatella_3"] = ["Sei mai stato", "nel parco di Commodilla?"]
FONTI["garbatella_3"] = "Adautto, l'«aggiunto», di cui non si conosceva il nome, unito al martirio di Felice; nome dalla fondatrice o donatrice del terreno; graffito in volgare nella cripta di Felice e Adautto, la più antica attestazione di uno scritto in volgare, «non dicere ille secrita a bboce»: voce Catacombe di Commodilla (data/wiki/commodilla.json). Ingresso nel Parco di Commodilla: voce Garbatella (data/wiki/garbatella.json)."

T3["garbatella_4"] = ("Alla Garbatella c'è il largo di un cantante che vendette un milione di dischi, ma il disco d'oro non glielo diedero mai. È largo Alvaro Amici. Ma chi era? "
    "Alvaro Amici nasce a Roma nel 1936 e passa l'infanzia alla Garbatella, negli anni della guerra. "
    "Durante l'occupazione tedesca, la sua famiglia nasconde in casa alcuni ebrei, e la sorella Wanda porta loro da mangiare. "
    "Lui comincia a lavorare già alle elementari. Poi la voce: gli stornelli, la canzone romana. "
    "Nel 1962 esce il suo primo disco, Stornelli romani: vende un milione di copie. Il disco d'oro però non gli viene consegnato, perché quei testi erano considerati troppo sboccati. "
    "Tra il 1980 e il 1982 canta anche qui, al teatro Palladium della Garbatella. "
    "E tu, quale stornello canteresti alla Garbatella?")
HOOK["garbatella_4"] = ["Un milione di dischi,", "ma niente disco d'oro"]
ASK["garbatella_4"] = ["Quale stornello canteresti", "alla Garbatella?"]
FONTI["garbatella_4"] = "Nascita a Roma nel 1936, infanzia alla Garbatella durante la guerra, famiglia che nasconde alcuni ebrei con la sorella Wanda che porta il cibo, lavoro dalle elementari, Stornelli romani del 1962 con un milione di copie e disco d'oro mai consegnato per «decoro» e «scurrilità» dei testi, spettacoli al Palladium della Garbatella tra il 1980 e il 1982: voce Alvaro Amici (data/wiki/alvaroamici.json). Largo Alvaro Amici alla Garbatella: OpenStreetMap."

# ---------------------------------------------------------------- Torrino (Municipio IX, EUR)
T3["torrino_3"] = ("All'EUR, a due passi dal Torrino, c'è la piazza di un uomo che da Roma accese il Cristo di Rio de Janeiro. È piazza Guglielmo Marconi. Ma chi era? "
    "Guglielmo Marconi nasce a Bologna nel 1874, e diventa uno dei padri delle telecomunicazioni moderne: la radio. "
    "Il 12 ottobre 1931, dalla stazione radio di Roma, manda un segnale verso Pisa, che lo rilancia in Brasile: e a Rio si accendono le luci della statua del Cristo Redentore. "
    "Marconi muore a Roma nel 1937. "
    "Due anni dopo commissionano allo scultore Arturo Dazzi un obelisco per lui, al centro del nuovo quartiere. Ma arriva la guerra e i lavori si fermano. "
    "Nel dopoguerra c'è chi lo vuole abbattere. Dazzi resiste, e l'obelisco viene inaugurato solo nel dicembre 1959. "
    "E tu, che cosa vedi passando sotto l'obelisco dell'EUR?")
HOOK["torrino_3"] = ["Da Roma accese", "il Cristo di Rio"]
ASK["torrino_3"] = ["Che cosa vedi passando", "sotto l'obelisco dell'EUR?"]
FONTI["torrino_3"] = "Nascita a Bologna nel 1874, morte a Roma nel 1937, segnale del 12 ottobre 1931 dalla stazione radio di Roma verso Pisa (Coltano) e ritrasmesso in Brasile per accendere le luci del Cristo Redentore: voce Guglielmo Marconi (data/wiki/marconi_g.json). Obelisco di Arturo Dazzi commissionato nel 1939, lavori interrotti con la guerra, ipotesi di demolizione, inaugurazione il 12 dicembre 1959: voce Obelisco di Marconi (data/wiki/obeliscomarconi.json)."

T3["torrino_4"] = ("All'EUR c'è il piazzale dell'uomo che scelse come simbolo un cane a sei zampe. È piazzale Enrico Mattei. Ma chi era? "
    "Enrico Mattei è il manager che dopo la guerra guida l'Agip, la società italiana del petrolio, e poi fonda l'ENI, l'Ente Nazionale Idrocarburi. "
    "Poi il metano: una scoperta dopo l'altra, la produzione cresce oltre ogni previsione. "
    "Nel 1952 l'Agip si dà un nuovo simbolo: il cane a sei zampe. "
    "E per la sede dell'ENI, tra il 1959 e il 1962, all'EUR si alza il Palazzo di vetro: ottantacinque metri e mezzo, ventidue piani. "
    "Per cinquant'anni, dopo San Pietro, è stato l'edificio più alto di Roma. "
    "Mattei muore nel 1962. "
    "E tu, che cosa vedi dal laghetto dell'EUR?")
HOOK["torrino_4"] = ["Scelse come simbolo", "un cane a sei zampe"]
ASK["torrino_4"] = ["Che cosa vedi", "dal laghetto dell'EUR?"]
FONTI["torrino_4"] = "Agip, metano, scoperte e produzione oltre le attese, logo del cane a sei zampe nel 1952, nascita dell'ENI: voce Enrico Mattei (data/wiki/mattei.json). Palazzo ENI in piazzale Enrico Mattei all'estremità del laghetto, costruito tra il 1959 e il 1962, alto 85,5 m, 22 piani, edificio più alto della capitale dopo San Pietro fino al 2012: voce Palazzo ENI (data/wiki/palazzoeni.json)."

# ---------------------------------------------------------------- Ostia
T3["ostia_3"] = ("A Ostia c'è il viale dell'uomo che volle fare di Roma una città di mare. È viale Paolo Orlando. Ma chi era? "
    "Paolo Orlando è un ingegnere: comincia a lavorare nei cantieri navali di famiglia, a Livorno. "
    "Dal 1907 al 1920 è assessore di Roma per l'Agro romano. E ha un'idea fissa: Roma non deve essere solo una capitale di uffici, ma anche una città di porto e di industrie, sul mare. "
    "Fonda il Comitato Pro Roma Marittima, lavora alla bonifica delle campagne e al porto di Ostia. "
    "Nel 1910 fa progettare il piano della nuova Ostia, che verrà realizzato solo in parte. "
    "È lui a fondare il moderno nucleo abitato di Ostia, e a ideare la ferrovia che la collega alla città. "
    "E tu, quante volte hai preso il trenino per Ostia?")
HOOK["ostia_3"] = ["Volle fare di Roma", "una città di mare"]
ASK["ostia_3"] = ["Quante volte hai preso", "il trenino per Ostia?"]
FONTI["ostia_3"] = "Famiglia Orlando di costruttori navali, assessore con delega all'Agro Romano dal 1907 al 1920, Comitato Pro Roma Marittima e SMIR, bonifica e porto di Ostia, piano regolatore di Ostia Nuova affidato nel 1910 e realizzato solo in parte, fondatore del moderno nucleo abitato di Ostia e ideatore della ferrovia: voce Paolo Orlando (data/wiki/paoloorlando.json)."

T3["ostia_4"] = ("A Ostia c'è la via di una madre che il figlio lasciò a terra con un trucco. È via Santa Monica. Ma chi era? "
    "Monica nasce nel 331 a Tagaste, in Africa. Il suo primo figlio è Agostino, che da giovane fa una vita disordinata. "
    "Quando Agostino decide di partire per Roma, lei vuole seguirlo. Ma lui, con uno stratagemma, la lascia a terra a Cartagine e si imbarca senza di lei. "
    "Monica passa la notte a piangere sulla tomba di san Cipriano. Lo racconta lo stesso Agostino, nelle Confessioni. "
    "Ma non si arrende: si imbarca anche lei, e lo raggiunge a Milano. Lì Agostino si converte, e nel 387 viene battezzato. "
    "Madre e figlio decidono di tornare in Africa, ma a Ostia, in attesa della nave, Monica muore. "
    "E tu, chi ti è venuto a cercare, quando sei partito?")
HOOK["ostia_4"] = ["Il figlio la lasciò a terra", "con un trucco"]
ASK["ostia_4"] = ["Chi ti è venuto a cercare,", "quando sei partito?"]
FONTI["ostia_4"] = "Nascita a Tagaste nel 331, Agostino primogenito, stratagemma per lasciarla a terra a Cartagine, notte sulla tomba di san Cipriano (Confessioni V,8,15), viaggio fino a Milano, battesimo del 387, morte a Ostia nel 387: voce Santa Monica (data/wiki/monica.json). Casa affittata a Ostia in attesa di una nave per l'Africa, malattia e morte in nove giorni: stessa voce."

# ---------------------------------------------------------------- Marconi (Municipio XI)
T3["marconi_3"] = ("A Marconi c'è il viale di uno scienziato che nel 1894 scriveva già della televisione. È viale Quirino Majorana. Ma chi era? "
    "Quirino Majorana nasce a Catania nel 1871. Ingegnere e fisico, a Roma diventa assistente del grande Pietro Blaserna. "
    "Nel 1894 pubblica un articolo sul problema della visione a distanza per mezzo dell'elettricità: un antenato della televisione. "
    "Dopo le scoperte di Marconi si mette a lavorare sulla radio, e dal 1903 fa le prime prove di telefonia senza fili. "
    "Dirige a Roma l'Istituto dei telefoni e dei telegrafi, poi insegna a Torino e a Bologna. "
    "Ed era lo zio di Ettore Majorana, il fisico scomparso nel 1938. "
    "Oggi il suo viale è la seconda strada di Marconi, quella che chiamano il Nuovo Trastevere. "
    "E tu, che cosa fai su viale Majorana?")
HOOK["marconi_3"] = ["Nel 1894 scriveva già", "della televisione"]
ASK["marconi_3"] = ["Che cosa fai", "su viale Majorana?"]
FONTI["marconi_3"] = "Nascita a Catania nel 1871, assistente di Blaserna, articolo del 1894 «Il problema della visione a distanza per mezzo dell'elettricità», radiotelefonia dal 1903 dopo Marconi, direttore dell'Istituto centrale dei telefoni e dei telegrafi di Roma, Torino e Bologna, zio di Ettore Majorana scomparso nel 1938: voce Quirino Majorana (data/wiki/majorana_q.json). Viale Quirino Majorana asse secondario di Marconi, «Nuovo Trastevere»: voce Marconi (zona di Roma) (data/wiki/marconi_q.json)."

T3["marconi_4"] = ("A Portuense c'è la chiesa di una santa che non è mai esistita. È via di Santa Passera. Ma chi era? "
    "Nessuna santa si è mai chiamata Passera. La chiesa è antichissima: nasce all'inizio del quinto secolo sulla riva del Tevere, sopra un mausoleo romano. "
    "Secondo la tradizione, proprio qui sbarcarono dall'Egitto i resti di due santi di Alessandria, Ciro e Giovanni. "
    "Per questo nei documenti del Medioevo la chiesa si chiama Sancti Abbacyri: dell'abate Ciro. "
    "Poi, nel Trecento, a forza di dirlo, Abbaciro diventa Pacera, e infine Passera. "
    "Un documento del 1317 parla già di un terreno nel luogo detto Santa Pacera. "
    "Così una santa inventata dalla lingua ha dato il nome alla chiesa e alla strada. "
    "E tu, sei mai sceso fino a Santa Passera, sul Tevere?")
HOOK["marconi_4"] = ["La chiesa di una santa", "che non è mai esistita"]
ASK["marconi_4"] = ["Sei mai sceso fino", "a Santa Passera, sul Tevere?"]
FONTI["marconi_4"] = "Chiesa dell'inizio del V secolo sui resti di un mausoleo romano, nessuna santa di nome Passera, sbarco dei resti dei santi alessandrini Ciro e Giovanni, nome Sancti Abbacyri nei documenti dell'XI-XIII secolo, Pacera o Passera nel XIV secolo, documento del 1317: voce Chiesa di Santa Passera (data/wiki/santapassera.json)."

# ---------------------------------------------------------------- Monteverde (Municipio XII)
T3["monteverde_3"] = ("A Monteverde c'è la via di un giocatore d'azzardo che fu cacciato da un ospedale, e ne diventò il patrono. È via Camillo de Lellis. Ma chi era? "
    "Camillo nasce in Abruzzo nel 1550. Da ragazzo è pigro e attaccabrighe, e il padre lo manda a fare il soldato. "
    "Una piaga al piede lo porta a Roma, all'ospedale degli Incurabili. Guarisce, lo assumono come inserviente, ma lo mandano via: lavora poco. "
    "Torna alle armi, soldato di ventura, e si gioca tutto ai dadi. "
    "Poi cambia vita. Torna negli ospedali di Roma, e fonda un ordine di religiosi che curano i malati: i Ministri degli Infermi. "
    "Muore a Roma nel 1614. Dopo la guerra, il grande ospedale di Monteverde prende il suo nome: San Camillo. "
    "E tu, che ricordo hai del San Camillo?")
HOOK["monteverde_3"] = ["Cacciato da un ospedale,", "ne diventò il patrono"]
ASK["monteverde_3"] = ["Che ricordo hai", "del San Camillo?"]
FONTI["monteverde_3"] = "Nascita a Bucchianico nel 1550, giovane pigro e rissoso, carriera militare, piaga al piede, ospedale di San Giacomo degli Incurabili, allontanato per scarsa propensione al lavoro, soldato di ventura, vizio del gioco con i dadi, Ministri degli Infermi, morte a Roma nel 1614, patrono dei malati: voce Camillo de Lellis (data/wiki/camillo.json). Ospedale del Littorio rinominato dopo la guerra «ospedale di San Camillo de Lellis», nel quartiere Gianicolense: voce Azienda ospedaliera San Camillo-Forlanini (data/wiki/sancamillo.json)."

T3["monteverde_4"] = ("A Monteverde c'è la via di un ragazzo di Varese che morì a due passi da qui, difendendo Roma. È via Francesco Daverio. Ma chi era? "
    "Francesco Daverio nasce a Varese nel 1815. Nel 1848 combatte nelle Cinque Giornate di Milano. "
    "Poi Mazzini lo manda da Garibaldi come guida, perché conosce le strade del Varesotto: è lui a guidare la ritirata verso la Svizzera. "
    "L'anno dopo è a Roma, a difendere la Repubblica Romana dai Francesi. "
    "Il 3 giugno 1849 muore sotto il fuoco nemico, sul Gianicolo, quasi nelle stesse ore in cui a Villa Corsini cade un altro varesino, Enrico Dandolo. "
    "Meno di un mese dopo, vicino a Porta San Pancrazio, muore anche il terzo, Emilio Morosini. "
    "E tu, fino a dove arrivi a piedi, da Monteverde al Gianicolo?")
HOOK["monteverde_4"] = ["Un ragazzo di Varese", "morto a due passi da qui"]
ASK["monteverde_4"] = ["Fino a dove arrivi a piedi,", "da Monteverde al Gianicolo?"]
FONTI["monteverde_4"] = "Nascita a Varese nel 1815, Cinque Giornate, mandato da Mazzini come guida a Garibaldi, ritirata verso la Svizzera, difesa della Repubblica Romana, morte il 3 giugno 1849 sul Gianicolo quasi nelle stesse ore di Enrico Dandolo a Villa Corsini, Emilio Morosini caduto meno di un mese dopo presso Porta San Pancrazio: voce Francesco Daverio (data/wiki/daverio.json). Via Francesco Daverio a Monteverde: OpenStreetMap."

# ---------------------------------------------------------------- Aurelio (Municipio XIII)
T3["aurelio_3"] = ("All'Aurelio c'è il largo di un papa che, si dice, seppe della vittoria due giorni prima della notizia. È largo San Pio Quinto. Ma chi era? "
    "Antonio Ghislieri nasce in Piemonte nel 1504, e diventa frate domenicano con il nome di Michele. Diventa papa nel 1566, con il nome di Pio Quinto. "
    "Si dice spesso che sia stato il primo papa vestito di bianco: non è vero. I papi portavano già la talare bianca. Lui ci aggiunse sotto il saio bianco del suo ordine. "
    "Contro gli Ottomani mette insieme la Lega Santa, e il 7 ottobre 1571 la sua flotta vince a Lepanto. "
    "Secondo il racconto, due giorni prima dell'annuncio ufficiale il papa sapeva già della vittoria. "
    "All'Aurelio porta il suo nome una chiesa, e una strada: via del Casale di San Pio Quinto. "
    "E tu, sei mai entrato nella chiesa di San Pio Quinto?")
HOOK["aurelio_3"] = ["Seppe della vittoria", "due giorni prima"]
ASK["aurelio_3"] = ["Sei mai entrato nella chiesa", "di San Pio Quinto?"]
FONTI["aurelio_3"] = "Michele Ghislieri domenicano, papa dal 1566, falso «primo papa in bianco» e saio domenicano sotto le vesti papali, Lega Santa, Lepanto il 7 ottobre 1571, notizia avuta «per via soprannaturale» due giorni prima dell'annuncio ufficiale: voce Papa Pio V (data/wiki/piov.json). Chiesa di San Pio V su largo San Pio V e via del Casale di San Pio V all'Aurelio: voce Aurelio (Roma) (data/wiki/q_aurelio.json)."

T3["aurelio_4"] = ("All'Aurelio c'è la piazza di un papa che, da giovane, scalò il Monte Rosa da una parete mai salita prima. È piazza Pio Undicesimo. Ma chi era? "
    "Achille Ratti nasce a Desio nel 1857. Prete e studioso, ha una passione: la montagna. "
    "Il 31 luglio 1889 è il primo a raggiungere la cima del Monte Rosa dalla parete orientale. Pochi giorni dopo sale il Cervino, e l'anno dopo il Monte Bianco, aprendo una via nuova. "
    "Scrive per il Club Alpino Italiano, e dice che l'alpinismo non è roba da scavezzacolli, ma questione di prudenza e di coraggio. "
    "Nel 1922 diventa papa. E dal 1929 è il primo sovrano di un nuovo Stato: la Città del Vaticano, il cui confine è a due passi dall'Aurelio. "
    "E tu, quale vetta vorresti scalare?")
HOOK["aurelio_4"] = ["Un papa che scalò", "il Monte Rosa"]
ASK["aurelio_4"] = ["Quale vetta", "vorresti scalare?"]
FONTI["aurelio_4"] = "Nascita a Desio nel 1857, prima salita del Monte Rosa dalla parete orientale il 31 luglio 1889, Cervino il 7 agosto 1889, Monte Bianco nel 1890 con la via Ratti-Grasselli, Club Alpino Italiano, frase sull'alpinismo, papa dal 1922, primo sovrano della Città del Vaticano dal 7 giugno 1929: voce Papa Pio XI (data/wiki/pioxi.json). Piazza Pio XI tra le vie dei papi del quartiere Aurelio: voce Aurelio (Roma) (data/wiki/q_aurelio.json)."

# ---------------------------------------------------------------- Primavalle (Municipio XIV)
T3["primavalle_3"] = ("A Primavalle c'è la via di un cardinale che scriveva lettere d'amore a Lucrezia Borgia. È via Pietro Bembo. Ma chi era? "
    "Pietro Bembo nasce a Venezia nel 1470. Poeta e studioso, vive tra le corti italiane. "
    "A Ferrara conosce Lucrezia Borgia, allora moglie del principe Alfonso d'Este. Tra loro nasce un corteggiamento appassionato, fatto di lettere: forse rimase solo platonico. "
    "Ma Bembo è ricordato per un altro amore, quello per la lingua. Nel 1525 pubblica le Prose della volgar lingua: un libro decisivo per l'italiano che parliamo e scriviamo oggi. "
    "Nel 1539 diventa cardinale, e muore a Roma nel 1547. "
    "E proprio in via Pietro Bembo sono emersi i resti delle terme di una villa romana. "
    "E tu, che cosa scriveresti in una lettera, da Primavalle?")
HOOK["primavalle_3"] = ["Scriveva lettere d'amore", "a Lucrezia Borgia"]
ASK["primavalle_3"] = ["Che cosa scriveresti", "in una lettera, da Primavalle?"]
FONTI["primavalle_3"] = "Corteggiamento epistolare con Lucrezia Borgia a Ferrara, forse una relazione rimasta platonica, Prose della volgar lingua (1525), cardinale nel 1539, morte a Roma nel 1547: voce Pietro Bembo (data/wiki/bembo.json). Struttura termale di una villa rustica in via Pietro Bembo: voce Primavalle (data/wiki/q_primavalle.json)."

T3["primavalle_4"] = ("A Primavalle c'è la via di una famiglia che aveva una villa così bella da cambiare l'architettura d'Europa. Poi la lasciò cadere. È via della Pineta Sacchetti. Ma chi erano? "
    "I Sacchetti sono marchesi. Nel Seicento chiamano l'artista Pietro da Cortona a costruire la loro villa di campagna. "
    "Nasce il casino del Pigneto, sul crinale della collina, davanti alla valle Aurelia e ai giardini del Vaticano, accanto a una folta pineta. "
    "È un'opera che anticipa il Barocco, e influenza architetti in tutta Europa. "
    "Ma nel Settecento la villa va in rovina, e nel 1747 i Sacchetti la abbandonano. "
    "Della villa oggi non resta quasi nulla. Della pineta, invece, resta il nome: Pineta Sacchetti. "
    "E tu, che cosa ci faresti, in una villa sulla collina?")
HOOK["primavalle_4"] = ["Una villa che cambiò l'architettura.", "Poi la lasciarono cadere"]
ASK["primavalle_4"] = ["Che cosa ci faresti, in una", "villa sulla collina?"]
FONTI["primavalle_4"] = "Villa del Pigneto o villa Sacchetti progettata da Pietro da Cortona per i marchesi Sacchetti, sul crinale di fronte alla valle Aurelia e ai giardini vaticani, accanto alla pineta che diede il nome Pigneto e poi Pineto, oggi Pineta Sacchetti, opera che anticipa il Barocco e influenza architetti in tutta Europa, rovina dal Settecento e abbandono nel 1747: voce Villa del Pigneto (data/wiki/pigneto_sacchetti.json)."

# ---------------------------------------------------------------- Cassia (Municipio XV)
T3["cassia_3"] = ("A Prima Porta c'è la via di una villa nata da una gallina bianca caduta dal cielo. È via della Villa di Livia. Ma chi era? "
    "Livia Drusilla è la moglie di Augusto, il primo imperatore. Qui, al nono miglio della Flaminia, ha la sua villa di campagna. "
    "La leggenda racconta che un'aquila le fece cadere in grembo una gallina bianca, con un rametto d'alloro nel becco. "
    "Gli indovini le dissero di allevare i pulcini e di piantare il rametto: nacque un bosco di alloro, da cui gli imperatori coglievano i rami per i loro trionfi. "
    "Per questo la villa si chiamava ad gallinas albas: alle galline bianche. "
    "Nel 1863, qui, è stata ritrovata la famosa statua di Augusto di Prima Porta. "
    "E le galline? Sono ancora qui: a Labaro c'è viale delle Galline Bianche. "
    "E tu, ci sei mai passato?")
HOOK["cassia_3"] = ["Una villa nata da una gallina", "bianca caduta dal cielo"]
ASK["cassia_3"] = ["Sei mai passato da", "viale delle Galline Bianche?"]
FONTI["cassia_3"] = "Villa di Livia Drusilla moglie di Augusto, statua di Augusto loricato, leggenda dell'aquila che lascia cadere in grembo a Livia una gallina con un rametto di alloro, allevamento dei pulcini, bosco di alloro per i rami dei trionfi: voce Villa di Livia (data/wiki/villalivia.json). Villa di Livia ad gallinas albas al IX miglio della Flaminia, ritrovamento dell'Augusto di Prima Porta il 20 aprile 1863: voce Prima Porta (data/wiki/q_primaporta.json). Viale delle Galline Bianche a Labaro: OpenStreetMap."

T3["cassia_4"] = ("A Labaro c'è la via di un'imperatrice che vide il marito combattere contro suo fratello, proprio qui. È via Fausta. Ma chi era? "
    "Fausta è la figlia dell'imperatore Massimiano. Nel 307 sposa Costantino, per rafforzare l'alleanza tra le due famiglie. "
    "Ma il matrimonio è messo alla prova. Nel 310 è lei a svelare un complotto di suo padre contro il marito. "
    "E nel 312, a nord di Roma, Costantino affronta suo fratello, Massenzio. Costantino vince. Massenzio muore. "
    "Fausta diventa augusta, e madre di tre futuri imperatori. Muore nel 326. "
    "E il nome Labaro? Secondo una tradizione, nella battaglia di Saxa Rubra a Costantino cadde di mano il labaro, lo stendardo con le iniziali di Cristo. "
    "Un'altra ipotesi lo fa venire dalle rocce rosse della zona. E tu, quale delle due storie preferisci?")
HOOK["cassia_4"] = ["Il marito contro il fratello,", "proprio qui"]
ASK["cassia_4"] = ["Quale delle due storie", "preferisci?"]
FONTI["cassia_4"] = "Figlia di Massimiano, nozze con Costantino nel 307, complotto di Massimiano svelato nel 310, Massenzio fratello di Fausta sconfitto a Ponte Milvio nel 312, titolo di augusta, tre figli, morte nel 326: voce Fausta (data/wiki/fausta.json). Nome Labaro dal labarum caduto di mano a Costantino nella battaglia di Saxa Rubra del 312 o dalla corruzione di Rubrae (rocce rosse): voce Labaro (Roma) (data/wiki/labaro_q.json). Via Fausta a Labaro: OpenStreetMap."

if __name__ == "__main__":
    for k, v in T3.items():
        print(f"{k:16s} {len(v.split()):4d} parole")
