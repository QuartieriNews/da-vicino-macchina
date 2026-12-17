"""Chi era?, formato 3 (linee guida del 12 novembre 2026), per le puntate corrette dopo la revisione e per quelle nuove.

Ogni puntata: aggancio (immagine più forte + zona + frase, anche copertina), targa sopra la mappa della via vera con la zona,
un solo episodio con immagini al massimo di 8 secondi, chiusura sul luogo con la domanda scritta, coda di 3 secondi.
I crediti delle immagini già usate vengono dalle puntate precedenti (stesso file di Commons, stesso credito).
"""
import re
import sys
import unicodedata

sys.path.insert(0, "/home/claude/davicino/v3")
from texts3 import T3, HOOK, ASK, FONTI  # noqa: E402

ROOT = "/home/claude/davicino"
SFX = f"{ROOT}/data/sfx"
AUTO = {"under_db": -14.0, "end_db": -7.0, "keep": 0.4}
OSM = "© OpenStreetMap"


def norm(w):
    w = unicodedata.normalize("NFD", w.lower())
    w = "".join(c for c in w if unicodedata.category(c) != "Mn")
    return re.sub(r"[^\w]", "", w)


def C(slug, phrase):
    """Appiglio [parola, n] per la frase indicata: la parola intera del testo che contiene l'inizio della frase, e quante volte
    compare (normalizzata) fino a lì. Così «elenco» trova «l'elenco» e «Aracoeli.» trova «all'Aracoeli.»."""
    text = re.sub(r"\s+", " ", T3[slug]).strip()
    i = text.find(phrase)
    if i < 0:
        raise SystemExit(f"{slug}: frase non trovata: {phrase}")
    toks, pos = [], 0
    for t in text.split(" "):
        toks.append((pos, t))
        pos += len(t) + 1
    k = max(j for j, (p, t) in enumerate(toks) if p <= i)
    word = toks[k][1]
    n = sum(1 for p, t in toks[:k + 1] if norm(t) == norm(word))
    return [word, n]


def sfx(name, cue, gain, offset=0.0, **kw):
    return dict(file=f"{SFX}/{name}.wav", cue=cue, gain_db=gain, offset=offset, **kw)


def plaque(slug, phrase, zone, **kw):
    return dict(type="plaque", cue=C(slug, phrase), file=f"{ROOT}/data/maps/{slug}.png", zone=zone, credit=OSM, **kw)


def closing(slug, phrase, q_phrase, **kw):
    c = dict(cue=C(slug, phrase), question=ASK[slug], q_cue=C(slug, q_phrase))
    if "img" not in kw and "file" not in kw:
        c.update(file=f"{ROOT}/data/maps/{slug}.png", credit=OSM, zoom=(1.18, 1.12))
    c.update(kw)
    return c


V3 = {}

# ---------------------------------------------------------------- Prati 1 · via Cola di Rienzo
s = "prati"
V3[s] = dict(
    zone="Prati", subs_from=C(s, "È via"),
    hook3={"img": "File:Campidoglio - Cola di Rienzo 1260047.JPG", "credit": "Monumento di G. Masini, 1887 · foto Lalupa, CC BY-SA 3.0",
           "zoom": (1.0, 1.07), "from": (0.5, 0.33), "to": (0.5, 0.28), "dark": 0.30},
    scenes=[
        plaque(s, "È via", "Prati · Municipio I"),
        {"type": "print", "cue": C(s, "Nicola di"), "img": "File:Cola di Rienzo tribuno di Roma.jpg", "credit": "Ritratto inciso · pubblico dominio", "zoom": [1.0, 1.07],
         "namecard": {"title": "Cola di Rienzo", "sub": "tribuno di Roma · 1313–1354", "cue": C(s, "nasce")}},
        {"type": "photo", "cue": C(s, "Diventa"), "img": "File:Bronce de Vespasiano.jpg", "credit": "Lex de imperio Vespasiani · foto Paulusgreat, pubblico dominio",
         "zoom": [1.05, 1.16], "from": [0.5, 0.30], "to": [0.5, 0.52], "dark": 0.1,
         "chip": {"text": "Le iscrizioni antiche, la sua passione", "cue": C(s, "iscrizioni")}},
        {"type": "print", "cue": C(s, "Nel 1347"), "img": "File:Cola di Rienzo brings the new constitution to the Romans.jpg", "credit": "Hermann Vogel · pubblico dominio",
         "zoom": [1.0, 1.07], "chip": {"text": "1347 · tribuno di Roma", "cue": C(s, "tribuno.")}},
        {"type": "date", "cue": C(s, "Cacciato,"), "big": "IN FUGA", "small": ["travestito da frate"]},
        {"type": "print", "cue": C(s, "Quando torna"), "img": "File:Giovanni Battista Piranesi, Piazza del Campidoglio, 1774, KKSgb9860-111, Statens Museum for Kunst.jpg",
         "credit": "G. B. Piranesi, 1774 · pubblico dominio", "maxw": 1000, "crop": [0.03, 0.04, 0.97, 0.96], "zoom": [1.0, 1.06],
         "fx": {"kind": "fire", "cue": C(s, "rivolta")}, "chip": {"text": "1354 · il Campidoglio in rivolta", "cue": C(s, "rivolta")}},
        {"type": "photo", "cue": C(s, "Prova"), "img": "File:Campidoglio - Cola di Rienzo 1260047.JPG", "zoom": [1.14, 1.04], "from": [0.5, 0.30], "to": [0.5, 0.26], "dark": 0.1,
         "chip": {"text": "Ucciso al Campidoglio: qui oggi c'è il suo monumento", "cue": C(s, "riconoscono")}},
        {"type": "date", "cue": C(s, "Nel 1911"), "big": "1911", "small": ["la strada principale", "del nuovo rione Prati"]},
        {"type": "photo", "cue": C(s, "principale del"), "file": f"{ROOT}/data/maps/prati.png", "credit": OSM, "zoom": [1.25, 1.32], "chip": {"text": "Via Cola di Rienzo", "cue": C(s, "principale del")}},
    ],
    closing=closing(s, "oggi una delle", "E tu, che", img="File:Mercato dell' Unità - Via Cola di Rienzo - Roma.jpg", credit="Foto Jordiferrer · CC BY-SA 4.0",
                    zoom=(1.12, 1.0), chip="Via Cola di Rienzo, oggi"),
    sfx=[sfx("riot", "rivolta", -12, -0.3, dur=5.5, fade_out=1.5)],
    music="medievale_a",
)

# ---------------------------------------------------------------- Prati 2 · via Pietro della Valle
s = "prati_2"
V3[s] = dict(
    zone="Prati", subs_from=C(s, "È via"),
    hook3={"img": "File:Sitti Maani Gioerida della Valle.jpg", "zoom": (1.0, 1.06), "from": (0.5, 0.35), "to": (0.5, 0.32), "dark": 0.32},
    scenes=[
        plaque(s, "È via", "Prati · Municipio I"),
        {"type": "print", "cue": C(s, "Un nobile"), "img": "File:Pietro Della Valle.jpg", "namecard": {"title": "Pietro Della Valle", "sub": "viaggiatore · 1586–1652", "cue": C(s, "nobile")}},
        {"type": "print", "cue": C(s, "Nel 1614"), "img": "File:Pietro della Valle Reißbeschreibung.jpg", "chip": {"text": "1614 · parte per l'Oriente", "cue": C(s, "parte")}},
        {"type": "print", "cue": C(s, "Costantinopoli,"), "img": "File:Carte du voyage du sieur Daulier Deslandes en Perse (1661).jpg", "credit": "André Daulier Deslandes · pubblico dominio",
         "chip": {"text": "La strada per l'Oriente, in una carta del Seicento", "cue": C(s, "Costantinopoli,")}},
        {"type": "print", "cue": C(s, "A Baghdad"), "img": "File:Sitti Maani Gioerida della Valle.jpg", "zoom": [1.04, 1.0], "namecard": {"title": "Sitti Maani", "sub": "sposata a Baghdad", "cue": C(s, "Sitti")}},
        {"type": "photo", "cue": C(s, "A Persepoli"), "img": "File:Copper engraving of Persepolis.jpg", "chip": {"text": "Il primo europeo a descrivere il cuneiforme", "cue": C(s, "primo")}},
        {"type": "print", "cue": C(s, "Poi Maani"), "img": "File:Pietro della Valle - Voyages de Pietro della Valle.jpg", "chip": {"text": "Pietro e Maani", "cue": C(s, "Maani muore")}},
        {"type": "photo", "cue": C(s, "fino a Roma"), "img": "File:Santa Maria in Aracoeli Rome interior.jpg", "chip": {"text": "Santa Maria in Aracoeli, Roma", "cue": C(s, "all'Aracoeli.")}},
        {"type": "photo", "cue": C(s, "Dall'Oriente"), "img": "File:Turkish Angora cat.jpg", "chip": {"text": "Il gatto d'Angora", "cue": C(s, "gatti")}},
    ],
    closing=closing(s, "E tu, ne", "E tu, ne"),
    sfx=[sfx("caravan", C(s, "parte"), -15, -0.2, dur=4.0, fade_out=1.2), sfx("quill", C(s, "copia"), -13, 0.0), sfx("bells_n", C(s, "all'Aracoeli."), -16, 0.0, dur=4.0, fade_out=1.5)],
    music="rinasc_1",
)

