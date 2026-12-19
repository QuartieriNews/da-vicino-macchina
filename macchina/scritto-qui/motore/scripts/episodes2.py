# Scritto qui · puntate 3 e 4 di ogni quartiere (dal 13 novembre). Eseguito in fondo a episodes.py (exec), usa EP, Z, ZO.
# Ogni episodio: fatti dal dossier o da fonti aperte, annotate in LEGAME (web/build.py) e in docs/scritto-qui-libri-pagine.md.

_V = dict(tscale=1.0, vgain=1.5, mgain=0.16, music="racconto", rev_back=5)


def _new(k, **kw):
    e = dict(_V)
    e.update(kw)
    e.setdefault("voice_src", e["voice"])
    e.setdefault("fx", [])
    EP[k] = e


_new("29", slug="scritto-qui-prati-3-amicissimi", place="Lungotevere dei Mellini",
     voice="pr3c", voice_name="Umbriel",
     hook="Ma tu chi sei?", sub="A Prati, sul lungotevere dei Mellini", small="Una novella del 1902",
     close_after="Pirandello.", story_first="Sul",
     chunks=["Prati,|inizio Novecento.", "Sul lungotevere|dei Mellini,", "Gigi Mear aspetta il tram", "per andare in ufficio.",
             "Tira la tramontana.", "Ma proprio mentre|sta per salire,",
             "dal ponte Cavour|qualcuno lo chiama.", "Un uomo gli corre incontro,", "e lo abbraccia.", "Il tram riparte.",
             "Lo sconosciuto ricorda|l'infanzia,", "l'università a Padova,", "perfino suo fratello.",
             "Gigi non ha idea|di chi sia.", "Come chiedergli il nome,", "senza offenderlo?",
             "Questa storia|è in un libro:", "Novelle per un anno,", "di Luigi Pirandello.",
             "E tu, a Prati,", "hai mai finto|di riconoscere qualcuno?"],
     book={"title": "Novelle per un anno", "author": "Luigi Pirandello", "publisher": "Mondadori", "year": "1902",
           "genre": "Novelle"},
     question="E tu, a Prati, hai mai finto di riconoscere qualcuno?",
     credits=["Raccontato con parole nostre da: L. Pirandello, «Amicissimi» (1902), in Novelle per un anno",
              "Voce sintetica (IA) · musica ElevenLabs"],
     shots=[])

_new("30", slug="scritto-qui-pietralata-3-una-vita-violenta", place="Pietralata",
     voice="pt3c", voice_name="Vindemiatrix",
     hook="Chi conosce la strada?", sub="A Pietralata, la notte dell'alluvione", small="Un romanzo del 1959",
     close_after="Pasolini.", story_first="Tommaso",
     chunks=["Pietralata,|una notte di pioggia.", "Tommaso lascia il bar", "per aiutare la gente|della Piccola Shangai.",
             "In via dei Monti|di Pietralata", "un autobus è fermo|nell'acqua.", "Arrivano i pompieri,",
             "ma si devono fermare.", "Tommaso conosce la strada,", "e li guida a piedi.",
             "Più avanti|c'è una donna isolata.", "Un pompiere va dritto:", "non passa.",
             "Tommaso indica|un giro più largo,", "e si fa avanti,", "legato a una corda.",
             "Questa storia|è in un libro:", "Una vita violenta,", "di Pier Paolo Pasolini.",
             "E tu, a Pietralata,", "quale strada|conosci a memoria?"],
     book={"title": "Una vita violenta", "author": "Pier Paolo Pasolini", "publisher": "Garzanti", "year": "1959",
           "genre": "Romanzo"},
     question="E tu, a Pietralata, quale strada conosci a memoria?",
     credits=["Raccontato con parole nostre da: P. P. Pasolini, Una vita violenta (Garzanti, 1959)",
              "Voce sintetica (IA) · musica ElevenLabs"],
     shots=[])

_new("31", slug="scritto-qui-cinecitta-3-il-bar-di-cinecitta", place="Cinecittà",
     voice="cc3c", voice_name="Umbriel",
     hook="Il tuo primo lavoro?", sub="A Cinecittà, il bar degli studi nel 1937", small="Un romanzo di oggi",
     close_after="Veltroni.", story_first="Giovanni",
     chunks=["Via Tuscolana,|febbraio 1937.", "Giovanni ha sedici anni,", "e arriva in bicicletta|da via Urbana.",
             "Davanti a lui|c'è Cinecittà:", "gli studi sono nuovi,", "e non ancora finiti.", "L'ingresso lo intimidisce.", "Suo padre|gli ha trovato un lavoro:", "garzone al bar|degli studi.",
             "Lì lo accoglie|il responsabile,", "Franco Romoli.", "E per la prima volta,", "Giovanni passa|dietro il bancone.",
             "Chi vedrà,|dall'altra parte?",
             "Questa storia|è in un libro:", "Il bar di Cinecittà,", "di Walter Veltroni.",
             "E tu, a Cinecittà,", "ti ricordi|il tuo primo giorno|di lavoro?"],
     book={"title": "Il bar di Cinecittà", "author": "Walter Veltroni", "publisher": "HarperCollins", "year": "2026",
           "genre": "Romanzo"},
     question="E tu, a Cinecittà, ti ricordi il tuo primo giorno di lavoro?",
     credits=["Raccontato con parole nostre da: W. Veltroni, Il bar di Cinecittà (HarperCollins, 2026)",
              "Voce sintetica (IA) · musica ElevenLabs"],
     shots=[])

_new("32", slug="scritto-qui-garbatella-3-le-luci-nelle-case-degli-altri", place="Montagnola",
     voice="g3bc", voice_name="Vindemiatrix",
     hook="Un condominio può fare da famiglia?", sub="Alla Montagnola, nello stesso municipio della Garbatella",
     small="Un romanzo del 2010",
     close_after="Gamberale.", story_first="Mandorla",
     chunks=["Via Grotta Perfetta,|numero 315.", "Mandorla ha sei anni,", "e ha appena perso|la mamma,", "l'amministratrice|del palazzo.",
             "In una lettera,|la mamma rivela|un segreto:",
             "il papà di Mandorla|abita lì,", "in quel condominio.", "Ma chi è?", "La lettera non lo dice.",
             "Gli inquilini|si riuniscono.", "Potrebbero fare|il test del DNA.", "Invece scelgono|di crescere la bambina|tutti insieme.", "Può un condominio|diventare una famiglia?",
             "Questa storia|è in un libro:", "Le luci|nelle case degli altri,", "di Chiara Gamberale.",
             "E tu, alla Montagnola,", "a quale vicino|affideresti un segreto?"],
     book={"title": "Le luci nelle case degli altri", "author": "Chiara Gamberale", "publisher": "Mondadori", "year": "2010",
           "genre": "Romanzo"},
     question="E tu, alla Montagnola, a quale vicino affideresti un segreto?",
     credits=["Raccontato con parole nostre da: C. Gamberale, Le luci nelle case degli altri (Mondadori, 2010)",
              "Voce sintetica (IA) · musica ElevenLabs"],
     shots=[])

_new("33", slug="scritto-qui-garbatella-4-il-condominio-degli-amori-segreti", place="Garbatella",
     voice="g4c", voice_name="Umbriel",
     hook="Un vicino dal passato?", sub="Alla Garbatella, al Lotto V", small="Una commedia romantica",
     close_after="Ottomani.", story_first="Arriva",
     chunks=["Garbatella,|Lotto cinque.", "Arriva|un nuovo inquilino:", "Daniele, musicista.",
             "I vicini|sono già pronti:", "Matteo lo vuole|nell'orto,", "Paolo e Rudy|preparano un pranzo|di benvenuto.",
             "E Giovanna", "lo vede già accanto|a sua figlia, Anita.", "La mattina dopo,|Matteo li presenta.",
             "Ma per Anita|è una sorpresa:", "Daniele|lo conosce già,", "dai tempi del liceo.",
             "E avrebbe preferito|non rivederlo.", "Come si fa,|adesso,|da vicini?",
             "Questa storia|è in un libro:", "Il condominio|degli amori segreti,", "di Livia Ottomani.",
             "E tu, alla Garbatella,", "quanto conosci|i tuoi vicini?"],
     book={"title": "Il condominio degli amori segreti", "author": "Livia Ottomani", "publisher": "Newton Compton",
           "year": "2016", "genre": "Romanzo"},
     question="E tu, alla Garbatella, quanto conosci i tuoi vicini?",
     credits=["Raccontato con parole nostre da: L. Ottomani, Il condominio degli amori segreti (Newton Compton, 2016)",
              "Voce sintetica (IA) · musica ElevenLabs"],
     shots=[])

