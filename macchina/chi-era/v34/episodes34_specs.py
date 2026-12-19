# Schede delle puntate 3 e 4 (eseguite dentro episodes34.py: P, D, C, plaque, closing, sfx, V34, STREET, DISPLAY già definiti)

# ---------------------------------------------------------------- Trieste-Salario 3 · via di Priscilla
s = "trieste_3"
STREET[s] = ("Via", "di Priscilla")
V34[s] = dict(
    zone="Trieste", subs_from=C(s, "È via"), music="antica_2",
    hook3={"img": "File:Primi Presepi.jpg", "credit": "Foto KAI40 · CC BY-SA 3.0", "zoom": (1.0, 1.07), "dark": 0.30},
    scenes=[
        plaque(s, "È via", "Trieste · Municipio II"),
        P(s, "print", "Priscilla è", "File:Consecrated Virgin, praying with Orans position, wearing dalmatic, tunic, and veil, from the Catacomb of Priscilla, 3rd century AD cropped.jpg",
          "Una donna in preghiera, dipinta nelle catacombe di Priscilla", "padrona", credit="Disegno da un affresco del III secolo · pubblico dominio"),
        P(s, "print", "forse la fondatrice", "File:Abraham chooses a spot for the sacrifice of Isaac, from the book Die Malereien der Katakomben Roms, plate 78, levels altered.jpg",
          "Un affresco del cimitero di Priscilla", "cimitero", credit="Affresco del III secolo, da Wilpert · pubblico dominio"),
        D(s, "Acilii,", "ACILII", "una famiglia di senatori"),
        P(s, "photo", "senatori.", None, "Sotto i campi di Priscilla, sulla via Salaria", "campi,", file=f"{ROOT}/data/maps/trieste_3_cat.png", credit=OSM,
          zoom=[1.15, 1.22], **{"from": [0.42, 0.52], "to": [0.42, 0.54]}),
        D(s, "tredici chilometri", "13 KM", "di gallerie nel tufo"),
        P(s, "photo", "le catacombe di", "File:Catacombe di Priscilla, Rome - Fresco of a Christian Agape feast - Fractio panis - Greek chapel - 2nd - 4th century.jpg",
          "La Cappella greca, nelle catacombe di Priscilla", "Salaria.", credit="Affresco della Cappella greca, II-IV secolo · pubblico dominio", zoom=[1.05, 1.15]),
        P(s, "print", "Sulle pareti", "File:Catacomb of Priscilla - Annunciation.jpg", "Un altro affresco di Priscilla, in un disegno dell'Ottocento", "pareti",
          credit="Disegno da un affresco del III secolo · pubblico dominio"),
        P(s, "print", "E nel soffitto", "File:Isaias predicts the birth of the Messiah from the Virgin, from the from the book Die Malereien der Katakomben Roms, plate 22.jpg",
          "Il soffitto di una nicchia, III secolo", "nicchia,", credit="Affresco del III secolo, da Wilpert · pubblico dominio",
          zoom=[1.08, 1.22], **{"from": [0.5, 0.45], "to": [0.5, 0.42]}),
        P(s, "photo", "con il Bambino", "File:Primi Presepi.jpg", "La Madonna col Bambino e il profeta che indica la stella", "stella.", zoom=[1.15, 1.3], **{"from": [0.3, 0.4], "to": [0.3, 0.3]}),
        P(s, "print", "È una delle", "File:Les catacombes de Saint Calixte 1909 (151267747).jpg",
          "«La più antica immagine della Vergine», in un libro del 1909", "Natività", credit="Libro del 1909 · pubblico dominio", zoom=[1.0, 1.08]),
    ],
    closing=closing(s, "E tu, sei", "E tu, sei"),
    sfx=[sfx("ruinwind", C(s, "gallerie:"), -19, 0.0, dur=4.0, fade_out=1.5)],
)

# ---------------------------------------------------------------- Trieste-Salario 4 · via di Santa Costanza
s = "trieste_4"
STREET[s] = ("Via", "di Santa Costanza")
V34[s] = dict(
    zone="Trieste", subs_from=C(s, "È via"), music="antica_3",
    hook3={"img": "File:Mausoleo di Santa Costanza - interno.jpg", "credit": "Foto Grosseto2 · CC BY 4.0", "zoom": (1.0, 1.07), "dark": 0.30},
    scenes=[
        plaque(s, "È via", "Trieste · Municipio II"),
        P(s, "photo", "Si chiamava", "File:Colossal head of Constantine (M.C. inv. 1072), August 24, 2021.jpg", None, None,
          credit="Foto D. Benjamin Miller · pubblico dominio", namecard={"title": "Costantino", "sub": "suo padre, l'imperatore", "cue": C(s, "Costantino.")}),
        D(s, "re dei re", "RE DEI RE", "il titolo del marito,", "Annibaliano"),
        P(s, "photo", "Poi sposa", "File:Roma Costanza mosaico legge.jpg", "Un mosaico del mausoleo di Costantina", "Gallo,", credit="Foto Gaux · CC BY-SA 4.0"),
        P(s, "photo", "Verso il 340", "File:Mausoleo di Santa Costanza - esterno.jpg", "Il mausoleo, sulla Nomentana", "mausoleo", credit="Foto Grosseto2 · CC BY 4.0"),
        P(s, "print", "un edificio rotondo", "File:Mosaico della cupola di S. Costanza, 1620 - Archivio Accademia delle Scienze Torino, Millon 48 13 259.jpg",
          "I mosaici della cupola, disegnati nel 1620", "mosaici.", credit="Disegno di P. S. Bartoli · pubblico dominio"),
        P(s, "photo", "Poi nasce", "File:Sant'Agnese fuori le mura (Rome) - Inside.jpg", "Sant'Agnese fuori le mura", "Agnese.", credit="Foto Livioandronico2013 · CC BY-SA 4.0"),
        P(s, "photo", "Così il suo", "File:Mausoleo di Santa Costanza - interno.jpg", "Santa Costanza", "chiesa,", zoom=[1.15, 1.05]),
        P(s, "photo", "Il suo sarcofago", "File:Sarcophagus of Constantia, 4th cent., Vatican Museums (48759142503).jpg", "Il sarcofago di porfido, ai Musei Vaticani", "porfido,",
          credit="Foto Richard Mortel · CC BY 2.0"),
    ],
    closing=closing(s, "E tu, sei", "E tu, sei", img="File:2024-05-09-Mausoleo-di-Santa-Constanza-Via-Nomentana.jpg", credit="Foto Gunnar Klack · CC BY-SA 4.0",
                    zoom=(1.1, 1.0), chip="Santa Costanza, sulla Nomentana"),
    sfx=[],
)

# ---------------------------------------------------------------- Prati 3 · via Crescenzio
s = "prati_3"
STREET[s] = ("Via", "Crescenzio")
V34[s] = dict(
    zone="Prati", subs_from=C(s, "È via"), music="medievale_b",
    hook3={"img": "File:Castel Sant'Angelo at dusk, Rome, Italy.jpg", "credit": "Foto Jebulon · CC0", "zoom": (1.0, 1.07), "dark": 0.28},
    scenes=[
        plaque(s, "È via", "Prati · Municipio I"),
        D(s, "dei nobili", "X SECOLO", "il capo dei nobili romani"),
        P(s, "print", "L'imperatore,", "File:Meister des Evangeliars Ottos III. 001.jpg", None, None, credit="Vangelo di Ottone III, intorno al 1000 · pubblico dominio",
          namecard={"title": "Ottone III", "sub": "l'imperatore bambino", "cue": C(s, "Ottone")}),
        D(s, "patrizio dei", "PATRIZIO", "dei Romani"),
        P(s, "print", "governa la città", "File:Castel Sant'Angelo e il ponte antistante, 1549 - Archivio Accademia delle Scienze Torino, Millon 48 14 107.jpg",
          "Roma e Castel Sant'Angelo, in un'incisione del 1549", "città", credit="Incisione di Enea Vico (?), 1549 · pubblico dominio"),
        P(s, "print", "Quando l'imperatore", "File:Gregor V. krönt Otto III..jpg", "Ottone III incoronato dal papa, in una cronaca del Quattrocento", "scende",
          credit="Cronaca di Martino di Troppau, 1460 circa · pubblico dominio"),
        P(s, "photo", "Nel 998", "File:Castel Sant'Angelo in Rome (9).jpg", "998 · Crescenzio si chiude nel castello", "chiude", credit="Foto Krzysztof Golik · CC BY-SA 4.0"),
        P(s, "print", "Resiste", "File:Castel Sant'Angelo, Giovanni Battista Piranesi.jpg", "Ad aprile il castello cade", "cade:", credit="G. B. Piranesi · pubblico dominio"),
        P(s, "photo", "La via che", None, "Via Crescenzio arriva fino al castello", "castello.", file=f"{ROOT}/data/maps/prati_3.png", credit=OSM, zoom=[1.18, 1.1]),
    ],
    closing=closing(s, "E tu, sei", "E tu, sei", img="File:Top of Castel Sant'Angelo.jpg", credit="Foto Livioandronico2013 · CC BY-SA 4.0", zoom=(1.1, 1.0),
                    chip="In cima a Castel Sant'Angelo"),
    sfx=[sfx("battle", C(s, "Resiste"), -18, 0.0, dur=4.0, fade_out=1.5)],
)

# ---------------------------------------------------------------- Prati 4 · piazza Cavour
s = "prati_4"
STREET[s] = ("Piazza", "Cavour")
V34[s] = dict(
    zone="Prati", subs_from=C(s, "È piazza"), music="otto_3",
    hook3={"img": "File:Statue Cavour front courthouse, Rome, Italy.jpg", "credit": "Foto Jebulon · CC0", "zoom": (1.0, 1.06), "dark": 0.28, "from": (0.5, 0.35)},
    scenes=[
        P(s, "photo", "d'Italia.", "File:Monument to Camillo Benso di Cavour, Rome, Italy.jpg", None, None, credit="Foto Jebulon · CC0", zoom=[1.12, 1.02]),
        plaque(s, "È piazza", "Prati · Municipio I"),
        P(s, "print", "Camillo Benso", "File:Cavour 1841 by Paolo Bozzini.jpg", None, None,
          credit="Paolo Bozzini, 1841 · pubblico dominio", namecard={"title": "Camillo Benso, conte di Cavour", "sub": "1810–1861", "cue": C(s, "Torino")}),
        P(s, "print", "È lui a guidare", "File:Dal ritratto di Camillo Cavour, dipinto da Francesco Hayez.jpg", "Guida il governo del Piemonte", "governo",
          credit="Incisione dal ritratto di Francesco Hayez · pubblico dominio"),
        D(s, "marzo 1861", "25 MARZO 1861", "«la capitale deve essere Roma»"),
        P(s, "print", "dice in Parlamento", "File:Camillo Benso Cavour di Ciseri.jpg", "Cavour nel 1861, ritratto di Antonio Ciseri", "Parlamento",
          credit="Antonio Ciseri, 1861 · pubblico dominio"),
        P(s, "print", "Due giorni dopo", "File:Ritratto del conte Camillo Benso di Cavour.jpg", "«Libera Chiesa in libero Stato»", "libera Chiesa",
          credit="Litografia di Giacinto Pin · pubblico dominio"),
        D(s, "Il 6 giugno", "6 GIUGNO 1861", "a Torino"),
        P(s, "print", "a Torino, muore", "File:Francesco Di Bartolo, ritratto di Camillo Benso conte di Cavour, acquaforte, Archivio Storico della città di Torino.jpg",
          "Muore a cinquant'anni", "cinquant'anni.", credit="Acquaforte di Francesco Di Bartolo · pubblico dominio"),
        P(s, "print", "A Roma la sua", "File:Monumento a Cavour - Roma italiana, 1870-1895 (page 445 crop).jpg", "Il monumento di Stefano Galletti", "1885",
          credit="Illustrazione da «Roma italiana, 1870-1895» · pubblico dominio"),
        P(s, "print", "e la finiscono", "File:Roma, monumento a Camillo Cavour. Xilografia.jpg", "Finito dieci anni dopo", "finiscono", credit="Xilografia d'epoca · CC0"),
        P(s, "photo", "al centro di", "File:Roma - Monumento statua Camillo Benso Conte di Cavour (42766522722).jpg", "Davanti al Palazzaccio", "Palazzaccio.",
          credit="Foto Fred Romero · CC BY 2.0"),
    ],
    closing=closing(s, "E tu, ti", "E tu, ti", img="File:Piazza Cavour Rom2.jpg", credit="Foto Rabax63 · CC BY-SA 4.0", zoom=(1.12, 1.0), chip="I giardini di piazza Cavour"),
    sfx=[],
)