# ---------------------------------------------------------------- Montesacro 2 · via Jacopo Sannazzaro
s = "montesacro_2"
V3[s] = dict(
    zone="Montesacro", subs_from=C(s, "È via"),
    hook3={"img": "File:Tomba sannazaro, view.JPG", "zoom": (1.0, 1.06), "dark": 0.28},
    scenes=[
        plaque(s, "È via", "Monte Sacro · Municipio III"),
        {"type": "print", "cue": C(s, "Jacopo Sannazaro nasce"), "img": "File:Titian (c. 1488-Venice 1576) - Portrait of Jacopo Sannazaro (1458-1530) - RCIN 407190 - Royal Collection.jpg",
         "namecard": {"title": "Jacopo Sannazaro", "sub": "poeta · 1457–1530", "cue": C(s, "nasce")}},
        {"type": "photo", "cue": C(s, "Alla corte"), "img": "File:Nicolas Poussin - Et in Arcadia ego (deuxième version).jpg", "chip": {"text": "L'Arcadia: pastori, boschi e malinconia", "cue": C(s, "pastori")}},
        {"type": "date", "cue": C(s, "costretto"), "big": "1501", "small": ["in esilio in Francia", "con il suo re"]},
        {"type": "photo", "cue": C(s, "esilio."), "img": "File:Iacopo sannazzaro, arcadia, per sigismondo mayr, napoli 1504 (na., bibl. nazionale).jpg",
         "chip": {"text": "Arcadia, Napoli 1504: stampata a sua insaputa", "cue": C(s, "stampano")}},
        {"type": "photo", "cue": C(s, "diventa uno"), "img": "File:Arcadia. - Upper cover (c64b10).jpg", "credit": "Legatura di Pierre Roffet, XVI secolo · CC0", "zoom": [1.0, 1.06],
         "chip": {"text": "Una copia dell'Arcadia, rilegata nel Cinquecento", "cue": C(s, "diventa uno")}},
        {"type": "photo", "cue": C(s, "Tornato"), "img": "File:Chiesa di Santa Maria del Parto a Mergellina 2.JPG", "chip": {"text": "Santa Maria del Parto, Mergellina", "cue": C(s, "Mergellina")}},
        {"type": "photo", "cue": C(s, "Sulla sua tomba"), "img": "File:Tomba sannazaro, view.JPG", "zoom": [1.12, 1.0], "chip": {"text": "La tomba, con Apollo e Minerva", "cue": C(s, "Apollo")}},
        {"type": "print", "cue": C(s, "Nel Settecento"), "img": "File:Tomba sannazaro, minerva (giuditta) dell'ammannati.jpg", "chip": {"text": "Sotto Minerva, il nome IUDITH", "cue": C(s, "Giuditta.")}},
    ],
    closing=closing(s, "E tu, in", "E tu, in"),
    sfx=[sfx("pasture", C(s, "pastori"), -18, -0.3, dur=4.5, fade_out=1.5), sfx("bells_n", C(s, "Mergellina"), -17, 0.0, dur=3.5, fade_out=1.5)],
    music="rinasc_3",
)

# ---------------------------------------------------------------- Pietralata 1 · via Galla Placidia (Casal Bruciato)
s = "pietralata"
V3[s] = dict(
    zone="Casal Bruciato", subs_from=C(s, "È via"),
    hook3={"img": "File:Athaulf's Vermählung mit Placidia - Oscar Pletsch, 1855 - Die deutsche Geschichte in Bildern, 1862.jpg", "zoom": (1.0, 1.06), "dark": 0.30},
    scenes=[
        plaque(s, "È via", "Casal Bruciato · Municipio IV"),
        {"type": "coin", "cue": C(s, "Figlia"), "img": "File:GallaPlacidia.JPG", "circle": None, "namecard": {"title": "Galla Placidia", "sub": "imperatrice · 390 circa–450", "cue": C(s, "nasce")}},
        {"type": "photo", "cue": C(s, "Nel 410"), "img": "File:Visigoths sack Rome.jpg", "chip": {"text": "410 · i Visigoti saccheggiano Roma", "cue": C(s, "saccheggiano")}},
        {"type": "print", "cue": C(s, "Poi il re"), "img": "File:Ataúlfo by Raimundo Madrazo.jpg", "credit": "Raimundo de Madrazo · pubblico dominio", "namecard": {"title": "Ataulfo", "sub": "re dei Visigoti", "cue": C(s, "Ataulfo")}},
        {"type": "print", "cue": C(s, "si veste"), "img": "File:Athaulf's Vermählung mit Placidia - Oscar Pletsch, 1855 - Die deutsche Geschichte in Bildern, 1862.jpg",
         "chip": {"text": "414 · le nozze con Ataulfo, a Narbona", "cue": C(s, "sposa:")}},
        {"type": "print", "cue": C(s, "Rimasta"), "img": "File:Hermann Knackfuß - Galla Placidia with Alarich.jpg", "chip": {"text": "Riconsegnata ai Romani in cambio di grano", "cue": C(s, "grano.")}},
        {"type": "coin", "cue": C(s, "Sposa il"), "img": "File:GallaPlacidia.JPG", "circle": None, "chip": {"text": "«Galla Placidia Augusta», su un medaglione d'oro", "cue": C(s, "Augusta.")}},
        {"type": "coin", "cue": C(s, "E quando"), "img": "File:Gold Solidus of Valentinian III, 426-430.jpg", "circle": None, "chip": {"text": "Il figlio, Valentiniano III", "cue": C(s, "trono")}},
    ],
    closing=closing(s, "E tu, secondo", "E tu, secondo"),
    sfx=[sfx("fire_n", C(s, "saccheggiano"), -15, -0.2, dur=4.0, fade_out=1.5)],
    music="antica_1",
)