_new("34", slug="scritto-qui-primavalle-3-mutevoli-nascondigli", place="Monte Mario",
     voice="pv3c", voice_name="Umbriel",
     hook="Chi ti segue in curva?", sub="A Monte Mario, sulla Panoramica, di notte", small="Un thriller di oggi",
     close_after="Sabatini.", story_first="Leo",
     chunks=["Monte Mario,|di notte.", "Leo Malinverno,|giornalista,", "scende in Lambretta|per la Panoramica,",
             "la strada|tutta curve.", "Nello specchietto,|due fari.", "Dietro di lui|c'è una Passat malconcia.",
             "E alla guida", "c'è un uomo|che tutta Roma cerca:", "il Tatuatore,|un assassino.",
             "Accelera.", "Ma le curve|si stringono,", "e la Passat|non lo molla.",
             "Fin dove si può scappare,|su quella strada?",
             "Questa storia|è in un libro:", "Mutevoli nascondigli,", "di Mariano Sabatini.",
             "E tu, a Monte Mario,", "la Panoramica|la fai di giorno|o di notte?"],
     book={"title": "Mutevoli nascondigli", "author": "Mariano Sabatini", "publisher": "Indomitus", "year": "2026",
           "genre": "Thriller"},
     question="E tu, a Monte Mario, la Panoramica la fai di giorno o di notte?",
     credits=["Raccontato con parole nostre da: M. Sabatini, Mutevoli nascondigli (Indomitus, 2026)",
              "Voce sintetica (IA) · musica ElevenLabs"],
     shots=[])

_new("35", slug="scritto-qui-primavalle-4-piccioni-e-farfalle", place="Primavalle",
     voice="pv4c", voice_name="Vindemiatrix",
     hook="Una rivoluzione in versi?", sub="A Primavalle, uno scrittore e i suoi lettori", small="Un romanzo di oggi",
     close_after="Mequio.", story_first="Arriva",
     chunks=["Primavalle.", "Arriva dalla Svizzera|uno scrittore in crisi:", "si chiama Delemberte.",
             "A Roma|vende schede telefoniche.", "Un giorno,|in un pub del quartiere,", "un lettore lo riconosce:",
             "si chiama Noè,", "e ama il suo romanzo.", "Per Noè e i suoi amici,", "Delemberte|è quasi un messia.",
             "E gli chiedono:", "insegnaci|a fare la rivoluzione.", "Con la poesia.",
             "Si può cambiare|un quartiere|a colpi di versi?",
             "Questa storia|è in un libro:", "Piccioni e farfalle|fanno la rivoluzione,", "di Maurizio Mequio.",
             "E tu, a Primavalle,", "che cosa cambieresti|con una poesia?"],
     book={"title": "Piccioni e farfalle fanno la rivoluzione", "author": "Maurizio Mequio", "publisher": "Terre Sommerse",
           "year": "2015", "genre": "Romanzo"},
     question="E tu, a Primavalle, che cosa cambieresti con una poesia?",
     credits=["Raccontato con parole nostre da: M. Mequio, Piccioni e farfalle fanno la rivoluzione (Terre Sommerse, 2015)",
              "Voce sintetica (IA) · musica ElevenLabs"],
     shots=[])

# --- immagini e grafiche (13 novembre)
EP["29"]["shots"] = [
    ("pr3_lavori", None, dict(cx=0.5, cy=0.5, z0=1.0, z1=1.12, tag="Ponte Cavour, 1900")),
    ("pr3_mellini", ("Sul",), dict(cx=0.5, cy=0.5, z0=1.1, z1=1.0, tag="Lungotevere dei Mellini")),
    ("pr3_srto", ("Gigi",), dict(cx=0.5, cy=0.3, z0=1.0, z1=1.25, tag="")),
    ("pr3_strada", ("dal",), dict(cx=0.5, cy=0.5, z0=1.0, z1=1.12, tag="Ponte Cavour")),
    ("pr3_tram", ("Il", 1), dict(cx=0.5, cy=0.55, z0=1.15, z1=1.05, tag="")),
    ("pr3_bn", ("sconosciuto",), dict(cx=0.62, cy=0.5, z0=1.0, z1=1.1, tag="Ponte Cavour")),
    ("pr3_tevere", ("Gigi", 1), dict(cx=0.5, cy=0.5, z0=1.12, z1=1.0, tag="Ponte Cavour")),
    ("pr3_golik", ("Questa",), dict(cx=0.5, cy=0.5, z0=1.0, z1=1.1, tag="Ponte Cavour")),
]
EP["29"]["fx"] = [{"type": "big", "from": ("Come",), "lead": -0.1, "to": ("offenderlo?",), "hold": 0.6, "text": "E tu chi sei?",
                   "size": 140, "color": (255, 236, 214)}]
EP["30"]["shots"] = [
    ("pt3_pallotti05", None, dict(cx=0.5, cy=0.5, z0=1.0, z1=1.1, tag="Pietralata")),
    ("pt3_edicola", ("Tommaso",), dict(cx=0.5, cy=0.5, z0=1.1, z1=1.0, tag="Via di Pietralata")),
    ("g_allagata", ("In",), dict(cx=0.4, cy=0.5, z0=1.0, z1=1.15, tag="")),
    ("g_allagata", ("Tommaso", 1), dict(cx=0.82, cy=0.46, z0=1.6, z1=1.75, tag="")),
    ("g_corda", ("Più",), dict(cx=0.8, cy=0.38, z0=1.5, z1=1.35, tag="")),
    ("g_corda", ("Tommaso", 2), dict(cx=0.45, cy=0.65, z0=1.0, z1=1.12, tag="")),
    ("pt3_pallotti02", ("Questa",), dict(cx=0.5, cy=0.5, z0=1.0, z1=1.1, tag="Pietralata")),
]
EP["31"]["shots"] = [
    ("cc3_tusc", None, dict(cx=0.5, cy=0.5, z0=1.0, z1=1.12, tag="Via Tuscolana")),
    ("cc3_bici", ("Giovanni",), dict(cx=0.5, cy=0.55, z0=1.05, z1=1.15, tag="")),
    ("g_studi", ("Davanti",), dict(cx=0.5, cy=0.4, z0=1.0, z1=1.1, tag="")),
    ("g_cancello", ("L'ingresso",), dict(cx=0.5, cy=0.55, z0=1.1, z1=1.0, tag="")),
    ("g_bancone", ("garzone",), dict(cx=0.5, cy=0.45, z0=1.0, z1=1.1, tag="")),
    ("g_bancone", ("Giovanni", 1), dict(cx=0.3, cy=0.58, z0=1.6, z1=1.75, tag="")),
    ("cc3_tusc2", ("Questa",), dict(cx=0.5, cy=0.5, z0=1.0, z1=1.1, tag="Tuscolana")),
]
EP["32"]["shots"] = [
    ("g3_palazzo", None, dict(cx=0.75, cy=0.45, z0=1.0, z1=1.12, tag="Via di Grotta Perfetta")),
    ("g3_pini", ("Mandorla",), dict(cx=0.5, cy=0.5, z0=1.1, z1=1.0, tag="Via di Grotta Perfetta")),
    ("g_finestre", ("In",), dict(cx=0.5, cy=0.45, z0=1.0, z1=1.12, tag="")),
    ("g3_fontana", ("Ma",), dict(cx=0.5, cy=0.5, z0=1.0, z1=1.1, tag="Via di Grotta Perfetta")),
    ("g3_via4", ("Invece",), dict(cx=0.5, cy=0.5, z0=1.12, z1=1.0, tag="Via di Grotta Perfetta")),
    ("g_finestre", ("Questa",), dict(cx=0.5, cy=0.6, z0=1.5, z1=1.35, tag="")),
]
EP["32"]["fx"] = [{"type": "note", "from": ("lettera,",), "lead": -0.2, "to": ("condominio.",), "hold": 0.8, "size": 92, "cy": 1000,
                   "lines": [("Tuo papà", ("papà",), ("Mandorla",)), ("abita qui.", ("abita",), ("condominio.",))]}]