# ---------------------------------------------------------------- Montesacro 3 · via di Sacco Pastore
s = "montesacro_3"
STREET[s] = ("Via", "di Sacco Pastore")
V34[s] = dict(
    zone="Montesacro", subs_from=C(s, "È via"), music="antica_1",
    hook3={"img": "File:Homo neanderthalensis skull - National Museum of Natural History (8587341141).jpg", "credit": "Foto Adam Foster · CC BY 2.0",
           "zoom": (1.0, 1.07), "dark": 0.25},
    scenes=[
        P(s, "photo", "Eppure", "File:Aniene da Ponte Nomentano.JPG", "L'Aniene, a Montesacro", "donna", credit="Foto Patafisik · pubblico dominio"),
        plaque(s, "È via", "Monte Sacro · Municipio III"),
        P(s, "photo", "Sacco Pastore è", None, "Sacco Pastore, lungo l'Aniene", "Aniene.", file=f"{ROOT}/data/maps/montesacro_3_wide.png", credit=OSM, zoom=[1.0, 1.1]),
        D(s, "gli operai", "1929", "un cranio nella cava di ghiaia"),
        P(s, "photo", "Lo portano", "File:National Museum of Natural History (8587341141) CROP.jpg", "È un Neanderthal", "Neanderthal.", credit="Foto Adam Foster · CC BY 2.0"),
        P(s, "photo", "Nel 1935", "File:Skull of Neanderthal from Sacopastore, Welcome to the Neandertals, Brno, 187897.jpg", "1935 · un secondo cranio, a tre metri di profondità",
          "secondo,", credit="Foto Zde · CC BY-SA 4.0"),
        P(s, "photo", "Insieme ai crani", "File:Elephas antiquus Rom (cropped).JPG", "Lo scheletro di un elefante dalle zanne dritte", "elefanti",
          credit="Foto Diagram Lajard · CC0", zoom=[1.25, 1.32], **{"from": [0.45, 0.38], "to": [0.55, 0.38]}),
        P(s, "photo", "qui, allora", "File:Straight tusked elephant Eemian landscape.jpg", "Un elefante dalle zanne dritte, ricostruito", "natura.",
          credit="Brennan Stokkermans · CC BY 4.0"),
        P(s, "photo", "Solo nel 1941", "File:Homo neanderthalensis skull - National Museum of Natural History (8587341141).jpg", "1941 · Saccopastore 1 era una giovane donna", "donna.",
          zoom=[1.2, 1.1]),
        P(s, "photo", "Oggi quella", None, "Sacco Pastore, lungo l'Aniene", "Nomentana.", file=f"{ROOT}/data/maps/montesacro_3.png", credit=OSM, zoom=[1.18, 1.1]),
    ],
    closing=closing(s, "E tu, sapevi", "E tu, sapevi", img="File:Reproducción de Palaeoloxodon antiquus.jpg", credit="Foto Jl FilpoC · CC BY-SA 4.0",
                    zoom=(1.1, 1.0), chip="Un elefante dalle zanne dritte, a grandezza naturale"),
    sfx=[],
)

# ---------------------------------------------------------------- Montesacro 4 · piazza Pier Carlo Talenti
s = "montesacro_4"
STREET[s] = ("Piazza", "Pier Carlo Talenti")
V34[s] = dict(
    zone="Talenti", subs_from=C(s, "È piazza"), music="otto_2",
    hook3={"img": "File:Roma (Q. Monte Sacro Alto) - S. Ponziano 01.JPG", "credit": "Foto Croberto68 · CC BY-SA 3.0", "zoom": (1.0, 1.07), "dark": 0.30},
    scenes=[
        plaque(s, "È piazza", "Talenti · Municipio III"),
        D(s, "il fratello", "I TALENTI", "Pier Carlo, il maggiore,", "e Achille"),
        P(s, "photo", "Nel 1925", "File:Paris - Bonhams 2015 - Lancia Lambda Torpedo Lungo Tourer - 1925 - 001.jpg", "Un'automobile del 1925", "automobile.",
          credit="Foto Thesupermat · CC BY-SA 4.0"),
        P(s, "photo", "La sua famiglia", "File:MAPPA TALENTI.jpg", "Il quartiere Talenti, a nord di Montesacro", "tenuta", credit="Robvnec · CC0"),
        P(s, "print", "negli anni", "File:Evening in the Roman Campagna (c.1899), by Giulio Aristide Sartorio.jpg", "Pecore nella campagna romana (Sartorio, 1899 circa)", "pecore",
          credit="Giulio Aristide Sartorio · pubblico dominio"),
        D(s, "Poi, nei primi", "ANNI '60", "si comincia a costruire"),
        P(s, "photo", "il Comune", None, "Quei terreni, oggi", "terreni.", file=f"{ROOT}/data/maps/montesacro_4_wide.png", credit=OSM, zoom=[1.0, 1.1]),
        P(s, "photo", "È Achille", "File:Roma (Q. Monte Sacro Alto) - S. Liborio 01.JPG", "Talenti, oggi", "quartiere:", credit="Foto Croberto68 · CC BY-SA 3.0"),
        P(s, "photo", "palazzi di quattro", "File:Roma (Q. Monte Sacro Alto) - S. Achille 01.JPG", "Palazzi di pochi piani, a Talenti", "palazzi", credit="Foto Croberto68 · CC BY-SA 3.0"),
        P(s, "photo", "e strade dedicate", "File:Roma (Q. Monte Sacro Alto) - S. Mattia 03.JPG", "Via Corrado Alvaro: uno scrittore", "scrittori.", credit="Foto Croberto68 · CC BY-SA 3.0"),
        P(s, "photo", "Il quartiere prende", "File:Roma (Q. Monte Sacro Alto) - S. Giovanni Crisostomo 01.JPG", "Talenti", "famiglia,", credit="Foto Croberto68 · CC BY-SA 3.0"),
        P(s, "photo", "e la piazza", None, "Piazza Pier Carlo Talenti", "fratello", file=f"{ROOT}/data/maps/montesacro_4_wide.png", credit=OSM, zoom=[1.3, 1.45]),
    ],
    closing=closing(s, "E tu, che", "E tu, che"),
    sfx=[sfx("pasture", C(s, "pastori"), -18, -0.2, dur=4.0, fade_out=1.5)],
)

# ---------------------------------------------------------------- Pietralata 3 · via di Rebibbia
s = "pietralata_3"
STREET[s] = ("Via", "di Rebibbia")
V34[s] = dict(
    zone="Rebibbia", subs_from=C(s, "È via"), music="rinasc_2",
    hook3={"img": "File:Artista romano, sigillo del cardinale scipione rebibbia, 1556 ca..JPG", "credit": "Foto Sailko · CC BY-SA 3.0", "zoom": (1.0, 1.07), "dark": 0.25},
    scenes=[
        plaque(s, "È via", "Rebibbia · Municipio IV"),
        P(s, "photo", "Il nome richiama", "File:Calco del sigillo del cardinale scipione rebibbia.JPG", "Il sigillo del cardinale Scipione Rebiba", "Rebiba,",
          credit="Foto Sailko · CC BY-SA 3.0"),
        P(s, "print", "che qui,", "File:Ponte Mammolo (77564098).jpg", "Ponte Mammolo, in un'incisione di Giuseppe Vasi", "Mammolo,",
          credit="Giuseppe Vasi · pubblico dominio"),
        D(s, "in Sicilia", "1504", "nasce in Sicilia"),
        P(s, "print", "studia legge", "File:Pope Paul IV – Jacopino Conte (Manner), ca. 1560.jpg", None, None,
          credit="Maniera di Jacopino del Conte · pubblico dominio", namecard={"title": "Gian Pietro Carafa", "sub": "poi papa Paolo IV", "cue": C(s, "Carafa.")}),
        P(s, "photo", "Quando Carafa", "File:Saint Peter's Basilica facade, Rome, Italy.jpg", "San Pietro: Carafa diventa papa Paolo IV", "Quarto,", credit="Foto Jebulon · CC0"),
        P(s, "photo", "lo nomina", "File:Artista romano, sigillo del cardinale scipione rebibbia, 1556 ca..JPG", "Il sigillo del cardinale Rebiba, 1556 circa", "cardinale.",
          zoom=[1.15, 1.05]),
        D(s, "Ma la sorpresa", "SECOLI DOPO", "la sorpresa"),
        P(s, "print", "Ogni vescovo", "File:Paolo Veronese - La consacrazione di San Nicola (National Gallery, London).jpg",
          "Un vescovo consacrato: «La consacrazione di san Nicola», Veronese", "consacrato", credit="Paolo Veronese · pubblico dominio", zoom=[1.0, 1.1]),
        D(s, "Risalendo", "UNA CATENA", "da vescovo a vescovo"),
        D(s, "più del", "98%", "dei vescovi di oggi", "risale a lui"),
        P(s, "photo", "arriva a lui", "File:Rome - St.Peter's Basilica - Facade - Balcony 0465a.jpg", "La loggia di San Pietro: anche il papa", "compreso.",
          credit="Foto NormanB · CC BY-SA 3.0"),
        P(s, "photo", "Oltre Rebiba", "File:Calco del sigillo del cardinale scipione rebibbia.JPG", "Oltre Rebiba, la catena si perde", "andare.", zoom=[1.2, 1.1]),
    ],
    closing=closing(s, "E tu, che", "E tu, che", img="File:Roma Metropolitana B - Stazione Rebibbia 01.JPG", credit="Foto Croberto68 · CC BY-SA 3.0",
                    zoom=(1.1, 1.0), chip="Rebibbia, oggi"),
    sfx=[sfx("bells_n", C(s, "cardinale."), -18, 0.0, dur=3.5, fade_out=1.5)],
)

# ---------------------------------------------------------------- Pietralata 4 · via di Casal de' Pazzi
s = "pietralata_4"
STREET[s] = ("Via", "di Casal de' Pazzi")
V34[s] = dict(
    zone="Casal de' Pazzi", subs_from=C(s, "È via"), music="rinasc_3",
    hook3={"img": "File:Palazzo pazzi dell'accademia colombaria, stemma pazzi.JPG", "credit": "Foto Sailko · CC BY 2.5", "zoom": (1.0, 1.07), "dark": 0.25},
    scenes=[
        plaque(s, "È via", "Casal de' Pazzi · Municipio IV"),
        P(s, "photo", "I Pazzi sono", "File:Palazzo pazzi della congiura 02.JPG", "Palazzo Pazzi, a Firenze", "fiorentini.", credit="Foto Sailko · CC BY-SA 3.0"),
        P(s, "photo", "Nel Quattrocento", None, "Casal de' Pazzi", "nome.", file=f"{ROOT}/data/maps/pietralata_4.png", credit=OSM, zoom=[1.25, 1.32]),
        P(s, "print", "A Firenze però", "File:Portrait of Lorenzo de' Medici, the Magnificent (1449–1492), by Giorgio Vasari - Uffizi Gallery.jpg", None, None,
          credit="Giorgio Vasari · pubblico dominio", namecard={"title": "Lorenzo de' Medici", "sub": "il Magnifico, ritratto di Vasari", "cue": C(s, "Medici,")}),
        P(s, "print", "Il 26 aprile", "File:Conrad Ermisch - Pazzi conspiracy in 1478.jpg", "26 aprile 1478 · la congiura dei Pazzi (Conrad Ermisch)", "attaccano",
          credit="Conrad Ermisch · pubblico dominio"),
        P(s, "print", "Giuliano muore", "File:Sandro Botticelli - Giuliano de' Medici (Gemäldegalerie Berlin).jpg", None, None,
          credit="Sandro Botticelli · pubblico dominio", namecard={"title": "Giuliano de' Medici", "sub": "ritratto di Botticelli", "cue": C(s, "Giuliano muore")}),
        P(s, "photo", "La vendetta", "File:To Commemorate the Pazzi Conspiracy, 1478 MET 55344.jpg", "La medaglia per ricordare la congiura, 1478", "beni.",
          credit="Bertoldo di Giovanni, Metropolitan Museum · CC0"),
        D(s, "la condanna", "CONDANNA", "della memoria"),
        P(s, "photo", "il loro nome", "File:Palazzo pazzi dell'accademia colombaria, stemma pazzi.JPG", "Lo stemma dei Pazzi, a Firenze", "stemmi", zoom=[1.12, 1.02]),
        P(s, "photo", "perfino dalle", "File:Firenze, fiorino d'oro, 1323.jpg", "Un fiorino d'oro di Firenze", "monete.", credit="Foto Sailko · CC BY 3.0"),
        P(s, "photo", "Firenze li", "File:Museo Casal de' Pazzi esterno.JPG", "Il museo di Casal de' Pazzi, a Roma", "Roma,", credit="Foto Carlomorino · CC BY-SA 3.0"),
    ],
    closing=closing(s, "E tu, hai", "E tu, hai"),
    sfx=[sfx("riot", C(s, "attaccano"), -17, -0.2, dur=4.0, fade_out=1.5)],
)

