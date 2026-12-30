# Nomi, zone e voce delle pagine «da vicino» (Riccardo, 28/12/2026)

**Da qui in poi tutta la produzione segue queste regole**, in tutte le rubriche: ricerca, testi, voce, prime scritte, didascalie, eventi, partite. Se un altro documento dice una zona o un nome diverso, vale questo. Il registro di Riccardo: https://claude.ai/artifact/Vu4Ym5kvZfNfPEAChNrmqJ. Il file si rigenera da `ricerca/pagine.json` con `python3 ricerca/ricerca.py tabella`: si corregge quello, non questo.

## Le zone
1. **Una storia vale per una pagina solo se è in un quartiere della sua zona.** Stesso municipio o «lì vicino» non basta. `python3 ricerca/ricerca.py dove "<quartiere>"` dice di chi è.
2. Un posto che non è nell'elenco (una via, una villa, una borgata) prende la pagina del quartiere in cui cade sulla mappa. I luoghi già controllati sono nelle tabelle.
3. **Si produce solo per le pagine della prima tabella.** Dal 28/12 alle 14:19 ci sono tutte e 37, anche quelle ancora da creare (decisione di Riccardo): le 24 da creare le fa il turno delle pagine nuove (`nuove/PIANO.md`). Le zone senza pagina servono a sapere di chi è un quartiere: le loro storie non si fanno.
4. I reel già consegnati o programmati non cambiano pagina.

## La voce
1. **All'inizio del reel la voce e la prima scritta usano la formula della colonna «All'inizio».** Dopo bastano le forme brevi. I nomi doppi si leggono sempre con la «e»: Primavalle Torrevecchia diventa «nei quartieri Primavalle e Torrevecchia».
2. **Se la storia è in un quartiere preciso della zona, si nomina quello e si dice che è vicino al quartiere della pagina:** «A Don Bosco, vicino a Cinecittà». Nelle pagine con due nomi si cita il più vicino dei due. Se la frase diventa troppo lunga, basta il quartiere, senza nominare la pagina: «A Don Bosco».
3. Cassia, Roma Nord e Roma Centro non sono quartieri, quindi al posto di «vicino a» si dice: «A La Storta, lungo la Cassia», «A Labaro, a Roma Nord», «A Monti, nel centro di Roma».
4. Il gancio dei primi 5 secondi resta la prima cosa: il nome sta dentro la frase, non al suo posto.
5. **Un rione non è un quartiere** (Riccardo, 30/12/2026: «Prati è un rione e non un quartiere»). A voce, sullo schermo e nelle didascalie si dice «nel rione Prati», «rione Monti», mai «quartiere Prati». I rioni di Roma sono 22: Monti, Trevi, Colonna, Campo Marzio, Ponte, Parione, Regola, Sant'Eustachio, Pigna, Campitelli, Sant'Angelo, Ripa, Trastevere, Borgo, Esquilino, Ludovisi, Sallustiano, Castro Pretorio, Celio, Testaccio, San Saba, Prati. Le nostre pagine sui rioni: Prati, Roma Centro, Trastevere Testaccio. `tools/consegna.py` ferma un reel che sbaglia (`ricerca/rioni.py`).
6. **La storia è fuori dal rione o dal quartiere che dà il nome alla pagina** (Riccardo, 30/12, 21:49): si chiama il quartiere vero («Nel quartiere Della Vittoria, vicino al rione Prati»); se i posti sono più di uno, «nei quartieri vicini al rione Prati». Mai «nel rione Prati» per una cosa successa a Della Vittoria, al Trionfale o a Borgo. Vale per tutte le pagine, anche per eventi e partite: nella didascalia ogni posto ha il suo quartiere.
7. **Il quartiere di un posto si guarda sulla mappa, non si va a memoria:** `python3 nuove/nuove.py dove <lat> <lon>`. L'errore da non rifare (28/12): via dell'Acqua Bullicante detta «al Pigneto», mentre è a Tor Pignattara; il lago dell'ex Snia è nel Prenestino Labicano, vicino al Pigneto.


## Pagine che si producono

### Già aperte (14)