EP["32"]["tscale"] = 0.97
EP["33"]["shots"] = [
    ("g4_lotti", None, dict(cx=0.4, cy=0.5, z0=1.0, z1=1.12, tag="Garbatella")),
    ("g4_g3", ("Arriva",), dict(cx=0.5, cy=0.5, z0=1.1, z1=1.0, tag="Garbatella")),
    ("g4_bimbi", ("I",), dict(cx=0.5, cy=0.55, z0=1.0, z1=1.12, tag="Garbatella")),
    ("g4_g22", ("Giovanna",), dict(cx=0.5, cy=0.5, z0=1.0, z1=1.1, tag="Garbatella")),
    ("g4_piazza", ("La",), dict(cx=0.5, cy=0.5, z0=1.1, z1=1.0, tag="Garbatella")),
    ("g4_old", ("dai",), dict(cx=0.5, cy=0.5, z0=1.0, z1=1.12, tag="Garbatella")),
    ("g4_vis", ("Questa",), dict(cx=0.5, cy=0.5, z0=1.0, z1=1.1, tag="Garbatella")),
]
EP["34"]["sub"] = "A Monte Mario, a due passi da Primavalle, di notte"
EP["34"]["tail"] = 1.4
EP["34"]["voice"] = EP["34"]["voice_src"] = "pv3d"


def _ep(k, slug, place, voice, vname, hook, sub, small, close, first, chunks, book, question, src):
    _new(k, slug=slug, place=place, voice=voice, voice_name=vname, hook=hook, sub=sub, small=small,
         close_after=close, story_first=first, chunks=chunks, book=book, question=question,
         credits=[f"Raccontato con parole nostre da: {src}", "Voce sintetica (IA) · musica ElevenLabs"], shots=[])


_ep("36", "scritto-qui-montesacro-3-le-dirimpettaie", "Talenti", "ms3c", "Vindemiatrix",
    "Chi sono le tre vicine?", "A Talenti, nel municipio di Montesacro", "Un romanzo di oggi", "Bortone.", "In",
    ["Talenti, 1974.", "In cucina|c'è una bambina|sul seggiolone:", "non ha nemmeno un anno.", "Sua madre|mette un disco:",
     "la Cavalcata|delle Valchirie.", "Gli archi esplodono,", "la bambina|spalanca la bocca,", "e la mamma|ci infila la pappa.",
     "Tre anni dopo,|sulla moquette blu,", "suonano alla porta.", "Sono le vicine|della mamma,",
     "belle come dee,", "vestite|di colori accesi.", "E la bambina|corre ad aprire.", "Chi sono,|queste tre signore?",
     "Questa storia|è in un libro:", "Le dirimpettaie,", "di Serena Bortone.", "E tu, a Talenti,", "chi erano le vicine|della tua infanzia?"],
    {"title": "Le dirimpettaie", "author": "Serena Bortone", "publisher": "Rizzoli", "year": "2026", "genre": "Romanzo"},
    "E tu, a Talenti, chi erano le vicine della tua infanzia?", "S. Bortone, Le dirimpettaie (Rizzoli, 2026)")

_ep("37", "scritto-qui-montesacro-4-fuga", "Ponte Nomentano", "ms4c", "Umbriel",
    "Una fuga sul carretto del latte?", "Sulla Nomentana, fino a Ponte Nomentano", "Una novella del 1912", "Pirandello.", "Il",
    ["Via Nomentana,|una sera di nebbia.", "Il signor Bareggi|torna a casa a piedi.", "E sogna di scappare via.|Per sempre.", "Davanti a casa|c'è il carretto del lattaio.", "Bareggi|sale a cassetta,", "e dà una frustata|al cavallo.", "Il cavallo fa un salto,|e parte al galoppo.",
     "Dietro,|bidoni e orci del latte|rimbalzano.", "Bareggi ride,|nel terrore.", "Il carretto vola|sul ponte Nomentano.",
     "Fin dove arriverà?", "Questa storia|è in un libro:", "Novelle per un anno,", "di Luigi Pirandello.",
     "E tu, a Montesacro,", "da che cosa|scapperesti?"],
    {"title": "Novelle per un anno", "author": "Luigi Pirandello", "publisher": "Mondadori", "year": "1912", "genre": "Novelle"},
    "E tu, a Montesacro, da che cosa scapperesti?", "L. Pirandello, «Fuga» (1912), in Novelle per un anno")

_ep("38", "scritto-qui-trieste-4-berecche-e-la-guerra", "Via Nomentana", "ts4c", "Vindemiatrix",
    "Si può parlare con le stelle?", "In fondo alla via Nomentana, davanti a Villa Torlonia", "Un racconto del 1915", "Pirandello.", "Berecche",
    ["In fondo|alla via Nomentana,", "1914.", "Berecche, pensionato,", "abita in una traversa|senza lampioni.", "La sera,|dalle finestre,", "conversa con le stelle,", "e guarda i pini|e i cipressi|di Villa Torlonia.", "In Europa|è scoppiata la guerra.",
     "E lui ha paura|che spenga|ogni luce di civiltà.", "La moglie e i figli|si annoiano,", "in quell'esilio.", "Ma lui|ha rinnovato l'affitto,",
     "per tre anni.", "Che cosa cambierà,|dopo la guerra?", "Questa storia|è in un libro:", "Berecche e la guerra,", "di Luigi Pirandello.",
     "E tu,|da quale finestra", "guardi Villa Torlonia?"],
    {"title": "Berecche e la guerra", "author": "Luigi Pirandello", "publisher": "Facchi", "year": "1919", "genre": "Racconto"},
    "E tu, da quale finestra guardi Villa Torlonia?", "L. Pirandello, Berecche e la guerra (1915; in volume 1919), cap. II")

_ep("39", "scritto-qui-trieste-3-assassinio-a-villa-borghese", "Villa Borghese", "ts3c", "Umbriel",
    "Un commissariato in un parco?", "A Villa Borghese, nel municipio del Trieste", "Un giallo di oggi", "Veltroni.", "Buonvino",
    ["Villa Borghese.", "Oggi Buonvino|diventa commissario.", "Si sveglia presto,", "dà da mangiare ai gatti,", "sceglie una cravatta.",
     "Poi passa dal fioraio,|in via Piave,", "e manda un'orchidea|alla sua ex, Lavinia,", "con un biglietto:", "volevo sapessi|che ce l'ho fatta.",
     "Per strada,|un topo enorme|lo fissa.", "Brutto segno?", "Il suo commissariato|è davvero strano:", "sta dentro|Villa Borghese.",
     "Che cosa succede,|tra quegli alberi?", "Questa storia|è in un libro:", "Assassinio a Villa Borghese,", "di Walter Veltroni.",
     "E tu,|a Villa Borghese,", "che cosa hai visto|di strano?"],
    {"title": "Assassinio a Villa Borghese", "author": "Walter Veltroni", "publisher": "Marsilio", "year": "2019", "genre": "Giallo"},
    "E tu, a Villa Borghese, che cosa hai visto di strano?", "W. Veltroni, Assassinio a Villa Borghese (Marsilio, 2019)")

_ep("40", "scritto-qui-prati-4-distrazione", "Prati", "pr4c", "Vindemiatrix",
    "Il portone sbagliato?", "A Prati di Castello, un pomeriggio d'agosto", "Una novella del 1907", "Pirandello.", "Le",
    ["Prati di Castello,|un pomeriggio d'agosto.", "Le case sono nuove,|e vuote.", "Arriva un carro funebre,",
     "e si ferma|davanti a un portone.", "Il cocchiere, Scalabrino,|ha sonno:", "si cala la tuba sul naso,", "e si addormenta.",
     "Dalla drogheria|esce il droghiere:", "Più in là!", "Scalabrino|va avanti,", "e si riaddormenta.",
     "Somaro,|borbotta il droghiere.", "Lui,|prima,|ha fatto il portinaio,|il sagrestano,|il vetturino,",
     "e ha litigato con tutti.", "Arriverà, almeno,|a destinazione?", "Questa storia|è in un libro:", "Novelle per un anno,",
     "di Luigi Pirandello.", "E tu, a Prati,", "hai mai sbagliato portone?"],
    {"title": "Novelle per un anno", "author": "Luigi Pirandello", "publisher": "Mondadori", "year": "1907", "genre": "Novelle"},
    "E tu, a Prati, hai mai sbagliato portone?", "L. Pirandello, «Distrazione» (1907), in Novelle per un anno")