# ---------------------------------------------------------------- Pietralata 2 · via Mozart (Tiburtino III)
s = "pietralata_2"
V3[s] = dict(
    zone="Tiburtino III", subs_from=C(s, "È via"),
    hook3={"img": "File:Portrait of Wolfgang Amadeus Mozart at the age of 13 in Verona, 1770.jpg", "zoom": (1.0, 1.06), "from": (0.5, 0.36), "dark": 0.30},
    display=[["Tiburtino", "Terzo", "III"]],
    scenes=[
        plaque(s, "musica segreta", "Tiburtino III · Municipio IV"),
        {"type": "print", "cue": C(s, "Wolfgang"), "img": "File:Wolfgang Amadé Mozart as a Boy.jpg", "namecard": {"title": "Mozart", "sub": "compositore · 1756–1791", "cue": C(s, "nasce")}},
        {"type": "photo", "cue": C(s, "A cinque"), "img": "File:Leopold Mozart and His Children Maria Anna and Wolfgang Giving a Concert in Paris MET DP872110.jpg", "chip": {"text": "In concerto con il padre e la sorella", "cue": C(s, "suona")}},
        {"type": "print", "cue": C(s, "Nell'aprile"), "img": "File:Portrait of Wolfgang Amadeus Mozart at the age of 13 in Verona, 1770.jpg", "zoom": [1.12, 1.02], "from": [0.5, 0.36],
         "chip": {"text": "1770 · il viaggio in Italia: ritratto a Verona", "cue": C(s, "1770")}},
        {"type": "photo", "cue": C(s, "Nella Cappella"), "img": "File:Roma interno della Cappella Sistina nel Vaticano.jpg", "chip": {"text": "La Cappella Sistina", "cue": C(s, "Sistina")}},
        {"type": "photo", "cue": C(s, "un brano"), "img": "File:Miserere a 5.e voci - del secondo tuono - Della Capella Pontificia - Di D. Gregorio Allegri Romano - Il Choro risponda Salmegiando vocalmente nella corda di Gesolreut - btv1b108761243 (01 of 12).jpg",
         "chip": {"text": "Il Miserere di Allegri: copiarlo era vietato", "cue": C(s, "vieta")}},
        {"type": "photo", "cue": C(s, "Mozart torna"), "img": "File:Miserere a 5.e voci - del secondo tuono - Della Capella Pontificia - Di D. Gregorio Allegri Romano - Il Choro risponda Salmegiando vocalmente nella corda di Gesolreut - btv1b108761243 (02 of 12).jpg",
         "zoom": [1.08, 1.0], "chip": {"text": "Trascritto a memoria dopo due ascolti", "cue": C(s, "memoria,")}},
        {"type": "photo", "cue": C(s, "Qualche mese"), "img": "File:Mozart Bologna portrait copy.jpg", "chip": {"text": "La croce dello Speron d'oro, nel ritratto del 1777", "cue": C(s, "Speron")}},
    ],
    closing=closing(s, "E tu, che", "E tu, che"),
    sfx=[sfx("harpsichord", C(s, "compone"), -16, 0.0), sfx("choir", C(s, "Miserere"), -14, -0.3, dur=6.0, fade_out=2.0), sfx("quill", C(s, "trascrive"), -13, 0.0)],
    music="otto_2",
)

# ---------------------------------------------------------------- Centocelle 2 · via Domenico Panaroli
s = "centocelle_2"
V3[s] = dict(
    zone="Centocelle", subs_from=C(s, "È via"),
    hook3={"img": "File:Christoffer Wilhelm Eckersberg - View of the interior of the Colosseum - Google Art Project.jpg", "zoom": (1.0, 1.06), "dark": 0.30},
    scenes=[
        plaque(s, "È via", "Centocelle · Municipio V"),
        {"type": "photo", "cue": C(s, "Un medico"), "img": "File:Sant'ivo alla sapienza, cortile 02.JPG", "chip": {"text": "La Sapienza, l'università di Roma", "cue": C(s, "medico")}},
        {"type": "print", "cue": C(s, "Papa Innocenzo"), "img": "File:Retrato del Papa Inocencio X. Roma, by Diego Velázquez.jpg", "namecard": {"title": "Innocenzo X", "sub": "ritratto di Velázquez", "cue": C(s, "Innocenzo")}},
        {"type": "photo", "cue": C(s, "Ma oggi"), "img": "File:Colosseopiranesi.jpg", "chip": {"text": "Il Colosseo inciso da Piranesi", "cue": C(s, "minore.")}},
        {"type": "print", "cue": C(s, "Nel 1643"), "img": "File:Peracvestigi157517.jpg", "credit": "Étienne Dupérac, 1575 · pubblico dominio", "chip": {"text": "Il Colosseo nel Cinquecento, inciso da Dupérac", "cue": C(s, "Nel 1643")}},
        {"type": "photo", "cue": C(s, "sotto le arcate"), "img": "File:Christoffer Wilhelm Eckersberg - View of the interior of the Colosseum - Google Art Project.jpg", "zoom": [1.1, 1.0],
         "chip": {"text": "Il Colosseo invaso dalle piante, in un dipinto del 1815", "cue": C(s, "vegetazione.")}},
        {"type": "photo", "cue": C(s, "Panaroli lo"), "img": "File:Eckersberg, CW - Et parti af det indre af Colosseum - 1816.jpg", "chip": {"text": "1643 · Panaroli elenca le piante del Colosseo", "cue": C(s, "elenco")}},
        {"type": "print", "cue": C(s, "è il primo"), "img": "File:Flora of the Colosseum of Rome by Richard Deakin.jpg", "credit": "Richard Deakin, 1855 · pubblico dominio", "zoom": [1.0, 1.06],
         "chip": {"text": "Due secoli dopo, un medico inglese ne conterà 420", "cue": C(s, "inventario")}},
    ],
    closing=closing(s, "E tu, quali", "E tu, quali", img="File:Parco archeologico di Centocelle 08.jpg", credit="Foto Saverio.G · CC BY-SA 4.0", zoom=(1.12, 1.0), chip="Il parco di Centocelle"),
    sfx=[sfx("ruinwind", C(s, "Colosseo"), -18, 0.0, dur=5.0, fade_out=2.0), sfx("quill", C(s, "elenco"), -13, 0.0)],
    music="rinasc_4",
)

# ---------------------------------------------------------------- Torre Angela 1 · via Amico Aspertini (Torre Gaia)
s = "torreangela"
V3[s] = dict(
    zone="Torre Gaia", subs_from=C(s, "È via"),
    hook3={"img": "File:Amico Aspertini - Saint Sebastian.jpg", "zoom": (1.0, 1.06), "from": (0.5, 0.3), "dark": 0.30},
    scenes=[
        plaque(s, "È via", "Torre Gaia · Municipio VI"),
        {"type": "print", "cue": C(s, "Un pittore"), "img": "File:Amico aspertini (attr.), adorazione dei magi con stemma vitelli, 01.jpg", "chip": {"text": "Adorazione dei Magi, attribuita ad Aspertini", "cue": C(s, "nato")}},
        {"type": "photo", "cue": C(s, "figlio e"), "img": "File:Amico Aspertini, Oratorio di Santa Cecilia, Martyrdom of Valerian and his brother Tiburtius.jpg", "credit": "Amico Aspertini · pubblico dominio",
         "chip": {"text": "Bologna, oratorio di Santa Cecilia: un suo affresco", "cue": C(s, "figlio e")}},
        {"type": "photo", "cue": C(s, "Giorgio"), "img": "File:Giorgio Vasari, San Luca che dipinge la Vergine (allegoria della pittura), 1570, 09 autoritratto di vasari.jpg", "chip": {"text": "Giorgio Vasari, autoritratto nei panni di san Luca", "cue": C(s, "Vasari")}},
        {"type": "photo", "cue": C(s, "era ambidestro"), "img": "File:Amico Aspertini - Saint Sebastian.jpg", "zoom": [1.12, 1.0], "chip": {"text": "Il chiaro con una mano, lo scuro con l'altra", "cue": C(s, "chiaro")}},
        {"type": "print", "cue": C(s, "Da giovane"), "img": "File:Drawing, sketch-book (BM 1898,1123.3.39).jpg", "chip": {"text": "Disegni dall'antico, in un taccuino di Aspertini", "cue": C(s, "taccuini")}},
        {"type": "print", "cue": C(s, "sarcofagi,"), "img": "File:Drawing, sketch-book (BM 1898,1123.3.20).jpg", "credit": "Amico Aspertini, British Museum · pubblico dominio",
         "chip": {"text": "Sarcofagi, statue, rovine", "cue": C(s, "sarcofagi,")}},
        {"type": "print", "cue": C(s, "Uno di"), "img": "File:Aspertini wolfegg.jpg", "chip": {"text": "Il Codice Wolfegg", "cue": C(s, "Wolfegg,")}},
    ],
    closing=closing(s, "E tu, quale", "E tu, quale"),
    sfx=[sfx("brush", C(s, "dipingeva"), -16, 0.0), sfx("quill", C(s, "taccuini"), -14, 0.0)],
    music="rinasc_4",
)

