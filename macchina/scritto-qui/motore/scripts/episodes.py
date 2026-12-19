"""Per-episode data for SCRITTO QUI (racconto). Everything else lives in render.py (the template)."""

EP = {
    "1": {
        "slug": "scritto-qui-garbatella-1-una-vita-violenta",
        "place": "Garbatella",
        "voice": "g1", "voice_src": "g1", "tscale": 1.0, "vgain": 1.5, "mgain": 0.16, "music": "racconto",
        "hook": "Il primo appuntamento?",
        "sub": "Alla Garbatella, al capolinea del tram",
        "small": "Una storia degli anni Cinquanta",
        "rev_back": 3, "close_after": "Pasolini.",
        "story_first": "Al",
        "chunks": [
            "Garbatella,", "anni Cinquanta.",
            "Al capolinea|del tram,", "accanto al cinema|dei preti,", "un ragazzo|aspetta.",
            "Si chiama|Tommaso,", "e aspetta|Irene.",
            "L'ha conosciuta qui,|davanti a un portone:",
            "lei chiacchierava in piedi|con un'amica,", "lui stava appoggiato|a un muretto.",
            "Quel pomeriggio|la porta al cinema.",
            "Quando escono|è già buio,", "e il bar|della piazzetta", "è tutto acceso|dai neon.",
            "Comincia così", "una storia|d'amore.",
            "È in un libro:", "Una vita violenta,", "di Pier Paolo|Pasolini.",
            "E tu,|alla Garbatella,", "dove davi|appuntamento?",
        ],
        "shots": [
            ("cro1", None, dict(cx=0.47, cy=0.5, z0=1.0, z1=1.1, dx=0.05)),
            ("nasone", ("L'ha",), dict(cx=0.5, cy=0.40, z0=1.0, z1=1.12, dy=0.04)),
            ("logg", ("Quel",), dict(cx=0.45, cy=0.5, z0=1.08, z1=1.0, dy=-0.05)),
            ("carlotta", ("Quando",), dict(cx=0.55, cy=0.45, z0=1.0, z1=1.1, grade="dusk")),
        ],
        "fx": [
            {"type": "tram", "from": ("capolinea",), "lead": -0.5, "to": ("aspetta.", 0), "hold": 0.5},
            {"type": "note", "from": ("Si",), "to": ("Irene.",), "hold": 0.2,
             "lines": [("Tommaso", ("Tommaso,",), ("Tommaso,",)), ("aspetta Irene", ("aspetta", 1), ("Irene.",))]},
            {"type": "print", "from": ("L'ha",), "lead": -0.35, "until": ("Quel",), "key": "nasone",
             "caption": "Garbatella", "cx": 0.5, "cy": 0.42},
            {"type": "ticket", "from": ("Quel",), "lead": 0.2, "until": ("Quando",), "title": "CINEMA",
             "line": "INGRESSO · POSTO UNICO", "place": "Garbatella", "num": "0427", "corner": "PLATEA"},
            {"type": "neon", "from": ("acceso",), "lead": -0.05},
            {"type": "big", "from": ("una",), "lead": -0.1, "to": ("d'amore.",), "hold": 0.45, "text": "una storia d'amore"},
        ],
        "book": {"title": "Una vita violenta", "author": "Pier Paolo Pasolini", "publisher": "Garzanti",
                 "year": "1959", "genre": "Romanzo"},
        "question": "E tu, alla Garbatella, dove davi appuntamento?",
        "credits": [
            "Raccontato con parole nostre da: P. P. Pasolini, Una vita violenta (Garzanti, 1959)",
            "Foto: Dieterdreist, indeciso42, Croberto68 · CC BY-SA · Wikimedia Commons",
            "Voce sintetica (IA) · musica ElevenLabs",
        ],
    },
    "2": {
        "slug": "scritto-qui-garbatella-2-ras-tafari",
        "place": "Garbatella",
        "voice": "g2", "voice_src": "g2", "tscale": 1.0, "vgain": 1.35, "mgain": 0.16, "music": "racconto",
        "hook": "Un testimone senza memoria?",
        "sub": "Un delitto tra la Chiesoletta e la Villetta",
        "small": "Un giallo di quartiere",
        "rev_back": 5, "close_after": "Mongai.",
        "story_first": "Qui",
        "chunks": [
            "Garbatella,", "tra la Chiesoletta", "e la Villetta.",
            "Qui vive|Ras Tafari.",
            "È etiope,", "dorme per strada,", "e del suo passato", "non ricorda|più niente.",
            "Un giorno vede", "quello che non|doveva vedere:", "un omicidio.",
            "E comincia|a cercare", "l'assassino.",
            "Mentre lo cerca,", "un pezzo|alla volta,", "ritrova i ricordi.", "E la dignità.",
            "Questa storia|è in un libro:", "La memoria di|Ras Tafari Diredawa,", "di Massimo Mongai.",
            "E per te,", "qual è l'angolo|più misterioso", "della Garbatella?",
        ],
        "shots": [
            ("iso1", None, dict(cx=0.52, cy=0.5, z0=1.0, z1=1.1, dx=0.05)),
            ("lotto57", ("dorme",), dict(cx=0.5, cy=0.42, z0=1.16, z1=1.08, dx=-0.05)),
            ("chies2", ("giorno",), dict(cx=0.52, cy=0.30, z0=1.5, z1=1.62)),
            ("chies1", ("Mentre",), dict(cx=0.30, cy=0.5, z0=1.0, z1=1.08, dx=-0.02)),
        ],
        "fx": [
            {"type": "file", "from": ("Qui",), "lead": -0.1, "to": ("niente.",), "hold": 0.7, "title": "TESTIMONE",
             "rows": [("NOME", "Ras Tafari", ("Ras",)), ("ORIGINE", "Etiopia", ("etiope,",)),
                      ("DIMORA", "la strada", ("dorme",)), ("MEMORIA", "perduta", ("ricorda",))]},
            {"type": "fog", "from": ("passato",), "full": ("niente.",), "clear": ("Un",)},
            {"type": "big", "from": ("un", 1), "lead": -0.1, "to": ("omicidio.",), "hold": 0.35, "text": "un omicidio.",
             "color": (255, 236, 230), "line": (196, 52, 40), "flash": ("omicidio.",)},
            {"type": "lens", "from": ("comincia",), "to": ("l'assassino.",), "hold": 0.3,
             "path": [(300, 700), (760, 880), (400, 1250), (700, 1400)]},
            {"type": "tiles", "from": ("Mentre",), "lead": -0.3, "start": ("un", 2), "end": ("ricordi.",)},
            {"type": "big", "from": ("dignità.",), "lead": -0.55, "to": ("dignità.",), "hold": 0.7, "text": "E la dignità."},
        ],
        "book": {"title": "La memoria di Ras Tafari Diredawa", "author": "Massimo Mongai",
                 "publisher": "Robin Edizioni", "year": "2006", "genre": "Giallo"},
        "question": "Qual è l'angolo più misterioso della Garbatella?",
        "credits": [
            "Raccontato con parole nostre da: M. Mongai, La memoria di Ras Tafari Diredawa (2006)",
            "Foto: Croberto68, Lalupa · CC BY-SA 3.0 · Wikimedia Commons",
            "Voce sintetica (IA) · musica ElevenLabs",
        ],
    },
    "3": {
        "slug": "scritto-qui-centocelle-1-teorema-incompletezza",
        "place": "Centocelle",
        "voice": "g3", "voice_src": "g3", "tscale": 1.0, "vgain": 1.5, "mgain": 0.16, "music": "racconto",
        "hook": "Chi era mio padre?",
        "sub": "Un bar di Centocelle e un mistero",
        "small": "Un romanzo di oggi",
        "rev_back": 5, "close_after": "Callieri.",
        "story_first": "Un",
        "chunks": [
            "Centocelle.", "Un bar|come tanti.", "Dietro al bancone", "c'è un ex operaio|della Fiat:", "ironico,",
            "tifoso|della Roma.", "Un giorno,", "durante|una rapina,", "lo uccidono.", "I figli sono due,",
            "e non si parlano|da anni.", "Poi il più giovane", "trova una dedica|misteriosa,", "sul retro|di una cornice:",
            "un nome di donna,", "e un anno.", "Chi era, davvero,", "loro padre?", "Per scoprirlo,", "i due fratelli",
            "devono tornare|a parlarsi.", "Questa storia|è in un libro:", "Teorema|dell'incompletezza,",
            "di Valerio Callieri.", "E tu, in quale bar", "di Centocelle|sei di casa?",
        ],
        "shots": [
            ("cc_mirti", None, dict(cx=0.5, cy=0.5, z0=1.0, z1=1.12, dx=0.04)),
            ("cc_tram", ("Un", 2), dict(cx=0.5, cy=0.5, z0=1.1, z1=1.0, dx=-0.05)),
            ("cc_nasone", ("I", 0), dict(cx=0.5, cy=0.45, z0=1.0, z1=1.1, dy=0.04)),
            ("cc_sfelice", ("Poi",), dict(cx=0.5, cy=0.45, z0=1.0, z1=1.12)),
            ("cc_parco", ("Per",), dict(cx=0.5, cy=0.5, z0=1.0, z1=1.08, dx=0.04)),
        ],
        "fx": [
            {"type": "neon", "from": ("bar", 0), "lead": -0.05, "to": ("tanti.",), "hold": 0.5, "cy": 620},
            {"type": "file", "from": ("Dietro",), "lead": -0.1, "to": ("Roma.",), "hold": 0.7, "title": "IL BARISTA",
             "rows": [("PRIMA FACEVA", "l'operaio Fiat", ("operaio",)), ("CARATTERE", "ironico", ("ironico,",)),
                      ("TIFA", "Roma", ("tifoso",))]},
            {"type": "big", "from": ("lo", 0), "lead": -0.1, "to": ("uccidono.",), "hold": 0.45, "text": "lo uccidono.",
             "color": (255, 236, 230), "line": (196, 52, 40), "flash": ("uccidono.",)},
            {"type": "lens", "from": ("trova",), "to": ("cornice:",), "hold": 0.2,
             "path": [(320, 760), (760, 900), (520, 1300), (700, 1100)]},
            {"type": "note", "from": ("un", 3), "to": ("anno.",), "hold": 0.5,
             "lines": [("un nome di donna", ("un", 3), ("donna,",)), ("e un anno", ("e", 1), ("anno.",))]},
            {"type": "big", "from": ("Chi",), "lead": -0.1, "to": ("padre?",), "hold": 0.2, "text": "Chi era, davvero, loro padre?", "size": 128},
            {"type": "tiles", "from": ("Per",), "lead": -0.3, "start": ("i", 1), "end": ("parlarsi.",)},
        ],
        "book": {"title": "Teorema dell'incompletezza", "author": "Valerio Callieri", "publisher": "Feltrinelli",
                 "year": "2017", "genre": "Romanzo"},
        "question": "E tu, in quale bar di Centocelle sei di casa?",
        "credits": [
            "Raccontato con parole nostre da: V. Callieri, Teorema dell'incompletezza (Feltrinelli, 2017)",
            "Foto: Vermanio, E235JREMU, Dieterdreist, Croberto68, L. Falcioni · CC BY-SA · Wikimedia Commons",
            "Voce sintetica (IA) · musica ElevenLabs",
        ],
    },
    "4": {
        "slug": "scritto-qui-primavalle-1-pioggia-di-maggio",
        "place": "Monte Mario",
        "voice": "p1c", "voice_src": "p1c", "voice_name": "Vindemiatrix", "tscale": 1.0, "vgain": 1.5, "mgain": 0.16,
        "music": "racconto",
        "hook": "Un delitto all'osteria?",
        "sub": "A Monte Mario, sotto la pioggia di maggio",
        "small": "Un racconto degli anni Cinquanta",
        "rev_back": 5, "close_after": "Moravia.",
        "story_first": "Un'osteria",
        "chunks": [
            "Monte Mario.", "Un'osteria|in cima alla salita.", "Ci lavora|un giovane cameriere.", "Il padrone|e sua figlia",
            "si fanno|la guerra.", "Lei è bella,", "e decisa.", "Prima gli parla|di nozze.", "Poi glielo|dice chiaro:", "il padre|va eliminato.", "È maggio,",
            "e piove sempre.", "Lui prende", "un attizzatoio|di ferro.", "Ma fuori,", "nel fango,", "una scena|gli spegne la rabbia.", "E sale|sul primo tram,", "per non|tornare più.", "Questa storia|è in un libro:",
            "Racconti romani,", "di Alberto Moravia.", "E tu, a Monte Mario,", "hai un'osteria|del cuore?",
        ],
        "shots": [
            ("pv_caffi2", None, dict(cx=0.36, cy=0.55, z0=1.0, z1=1.1, dx=0.16, grade="warm")),
            ("pv_cupola", ("padrone",), dict(cx=0.42, cy=0.5, z0=1.08, z1=1.0, dx=-0.05)),
            ("pv_osserv", ("maggio,",), dict(cx=0.36, cy=0.55, z0=1.0, z1=1.14, grade="rain")),
            ("pv_caffi3", ("Ma",), dict(cx=0.3, cy=0.62, z0=1.12, z1=1.0, dx=0.1, grade="rain")),
            ("pv_vista", ("sale",), dict(cx=0.55, cy=0.5, z0=1.0, z1=1.1, dy=-0.03)),
        ],
        "fx": [
            {"type": "sign", "from": ("Un'osteria",), "lead": -0.15, "to": ("salita.",), "hold": 0.7,
             "top": "OSTERIA", "sub": "dei Cacciatori", "cy": 600},
            {"type": "rings", "from": ("nozze.",), "lead": -0.3, "to": ("nozze.",), "hold": 0.9, "cy": 650},
            {"type": "whisper", "from": ("il", 1), "lead": -0.35, "to": ("eliminato.",), "hold": 0.7,
             "words": [("il", ("il", 1)), ("padre", ("padre",)), ("va", ("va",)), ("eliminato.", ("eliminato.",))],
             "hot": ["eliminato."], "size": 120},
            {"type": "rain", "from": ("piove",), "lead": -0.7, "to": ("tram,",), "hold": 0.1, "flashes": [("ferro.",)]},
            {"type": "fog", "from": ("scena",), "lead": -0.3, "full": ("rabbia.",), "clear": ("sale",)},
            {"type": "ticket", "from": ("tram,",), "lead": -0.15, "until": ("Questa",), "title": "TRAM",
             "line": "CORSA SEMPLICE · ANDATA", "place": "Monte Mario - Roma", "num": "0519", "corner": "PER ROMA",
             "cx": 600, "cy": 1430},
        ],
        "book": {"title": "Racconti romani", "author": "Alberto Moravia", "publisher": "Bompiani", "year": "1954",
                 "genre": "Racconti"},
        "question": "E tu, a Monte Mario, hai un'osteria del cuore?",
        "credits": [
            "Raccontato con parole nostre da: A. Moravia, Pioggia di maggio, in Racconti romani (Bompiani, 1954)",
            "Foto: F. Bini (dipinto di I. Caffi, 1857), Lillo22, Lalupa, B. C. Tørrissen · CC BY-SA · Wikimedia Commons",
            "Voce sintetica (IA) · musica ElevenLabs",
        ],
    },
    "5": {
        "slug": "scritto-qui-primavalle-2-un-dritto",
        "place": "Primavalle",
        "voice": "p2c", "voice_src": "p2c", "voice_name": "Umbriel", "tscale": 1.0, "vgain": 1.5, "mgain": 0.16,
        "music": "racconto",
        "hook": "Il vicino più arrabbiato?",
        "sub": "A Primavalle, dietro un muro sottile",
        "small": "Un racconto degli anni Cinquanta",
        "rev_back": 5, "close_after": "Moravia.",
        "story_first": "Un",
        "chunks": [
            "Primavalle.", "Un casamento,", "un pianerottolo,", "due porte.", "Di qua il narratore,", "imbianchino.",
            "Di là il collega|Lionello,", "sempre con|la luna storta.", "Ogni sera rientra,", "sbatte la porta,",
            "se la prende|con le cose.", "Muri sottili:", "si sente tutto.", "La moglie,", "Agnese,",
            "è la calma|in persona.", "Poi c'è un furto.", "La polizia|interroga Lionello.", "Lui risponde|strafottente,",
            "come niente fosse.", "Ma chi è,", "davvero,", "il dritto?", "Questa storia|è in un libro:",
            "Nuovi racconti romani,", "di Alberto Moravia.", "E tu, a Primavalle,", "quanto senti|i tuoi vicini?",
        ],
        "shots": [
            ("pv_borromeo", None, dict(cx=0.62, cy=0.42, z0=1.0, z1=1.18, dx=0.08, grade="old")),
            ("pv_palme", ("moglie,",), dict(cx=0.55, cy=0.45, z0=1.0, z1=1.08, grade="old")),
            ("pv_clemente", ("Poi",), dict(cx=0.5, cy=0.55, z0=1.0, z1=1.12, grade="old")),
            ("pv_casa", ("Ma",), dict(cx=0.45, cy=0.5, z0=1.1, z1=1.0, grade="old")),
        ],
        "fx": [
            {"type": "wall", "from": ("due",), "lead": -0.2, "to": ("tutto.",), "hold": 0.4,
             "left": "IL NARRATORE", "right": "LIONELLO", "tl": ("qua",), "tr": ("là",),
             "waves": [("sente",), ("tutto.",)]},
            {"type": "night", "from": ("Ogni",), "lead": -0.3, "to": ("tutto.",), "hold": 0.4},
            {"type": "bang", "hits": [
                {"at": ("porta",), "text": "SBAM!", "x": 750, "y": 740, "deg": -9, "size": 140},
                {"at": ("cose.",), "text": "CRASH!", "x": 735, "y": 1330, "deg": 7, "size": 120}]},
            {"type": "note", "from": ("Agnese,",), "lead": -0.2, "to": ("persona.",), "hold": 0.5, "size": 92,
             "lines": [("Agnese", ("Agnese,",), ("Agnese,",)), ("la calma in persona", ("la", 4), ("persona.",))]},
            {"type": "file", "from": ("Poi",), "lead": -0.1, "to": ("fosse.",), "hold": 0.5, "title": "VERBALE",
             "rows": [("FATTO", "un furto", ("furto.",)), ("INTERROGATO", "Lionello", ("Lionello.", 1)),
                      ("RISPONDE", "strafottente", ("strafottente,",))]},
            {"type": "big", "from": ("Ma",), "lead": -0.1, "to": ("dritto?",), "hold": 0.25,
             "text": "Ma chi è, davvero, il dritto?", "size": 130},
        ],
        "book": {"title": "Nuovi racconti romani", "author": "Alberto Moravia", "publisher": "Bompiani", "year": "1959",
                 "genre": "Racconti"},
        "question": "E tu, a Primavalle, quanto senti i tuoi vicini?",
        "credits": [
            "Raccontato con parole nostre da: A. Moravia, Un dritto, in Nuovi racconti romani (Bompiani, 1959)",
            "Foto: Jaspar74 (CC BY-SA 4.0 e pubblico dominio), Laci30 (CC BY 3.0) · Wikimedia Commons",
            "Voce sintetica (IA) · musica ElevenLabs",
        ],
    },
    "6": {
        "slug": "scritto-qui-pietralata-1-la-storia",
        "place": "Pietralata",
        "voice": "pt1c", "voice_src": "pt1c", "voice_name": "Vindemiatrix", "tscale": 1.0, "vgain": 1.5, "mgain": 0.16,
        "music": "racconto",
        "hook": "Il ragazzo senza nome?",
        "sub": "A Pietralata, nel 1943, tra gli sfollati",
        "small": "Un romanzo della guerra a Roma",
        "rev_back": 5, "close_after": "Morante.",
        "story_first": "Una",
        "chunks": [
            "Pietralata, 1943.", "Una bomba|ha distrutto la loro casa.", "Ida e il piccolo Useppe", "finiscono|in uno stanzone",
            "di sfollati.", "C'è una famiglia|così numerosa", "che la chiamano|«i Mille».", "E un vecchio comunista",
            "che Useppe chiama|Eppetondo.", "Ha una gatta,", "Rossella:", "doveva chiamarsi|Russia.", "Poi arriva|un ragazzo.",
            "Dice di chiamarsi|Carlo,", "studente di Bologna.", "Ma di notte|ha gli incubi.", "E non si chiama|Carlo.",
            "Questa storia|è in un libro:", "La Storia,", "di Elsa Morante.", "E tu, a Pietralata,",
            "chi ti ha raccontato|la guerra?",
        ],
        "shots": [
            ("pt_verano", None, dict(cx=0.5, cy=0.36, z0=1.14, z1=1.26, grade="old")),
            ("pt_smichele", ("finiscono",), dict(cx=0.5, cy=0.5, z0=1.12, z1=1.0, grade="old")),
            ("pt_smichele_ext", ("Poi",), dict(cx=0.5, cy=0.45, z0=1.0, z1=1.1, grade="old")),
            ("pt_vista", ("Ma",), dict(cx=0.5, cy=0.5, z0=1.08, z1=1.0, grade="old")),
        ],
        "fx": [
            {"type": "blast", "from": ("bomba",), "lead": -0.05, "to": ("casa.",), "hold": 0.4},
            {"type": "note", "from": ("C'è",), "lead": -0.2, "to": ("Poi",), "hold": 0.55, "size": 92, "cy": 1010,
             "lines": [("i Mille", ("i",), ("Mille",)), ("Eppetondo", ("Eppetondo.",), ("Eppetondo.",)),
                       ("Rossella", ("Rossella:",), ("Rossella:",)), ("Russia", ("Russia.",), ("Russia.",), ("Poi",))]},
            {"type": "file", "from": ("Dice",), "lead": -0.15, "to": ("Carlo", 1), "hold": 1.1, "title": "DOCUMENTI",
             "rows": [("NOME", "Carlo", ("Carlo,",)), ("STUDENTE A", "Bologna", ("Bologna.",)),
                      ("DI NOTTE", "incubi", ("incubi.",))]},
            {"type": "stamp", "from": ("Carlo", 1), "lead": 0.05, "to": ("Carlo", 1), "hold": 1.1, "text": "FALSO",
             "cy": 560, "deg": -13},
        ],
        "book": {"title": "La Storia", "author": "Elsa Morante", "publisher": "Einaudi", "year": "1974", "genre": "Romanzo"},
        "question": "E tu, a Pietralata, chi ti ha raccontato la guerra?",
        "credits": [
            "Raccontato con parole nostre da: E. Morante, La Storia (Einaudi, 1974)",
            "Foto: Mlccrlbis (CC0), Croberto68 (pubblico dominio), Marten253, M. Sirchi (CC BY-SA 3.0) · Wikimedia Commons",
            "Voce sintetica (IA) · musica ElevenLabs",
        ],
    },
    "7": {
        "slug": "scritto-qui-pietralata-2-dodici",
        "place": "Rebibbia",
        "voice": "pt2c", "voice_src": "pt2c", "voice_name": "Umbriel", "tscale": 1.0, "vgain": 1.5, "mgain": 0.16,
        "music": "racconto",
        "hook": "Gli zombie a Rebibbia?",
        "sub": "Dodici ore per scappare dal quartiere",
        "small": "Un fumetto di oggi",
        "rev_back": 5, "close_after": "Zerocalcare.",
        "story_first": "Il",
        "chunks": [
            "Rebibbia.", "Il quartiere|è invaso dagli zombie,", "e i sopravvissuti|sono pochi.", "Zerocalcare|e i suoi amici",
            "sono barricati in casa|da mesi.", "Ma un giorno|lo trovano a terra,", "ferito alla testa.", "È in coma.",
            "Che cos'è successo?", "Intanto sta per partire", "il pullman|della salvezza.", "Secco, Katja e Cinghiale",
            "devono trovare il modo|di scappare,", "e di salvare l'amico.", "In dodici ore.", "Questa storia|è in un fumetto:",
            "Dodici,", "di Zerocalcare.", "E tu, a Rebibbia,", "dove ti barricheresti?",
        ],
        "shots": [
            ("rb_sign", None, dict(cx=0.55, cy=0.5, z0=1.0, z1=1.15)),
            ("rb_carcere", ("Zerocalcare", 0), dict(cx=0.62, cy=0.5, z0=1.1, z1=1.0, grade="night")),
            ("rb_capolinea", ("Ma",), dict(cx=0.5, cy=0.5, z0=1.0, z1=1.1, dx=0.05)),
            ("rb_bus", ("Intanto",), dict(cx=0.45, cy=0.55, z0=1.16, z1=1.0, dx=0.06, grade="night")),
        ],
        "fx": [
            {"type": "planks", "from": ("barricati",), "lead": -0.05, "to": ("mesi.",), "hold": 0.4,
             "hits": [[("barricati",), 0.0, 650, -11], [("casa",), 0.05, 1430, 8]]},
            {"type": "big", "from": ("Che",), "lead": -0.1, "to": ("successo?",), "hold": 0.5, "text": "Che cos'è successo?",
             "size": 140, "color": (255, 236, 230), "line": (196, 52, 40), "flash": ("ferito",)},
            {"type": "countdown", "from": ("pullman",), "lead": -0.15, "to": ("ore.",), "hold": 1.0,
             "start": "12:00:00", "label": "PER SCAPPARE", "cy": 600, "speed": 41.0},
        ],
        "book": {"title": "Dodici", "author": "Zerocalcare", "publisher": "BAO Publishing", "year": "2013", "genre": "Fumetto"},
        "question": "E tu, a Rebibbia, dove ti barricheresti?",
        "credits": [
            "Raccontato con parole nostre da: Zerocalcare, Dodici (BAO Publishing, 2013)",
            "Foto: L. Biada (CC BY 2.0), Gramantieri, N. Gemini, Kaga tau (CC BY-SA 4.0) · Wikimedia Commons",
            "Voce sintetica (IA) · musica ElevenLabs",
        ],
    },
    "8": {
        "slug": "scritto-qui-trieste-1-che-la-festa-cominci",
        "place": "Villa Ada",
        "voice": "ts1c", "voice_src": "ts1c", "voice_name": "Vindemiatrix", "tscale": 1.0, "vgain": 1.5, "mgain": 0.16,
        "music": "racconto",
        "hook": "Un safari a Villa Ada?",
        "sub": "La festa più folle di Roma, nel parco del quartiere",
        "small": "Un romanzo di oggi",
        "rev_back": 5, "close_after": "Ammaniti.",
        "story_first": "Un",
        "chunks": [
            "Villa Ada.", "Un ricco palazzinaro|si è comprato il parco,", "e ci organizza", "la festa del secolo,", "con un safari.",
            "Tra gli invitati", "c'è uno scrittore|famoso,", "a caccia|di ispirazione.", "E una setta satanica|di provincia,",
            "che vuole sacrificare|una cantante.", "Ma sotto il parco,", "nelle catacombe,", "vivono da decenni|degli atleti sovietici,",
            "fuggiti dalle Olimpiadi|del Sessanta.", "E temono", "che l'Unione Sovietica|sia venuta a prenderli.",
            "Questa storia|è in un libro:", "Che la festa cominci,", "di Niccolò Ammaniti.", "E tu, a Villa Ada,",
            "che festa|organizzeresti?",
        ],
        "shots": [
            ("ts_tempio", None, dict(cx=0.42, cy=0.5, z0=1.0, z1=1.12, dx=0.05, grade="warm")),
            ("ts_pioppi", ("con",), dict(cx=0.5, cy=0.5, z0=1.1, z1=1.0)),
            ("ts_nebbia", ("Tra",), dict(cx=0.5, cy=0.45, z0=1.0, z1=1.1)),
            ("ts_lago", ("setta",), dict(cx=0.45, cy=0.5, z0=1.12, z1=1.0, grade="night")),
            ("ts_priscilla", ("Ma",), dict(cx=0.42, cy=0.5, z0=1.0, z1=1.1, dx=0.12)),
        ],
        "fx": [
            {"type": "invite", "from": ("festa", 0), "lead": -0.2, "to": ("secolo",), "hold": 0.5, "cy": 620},
            {"type": "binoculars", "from": ("safari",), "lead": -0.25, "to": ("safari",), "hold": 1.0},
            {"type": "file", "from": ("scrittore",), "lead": -0.3, "to": ("ispirazione.",), "hold": 0.6, "title": "TACCUINO",
             "rows": [("CAPITOLO 1", "...", ("caccia",)), ("IDEE", "nessuna", ("ispirazione.",))]},
            {"type": "big", "from": ("sacrificare",), "lead": -0.15, "to": ("cantante.",), "hold": 0.4,
             "text": "sacrificare una cantante.", "color": (255, 236, 230), "line": (196, 52, 40), "size": 140,
             "flash": ("cantante.",)},
            {"type": "torch", "from": ("Ma",), "lead": -0.2, "to": ("Sessanta.",), "hold": 0.2,
             "path": [[260, 1250], [700, 980], [480, 760], [800, 1160]]},
            {"type": "stamp", "from": ("Sovietica",), "lead": -0.1, "to": ("prenderli.",), "hold": 0.5, "text": "CCCP",
             "cy": 560, "size": 170, "deg": -12},
        ],
        "book": {"title": "Che la festa cominci", "author": "Niccolò Ammaniti", "publisher": "Einaudi", "year": "2009",
                 "genre": "Romanzo"},
        "question": "E tu, a Villa Ada, che festa organizzeresti?",
        "credits": [
            "Raccontato con parole nostre da: N. Ammaniti, Che la festa cominci (Einaudi, 2009)",
            "Foto: Luc. (CC BY-SA 3.0), Albarubescens (CC BY-SA 4.0), affresco delle Catacombe di Priscilla (pubblico dominio) · Wikimedia Commons",
            "Voce sintetica (IA) · musica ElevenLabs",
        ],
    },
    "9": {
        "slug": "scritto-qui-cassia-1-ho-voglia-di-te",
        "place": "Ponte Milvio",
        "voice": "cs1c", "voice_src": "cs1c", "voice_name": "Umbriel", "tscale": 1.0, "vgain": 1.5, "mgain": 0.16,
        "music": "racconto",
        "hook": "Un lucchetto per sempre?",
        "sub": "A Ponte Milvio, l'amore con la chiave nel Tevere",
        "small": "Un romanzo di oggi",
        "rev_back": 5, "close_after": "Moccia.",
        "story_first": "Step",
        "chunks": [
            "Ponte Milvio.", "Step torna a Roma", "dopo due anni|a New York.", "Una ragazza lo frega:", "gli porta via|la benzina.",
            "Si chiama Gin,", "ed è bellissima.", "Lui, per vendetta,|la «sequestra»,", "e la porta a cena|con i vecchi amici.",
            "Poi, qui,", "legano un lucchetto|a un lampione", "e buttano la chiave|nel Tevere.", "Così, dice la leggenda,",
            "non si lasceranno mai.", "Da allora,", "il ponte si è riempito|di lucchetti.", "Questa storia|è in un libro:",
            "Ho voglia di te,", "di Federico Moccia.", "E tu,", "l'hai mai messo|un lucchetto?",
        ],
        "shots": [
            ("cs_torretta", None, dict(cx=0.5, cy=0.5, z0=1.0, z1=1.16, dy=-0.02)),
            ("cs_lampione", ("Poi",), dict(cx=0.52, cy=0.45, z0=1.1, z1=1.0)),
            ("cs_lucchetti3", ("Così,",), dict(cx=0.45, cy=0.55, z0=1.0, z1=1.12)),
            ("cs_lucchetti2", ("Da",), dict(cx=0.6, cy=0.55, z0=1.12, z1=1.0, dx=-0.06)),
        ],
        "fx": [
            {"type": "gauge", "from": ("porta", 0), "lead": -0.2, "to": ("benzina.",), "hold": 0.8, "cy": 640},
            {"type": "stamp", "from": ("sequestra",), "lead": -0.1, "to": ("amici.",), "hold": 0.3, "text": "SEQUESTRATA",
             "cy": 560, "size": 96, "deg": -10},
            {"type": "lock", "from": ("lucchetto", 0), "lead": -0.3, "to": ("Tevere.",), "hold": 0.6,
             "close": ("lampione",), "key": ("chiave",), "cy": 640},
            {"type": "locks", "from": ("riempito",), "lead": -0.3, "to": ("lucchetti.",), "hold": 1.0, "n": 46},
        ],
        "book": {"title": "Ho voglia di te", "author": "Federico Moccia", "publisher": "Feltrinelli", "year": "2006",
                 "genre": "Romanzo"},
        "question": "E tu, l'hai mai messo un lucchetto a Ponte Milvio?",
        "credits": [
            "Raccontato con parole nostre da: F. Moccia, Ho voglia di te (Feltrinelli, 2006)",
            "Foto: Livioandronico2013, Briner2306 (CC BY-SA 4.0), Croberto68, Renatone (pubblico dominio) · Wikimedia Commons",
            "Voce sintetica (IA) · musica ElevenLabs",
        ],
    },
    "10": {
        "slug": "scritto-qui-monteverde-1-ragazzi-di-vita",
        "place": "Donna Olimpia",
        "voice": "mv1c", "voice_src": "mv1c", "voice_name": "Vindemiatrix", "tscale": 1.0, "vgain": 1.5, "mgain": 0.16,
        "music": "racconto",
        "hook": "Un eroe per una rondine?",
        "sub": "A Monteverde, Donna Olimpia, nel dopoguerra",
        "small": "Un romanzo degli anni Cinquanta",
        "rev_back": 5, "close_after": "Pasolini.",
        "story_first": "Il",
        "chunks": [
            "Monteverde,|Donna Olimpia,", "il dopoguerra.", "Il Riccetto|è un ragazzino|di borgata:", "furti,",
            "bagni nel Tevere,", "espedienti.", "Ma un giorno,", "sotto Ponte Sisto,", "si tuffa dalla barca", "per salvare una rondine",
            "che sta annegando.", "Vive con la madre", "in una scuola occupata", "dalle famiglie sfrattate.", "Un giorno",
            "la scuola crolla.", "Muore sua madre,", "e poco dopo|anche il suo amico|Marcello.", "E il Riccetto",
            "cresce in fretta.", "Questa storia|è in un libro:", "Ragazzi di vita,", "di Pier Paolo Pasolini.",
            "E tu, da ragazzino,", "dove giocavi|a Monteverde?",
        ],
        "shots": [
            ("mv_madonnella", None, dict(cx=0.5, cy=0.45, z0=1.0, z1=1.14, grade="old")),
            ("mv_tevere", ("Ma",), dict(cx=0.44, cy=0.42, z0=1.62, z1=1.48, dx=0.04, grade="old")),
            ("mv_pontebianco", ("Vive",), dict(cx=0.5, cy=0.5, z0=1.0, z1=1.1, grade="old")),
            ("mv_rondine2", ("E", 2), dict(cx=0.5, cy=0.5, z0=1.12, z1=1.0, grade="old")),
        ],
        "fx": [
            {"type": "note", "from": ("furti,",), "lead": -0.2, "to": ("espedienti.",), "hold": 0.5, "size": 100, "cy": 1010,
             "lines": [("furti", ("furti,",), ("furti,",)), ("bagni nel Tevere", ("bagni",), ("Tevere,",)),
                       ("espedienti", ("espedienti.",), ("espedienti.",))]},
            {"type": "bird", "from": ("salvare",), "lead": -0.3, "to": ("annegando.",), "hold": 0.4},
            {"type": "collapse", "from": ("crolla.",), "lead": -0.15, "to": ("Marcello.",), "hold": 0.3},
        ],
        "book": {"title": "Ragazzi di vita", "author": "Pier Paolo Pasolini", "publisher": "Garzanti", "year": "1955",
                 "genre": "Romanzo"},
        "question": "E tu, da ragazzino, dove giocavi a Monteverde?",
        "credits": [
            "Raccontato con parole nostre da: P. P. Pasolini, Ragazzi di vita (Garzanti, 1955)",
            "Foto: Croberto68 (pubblico dominio), Rijksmuseum (CC0), Lalupa (CC BY-SA 3.0), thibaudaronson (CC BY-SA 4.0) · Wikimedia Commons",
            "Voce sintetica (IA) · musica ElevenLabs",
        ],
    },
    "11": {
        "slug": "scritto-qui-prati-1-via-cola-di-rienzo",
        "place": "Prati",
        "voice": "pr1c", "voice_src": "pr1c", "voice_name": "Umbriel", "tscale": 1.0, "vgain": 1.5, "mgain": 0.16,
        "music": "racconto",
        "hook": "Un delitto nel camerino?",
        "sub": "In via Cola di Rienzo, una domenica di shopping",
        "small": "Un giallo di oggi",
        "rev_back": 5, "close_after": "Scarpino.",
        "story_first": "È",
        "chunks": [
            "Prati,|via Cola di Rienzo.", "È domenica,", "e i negozi sono pieni.", "In un grande|negozio di abiti,",
            "dentro un camerino,", "trovano un industriale|famoso.", "Morto.", "Nessun movente,", "e troppa gente|da interrogare.",
            "Indaga l'ispettore capo|Antonio Cosentino.", "Ma l'idea giusta,", "come sempre,", "gliela suggerisce|un amico:",
            "Pietro Russo,|il calzolaio.", "Quasi sottovoce.", "Questa storia|è in un libro:", "Via Cola di Rienzo,",
            "di Claudio Scarpino.", "E tu,|in via Cola di Rienzo,", "qual è il tuo|negozio preferito?",
        ],
        "shots": [
            ("pr_piazza", None, dict(cx=0.5, cy=0.5, z0=1.0, z1=1.12, dx=0.05)),
            ("pr_shopping", ("In",), dict(cx=0.5, cy=0.5, z0=1.12, z1=1.0)),
            ("pr_mercato", ("Nessun",), dict(cx=0.5, cy=0.5, z0=1.0, z1=1.1, grade="night")),
            ("pr_calzolaio", ("Ma",), dict(cx=0.5, cy=0.55, z0=1.1, z1=1.0, grade="warm")),
        ],
        "fx": [
            {"type": "curtain", "from": ("camerino,",), "lead": -0.25, "open": ("trovano",), "to": ("Morto.",), "hold": 0.6},
            {"type": "big", "from": ("Morto.",), "lead": -0.1, "to": ("Morto.",), "hold": 0.5, "text": "Morto.", "size": 190,
             "color": (255, 236, 230), "line": (196, 52, 40), "flash": ("Morto.",)},
            {"type": "file", "from": ("Nessun",), "lead": -0.2, "to": ("Cosentino.",), "hold": 0.5, "title": "INDAGINE",
             "rows": [("MOVENTE", "nessuno", ("movente,",)), ("TESTIMONI", "troppi", ("troppa",)),
                      ("INDAGA", "isp. Cosentino", ("Cosentino.",))]},
            {"type": "steps", "from": ("calzolaio.",), "lead": -0.4, "to": ("sottovoce.",), "hold": 0.6, "n": 6},
        ],
        "book": {"title": "Via Cola di Rienzo", "author": "Claudio Scarpino", "publisher": "Youcanprint", "year": "2023",
                 "genre": "Giallo"},
        "question": "E tu, in via Cola di Rienzo, qual è il tuo negozio preferito?",
        "credits": [
            "Raccontato con parole nostre da: C. Scarpino, Via Cola di Rienzo (Youcanprint, 2023)",
            "Foto: Notafly (CC BY-SA 3.0), G. Fernandes (CC BY-SA 2.0), Jordiferrer, Mongolo1984 (CC BY-SA 4.0) · Wikimedia Commons",
            "Voce sintetica (IA) · musica ElevenLabs",
        ],
    },
    "12": {
        "slug": "scritto-qui-torre-angela-1-a-tor-bella-monaca-non-piove-mai",
        "place": "Tor Bella Monaca",
        "voice": "ta1c", "voice_src": "ta1c", "voice_name": "Umbriel", "tscale": 1.0, "vgain": 1.5, "mgain": 0.16,
        "music": "racconto",
        "hook": "Un bravo ragazzo, fino a quando?",
        "sub": "A Tor Bella Monaca, tra i palazzoni",
        "small": "Un romanzo di oggi",
        "rev_back": 5, "close_after": "Bocci.",
        "story_first": "Mauro",
        "chunks": [
            "Tor Bella Monaca.", "Mauro Borri|è cresciuto|tra questi palazzoni,", "e ha sempre rispettato|le regole.",
            "Ma vive di lavoretti,", "e la sua ex, Samantha,", "l'ha lasciato|per un dottore.", "Poi i suoi amici,",
            "Fabio e Domenico,", "hanno un'idea:", "rapinare|la mafia cinese.", "Suo fratello Romolo|è un ex rapinatore,",
            "e cerca|una seconda occasione.", "Cattivi si nasce,", "o si diventa?", "Questa storia|è in un libro:",
            "A Tor Bella Monaca|non piove mai,", "di Marco Bocci.", "E tu, a Tor Bella Monaca,", "che storie conosci?",
        ],
        "shots": [
            ("ta_palazzi", None, dict(cx=0.5, cy=0.5, z0=1.0, z1=1.14)),
            ("ta_strada", ("Poi",), dict(cx=0.5, cy=0.5, z0=1.1, z1=1.0, dx=0.05)),
            ("ta_notte", ("Suo",), dict(cx=0.5, cy=0.5, z0=1.0, z1=1.1, grade="night")),
        ],
        "fx": [
            {"type": "file", "from": ("Mauro",), "lead": -0.2, "to": ("dottore.",), "hold": 1.0, "title": "MAURO BORRI",
             "rows": [("CRESCIUTO A", "Tor Bella Monaca", ("palazzoni,",)), ("REGOLE", "sempre rispettate", ("regole.",)),
                      ("LAVORO", "lavoretti", ("lavoretti,",)), ("LA EX", "con un dottore", ("lasciato",))]},
            {"type": "big", "from": ("rapinare",), "lead": -0.1, "to": ("cinese.",), "hold": 0.4, "text": "rapinare la mafia cinese.",
             "size": 140, "color": (255, 236, 230), "line": (196, 52, 40), "flash": ("rapinare",)},
            {"type": "ticket", "from": ("seconda",), "lead": -0.3, "to": ("occasione.",), "hold": 0.8, "title": "SECONDA",
             "line": "OCCASIONE · SOLO ANDATA", "place": "Tor Bella Monaca", "num": "0002", "corner": "VALIDO", "cx": 600, "cy": 1420},
            {"type": "big", "from": ("Cattivi",), "lead": -0.1, "to": ("diventa?",), "hold": 0.3, "text": "Cattivi si nasce, o si diventa?",
             "size": 130},
        ],
        "book": {"title": "A Tor Bella Monaca non piove mai", "author": "Marco Bocci", "publisher": "BookMe - De Agostini", "year": "2016",
                 "genre": "Romanzo"},
        "question": "E tu, a Tor Bella Monaca, che storie conosci?",
        "credits": [
            "Raccontato con parole nostre da: M. Bocci, A Tor Bella Monaca non piove mai (BookMe - De Agostini, 2016)",
            "Foto: indeciso42 (CC BY-SA 4.0) · Wikimedia Commons",
            "Voce sintetica (IA) · musica ElevenLabs",
        ],
    },
    "13": {
        "slug": "scritto-qui-monteverde-2-come-delfini-tra-pescecani",
        "place": "Monteverde",
        "voice": "mv2c", "voice_src": "mv2c", "voice_name": "Umbriel", "tscale": 0.985, "vgain": 1.5, "mgain": 0.16,
        "music": "racconto",
        "hook": "Il commissario ipocondriaco?",
        "sub": "A Monteverde, dove non succede mai niente",
        "small": "Un giallo di oggi",
        "rev_back": 5, "close_after": "Morlupi.",
        "story_first": "Un",
        "chunks": [
            "Monteverde.", "Un quartiere tranquillo,", "dove non succede|mai niente.", "Qui lavora|una squadra speciale:",
            "i Cinque di Monteverde.", "A guidarli c'è|il commissario Ansaldi.", "Ama i grandi classici,", "ha paura|del traffico di Roma,",
            "e di qualunque malattia.", "Un ipocondriaco,|insomma.", "Poi trovano un anziano|morto in casa.", "Sembra una morte|senza misteri.",
            "Fin troppo perfetta.", "Pochi giorni dopo,", "un altro morto.", "E i due|si conoscevano.", "Questa storia|è in un libro:",
            "Come delfini|tra pescecani,", "di François Morlupi.", "E tu, a Monteverde,", "ti fideresti|di un commissario così?",
        ],
        "shots": [
            ("mv2_villa", None, dict(cx=0.5, cy=0.5, z0=1.0, z1=1.12)),
            ("mv2_strada", ("A",), dict(cx=0.5, cy=0.5, z0=1.1, z1=1.0, dx=0.05)),
            ("mv2_notte", ("Poi",), dict(cx=0.5, cy=0.5, z0=1.0, z1=1.12, grade="night")),
        ],
        "fx": [
            {"type": "file", "from": ("Ama",), "lead": -0.2, "to": ("insomma.",), "hold": 0.5, "title": "COMMISSARIO ANSALDI",
             "rows": [("LEGGE", "i grandi classici", ("classici,",)), ("TEME", "il traffico", ("traffico",)),
                      ("E ANCHE", "ogni malattia", ("malattia.",))]},
            {"type": "stamp", "from": ("misteri.",), "lead": -0.1, "to": ("perfetta.",), "hold": 0.3, "text": "CASO CHIUSO?",
             "cy": 560, "size": 92, "deg": -12},
            {"type": "lens", "from": ("Pochi",), "lead": -0.2, "to": ("morto", 1), "hold": 0.1,
             "path": [[300, 800], [760, 1000], [480, 1350], [720, 900]]},
            {"type": "big", "from": ("due",), "lead": -0.4, "to": ("conoscevano.",), "hold": 0.5, "text": "E i due si conoscevano.",
             "size": 140},
        ],
        "book": {"title": "Come delfini tra pescecani", "author": "François Morlupi", "publisher": "Salani", "year": "2021",
                 "genre": "Giallo"},
        "question": "E tu, a Monteverde, ti fideresti di un commissario così?",
        "credits": [
            "Raccontato con parole nostre da: F. Morlupi, Come delfini tra pescecani (Salani, 2021)",
            "Foto: Notafly, Lalupa (CC BY-SA 3.0) · Wikimedia Commons",
            "Voce sintetica (IA) · musica ElevenLabs",
        ],
    },
    "14": {
        "slug": "scritto-qui-prati-2-non-e-la-fine-del-mondo",
        "place": "Prati",
        "voice": "pr2c", "voice_src": "pr2c", "voice_name": "Vindemiatrix", "tscale": 1.0, "vgain": 1.5, "mgain": 0.16,
        "music": "racconto",
        "hook": "Trent'anni, e ancora stagista?",
        "sub": "A Prati, una bottega che cambia tutto",
        "small": "Un romanzo di oggi",
        "rev_back": 5, "close_after": "Gazzola.",
        "story_first": "Emma",
        "chunks": [
            "Prati.", "Emma ha trent'anni,", "e fa la stagista|nel cinema.", "Il contratto, però,|non glielo rinnovano.",
            "Un giorno, qui,|fa un colloquio.", "Va male.", "Delusa, cammina", "tra questi|palazzi eleganti,",
            "e si ritrova davanti|alla bottega di una sarta:", "vestiti per bambini.", "Entra.", "E lì dentro|ritrova la calma.",
            "E anche un lavoro.", "Ma presto,|intorno a quella bottega,", "comincia a girare|un produttore.", "Affascinante.",
            "Questa storia|è in un libro:", "Non è la fine del mondo,", "di Alessia Gazzola.", "E tu, a Prati,",
            "dove ritrovi la calma?",
        ],
        "shots": [
            ("pr2_cavour", None, dict(cx=0.5, cy=0.5, z0=1.0, z1=1.12)),
            ("pr2_giardino", ("Delusa,",), dict(cx=0.5, cy=0.5, z0=1.1, z1=1.0, dx=0.05)),
            ("pr2_via", ("Ma",), dict(cx=0.5, cy=0.45, z0=1.0, z1=1.1, grade="warm")),
        ],
        "fx": [
            {"type": "file", "from": ("Emma",), "lead": -0.2, "to": ("rinnovano.",), "hold": 0.4, "title": "EMMA, 30 ANNI",
             "rows": [("LAVORO", "stagista nel cinema", ("cinema.",)), ("CONTRATTO", "non rinnovato", ("rinnovano.",))]},
            {"type": "stamp", "from": ("Va",), "lead": 0.1, "to": ("male.",), "hold": 0.6, "text": "RESPINTA", "cy": 600,
             "size": 120},
            {"type": "sign", "from": ("bottega", 0), "lead": -0.3, "to": ("lavoro.",), "hold": 0.3, "top": "SARTORIA",
             "sub": "abiti per bambini", "cy": 600},
            {"type": "big", "from": ("Affascinante.",), "lead": -0.1, "to": ("Affascinante.",), "hold": 0.6, "text": "Affascinante.",
             "size": 170, "color": (255, 228, 204)},
        ],
        "book": {"title": "Non è la fine del mondo", "author": "Alessia Gazzola", "publisher": "Feltrinelli", "year": "2016",
                 "genre": "Romanzo"},
        "question": "E tu, a Prati, dove ritrovi la calma?",
        "credits": [
            "Raccontato con parole nostre da: A. Gazzola, Non è la fine del mondo (Feltrinelli, 2016)",
            "Foto: Mister No (CC BY 3.0), Kaga tau (CC BY-SA 4.0) · Wikimedia Commons",
            "Voce sintetica (IA) · musica ElevenLabs",
        ],
    },
    "15": {
        "slug": "scritto-qui-cassia-2-quella-notte-a-saxa-rubra",
        "place": "Saxa Rubra",
        "voice": "cs2c", "voice_src": "cs2c", "voice_name": "Vindemiatrix", "tscale": 1.0, "vgain": 1.5, "mgain": 0.16,
        "music": "racconto",
        "hook": "Un mistero al telegiornale?",
        "sub": "A Saxa Rubra, dietro le telecamere",
        "small": "Un romanzo di oggi",
        "rev_back": 5, "close_after": "Mannoni.",
        "story_first": "Giovanni",
        "chunks": [
            "Saxa Rubra.", "Giovanni è un volto noto|del telegiornale.", "Poi,|dopo un'ultima diretta,|muore all'improvviso.",
            "Anni dopo,|un collega e amico", "torna sulle sue carte,",
            "chiuse in un ufficio|di Saxa Rubra.", "Ci sono lettere|scritte a mano,", "tutte per una donna:|Angela.",
            "Raccontano un uomo", "pronto a cambiare vita.", "Chi è Angela?", "E che cosa è successo,|quella notte?",
            "Questa storia|è in un libro:", "Quella notte|a Saxa Rubra,", "di Maurizio Mannoni.", "E tu, passando|da Saxa Rubra,",
            "ci hai mai pensato?",
        ],
        "shots": [
            ("cs2_saxa", None, dict(cx=0.5, cy=0.5, z0=1.0, z1=1.12, grade="night")),
            ("cs2_flaminia", ("Anni",), dict(cx=0.5, cy=0.5, z0=1.1, z1=1.0, grade="night")),
            ("cs2_tufo", ("Chi",), dict(cx=0.5, cy=0.5, z0=1.0, z1=1.12)),
        ],
        "fx": [
            {"type": "neon", "from": ("telegiornale",), "lead": -0.3, "to": ("muore",), "hold": 0.0, "text": "ON AIR", "cy": 560, "size": 170},
            {"type": "note", "from": ("tutte",), "lead": -0.3, "to": ("Angela.",), "hold": 0.5, "size": 110, "cy": 1000,
             "lines": [("Cara Angela,", ("Tutte",), ("Angela.",))]},
            {"type": "big", "from": ("Chi",), "lead": -0.1, "to": ("Angela", 1), "hold": 0.3, "text": "Chi è Angela?", "size": 160},
        ],
        "book": {"title": "Quella notte a Saxa Rubra", "author": "Maurizio Mannoni", "publisher": "La nave di Teseo", "year": "2024",
                 "genre": "Romanzo"},
        "question": "E tu, passando da Saxa Rubra, ci hai mai pensato?",
        "credits": [
            "Raccontato con parole nostre da: M. Mannoni, Quella notte a Saxa Rubra (La nave di Teseo, 2024)",
            "Foto: Guybrush Threepwood, Lalupa (CC BY-SA 4.0), autore non indicato (pubblico dominio) · Wikimedia Commons",
            "Voce sintetica (IA) · musica ElevenLabs",
        ],
    },
    "16": {
        "slug": "scritto-qui-marconi-1-la-torta-in-cielo",
        "place": "Trullo",
        "voice": "mc1c", "voice_src": "mc1c", "voice_name": "Vindemiatrix", "tscale": 1.0, "vgain": 1.5, "mgain": 0.16,
        "music": "racconto",
        "hook": "Un disco volante al Trullo?",
        "sub": "Una mattina d'aprile, sopra i tetti della borgata",
        "small": "Un libro per ragazzi degli anni Sessanta",
        "rev_back": 5, "close_after": "Rodari.",
        "story_first": "Le",
        "chunks": [
            "Trullo.", "Le sei di una mattina|d'aprile.", "Alla fermata,|si aspetta|il primo autobus.", "Poi qualcuno|guarda in alto:",
            "sopra i tetti c'è|un enorme disco scuro,", "fermo nel cielo.", "«Li marziani!»", "«Er disco volante!»",
            "Arrivano pompieri,|polizia, esercito:", "tutti in casa!", "Ma Paolo|e sua sorella Rita",
            "non obbediscono.", "Passano i controlli", "in mezzo|a un gregge di pecore.", "Che cosa|troveranno lassù?", "Questa storia|è in un libro:", "La torta in cielo,",
            "di Gianni Rodari.", "E tu, al Trullo,", "cosa vorresti|veder scendere|dal cielo?",
        ],
        "shots": [
            ("mc_nasone", None, dict(cx=0.5, cy=0.5, z0=1.0, z1=1.1)),
            ("mc_tetti", ("Poi",), dict(cx=0.5, cy=0.5, z0=1.0, z1=1.08)),
            ("mc_strada", ("Arrivano",), dict(cx=0.5, cy=0.5, z0=1.1, z1=1.0, dx=0.05)),
            ("mc_tetti3", ("Ma",), dict(cx=0.75, cy=0.5, z0=1.05, z1=1.15, grade="warm")),
        ],
        "fx": [
            {"type": "disc", "from": ("enorme",), "lead": -0.4, "to": ("volante",), "hold": 0.6, "cy": 520},
            {"type": "bang", "hits": [{"at": ("marziani",), "lead": -0.15, "text": "LI MARZIANI!", "x": 540, "y": 700, "deg": -7,
                                       "size": 104},
                                      {"at": ("volante",), "lead": -0.25, "text": "ER DISCO VOLANTE!", "x": 540, "y": 1330,
                                       "deg": 5, "size": 80}]},
            {"type": "file", "from": ("Arrivano",), "lead": -0.2, "to": ("casa!",), "hold": 0.6, "title": "AVVISO URGENTE",
             "rows": [("CHI ARRIVA", "pompieri, esercito", ("esercito:",)), ("ORDINE", "tutti in casa", ("casa!",))]},
            {"type": "disc", "from": ("Ma",), "lead": -0.2, "to": ("lassù?",), "hold": 0.5, "cy": 520},
            {"type": "steps", "from": ("Passano",), "lead": -0.3, "to": ("pecore.",), "hold": 0.4, "n": 6},
        ],
        "book": {"title": "La torta in cielo", "author": "Gianni Rodari", "publisher": "Einaudi", "year": "1966",
                 "genre": "Per ragazzi"},
        "question": "E tu, al Trullo, cosa vorresti veder scendere dal cielo?",
        "credits": [
            "Raccontato con parole nostre da: G. Rodari, La torta in cielo (Einaudi, 1966)",
            "Foto: Dieterdreist, CAPTAIN RAJU (CC BY-SA 4.0), Umberto Rotundo (pubblico dominio) · Wikimedia Commons",
            "Voce sintetica (IA) · musica ElevenLabs",
        ],
    },
    "17": {
        "slug": "scritto-qui-aurelio-1-il-filobus-numero-75",
        "place": "Aurelia Antica",
        "voice": "au1c", "voice_src": "au1c", "voice_name": "Umbriel", "tscale": 1.0, "vgain": 1.5, "mgain": 0.16,
        "music": "racconto",
        "hook": "Un filobus in fuga?",
        "sub": "Da Monteverde Vecchio all'Aurelia Antica, fuori percorso",
        "small": "Una favola degli anni Sessanta",
        "rev_back": 5, "close_after": "Rodari.",
        "story_first": "Il",
        "chunks": [
            "Aurelia Antica.", "Il filobus numero 75", "parte da|Monteverde Vecchio,", "diretto a piazza Fiume.",
            "A bordo, impiegati,", "e un avvocato atteso|in tribunale alle nove.", "Ma invece di scendere|verso Trastevere,",
            "il filobus sale|al Gianicolo,", "svolta|sull'Aurelia Antica,", "e corre libero|tra i prati.", "Il conducente giura:",
            "non obbedisce più.", "Si ferma|davanti a un boschetto.", "I passeggeri scendono|a cogliere fiori,",
            "e il malumore|sparisce.", "Questa storia|è in un libro:", "Favole al telefono,", "di Gianni Rodari.",
            "E tu, sull'Aurelia Antica,", "dove ti fermeresti?",
        ],
        "shots": [
            ("au_filobus", None, dict(cx=0.5, cy=0.5, z0=1.0, z1=1.12, grade="old")),
            ("au_gianicolo", ("Ma",), dict(cx=0.5, cy=0.5, z0=1.1, z1=1.0, dx=0.05)),
            ("au_aurelia", ("svolta",), dict(cx=0.5, cy=0.5, z0=1.0, z1=1.12)),
            ("au_bosco", ("corre",), dict(cx=0.3, cy=0.5, z0=1.0, z1=1.18, dx=0.18, grade="warm")),
        ],
        "fx": [
            {"type": "detour", "from": ("filobus", 0), "lead": -0.3, "to": ("prati.",), "hold": 0.9, "off": ("invece",),
             "hill": ("Gianicolo,",), "road": ("sull'Aurelia", 0), "field": ("prati.",), "cy": 640},
            {"type": "stamp", "from": ("giura:",), "lead": -0.1, "to": ("più.",), "hold": 0.4, "text": "FUORI PERCORSO",
             "cy": 600, "size": 80, "deg": -10},
        ],
        "book": {"title": "Favole al telefono", "author": "Gianni Rodari", "publisher": "Einaudi", "year": "1962",
                 "genre": "Favole"},
        "question": "E tu, sull'Aurelia Antica, dove ti fermeresti?",
        "credits": [
            "Raccontato con parole nostre da: G. Rodari, «Il filobus numero 75», in Favole al telefono (Einaudi, 1962)",
            "Foto: K. W. Gullers (Nordiska museet), J.-B. Camille Corot (pubblico dominio); Lalupa (CC BY-SA 4.0 e 3.0) · Wikimedia Commons",
            "Voce sintetica (IA) · musica ElevenLabs",
        ],
    },
    "18": {
        "slug": "scritto-qui-cinecitta-1-la-ragazza-di-cinecitta",
        "place": "Quadraro",
        "voice": "cc1c", "voice_src": "cc1c", "voice_name": "Vindemiatrix", "tscale": 1.0, "vgain": 1.5, "mgain": 0.16,
        "music": "racconto",
        "hook": "Una diva dal Quadraro?",
        "sub": "Nel 1937, mentre nei campi nasce Cinecittà",
        "small": "Un romanzo di oggi",
        "rev_back": 5, "close_after": "Cinelli.",
        "story_first": "Filomena",
        "chunks": [
            "Quadraro, 1937.", "Filomena ha quasi|quattordici anni,", "lavora in un'osteria,", "e sogna di fare l'attrice.",
            "Nel quartiere|c'è un solo cinema,", "e il biglietto", "lei non se lo può|permettere.", "Così,|con l'amico Nando,",
            "cerca ogni modo|per entrare.", "Intanto, qui accanto,|nei campi,", "stanno costruendo|Cinecittà.", "E un giorno",
            "le offrono un'occasione:", "fare la comparsa.", "Questa storia|è in un libro:", "La ragazza di Cinecittà,",
            "di Silvia Cinelli.", "E tu, a Cinecittà,", "hai mai fatto|la comparsa?",
        ],
        "shots": [
            ("cc_quadraro", None, dict(cx=0.5, cy=0.5, z0=1.0, z1=1.12, grade="old")),
            ("cc_cinema", ("Nel",), dict(cx=0.5, cy=0.5, z0=1.1, z1=1.0, grade="old")),
            ("cc_cantiere", ("Intanto,",), dict(cx=0.5, cy=0.5, z0=1.0, z1=1.12, grade="old")),
            ("cc_foro", ("E", 2), dict(cx=0.5, cy=0.5, z0=1.12, z1=1.0, grade="old")),
        ],
        "fx": [
            {"type": "ticket", "from": ("biglietto",), "lead": -0.3, "to": ("permettere.",), "hold": 0.6, "title": "CINEMA",
             "line": "INGRESSO · POSTI POPOLARI", "place": "Quadraro", "num": "1937", "corner": "1 LIRA", "cx": 560, "cy": 560},
            {"type": "sign", "from": ("costruendo",), "lead": -0.3, "to": ("Cinecittà.",), "hold": 0.6, "top": "CINECITTÀ",
             "sub": "lavori in corso", "cy": 560},
            {"type": "stamp", "from": ("comparsa.",), "lead": -0.1, "to": ("comparsa.",), "hold": 0.2, "text": "COMPARSA",
             "cy": 600, "size": 118, "deg": -9},
        ],
        "book": {"title": "La ragazza di Cinecittà", "author": "Silvia Cinelli", "publisher": "Rizzoli", "year": "2026",
                 "genre": "Romanzo"},
        "question": "E tu, a Cinecittà, hai mai fatto la comparsa?",
        "credits": [
            "Raccontato con parole nostre da: S. Cinelli, La ragazza di Cinecittà (Rizzoli, 2026)",
            "Foto: indeciso42 (CC BY-SA 4.0), Sonse, Jean-Pierre Dalbéra (CC BY 2.0), Sailko (CC BY 3.0) · Wikimedia Commons",
            "Voce sintetica (IA) · musica ElevenLabs",
        ],
    },
    "19": {
        "slug": "scritto-qui-montesacro-1-primavera-di-bellezza",
        "place": "Montesacro",
        "voice": "ms1c", "voice_src": "ms1c", "voice_name": "Umbriel", "tscale": 1.0, "vgain": 1.5, "mgain": 0.16, "music": "racconto",
        "hook": "Una scuola diventa caserma?",
        "sub": "Montesacro, 1943: la scuola di piazza Monte Baldo",
        "small": "Un romanzo del 1959",
        "rev_back": 5, "close_after": "Fenoglio.",
        "story_first": "Nella",
        "chunks": [
            "Montesacro, 1943.", "Nella scuola|di piazza Monte Baldo", "arrivano|gli allievi ufficiali.", "Tra loro c'è Johnny.",
            "Dovevano andare|a Pietralata.", "Invece|li mandano qui:", "una squadra per aula,", "e per dormire,|teli pieni di paglia.",
            "Poi un dettaglio|cambia tutto:", "agli attaccapanni|dei bambini", "ora ci sono|zaini e fucili.",
            "Che cosa diventa|una scuola,", "quando arriva la guerra?", "Questa storia|è in un libro:", "Primavera di bellezza,",
            "di Beppe Fenoglio.", "E tu, a Montesacro,", "sei andato a scuola|in piazza Monte Baldo?",
        ],
        "shots": [
            ("ms_sempione", None, dict(cx=0.5, cy=0.5, z0=1.0, z1=1.12, grade="old")),
            ("ms_villini", ("Dovevano",), dict(cx=0.5, cy=0.5, z0=1.1, z1=1.0, dx=0.05, grade="old")),
            ("ms_ponte", ("Poi",), dict(cx=0.5, cy=0.5, z0=1.0, z1=1.12, grade="old")),
        ],
        "fx": [
            {"type": "sign", "from": ("scuola", 0), "lead": -0.3, "to": ("ufficiali.",), "hold": 0.5, "top": "SCUOLA",
             "sub": "piazza Monte Baldo", "cy": 600},
            {"type": "stamp", "from": ("mandano",), "lead": -0.1, "to": ("paglia.",), "hold": 0.3, "text": "REQUISITA",
             "cy": 600, "size": 110, "deg": -10},
            {"type": "big", "from": ("zaini",), "lead": -0.15, "to": ("fucili.",), "hold": 0.6, "text": "zaini e fucili.",
             "size": 150, "color": (255, 236, 230), "line": (196, 52, 40)},
        ],
        "book": {"title": "Primavera di bellezza", "author": "Beppe Fenoglio", "publisher": "Garzanti", "year": "1959",
                 "genre": "Romanzo"},
        "question": "E tu, a Montesacro, sei andato a scuola in piazza Monte Baldo?",
        "credits": [
            "Raccontato con parole nostre da: B. Fenoglio, Primavera di bellezza (Garzanti, 1959)",
            "Foto: Lalupa (CC BY-SA 3.0), Saverio.G (CC BY-SA 4.0) · Wikimedia Commons",
            "Voce sintetica (IA) · musica ElevenLabs",
        ],
    },
    "20": {
        "slug": "scritto-qui-ostia-1-sulla-spiaggia-di-ostia",
        "place": "Ostia",
        "voice": "os1c", "voice_src": "os1c", "voice_name": "Vindemiatrix", "tscale": 1.0, "vgain": 1.5, "mgain": 0.16, "music": "racconto",
        "hook": "Dove metto l'ombrellone?",
        "sub": "A Ostia, l'ultimo arrivato trova un posto impossibile",
        "small": "Una favola degli anni Sessanta",
        "rev_back": 5, "close_after": "Rodari.",
        "story_first": "Ombrelloni",
        "chunks": [
            "Spiaggia di Ostia,|estate.", "Ombrelloni dappertutto:", "un signore arriva tardi,", "e non trova posto.",
            "Allora apre|il suo ombrellone,", "e lo fa salire", "sopra tutti gli altri.", "Anche la sdraio vola.",
            "Lui si sistema lassù,", "e comincia a leggere.", "Sotto,|nessuno se ne accorge.", "Finché gli cade il libro,",
            "e una signora|alza gli occhi.", "Ma chi è|quel bagnante", "sospeso nel cielo?", "Questa storia|è in un libro:",
            "Favole al telefono,", "di Gianni Rodari.", "E tu, a Ostia,", "trovi sempre posto?",
        ],
        "shots": [
            ("os_spiaggia", None, dict(cx=0.5, cy=0.55, z0=1.0, z1=1.1)),
            ("os_spiaggia2", ("Lui",), dict(cx=0.5, cy=0.55, z0=1.1, z1=1.0, dx=0.05)),
            ("os_ambulante", ("Sotto,",), dict(cx=0.58, cy=0.5, z0=1.0, z1=1.1)),
        ],
        "fx": [
            {"type": "umbrella", "from": ("apre",), "lead": -0.2, "rise": ("salire",), "chair": ("sdraio",),
             "drop": ("cade",), "to": ("cielo?",), "hold": 0.6},
        ],
        "book": {"title": "Favole al telefono", "author": "Gianni Rodari", "publisher": "Einaudi", "year": "1962",
                 "genre": "Favole"},
        "question": "E tu, a Ostia, trovi sempre posto?",
        "credits": [
            "Raccontato con parole nostre da: G. Rodari, «Sulla spiaggia di Ostia», in Favole al telefono (Einaudi, 1962)",
            "Foto: Marek Mróz (CC BY 4.0), trolvag (CC BY-SA 3.0), autore non indicato (pubblico dominio) · Wikimedia Commons",
            "Voce sintetica (IA) · musica ElevenLabs",
        ],
    },
    "21": {
        "slug": "scritto-qui-cinecitta-2-la-compagnia-di-cinecitta",
        "place": "Cinecittà",
        "voice": "cc2c", "voice_src": "cc2c", "voice_name": "Vindemiatrix", "tscale": 1.0, "vgain": 1.5, "mgain": 0.16, "music": "racconto",
        "hook": "Uno spettacolo può salvarci?",
        "sub": "Nel 1947, tra i profughi di Cinecittà",
        "small": "Un romanzo per ragazzi",
        "rev_back": 5, "close_after": "Villa.",
        "story_first": "Negli",
        "chunks": [
            "Cinecittà, 1947.", "Negli studi del cinema|c'è un campo profughi.", "Qui si incontrano|quattro ragazzi:",
            "Ines, Bambina,|Ermete e Simone.", "Ines ha perso|i genitori.", "Bambina non parla.", "Simone, invece,|porta con sé",
            "La tempesta|di Shakespeare.", "E convince gli altri|a metterla in scena.", "Nasce così|una compagnia.",
            "Può una storia|ridare fiducia", "a chi ha perso tanto?", "Questa storia|è in un libro:", "La compagnia|di Cinecittà,",
            "di Altea Villa.", "E tu, a Cinecittà,", "sei mai salito|su un palcoscenico?",
        ],
        "shots": [
            ("cc2_ingresso", None, dict(cx=0.5, cy=0.5, z0=1.0, z1=1.1, grade="old")),
            ("cc2_teatro", ("Simone,",), dict(cx=0.5, cy=0.5, z0=1.1, z1=1.0, grade="old")),
            ("cc2_posa", ("Nasce",), dict(cx=0.5, cy=0.5, z0=1.0, z1=1.12, grade="warm")),
        ],
        "fx": [
            {"type": "file", "from": ("Ines,",), "lead": -0.3, "to": ("parla.",), "hold": 0.4, "title": "CAMPO PROFUGHI · 1947",
             "rows": [("INES", "ha perso i genitori", ("genitori.",)), ("BAMBINA", "non parla", ("parla.",))]},
            {"type": "note", "from": ("porta",), "lead": -0.2, "to": ("Shakespeare.",), "hold": 0.5, "size": 104, "cy": 980,
             "lines": [("La tempesta", ("tempesta",), ("Shakespeare.",))]},
            {"type": "curtain", "from": ("convince",), "lead": -0.2, "open": ("compagnia.", 0), "to": ("compagnia.", 0), "hold": 1.0},
        ],
        "book": {"title": "La compagnia di Cinecittà", "author": "Altea Villa", "publisher": "San Paolo", "year": "2024",
                 "genre": "Per ragazzi"},
        "question": "E tu, a Cinecittà, sei mai salito su un palcoscenico?",
        "credits": [
            "Raccontato con parole nostre da: A. Villa, La compagnia di Cinecittà (San Paolo, 2024)",
            "Foto: autore non indicato (pubblico dominio), JRibaX (CC BY-SA 3.0), Sailko (CC BY 3.0) · Wikimedia Commons",
            "Voce sintetica (IA) · musica ElevenLabs",
        ],
    },
    "22": {
        "slug": "scritto-qui-marconi-2-corviale-una-favola-romana",
        "place": "Corviale",
        "voice": "mc2c", "voice_src": "mc2c", "voice_name": "Umbriel", "tscale": 1.0, "vgain": 1.5, "mgain": 0.16, "music": "racconto",
        "hook": "Un drago in condominio?",
        "sub": "Il vicino impossibile del Serpentone di Corviale",
        "small": "Un racconto di oggi",
        "rev_back": 5, "close_after": "Manzini.",
        "story_first": "Edificio",
        "chunks": [
            "Corviale.", "Edificio due,|scala A,|interno dodici.", "Un indirizzo normale,", "per un inquilino|impossibile:",
            "un drago.", "Settantaquattro|metri quadri:", "troppo pochi per lui.", "La coda esce|dalla finestra del bagno.",
            "E quando ruggisce,", "i vicini hanno paura.", "Come si manda via|un vicino così?", "Questa storia|è in un libro:",
            "Storie dalla città eterna.", "Il racconto|è di Antonio Manzini.", "E tu, a Corviale,", "che storia inventeresti",
            "guardando|quelle finestre?",
        ],
        "shots": [
            ("cv_1", None, dict(cx=0.5, cy=0.5, z0=1.0, z1=1.12)),
            ("cv_2", ("La",), dict(cx=0.5, cy=0.5, z0=1.1, z1=1.0)),
            ("cv_3", ("Come",), dict(cx=0.5, cy=0.5, z0=1.0, z1=1.12, grade="night")),
        ],
        "fx": [
            {"type": "file", "from": ("Edificio",), "lead": -0.2, "to": ("lui.",), "hold": 0.4, "title": "NUOVO INQUILINO",
             "rows": [("INDIRIZZO", "ed. 2, scala A, int. 12", ("dodici.",)), ("CHI È", "un drago", ("drago.",)),
                      ("SUPERFICIE", "74 metri quadri", ("quadri:",))]},
            {"type": "bang", "hits": [{"at": ("ruggisce,",), "lead": -0.05, "text": "ROAAAR!", "x": 540, "y": 640, "deg": -6,
                                       "size": 150}]},
        ],
        "book": {"title": "Storie dalla città eterna", "author": "Antonio Manzini e altri", "publisher": "Sellerio", "year": "2015",
                 "genre": "Racconti"},
        "question": "E tu, a Corviale, che storia inventeresti guardando quelle finestre?",
        "credits": [
            "Raccontato con parole nostre da: A. Manzini, «Corviale, una favola romana», in Storie dalla città eterna (Sellerio, 2015)",
            "Foto: Umberto Rotundo (CC BY 2.0) · Wikimedia Commons",
            "Voce sintetica (IA) · musica ElevenLabs",
        ],
    },
    "23": {
        "slug": "scritto-qui-trieste-2-mondo-di-carta",
        "place": "Via Nomentana",
        "voice": "ts2c", "voice_src": "ts2c", "voice_name": "Umbriel", "tscale": 1.0, "vgain": 1.5, "mgain": 0.16, "music": "racconto",
        "hook": "Leggere senza farsi sentire?",
        "sub": "In via Nomentana, un professore e la sua lettrice",
        "small": "Una novella del 1909",
        "rev_back": 5, "close_after": "Pirandello.",
        "story_first": "Un",
        "chunks": [
            "Via Nomentana,|numero 112.", "Un professore|vive tra i libri,", "ma ha perso la vista.", "Si chiama|Valeriano Balicci,",
            "e cerca qualcuno|che legga per lui.", "Arriva|Tilde Pagliocchini,", "e comincia a leggere|con slancio,",
            "con tutta la voce.", "Ma lui la interrompe,", "e le chiede|di leggere più piano.", "Più piano.", "Ancora più piano.",
            "Come si ritrova|un libro,", "se la voce di un altro|lo cambia?", "Questa storia|è in un libro:", "Novelle per un anno,",
            "di Luigi Pirandello.", "E tu, sulla Nomentana,", "dove ti fermi a leggere?",
        ],
        "shots": [
            ("ts2_1920", None, dict(cx=0.5, cy=0.5, z0=1.0, z1=1.1, grade="old")),
            ("ts2_torlonia", ("Arriva",), dict(cx=0.5, cy=0.5, z0=1.1, z1=1.0, grade="warm")),
            ("ts2_porta", ("Come",), dict(cx=0.5, cy=0.5, z0=1.0, z1=1.12)),
        ],
        "fx": [
            {"type": "note", "from": ("cerca",), "lead": -0.2, "to": ("lui.",), "hold": 0.5, "size": 100, "cy": 980,
             "lines": [("Cercasi lettore", ("cerca",), ("legga",)), ("per professore", ("per",), ("lui.",))]},
            {"type": "quieter", "at": [("piano.", 0), ("piano.", 1), ("piano.", 2)], "to": ("piano.", 2), "hold": 0.8},
        ],
        "book": {"title": "Novelle per un anno", "author": "Luigi Pirandello", "publisher": "Bemporad", "year": "1923",
                 "genre": "Novelle"},
        "question": "E tu, sulla Nomentana, dove ti fermi a leggere?",
        "credits": [
            "Raccontato con parole nostre da: L. Pirandello, «Mondo di carta» (1909), in Novelle per un anno",
            "Foto: autore ignoto, 1920 (pubblico dominio), Peppe64 (CC BY-SA 3.0), Dietmar Rabich (CC BY-SA 4.0) · Wikimedia Commons",
            "Voce sintetica (IA) · musica ElevenLabs",
        ],
    },
    "24": {
        "slug": "scritto-qui-centocelle-2-delitto-sul-lago",
        "place": "Lago ex Snia",
        "voice": "ce2c", "voice_src": "ce2c", "voice_name": "Umbriel", "tscale": 1.0, "vgain": 1.5, "mgain": 0.16, "music": "racconto",
        "hook": "Un lago nasconde un caso?",
        "sub": "Tra la Prenestina e Portonaccio, il lago che non ti aspetti",
        "small": "Un giallo di oggi",
        "rev_back": 5, "close_after": "Sardelli.",
        "story_first": "Il",
        "chunks": [
            "Tra la Prenestina|e via di Portonaccio", "c'è un lago.", "Il vicequestore|Piersanti Spina", "arriva|per un ritrovamento:",
            "nell'acqua|c'è un uomo, morto.", "È luglio,|e intorno tutti sudano.", "Lui, invece,|non sente il caldo.",
            "Né il freddo.|Né il dolore.", "Sembra un vantaggio.", "Finché, all'improvviso,", "perde i sensi.",
            "Come fa a proteggersi|un investigatore", "che non sente il pericolo|nel proprio corpo?", "Questa storia|è in un libro:",
            "Delitto sul lago,", "di Dario Sardelli.", "E tu,|quando hai scoperto|questo lago?",
        ],
        "shots": [
            ("ce2_lago", None, dict(cx=0.5, cy=0.5, z0=1.0, z1=1.12)),
            ("ce2_lago2", ("Lui,",), dict(cx=0.5, cy=0.5, z0=1.1, z1=1.0, dx=0.05, grade="warm")),
            ("ce2_bullicante", ("Come",), dict(cx=0.5, cy=0.5, z0=1.0, z1=1.12)),
        ],
        "fx": [
            {"type": "file", "from": ("Lui,",), "lead": -0.2, "to": ("dolore.",), "hold": 0.6, "title": "VICEQUESTORE SPINA",
             "rows": [("CALDO", "non lo sente", ("caldo.",)), ("FREDDO", "non lo sente", ("freddo.",)),
                      ("DOLORE", "non lo sente", ("dolore.",))]},
            {"type": "fog", "from": ("Finché,",), "lead": -0.2, "full": ("sensi.",), "clear": ("Come",)},
        ],
        "book": {"title": "Delitto sul lago", "author": "Dario Sardelli", "publisher": "Einaudi", "year": "2022",
                 "genre": "Giallo"},
        "question": "E tu, quando hai scoperto il lago ex Snia?",
        "credits": [
            "Raccontato con parole nostre da: D. Sardelli, Delitto sul lago (Einaudi, 2022)",
            "Foto: Flazaza, Mario1952, Albarubescens (CC BY-SA 4.0) · Wikimedia Commons",
            "Voce sintetica (IA) · musica ElevenLabs",
        ],
    },
    "25": {
        "slug": "scritto-qui-torre-angela-2-tanto-poco",
        "place": "Torre Maura",
        "voice": "ta2c", "voice_src": "ta2c", "voice_name": "Vindemiatrix", "tscale": 1.0, "vgain": 1.5, "mgain": 0.16, "music": "racconto",
        "hook": "Chi fa davvero i compiti?",
        "sub": "A Torre Maura, una bidella risponde ai temi del professore",
        "small": "Un romanzo di oggi",
        "rev_back": 5, "close_after": "Lodoli.",
        "story_first": "In",
        "chunks": [
            "Torre Maura,|via delle Allodole.", "In casa,|una donna fa i compiti.", "Ma non è|una studentessa:",
            "è la bidella della scuola.", "Il professor|Matteo Romoli", "dà temi strani:", "la fine del mondo,",
            "Gli alunni consegnano|spesso il foglio bianco.", "Lei, invece,|a casa, scrive.",
            "Perché è innamorata|di lui,", "che quasi non la vede.", "Può un compito|diventare", "una dichiarazione|d'amore?",
            "Questa storia|è in un libro:", "Tanto poco,", "di Marco Lodoli.", "E tu, a Torre Maura,", "quale insegnante|ti è rimasto nel cuore?",
        ],
        "shots": [
            ("tm_metro", None, dict(cx=0.5, cy=0.5, z0=1.0, z1=1.12)),
            ("tm_torre", ("Il",), dict(cx=0.5, cy=0.5, z0=1.05, z1=1.0, grade="warm")),
            ("tm_binario", ("Lei,",), dict(cx=0.5, cy=0.5, z0=1.0, z1=1.12, grade="dusk")),
        ],
        "fx": [
            {"type": "note", "from": ("temi",), "lead": -0.2, "to": ("mondo,",), "hold": 0.9, "size": 96, "cy": 980,
             "lines": [("Tema:", ("temi",), ("strani:",)), ("la fine del mondo", ("fine",), ("mondo,",))]},
            {"type": "big", "from": ("quasi",), "lead": -0.15, "to": ("vede.",), "hold": 0.5, "text": "che quasi non la vede.",
             "size": 130, "color": (255, 228, 204)},
        ],
        "book": {"title": "Tanto poco", "author": "Marco Lodoli", "publisher": "Einaudi", "year": "2024", "genre": "Romanzo"},
        "question": "E tu, a Torre Maura, quale insegnante ti è rimasto nel cuore?",
        "credits": [
            "Raccontato con parole nostre da: M. Lodoli, Tanto poco (Einaudi, 2024)",
            "Foto: Coudamcstolly, Guybrush Threepwood (CC BY-SA 4.0) · Wikimedia Commons",
            "Voce sintetica (IA) · musica ElevenLabs",
        ],
    },
    "26": {
        "slug": "scritto-qui-montesacro-2-aracoeli",
        "place": "Monte Sacro",
        "voice": "ms2c", "voice_src": "ms2c", "voice_name": "Vindemiatrix", "tscale": 1.0, "vgain": 1.5, "mgain": 0.16, "music": "racconto",
        "hook": "Un paradiso chiamato Totetaco?",
        "sub": "A Monte Sacro, i giorni più felici di un bambino",
        "small": "Un romanzo del 1982",
        "rev_back": 5, "close_after": "Morante.",
        "story_first": "Qui",
        "chunks": [
            "Monte Sacro,|anni Trenta.", "Qui vive|una giovane madre,", "venuta|dall'Andalusia,", "con il suo bambino.",
            "Lei si chiama|Aracoeli,", "lui Manuele.", "Lei gli canta|ninne nanne",
            "in spagnolo.", "E lui,|che non sa ancora dire", "Monte Sacro,", "chiama il quartiere|Totetaco.",
            "Per quattro anni|vivono quasi sempre|soli.", "Poi arriva|il matrimonio,", "e il trasloco|nei quartieri alti.",
            "Che cosa resta|di un paradiso|d'infanzia?", "Questa storia|è in un libro:", "Aracoeli,", "di Elsa Morante.",
            "E tu, a Montesacro,", "qual è il posto|della tua infanzia?",
        ],
        "shots": [
            ("ms2_menenio", None, dict(cx=0.5, cy=0.5, z0=1.0, z1=1.1)),
            ("ms2_bedar", ("venuta",), dict(cx=0.5, cy=0.45, z0=1.16, z1=1.08, grade="warm")),
            ("ms2_coleman", ("gli",), dict(cx=0.42, cy=0.5, z0=1.0, z1=1.12, grade="warm")),
        ],
        "fx": [
            {"type": "note", "from": ("Monte", 1), "lead": -0.3, "to": ("Totetaco.",), "hold": 1.0, "size": 120, "cy": 980,
             "lines": [("Monte Sacro", ("Monte", 1), ("Sacro,", 1), ("chiama",)), ("Totetaco", ("Totetaco.",), ("Totetaco.",))]},
        ],
        "book": {"title": "Aracoeli", "author": "Elsa Morante", "publisher": "Einaudi", "year": "1982", "genre": "Romanzo"},
        "question": "E tu, a Montesacro, qual è il posto della tua infanzia?",
        "credits": [
            "Raccontato con parole nostre da: E. Morante, Aracoeli (Einaudi, 1982)",
            "Foto: indeciso42 (CC BY-SA 4.0), Loco Steve (CC BY-SA 2.0), Enrico Coleman, 1881 (pubblico dominio) · Wikimedia Commons",
            "Voce sintetica (IA) · musica ElevenLabs",
        ],
    },
    "27": {
        "slug": "scritto-qui-aurelio-2-lo-stradone",
        "place": "Valle Aurelia",
        "voice": "au2c", "voice_src": "au2c", "voice_name": "Vindemiatrix", "tscale": 1.0, "vgain": 1.5, "mgain": 0.16, "music": "racconto",
        "hook": "Lenin a Valle Aurelia?",
        "sub": "Dal tavolino di un bar, la storia di un quartiere",
        "small": "Un romanzo di oggi",
        "rev_back": 5, "close_after": "Pecoraro.",
        "story_first": "Lungo",
        "chunks": [
            "Valle Aurelia.", "Lungo lo Stradone|c'è un bar,", "il Porcacci.", "Ogni giorno|ci si siede", "un uomo in pensione,",
            "e guarda.", "Le scale mobili|della metro,", "ferme da mesi.", "Ma il quartiere|ha una storia lunga:",
            "da queste colline|d'argilla,", "per secoli,", "sono usciti|i mattoni di Roma.", "Delle fornaci|resta una ciminiera.",
            "E una leggenda:", "nel 1908,|Lenin sarebbe passato", "da qui,|a Valle dell'Inferno.", "Sarà vero?",
            "Questa storia|è in un libro:", "Lo stradone,", "di Francesco Pecoraro.", "E tu, a Valle Aurelia,",
            "da quale bar|guardi il quartiere?",
        ],
        "shots": [
            ("au2_stazione", None, dict(cx=0.5, cy=0.5, z0=1.0, z1=1.1)),
            ("au2_scala", ("scale",), dict(cx=0.5, cy=0.5, z0=1.1, z1=1.0)),
            ("au2_viadotto", ("Ma",), dict(cx=0.5, cy=0.5, z0=1.0, z1=1.12, grade="warm")),
            ("au2_ciminiera", ("Delle",), dict(cx=0.5, cy=0.4, z0=1.0, z1=1.1, dy=0.03)),
        ],
        "fx": [
            {"type": "neon", "from": ("Porcacci.",), "lead": -0.5, "to": ("guarda.",), "hold": 0.3, "text": "PORCACCI", "cy": 560, "size": 96},
            {"type": "note", "from": ("ferme",), "lead": -0.25, "to": ("mesi.",), "hold": 0.7, "size": 110, "cy": 980,
             "lines": [("Fuori servizio", ("ferme",), ("mesi.",))]},
            {"type": "stamp", "from": ("leggenda:",), "lead": -0.1, "to": ("vero?",), "hold": 0.3, "text": "LEGGENDA?",
             "size": 110, "cy": 470, "deg": -12},
        ],
        "book": {"title": "Lo stradone", "author": "Francesco Pecoraro", "publisher": "Ponte alle Grazie", "year": "2019",
                 "genre": "Romanzo"},
        "question": "E tu, a Valle Aurelia, da quale bar guardi il quartiere?",
        "credits": [
            "Raccontato con parole nostre da: F. Pecoraro, Lo stradone (Ponte alle Grazie, 2019)",
            "Foto: Blackcat (CC BY-SA 4.0), Lalupa, Philatelicus, northernsky7007 (CC BY-SA 3.0) · Wikimedia Commons",
            "Voce sintetica (IA) · musica ElevenLabs",
        ],
    },
    "28": {
        "slug": "scritto-qui-torrino-1-nel-nero-degli-abissi",
        "place": "EUR",
        "voice": "tr1c", "voice_src": "tr1c", "voice_name": "Umbriel", "tscale": 1.0, "vgain": 1.5, "mgain": 0.16, "music": "racconto",
        "hook": "Un tuffo senza saper nuotare?",
        "sub": "All'EUR, nel laghetto gelato di gennaio",
        "small": "Un giallo di oggi",
        "rev_back": 5, "close_after": "Morlupi.",
        "story_first": "È",
        "chunks": [
            "Il laghetto dell'EUR.", "È gennaio,|e l'acqua è gelida.", "La polizia insegue|un uomo in tuta",
            "lungo la pista ciclabile.", "Per scappare,|lui spinge in acqua", "due ragazzine.", "Una torna a galla.",
            "L'altra no.", "Il commissario Ansaldi|si tuffa.", "Ma c'è un problema:", "non sa nuotare.",
            "Da bambino|aveva lasciato", "il corso di nuoto,|per paura.", "Riuscirà a salvarla?", "Questa storia|è in un libro:",
            "Nel nero degli abissi,", "di François Morlupi.", "E tu, all'EUR,", "quante volte hai fatto|il giro del laghetto?",
        ],
        "shots": [
            ("tr_eni", None, dict(cx=0.5, cy=0.5, z0=1.0, z1=1.12, grade="rain")),
            ("tr_cascata", ("polizia",), dict(cx=0.5, cy=0.5, z0=1.08, z1=1.0, grade="rain")),
            ("tr_basso", ("Per",), dict(cx=0.35, cy=0.7, z0=1.35, z1=1.5, grade="rain")),
            ("tr_eni", ("Il", 1), dict(cx=0.55, cy=0.72, z0=1.6, z1=1.45, grade="night")),
        ],
        "fx": [
            {"type": "big", "from": ("non", 0), "lead": -0.1, "to": ("nuotare.",), "hold": 0.5, "text": "non sa nuotare.",
             "size": 150, "color": (255, 236, 230), "line": (196, 52, 40), "flash": ("nuotare.",)},
        ],
        "book": {"title": "Nel nero degli abissi", "author": "François Morlupi", "publisher": "Salani", "year": "2022",
                 "genre": "Giallo"},
        "question": "E tu, all'EUR, quante volte hai fatto il giro del laghetto?",
        "credits": [
            "Raccontato con parole nostre da: F. Morlupi, Nel nero degli abissi (Salani, 2022)",
            "Foto: Blackcat (CC BY-SA 3.0) · Wikimedia Commons",
            "Voce sintetica (IA) · musica ElevenLabs",
        ],
    },
}