_ep("41", "scritto-qui-monteverde-3-una-storia-quasi-solo-d-amore", "Monteverde Vecchio", "mv3c", "Umbriel",
    "Un amore in una scuola di teatro?", "A Monteverde Vecchio, in una scuola di teatro", "Un romanzo di oggi", "Paolo.", "Grazia",
    ["Monteverde Vecchio.", "Grazia Palazzi|un tempo|faceva l'attrice:", "oggi dirige|una scuola di teatro.", "Vuole aprire|un corso per anziani,",
     "e scrive|a un vecchio allievo:", "Nino.", "Lui vive a Londra,", "e fa fatica|ad arrivare a fine mese.", "Accetta,|e torna a Roma.",
     "Una sera d'ottobre,|davanti al teatro,", "incontra Teresa,|la nipote di Grazia.", "Lavora|in un'agenzia di viaggi,", "Ha sette anni più di lui.", "E adesso?",
     "Questa storia|è in un libro:", "Una storia|quasi solo d'amore,", "di Paolo Di Paolo.", "E tu, a Monteverde,",
     "dove ti sei innamorato?"],
    {"title": "Una storia quasi solo d'amore", "author": "Paolo Di Paolo", "publisher": "Feltrinelli", "year": "2016", "genre": "Romanzo"},
    "E tu, a Monteverde, dove ti sei innamorato?", "P. Di Paolo, Una storia quasi solo d'amore (Feltrinelli, 2016)")

_ep("42", "scritto-qui-centocelle-3-dove-finisce-roma", "Centocelle", "ce3c", "Vindemiatrix",
    "Una ragazza contro la guerra?", "A Centocelle, durante l'occupazione", "Un romanzo di oggi", "Soriga.", "Ida",
    ["Centocelle,|in guerra.", "Ida è arrivata|dalla Sardegna|a dodici anni,", "a casa della sorella,|Agnese.", "Il cognato|è un fascista.",
     "Nel luglio del '43|le bombe|cadono su Roma,", "e lui muore.", "Poi la sua amica Micol|sparisce,", "con i genitori,|su una macchina nera.",
     "Comincia l'occupazione:|nove mesi.", "E Ida diventa|staffetta della Resistenza.", "Porta messaggi|per la città.",
     "Fin dove|la porterà|questo coraggio?", "Questa storia|è in un libro:", "Dove finisce Roma,", "di Paola Soriga.",
     "E tu, a Centocelle,", "che storie della guerra|ti hanno raccontato?"],
    {"title": "Dove finisce Roma", "author": "Paola Soriga", "publisher": "Einaudi", "year": "2012", "genre": "Romanzo"},
    "E tu, a Centocelle, che storie della guerra ti hanno raccontato?", "P. Soriga, Dove finisce Roma (Einaudi, 2012)")

_ep("43", "scritto-qui-centocelle-4-centocelle", "Centocelle", "ce4c", "Umbriel",
    "Una caccia alla volpe a Centocelle?", "A Centocelle, quando c'era la campagna", "Un romanzo del 1908", "Angeli.", "Il",
    ["Centocelle,|il 15 novembre.", "Il quartiere|ancora non c'è:", "c'è una tenuta,", "con una vecchia torre|su una collina,",
     "Alle otto|arriva un carro|con una tenda:", "è del sor Filippo,", "che prepara la colazione|ai cacciatori.",
     "Il guardiano,|seduto sulla staccionata,", "sospira:|brutta giornata!", "Poi arriva|un carrozzone giallo.", "Si apre lo sportello,",
     "e salta fuori|la muta dei cani.", "Sta per cominciare|la caccia alla volpe.",
     "Questa storia|è in un libro:", "Centocelle,", "di Diego Angeli.", "E tu, a Centocelle,", "che cosa c'era|al posto di casa tua?"],
    {"title": "Centocelle", "author": "Diego Angeli", "publisher": "Treves", "year": "1908", "genre": "Romanzo"},
    "E tu, a Centocelle, che cosa c'era al posto di casa tua?", "D. Angeli, Centocelle (Treves, 1908), cap. I")

_ep("44", "scritto-qui-ostia-2-la-bambina-magica", "Ostia", "os2c", "Vindemiatrix",
    "Una città svuotata in una notte?", "A Ostia, nel 1943", "Un romanzo di oggi", "Marinelli.", "Anna",
    ["Ostia, 1943.", "Anna ha cinque anni.", "Sua madre|fa la portinaia,", "e lei scende di corsa|i tre gradini del palazzo.",
     "Poi arriva l'armistizio.", "E da un giorno all'altro|Ostia si svuota:", "se ne vanno tutti.", "Restano solo|il capostazione, Giovanni,",
     "e la sua famiglia.", "In città|entrano i tedeschi.", "Poi gli Alleati|sbarcano ad Anzio.",
     "Che cosa resterà|del pontile,", "della stazione,", "dello Stabilimento Roma?", "Questa storia|è in un libro:",
     "La bambina magica,", "di Aldo Marinelli.", "E tu, a Ostia,", "che cosa ti raccontavano|i nonni della guerra?"],
    {"title": "La bambina magica", "author": "Aldo Marinelli", "publisher": "Edizioni Simple", "year": "2024", "genre": "Romanzo"},
    "E tu, a Ostia, che cosa ti raccontavano i nonni della guerra?", "A. Marinelli, La bambina magica (Edizioni Simple, 2024)")

_ep("45", "scritto-qui-torrino-2-arrivederci-roma", "EUR", "tr2c", "Vindemiatrix",
    "Un anello con un nome inciso?", "All'EUR, in viale Pasteur, a due passi dal Torrino", "Un noir di oggi", "Mazzarella.", "Flaminia",
    ["EUR, viale Pasteur.", "Flaminia esce dall'ufficio|di corsa:", "lavora|dallo zio notaio,", "ma sognava di fare|l'attrice.",
     "La sua macchina|è parcheggiata lì,", "e la sorveglia Melina:", "quattro euro al giorno.", "Melina è siciliana,|a Roma per amore,",
     "Quel giorno|le regala un anello", "con uno smeraldo:", "in tinta con i tuoi occhi,|le dice.",
     "Dentro|c'è inciso un nome:", "Alma.", "Flaminia sale in macchina,", "e va|dal suo ex.", "Chi era, Alma?",
     "Questa storia|è in un libro:", "Arrivederci, Roma,", "di Monica Mazzarella.", "E tu, all'EUR,", "in quale strada|lavori?"],
    {"title": "Arrivederci, Roma", "author": "Monica Mazzarella", "publisher": "IoScrittore", "year": "2025", "genre": "Noir"},
    "E tu, all'EUR, in quale strada lavori?", "M. Mazzarella, Arrivederci, Roma (IoScrittore, 2025)")

_ep("46", "scritto-qui-pietralata-4-ina-casa", "Tiburtino", "pt4c", "Umbriel",
    "Una casa vera, finalmente?", "A Pietralata, le case nuove sulla Tiburtina", "Un romanzo del 1959", "Pasolini.", "Il",
    ["Pietralata,|dopo la guerra.", "Torquato,|il padre di Tommaso,", "chiede una casa da anni.",
     "Ma vive ancora|in una baracca,|vicino al fiume.", "Poi, sulla Tiburtina,|poco più su del Forte,", "spuntano i palazzi|dell'INA Casa.",
     "La gente li chiama|Alice nel Paese delle Meraviglie.", "Un giorno,|la notizia:",
     "un appartamento|tocca a lui!", "E sulla porta della baracca",
     "butta un secchio d'acqua:", "lì non ci vuole tornare|mai più.", "Questa storia|è in un libro:", "Una vita violenta,",
     "di Pier Paolo Pasolini.", "E tu, a Pietralata,", "ti ricordi|il giorno del trasloco?"],
    {"title": "Una vita violenta", "author": "Pier Paolo Pasolini", "publisher": "Garzanti", "year": "1959", "genre": "Romanzo"},
    "E tu, a Pietralata, ti ricordi il giorno del trasloco?", "P. P. Pasolini, Una vita violenta (Garzanti, 1959)")