# ---------------------------------------------------------------- Torre Angela 2 · via Jacopo Torriti (Torre Gaia)
s = "torreangela_2"
V3[s] = dict(
    zone="Torre Gaia", subs_from=C(s, "È via"),
    hook3={"img": "File:Apse mosaic SM Maggiore.jpg", "zoom": (1.0, 1.07), "dark": 0.28},
    scenes=[
        plaque(s, "È via", "Torre Gaia · Municipio VI"),
        {"type": "print", "cue": C(s, "Un pittore"), "img": "File:Sainte Lucie Jacopo Torriti Musée de Genoble 04082017 1.jpg", "chip": {"text": "Santa Lucia, dipinta da Torriti", "cue": C(s, "mosaicista")}},
        {"type": "photo", "cue": C(s, "a Roma lavora"), "img": "File:Cavallini Last Judgement 02.jpg", "credit": "Pietro Cavallini, 1290 circa · pubblico dominio",
         "chip": {"text": "Pietro Cavallini, Giudizio universale (dettaglio)", "cue": C(s, "Cavallini.")}},
        {"type": "print", "cue": C(s, "Nel 1291"), "img": "File:Nicolaus IV in San Giovanni in Laterano apse mosaic.jpg", "namecard": {"title": "Niccolò IV", "sub": "nel mosaico del Laterano", "cue": C(s, "Niccolò")}},
        {"type": "photo", "cue": C(s, "Lì, tra"), "img": "File:Apse decorated with mosaics, Arch Basilica of St John Lateran, Rome, Italy (46411564262).jpg", "chip": {"text": "L'abside di San Giovanni in Laterano", "cue": C(s, "apostoli")}},
        {"type": "photo", "cue": C(s, "«Iacobus"), "img": "File:Detail, Apse Mosaic, St. John Lateran, Rome, Italy (46020766322).jpg", "credit": "Foto Deb Nystrom · CC BY 2.0",
         "zoom": [1.18, 1.3], "from": [0.5, 0.62], "to": [0.5, 0.7], "chip": {"text": "«Iacobus Torriti pictor hoc opus fecit»", "cue": C(s, "«Iacobus")}},
        {"type": "photo", "cue": C(s, "Pochi anni"), "img": "File:Apse mosaic SM Maggiore.jpg", "zoom": [1.1, 1.0], "chip": {"text": "L'Incoronazione della Vergine, Santa Maria Maggiore", "cue": C(s, "Incoronazione")}},
        {"type": "photo", "cue": C(s, "figure solenni"), "img": "File:Jacopo Torriti, Santi e papa Niccolò IV, mosaici dell'abside di Santa Maria Maggiore a Roma.jpg"},
    ],
    closing=closing(s, "E tu, se", "E tu, se"),
    sfx=[sfx("mosaic", C(s, "mosaico"), -16, 0.0), sfx("mosaic", C(s, "Incoronazione"), -17, 0.0)],
    music="medievale_a",
)

# ---------------------------------------------------------------- Cinecittà 2 · viale Spartaco (Appio Claudio)
s = "cinecitta_2"
V3[s] = dict(
    zone="Appio Claudio", subs_from=C(s, "È viale"),
    hook3={"img": "File:Spartacus by Denis Foyatier 1.jpg", "zoom": (1.0, 1.06), "from": (0.5, 0.35), "dark": 0.28},
    scenes=[
        plaque(s, "È viale", "Appio Claudio · Municipio VII"),
        {"type": "photo", "cue": C(s, "Un guerriero"), "img": "File:Spartacus-Vincenzo Vela-MAHG 1896-0007-IMG 8634.JPG", "namecard": {"title": "Spartaco", "sub": "gladiatore · morto nel 71 a.C.", "cue": C(s, "Tracia,")}},
        {"type": "photo", "cue": C(s, "venduto"), "img": "File:Retiarius vs secutor from Borghese mosaic.jpg", "chip": {"text": "Capua · una scuola di gladiatori", "cue": C(s, "gladiatori")}},
        {"type": "print", "cue": C(s, "fugge"), "img": "File:Lodovico Pogliaghi - Escape of Spartacus and his fellowmen, revolt of Capua 73 BC asi.jpg", "chip": {"text": "73 a.C. · la fuga da Capua", "cue": C(s, "fugge")}},
        {"type": "map", "cue": C(s, "Si rifugiano")},
        {"type": "photo", "cue": C(s, "A loro"), "img": "File:Spartacus by Denis Foyatier 1.jpg", "zoom": [1.14, 1.04], "from": [0.5, 0.32], "chip": {"text": "Schiavi, pastori, contadini: un esercito", "cue": C(s, "schiavi,")}},
        {"type": "date", "cue": C(s, "almeno"), "big": "9", "small": ["vittorie sui Romani"]},
        {"type": "print", "cue": C(s, "Solo nel"), "img": "File:Tod des Spartacus by Hermann Vogel.jpg", "chip": {"text": "71 a.C. · la morte di Spartaco", "cue": C(s, "muore")}},
        {"type": "photo", "cue": C(s, "e moltissimi"), "img": "File:Via appia.jpg", "zoom": [1.1, 1.0], "chip": {"text": "La via Appia: i crocifissi da Capua a Roma", "cue": C(s, "Appia,")}},
    ],
    closing=closing(s, "stessa", "E tu, ci", chip="Viale Spartaco, a meno di tre chilometri dall'Appia"),
    sfx=[sfx("arena", C(s, "gladiatori"), -16, 0.0, dur=4.0, fade_out=1.5), sfx("battle", C(s, "esercito"), -17, 0.0, dur=4.0, fade_out=1.5)],
    music="antica_3",
)

# ---------------------------------------------------------------- Garbatella 1 · piazza Benedetto Brin
s = "garbatella"
V3[s] = dict(
    zone="Garbatella", subs_from=C(s, "La posò"),
    hook3={"img": "File:Garbatella 01633.JPG", "zoom": (1.0, 1.06), "dark": 0.30},
    scenes=[
        plaque(s, "pietra.", "Garbatella · Municipio VIII"),
        {"type": "print", "cue": C(s, "Torinese"), "img": "File:Benedetto Brin, ministro della marina.jpg", "namecard": {"title": "Benedetto Brin", "sub": "ingegnere navale · 1833–1898", "cue": C(s, "ingegnere")}},
        {"type": "print", "cue": C(s, "Progettò"), "img": "File:Caio Duilio - The British Navy, Volume I - 1882.png", "chip": {"text": "La Duilio in un libro inglese del 1882", "cue": C(s, "Duilio")}},
        {"type": "print", "cue": C(s, "armate"), "img": "File:Sparo del cannone da 100 sulla corazzata “Italia” (xilografia).jpg", "chip": {"text": "Lo sparo del cannone da cento tonnellate", "cue": C(s, "cannoni")}},
        {"type": "photo", "cue": C(s, "Poi fu"), "img": "File:'Italia,' first class ironclad of the Italian Navy LCCN2003672917 cropped.jpg", "chip": {"text": "La corazzata Italia, con lo scafo d'acciaio", "cue": C(s, "scafo")}},
        {"type": "photo", "cue": C(s, "E volle"), "img": "File:Orneore metelli, le acciaierie di terni, anni 1922-1938 ca., 02 m.jpg", "chip": {"text": "Le acciaierie di Terni, dipinte da Orneore Metelli", "cue": C(s, "Terni,")}},
        {"type": "photo", "cue": C(s, "Fu ministro"), "img": "File:Busto di Benedetto Brin, vista frontale intera, Livorno, 2022, 02.jpg", "credit": "Foto Marcxosm · CC BY 4.0", "zoom": [1.1, 1.02], "from": [0.5, 0.3],
         "chip": {"text": "Ministro della Marina e degli Esteri", "cue": C(s, "ministro")}},
        {"type": "photo", "cue": C(s, "La Garbatella nacque"), "img": "File:Garbatella - piazza sant Eurosia 01648.JPG", "credit": "Foto Lalupa · CC BY-SA 3.0", "chip": {"text": "Garbatella, piazza Sant'Eurosia", "cue": C(s, "porto")}},
    ],
    closing=closing(s, "E tu, qual", "E tu, qual", img="File:Garbatella 1.JPG", zoom=(1.1, 1.0)),
    sfx=[sfx("cannon", C(s, "cannoni"), -14, 0.0)],
    music="otto_4",
)