# ---------------------------------------------------------------- Centocelle 3 · via dei Gordiani
s = "centocelle_3"
STREET[s] = ("Via", "dei Gordiani")
V34[s] = dict(
    zone="Gordiani", subs_from=C(s, "È via"), music="antica_4",
    hook3={"img": "File:Villa Gordiani Mausoleo e parco.jpg", "credit": "Foto Roberta G.Ma. · CC BY-SA 4.0", "zoom": (1.0, 1.07), "dark": 0.28},
    scenes=[
        plaque(s, "È via", "Gordiani · Municipio V"),
        P(s, "photo", "Sono tre", "File:Roman Coin, Sestertius of Gordian III (FindID 576332).jpg", "Gordiano III, il nipote, su una moneta", "nipote,",
          credit="Portable Antiquities Scheme · CC BY-SA 2.0", zoom=[1.30, 1.36], **{"from": [0.31, 0.41], "to": [0.31, 0.39]}),   # 19/12: la moneta col ritratto, senza il metro della foto
        P(s, "photo", "Il primo, Gordiano", "File:Bust of Gordian I - Palazzo Nuovo - Musei Capitolini - Rome 2016 (2).jpg", None, None, credit="Foto José Luiz · CC BY-SA 4.0",
          namecard={"title": "Gordiano I", "sub": "il nonno · busto ai Musei Capitolini", "cue": C(s, "Gordiano,")}),
        P(s, "photo", "Nel 238", "File:Sesterzio in rame di Gordiano I.jpg", "238 · imperatore: una sua moneta", "imperatore,", credit="Foto CRIX · CC BY-SA 4.0"),
        P(s, "photo", "insieme al figlio", "File:Denarius of Gordian II.jpg", "Gordiano II, il figlio, su una moneta", "figlio.", credit="Foto CNG · CC BY-SA 2.5"),
        P(s, "photo", "Ma il figlio", "File:Antonine baths ruins Karthago.JPG", "Cartagine: qui il figlio muore in battaglia", "battaglia,", credit="Foto Benreis · CC BY 3.0"),
        D(s, "dopo appena", "20 GIORNI", "di regno"),
        P(s, "photo", "La famiglia aveva", "File:Villa Gordiani (Roma).jpg", "Villa Gordiani, sulla Prenestina", "Prenestina.", credit="Foto Silvio Pietrosanti · CC BY-SA 4.0"),
        P(s, "photo", "Gli storici", "File:Villa gordiani tor de schiavi 01.jpg", "I resti della villa dei Gordiani", "colonne,", credit="Foto Federico Di Iorio · CC BY-SA 3.0"),
        P(s, "photo", "e terme", "File:Villa Gordiani - Tor de' Schiavi 6.jpg", "Tor de' Schiavi, nel parco", "terme", credit="Foto Felice Zingarelli · CC BY-SA 4.0"),
        P(s, "photo", "Oggi i suoi", "File:Villa Gordiani, veduta complessiva.jpg", "Villa Gordiani, oggi un parco", "parco,", credit="Foto Lukebdb76 · CC BY-SA 4.0"),
    ],
    closing=closing(s, "E tu, che", "E tu, che", img="File:Villa Gordiani vista.jpg", credit="Foto Francesco Chiarosi · CC BY-SA 4.0", zoom=(1.1, 1.0), chip="Villa Gordiani"),
    sfx=[sfx("battle", C(s, "battaglia,"), -19, -0.3, dur=3.5, fade_out=1.5)],
)

# ---------------------------------------------------------------- Centocelle 4 · via di San Marcellino (Tor Pignattara)
s = "centocelle_4"
STREET[s] = ("Via", "di San Marcellino")
V34[s] = dict(
    zone="Tor Pignattara", subs_from=C(s, "È via"), music="antica_2",
    hook3={"img": "File:Mausoleo di Elena 2.jpg", "credit": "Foto Geosergio · CC BY-SA 4.0", "zoom": (1.0, 1.07), "dark": 0.28},
    scenes=[
        plaque(s, "È via", "Tor Pignattara · Municipio V"),
        P(s, "print", "Marcellino è", "File:Christ between Peter and Paul, the Lamb of God between saints, Catacombs of Saints Marcellinus and Peter, from the 1903 book Die Malereien der Katakomben Roms (Tafeln) by Wilpert, Joseph.jpg",
          "Un affresco delle catacombe dei santi Marcellino e Pietro", "romano,", credit="Affresco del IV-V secolo, da Wilpert · pubblico dominio"),
        P(s, "photo", "durante le persecuzioni", "File:Bust of Diocletian, Istanbul Archaeological Museums.jpg", None, None, credit="Foto Yair-haklai · CC BY-SA 4.0",
          namecard={"title": "Diocleziano", "sub": "l'imperatore delle persecuzioni", "cue": C(s, "Diocleziano,")}),
        P(s, "print", "Li seppelliscono", "File:Catacombe dei Santi Marcellino e Pietro. Graven, GD009629.jpg", "Le catacombe dei santi Marcellino e Pietro", "Labicana,",
          credit="Diapositiva d'epoca, Università di Lovanio · pubblico dominio"),
        D(s, "chiamata ai", "AI DUE ALLORI", "la tenuta imperiale"),
        P(s, "photo", "che arrivava", None, "Fino a Centocelle", "Centocelle.", file=f"{ROOT}/data/maps/centocelle_4.png", credit=OSM, zoom=[1.0, 1.12]),
        P(s, "photo", "Sopra quelle", "File:Mausoleo di Elena WLM18 06.jpg", "Il mausoleo, accanto alla basilica", "mausoleo:", credit="Foto Saverio.G · CC BY-SA 4.0"),
        P(s, "photo", "ci verrà", "File:St. Peter's Basilica, Statue of St. Helena by Andrea Bolgi (48466447396).jpg", None, None,
          credit="Foto Gary Todd · pubblico dominio", namecard={"title": "Elena", "sub": "madre di Costantino (statua di Andrea Bolgi)", "cue": C(s, "Elena.")}),
        P(s, "photo", "Per alleggerire", "File:Mausoleo di S. Elena - particolare.JPG", "Le anfore nel cemento della cupola: le pignatte", "pignatte.",
          credit="Foto E. Ranalletta · pubblico dominio"),
        P(s, "photo", "Da lì il nome", "File:Mausoleo di Elena WLM18 52.jpg", "Il mausoleo di Elena, a Tor Pignattara", "Pignattara.", credit="Foto Saverio.G · CC BY-SA 4.0"),
        D(s, "Nel nono", "IX SECOLO", "le reliquie partono", "per la Francia"),
        P(s, "photo", "la Francia,", "File:Einhardsbasilika St. Marcellinus und Petrus (Seligenstadt).jpg", "Seligenstadt, Germania: la basilica dei santi Marcellino e Pietro", "Germania.",
          credit="Foto Freak-Line-Community · CC BY-SA 4.0"),
    ],
    closing=closing(s, "E tu, sei", "E tu, sei", img="File:Mausoleo di Elena WLM18 27.jpg", credit="Foto Saverio.G · CC BY-SA 4.0", zoom=(1.12, 1.0), chip="Il mausoleo di Elena"),
    sfx=[],
)

# ---------------------------------------------------------------- Torre Angela 3 · via di Tor Bella Monaca
s = "torreangela_3"
STREET[s] = ("Via", "di Tor Bella Monaca")
V34[s] = dict(
    zone="Tor Bella Monaca", subs_from=C(s, "È via"), music="medievale_a",
    hook3={"img": "File:Rita da Cascia, in volo verso l'Assoluto, illustrazione di G. Guida.jpg", "credit": "Giovanni Guida, 2020 · CC BY 3.0", "zoom": (1.0, 1.07), "dark": 0.38},
    scenes=[
        plaque(s, "È via", "Tor Bella Monaca · Municipio VI"),
        P(s, "photo", "citata per", "File:TORBELLAM25A.jpg", "1317 · la prima notizia della torre", "1317.", credit="Foto indeciso42, 1988 · CC BY-SA 4.0"),
        D(s, "un uomo,", "UN UOMO", "non una suora"),
        P(s, "photo", "Un altro della", "File:TORBELLAM15A.jpg", "Via di Tor Bella Monaca, 1988", "Monaco.", credit="Foto indeciso42 · CC BY-SA 4.0"),
        P(s, "print", "Nel Cinquecento", "File:Exterieur van de Basiliek van Santa Maria Maggiore met links een Mariabeeld op een zuil Roma - Basilica di Santa Maria Maggiore - Facciata (IV secolo) (Restaurata piu volte) (titel op object), RP-F-F01141-EJ.jpg",
          "La torre passa a Santa Maria Maggiore", "Maggiore,", credit="Fotografia del 1900 circa, Rijksmuseum · CC0"),
        D(s, "monacha,", "PALA MONACHA", "nel Cinquecento"),
        D(s, "Bella Monica,", "BELLA MONICA", "Belle Monache, nel Seicento"),
        P(s, "photo", "Monache.", "File:Rita da Cascia, in volo verso l'Assoluto, illustrazione di G. Guida.jpg", "Santa Rita da Cascia (illustrazione di Giovanni Guida)", "Rita",
          zoom=[1.12, 1.02]),
        P(s, "photo", "in viaggio", "File:Santa Rita da Cascia alle Vergini (Cupola).jpg", "Santa Rita da Cascia alle Vergini, a Roma", "Roma",
          credit="Foto Castro Pretorio · CC BY-SA 4.0"),
        P(s, "photo", "La torre esiste", None, "Via di Torrenova", "Torrenova.", file=f"{ROOT}/data/maps/torreangela_3_torrenova.png", credit=OSM, zoom=[1.0, 1.12]),
        P(s, "photo", "Nel Novecento", "File:TORBELLAM30A.jpg", "Tor Bella Monaca nel Novecento (1988)", "Novecento", credit="Foto indeciso42 · CC BY-SA 4.0"),
    ],
    closing=closing(s, "E tu, la", "E tu, la", img="File:Tor Bella Monaca (27150988A).jpg", credit="Foto indeciso42, 1988 · CC BY-SA 4.0", zoom=(1.1, 1.0),
                    chip="Tor Bella Monaca"),
    sfx=[sfx("bells_n", C(s, "Maggiore,"), -18, 0.0, dur=3.5, fade_out=1.5)],
)