_ep("47", "scritto-qui-monteverde-4-il-forlanini", "Monteverde Nuovo", "mv4c", "Vindemiatrix",
    "L'ultimo saluto al cancello?", "A Monteverde Nuovo, al Forlanini", "Un romanzo del 1959", "Pasolini.", "Tommaso",
    ["Monteverde Nuovo,|una sera.", "Tommaso scende dal tredici|con sua madre.", "Deve entrare|al Forlanini:",
     "dicono che è malato|di tubercolosi.", "Lui è sicuro|di non avere niente.", "Davanti,|un cancello sbarrato,",
     "e in fondo|un palazzone pieno di colonne,", "grande come un teatro.", "Corridoi, scale, uffici.",
     "Poi deve salutare|la madre.", "Lei lo abbraccia forte,", "e se ne va in fretta,",
     "sbagliando strada,", "per non farsi vedere|piangere.", "Questa storia|è in un libro:", "Una vita violenta,",
     "di Pier Paolo Pasolini.", "E tu, a Monteverde,", "chi ti è stato vicino|nei giorni difficili?"],
    {"title": "Una vita violenta", "author": "Pier Paolo Pasolini", "publisher": "Garzanti", "year": "1959", "genre": "Romanzo"},
    "E tu, a Monteverde, chi ti è stato vicino nei giorni difficili?", "P. P. Pasolini, Una vita violenta (Garzanti, 1959)")

_ep("48", "scritto-qui-marconi-3-divorzio-all-islamica", "Viale Marconi", "mc3c", "Umbriel",
    "Una spia al bar?", "A viale Marconi, che qualcuno chiama Little Cairo", "Un romanzo di oggi", "Lakhous.", "Christian",
    ["Viale Marconi,", "che qualcuno chiama|Little Cairo.", "Christian è siciliano.", "I servizi segreti|gli chiedono|una cosa strana:",
     "diventare Issa,|un immigrato tunisino.", "Deve scoprire|se nel quartiere|si prepara un attentato.",
     "Così Issa|comincia a frequentare|il bar di Akram,", "con Al Jazeera|sempre accesa.", "Intanto, Safia,|egiziana,",
     "porta il velo|perché lo vuole il marito,", "e di nascosto|fa la parrucchiera.", "Chi è davvero|pericoloso, qui?",
     "Questa storia|è in un libro:", "Divorzio all'islamica|a viale Marconi,", "di Amara Lakhous.", "E tu, a viale Marconi,",
     "qual è il tuo bar?"],
    {"title": "Divorzio all'islamica a viale Marconi", "author": "Amara Lakhous", "publisher": "e/o", "year": "2010", "genre": "Romanzo"},
    "E tu, a viale Marconi, qual è il tuo bar?", "A. Lakhous, Divorzio all'islamica a viale Marconi (e/o, 2010)")

_ep("49", "scritto-qui-cassia-3-il-fu-mattia-pascal", "Ponte Milvio", "cs3c", "Umbriel",
    "Si può scappare dalla propria ombra?", "Sulla Flaminia, vicino a Ponte Milvio", "Un romanzo del 1904", "Pirandello.", "Adriano",
    ["Via Flaminia,|vicino a Ponte Milvio.", "Adriano Meis|cammina come un matto.", "Ma Adriano Meis|non esiste:",
     "è Mattia Pascal,|che tutti credono morto,", "e che a Roma|vive con un nome falso.", "Così, per la strada,|guarda la sua ombra.", "E gli pare|l'ombra di un morto.",
     "Passa un carro,|e lui lo lascia passare|sopra l'ombra.", "Poi arriva un cagnolino,",
     "e ci alza la zampa sopra.", "Chi è più ombra,|lui o lei?", "Questa storia|è in un libro:",
     "Il fu Mattia Pascal,", "di Luigi Pirandello.", "E tu, a Ponte Milvio,", "qual è la tua passeggiata?"],
    {"title": "Il fu Mattia Pascal", "author": "Luigi Pirandello", "publisher": "Treves", "year": "1904", "genre": "Romanzo"},
    "E tu, a Ponte Milvio, qual è la tua passeggiata?", "L. Pirandello, Il fu Mattia Pascal (1904), cap. XV")

_ep("50", "scritto-qui-torre-angela-3-tanto-poco-il-primo-giorno", "Torre Maura", "ta3c", "Vindemiatrix",
    "Il ripetente era il professore?", "A Torre Maura, qui vicino a Torre Angela", "Un romanzo di oggi", "Lodoli.", "La",
    ["Torre Maura,|un giorno di pioggia.", "La bidella|apre il portone della scuola:", "davanti c'è un ragazzo|alto e magro,",
     "fradicio|dalla testa ai piedi.", "Lei lo prende|per un ripetente.",
     "Gli asciuga gli occhiali:", "figlio mio,|sei un disastro.", "E lui:", "mi chiamo Matteo Romoli,",
     "sono un professore di lettere.", "Prendo servizio oggi.", "Da quel momento|lei gli dà del lei.",
     "E da quel momento|comincia a volergli bene.", "Questa storia|è in un libro:", "Tanto poco,", "di Marco Lodoli.",
     "E tu, a Torre Maura,", "ti ricordi|il tuo primo giorno di scuola?"],
    {"title": "Tanto poco", "author": "Marco Lodoli", "publisher": "Einaudi", "year": "2024", "genre": "Romanzo"},
    "E tu, a Torre Maura, ti ricordi il tuo primo giorno di scuola?", "M. Lodoli, Tanto poco (Einaudi, 2024), pp. 3-4")

EP["38"]["shots"] = [
    ("ts4_nomentana", None, dict(cx=0.5, cy=0.5, z0=1.0, z1=1.12, tag="Villa Torlonia")),
    ("ts4_casina", ("Berecche",), dict(cx=0.5, cy=0.5, z0=1.1, z1=1.0, tag="Villa Torlonia")),
    ("g_stelle", ("sera,",), dict(cx=0.5, cy=0.4, z0=1.0, z1=1.12, tag="")),
    ("ts4_pino", ("Europa",), dict(cx=0.5, cy=0.4, z0=1.0, z1=1.1, tag="Villa Torlonia")),
    ("ts4_achenbach", ("moglie",), dict(cx=0.5, cy=0.5, z0=1.12, z1=1.0, tag="Villa Torlonia")),
    ("ts4_pino2", ("Che", 1), dict(cx=0.5, cy=0.35, z0=1.0, z1=1.1, tag="Villa Torlonia")),
    ("g_stelle", ("Questa",), dict(cx=0.5, cy=0.25, z0=1.6, z1=1.75, tag="")),
]
EP["38"]["fx"] = [{"type": "big", "from": ("1914.",), "lead": -0.15, "to": ("1914.",), "hold": 0.9, "text": "1914", "size": 220,
                   "color": (255, 236, 214)}]
EP["38"]["sub"] = "Nel municipio del Trieste, davanti a Villa Torlonia"

_ep("51", "scritto-qui-cinecitta-4-il-bar-di-cinecitta-i-divi", "Cinecittà", "cc4c", "Vindemiatrix",
    "Un caffè con i divi?", "A Cinecittà, al bar degli studi", "Un romanzo di oggi", "Veltroni.", "Dietro",
    ["Cinecittà.", "Dietro il bancone|del bar degli studi", "c'è sempre Giovanni.", "Un giorno conosce un ragazzo",
     "che cerca lavoro|come comparsa:", "si chiama|Marcello Mastroianni.", "Diventano amici.", "A un tavolino,|in mezzo al frastuono,",
     "Federico Fellini scrive,", "con la macchina da scrivere|sulle ginocchia.", "E un giorno,|durante le riprese|di Vacanze romane,",
     "al bar arrivano in Vespa", "Gregory Peck|e Audrey Hepburn.", "Hollywood sul Tevere,|a un passo dal bancone.",
     "Questa storia|è in un libro:", "Il bar di Cinecittà,", "di Walter Veltroni.", "E tu, a Cinecittà,", "quale divo|hai incontrato?"],
    {"title": "Il bar di Cinecittà", "author": "Walter Veltroni", "publisher": "HarperCollins", "year": "2026", "genre": "Romanzo"},
    "E tu, a Cinecittà, quale divo hai incontrato?", "W. Veltroni, Il bar di Cinecittà (HarperCollins, 2026)")