# ---------------------------------------------------------------- Garbatella 2 · via Francesco Antonio Pigafetta
s = "garbatella_2"
V3[s] = dict(
    zone="Garbatella", subs_from=C(s, "È via"),
    hook3={"img": "File:Ortelius - Maris Pacifici 1589.jpg", "zoom": (1.0, 1.07), "from": (0.62, 0.5), "dark": 0.25},
    scenes=[
        plaque(s, "È via", "Garbatella, verso l'Ostiense · Municipio VIII"),
        {"type": "photo", "cue": C(s, "Nasce a Vicenza"), "img": "File:Antonio Pigafetta - panoramio.jpg", "namecard": {"title": "Antonio Pigafetta", "sub": "navigatore · 1492 circa–1531 circa", "cue": C(s, "Vicenza")}},
        {"type": "print", "cue": C(s, "Nel 1519"), "img": "File:Ferdinand Magellanus, PA04551.jpg", "namecard": {"title": "Ferdinando Magellano", "sub": "capo della spedizione", "cue": C(s, "Magellano,")}},
        {"type": "print", "cue": C(s, "annota"), "img": "File:Antonio Pigafetta Magellanstraße.jpg", "chip": {"text": "Dal suo racconto: lo stretto di Magellano", "cue": C(s, "giorno per")}},
        {"type": "date", "cue": C(s, "Magellano viene"), "big": "1521", "small": ["Magellano muore", "nelle Filippine"]},
        {"type": "photo", "cue": C(s, "Nel 1522"), "img": "File:Ortelius - Maris Pacifici 1589.jpg", "zoom": [1.1, 1.0], "chip": {"text": "La Victoria, nella carta di Ortelius (1589)", "cue": C(s, "Victoria,")}},
        {"type": "print", "cue": C(s, "è il primo"), "img": "File:Primera vuelta al mundo, 1519-1522.jpg", "credit": "Centro Nacional de Información Geográfica · CC BY 4.0", "zoom": [1.0, 1.06],
         "chip": {"text": "1519-1522 · il primo giro del mondo", "cue": C(s, "giro")}},
        {"type": "date", "cue": C(s, "scoprono"), "big": "UN GIORNO", "small": ["sparito dal calendario"]},
        {"type": "photo", "cue": C(s, "è indietro"), "img": "File:Antonio Pigafetta - panoramio.jpg", "zoom": [1.0, 1.1], "chip": {"text": "Il suo diario era esatto", "cue": C(s, "diario")}},
        {"type": "print", "cue": C(s, "girando"), "img": "File:Primera vuelta al mundo, 1519-1522.jpg", "zoom": [1.18, 1.08], "chip": {"text": "Verso occidente: un giorno in meno", "cue": C(s, "occidente,")}},
    ],
    closing=closing(s, "E tu, in", "E tu, in", img="File:Garbatella piazza.jpg", zoom=(1.1, 1.0)),
    sfx=[sfx("quill", C(s, "annota"), -13, 0.0), sfx("ship", C(s, "Victoria,"), -16, -0.3, dur=4.5, fade_out=1.5)],
    music="rinasc_2",
)

# ---------------------------------------------------------------- Torrino 1 · viale Beato Battista Spagnoli
s = "torrino"
V3[s] = dict(
    zone="Torrino", subs_from=C(s, "È viale"),
    hook3={"img": "File:Love's Labour's Lost, 1598.jpg", "zoom": (1.0, 1.06), "from": (0.5, 0.4), "dark": 0.28},
    scenes=[
        plaque(s, "È viale", "Torrino · Municipio IX"),
        {"type": "print", "cue": C(s, "Battista Spagnoli, detto"), "img": "File:Baptista Mantuanus Carmelita, PA09162 (cropped).jpg", "namecard": {"title": "Battista Spagnoli", "sub": "il Mantovano · 1448–1516", "cue": C(s, "Mantovano,")}},
        {"type": "photo", "cue": C(s, "nasce a Mantova"), "img": "File:Andrea Mantegna, Camera degli Sposi, 1465-74, parete della Corte.jpg", "credit": "Andrea Mantegna · pubblico dominio",
         "chip": {"text": "Mantova: la corte dei Gonzaga, dipinta da Mantegna", "cue": C(s, "nasce a Mantova")}},
        {"type": "coin", "cue": C(s, "nel 1513"), "img": "File:Mea, medaglia di battista spagnoli, beato, teologo e poeta carmelitano, 1500-15 ca. 01.jpg", "circle": None, "chip": {"text": "1513 · alla guida dei carmelitani", "cue": C(s, "ordine.")}},
        {"type": "date", "cue": C(s, "cinquantamila"), "big": "50.000", "small": ["versi in latino"]},
        {"type": "photo", "cue": C(s, "Lutero"), "img": "File:Martin Luther as an Augustinian Monk MET DP102205.jpg", "chip": {"text": "Martin Lutero, inciso da Cranach", "cue": C(s, "Lutero")}},
        {"type": "photo", "cue": C(s, "ed Erasmo"), "img": "File:Erasmus of Rotterdam MET DP102202.jpg", "chip": {"text": "Erasmo da Rotterdam, inciso da Dürer", "cue": C(s, "Erasmo")}},
        {"type": "print", "cue": C(s, "E in Pene"), "img": "File:Love's Labour's Lost, 1598.jpg", "chip": {"text": "Pene d'amor perdute, atto IV, scena 2", "cue": C(s, "Shakespeare cita")}},
        {"type": "print", "cue": C(s, "attribuendolo"), "img": "File:First-page-first-folio-love's-labors-lost.jpg", "credit": "Shakespeare, First Folio, 1623 · CC BY-SA 4.0", "zoom": [1.0, 1.06],
         "chip": {"text": "«Old Mantuan», il vecchio Mantovano", "cue": C(s, "attribuendolo")}},
        {"type": "photo", "cue": C(s, "Diversi lettori"), "img": "File:Virgil mosaic in the Bardo National Museum (Tunis) (12241228546).jpg", "chip": {"text": "Virgilio, l'altro Mantovano, in un mosaico romano", "cue": C(s, "Virgilio,")}},
    ],
    closing=closing(s, "E tu, che", "E tu, che"),
    sfx=[sfx("quill", C(s, "versi"), -13, 0.0)],
    music="rinasc_2",
)