# ---------------------------------------------------------------- Torre Angela 4 · viale Duilio Cambellotti
s = "torreangela_4"
STREET[s] = ("Viale", "Duilio Cambellotti")
V34[s] = dict(
    zone="Torre Angela", subs_from=C(s, "È viale"), music="otto_4",
    hook3={"img": "File:Duilio cambellotti, il buttero, 1924, in bucchero.jpg", "credit": "Opera di Duilio Cambellotti, foto Sailko · CC BY-SA 4.0", "zoom": (1.0, 1.07), "dark": 0.25},
    scenes=[
        P(s, "photo", "invece di", "File:“Civette” di Duilio Cambellotti.jpg", None, None, credit="Opera di Duilio Cambellotti, foto Giulio09445 · CC BY-SA 4.0"),
        plaque(s, "È viale", "Torre Angela · Municipio VI"),
        D(s, "Roma nel", "1876", "nasce a Roma"),
        P(s, "photo", "Non frequenta", "File:Duilio cambellotti, veilleuse delle civette, 1924.jpg", "Lampada con le civette, 1924", "autodidatta.",
          credit="Opera di Duilio Cambellotti, foto Sailko · CC BY-SA 4.0"),
        P(s, "photo", "Disegna mobili", "File:MBAM 2004.143, lectern by Duilio Cambellotti.JPG", "Un suo leggio, 1923", "mobili,",
          credit="Opera di Duilio Cambellotti, foto Sandstein · CC BY-SA 4.0"),
        P(s, "photo", "manifesti, scene", "File:Plastico di Duilio Cambellotti per l'Edipo a Colono (1936).jpg", "Una sua scena per il teatro (1936)", "teatro.",
          credit="Da «Le vie d'Italia», 1936, foto Davide Mauro · CC BY-SA 4.0"),
        P(s, "photo", "E nei suoi", "File:Duilio cambellotti, vaso con i corvi, 1927, bucchero.jpg", "Vaso con i corvi, 1927", "lavori",
          credit="Opera di Duilio Cambellotti, foto Sailko · CC BY-SA 4.0"),
        D(s, "la spiga", "LA SPIGA", "di grano"),
        P(s, "photo", "Perché la sua", "File:Duilio cambellotti, mandria, 1915 (roma, archivio d. cambellotti) 01.jpg", "La mandria, 1915: la campagna nelle sue opere", "campagna:",
          credit="Opera di Duilio Cambellotti, foto Sailko · CC BY-SA 4.0"),
        D(s, "Nel 1905", "1905", "con Sibilla Aleramo e Giovanni Cena"),
        P(s, "photo", "Sibilla", "File:Duilio cambellotti, mattonella della capanna (villaggio), 1910-12 (roma, archivio cambellotti).jpg",
          "Le capanne dell'Agro: una sua mattonella, 1910-12", "contadini,", credit="Opera di Duilio Cambellotti, foto Francesco Bini · CC BY-SA 4.0"),
        P(s, "print", "ai margini", "File:Shepherdesses with shepherd dog crossing a ford in the Roman Campagna (1883), by András Markó (cropped).jpg",
          "La campagna romana, dipinta nel 1883", "paludi", credit="András Markó · pubblico dominio"),
        P(s, "print", "E nel 1911", "File:Esposizione Roma 1911 1.jpg", "Roma, l'Esposizione del 1911", "mostra", credit="Rivista del 1911 · pubblico dominio"),
        P(s, "photo", "Oggi su viale", "File:Roma - Chiesa di Santa Maria Madre del Redentore - 2023-09-18 15-18-20 001.jpg", "Santa Maria Madre del Redentore, su viale Cambellotti",
          "chiesa", credit="Foto GiovanniQRoma · CC BY-SA 4.0"),
    ],
    closing=closing(s, "E tu, che", "E tu, che"),
    sfx=[sfx("pasture", C(s, "campagna:"), -19, 0.0, dur=4.0, fade_out=1.5)],
)

# ---------------------------------------------------------------- Cinecittà 3 · viale Appio Claudio
s = "cinecitta_3"
STREET[s] = ("Viale", "Appio Claudio")
V34[s] = dict(
    zone="Appio Claudio", subs_from=C(s, "È viale"), music="antica_3",
    hook3={"img": "File:Appio Claudio Cieco in Senato.jpg", "credit": "Cesare Maccari · pubblico dominio", "zoom": (1.0, 1.07), "dark": 0.28},
    scenes=[
        P(s, "print", "con un solo", "File:Appius Claudius Caecus replies to Cineas to leave Italy first and then negotiate peace (unknown date), by Giuseppe Sciuti.jpg", None, None,
          credit="Giuseppe Sciuti · pubblico dominio", zoom=[1.0, 1.06]),
        plaque(s, "È viale", "Appio Claudio · Municipio VII"),
        P(s, "photo", "Appio Claudio è", "File:Elogio di appio claudio cieco.JPG", "Il suo elogio, inciso nel marmo in età augustea", "Cristo.", credit="Foto Sailko · CC BY 2.5"),
        P(s, "photo", "Da censore", "File:Arte augustea, elogio di appio claudio cieco in bronzo con cornice non pertinente.JPG", "312 a.C. · censore: il Senato si apre ai figli dei liberti",
          "312,", credit="Foto Sailko · CC BY-SA 3.0", zoom=[1.05, 1.15]),
        P(s, "photo", "A lui si devono", "File:Rome Lazio Via Appia Antica.jpg", "La via Appia", "Appia.", credit="Foto Nicholas Hartmann · CC BY-SA 4.0"),
        P(s, "photo", "Da vecchio", "File:Appio Claudio Cieco in Senato.jpg", "Appio Claudio, cieco, accompagnato in Senato (Maccari)", "cieco:", zoom=[1.15, 1.05]),
        P(s, "photo", "Nel 280", "File:Pyrrhus MAN Napoli Inv6150 n03.jpg", None, None, credit="Foto Marie-Lan Nguyen · pubblico dominio",
          namecard={"title": "Pirro", "sub": "re dell'Epiro", "cue": C(s, "Pirro,")}),
        P(s, "print", "Appio Claudio si fa", "File:Appius Claudius Caecus replies to Cineas to leave Italy first and then negotiate peace (unknown date), by Giuseppe Sciuti.jpg",
          "Il no alla pace con Pirro (Giuseppe Sciuti)", "respingere.", zoom=[1.15, 1.05]),
        P(s, "photo", "Secondo Cicerone", "File:M. Tullius Cicero, Capitoline Museum, Rome (cropped).jpg", None, None, credit="Foto Wilfredor · CC0",
          namecard={"title": "Cicerone", "sub": "busto ai Musei Capitolini", "cue": C(s, "Cicerone,")}),
        D(s, "latino mai", "IL PRIMO", "testo latino trascritto", "e conservato"),
    ],
    closing=closing(s, "E tu, che", "E tu, che"),
    sfx=[sfx("murmur", C(s, "Senato,"), -19, 0.0, dur=4.0, fade_out=1.5)],
)

# ---------------------------------------------------------------- Cinecittà 4 · via di Torre del Fiscale
s = "cinecitta_4"
STREET[s] = ("Via", "di Torre del Fiscale")
V34[s] = dict(
    zone="Tor Fiscale", subs_from=C(s, "È via"), music="rinasc_1",
    hook3={"img": "File:Tor Fiscale Rome 1.jpg", "credit": "Foto Flazaza · CC BY-SA 4.0", "zoom": (1.0, 1.07), "dark": 0.25},
    scenes=[
        plaque(s, "È via", "Tor Fiscale · Municipio VII"),
        P(s, "photo", "La torre è", "File:Tor Fiscale Rome 2.jpg", "Duecento: una torre per controllare le terre", "terre,", credit="Foto Flazaza · CC BY-SA 4.0"),
        P(s, "photo", "proprio dove", "File:Acquedotto Felice e Torre del Fiscale.jpg", "La torre, sopra gli acquedotti", "Marcio.", credit="Foto Laura Spizzichino · CC BY-SA 4.0"),
        P(s, "photo", "Passa di mano", "File:PARCO TORRE DEL FISCALE. 1.jpg", "Il parco di Tor Fiscale", "secoli,", credit="Foto Frederick Sporchia · CC BY-SA 4.0"),
        D(s, "Filippo Foppi", "FILIPPO FOPPI", "tesoriere del papa"),
        P(s, "photo", "papa. Il tesoriere", "File:Tor Fiscale Rome 1.jpg", "Il tesoriere si chiamava «il fiscale»", "fiscale:", zoom=[1.15, 1.05]),
        P(s, "photo", "da quel momento", "File:Tor Fiscale Park1.JPG", "La tenuta del Fiscale, oggi un parco", "Fiscale.", credit="Autore non indicato · CC0"),
        P(s, "photo", "Duemila anni", "File:Aqua Claudia 09.jpg", "L'acquedotto Claudio", "acquedotti.", credit="Foto Chris 73 · CC BY-SA 3.0"),
        P(s, "photo", "E dagli anni", "File:Aqua Felice south of Torre del fiscale.jpg", "L'acquedotto Felice", "archi,", credit="Foto Chris 73 · CC BY-SA 3.0", zoom=[1.3, 1.4]),
        D(s, "vivevano in", "BARACCHE", "centinaia di famiglie", "venute dal Sud"),
        P(s, "photo", "Sud.", "File:PARCO TORRE DEL FISCALE 2.jpg", "Gli archi, nel parco", "loro,", credit="Foto Frederick Sporchia · CC BY-SA 4.0"),
        P(s, "photo", "un prete,", "File:PARCO TORRE DEL FISCALE 3.jpg", "Gli archi dell'acquedotto, nel parco", "Sardelli,", credit="Foto Frederick Sporchia · CC BY-SA 4.0"),
        D(s, "la Scuola 725", "SCUOLA 725", "1969 · don Roberto Sardelli"),
    ],
    closing=closing(s, "E tu, sei", "E tu, sei", img="File:PARCO TORRE DEL FISCALE 1.jpg", credit="Foto Frederick Sporchia · CC BY-SA 4.0", zoom=(1.12, 1.0), chip="Il parco di Tor Fiscale"),
    sfx=[],
)

# ---------------------------------------------------------------- Garbatella 3 · via di Sant'Adautto
s = "garbatella_3"
STREET[s] = ("Via", "di Sant'Adautto")
V34[s] = dict(
    zone="Garbatella", subs_from=C(s, "È via"), music="antica_4",
    hook3={"img": "File:Carlo Innocenzo Carlone - The Glorification of St. Felix and St. Adauctus - Google Art Project.jpg",
           "credit": "Carlo Innocenzo Carlone · pubblico dominio", "zoom": (1.0, 1.07), "dark": 0.25},
    scenes=[
        plaque(s, "È via", "tra Garbatella e San Paolo · Municipio VIII"),
        P(s, "print", "Una leggenda", "File:Martyrium der hl. Felix und Adauctus - Carlo Carloni - Wallraf-Richartz-Museum & Fondation Corboud-7478 (without frame).jpg",
          "Il martirio di Felice e Adautto (Carlo Carlone)", "Felice", credit="Carlo Carlone, 1759 · pubblico dominio"),
        P(s, "photo", "uno sconosciuto", "File:Parrocchiale San Felice del Benaco paliotto.jpg", "Il martirio, su un altare di San Felice del Benaco", "sconosciuto",
          credit="Foto Wolfgang Moroder · CC BY-SA 4.0", zoom=[1.2, 1.3]),
        P(s, "photo", "Di quell'uomo", "File:Parrocchiale San Felice del Benaco pala del Romanino.jpg", "Felice e Adautto, nella pala del Romanino", "nome:",
          credit="Foto Wolfgang Moroder · CC BY-SA 4.0"),
        D(s, "adauctus,", "ADAUCTUS", "«l'aggiunto»"),
        P(s, "print", "Ma un carme", "File:Damasus I. Damaso I, santo e papa.jpg", None, None,
          credit="Cromolitografia dell'Ottocento · CC0", namecard={"title": "Papa Damaso", "sub": "in una cromolitografia dell'Ottocento", "cue": C(s, "Damaso,")}),
        D(s, "dice che erano", "FRATELLI", "e preti tutti e due"),
        P(s, "photo", "due. Li", None, "Le catacombe di Commodilla, qui vicino", "Commodilla,", file=f"{ROOT}/data/maps/garbatella_3_cat.png", credit=OSM,
          zoom=[1.1, 1.18]),
        P(s, "photo", "Nella cripta", "File:Parrocchiale San Felice del Benaco la gloria dei martiri.jpg", "La gloria dei due martiri, affresco di Carlone", "cripta",
          credit="Foto Wolfgang Moroder · CC BY-SA 4.0"),
        D(s, "non dicere", "NON DICERE", "ille secrita a bboce"),
        P(s, "photo", "bboce,", "File:Agnello che benedice i pani, metà del IV secolo, affresco 40x28cm catacomba di commodilla, roma.jpg",
          "Nella catacomba di Commodilla: un affresco del IV secolo", "voce.", credit="Affresco del IV secolo · pubblico dominio"),
        D(s, "in volgare,", "IN VOLGARE", "la più antica scritta", "che conosciamo"),
        P(s, "photo", "L'ingresso", None, "L'ingresso, nel parco di Commodilla", "Garbatella.", file=f"{ROOT}/data/maps/garbatella_3_cat.png", credit=OSM,
          zoom=[1.3, 1.4], **{"from": [0.45, 0.5], "to": [0.45, 0.52]}),
    ],
    closing=closing(s, "E tu, ci", "E tu, ci"),
    sfx=[sfx("quill", C(s, "graffia"), -14, 0.0)],
)