_ep("52", "scritto-qui-ostia-3-arrivederci-roma", "Infernetto", "os3c", "Umbriel",
    "Un aperitivo dall'ex?", "All'Infernetto, nel municipio di Ostia", "Un noir di oggi", "Mazzarella.", "Flaminia",
    ["Infernetto,|una sera di pioggia.", "Flaminia guida nel traffico", "verso la casa|dove viveva con il suo ex,|Claudio.",
     "Si sono rimessi a parlare,", "e stasera|si rivedono.", "Lui ha pensato all'aperitivo.", "Lei storce il naso:",
     "quel vino|è roba da poco.", "Ma la bottiglia|è già aperta.", "Poche ore dopo,", "Flaminia|viene trovata in fin di vita,",
     "proprio in quella casa.", "E Claudio|è sparito.", "Che cosa è successo,|quella sera?",
     "Questa storia|è in un libro:", "Arrivederci, Roma,", "di Monica Mazzarella.", "E tu, all'Infernetto,",
     "con chi berresti|un aperitivo?"],
    {"title": "Arrivederci, Roma", "author": "Monica Mazzarella", "publisher": "IoScrittore", "year": "2025", "genre": "Noir"},
    "E tu, all'Infernetto, con chi berresti un aperitivo?", "M. Mazzarella, Arrivederci, Roma (IoScrittore, 2025)")

EP["42"]["tscale"] = 0.97
EP["42"]["shots"] = [
    ("ce3_1932", None, dict(cx=0.5, cy=0.5, z0=1.0, z1=1.12, tag="Aeroporto di Centocelle")),
    ("ce3_guidoni", ("Ida",), dict(cx=0.5, cy=0.5, z0=1.1, z1=1.0, tag="Centocelle")),
    ("ce3_pista", ("Il",), dict(cx=0.5, cy=0.5, z0=1.0, z1=1.12, tag="Centocelle")),
    ("ce3_sanlorenzo", ("Nel",), dict(cx=0.5, cy=0.45, z0=1.0, z1=1.1, tag="Roma, 1943, dopo le bombe")),
    ("g_auto", ("Poi",), dict(cx=0.5, cy=0.5, z0=1.0, z1=1.12, tag="")),
    ("ce3_parco", ("Comincia",), dict(cx=0.5, cy=0.5, z0=1.1, z1=1.0, tag="Centocelle")),
    ("g_staffetta", ("Ida", 1), dict(cx=0.5, cy=0.55, z0=1.0, z1=1.12, tag="")),
    ("g_staffetta", ("Fin",), dict(cx=0.62, cy=0.42, z0=1.7, z1=1.85, tag="")),
    ("ce3_guidoni", ("Questa",), dict(cx=0.3, cy=0.55, z0=1.5, z1=1.4, tag="Centocelle")),
]
EP["43"]["shots"] = [
    ("ce4_torre", None, dict(cx=0.5, cy=0.45, z0=1.0, z1=1.12, tag="Torre di Centocelle")),
    ("g_tenuta", ("Il",), dict(cx=0.4, cy=0.45, z0=1.0, z1=1.12, tag="")),
    ("g_tenda", ("Alle",), dict(cx=0.5, cy=0.5, z0=1.0, z1=1.1, tag="")),
    ("g_tenuta", ("guardiano,",), dict(cx=0.5, cy=0.8, z0=1.6, z1=1.45, tag="")),
    ("g_carrozzone", ("Poi",), dict(cx=0.5, cy=0.5, z0=1.0, z1=1.1, tag="")),
    ("g_carrozzone", ("Sta",), dict(cx=0.55, cy=0.8, z0=1.6, z1=1.75, tag="")),
    ("ce4_torre", ("Questa",), dict(cx=0.35, cy=0.35, z0=1.5, z1=1.4, tag="Torre di Centocelle")),
]

EP["44"]["shots"] = [
    ("os2_lido", None, dict(cx=0.5, cy=0.5, z0=1.0, z1=1.12, tag="Ostia, stazione Lido Centro")),
    ("g_gradini", ("Anna",), dict(cx=0.5, cy=0.6, z0=1.0, z1=1.12, tag="")),
    ("os2_binari", ("Poi",), dict(cx=0.5, cy=0.5, z0=1.0, z1=1.12, tag="Ostia, stazione")),
    ("os2_papagni", ("Restano",), dict(cx=0.5, cy=0.5, z0=1.1, z1=1.0, tag="Ostia")),
    ("os2_sherman", ("Poi", 1), dict(cx=0.5, cy=0.5, z0=1.0, z1=1.1, tag="Anzio, 1944")),
    ("os2_attacco", ("Che",), dict(cx=0.5, cy=0.5, z0=1.12, z1=1.0, tag="Anzio, 22 gennaio 1944")),
    ("os2_crep", ("Questa",), dict(cx=0.5, cy=0.5, z0=1.0, z1=1.1, tag="Ostia, lungomare")),
]

EP["34"]["shots"] = [
    ("pv3_panorama", None, dict(cx=0.5, cy=0.5, z0=1.0, z1=1.12, tag="Roma vista da Monte Mario")),
    ("pv3_lambretta", ("Leo",), dict(cx=0.5, cy=0.5, z0=1.0, z1=1.12, tag="")),
    ("g_specchietto", ("Nello",), dict(cx=0.5, cy=0.45, z0=1.0, z1=1.15, tag="")),
    ("pv3_flaminio", ("guida",), dict(cx=0.5, cy=0.5, z0=1.1, z1=1.0, tag="Roma vista da Monte Mario")),
    ("g_specchietto", ("Accelera.",), dict(cx=0.5, cy=0.43, z0=1.8, z1=2.1, tag="")),
    ("pv3_panorama", ("Fin",), dict(cx=0.3, cy=0.6, z0=1.6, z1=1.5, tag="Roma vista da Monte Mario")),
    ("pv3_vendita", ("Questa",), dict(cx=0.5, cy=0.5, z0=1.0, z1=1.1, tag="")),
]
EP["34"]["fx"] = [{"type": "big", "from": ("Tatuatore,",), "lead": -0.1, "to": ("assassino.",), "hold": 0.6, "text": "il Tatuatore",
                   "size": 150, "color": (255, 226, 214)}]
EP["35"]["shots"] = [
    ("pv4_murales", None, dict(cx=0.5, cy=0.5, z0=1.0, z1=1.12, tag="Primavalle, via Borromeo")),
    ("pv4_piazza", ("Arriva",), dict(cx=0.5, cy=0.5, z0=1.1, z1=1.0, tag="Primavalle")),
    ("pv4_via", ("Roma",), dict(cx=0.5, cy=0.5, z0=1.0, z1=1.12, tag="Primavalle")),
    ("pv4_portone", ("lettore",), dict(cx=0.5, cy=0.5, z0=1.0, z1=1.1, tag="Primavalle")),
    ("pv4_murales", ("Per",), dict(cx=0.75, cy=0.45, z0=1.6, z1=1.5, tag="Primavalle, via Borromeo")),
    ("pv4_piazza", ("Con",), dict(cx=0.35, cy=0.5, z0=1.5, z1=1.6, tag="Primavalle")),
    ("pv4_via", ("Questa",), dict(cx=0.6, cy=0.45, z0=1.5, z1=1.4, tag="Primavalle")),
]
EP["35"]["fx"] = [{"type": "big", "from": ("Con",), "lead": -0.1, "to": ("poesia.",), "hold": 0.8, "text": "Con la poesia.",
                   "size": 150, "color": (255, 236, 214)}]