# ---------------------------------------------------------------- Torrino 2 · via Sant'Andrea Corsini (riscritta: un solo filo)
s = "torrino_2"
V3[s] = dict(
    zone="Torrino", subs_from=C(s, "È via"),
    hook3={"img": "File:Luca giordano, sant'Andrea Corsini assunto in paradiso, 1682, 02.JPG", "zoom": (1.0, 1.06), "from": (0.5, 0.4), "dark": 0.28},
    scenes=[
        plaque(s, "È via", "Torrino · Municipio IX"),
        {"type": "print", "cue": C(s, "Andrea nasce"), "img": "File:Guido Reni (1575-1642) - Sint Andreas Corsini (1639) - Bologna Pinacoteca Nazionale - 26-04-2010 11-08-32.jpg",
         "namecard": {"title": "Andrea Corsini", "sub": "ritratto di Guido Reni, 1639", "cue": C(s, "Firenze")}},
        {"type": "date", "cue": C(s, "da giovane"), "big": "SCAPESTRATO", "small": ["da ragazzo"]},
        {"type": "photo", "cue": C(s, "Poi cambia"), "img": "File:Cappella Corsini in Santa Maria del Carmine a Firenze.jpg", "chip": {"text": "Santa Maria del Carmine, Firenze: la chiesa dei carmelitani", "cue": C(s, "carmelitano.")}},
        {"type": "print", "cue": C(s, "Nel 1349"), "img": "File:Fiesole Cattedrale di San Romolo.jpg", "chip": {"text": "1349 · vescovo di Fiesole, controvoglia", "cue": C(s, "vuole.")}},
        {"type": "photo", "cue": C(s, "Secondo"), "img": "File:S.m. del carmine, int., cappella corsini, g.b. foggini, apparizione di maria a s.andrea corsini.JPG", "chip": {"text": "La Madonna appare ad Andrea", "cue": C(s, "appare")}},
        {"type": "date", "cue": C(s, "Poi il papa"), "big": "BOLOGNA", "small": ["a mettere pace", "tra le fazioni"]},
        {"type": "photo", "cue": C(s, "fazioni"), "img": "File:Due Torri - Bologna.jpg", "credit": "Foto Vanni Lazzari · CC BY-SA 4.0", "zoom": [1.0, 1.08], "chip": {"text": "Bologna", "cue": C(s, "fazioni")}},
        {"type": "photo", "cue": C(s, "Il ragazzo"), "img": "File:Luca giordano, sant'Andrea Corsini assunto in paradiso, 1682, 02.JPG", "zoom": [1.1, 1.0], "chip": {"text": "Andrea Corsini in gloria, dipinto da Luca Giordano", "cue": C(s, "paciere.")}},
        {"type": "photo", "cue": C(s, "Si ammala"), "img": "File:Fiesole Cattedrale di San Romolo.jpg", "zoom": [1.12, 1.0], "chip": {"text": "Fiesole, 6 gennaio 1374", "cue": C(s, "Epifania")}},
    ],
    closing=closing(s, "E tu, al", "E tu, al"),
    sfx=[sfx("bells_toll", C(s, "Epifania"), -17, 0.0, dur=4.0, fade_out=1.5)],
    music="medievale_b",
)

# ---------------------------------------------------------------- Ostia 2 · piazza Giuliano della Rovere
s = "ostia_2"
V3[s] = dict(
    zone="Ostia", subs_from=C(s, "È piazza"),
    hook3={"img": "File:Castello di Giulio II Ostia Antica.jpg", "zoom": (1.0, 1.06), "dark": 0.28},
    scenes=[
        plaque(s, "È piazza", "Lido di Ostia · Municipio X"),
        {"type": "photo", "cue": C(s, "Nasce in Liguria"), "img": "File:Melozzo da Forlì 001.jpg", "namecard": {"title": "Giuliano della Rovere", "sub": "papa Giulio II · 1443–1513", "cue": C(s, "Liguria")}},
        {"type": "photo", "cue": C(s, "Nel 1483"), "img": "File:Castello di Giulio II Ostia Antica.jpg", "zoom": [1.1, 1.0], "chip": {"text": "1483 · il castello di Ostia", "cue": C(s, "castello")}},
        {"type": "photo", "cue": C(s, "Anni dopo"), "img": "File:Ostia antica, castello di giulio II, stemma 05 della rovere.JPG", "chip": {"text": "La quercia dei Della Rovere, sul castello", "cue": C(s, "rifugio.")}},
        {"type": "print", "cue": C(s, "Nel 1503"), "img": "File:Raffaello Sanzio - Ritratto di Papa Giulio II (National Gallery, London).jpg", "namecard": {"title": "Giulio II", "sub": "ritratto di Raffaello", "cue": C(s, "Giulio")}},
        {"type": "photo", "cue": C(s, "Chiama"), "img": "File:Sistine Chapel Ceiling by Michelangelo (48466104216).jpg", "chip": {"text": "La volta della Cappella Sistina, di Michelangelo", "cue": C(s, "Michelangelo")}},
        {"type": "photo", "cue": C(s, "Il suo castello"), "img": "File:Rocca di Ostia.jpg", "chip": {"text": "Il castello di Ostia Antica", "cue": C(s, "destino")}},
        {"type": "photo", "cue": C(s, "una piena"), "file": f"{ROOT}/data/maps/ostia_2_tevere.png", "credit": OSM, "zoom": [1.25, 1.3], "from": [0.45, 0.62], "to": [0.45, 0.64],
         "chip": {"text": "1557 · la piena sposta il Tevere, lontano dal castello", "cue": C(s, "Tevere,")}},
    ],
    closing=closing(s, "E tu, sei", "E tu, sei", img="File:Castello di Giulio II ad Ostia Antica ( Roma).jpg", zoom=(1.1, 1.0), chip="Il castello di Ostia Antica"),
    sfx=[sfx("gate_reverb", C(s, "rifugio."), -16, 0.0), sfx("flood", C(s, "piena"), -16, -0.2, dur=4.0, fade_out=1.5)],
    music="rinasc_4",
)

# ---------------------------------------------------------------- Marconi 1 · via Oderisi da Gubbio
s = "marconi"
V3[s] = dict(
    zone="Marconi", subs_from=C(s, "È via"),
    hook3={"img": "File:Houghton Library Inc 4877 (B), y i verso.png", "zoom": (1.0, 1.06), "dark": 0.28},
    scenes=[
        plaque(s, "È via", "Marconi · Municipio XI"),
        {"type": "photo", "cue": C(s, "Un miniatore"), "img": "File:Bologna, biblia sacra, 1250-60 circa, pluteo 1 dex 7, 02.jpg", "chip": {"text": "Miniature bolognesi del Duecento", "cue": C(s, "pagine")}},
        {"type": "print", "cue": C(s, "Nasce a Gubbio"), "img": "File:Gubbio palazzo dei Consoli xilografia.jpg", "chip": {"text": "Gubbio, la sua città", "cue": C(s, "Gubbio")}},
        {"type": "print", "cue": C(s, "Dante lo"), "img": "File:Houghton Library Inc 4877 (B), y i verso.png", "zoom": [1.1, 1.0], "chip": {"text": "«Oderisi miniatore» tra i superbi, in un'incisione del Quattrocento", "cue": C(s, "superbi,")}},
        {"type": "print", "cue": C(s, "Ma Oderisi"), "img": "File:Attilio Razzolini - La Divina Commedia, 1902, 048 - Purgatorio Canto XI.jpg", "chip": {"text": "Purgatorio, canto XI", "cue": C(s, "umile,")}},
        {"type": "date", "cue": C(s, "e che la"), "big": "LA GLORIA", "small": ["passa in fretta"]},
        {"type": "photo", "cue": C(s, "«Credette"), "img": "File:Cimabue 032.jpg", "chip": {"text": "Cimabue", "cue": C(s, "Cimabue")}},
        {"type": "photo", "cue": C(s, "e ora ha"), "img": "File:Madonna di Ognissanti by Giotto.jpg", "chip": {"text": "Giotto", "cue": C(s, "Giotto")}},
        {"type": "photo", "cue": C(s, "In questa via"), "file": f"{ROOT}/data/maps/marconi.png", "credit": OSM, "zoom": [1.22, 1.3], "chip": {"text": "Qui, al numero 18, visse Mario Brega", "cue": C(s, "numero")}},
    ],
    closing=closing(s, "dal 2023", "E tu, ti", img="File:Drinking fountain in Via Oderisi da Gubbio, Rome, Italy.jpg", credit="Foto Dieterdreist · CC BY 4.0", zoom=(1.1, 1.0),
                    chip="Via Oderisi da Gubbio, oggi"),
    sfx=[sfx("quill", C(s, "decorava"), -13, 0.0)],
    music="medievale_b",
)