# =====================================================================================================
# 12 novembre: linee guida reel «da vicino» e correzioni del revisore (versione 3 dei reel).
# Testi nuovi solo dove il revisore ha trovato frasi non verificate o un finale raccontato.
# =====================================================================================================
def _upd(k, **kw):
    EP[k].update(kw)


# Primavalle 1: si ferma sulla svolta (niente tram); «a due passi da Primavalle» in apertura e nella domanda.
_upd("4", voice="p1v3c", voice_src="p1v3c",
     chunks=["Monte Mario,", "a due passi|da Primavalle.", "Un'osteria|in cima alla salita.", "Ci lavora|un giovane cameriere.",
             "Il padrone|e sua figlia", "si fanno|la guerra.", "Lei è bella,", "e decisa.", "Prima gli parla|di nozze.",
             "Poi glielo|dice chiaro:", "il padre|va eliminato.", "È maggio,", "e piove sempre.", "Lui prende",
             "un attizzatoio|di ferro.", "Ma fuori,", "nel fango,", "una scena|gli spegne la rabbia.", "Che cosa ha visto?",
             "Questa storia|è in un libro:", "Racconti romani,", "di Alberto Moravia.", "E tu, tra Primavalle|e Monte Mario,",
             "hai un'osteria|del cuore?"],
     sub="A Monte Mario, a due passi da Primavalle",
     question="E tu, tra Primavalle e Monte Mario, hai un'osteria del cuore?")