EP["39"]["shots"] = [
    ("ts3_lago", None, dict(cx=0.5, cy=0.5, z0=1.0, z1=1.12, tag="Villa Borghese")),
    ("g_mattina", ("Si",), dict(cx=0.5, cy=0.5, z0=1.0, z1=1.1, tag="")),
    ("g_orchidea", ("Poi",), dict(cx=0.5, cy=0.5, z0=1.0, z1=1.12, tag="")),
    ("g_orchidea", ("volevo",), dict(cx=0.68, cy=0.62, z0=1.8, z1=1.95, tag="")),
    ("g_topo", ("Per",), dict(cx=0.6, cy=0.65, z0=1.2, z1=1.35, tag="")),
    ("ts3_tempio", ("suo",), dict(cx=0.5, cy=0.5, z0=1.0, z1=1.1, tag="Villa Borghese")),
    ("ts3_autunno", ("Che", 1), dict(cx=0.5, cy=0.5, z0=1.1, z1=1.0, tag="Villa Borghese")),
    ("ts3_tempio2", ("Questa",), dict(cx=0.5, cy=0.5, z0=1.0, z1=1.1, tag="Villa Borghese")),
]
EP["39"]["fx"] = [{"type": "note", "from": ("biglietto:",), "lead": -0.1, "to": ("fatta.",), "hold": 0.9, "size": 84, "cy": 1000,
                   "lines": [("Volevo sapessi", ("volevo",), ("sapessi",)), ("che ce l'ho fatta.", ("che",), ("fatta.",))]}]

EP["36"]["shots"] = [
    ("g_seggiolone", None, dict(cx=0.5, cy=0.5, z0=1.0, z1=1.12, tag="")),
    ("ms3_giradischi", ("Sua",), dict(cx=0.5, cy=0.5, z0=1.0, z1=1.12, tag="")),
    ("g_seggiolone", ("spalanca",), dict(cx=0.36, cy=0.55, z0=1.8, z1=2.0, tag="")),
    ("g_vicine", ("Tre",), dict(cx=0.5, cy=0.55, z0=1.0, z1=1.1, tag="")),
    ("g_vicine", ("belle",), dict(cx=0.5, cy=0.45, z0=1.5, z1=1.65, tag="")),
    ("ms3_aniene", ("Chi",), dict(cx=0.5, cy=0.5, z0=1.0, z1=1.1, tag="Montesacro")),
]
EP["36"]["fx"] = [{"type": "big", "from": ("Cavalcata",), "lead": -0.1, "to": ("Valchirie.",), "hold": 0.9, "text": "Wagner!",
                   "size": 180, "color": (255, 236, 214)}]

EP["45"]["shots"] = [
    ("tr2_aereo", None, dict(cx=0.5, cy=0.5, z0=1.0, z1=1.12, tag="EUR")),
    ("tr2_parco", ("Flaminia",), dict(cx=0.5, cy=0.5, z0=1.1, z1=1.0, tag="EUR, parco del laghetto")),
    ("tr2_piscina", ("La",), dict(cx=0.5, cy=0.5, z0=1.0, z1=1.12, tag="EUR")),
    ("tr2_parco", ("Melina", 1), dict(cx=0.3, cy=0.55, z0=1.6, z1=1.5, tag="EUR")),
    ("g_anello", ("Quel",), dict(cx=0.5, cy=0.5, z0=1.0, z1=1.12, tag="")),
    ("g_anello", ("Dentro",), dict(cx=0.5, cy=0.55, z0=1.7, z1=1.9, tag="")),
    ("tr2_aereo", ("Flaminia", 1), dict(cx=0.4, cy=0.5, z0=1.6, z1=1.5, tag="EUR")),
    ("tr2_piscina", ("Questa",), dict(cx=0.6, cy=0.5, z0=1.5, z1=1.4, tag="EUR")),
]
EP["45"]["fx"] = [{"type": "big", "from": ("Alma.",), "lead": -0.15, "to": ("Alma.",), "hold": 1.0, "text": "Alma", "size": 220,
                   "color": (210, 255, 226)}]
EP["47"]["shots"] = [
    ("mv_circonv2", None, dict(cx=0.5, cy=0.5, z0=1.0, z1=1.12, tag="Monteverde Nuovo")),
    ("mv_pontebianco", ("Tommaso",), dict(cx=0.5, cy=0.5, z0=1.1, z1=1.0, tag="Monteverde Nuovo")),
    ("mv_circonv", ("dicono",), dict(cx=0.5, cy=0.5, z0=1.0, z1=1.12, tag="Monteverde Nuovo")),
    ("g_colonnato", ("Davanti,",), dict(cx=0.5, cy=0.5, z0=1.0, z1=1.12, tag="")),
    ("mv4_cucina", ("Corridoi,",), dict(cx=0.5, cy=0.5, z0=1.0, z1=1.1, tag="Forlanini")),
    ("mv4_camera", ("Poi",), dict(cx=0.5, cy=0.5, z0=1.0, z1=1.12, tag="Forlanini")),
    ("g_colonnato", ("sbagliando",), dict(cx=0.3, cy=0.7, z0=1.6, z1=1.75, tag="")),
    ("mv_pontebianco", ("Questa",), dict(cx=0.4, cy=0.5, z0=1.5, z1=1.4, tag="Monteverde Nuovo")),
]

EP["48"]["tscale"] = 0.98