| Pagina | Municipio | All'inizio | Dopo | Quartiere preciso | Quartieri della zona |
|---|---|---|---|---|---|
| **Ostia** (`ostia`) | X | A Ostia | a Ostia | vicino a Ostia | Ostia Ponente, Ostia Levante, Ostia Antica, Stagni, Longarina, Castel Fusano, Idroscalo. Luoghi: Borghetto dei Pescatori, Castello di Giulio II |
| **Prati** (`prati`) | I | Nel rione Prati | a Prati | vicino al rione Prati | Prati, Della Vittoria, Trionfale, Borgo, Igea, Parco di Monte Mario. Luoghi: piazza Cavour, piazza Risorgimento, piazza Mazzini, piazzale Clodio, piazzale degli Eroi |
| **Monteverde** (`monteverde`) | XII | A Monteverde | a Monteverde | vicino a Monteverde | Monteverde Nuovo, Monteverde Vecchio, Colli Portuensi, Casaletto, Porta Portese, San Camillo, Villa Pamphili. Luoghi: Donna Olimpia |
| **Garbatella** (`garbatella`) | VIII | Alla Garbatella | alla Garbatella | vicino alla Garbatella | Garbatella, San Paolo, Ostiense, Valco San Paolo. Luoghi: Gazometro, Basilica di San Paolo |
| **Centocelle** (`centocelle`) | V | A Centocelle | a Centocelle | vicino a Centocelle | Centocelle, Alessandrino, Collatino, Villa Gordiani, Nuova Gordiani, Tor Tre Teste, Tor de' Schiavi, Villa de Sanctis, Villini Santa Maria, Quarticciolo, Prampolini |
| **Montesacro** (`montesacro`) | III | A Montesacro | a Montesacro | vicino a Montesacro | Monte Sacro, Conca d'Oro, Nuovo Salario, Prati Fiscali, Vigne Nuove, Sacco Pastore, Tufello, Val Melaina. Luoghi: Città Giardino e piazza Sempione, Ponte Nomentano, Parco delle Valli |
| **Pietralata** (`pietralata`); diventerà **Pietralata Colli Aniene** quando Facebook permette il cambio | IV | A Pietralata; con il nome nuovo, Nei quartieri Pietralata e Colli Aniene | a Pietralata, a Colli Aniene | vicino a Pietralata | Pietralata, Colli Aniene, Casal Bruciato, Monti Tiburtini, Casal Bertone, Portonaccio, Monti di Pietralata, San Romano, Verderocca, Tiburtino III, Casale Rocchi, Collatina Vecchia |
| **Torre Angela** (`torre-angela`) | VI | A Torre Angela | a Torre Angela | vicino a Torre Angela | Torre Angela, Tor Bella Monaca, Torre Maura, Giardinetti, Arcacci, Torre Gaia, Due Torri, Torrenova, Villa Verde, Fontana Candida, Tor Vergata, Carcaricola, Villaggio Breda |
| **Trieste-Salario** (`trieste-salario`) | II | Nei quartieri Trieste e Salario | al quartiere Trieste, al Salario (mai «a Trieste», che è la città) | vicino al quartiere Trieste, vicino al Salario | Trieste, Salario, Africano, Vescovio. Luoghi: Coppedè, Villa Paganini, piazza Vescovio, viale Libia, Sedia del Diavolo, piazza Fiume |
| **Marconi** (`marconi`) | XI | Nel quartiere Marconi | a Marconi | vicino a Marconi | Marconi, Portuense, Vigna Pia, Villa Bonelli, Pian Due Torri |
| **Aurelio** (`aurelio`); diventerà **Aurelio Boccea** dal 23/2/2027 circa | XIII e XIV | Nel quartiere Aurelio; con il nome nuovo, Nei quartieri Aurelio e Boccea | all'Aurelio, a Boccea | vicino all'Aurelio | Aurelio, Boccea, Cornelia, Gregorio VII, Baldo degli Ubaldi, Pineta Sacchetti, Cavalleggeri, Monti di Creta, Val Cannuta, Monte del Gallo, Valle Aurelia, Valle Aurelia Vecchia. Luoghi: Villa Carpegna, piazza Pio XI |
| **Cassia** (`cassia`) | XV | Nei quartieri lungo la Cassia (mai «quartiere Cassia») | lungo la Cassia | lungo la Cassia | Tomba di Nerone, San Godenzo, Due Ponti, Grottarossa, La Giustiniana, Veientana, La Storta, Isola Farnese, Olgiata, Cesano, Borgo di Cesano, Osteria Nuova, Anguillarese |
| **Eur Torrino** (`torrino`) | IX e VIII | Nei quartieri Eur e Torrino | all'Eur, al Torrino | vicino all'Eur, vicino al Torrino | Eur, Torrino Nord, Torrino Sud, Mostacciano, Mezzocammino, Decima, Ferratella, Acqua Acetosa Ostiense, Castellaccio, Tre Fontane, Ottavo Colle. Luoghi: Luneur, laghetto dell'Eur |
| **Cinecittà** (`cinecitta`) | VII | Nel quartiere Cinecittà | a Cinecittà | vicino a Cinecittà | Cinecittà Est, Lamaro, Don Bosco, Quadraro, Appio Claudio, Torre Spaccata, Cecafumo. Luoghi: gli studi di Cinecittà, piazza dei Consoli, Parco degli Acquedotti |