EP["4"]["fx"] = [x for x in EP["4"]["fx"] if x["type"] != "ticket"]
for x in EP["4"]["fx"]:
    if x["type"] == "rain":
        x["to"] = ("rabbia.",)
    if x["type"] == "fog":
        x["clear"] = ("Questa",)

# Centocelle 2: «perde i sensi» non è nelle fonti; la quarta di copertina dice 35 gradi e il rischio di svenire.
_upd("24", voice="ce2v3c", voice_src="ce2v3c",
     chunks=["A due passi|da Centocelle,", "tra la Prenestina|e Portonaccio,", "c'è un lago.", "Il vicequestore|Piersanti Spina",
             "arriva|per un ritrovamento:", "nell'acqua|c'è un uomo, morto.", "È luglio,|e intorno tutti sudano.",
             "Lui, invece,|non sente il caldo.", "Né il freddo.|Né il dolore.", "Sembra un vantaggio.",
             "Ma con trentacinque|gradi", "rischia di svenire.", "Come fa a proteggersi|un investigatore",
             "che non sente il pericolo|nel proprio corpo?", "Questa storia|è in un libro:", "Delitto sul lago,",
             "di Dario Sardelli.", "E tu,|quando hai scoperto|il lago ex Snia?"],
     sub="Il lago ex Snia, a due passi da Centocelle")