EP["37"]["shots"] = [
    ("ms4_strada", None, dict(cx=0.5, cy=0.5, z0=1.0, z1=1.12, tag="Ponte Nomentano")),
    ("ms4_wright", ("signor",), dict(cx=0.5, cy=0.5, z0=1.1, z1=1.0, tag="Ponte Nomentano, dipinto")),
    ("ms4_fiume", ("sogna",), dict(cx=0.5, cy=0.5, z0=1.0, z1=1.12, tag="Ponte Nomentano")),
    ("g_carretto", ("Davanti",), dict(cx=0.5, cy=0.6, z0=1.0, z1=1.1, tag="")),
    ("g_carretto", ("frustata",), dict(cx=0.27, cy=0.65, z0=1.6, z1=1.8, tag="")),
    ("g_carretto", ("Dietro",), dict(cx=0.6, cy=0.62, z0=1.7, z1=1.5, tag="")),
    ("g_carretto", ("ride",), dict(cx=0.45, cy=0.62, z0=1.3, z1=1.12, tag="")),
    ("ms4_torre", ("vola",), dict(cx=0.5, cy=0.5, z0=1.0, z1=1.12, tag="Ponte Nomentano")),
    ("ms4_aniene", ("Questa",), dict(cx=0.5, cy=0.5, z0=1.1, z1=1.0, tag="L'Aniene a Ponte Nomentano")),
]
EP["40"]["shots"] = [
    ("pr4_cola1900", None, dict(cx=0.5, cy=0.5, z0=1.0, z1=1.12, tag="Via Cola di Rienzo, cartolina")),
    ("pr4_carro", ("Arriva",), dict(cx=0.45, cy=0.55, z0=1.0, z1=1.12, tag="")),
    ("pr4_rione", ("ferma",), dict(cx=0.5, cy=0.5, z0=1.1, z1=1.0, tag="Prati")),
    ("g_tuba", ("Scalabrino",), dict(cx=0.5, cy=0.45, z0=1.0, z1=1.12, tag="")),
    ("pr4_hotel", ("drogheria",), dict(cx=0.5, cy=0.7, z0=1.1, z1=1.0, tag="Prati")),
    ("pr4_carro2", ("Scalabrino", 1), dict(cx=0.5, cy=0.55, z0=1.0, z1=1.12, tag="")),
    ("g_tuba", ("Somaro",), dict(cx=0.5, cy=0.38, z0=1.6, z1=1.8, tag="")),
    ("pr4_gioacchino", ("prima",), dict(cx=0.5, cy=0.5, z0=1.0, z1=1.12, tag="Prati, chiesa di San Gioacchino")),
    ("g_tuba", ("litigato",), dict(cx=0.5, cy=0.45, z0=1.25, z1=1.05, tag="")),
    ("pr4_prospetto", ("Questa",), dict(cx=0.5, cy=0.45, z0=1.1, z1=1.0, tag="Cola di Rienzo, progetto 1930")),
]
EP["41"]["shots"] = [
    ("mv_vecchio", None, dict(cx=0.5, cy=0.5, z0=1.15, z1=1.0, tag="Monteverde Vecchio")),
    ("mv3_teatro", ("Grazia",), dict(cx=0.5, cy=0.45, z0=1.0, z1=1.12, tag="")),
    ("mv3_sipario", ("Vuole",), dict(cx=0.5, cy=0.5, z0=1.1, z1=1.0, tag="")),
    ("g_valigia", ("Londra",), dict(cx=0.5, cy=0.5, z0=1.0, z1=1.12, tag="")),
    ("g_teatrosera", ("sera",), dict(cx=0.5, cy=0.55, z0=1.0, z1=1.1, tag="")),
    ("g_teatrosera", ("Lavora",), dict(cx=0.5, cy=0.62, z0=1.5, z1=1.65, tag="")),
    ("mv3_teatro", ("Questa",), dict(cx=0.5, cy=0.4, z0=1.5, z1=1.35, tag="")),
]
EP["49"]["shots"] = [
    ("cs3_ponte", None, dict(cx=0.5, cy=0.5, z0=1.0, z1=1.12, tag="Ponte Milvio")),
    ("cs3_arco", ("Adriano",), dict(cx=0.5, cy=0.5, z0=1.1, z1=1.0, tag="Ponte Milvio")),
    ("cs3_neve", ("esiste",), dict(cx=0.55, cy=0.5, z0=1.0, z1=1.12, tag="Ponte Milvio")),
    ("g_ombra", ("Così",), dict(cx=0.45, cy=0.45, z0=1.0, z1=1.1, tag="")),
    ("g_ombra", ("carro",), dict(cx=0.7, cy=0.7, z0=1.5, z1=1.7, tag="")),
    ("g_ombracane", ("cagnolino",), dict(cx=0.62, cy=0.72, z0=1.4, z1=1.6, tag="")),
    ("g_ombracane", ("Chi",), dict(cx=0.5, cy=0.5, z0=1.0, z1=1.1, tag="")),
    ("cs3_ponte", ("Questa",), dict(cx=0.6, cy=0.5, z0=1.5, z1=1.35, tag="Ponte Milvio")),
]
EP["49"]["sub"] = "Sulla Flaminia, a Ponte Milvio, dove comincia la Cassia"
EP["51"]["shots"] = [
    ("cc4_viale", None, dict(cx=0.45, cy=0.5, z0=1.0, z1=1.12, tag="Cinecittà, gli studi")),
    ("cc4_studi", ("Dietro",), dict(cx=0.5, cy=0.5, z0=1.1, z1=1.0, tag="Cinecittà, gli studi")),
    ("cc4_pini", ("ragazzo",), dict(cx=0.45, cy=0.5, z0=1.0, z1=1.12, tag="Cinecittà, gli studi")),
    ("g_macchina", ("tavolino",), dict(cx=0.5, cy=0.45, z0=1.0, z1=1.12, tag="")),
    ("cc4_teatro", ("riprese",), dict(cx=0.5, cy=0.5, z0=1.1, z1=1.0, tag="Cinecittà, gli studi")),
    ("g_vespa", ("Vespa",), dict(cx=0.5, cy=0.5, z0=1.0, z1=1.12, tag="")),
    ("g_vespa", ("Hollywood",), dict(cx=0.55, cy=0.52, z0=1.6, z1=1.45, tag="")),
    ("cc4_viale", ("Questa",), dict(cx=0.6, cy=0.5, z0=1.5, z1=1.35, tag="Cinecittà, gli studi")),
]
EP["52"]["shots"] = [
    ("os3_infernetto", None, dict(cx=0.5, cy=0.5, z0=1.0, z1=1.12, tag="Infernetto")),
    ("g_parabrezza", ("guida",), dict(cx=0.5, cy=0.4, z0=1.0, z1=1.12, tag="")),
    ("os3_chiesa", ("rimessi",), dict(cx=0.45, cy=0.5, z0=1.1, z1=1.0, tag="")),
    ("g_vino", ("pensato",), dict(cx=0.5, cy=0.5, z0=1.0, z1=1.1, tag="")),
    ("g_vino", ("bottiglia",), dict(cx=0.5, cy=0.45, z0=1.6, z1=1.75, tag="")),
    ("g_parabrezza", ("Poche",), dict(cx=0.6, cy=0.45, z0=1.5, z1=1.35, tag="")),
    ("g_vino", ("sparito",), dict(cx=0.5, cy=0.55, z0=1.25, z1=1.05, tag="")),
    ("os3_infernetto", ("Questa",), dict(cx=0.55, cy=0.5, z0=1.5, z1=1.35, tag="Infernetto")),
]
EP["37"]["sub"] = "A Montesacro, sulla Nomentana, fino a Ponte Nomentano"
EP["40"]["tscale"] = 0.975
EP["50"]["shots"] = [
    ("g_scuola", None, dict(cx=0.5, cy=0.5, z0=1.0, z1=1.1, tag="")),
    ("g_scuola", ("bidella",), dict(cx=0.5, cy=0.6, z0=1.3, z1=1.45, tag="")),
    ("g_scuola", ("fradicio",), dict(cx=0.61, cy=0.6, z0=2.0, z1=2.2, tag="")),
    ("g_occhiali", ("asciuga",), dict(cx=0.5, cy=0.5, z0=1.0, z1=1.15, tag="")),
    ("g_scuola", ("chiamo",), dict(cx=0.6, cy=0.58, z0=2.2, z1=1.8, tag="")),
    ("g_occhiali", ("Da",), dict(cx=0.5, cy=0.48, z0=1.6, z1=1.4, tag="")),
    ("g_scuola", ("Questa",), dict(cx=0.5, cy=0.5, z0=1.15, z1=1.0, tag="")),
]
EP["46"]["shots"] = [
    ("g_baracca", None, dict(cx=0.5, cy=0.5, z0=1.0, z1=1.12, tag="")),
    ("g_baracca", ("vive",), dict(cx=0.5, cy=0.55, z0=1.35, z1=1.5, tag="")),
    ("g_palazzine", ("Tiburtina",), dict(cx=0.5, cy=0.5, z0=1.0, z1=1.1, tag="")),
    ("g_palazzine", ("Alice",), dict(cx=0.5, cy=0.4, z0=1.5, z1=1.7, tag="")),
    ("g_baracca", ("notizia",), dict(cx=0.5, cy=0.42, z0=1.6, z1=1.8, tag="")),
    ("g_baracca", ("secchio",), dict(cx=0.5, cy=0.5, z0=1.3, z1=1.05, tag="")),
    ("g_palazzine", ("Questa",), dict(cx=0.5, cy=0.5, z0=1.15, z1=1.0, tag="")),
]
EP["48"]["shots"] = [
    ("mc3_ponte", None, dict(cx=0.5, cy=0.5, z0=1.0, z1=1.12, tag="Ponte Marconi")),
    ("mc3_testata", ("siciliano",), dict(cx=0.5, cy=0.5, z0=1.1, z1=1.0, tag="Ponte Marconi")),
    ("mc3_inventori", ("diventare",), dict(cx=0.5, cy=0.5, z0=1.0, z1=1.12, tag="Quartiere Portuense")),
    ("mc3_pietrapapa", ("scoprire",), dict(cx=0.5, cy=0.5, z0=1.12, z1=1.0, tag="Pietra Papa")),
    ("g_bartv", ("frequentare",), dict(cx=0.5, cy=0.5, z0=1.0, z1=1.1, tag="")),
    ("g_bartv", ("Jazeera",), dict(cx=0.5, cy=0.4, z0=1.6, z1=1.8, tag="")),
    ("g_parrucchiera", ("Safia",), dict(cx=0.5, cy=0.45, z0=1.0, z1=1.12, tag="")),
    ("g_parrucchiera", ("nascosto",), dict(cx=0.45, cy=0.68, z0=1.6, z1=1.45, tag="")),
    ("mc3_ponte", ("Questa",), dict(cx=0.55, cy=0.5, z0=1.45, z1=1.3, tag="Ponte Marconi")),
]
for _k in ("29", "37", "40"):          # the card shows the edition, not the year of the novella (that is in the credits)
    EP[_k]["book"] = dict(EP[_k]["book"], publisher="Mondadori", year="1953")