# ---------------------------------------------------------------- Marconi 2 · via Bartolomeo Cristofori
s = "marconi_2"
V3[s] = dict(
    zone="Marconi", subs_from=C(s, "È via"),
    hook3={"img": "File:Piano action model Kraków.jpg", "zoom": (1.0, 1.07), "dark": 0.25},
    scenes=[
        plaque(s, "È via", "Marconi · Municipio XI"),
        {"type": "photo", "cue": C(s, "Nasce a Padova"), "img": "File:Bartolomeo cristofori, clavicembalo d'ebano, ante 1700.jpg", "chip": {"text": "Un suo clavicembalo, prima del 1700", "cue": C(s, "clavicembali.")}},
        {"type": "print", "cue": C(s, "il principe"), "img": "File:Antonio franchi, ritratto del gran principe ferdinando, 1690-95 ca..JPG", "namecard": {"title": "Ferdinando de' Medici", "sub": "il gran principe", "cue": C(s, "Ferdinando")}},
        {"type": "photo", "cue": C(s, "E gli chiede"), "img": "File:Bartolomeo cristofori, clavicembalo d'ebano, ante 1700.jpg", "zoom": [1.12, 1.0], "chip": {"text": "Il clavicembalo pizzica le corde", "cue": C(s, "pizzichi")}},
        {"type": "photo", "cue": C(s, "Cristofori inventa"), "img": "File:Piano action model Kraków.jpg", "zoom": [1.1, 1.0], "chip": {"text": "La meccanica a martelletti", "cue": C(s, "martelletti:")}},
        {"type": "print", "cue": C(s, "Nel suo"), "img": "File:Bartolomeo Cristofori.jpg", "chip": {"text": "In mano, il disegno della meccanica", "cue": C(s, "disegno")}},
        {"type": "photo", "cue": C(s, "Dei suoi"), "img": "File:Grand Piano MET DP300906.jpg", "zoom": [1.04, 1.12], "chip": {"text": "Il fortepiano del 1720, a New York", "cue": C(s, "tre,")}},
        {"type": "photo", "cue": C(s, "del 1722,"), "img": "File:Piano forte Cristofori 1722.JPG", "chip": {"text": "Il fortepiano del 1722, al Museo degli strumenti musicali di Roma", "cue": C(s, "Museo")}},
    ],
    closing=closing(s, "E tu, da", "E tu, da"),
    sfx=[sfx("harpsichord", C(s, "clavicembali."), -16, 0.0)],
    music="rinasc_1",
)

# ---------------------------------------------------------------- Primavalle 2 · via Giuseppe Mezzofanti
s = "primavalle_2"
V3[s] = dict(
    zone="Primavalle", subs_from=C(s, "È via"),
    hook3={"img": "File:Complutensian Polyglot Bible, open face.jpg", "zoom": (1.0, 1.07), "dark": 0.28},
    scenes=[
        plaque(s, "È via", "Primavalle · Municipio XIV"),
        {"type": "print", "cue": C(s, "Nasce a Bologna"), "img": "File:Bust of Cardinal Mezzofanti in the University Library of Bologna.jpg", "namecard": {"title": "Giuseppe Mezzofanti", "sub": "cardinale e poliglotta · 1774–1849", "cue": C(s, "Bologna")}},
        {"type": "photo", "cue": C(s, "A scuola"), "img": "File:Archiginnasio di Bologna e cortile1.jpg", "chip": {"text": "Bologna, dove studiò", "cue": C(s, "gesuiti")}},
        {"type": "date", "cue": C(s, "e alcune"), "big": "SVEDESE", "small": ["tedesco, spagnolo", "e lingue dei nativi d'America"]},
        {"type": "photo", "cue": C(s, "Diventa prete"), "img": "File:Complutensian Polyglot Bible, open face.jpg", "zoom": [1.1, 1.0], "chip": {"text": "Ebraico, greco e latino, fianco a fianco", "cue": C(s, "greco.")}},
        {"type": "date", "cue": C(s, "Il cinese"), "big": "4 MESI", "small": ["per il cinese"]},
        {"type": "photo", "cue": C(s, "Lord Byron"), "img": "File:George Gordon Byron, 6th Baron Byron by Richard Westall (2).jpg", "chip": {"text": "Lord Byron: «un mostro delle lingue»", "cue": C(s, "mostro")}},
        {"type": "date", "cue": C(s, "ne parla"), "big": "38 + 40", "small": ["lingue"]},
        {"type": "print", "cue": C(s, "e altre"), "img": "File:Bust of Cardinal Mezzofanti in the University Library of Bologna.jpg", "zoom": [1.14, 1.04], "chip": {"text": "Senza mai uscire dall'Italia", "cue": C(s, "senza mai")}},
        {"type": "photo", "cue": C(s, "Nel 1838"), "img": "File:Roma. Biblioteca Vaticana - Anderson. LCCN91783868.jpg", "chip": {"text": "1838 · cardinale", "cue": C(s, "cardinale.")}},
    ],
    closing=closing(s, "E tu, quante", "E tu, quante", img="File:Quartiere XXVII Primavalle, Roma, Italy - panoramio - Laci30 (12).jpg", zoom=(1.1, 1.0)),
    sfx=[sfx("babel", C(s, "settantotto"), -18, 0.0, dur=3.0, fade_out=1.0)],
    music="otto_1",
)


def credit_line(c):
    """«Foto Lalupa · CC BY-SA 3.0» -> «Lalupa (CC BY-SA 3.0)»; «G. B. Piranesi, 1774 · pubblico dominio» -> «G. B. Piranesi, 1774»."""
    if not c:
        return ""
    if c == OSM:
        return "mappa © OpenStreetMap"
    parts = [p.strip() for p in c.split("·")]
    who, lic = parts[0], (parts[-1] if len(parts) > 1 else "")
    m = re.search(r"foto ([^,]+), (CC [^,]+|pubblico dominio)$", c)
    if m:
        who, lic = m.group(1), m.group(2)
    who = re.sub(r"^Foto ", "", who)
    return who if lic in ("", "pubblico dominio") else f"{who} ({lic})"


DISPLAY = {"centocelle_2": [["Innocenzo", "Decimo", "X"]], "torreangela_2": [["Niccolò", "Quarto", "IV"]],
           "ostia_2": [["Sisto", "Quarto,", "IV,"], ["Giulio", "Secondo.", "II."]]}


def make(EP):
    """Applica il formato 3 alle puntate elencate in V3; i crediti mancanti si prendono dalle puntate precedenti."""
    known = {}
    for e in EP.values():
        for sp in [e.get("opening", {}), e.get("closing", {})] + e.get("scenes", []):
            if sp.get("img") and sp.get("credit"):
                known.setdefault(sp["img"], sp["credit"])
    for v in V3.values():                       # e le immagini nuove già accreditate in un'altra scena del formato 3
        for sp in [v.get("hook3", {}), v.get("closing", {})] + v.get("scenes", []):
            if sp.get("img") and sp.get("credit"):
                known.setdefault(sp["img"], sp["credit"])
    out = {}
    for slug, v in V3.items():
        e = dict(EP[slug])
        e.update({k: v[k] for k in v if k not in ("zone",)})
        e["format"] = 3
        if slug in DISPLAY:
            e["display"] = DISPLAY[slug]
        e["narration"] = T3[slug]
        e["music_auto"] = AUTO
        e["hook3"] = dict(v["hook3"], zone=v["zone"], text=HOOK[slug])
        old_maps = [x for x in EP[slug].get("scenes", []) if x.get("type") == "map"]
        e["scenes"] = [dict(old_maps[0], cue=sp["cue"]) if sp.get("type") == "map" and len(sp) == 2 and old_maps else sp for sp in e["scenes"]]
        used = []
        for sp in [e["hook3"]] + e["scenes"] + [e["closing"]]:
            if sp.get("img") and not sp.get("credit"):
                sp["credit"] = known.get(sp["img"], "")
                if not sp["credit"]:
                    raise SystemExit(f"{slug}: manca il credito di {sp['img']}")
            if sp.get("type") == "coin" and sp.get("circle") is None:
                sp["type"] = "print"      # le monete già incorniciate: stampa, senza ritaglio circolare
                sp.pop("circle", None)
            cl = credit_line(sp.get("credit", ""))
            if cl and cl not in used:
                used.append(cl)
        e["credits_short"] = "; ".join(used) + "."
        e["fonti"] = FONTI.get(slug, "")
        out[slug] = e
    return out