for x in EP["24"]["fx"]:
    if x["type"] == "fog":
        x.update({"from": ("rischia",), "full": ("svenire.",), "clear": ("Come",)})

# Torre Angela 2: i temi e i fogli bianchi non risultano; nuovo episodio dalle pagine 3-7 del romanzo (estratto Einaudi).
_upd("25", voice="ta2v3c", voice_src="ta2v3c",
     chunks=["Torre Maura,|via delle Allodole.", "Lei ha ventisei anni,|e fa la bidella", "in una scuola|di borgata.",
             "Una mattina|di settembre,", "sotto un diluvio,", "arriva|un ragazzo fradicio.", "Lei lo crede|uno studente",
             "in ritardo,", "e gli asciuga|gli occhiali.", "Ma è il nuovo|professore di lettere.", "Da quel giorno,",
             "lei comincia|a volergli bene.", "Per quasi|quarant'anni.", "Può bastare un saluto,|ogni mattina?",
             "Questa storia|è in un libro:", "Tanto poco,", "di Marco Lodoli.", "E tu, a Torre Maura,",
             "quale insegnante|ti è rimasto nel cuore?"],
     story_first="Lei", hook="Chi arriva sotto il diluvio?", sub="A Torre Maura, qui vicino a Torre Angela",
     small="Un romanzo del 2024",
     fx=[{"type": "big", "from": ("Per",), "to": ("quarant'anni.",), "lead": -0.15, "hold": 0.5,
          "text": "Per quasi quarant'anni.", "size": 120, "color": (255, 228, 204)}])