### Da creare, ma già in produzione (23)

| Pagina | Municipio | All'inizio | Dopo | Quartiere preciso | Quartieri della zona |
|---|---|---|---|---|---|
| **Acilia** (`acilia`) | X | Ad Acilia | ad Acilia | vicino ad Acilia | Acilia Centro, Acilia Nord, Acilia Sud, Monti di San Paolo, Dragona, Dragoncello, Villaggio San Francesco, Villaggio San Giorgio, Casal Bernocchi, Centro Giano, Casaletto di Giano, Bagnoletto, Tre Pizzi, Malafede, Giardino di Roma |
| **Roma Nord** (`roma-nord`) | XV | A Roma Nord (mai «quartiere Roma Nord») | a Roma Nord | a Roma Nord | Ponte Milvio, Vigna Clara, Collina Fleming, Farnesina, Camilluccia, Cortina d'Ampezzo, Foro Italico, Tor di Quinto, Grottarossa Valle Vescovo, Saxa Rubra, Labaro, Prima Porta, Valle Muricana, Santa Cornelia, Tiberina. Luoghi: corso Francia, Malborghetto |
| **Primavalle Torrevecchia** (`primavalle`) | XIV e XIII | Nei quartieri Primavalle e Torrevecchia | a Primavalle, a Torrevecchia | vicino a Primavalle, vicino a Torrevecchia | Primavalle, Torrevecchia Alta, Torrevecchia Bassa, Torresina, Quartaccio, Podere San Giusto, Podere Zara, Bastogi |
| **Roma Centro** (`roma-centro`) | I | Nel centro di Roma | in centro, oppure il rione della storia: a Monti, all'Esquilino | nel centro di Roma | Esquilino, Monti, Castro Pretorio, Campo Marzio, Ponte, Regola, Pigna, Celio, Parione, Sallustiano, Trevi, Colonna, Sant'Eustachio, Ludovisi, Sant'Angelo, Campitelli. Luoghi: Porta Pia |
| **Trastevere Testaccio** (`trastevere-testaccio`) | I | Nei rioni Trastevere e Testaccio | a Trastevere, a Testaccio | vicino a Trastevere, vicino a Testaccio | Trastevere, Testaccio, Ripa e Aventino, San Saba, Miani. Luoghi: Gianicolo, Villa Sciarra |
| **Parioli Flaminio** (`parioli-flaminio`) | II | Nei quartieri Parioli e Flaminio | ai Parioli, al Flaminio | vicino ai Parioli, vicino al Flaminio | Parioli, Flaminio, Pinciano, Villaggio Olimpico, Villa Ada, Villa Borghese, Valle Giulia, Acqua Acetosa. Luoghi: Auditorium Parco della Musica, MAXXI, Galleria Borghese |
| **Nomentano Bologna** (`nomentano-bologna`) | II e IV | Al Nomentano e a piazza Bologna | al Nomentano, a piazza Bologna, a San Lorenzo (mai «a Bologna», che è la città) | vicino al Nomentano, vicino a piazza Bologna | Nomentano, Italia (piazza Bologna), San Lorenzo, Sapienza, Pretorio, Verano, Collina Lanciani. Luoghi: Villa Torlonia, Policlinico Umberto I |
| **Talenti** (`talenti`) | III | Nel quartiere Talenti | a Talenti | vicino a Talenti | Talenti, Nuova Talenti, Santa Maria delle Grazie, Australiano, Casal Boccone |
| **Fidene Serpentara** (`fidene-serpentara`) | III | Nei quartieri Fidene e Serpentara | a Fidene, a Serpentara | vicino a Fidene, vicino a Serpentara | Fidene, Serpentara, Colle Salario, Porta di Roma, Settebagni, Bufalotta, Cinquina, Castel Giubileo, Villa Spada, Marcigliana, Tor San Giovanni |
| **San Basilio Ponte Mammolo** (`san-basilio-ponte-mammolo`) | IV | Nei quartieri San Basilio e Ponte Mammolo | a San Basilio, a Ponte Mammolo | vicino a San Basilio, vicino a Ponte Mammolo | San Basilio, Ponte Mammolo, Casal de' Pazzi, Casal Monastero, Torraccia, Rebibbia, San Cleto, Casal Tidei, Giardino Nomentano, Podere Rosa. Luoghi: carcere di Rebibbia, Parco di Aguzzano |
| **Pigneto Torpignattara** (`pigneto-torpignattara`) | V | Nei quartieri Pigneto e Torpignattara | al Pigneto, a Torpignattara | vicino al Pigneto, vicino a Torpignattara | Pigneto, Tor Pignattara, Prenestino Labicano, Quadraro Vecchio, Certosa. Luoghi: Mandrione |
| **Borghesiana Finocchio** (`borghesiana-finocchio`) | VI | Nei quartieri Borghesiana e Finocchio | alla Borghesiana, a Finocchio | vicino alla Borghesiana, vicino a Finocchio | Borghesiana, Finocchio, Valle Borghesiana, Belvedere, Grotte Celoni, Valle Fiorita, Rocca Cencia, Due Leoni, Torre Jacova, Pantano Borghese, Colle Mattia |
| **Ponte di Nona Lunghezza** (`ponte-di-nona-lunghezza`) | VI | Nei quartieri Ponte di Nona e Lunghezza | a Ponte di Nona, a Lunghezza | vicino a Ponte di Nona, vicino a Lunghezza | Nuova Ponte di Nona, Lunghezza, Castelverde, Villaggio Prenestino, Corcolle, Prato Fiorito, Colle degli Abeti, Colle Prenestino, Colle del Sole, Tavernelle, Villaggio Falcone, Colle Monfortani, Fosso San Giuliano, Osteria dell'Osa, San Vittorino |
| **San Giovanni** (`san-giovanni`) | VII | Nel quartiere San Giovanni | a San Giovanni | vicino a San Giovanni | Tuscolano San Giovanni, Appio San Giovanni, Furio Camillo, Tuscolano Lais, Casilina Vecchia |
| **Appio Latino** (`appio-latino`) | VII | Nel quartiere Appio Latino | all'Appio Latino | vicino all'Appio Latino | Appio Latino, Colli Albani, Alberone, Arco di Travertino, Tor Fiscale, Caffarella |
| **Morena** (`morena`) | VII | Nel quartiere Morena | a Morena | vicino a Morena | Morena, Romanina, Campo Romano, Centroni, Osteria del Curato, Nuova Tor Vergata, Tor di Mezzavia, Vermicino, Ponte Linari Barcaccia, Gregna Sant'Andrea, Valle Marciana |
| **Spinaceto Trigoria** (`spinaceto-trigoria`) | IX | Nei quartieri Spinaceto e Trigoria | a Spinaceto, a Trigoria | vicino a Spinaceto, vicino a Trigoria | Spinaceto, Tor de' Cenci, Vitinia, Casal Brunori, Tre Pini, Villaggio Azzurro, Castel di Decima, Castel Romano, Trigoria, Trigoria Alta, Vallerano, La Castelluccia, Monte Migliore, La Selvotta, Schizzanello, Spregamore, Falcognana, Castel di Leva, Divino Amore, Santa Fumia, La Torretta, Santa Palomba |
| **Infernetto Palocco** (`infernetto-palocco`) | X | Nei quartieri Infernetto e Casal Palocco | all'Infernetto, a Casal Palocco | vicino all'Infernetto, vicino a Casal Palocco | Infernetto, Casal Palocco, Nuova Palocco, Axa, Madonnetta, La Lingua |
| **Magliana** (`magliana`) | XI | Alla Magliana | alla Magliana | vicino alla Magliana | Magliana, Trullo, Colle del Sole, Monte delle Capre, Monte Cucco, Parrocchietta, Muratella, Parco de' Medici, Ponte Galeria, Piana del Sole, Spallette, Borgata Petrelli, Monte Stallonara, Pisana Parco della Pace |
| **Pisana Casetta Mattei** (`pisana-casetta-mattei`) | XI e XII | Nei quartieri Pisana e Casetta Mattei | alla Pisana, a Casetta Mattei | vicino alla Pisana, vicino a Casetta Mattei | Casetta Mattei, Corviale, Tenuta dei Massimi, La Pisana, Bravetta, Colle Massimo, Villa Troili, Pisana Brava |
| **Casalotti** (`casalotti`) | XIII e XII | A Casalotti | a Casalotti | vicino a Casalotti | Casalotti, Montespaccato, Monte del Marmo, Santa Rufina, Pantan Monastero, Collina delle Muse, Castel di Guido, Casal Selce, Maglianella, Massimina, Casal Lumbroso, Colle Aurelio, Santa Cecilia, Malagrotta |
| **Balduina** (`balduina`) | XIV | Alla Balduina | alla Balduina | vicino alla Balduina | Balduina, Monte Mario, Pineta Sacchetti-Gemelli, Igea Trionfale, Pineto, Insugherata, Monte Ciocci. Luoghi: Policlinico Gemelli |
| **Ottavia Palmarola** (`ottavia-palmarola`) | XIV | Nei quartieri Ottavia e Palmarola | a Ottavia, a Palmarola | vicino a Ottavia, vicino a Palmarola | Ottavia, Palmarola, Selva Candida, Selva Nera, Valle Santa, Cerquette Grandi, Tragliatella, Castelluccia, Sant'Andrea, Cacciarella, Santa Maria di Galeria, Casale San Nicola, Santa Maria della Pietà. Luoghi: Casal del Marmo |