# ---------------------------------------------------------------- le tre seconde puntate mancanti (stesse persone, formato 3)
s = "monteverde_2"
V3[s] = dict(
    zone="Monteverde", subs_from=C(s, "È via"),
    hook3={"img": "File:Jenner cartoon from 1802.jpg", "zoom": (1.0, 1.06), "dark": 0.28},
    scenes=[
        plaque(s, "È via", "Monteverde · Municipio XII"),
        {"type": "print", "cue": C(s, "Edward Jenner è"), "img": "File:Edward Jenner (par Fontaine).jpg", "namecard": {"title": "Edward Jenner", "sub": "medico · 1749–1823", "cue": C(s, "medico")}},
        {"type": "date", "cue": C(s, "è il vaiolo"), "big": "VAIOLO", "small": ["il nemico da battere"]},
        {"type": "photo", "cue": C(s, "Jenner nota"), "img": "File:A physician inspects the growth of cowpox on a milking maid's hand. Wellcome V0011690.jpg", "chip": {"text": "Il vaiolo bovino, sulla mano di chi munge", "cue": C(s, "bovino,")}},
        {"type": "photo", "cue": C(s, "Nel 1796"), "img": "File:The hand of Sarah Nelmes infected with the cowpox. Wellcome L0043483.jpg", "chip": {"text": "1796 · la mano di Sarah Nelmes, contagiata da una mucca", "cue": C(s, "pus")}},
        {"type": "photo", "cue": C(s, "James Phipps"), "img": "File:Jenner phipps 01 (cropped).jpg", "chip": {"text": "James Phipps, nove anni", "cue": C(s, "giardiniere.")}},
        {"type": "print", "cue": C(s, "Poi espone"), "img": "File:Edward Jenner. Pastel by John Raphael Smith. Wellcome L0026138.jpg", "chip": {"text": "Il bambino non si ammala", "cue": C(s, "ammala.")}},
        {"type": "print", "cue": C(s, "È la vaccinazione"), "img": "File:Jenner cartoon from 1802.jpg", "zoom": [1.1, 1.0], "chip": {"text": "1802 · la satira di Gillray sui vaccinati", "cue": C(s, "vaccinazione.")}},
        {"type": "print", "cue": C(s, "In pochi"), "img": "File:Vaccinations-Attest Schutzblattern 1828.jpg", "chip": {"text": "Un certificato di vaccinazione del 1828", "cue": C(s, "obbligatoria")}},
    ],
    closing=closing(s, "E tu, per", "E tu, per"),
    sfx=[sfx("cows", C(s, "mungitori"), -17, 0.0, dur=3.5, fade_out=1.2)],
    music="otto_4",
)

s = "aurelio_2"
V3[s] = dict(
    zone="Aurelio", subs_from=C(s, "È via"),
    hook3={"img": "File:La Malibran en Desdémone - François Bouchot.JPG", "zoom": (1.0, 1.06), "from": (0.5, 0.35), "dark": 0.28},
    scenes=[
        plaque(s, "È via", "Aurelio · Municipio XIII"),
        {"type": "print", "cue": C(s, "Maria Malibran nasce"), "img": "File:Portrait de Maria Malibran (Scheffer).jpg", "namecard": {"title": "Maria Malibran", "sub": "cantante · 1808–1836", "cue": C(s, "Parigi")}},
        {"type": "print", "cue": C(s, "Ha una"), "img": "File:La Malibran en Desdémone - François Bouchot.JPG", "zoom": [1.1, 1.0], "chip": {"text": "Più di tre ottave: qui è Desdemona, nell'Otello", "cue": C(s, "ottave,")}},
        {"type": "date", "cue": C(s, "In una"), "big": "NEW YORK", "small": ["1825-1826"]},
        {"type": "print", "cue": C(s, "conosce"), "img": "File:City Hall Park (Manhattan), looking northeast.jpeg", "credit": "George Hayward · pubblico dominio", "zoom": [1.0, 1.08],
         "chip": {"text": "New York negli anni Venti dell'Ottocento", "cue": C(s, "conosce")}},
        {"type": "print", "cue": C(s, "e lo sposa"), "img": "File:Portrait de Maria Malibran (Scheffer).jpg", "zoom": [1.1, 1.0], "chip": {"text": "Malibran: il cognome del marito", "cue": C(s, "cognome")}},
        {"type": "photo", "cue": C(s, "A Venezia"), "img": "File:Teatro La Fenice (Venice) - Facade.jpg", "chip": {"text": "Venezia · il Teatro La Fenice", "cue": C(s, "Fenice")}},
        {"type": "print", "cue": C(s, "Nel luglio"), "img": "File:Maria Malibran - buste - Guillaume Geefs - btv1b525259700 (1 of 5).jpg", "chip": {"text": "Luglio 1836 · la caduta da cavallo", "cue": C(s, "cavallo.")}},
        {"type": "print", "cue": C(s, "muore a Manchester"), "img": "File:Autoportrait, JC 95.29.jpg", "credit": "Maria Malibran, autoritratto · CC0", "zoom": [1.3, 1.36], "from": [0.5, 0.42],
         "chip": {"text": "Settembre 1836 · muore a Manchester, a 28 anni", "cue": C(s, "Manchester")}},
    ],
    closing=closing(s, "E tu, che", "E tu, che", img="File:Malibran Maria-Cantante-XIII Municipio-Rm-Lazio-Capasso.jpg", credit="Foto Livia Capasso · CC BY-SA 4.0",
                    zoom=(1.1, 1.0), chip="La targa di via Maria Malibran"),
    sfx=[sfx("applause", C(s, "Fenice"), -18, 0.3, dur=3.0, fade_out=1.2), sfx("horse", C(s, "cavallo."), -16, -0.2)],
    music="otto_3",
)

s = "cassia_2"
V3[s] = dict(
    zone="Ponte Milvio", subs_from=C(s, "È via"),
    hook3={"img": "File:Battaglia del lago Trasimeno (Galleria delle carte geografiche).jpg", "zoom": (1.0, 1.06), "dark": 0.28},
    scenes=[
        plaque(s, "È via", "Ponte Milvio · Municipio XV"),
        {"type": "photo", "cue": C(s, "Flaminia viene"), "img": "File:Via Flaminia, Italy (44136840285).jpg", "chip": {"text": "L'antica via Flaminia", "cue": C(s, "Gaio")}},
        {"type": "print", "cue": C(s, "l'uomo del"), "img": "File:Cicero Denounces Catiline in the Roman Senate by Cesare Maccari - 4.jpg", "credit": "Cesare Maccari, 1889 · pubblico dominio", "zoom": [1.0, 1.08],
         "chip": {"text": "Il Senato romano, in un affresco di Maccari", "cue": C(s, "Senato.")}},
        {"type": "photo", "cue": C(s, "Nel 220"), "img": "File:RomaViaFlaminiaArcoMalborghetto4.jpg", "chip": {"text": "220 a.C. · nasce la via Flaminia", "cue": C(s, "avvia")}},
        {"type": "photo", "cue": C(s, "da Roma,"), "img": "File:Ponte Milvio HD.jpg", "chip": {"text": "Da Roma, per Ponte Milvio, fino a Rimini", "cue": C(s, "Rimini.")}},
        {"type": "print", "cue": C(s, "Nel 217"), "img": "File:Hannibal Barca bust from Capua photo.jpg", "namecard": {"title": "Annibale", "sub": "busto da Capua", "cue": C(s, "Annibale")}},
        {"type": "date", "cue": C(s, "parte di"), "big": "217 a.C.", "small": ["parte di nascosto"]},
        {"type": "photo", "cue": C(s, "Ma al lago"), "img": "File:Lago Trasimeno visto da Tuoro sul Trasimeno.jpg", "chip": {"text": "Il lago Trasimeno", "cue": C(s, "Trasimeno,")}},
        {"type": "print", "cue": C(s, "i Romani cadono"), "img": "File:Battaglia del lago Trasimeno (Galleria delle carte geografiche).jpg", "zoom": [1.1, 1.0], "chip": {"text": "La battaglia del Trasimeno, Galleria delle carte geografiche", "cue": C(s, "imboscata,")}},
    ],
    closing=closing(s, "la sua strada", "E tu, che", img="File:Ponte Milvio Roma DSC00400.JPG", zoom=(1.1, 1.0), chip="Ponte Milvio, oggi"),
    sfx=[sfx("battle", C(s, "imboscata,"), -17, -0.2, dur=4.0, fade_out=1.5)],
    music="antica_1",
)