# Trieste 2: la domanda finale era tronca; si rifà solo quella e si attacca alla lettura buona.
_upd("23", voice="ts2v3c", voice_src="ts2v3c", hook="Pirandello in via Nomentana?",
     sub="Sulla via Nomentana, al confine del quartiere Trieste")
EP["24"]["tscale"] = 0.95   # lettura lenta (49 s): pause accorciate e voce al 105 %


# ---- immagini: al massimo 8 secondi ciascuna; il nome del luogo in alto solo sulle foto di quel luogo (tag) ----
def _shots(k, plan):
    """plan: (key, start, kw) with kw None = same framing as before for that key; kw may carry tag=..."""
    old = {s[0]: s[2] for s in EP[k]["shots"]}
    EP[k]["shots"] = [(key, st, dict(old.get(key, {})) if kw is None else kw) for key, st, kw in plan]


Z = dict(cx=0.5, cy=0.5, z0=1.0, z1=1.1)
ZO = dict(cx=0.5, cy=0.5, z0=1.1, z1=1.0)

# Torrino 1
_shots("28", [("tr_eni", None, None), ("tr_cascata", ("La",), None), ("tr_basso", ("Per",), None),
              ("tr_parco", ("Il", 1), dict(Z, grade="rain")), ("tr_rose", ("non",), dict(ZO, tag="")),
              ("tr_snow", ("Riuscirà",), dict(Z)), ("tr_aereo", ("Questa",), dict(ZO, tag="EUR"))])