## Zone senza pagina in questa fase (5)

Le storie di questi quartieri non si producono per nessuna pagina.

| Zona | Municipio | Quartieri |
|---|---|---|
| Montagnola Tor Marancia | VIII | Montagnola, Tor Marancia, Roma 70, Ardeatino, Grotta Perfetta, Fotografia, Annunziatella, Appia Antica, Torricola, Cornacchiole. Luoghi: piazza dei Navigatori, Fosse Ardeatine |
| Laurentina Cecchignola | IX | Laurentino, Fonte Ostiense, Fonte Laurentina, Giuliano Dalmata, Fonte Meravigliosa, Cecchignola, Colle di Mezzo, Millevoi, Colle dei Pini, Tor Pagnotta |
| Settecamini Case Rosse | IV | Settecamini, Case Rosse, Tecnopolo, Sant'Alessandro, Pratolungo, Casale Cavallari |
| Tor Sapienza La Rustica | V e IV | Tor Sapienza, La Rustica, Longoni, Maggiolino, Casale Caletto, Casale Rosso, Torre di Salone, Tor Cervara |
| Quarto Miglio Statuario | VII | Quarto Miglio, Statuario, Capannelle, Villaggio Appio |

## Idee aperte
- Torre Angela: a febbraio 2027 rivedere il nome: «Tre Torri» (idea di Riccardo, non decisa).

## Da sistemare
- **Frasi fisse da registrare di nuovo** (quando c'è credito per le voci): Il weekend e Tutti al campo di Trieste-Salario dicono ancora «nel quartiere Trieste-Salario» e «A Trieste-Salario», quelli di Primavalle solo «Primavalle». Finché le voci nuove non ci sono, `weekend/amici.json` e `calcio-campo/aperture.json` non si toccano: il testo deve essere uguale alla voce registrata, se no il montaggio si ferma.