# ---------------------------------------------------------------- Garbatella 4 · largo Alvaro Amici
s = "garbatella_4"
STREET[s] = ("Largo", "Alvaro Amici")
V34[s] = dict(
    zone="Garbatella", subs_from=C(s, "È largo"), music="otto_1",
    hook3={"img": "File:Garbatella 01646.JPG", "credit": "Foto Lalupa · CC BY-SA 3.0", "zoom": (1.0, 1.07), "dark": 0.30},
    scenes=[
        P(s, "photo", "che vendette", "File:45 rpm Single Record.jpg", None, None, credit="Foto Erik Henning Edvardsen · CC BY-SA 4.0", zoom=[1.05, 1.18]),
        plaque(s, "È largo", "Garbatella · Municipio VIII"),
        P(s, "photo", "Alvaro Amici nasce", "File:GARBATELLA113A.jpg", "Roma, 1936", "1936", credit="Foto indeciso42 · CC BY-SA 4.0"),
        P(s, "photo", "e passa l'infanzia", "File:Garbatella 01646.JPG", "La Garbatella", "Garbatella,", zoom=[1.15, 1.05]),
        D(s, "Durante l'occupazione", "1943-44", "l'occupazione tedesca"),
        P(s, "print", "la sua famiglia", "File:Garbatella 2 giustino.jpg", "La Garbatella, in una cartolina d'epoca", "ebrei,", credit="Cartolina d'epoca · pubblico dominio"),
        P(s, "photo", "Lui comincia", "File:Roma06 flickr.jpg", "La Garbatella", "elementari.", credit="Foto mafe · CC BY-SA 2.0"),
        P(s, "print", "Poi la voce", "File:Saltarelle by Bartolomeo Pinelli.jpg", "La musica popolare romana (Bartolomeo Pinelli)", "stornelli,",
          credit="Bartolomeo Pinelli · pubblico dominio"),
        P(s, "photo", "esce il suo", "File:45 rpm Single Record.jpg", "1962 · «Stornelli romani», il primo disco", "disco,", zoom=[1.0, 1.1]),
        D(s, "vende un milione", "1.000.000", "di copie"),
        P(s, "photo", "Il disco d'oro", "File:45 rpm Single Record.jpg", "«Troppo sboccati»: niente disco d'oro", "sboccati.", zoom=[1.2, 1.1]),
        P(s, "photo", "Tra il 1980", "File:Teatro Palladium Roma.JPG", "Il teatro Palladium, alla Garbatella", "Palladium", credit="Foto LPLT · CC BY-SA 4.0"),
    ],
    closing=closing(s, "E tu, quale", "E tu, quale", img="File:Roma Garbatella teatro Palladium.jpg", credit="Foto Blackcat · CC BY-SA 4.0", zoom=(1.1, 1.0)),
    sfx=[sfx("applause", C(s, "Palladium"), -18, 0.3, dur=3.0, fade_out=1.2)],
)

# ---------------------------------------------------------------- Torrino 3 · piazza Guglielmo Marconi (EUR)
s = "torrino_3"
STREET[s] = ("Piazza", "Guglielmo Marconi")
V34[s] = dict(
    zone="EUR", subs_from=C(s, "È piazza"), music="otto_3",
    hook3={"img": "File:Obelisco Guglielmo Marconi.JPG", "credit": "Foto LivioAndronico · CC BY-SA 4.0", "zoom": (1.0, 1.07), "dark": 0.25},
    scenes=[
        P(s, "photo", "che da Roma", "File:Brazil-00984 - Christ the Redeemer (48979386227).jpg", None, None, credit="Foto Dennis G. Jarvis · CC BY-SA 2.0", zoom=[1.0, 1.08]),
        plaque(s, "È piazza", "EUR, a due passi dal Torrino · Municipio IX"),
        D(s, "Bologna nel", "1874", "nasce a Bologna"),
        P(s, "photo", "e diventa", "File:Centro Radio di Coltano antenne 1924.jpg", "La radio: le antenne di Coltano, 1924", "radio.", credit="Foto Passiflora41 · CC BY-SA 3.0"),
        D(s, "Il 12 ottobre", "12 OTTOBRE 1931", "da Roma a Rio"),
        P(s, "photo", "dalla stazione", "File:Palazzo Marconi.jpg", "Coltano, vicino a Pisa: il centro radio", "Pisa,", credit="Foto LoneWolf1976 · CC BY-SA 3.0"),
        P(s, "photo", "che lo rilancia", "File:Brazil-00979 - Christ the Redeemer (48978647678).jpg", "Il Cristo Redentore, a Rio de Janeiro", "Redentore.",
          credit="Foto Dennis G. Jarvis · CC BY-SA 2.0"),
        D(s, "muore a Roma", "1937", "muore a Roma"),
        P(s, "photo", "Due anni", "File:EUR Obelisco Guglielmo Marconi 1.jpg", "L'obelisco di Arturo Dazzi", "Dazzi", credit="Foto Blackcat · CC BY-SA 3.0"),
        D(s, "arriva la guerra", "LA GUERRA", "i lavori si fermano"),
        P(s, "photo", "Nel dopoguerra", "File:L'Obelisco Marconi - panoramio.jpg", "C'è chi lo vuole abbattere", "abbattere.", credit="Foto trolvag · CC BY-SA 3.0"),
        P(s, "photo", "Dazzi resiste", "File:Piazza Guglielmo Marconi square at EUR, Rome.02.jpg", "Inaugurato nel dicembre 1959", "1959.", credit="Foto CAPTAIN RAJU · CC BY-SA 4.0"),
    ],
    closing=closing(s, "E tu, che", "E tu, che", img="File:Obelisco di marconi 01.JPG", credit="Foto Sailko · CC BY 3.0", zoom=(1.1, 1.0), chip="L'obelisco, all'EUR"),
    sfx=[],
)

# ---------------------------------------------------------------- Torrino 4 · piazzale Enrico Mattei (EUR)
s = "torrino_4"
STREET[s] = ("Piazzale", "Enrico Mattei")
V34[s] = dict(
    zone="EUR", subs_from=C(s, "È piazzale"), music="otto_2",
    hook3={"img": "File:Paolo Monti - Servizio fotografico (Roma, 1967) - BEIC 6364270.jpg", "credit": "Foto Paolo Monti, 1967 · CC BY-SA 4.0", "zoom": (1.0, 1.07), "dark": 0.25},
    scenes=[
        plaque(s, "È piazzale", "EUR, a due passi dal Torrino · Municipio IX"),
        P(s, "photo", "Enrico Mattei è", "File:Pumpjack operating at an oil well in Natchez, Mississippi.jpg", "Un pozzo di petrolio", "petrolio,", credit="Foto Calstanhope · CC BY-SA 4.0"),
        D(s, "l'Ente", "ENI", "Ente Nazionale Idrocarburi"),
        P(s, "photo", "Poi il metano", "File:Cavenago d'Adda (LO) - frazione Caviaga - via Gas.jpg", "Caviaga, in Lombardia: il pozzo di metano n. 1", "metano:",
          credit="Foto Arbalete · pubblico dominio"),
        P(s, "photo", "la produzione", "File:Vista corte.JPG", "Cortemaggiore, 1949: il pozzo trova gas e petrolio", "previsione.", credit="Foto Federico Ferri · CC BY-SA 3.0"),
        D(s, "l'Agip si", "1952", "l'Agip cambia simbolo"),
        D(s, "il cane a sei zampe.", "IL CANE A SEI ZAMPE", "il nuovo simbolo"),
        P(s, "photo", "per la sede", "File:Roma Palazzo ENI EUR.jpg", "1959-1962: la sede dell'ENI", "1962,", credit="Foto Blackcat · pubblico dominio"),
        P(s, "photo", "all'EUR si alza", "File:Palazzo ENI Eur Fermi.jpg", "Il Palazzo di vetro", "vetro:", credit="Foto Kaga tau · CC BY-SA 4.0"),
        D(s, "ottantacinque", "85,5 METRI", "d'altezza"),
        P(s, "photo", "ventidue piani", "File:2019-06 Roma (107).jpg", "22 piani", "piani.", credit="Foto Marek Mróz · CC BY 4.0"),
        P(s, "photo", "Per cinquant'anni", "File:Roma Laghetto EUR e Palazzo ENI.jpg", "Dopo San Pietro, il più alto di Roma", "Roma.", credit="Foto Blackcat · CC BY-SA 3.0"),
        D(s, "Mattei muore", "1962", "muore Enrico Mattei"),
    ],
    closing=closing(s, "E tu, che", "E tu, che", img="File:Roma EUR veduta Laghetto.jpg", credit="Foto Blackcat · CC BY-SA 3.0", zoom=(1.12, 1.0), chip="Il laghetto dell'EUR"),
    sfx=[],
)

# ---------------------------------------------------------------- Ostia 3 · viale Paolo Orlando
s = "ostia_3"
STREET[s] = ("Viale", "Paolo Orlando")
V34[s] = dict(
    zone="Ostia", subs_from=C(s, "È viale"), music="otto_4",
    hook3={"img": "File:Old railcar of Rome-Ostia line (507557069).jpg", "credit": "Foto LHOON · CC BY-SA 2.0", "zoom": (1.0, 1.07), "dark": 0.28},
    scenes=[
        plaque(s, "È viale", "Lido di Ostia · Municipio X"),
        P(s, "photo", "comincia a lavorare", "File:Livorno Cantiere Luigi orlando 04 @chesi.JPG", "Livorno: il cantiere navale Orlando", "Livorno.",
          credit="Foto Piergiuliano Chesi · CC BY 3.0"),
        D(s, "1907 al", "1907-1920", "assessore di Roma"),
        P(s, "print", "è assessore", "File:Campagna di Roma olim Latium.jpg", "L'Agro romano, in una carta antica", "l'Agro", credit="Carta del Seicento · pubblico dominio"),
        D(s, "E ha un'idea", "UN'IDEA FISSA", "Roma, città di mare"),
        P(s, "photo", "Roma non deve", "File:Villa papagni 3.jpg", "Il mare di Roma, a Ostia", "uffici,", credit="Foto Panek · CC BY-SA 4.0"),
        P(s, "print", "ma anche una", "File:Veduta della spiaggia marittima da Roma a Napoli - delineate da Luigi Giachi - btv1b53233209h.jpg",
          "La costa di Roma, in una veduta antica", "porto", credit="Luigi Giachi, BnF · pubblico dominio", zoom=[1.0, 1.0], **{"from": [0.1, 0.5], "to": [0.3, 0.5]}),
        D(s, "il Comitato", "PRO ROMA MARITTIMA", "il comitato di Paolo Orlando"),
        P(s, "photo", "lavora alla", "File:Plac marka ancjusza roma it 20.jpg", "Lido di Ostia, piazza Anco Marzio", "bonifica", credit="Foto Panek · CC BY-SA 4.0"),
        D(s, "Nel 1910", "1910", "il piano della nuova Ostia"),
        P(s, "print", "il piano della", "File:Cittàgiardinoostia.jpg", "Il piano della nuova Ostia", "piano", credit="Piano di Paolo Orlando · pubblico dominio"),
        P(s, "photo", "È lui a fondare", "File:Villa papagni piazza anco marzio.jpg", "Villa Papagni, a Lido di Ostia", "Ostia,", credit="Foto Panek · CC BY-SA 4.0"),
        P(s, "photo", "e a ideare", "File:Old railcar of Rome-Ostia line (507557069).jpg", "La ferrovia Roma-Lido", "ferrovia", zoom=[1.15, 1.05]),
    ],
    closing=closing(s, "E tu, quante", "E tu, quante", img="File:Giardino Paolo Orlando.jpg", credit="Foto Panek · CC BY-SA 4.0", zoom=(1.1, 1.0),
                    chip="Il giardino Paolo Orlando, alla stazione del Lido"),
    sfx=[sfx("sea", C(s, "mare."), -19, 0.0, dur=4.0, fade_out=1.5)],
)