EP["28"]["sub"] = "All'EUR, a due passi dal Torrino"

# Centocelle 1
_shots("3", [("cc_mirti", None, None), ("cc_bar", ("Un",), dict(Z, tag="")),
             ("g_nastro", ("Un", 1), dict(ZO, tag="")), ("cc_nasone", ("I",), None),
             ("g_cornice", ("trova",), dict(cx=0.5, cy=0.5, z0=1.0, z1=1.16, tag="")), ("cc_sfelice", ("Chi",), None),
             ("cc_parco", ("Per",), None), ("cc_metroc", ("Questa",), dict(Z, tag="Centocelle"))])

# Trieste 1
_shots("8", [("ts_tempio", None, None), ("ts_pioppi", ("con",), None), ("ts_nebbia", ("Tra",), None),
             ("ts_lago", ("E",), None), ("ts_priscilla", ("Ma",), dict(EP["8"]["shots"][4][2], tag="")),
             ("ts_boxe", ("vivono",), dict(cx=0.5, cy=0.4, z0=1.0, z1=1.1, tag="Roma, Olimpiadi 1960")),
             ("ts_tramonto", ("E", 1), dict(ZO)), ("ts_parco", ("Questa",), dict(Z))])
EP["8"]["sub"] = "A Villa Ada, sulla Salaria: a due passi dal Trieste"