# ---------------------------------------------------------------- Ostia 4 · via Santa Monica
s = "ostia_4"
STREET[s] = ("Via", "Santa Monica")
V34[s] = dict(
    zone="Ostia", subs_from=C(s, "È via"), music="antica_2",
    hook3={"img": "File:Scheffer, Ary - Saint Augustin et Sainte Monique - 88.45 - Musée de la Vie romantique.jpg", "credit": "Ary Scheffer · pubblico dominio",
           "zoom": (1.0, 1.07), "dark": 0.25},
    scenes=[
        plaque(s, "È via", "Lido di Ostia · Municipio X"),
        P(s, "print", "Monica nasce", "File:Sainte Monique.jpg", None, None, credit="Ary Scheffer · pubblico dominio",
          namecard={"title": "Monica", "sub": "nata nel 331 a Tagaste, in Africa", "cue": C(s, "Tagaste,")}),
        P(s, "print", "Il suo primo", "File:Sandro Botticelli - St Augustin dans son cabinet de travail.jpg", None, None, credit="Sandro Botticelli · pubblico dominio",
          namecard={"title": "Agostino", "sub": "il figlio (Botticelli)", "cue": C(s, "Agostino,")}),
        P(s, "photo", "Quando Agostino", "File:Ports puniques de Carthage 11.jpg", "Cartagine: il porto", "Roma,", credit="Foto Noomen9 · CC BY-SA 4.0"),
        P(s, "photo", "la lascia", "File:Wall mosaic with a Roman ship, depicting the port and the great Pharos (lighthouse) of Alexandria.jpg",
          "Si imbarca senza di lei", "lei.", credit="Foto Chappsnet · CC BY-SA 4.0"),
        P(s, "print", "Monica passa", "File:Heiliger Cyprianus.jpg", "San Cipriano, vescovo di Cartagine", "Cipriano.", credit="Maestro di Meßkirch · pubblico dominio"),
        P(s, "print", "Lo racconta", "File:Confessiones-UBU Hs. 41-f.001r-Tronende Augustinus met een hart doorboort met pijlen.jpg",
          "Le Confessioni, in un manoscritto medievale", "Confessioni.", credit="Manoscritto, Università di Utrecht · pubblico dominio"),
        P(s, "photo", "Ma non si", "File:Atrium of the Basilica of Sant'Ambrogio.jpg", "Milano, Sant'Ambrogio", "Milano.", credit="Foto Óðinn · CC BY-SA 2.5 CA"),
        P(s, "print", "Lì Agostino", "File:Juan de Valdés Leal - The Conversion and Baptism of St. Augustine by... - 1-1964 - Saint Louis Art Museum.jpg",
          "387 · il battesimo di Agostino (Valdés Leal)", "battezzato.", credit="Juan de Valdés Leal · pubblico dominio"),
        P(s, "print", "Madre e figlio", "File:Saint Augustine and Saint Monica.jpg", "A Ostia, in attesa della nave (Ary Scheffer)", "nave,", credit="Ary Scheffer · pubblico dominio"),
    ],
    closing=closing(s, "E tu, chi", "E tu, chi"),
    sfx=[sfx("sea", C(s, "nave,"), -20, 0.0, dur=4.0, fade_out=1.5)],
)

# ---------------------------------------------------------------- Aurelio 3 · largo San Pio V
s = "aurelio_3"
STREET[s] = ("Largo", "San Pio V")
DISPLAY[s] = [["Pio", "Quinto.", "V."], ["Pio", "Quinto,", "V,"], ["Pio", "Quinto", "V"], ["Paolo", "Quarto", "IV"]]
V34[s] = dict(
    zone="Aurelio", subs_from=C(s, "È largo"), music="rinasc_1",
    hook3={"img": "File:Bartolomeo Passarotti Pope Pius V.jpg", "credit": "Bartolomeo Passarotti, 1566 · pubblico dominio", "zoom": (1.0, 1.07), "dark": 0.25},
    scenes=[
        P(s, "print", "seppe della", "File:The Battle of Lepanto by Paolo Veronese.jpeg", None, None, credit="Paolo Veronese · pubblico dominio", zoom=[1.0, 1.06]),
        plaque(s, "È largo", "Aurelio · Municipio XIII"),
        P(s, "print", "Antonio Ghislieri", "File:Bartolomeo Passarotti Pope Pius V.jpg", None, None,
          namecard={"title": "Antonio Ghislieri", "sub": "nato nel 1504 in Piemonte", "cue": C(s, "nasce")}, zoom=[1.12, 1.02]),
        D(s, "domenicano", "FRA MICHELE", "frate domenicano"),
        P(s, "print", "Diventa papa", "File:Bust portrait of Pope Pius V MET DP836551.jpg", "1566 · papa Pio V", "1566,", credit="Mario Cartaro, 1567, Metropolitan Museum · CC0"),
        D(s, "vestito di", "IL PRIMO IN BIANCO?", "non è vero"),
        P(s, "print", "I papi", "File:August Kraus Pius V verehrt den Gekreuzigten.jpg", "Sotto, il saio bianco del suo ordine", "saio", credit="August Kraus · pubblico dominio"),
        P(s, "print", "Contro gli Ottomani", "File:Battle of Lepanto 1571.jpg", "La Lega Santa contro gli Ottomani", "Santa,", credit="Pittore ignoto, fine Cinquecento · pubblico dominio"),
        P(s, "print", "e il 7 ottobre", "File:The Battle of Lepanto by Paolo Veronese.jpeg", "Lepanto, 7 ottobre 1571 (Paolo Veronese)", "Lepanto.", zoom=[1.15, 1.03]),
        P(s, "print", "Secondo il racconto", "File:El Greco 050.jpg", "Pio V, ritratto di El Greco", "racconto,", credit="El Greco · pubblico dominio"),
        D(s, "il papa sapeva", "SAPEVA GIÀ", "due giorni prima", "dell'annuncio"),
        P(s, "photo", "All'Aurelio porta", "File:Aurelio - San Pio V 01.JPG", "La chiesa di San Pio V, all'Aurelio", "chiesa,", credit="Foto Croberto68 · pubblico dominio"),
    ],
    closing=closing(s, "E tu, sei", "E tu, sei", img="File:Roma, chiesa di San Pio V - Interno.jpg", credit="Foto Pufui PcPifpef · CC BY-SA 4.0", zoom=(1.1, 1.0),
                    chip="Dentro San Pio V"),
    sfx=[sfx("battle", C(s, "Lepanto."), -18, -0.2, dur=4.0, fade_out=1.5)],
)


# ---------------------------------------------------------------- Marconi 3 · viale Quirino Majorana
s = "marconi_3"
STREET[s] = ("Viale", "Quirino Majorana")
V34[s] = dict(
    zone="Marconi", subs_from=C(s, "È viale"), music="otto_4",
    hook3={"img": "File:Mechanical television receiver 1927 - Indiana State Museum.JPG", "credit": "Foto Daderot · pubblico dominio", "zoom": (1.0, 1.07), "dark": 0.25},
    scenes=[
        P(s, "photo", "che nel 1894", "File:Televisore meccanico, a disco di Nipkow - Museo scienza tecnologia Milano 02201.jpg", None, None,
          credit="Museo Scienza e Tecnologia di Milano · CC BY-SA 4.0", zoom=[1.12, 1.02]),
        plaque(s, "È viale", "Marconi · Municipio XI"),
        D(s, "Catania nel", "1871", "nasce a Catania"),
        P(s, "print", "Ingegnere e fisico,", "File:Majorana, Quirino – Scarica elettrica attraverso i gas e i raggi Röntgen, 1897 – BEIC 6486808.jpg",
          "Un suo libro del 1897, con prefazione di Blaserna", "Blaserna.", credit="Libro del 1897, BEIC · pubblico dominio"),
        D(s, "1894 pubblica", "1894", "«la visione a distanza»"),
        P(s, "photo", "sul problema", "File:Disco di nipkow per televisore meccanico - Museo scienza tecnologia Milano 12148.jpg", "Il disco di un televisore meccanico", "antenato",
          credit="Museo Scienza e Tecnologia di Milano · CC BY-SA 4.0"),
        P(s, "photo", "Dopo le scoperte", "File:Titanic's Marconi appartus.jpg", "Una stazione radio Marconi, ricostruita", "radio,", credit="Foto Cliff1066 · CC BY 2.0"),
        D(s, "e dal 1903", "1903", "telefonia senza fili"),
        P(s, "photo", "prove di", "File:Telefono a chiamata magnetica a batteria locale (BL) - Museo scienza tecnologia Milano as 5604.jpg", "Un telefono degli anni Dieci", "telegrafi,",
          credit="Museo Scienza e Tecnologia di Milano · CC BY-SA 4.0"),
        D(s, "poi insegna", "TORINO E BOLOGNA", "poi insegna"),
        D(s, "lo zio", "ETTORE MAJORANA", "suo nipote"),
        D(s, "il fisico scomparso", "1938", "Ettore scompare"),
        P(s, "photo", "Oggi il suo viale", "File:Q11 l re inventori 1180547.JPG", "Marconi, il lungotevere degli Inventori", "Trastevere.", credit="Foto Lalupa · CC BY-SA 3.0"),
    ],
    closing=closing(s, "E tu, che", "E tu, che", img="File:Ponte Marconi.jpg", credit="Foto Aquila12 · CC BY-SA 4.0", zoom=(1.12, 1.0), chip="Il ponte Marconi"),
    sfx=[],
)

# ---------------------------------------------------------------- Marconi 4 · via di Santa Passera (Portuense)
s = "marconi_4"
STREET[s] = ("Via", "di Santa Passera")
V34[s] = dict(
    zone="Portuense", subs_from=C(s, "È via"), music="medievale_a",
    hook3={"img": "File:Q11 Portuense - S. Passera 01.JPG", "credit": "Foto Croberto68 · pubblico dominio", "zoom": (1.0, 1.07), "dark": 0.25},
    scenes=[
        P(s, "photo", "che non è", "File:Q11 Portuense - S. Passera 03.JPG", None, None, credit="Foto Croberto68 · pubblico dominio", zoom=[1.12, 1.02]),
        plaque(s, "È via", "Portuense, accanto a Marconi · Municipio XI"),
        D(s, "Nessuna santa", "NESSUNA SANTA PASSERA", ""),
        P(s, "photo", "La chiesa è", "File:Q11 Portuense - S. Passera 06.JPG", "Santa Passera, inizio del V secolo", "secolo", credit="Foto Croberto68 · pubblico dominio"),
        P(s, "print", "sulla riva", "File:Pont sur le Tibre Parc d'Artillerie (Camp de Santa Passera) - estampe - btv1b53018867x.jpg",
          "Il Tevere a Santa Passera, stampa dell'Ottocento", "Tevere,", credit="Stampa francese, BnF · pubblico dominio"),
        P(s, "photo", "Secondo la tradizione,", "File:Q11 Portuense - S. Passera 14.JPG", None, None, credit="Foto Croberto68 · pubblico dominio"),
        P(s, "print", "dall'Egitto", "File:Cyrus and John of Alexandria (Menologion of Basil II).jpeg", "Ciro e Giovanni nel Menologio di Basilio II", "Giovanni.",
          credit="Menologio di Basilio II, intorno al 1000 · pubblico dominio"),
        P(s, "photo", "Per questo nei", "File:Q11 Portuense - S. Passera 02.JPG", None, None, credit="Foto Croberto68 · pubblico dominio"),
        D(s, "Sancti Abbacyri:", "SANCTI ABBACYRI", "«dell'abate Ciro»"),
        P(s, "photo", "Ciro. Poi,", "File:Q11 Portuense - S. Passera 12.JPG", None, None, credit="Foto Croberto68 · pubblico dominio"),
        D(s, "Abbaciro diventa", "ABBACIRO, PACERA", "nel Trecento, a forza di dirlo"),
        D(s, "e infine", "PASSERA", ""),
        D(s, "1317 parla", "1317", "«nel luogo detto Santa Pacera»"),
        P(s, "photo", "luogo detto", "File:Q11 Portuense - S. Passera 07.JPG", "Santa Passera oggi", "strada.", credit="Foto Croberto68 · pubblico dominio"),
    ],
    closing=closing(s, "E tu, sei", "E tu, sei", img="File:Q11 Portuense - S. Passera 09.JPG", credit="Foto Croberto68 · pubblico dominio", zoom=(1.12, 1.0), chip="Santa Passera, sul Tevere"),
    sfx=[],
)