# Cassia 1 (voce con quattro pause in più: il reel era di 38 s)
_upd("9", voice="cs1p", voice_src="cs1p", sub="A Ponte Milvio, dove comincia la Cassia")
_shots("9", [("cs_torretta", None, None), ("cs_benzina", ("Una",), dict(Z, tag="")),
             ("cs_milvionotte", ("Lui,",), dict(ZO)), ("cs_lampione", ("Poi,",), None),
             ("cs_lucchetti3", ("Così,",), None), ("cs_lucchetti2", ("Da",), None)])

# Pietralata 2 (voce con pause in più: il reel era di 38 s)
_upd("7", voice="pt2p", voice_src="pt2p", sub="A Rebibbia, qui accanto a Pietralata")
_shots("7", [("rb_sign", None, None), ("rb_carcere", ("Zerocalcare",), None), ("rb_capolinea", ("Ma",), None),
             ("rb_bus", ("Intanto",), None), ("pt_pontemammolo", ("Secco,",), dict(Z, tag="Ponte Mammolo")),
             ("g_orologio", ("dodici",), dict(cx=0.5, cy=0.46, z0=1.0, z1=1.12, tag=""))])

# Prati 1
_shots("11", [("pr_piazza", None, None), ("pr_shopping", ("In",), dict(EP["11"]["shots"][1][2], tag="")),
              ("pr_mercato2", ("Nessun",), dict(Z, tag="Mercato dell'Unità")),
              ("pr_cola", ("Ma",), dict(ZO, tag="Via Cola di Rienzo")), ("pr_calz2", ("Pietro",), dict(Z, tag="")),
              ("pr_cola72", ("Questa",), dict(ZO, tag="Via Cola di Rienzo, 1972"))])

# Garbatella 2 e Torre Angela 1: solo pause in più (reel sotto i 40 s)
_upd("2", voice="g2p", voice_src="g2p")
_upd("12", voice="ta1p", voice_src="ta1p")
_shots("8", [("ts_tempio", None, None), ("ts_pioppi", ("con",), None), ("ts_nebbia", ("Tra",), None),
             ("ts_lago", ("setta",), None), ("ts_priscilla", ("Ma",), None),
             ("ts_boxe", ("vivono",), None), ("ts_tramonto", ("temono",), None), ("ts_parco", ("Questa",), None)])
_shots("7", [("rb_sign", None, None), ("rb_carcere", ("Zerocalcare",), None), ("rb_capolinea", ("trovano",), None),
             ("rb_bus", ("Intanto",), None), ("pt_pontemammolo", ("Secco,",), None), ("g_orologio", ("dodici",), None)])
_shots("2", [("iso1", None, None), ("lotto57", ("È",), None), ("chies2", ("Un",), None), ("chies1", ("Mentre",), None),
             ("h4", ("Questa",), dict(Z, tag="Garbatella"))])
_shots("2", [("iso1", None, None), ("lotto57", ("etiope,",), None), ("chies2", ("Un",), None), ("chies1", ("Mentre",), None),
             ("h4", ("Questa",), None)])

# Ostia 1
_shots("20", [("os_spiaggia", None, None), ("g_ombrellone", ("Allora",), dict(cx=0.5, cy=0.55, z0=1.0, z1=1.12, tag="")),
              ("os_spiaggia2", ("Lui",), None), ("os_ambulante", ("Sotto,",), None),
              ("g_ombrellone", ("Ma",), dict(cx=0.6, cy=0.27, z0=1.9, z1=2.2, tag="")),
              ("os_pontile", ("Questa",), dict(ZO, tag="Ostia, il pontile"))])

# Marconi 2: pause accorciate nella domanda (la scheda finale durava 6,7 s)
_upd("22", voice="mc2p", voice_src="mc2p", sub="A Corviale, nello stesso municipio di Marconi")
_shots("22", [("cv_1", None, None), ("cv_scala", ("scala",), dict(cx=0.5, cy=0.5, z0=1.0, z1=1.12, tag="Corviale")),
              ("cv_2", ("Un",), None), ("cv_corridoio", ("Settantaquattro",), dict(ZO, tag="Corviale")),
              ("g_drago", ("La",), dict(cx=0.5, cy=0.5, z0=1.0, z1=1.1, tag="")), ("cv_3", ("Come",), None),
              ("g_drago", ("racconto",), dict(cx=0.55, cy=0.78, z0=1.7, z1=1.9, tag=""))])

# Marconi 1: il cielo di Magliana non porta più il nome del Trullo
_upd("16", sub="Al Trullo, nello stesso municipio di Marconi")
_shots("16", [("mc_nasone", None, None), ("mc_tetti", ("Poi",), dict(EP["16"]["shots"][1][2], tag="")),
              ("mc_tetti2", ("sopra",), dict(Z, tag="")), ("mc_strada", ("Arrivano",), dict(EP["16"]["shots"][2][2], tag="")),
              ("mc_pecore", ("Ma",), dict(ZO, tag="")), ("mc_tetti3", ("Che",), dict(EP["16"]["shots"][3][2], tag=""))])

# Prati 2 (la foto della sartoria si aggiunge dopo)
_shots("14", [("pr_terenzio", None, dict(Z, tag="Prati")), ("pr2_cavour", ("Il",), None),
              ("pr_risorg", ("Delusa,",), dict(ZO, tag="Prati")), ("pr2_giardino", ("lì",), None),
              ("pr2_via", ("Ma",), None), ("pr_palazzo", ("Questa",), dict(Z, tag="Prati"))])
_shots("22", [("cv_1", None, None), ("cv_scala", ("scala",), None), ("cv_2", ("Un",), None),
              ("cv_corridoio", ("Settantaquattro",), None),
              ("g_drago", ("La",), dict(cx=0.5, cy=0.5, z0=1.0, z1=1.1, tag="")), ("cv_3", ("Come",), None),
              ("cv_vista", ("Questa",), dict(ZO, tag="Corviale")),
              ("g_drago", ("racconto",), dict(cx=0.55, cy=0.78, z0=1.7, z1=1.9, tag=""))])

# Primavalle 2: tolti i dettagli dell'interrogatorio che hanno una sola fonte secondaria («strafottente»);
# la domanda «Ma chi è, davvero, il dritto?» resta a schermo 2 secondi (il revisore: spariva dopo mezzo secondo).
_c = EP["5"]["chunks"]
_i = _c.index("Poi c'è un furto.")
EP["5"]["chunks"] = _c[:_i] + ["Poi c'è un furto,", "e arriva la polizia."] + _c[_i + 4:]
_upd("5", voice="p2v3c", voice_src="p2v3c")
for x in EP["5"]["fx"]:
    if x["type"] == "file":
        x.update(rows=[("FATTO", "un furto", ("furto,",)), ("ARRIVA", "la polizia", ("polizia.",))], to=("polizia.",))
    if x["type"] == "big":
        x["hold"] = 2.0

# Centocelle 2
_shots("24", [("ce2_ingresso", None, dict(cx=0.5, cy=0.42, z0=1.0, z1=1.1, tag="Lago ex Snia")), ("ce2_lago", ("Il",), None),
              ("ce2_lago2", ("luglio,",), None), ("ce2_bullicante", ("Lui,",), None),
              ("ce2_l3", ("Sembra",), dict(Z, grade="warm", tag="Lago ex Snia")),
              ("ce2_l7", ("Come",), dict(ZO, tag="Lago ex Snia")), ("ce2_l8", ("Questa",), dict(Z, tag="Lago ex Snia"))])