# ---------------------------------------------------------------- Monteverde 3 · via Camillo de Lellis
s = "monteverde_3"
STREET[s] = ("Via", "Camillo de Lellis")
V34[s] = dict(
    zone="Monteverde", subs_from=C(s, "È via"), music="rinasc_2",
    hook3={"img": "File:Cristóbal Lozano - Ecstasy of Saint Camillus de Lellis - Google Art Project.jpg", "credit": "Cristóbal Lozano · pubblico dominio", "zoom": (1.0, 1.07), "dark": 0.25},
    scenes=[
        P(s, "photo", "che fu cacciato", "File:San Camillo Forlanini Hospital in 2020.01.jpg", None, None, credit="Foto Captain Raju · CC BY-SA 4.0", zoom=[1.12, 1.02]),
        plaque(s, "È via", "Monteverde · Municipio XII"),
        P(s, "photo", "Camillo nasce", "File:Bucchianico e Chieti - panoramio.jpg", "Bucchianico, in Abruzzo", "1550.", credit="Foto maury3001 · CC BY 3.0"),
        D(s, "il padre", "SOLDATO", "pigro e attaccabrighe,", "il padre lo manda a fare il soldato"),
        P(s, "photo", "Una piaga", "File:Ospedale San Giacomo in Augusta, Roma - Esterno (facciata su via Canova).jpg", "L'ospedale di San Giacomo degli Incurabili", "Incurabili.",
          credit="Foto Marco Ciaramella · CC BY-SA 4.0"),
        P(s, "photo", "Guarisce,", "File:Roma, coppia di albarelli con emblema ospedale di san giacomo degli incurabili (roma), 1627.JPG",
          "Vasi dell'ospedale degli Incurabili, 1627", "inserviente,", credit="Foto Sailko · CC BY-SA 3.0"),
        P(s, "print", "Torna alle armi,", "File:Sweerts, Michael - Soldiers Playing Dice - c. 1655.jpg", "Soldati che giocano a dadi (Michiel Sweerts)", "ventura,",
          credit="Michiel Sweerts, 1655 circa · pubblico dominio"),
        D(s, "si gioca", "AI DADI", "si gioca tutto"),
        P(s, "print", "Poi cambia vita.", "File:Saint Camillus de Lellis. Engraving by G. Fabbri. Wellcome V0031765.jpg", "San Camillo, incisione di G. Fabbri", "ospedali",
          credit="Wellcome Collection · CC BY 4.0"),
        D(s, "i Ministri", "MINISTRI DEGLI INFERMI", "l'ordine di Camillo"),
        P(s, "photo", "Muore a Roma", "File:Saint Camillus de Lellis in facade of church Santa Maria Maddalena.jpg", "San Camillo sulla facciata della Maddalena, a Roma", "1614.",
          credit="Foto Livioandronico2013 · CC BY-SA 4.0"),
        P(s, "photo", "Dopo la guerra,", "File:Ospedale san camillo forlanini.jpg", "L'ospedale San Camillo", "Camillo.", credit="Foto Carlo Dani · CC BY-SA 4.0"),
    ],
    closing=closing(s, "E tu, che", "E tu, che", img="File:San Camillo Forlanini Hospital in 2020.02.jpg", credit="Foto Captain Raju · CC BY-SA 4.0", zoom=(1.0, 1.12), chip="Il San Camillo, a Monteverde"),
    sfx=[],
)

# ---------------------------------------------------------------- Monteverde 4 · via Francesco Daverio
s = "monteverde_4"
STREET[s] = ("Via", "Francesco Daverio")
V34[s] = dict(
    zone="Monteverde", subs_from=C(s, "È via"), music="otto_1",
    hook3={"img": "File:Porta san Pancrazio, 3 giugno 1849.jpg", "credit": "Nino Costa · pubblico dominio", "zoom": (1.0, 1.07), "dark": 0.25},
    scenes=[
        P(s, "photo", "che morì", "File:P za s Pietro in Montorio - targa in memoria della difesa di Roma del 1849 (1877) P1090396.jpg", None, None,
          credit="Foto Lalupa · CC BY-SA 4.0", zoom=[1.12, 1.02]),
        plaque(s, "È via", "Monteverde · Municipio XII"),
        P(s, "photo", "Francesco Daverio nasce", "File:Sacro Monte di Varese panorama.JPG", "Varese, dal Sacro Monte", "1815.", credit="Foto Docfra · CC BY-SA 3.0"),
        D(s, "Cinque Giornate", "1848", "le Cinque Giornate di Milano"),
        D(s, "Mazzini lo manda", "GUIDA DI GARIBALDI", "mandato da Mazzini"),
        P(s, "photo", "perché conosce", "File:Gabinio.Dintorni Di Varese-Dalla Stazione Superiore Del Tram Del S.o Monte. Varese, Panorama Dal Sacro Monte Di Varese Con Il Lago 29A23.jpg",
          "Il panorama dal Sacro Monte di Varese", "Varesotto:", credit="Foto Mario Gabinio · CC BY 3.0"),
        P(s, "print", "L'anno dopo", "File:Giacomo Medici difende dal “Vascello” la Repubblica Romana.jpg", "La difesa del Vascello, 1849", "Francesi.",
          credit="Edoardo Matania, 1895 · pubblico dominio"),
        P(s, "photo", "Il 3 giugno", "File:22 Francesco Daverio.jpg", "Il busto di Daverio sul Gianicolo", "Gianicolo,", credit="pubblico dominio"),
        P(s, "print", "quasi nelle", "File:Villa Corsini a Roma nel 1849.jpg", "Villa Corsini nel 1849, disegno di Nino Costa", "Corsini", credit="Nino Costa · pubblico dominio"),
        D(s, "Enrico Dandolo.", "ENRICO DANDOLO", "un altro varesino"),
        P(s, "print", "Meno di un mese", "File:Porta San Pancrazio (77563956).jpg", "Porta San Pancrazio, stampa di Giuseppe Vasi", "Pancrazio,", credit="Giuseppe Vasi · pubblico dominio"),
        D(s, "muore anche il terzo,", "EMILIO MOROSINI", "il terzo varesino"),
    ],
    closing=closing(s, "E tu, fino", "E tu, fino", img="File:Gianicolo Parque - panoramio.jpg", credit="Foto Mister No · CC BY 3.0", zoom=(1.12, 1.0), chip="Il Gianicolo, il muro della Repubblica Romana"),
    sfx=[],
)

# ---------------------------------------------------------------- Aurelio 4 · piazza Pio XI
s = "aurelio_4"
STREET[s] = ("Piazza", "Pio XI")
DISPLAY[s] = [["Pio", "Undicesimo.", "XI."], ["Pio", "Undicesimo,", "XI,"], ["Pio", "Undicesimo", "XI"]]
V34[s] = dict(
    zone="Aurelio", subs_from=C(s, "È piazza"), music="otto_2",
    hook3={"img": "File:Monte Rosa east face.jpg", "credit": "Foto Marco Vespa · CC BY-SA 3.0", "zoom": (1.0, 1.07), "dark": 0.25},
    scenes=[
        P(s, "photo", "che, da giovane,", "File:MonteRosaWestseite gesehenVomGornergrat.JPG", None, None, credit="Foto Tobias Bender · CC BY-SA 3.0", zoom=[1.12, 1.02]),
        plaque(s, "È piazza", "Aurelio · Municipio XIII"),
        P(s, "photo", "Achille Ratti", "File:Desio SS Santi Siro e Materno facciata 1.jpg", "Desio, la basilica dei Santi Siro e Materno", "1857.", credit="Foto Verylemon · CC BY-SA 3.0"),
        P(s, "print", "Prete e studioso,", "File:Philip Alexius de László (1869–1937) - Portrait of Pope Pius XI (1857–1939) - JL 501 - Bodleian Libraries.jpg",
          "Achille Ratti, poi papa Pio XI (Philip de László)", "studioso,", credit="Philip de László, 1924 · pubblico dominio"),
        P(s, "photo", "la montagna.", "File:Massif du Mont Blanc.JPG", "Le Alpi", None, credit="Foto Ymaup · CC BY-SA 3.0"),
        D(s, "Il 31 luglio", "31 LUGLIO 1889", "in cima dalla parete orientale"),
        P(s, "photo", "è il primo", "File:Aerial image of the Monte Rosa east face (view from the east).jpg", "La parete est del Monte Rosa", "orientale.", credit="Foto Carsten Steger · CC BY-SA 4.0"),
        P(s, "photo", "Pochi giorni dopo", "File:Matterhorn sunset 2016 (Unsplash).jpg", "Il Cervino", "Cervino,", credit="Foto Sam Ferrara · CC0"),
        P(s, "photo", "e l'anno dopo", "File:Le Mont-Blanc 4 696 mètres, vu depuis le glacier des Deux-Alpes 3 500 mètres.jpg", "Il Monte Bianco", "nuova.", credit="Foto Celeda · CC BY-SA 4.0"),
        P(s, "photo", "Scrive per", "File:MonteRosaWestseite gesehenVomGornergrat.JPG", "Il Monte Rosa dal Gornergrat", "Italiano,", credit="Foto Tobias Bender · CC BY-SA 3.0", zoom=[1.0, 1.12]),
        D(s, "prudenza e", "PRUDENZA E CORAGGIO", "non roba da scavezzacolli"),
        P(s, "print", "Nel 1922", "File:Philip Alexius de László (1869–1937) - Portrait of Pope Pius XI (1857–1939) - JL 501 - Bodleian Libraries.jpg",
          "Pio XI, papa dal 1922", "papa.", credit="Philip de László, 1924 · pubblico dominio", zoom=[1.15, 1.03]),
        D(s, "dal 1929", "1929", "primo sovrano di un nuovo Stato"),
        P(s, "photo", "primo sovrano", "File:Medaglia 1929 opus Attilio Silvio Motti.jpg", "Medaglia per la Conciliazione, 1929", "Vaticano,", credit="Attilio Silvio Motti · pubblico dominio"),
        P(s, "photo", "il cui confine", "File:Vaticane mura 1.jpg", "Le mura vaticane", "dall'Aurelio.", credit="Foto Vincent de Groot · CC BY-SA 4.0"),
    ],
    closing=closing(s, "E tu, quale", "E tu, quale", img="File:Mura vaticane - Porta Pertusa 00400.JPG", credit="Foto Lalupa · pubblico dominio", zoom=(1.0, 1.12), chip="Porta Pertusa, nelle mura vaticane"),
    sfx=[],
)