# Primavalle 2
_shots("5", [("pv_borromeo", None, None), ("g_pianerottolo", ("pianerottolo,",), dict(cx=0.5, cy=0.5, z0=1.0, z1=1.08, tag="")),
             ("pv_palme", ("Di", 1), None), ("pv_casa", ("Ogni",), None), ("pv_clemente", ("Muri",), None),
             ("g_pianerottolo", ("Poi",), dict(cx=0.23, cy=0.5, z0=1.9, z1=2.1, grade="night", tag="")),
             ("pv_angolo", ("Ma",), dict(ZO, tag="Primavalle")), ("pv_prim2", ("Questa",), dict(Z, tag="Primavalle"))])

# Primavalle 1 (voce nuova)
_shots("4", [("pv_vista", None, dict(cx=0.55, cy=0.5, z0=1.0, z1=1.1, tag="Monte Mario")),
             ("pv_caffi2", ("Un'osteria",), dict(EP["4"]["shots"][0][2], tag="Monte Mario, dipinto del 1857")),
             ("pv_cupola", ("Il",), dict(EP["4"]["shots"][1][2], tag="Monte Mario")),
             ("pv_osserv", ("Prima",), dict(EP["4"]["shots"][2][2], grade=None, tag="Monte Mario")),
             ("pv_caffi3", ("maggio,",), dict(EP["4"]["shots"][3][2], tag="Monte Mario, dipinto del 1857")),
             ("pv_sentiero", ("Ma",), dict(ZO, grade="rain", tag="")),
             ("pv_giallo", ("Questa",), dict(Z, tag="Primavalle"))])

# Cassia 2
_upd("15", sub="A Saxa Rubra, tra la Flaminia e la Cassia")
_shots("15", [("cs2_saxa", None, None), ("cs2_tg", ("Giovanni",), dict(Z, tag="")),
              ("cs2_studio2", ("Anni",), dict(cx=0.5, cy=0.45, z0=1.0, z1=1.1, tag="")), ("g_lettere", ("Ci",), dict(Z, tag="")),
              ("cs2_flaminia", ("Raccontano",), dict(EP["15"]["shots"][1][2], tag="Grottarossa")),
              ("cs2_tufo", ("Chi",), None), ("cs2_stazione", ("Questa",), dict(Z, tag="Saxa Rubra"))])

# Montesacro 1: niente cartello «piazza Monte Baldo» su piazza Sempione; attaccapanni disegnati al posto di Ponte Nomentano
_shots("19", [("ms_sempione", None, None), ("ms_aereo", ("Nella",), dict(Z, tag="Montesacro")),
              ("ms_villini", ("Dovevano",), None), ("g_aula", ("squadra",), dict(cx=0.5, cy=0.6, z0=1.0, z1=1.1, tag="")),
              ("g_attaccapanni", ("Poi",), dict(cx=0.5, cy=0.42, z0=1.0, z1=1.12, tag="")),
              ("ms_ponte", ("Che",), dict(EP["19"]["shots"][2][2], tag="Montesacro")),
              ("ms_angeli", ("Questa",), dict(Z, tag="Montesacro"))])
for x in EP["19"]["fx"]:
    if x["type"] == "sign":
        x["sub"] = "di Montesacro"

# Pietralata 1: il monumento del Verano non è a Pietralata; ora lo dice l'etichetta
_shots("6", [("pt_smext2", None, dict(Z, tag="Pietralata")),
             ("pt_verano", ("Una",), dict(EP["6"]["shots"][0][2], tag="Verano, ai morti del 1943")),
             ("pt_smichele", ("finiscono",), None), ("pt_2007", ("vecchio",), dict(ZO, tag="Pietralata")),
             ("pt_gatta", ("gatta,",), dict(cx=0.5, cy=0.45, z0=1.0, z1=1.1, tag="")),
             ("pt_pallotti", ("Poi",), dict(Z, tag="Pietralata")),
             ("pt_aniene", ("Ma",), dict(ZO, grade="night", tag="")), ("pt_metroB", ("Questa",), dict(Z, tag="Pietralata"))])

# Monteverde 1: Ponte Sisto vero; la vecchia foto del Tevere resta solo su «bagni nel Tevere», senza nome di luogo
_shots("10", [("mv_madonnella", None, None), ("mv_tevere", ("Riccetto",), dict(EP["10"]["shots"][1][2], tag="")),
              ("mv_sisto", ("Ma",), dict(cx=0.5, cy=0.5, z0=1.0, z1=1.1, tag="Ponte Sisto")),
              ("mv_pontebianco", ("Vive",), dict(EP["10"]["shots"][2][2], tag="Monteverde")),
              ("g_crollo", ("scuola", 1), dict(cx=0.5, cy=0.45, z0=1.0, z1=1.12, tag="")), ("mv_rondine2", ("cresce",), None)])

# Torre Angela 1
_upd("12", sub="A Tor Bella Monaca, accanto a Torre Angela")
_shots("12", [("ta_palazzi", None, None), ("ta_1988", ("Ma",), dict(Z, tag="Tor Bella Monaca, 1988")),
              ("ta_strada", ("Poi",), None), ("ta_notte", ("Suo",), None),
              ("ta_1988b", ("Cattivi",), dict(ZO, tag="Tor Bella Monaca, 1988")),
              ("ta_chiesa", ("Questa",), dict(Z, tag="Tor Bella Monaca"))])

# Monteverde 2
_shots("13", [("mv2_villa", None, None), ("mv2_circonv", ("Qui",), dict(Z, tag="Monteverde")),
              ("mv2_strada", ("guidarli",), None), ("mv2_traffico", ("paura",), dict(ZO, tag="")),
              ("mv2_notte", ("Poi",), None), ("mv2_trasf", ("Pochi",), dict(Z, grade="night", tag="Monteverde")),
              ("mv2_academy", ("Questa",), dict(ZO, tag="Monteverde Vecchio"))])

# Cinecittà 1: la foto di via del Quadraro è del 1982 e ora lo dice; niente seppia
_upd("18", sub="Al Quadraro, a due passi da Cinecittà")
_shots("18", [("cc_quadraro", None, dict(EP["18"]["shots"][0][2], grade=None, tag="Via del Quadraro, foto del 1982")),
              ("cc_cinema", ("lavora",), dict(EP["18"]["shots"][1][2], tag="")),
              ("cc_quercia", ("Nel",), dict(Z, tag="Quadraro")), ("cc_palazzo", ("Così,",), dict(ZO, tag="Quadraro")),
              ("cc_cantiere", ("Intanto,",), None), ("cc_foro", ("giorno",), None),
              ("cc_tramonto", ("Questa",), dict(Z, tag="Quadraro"))])

# Cinecittà 2
_shots("21", [("cc2_ingresso", None, None), ("cc2_teatro", ("Qui",), None),
              ("cc2_refugees", ("Ines", 1), dict(cx=0.5, cy=0.5, z0=1.0, z1=1.1, tag="Roma, 1946")),
              ("cc2_miranda", ("Simone,", 1), dict(ZO, tag="")), ("cc2_posa", ("Nasce",), None),
              ("cc_set", ("Questa",), dict(Z, tag="Cinecittà"))])

# Trieste 2
_shots("23", [("ts2_1920", None, None), ("ts2_lib", ("Un",), dict(Z, tag="")),
              ("ts2_torlonia", ("Si",), dict(EP["23"]["shots"][1][2], tag="Via Nomentana")),
              ("g_libro", ("Arriva",), dict(Z, tag="")), ("g_libro", ("interrompe,",), dict(cx=0.3, cy=0.5, z0=1.6, z1=1.8, tag="")),
              ("ts2_porta", ("Come",), dict(EP["23"]["shots"][2][2], tag="Porta Pia")),
              ("ts2_lib2", ("Questa",), dict(ZO, tag=""))])

# Torre Angela 2
_shots("25", [("tm_metro", None, None), ("tm_corridoio", ("Lei",), dict(Z, tag="")),
              ("g_pioggia", ("Una",), dict(cx=0.5, cy=0.55, z0=1.0, z1=1.1, tag="")),
              ("tm_occhiali", ("Lei", 1), dict(ZO, tag="")), ("tm_torre", ("Ma",), dict(Z, tag="Torre Maura")),
              ("tm_binario", ("Per",), None), ("g_pioggia", ("Questa",), dict(cx=0.5, cy=0.52, z0=1.7, z1=1.85, tag=""))])
EP["23"]["tail"] = 2.3


# ---- crediti delle immagini ricavati dalle schede lette (dl/chosen.json), raggruppati per licenza ----
def _who(a):
    import re as _re
    a = a or "autore non indicato"
    if a.startswith("FOTO:Fortepan"):
        m = _re.search(r"Donor: ([^.]+?)( archive|\.|$)", a)
        return "Fortepan" + (" / " + m.group(1).strip() if m else "")
    m = _re.match(r"No machine-readable author provided\. (.+?) assumed", a)
    if m:
        return m.group(1)
    m = _re.match(r"Original uploader was (.+?) at ", a)
    if m:
        return m.group(1)
    if a.startswith("Unknown author"):
        return "autore sconosciuto"
    a = _re.sub(r"^it:", "", a)
    a = _re.sub(r"\s*\(talk\)", "", a)
    a = _re.sub(r", post-processed by .*", "", a)
    a = _re.sub(r" from [A-Z][^,]*(, [A-Z].*)?$", "", a)
    return a.strip()


def _lic(x):
    x = (x or "").strip()
    return "pubblico dominio" if x.lower().startswith("public domain") or x.upper().startswith("PD") else x


def photo_credits(k):
    import json as _json
    ch = _json.load(open("/home/claude/scritto-qui/dl/chosen.json"))
    groups, graphic = {}, False
    for key, _, _ in EP[k]["shots"]:
        if key.startswith("g_"):
            graphic = True
            continue
        c = ch.get(key, {})
        who = _who(c.get("artist") or c.get("author"))
        lic = _lic(c.get("lic") or c.get("license"))
        groups.setdefault(lic, [])
        if who not in groups[lic]:
            groups[lic].append(who)
    parts = [", ".join(v) + f" ({lic})" for lic, v in groups.items()]
    txt = "Foto: " + "; ".join(parts) + " · Wikimedia Commons"
    if graphic:
        txt += " · disegni: Scritto qui"
    return txt


def _apply_credits():
    for k in EP:
        if EP[k].get("ending", "v3") != "v3":
            continue
        try:
            line = photo_credits(k)
        except Exception:  # noqa: BLE001
            continue
        cr = EP[k].setdefault("_credits0", list(EP[k]["credits"]))   # the original lines, so repeated calls stay identical
        rest = [c for c in cr[1:] if c.startswith("Voce")]
        if len(line) > 110:  # two lines, split at a licence group
            cut = line.rfind("; ", 0, 110)
            cut = cut if cut > 0 else line.rfind(", ", 0, 110)
            line = [line[:cut + 1], line[cut + 2:]]
        else:
            line = [line]
        EP[k]["credits"] = [cr[0]] + line + rest



_apply_credits()

# Prati 2: la bottega della sarta
_shots("14", [("pr_terenzio", None, None), ("pr2_cavour", ("Il",), None), ("pr_risorg", ("Delusa,",), None),
              ("pr_sarta", ("ritrova",), dict(cx=0.5, cy=0.45, z0=1.0, z1=1.1, tag="")), ("pr2_giardino", ("lì",), None),
              ("pr2_via", ("Ma",), None), ("pr_palazzo", ("Questa",), None)])

# Aurelio 1
_shots("17", [("au_filobus", None, None), ("au_giustizia", ("A", 1), dict(Z, tag="")),
              ("au_gianicolo", ("Ma",), None), ("au_aurelia", ("svolta",), None),
              ("au_prato", ("corre",), dict(Z, tag="")), ("au_bosco", ("Si",), dict(EP["17"]["shots"][3][2], tag="")),
              ("au_fiori", ("passeggeri",), dict(ZO, tag="")), ("au_arco", ("Questa",), dict(Z, tag="Aurelia Antica"))])

# Montesacro 2
_shots("26", [("ms2_menenio", None, None), ("ms2_bedar", ("venuta",), dict(EP["26"]["shots"][1][2], tag="Andalusia")),
              ("ms2_cassatt", ("Lei", 1), dict(cx=0.5, cy=0.4, z0=1.0, z1=1.1, tag="")),
              ("ms2_coleman", ("E",), dict(EP["26"]["shots"][2][2], tag="Monte Sacro, 1881")),
              ("ms2_cassatt2", ("Per",), dict(cx=0.5, cy=0.45, z0=1.0, z1=1.1, tag="")),
              ("ms2_parioli", ("Poi",), dict(ZO, tag="Parioli")),
              ("ms2_aniene", ("Questa",), dict(Z, tag="Monte Sacro"))])

# Aurelio 2
_shots("27", [("au2_stazione", None, None), ("au2_finestra", ("Ogni",), dict(Z, tag="Valle Aurelia")),
              ("au2_scala", ("Le",), None), ("au2_viadotto", ("Ma",), None), ("au2_ciminiera", ("Delle",), None),
              ("au2_lenin", ("nel",), dict(cx=0.5, cy=0.4, z0=1.0, z1=1.1, tag="")),
              ("au2_strada", ("Sarà",), dict(ZO, tag="Valle Aurelia"))])
_apply_credits()

# Garbatella 1: il portone (nel libro: via Anna Maria Taigi, pp. 83-87) al posto della fontanella
_shots("1", [("cro1", None, None), ("case46", ("ragazzo",), dict(Z, tag="Garbatella")),
             ("g1_portone", ("L'ha",), dict(cx=0.3, cy=0.78, z0=1.0, z1=1.18, tag="Garbatella")),
             ("logg", ("Quel",), None), ("carlotta", ("Quando",), None),
             ("g1_scala", ("Comincia",), dict(cx=0.55, cy=0.5, z0=1.0, z1=1.06, tag="Garbatella"))])
_apply_credits()
for x in EP["7"]["fx"]:
    if x["type"] == "countdown":   # finisce prima dell'orologio disegnato su «In dodici ore»
        x.update(to=("l'amico.",), hold=0.2)
EP["19"]["sub"] = "A Montesacro, nel 1943: gli allievi ufficiali in una scuola"
EP["10"]["shots"] = [(k, s, dict(kw, tag="") if k == "mv_rondine2" else kw) for k, s, kw in EP["10"]["shots"]]

# etichette: il nome del luogo solo sulle foto di quel luogo
def _retag(k, **tags):
    EP[k]["shots"] = [(key, st, dict(kw, tag=tags[key]) if key in tags else kw) for key, st, kw in EP[k]["shots"]]


_retag("7", rb_bus="Ponte Mammolo")
_retag("15", cs2_tufo="")
_retag("17", au_filobus="")
_retag("18", cc_cantiere="Cinecittà", cc_foro="Cinecittà")
_apply_credits()

# Puntate 3 e 4 (dal 13 novembre)
exec(open("/home/claude/scritto-qui/scripts/episodes2.py").read())
_apply_credits()

# Puntate del 17 novembre confermate e non ancora nel pacco (19/12, Scritto qui su HyperFrames)
exec(open("/home/claude/scritto-qui/scripts/episodes5.py").read())
_apply_credits()