# ---------------------------------------------------------------- Primavalle 3 · via Pietro Bembo
s = "primavalle_3"
STREET[s] = ("Via", "Pietro Bembo")
V34[s] = dict(
    zone="Primavalle", subs_from=C(s, "È via"), music="rinasc_3",
    hook3={"img": "File:Titian, Cardinal Pietro Bembo, 1539-1540, NGA 41638.jpg", "credit": "Tiziano · CC0", "zoom": (1.0, 1.07), "dark": 0.25},
    scenes=[
        P(s, "photo", "che scriveva", "File:Lucrezia Borgia, 1502, by unknown master of Mantua, modern cast - National Museum of Finland - DSC04050.JPG", None, None,
          credit="National Museum of Finland · CC0", zoom=[1.12, 1.02]),
        plaque(s, "È via", "Primavalle · Municipio XIV"),
        P(s, "print", "Pietro Bembo nasce", "File:Canaletto - Veduta del Canal Grande - Google Art Project.jpg", "Venezia, il Canal Grande (Canaletto)", "1470.", credit="Canaletto · pubblico dominio"),
        P(s, "print", "Poeta e studioso,", "File:Raffaello Sanzio - Pietro Bembo HIRES.jpg", "Bembo giovane, ritratto di Raffaello", "italiane.", credit="Raffaello · pubblico dominio"),
        P(s, "photo", "A Ferrara", "File:Ferrara Castello Estense 28mar06 01.jpg", "Ferrara, il Castello Estense", "conosce", credit="Foto Marcok · CC BY-SA 2.5"),
        P(s, "print", "allora moglie", "File:Coin of Lucrezia Borgia Duchess of Ferrara.jpg", "Lucrezia Borgia su una medaglia", "d'Este.", credit="Medaglista ignoto, Cinquecento · pubblico dominio"),
        D(s, "fatto di lettere:", "LETTERE D'AMORE", "forse solo platoniche"),
        P(s, "print", "solo platonico.", "File:-Prose di M. Pietro Bembo nelle quali si ragiona della volgar lingua ... diuise in tre libri.- -Author- Pietro BEMBO, Cardinal. -Contributor- Benedetto VARCHI -Publication Details- Firenze - - Upper cover (72c9).jpg",
          None, None, credit="British Library · CC0"),
        D(s, "Nel 1525", "1525", "Prose della volgar lingua"),
        P(s, "print", "le Prose", "File:-Prose di M. Pietro Bembo nelle quali si ragiona della volgar lingua ... diuise in tre libri.- -Author- Pietro BEMBO, Cardinal. -Contributor- Benedetto VARCHI -Publication Details- Firenze - - Upper and lower cover and spine (72c9).jpg",
          "Le Prose, in una copia antica", "oggi.", credit="British Library · CC0"),
        P(s, "print", "Nel 1539", "File:Titian, Cardinal Pietro Bembo, 1539-1540, NGA 41638.jpg", "Il cardinale Bembo, ritratto di Tiziano", "1547.", credit="Tiziano · CC0"),
        P(s, "photo", "E proprio in", "File:Quartiere XXVII Primavalle, Roma, Italy - panoramio - Laci30 (1).jpg", "Primavalle", "Bembo", credit="Foto Laci30 · CC BY 3.0"),
        D(s, "delle terme", "TERME ROMANE", "in via Pietro Bembo"),
    ],
    closing=closing(s, "E tu, che", "E tu, che", img="File:Roma Primavalle cortile casa popolare.jpg", credit="Foto Blackcat · CC BY-SA 4.0", zoom=(1.12, 1.0), chip="Primavalle, il cortile di una casa popolare"),
    sfx=[],
)

# ---------------------------------------------------------------- Primavalle 4 · via della Pineta Sacchetti
s = "primavalle_4"
STREET[s] = ("Via", "della Pineta Sacchetti")
V34[s] = dict(
    zone="Primavalle", subs_from=C(s, "È via"), music="rinasc_1",
    hook3={"img": "File:Villa Sacchetti.jpg", "credit": "Gaspar van Wittel · pubblico dominio", "zoom": (1.0, 1.07), "dark": 0.25},
    scenes=[
        P(s, "print", "che aveva", "File:Detail van verlorengegane plafondschildering in de Villa del Pigneto, RP-P-H-OB-207.742.jpg", None, None, credit="Rijksmuseum, 1668 · CC0", zoom=[1.12, 1.02]),
        plaque(s, "È via", "Primavalle · Municipio XIV"),
        P(s, "print", "I Sacchetti", "File:Rome Villa Borghese 2020 P04 Cardinal Giulio Sacchetti by Pietro da Cortona.jpg", "Il cardinale Giulio Sacchetti, di Pietro da Cortona", "marchesi.",
          credit="Pietro da Cortona · CC BY-SA 4.0"),
        D(s, "l'artista", "PIETRO DA CORTONA", "l'artista della villa"),
        P(s, "print", "a costruire", "File:Pietro da cortona, veduta di villa sacchetti a castelfusano, 01.jpg", "Villa Sacchetti a Castel Fusano, dipinta da Pietro da Cortona", "campagna.",
          credit="Pietro da Cortona, foto Francesco Bini · CC BY-SA 4.0"),
        P(s, "print", "Nasce il casino", "File:Palazzo del Pigneto – Etching by Alessandro Specchi.jpg", "Il casino del Pigneto, incisione di Alessandro Specchi", "Pigneto,",
          credit="Alessandro Specchi · pubblico dominio"),
        P(s, "print", "accanto a una", "File:Villa Sacchetti.jpg", "La villa e la pineta, di Gaspar van Wittel", "pineta.", credit="Gaspar van Wittel · pubblico dominio"),
        P(s, "print", "È un'opera", "File:Casino al Pigneto del Marchese Sacchetti. G. V. dis. ed. Inc. 183. (to accompany) Delle magnificenze di Roma antica e moderna - (IA dr casino-al-pigneto-del-marchese-sacchetti-g-v-dis-ed-inc-183-to-acco-13008636).jpg",
          "Il casino del Pigneto, stampa di Giuseppe Vasi", "Barocco,", credit="Giuseppe Vasi · pubblico dominio"),
        P(s, "print", "e influenza", "File:Detail van verlorengegane plafondschildering in de Villa del Pigneto, RP-P-H-OB-207.743.jpg", "Un soffitto della villa, oggi perduto", "Europa.",
          credit="Rijksmuseum, 1668 · CC0"),
        D(s, "i Sacchetti la", "1747", "la villa è abbandonata"),
        P(s, "photo", "Della villa oggi", "File:PinetoRegionalPark1.jpg", "Il Parco del Pineto", "nulla.", credit="Foto Notafly · CC BY-SA 3.0"),
        P(s, "photo", "Della pineta,", "File:Pineta Sacchetti Panorama.jpg", "La Pineta Sacchetti", "nome:", credit="Foto Jaspar74 · CC BY-SA 4.0"),
    ],
    closing=closing(s, "E tu, che", "E tu, che", img="File:Murales Primavalle Pinetasacchetti.jpg", credit="Foto Jaspar74 · CC BY-SA 4.0", zoom=(1.12, 1.0), chip="Un murale alla Pineta Sacchetti"),
    sfx=[],
)

# ---------------------------------------------------------------- Cassia 3 · via della Villa di Livia (Prima Porta)
s = "cassia_3"
STREET[s] = ("Via", "della Villa di Livia")
V34[s] = dict(
    zone="Prima Porta", subs_from=C(s, "È via"), music="antica_1",
    hook3={"img": "File:Gallina bianca 2.JPG", "credit": "Foto Syrio · CC BY-SA 4.0", "zoom": (1.0, 1.07), "dark": 0.25},
    scenes=[
        P(s, "print", "nata da", "File:Villa of Livia - Garden fresco 001.jpg", None, None, credit="Foto Gleb Simonov · pubblico dominio", zoom=[1.12, 1.02]),
        plaque(s, "È via", "Prima Porta · Municipio XV"),
        P(s, "photo", "Livia Drusilla", "File:Livia Drusilla, wife of Emperor Augustus, Basalt, ca. 31 BC, Louvre Museum (21772917122).jpg", "Livia Drusilla, Louvre", "imperatore.",
          credit="Foto Carole Raddato · CC BY-SA 2.0"),
        P(s, "photo", "Qui, al nono", "File:Villa di Livia Underground garden room 360 panorama.jpg", "La villa di Livia, la sala del giardino", "campagna.", credit="Foto Matthias Kabel · CC BY-SA 4.0"),
        P(s, "photo", "La leggenda", "File:Gallina bianca 2.JPG", "Una gallina bianca", "becco.", credit="Foto Syrio · CC BY-SA 4.0"),
        P(s, "photo", "Gli indovini", "File:Bay Leaves.JPG", "Foglie di alloro", "alloro,", credit="Foto Miansari66 · pubblico dominio"),
        P(s, "print", "da cui gli", "File:Villa of Livia - Garden fresco 004.jpg", "Il giardino dipinto della villa di Livia", "trionfi.", credit="Foto Gleb Simonov · CC0"),
        D(s, "albas:", "AD GALLINAS ALBAS", "alle galline bianche"),
        P(s, "print", "Nel 1863,", "File:Ritrovamento della statue di cesare augusto a prima porta - Le scienze e le arti sotto il pontificato di Pio IX bw.jpg",
          "Il ritrovamento della statua, 1863", "ritrovata", credit="Incisione del 1865 · pubblico dominio"),
        P(s, "photo", "la famosa statua", "File:Augustus from Prima Porta.jpg", "L'Augusto di Prima Porta, Musei Vaticani", "Porta.", credit="Foto Pablordas · CC BY-SA 4.0"),
        D(s, "c'è viale", "VIALE DELLE GALLINE BIANCHE", "a Labaro"),
    ],
    closing=closing(s, "E tu, ci", "E tu, ci", img="File:Z58 Prima Porta - il fosso di Prima Porta dalla stazione P1020009.JPG", credit="Foto Lalupa · CC BY-SA 3.0", zoom=(1.12, 1.0), chip="Prima Porta"),
    sfx=[],
)

# ---------------------------------------------------------------- Cassia 4 · via Fausta (Labaro)
s = "cassia_4"
STREET[s] = ("Via", "Fausta")
V34[s] = dict(
    zone="Labaro", subs_from=C(s, "È via"), music="antica_3",
    hook3={"img": "File:Giulio Romano - The Battle of the Milvian Bridge.jpg", "credit": "Giulio Romano · pubblico dominio", "zoom": (1.0, 1.07), "dark": 0.25},
    scenes=[
        P(s, "print", "che vide", "File:Battle at Pons Milvius detail 01.jpg", None, None, credit="Giulio Romano · pubblico dominio", zoom=[1.12, 1.02]),
        plaque(s, "È via", "Labaro · Municipio XV"),
        P(s, "print", "Fausta è la", "File:Roman coin, Nummus of Fausta (FindID 660554).jpg", "Fausta su una moneta romana", "Massimiano.", credit="Salisbury Museum, PAS · CC BY 2.0"),
        P(s, "photo", "Nel 307", "File:Head Constantine Musei Capitolini MC1072.jpg", "Costantino, Musei Capitolini", "Costantino,", credit="Musei Capitolini · pubblico dominio"),
        P(s, "print", "Ma il matrimonio", "File:Roman coin, nummus of Fausta (FindID 1000378).jpg", None, None, credit="Portable Antiquities Scheme · CC BY 2.0"),
        D(s, "un complotto", "310", "Fausta svela un complotto del padre"),
        P(s, "print", "E nel 312,", "File:Battle at Pons Milvius detail 02.jpg", "Costantino contro Massenzio, Stanze di Raffaello", "Massenzio.", credit="Giulio Romano · pubblico dominio"),
        D(s, "Massenzio muore.", "312", "Costantino vince, Massenzio muore"),
        P(s, "print", "Fausta diventa", "File:COIN (FindID 1030708).jpg", "Una moneta di Fausta del 326", "326.", credit="Portable Antiquities Scheme · CC BY 2.0"),
        P(s, "print", "E il nome Labaro?", "File:SIR PETER PAUL RUBENS SIEGEN 1577 - 1640 ANTWERP CONSTANTINE PRESENTING THE LABARUM TO HIS TROOPS.jpg", "Costantino e il labaro, di Rubens", "tradizione,",
          credit="Pieter Paul Rubens · pubblico dominio"),
        P(s, "photo", "il labaro,", "File:Labarum visto por Constantino I o Grande.jpg", "Il monogramma di Cristo su un sarcofago", "Cristo.", credit="Foto Principado de São Estevão · CC BY-SA 4.0"),
        D(s, "dalle rocce", "SAXA RUBRA", "le rocce rosse"),
    ],
    closing=closing(s, "E tu, quale", "E tu, quale", img="File:Z57 Labaro - stazione P1020018.JPG", credit="Foto Lalupa · CC BY-SA 3.0", zoom=(1.12, 1.0), chip="Labaro"),
    sfx=[],
)
