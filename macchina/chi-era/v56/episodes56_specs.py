# Schede delle puntate 5 e 6 (eseguite dentro episodes56.py: P, D, C, plaque, closing, sfx, V56, STREET, DISPLAY già definiti)
import json as _json
_DB = _json.load(open(f"{ROOT}/data/img/credits.json"))


def cr(title, who=None, kind="photo"):
    """Credito dalla scheda di Commons (data/img/credits.json): foto «Foto Autore · Licenza», opere «Autore · pubblico dominio»."""
    r = _DB.get(title)
    if r is None:
        return "CREDITO MANCANTE"
    lic = r["license"].replace("Public domain", "pubblico dominio").replace("Pubblico dominio", "pubblico dominio")
    a = who or re.sub(r"\s+", " ", r.get("artist") or "").strip()[:40] or "Wikimedia Commons"
    if lic.lower().startswith("pubblico") or lic in ("PD", "CC0"):
        return f"{a} · {lic}" if kind != "photo" or lic != "CC0" else f"Foto {a} · CC0"
    return f"Foto {a} · {lic}" if kind == "photo" else f"{a} · {lic}"


def T(sl, i):
    """Titolo esatto del risultato i della ricerca testuale su Commons (data/commons/<sl>_t.json)."""
    try:   # titoli fissati il 17 novembre (v56/t_titles.json): le ricerche su Commons possono cambiare ordine
        return _json.load(open(f"{ROOT}/v56/t_titles.json"))[f"{sl}:{i}"]
    except (OSError, KeyError):
        return _json.load(open(f"{ROOT}/data/commons/{sl}_t.json"))[i]["title"]


def M(slug, phrase, chip, mapkey=None, chip_at=None, **kw):
    """Scena con una mappa disegnata dal codice (OpenStreetMap)."""
    return P(slug, "photo", phrase, None, chip, chip_at, file=f"{ROOT}/data/maps/{mapkey or slug}.png", credit=OSM, **kw)


# ---------------------------------------------------------------- Prati 5 · via Federico Cesi
s = "prati_5"
STREET[s] = ("Via", "Federico Cesi")
F = {"t": "File:Galilei telescopes, Museo Galileo, Florence, Inv. 242, 2428, 224088.jpg", "c": "File:Federico Cesi.jpg",
     "l": "File:Lynceographum title page.jpg", "g": "File:Astronomy; Galileo with his telescope in the Piazza San Marc Wellcome V0024831.jpg",
     "p": "File:Ponte - palazzo Cesi Gaddi - memoria di Federico Cesi 1150661.JPG", "a": "File:Accademia lincei lungotevere.jpg"}
V56[s] = dict(
    zone="Prati", subs_from=C(s, "È via"), music="rinasc_1",
    hook3={"img": F["t"], "credit": cr(F["t"]), "zoom": (1.0, 1.08), "dark": 0.30},
    scenes=[
        plaque(s, "È via", "Prati · Municipio I"),
        P(s, "print", "Federico Cesi nasce", F["c"], None, None, credit=cr(F["c"], "Ritratto, XVII secolo", "print"),
          namecard={"title": "Federico Cesi", "sub": "1585-1630", "cue": C(s, "nasce")}, zoom=[1.0, 1.08]),
        dict(D(s, "Nel 1603,", "1603", "a diciotto anni"), lead=-0.25),
        P(s, "photo", "fonda con", F["p"], "La lapide sul palazzo dei Cesi, dove nacque l'accademia", "fonda", credit=cr(F["p"]), zoom=[1.05, 1.18]),
        P(s, "print", "La chiama", F["l"], "La lince, nel libro delle regole dei Lincei", "lince,", credit=cr(F["l"], "Federico Cesi e Francesco Stelluti", "print"),
          zoom=[1.0, 1.25], **{"from": [0.5, 0.45], "to": [0.5, 0.62]}),
        P(s, "print", "Nel 1611", F["g"], "Galileo mostra il cannocchiale, a Venezia (incisione)", "Galileo", credit=cr(F["g"], "Wellcome Collection", "print"), zoom=[1.0, 1.1]),
        D(s, "offre un", "14 APRILE 1611", "un banchetto", "per Galileo"),
        P(s, "photo", "Quella sera", F["t"], "I telescopi di Galileo, al Museo Galileo di Firenze", "Demisiani,", zoom=[1.15, 1.3], **{"from": [0.5, 0.35], "to": [0.45, 0.3]}),
        dict(D(s, "telescopio, dal", "TELESCOPIO", "dal greco:", "guardare lontano"), lead=-0.9),
        P(s, "photo", "Il nome resta.", "File:Decorations on Lincean Academy (Villa Farnesiana).jpg", "La sede dei Lincei, alla Lungara", "Cesi muore",
          credit=cr("File:Decorations on Lincean Academy (Villa Farnesiana).jpg"), zoom=[1.0, 1.1]),
        P(s, "photo", "L'accademia che", F["a"], "L'ingresso dell'Accademia dei Lincei, dal lungotevere", "esiste", credit=cr(F["a"]), zoom=[1.0, 1.08]),
    ],
    closing=closing(s, "E tu, da", "E tu, da"),
    sfx=[sfx("quill", C(s, "propone"), -20, 0.0, dur=3.0, fade_out=1.0)],
)

# ---------------------------------------------------------------- Prati 6 · via Muzio Clementi
s = "prati_6"
STREET[s] = ("Via", "Muzio Clementi")
F = {"c": "File:Muzio Clementi.jpeg", "t": "File:Tomba Muzio Clementi.JPG", "h": "File:Hofburg Josefsplatz Wien Austria - panoramio (1).jpg",
     "s1": "File:Trois sonates pour clavecin ou pianoforte, composées par Muzio Clementi, oeuvre 14e - btv1b108713585 (01 of 35).jpg",
     "s2": "File:VII Sonates, I toccata et II caprices pour le pianoforte par Muzio Clementi - bpt6k859403p (015 of 112).jpg",
     "j": "File:Wien - Josefplatz - View NW on Hofburg 'Redoutensaaltrakt' by Nicolo Pacassi & Franz Hillebrand - Equestrian Statue of Emperor Joseph II 1795-1807 by Franz Anton Zauner.jpg",
     "cm": "File:Airs variés pour piano - Muzio Clementi, Wolfgang Amadeus Mozart - btv1b10872838k (1 of 9).jpg",
     "s3": "File:Six Sonates pour le clavecin ou piano-forte par Muzio Clementi. Opera 39... - btv1b10875815f (02 of 28).jpg"}
V56[s] = dict(
    zone="Prati", subs_from=C(s, "È via"), music="rinasc_2",
    hook3={"img": F["c"], "credit": cr(F["c"], "Thomas Hardy", "print"), "zoom": (1.0, 1.07), "dark": 0.28},
    scenes=[
        plaque(s, "È via", "Prati · Municipio I"),
        P(s, "print", "Muzio Clementi nasce", F["c"], None, None, namecard={"title": "Muzio Clementi", "sub": "1752-1832, ritratto di Thomas Hardy", "cue": C(s, "nasce")},
          zoom=[1.1, 1.0]),
        P(s, "print", "Diventa pianista", F["s1"], "Tre sonate di Clementi, edizione dell'epoca", "compositore,", credit=cr(F["s1"], "Muzio Clementi", "print"), zoom=[1.0, 1.1]),
        dict(D(s, "La vigilia", "24 DICEMBRE 1781", "Vienna"), lead=-0.4),
        P(s, "photo", "l'imperatore Giuseppe", F["j"], "Vienna, la statua di Giuseppe II davanti alla Hofburg", "imperatore", credit=cr(F["j"]), zoom=[1.0, 1.1]),
        dict(D(s, "Clementi contro", "CLEMENTI", "contro", "MOZART"), lead=-1.2),
        P(s, "print", "Tutti e due", F["s2"], "Musica di Clementi per pianoforte, stampata a Parigi", "improvvisano", credit=cr(F["s2"], "Muzio Clementi", "print"), zoom=[1.0, 1.12]),
        P(s, "photo", "Sono così", F["h"], "La Hofburg, il palazzo imperiale di Vienna", "bravi", credit=cr(F["h"]), zoom=[1.0, 1.1]),
        D(s, "l'imperatore dichiara", "PARITÀ", "nessun vincitore"),
        P(s, "print", "Ma Mozart", F["cm"], "Clementi e Mozart, sulla stessa copertina", "Ma Mozart", credit=cr(F["cm"], "Muzio Clementi e W. A. Mozart", "print"), zoom=[1.0, 1.1]),
        P(s, "print", "Al padre", F["c"], "Clementi, nel ritratto di Thomas Hardy", "Clementi suona", zoom=[1.25, 1.35], **{"from": [0.5, 0.35], "to": [0.5, 0.3]}),
        D(s, "non vale un", "«SOLO UN TECNICO»", "Mozart su Clementi,", "in una lettera del 1782"),
        P(s, "print", "Clementi va", F["s3"], "Le sue sonate, per clavicembalo o pianoforte", "studi", credit=cr(F["s3"], "Muzio Clementi", "print"), zoom=[1.0, 1.1]),
        P(s, "photo", "e costruisce", "File:Clementi & Company - London Square Piano-1.jpg", "Un pianoforte costruito dalla sua ditta, Clementi & Co", "costruisce",
          credit=cr("File:Clementi & Company - London Square Piano-1.jpg"), zoom=[1.0, 1.12]),
        P(s, "photo", "Sulla sua tomba", F["t"], "La sua tomba nell'abbazia di Westminster: «padre del pianoforte»", "padre del", credit=cr(F["t"]),
          zoom=[1.0, 1.15], **{"from": [0.5, 0.5], "to": [0.5, 0.35]}),
    ],
    closing=closing(s, "E tu, in", "E tu, in"),
    sfx=[sfx("applause", C(s, "parità."), -22, 0.0, dur=3.0, fade_out=1.5)],
)

# ---------------------------------------------------------------- Trieste-Salario 5 · via Salaria
s = "trieste_5"
STREET[s] = ("Via", "Salaria")
F = {k: T(s, i) for k, i in dict(ph=0, tr=4, ve=5, va=12, sy=15, al=16).items()}
V56[s] = dict(
    zone="Salario", subs_from=C(s, "È via"), music="antica_1",
    hook3={"img": F["sy"], "credit": cr(F["sy"], "Joseph-Noël Sylvestre", "print"), "zoom": (1.0, 1.08), "dark": 0.30},
    scenes=[
        plaque(s, "È via", "Salario · Municipio II"),
        dict(D(s, "È la via del", "VIA DEL SALE", "la strada dei Sabini"), lead=-0.1),
        P(s, "print", "La tracciarono", F["va"], "La Porta Salaria, in un'incisione di Giuseppe Vasi", "Sabini,", credit=cr(F["va"], "Giuseppe Vasi", "print"), zoom=[1.0, 1.1]),
        M(s, "per andare", "La via Salaria, da piazza Fiume verso nord", zoom=[1.18, 1.1]),
        D(s, "Nel 410,", "410 d.C.", "Roma assediata"),
        P(s, "print", "Alarico, re", F["al"], "Alarico, in un dipinto di Eduard Bendemann", "Alarico,", credit=cr(F["al"], "Eduard Bendemann", "print"), zoom=[1.0, 1.1]),
        P(s, "photo", "Il 24 agosto", F["ph"], "La Porta Salaria, in una foto dell'Ottocento", "Porta", credit=cr(F["ph"], "Foto dell'Ottocento", "print"), zoom=[1.0, 1.1]),
        D(s, "dai tempi", "800 ANNI", "Roma mai presa", "dai tempi di Brenno"),
        P(s, "print", "Il saccheggio", F["sy"], "Il sacco di Roma, dipinto di Joseph-Noël Sylvestre", "saccheggio", zoom=[1.1, 1.25], **{"from": [0.5, 0.5], "to": [0.5, 0.4]}),
        P(s, "print", "La notizia", F["ve"], "La Porta Salaria, in un'immagine d'epoca", "notizia", credit=cr(F["ve"], "Immagine d'epoca", "print"), zoom=[1.0, 1.1]),
        P(s, "photo", "E la porta?", F["tr"], "Piazza Fiume: il segno della porta, demolita nel 1921", "demolita", credit=cr(F["tr"]), zoom=[1.0, 1.12]),
    ],
    closing=closing(s, "E tu, quando", "E tu, quando"),
    sfx=[sfx("battle", C(s, "entrano"), -22, 0.0, dur=3.5, fade_out=1.5)],
)

# ---------------------------------------------------------------- Trieste-Salario 6 · via di Villa Ada
s = "trieste_6"
STREET[s] = ("Via", "di Villa Ada")
F = {k: T(s, i) for k, i in dict(va=7, sv=11, sp=18, pr=21, la=15, up=26, su=0).items()}
V56[s] = dict(
    zone="Trieste", subs_from=C(s, "È via"), music="otto_1",
    hook3={"img": F["la"], "credit": cr(F["la"]), "zoom": (1.0, 1.08), "dark": 0.28},
    scenes=[
        plaque(s, "È via", "Trieste · Municipio II"),
        P(s, "photo", "Era la moglie", F["va"], "Villa Ada", "Telfener.", credit=cr(F["va"]), zoom=[1.0, 1.1]),
        D(s, "Nel 1878", "1878", "il conte Telfener", "compra la villa del re"),
        P(s, "photo", "e la intitola", F["up"], "Il parco di Villa Ada", "intitola", credit=cr(F["up"]), zoom=[1.0, 1.1]),
        D(s, "Nel 1904", "1904", "il re se la ricompra:", "Villa Savoia"),
        P(s, "photo", "Il re ci abita", F["sv"], "Villa Savoia, la residenza del re", "abita", credit=cr(F["sv"]), zoom=[1.0, 1.12]),
        D(s, "E il 25 luglio", "25 LUGLIO 1943", "il re convoca", "Mussolini"),
        P(s, "photo", "Mussolini entra", F["pr"], "La palazzina reale, a Villa Ada", "entra", credit=cr(F["pr"]), zoom=[1.0, 1.12]),
        P(s, "photo", "Nel 1957", F["sp"], "Villa Savoia, nel parco di Villa Ada", "1957", credit=cr(F["sp"]), zoom=[1.0, 1.1]),
        P(s, "photo", "E il nome che", F["su"], "Tramonto a Villa Ada", "quarto", credit=cr(F["su"]), zoom=[1.0, 1.1]),
    ],
    closing=closing(s, "E tu, da", "E tu, da"),
    sfx=[],
)

# ---------------------------------------------------------------- Montesacro 5 · viale Gottardo
s = "montesacro_5"
STREET[s] = ("Viale", "Gottardo")
F = {k: T(s, i) for k, i in dict(ft=20, fl=12, du=13, ap=17, bz=34, bu=29, po=37, ma=35).items()}
V56[s] = dict(
    zone="Città Giardino", subs_from=C(s, "È viale"), music="otto_2",
    hook3={"img": F["fl"], "credit": cr(F["fl"], "Philipp Fleischer", "print"), "zoom": (1.0, 1.08), "dark": 0.30},
    scenes=[
        plaque(s, "È viale", "Montesacro · Municipio III"),
        P(s, "print", "Il Gottardo è", F["ma"], "La ferrovia del Gottardo, in una carta dell'Ottocento", "Alpi", credit=cr(F["ma"], "Hermann Dietler", "print"), zoom=[1.0, 1.1]),
        D(s, "nel 1872,", "1872", "una galleria", "di 15 chilometri"),
        P(s, "print", "L'appalto lo", F["bu"], None, None, credit=cr(F["bu"], who=None), namecard={"title": "Louis Favre", "sub": "1826-1879, il suo busto a Ginevra", "cue": C(s, "Favre,")},
          zoom=[1.0, 1.08]),
        D(s, "Promette di", "8 ANNI", "e una penale", "per ogni giorno di ritardo"),
        P(s, "print", "e accetta", F["bz"], "Un treno del cantiere del Gottardo", "penale", credit=cr(F["bz"], "Foto d'epoca", "print"), zoom=[1.0, 1.1]),
        P(s, "print", "Ma la roccia", F["fl"], "Il cambio di turno nel cantiere, dipinto di Philipp Fleischer", "operai.", zoom=[1.1, 1.2], **{"from": [0.5, 0.5], "to": [0.45, 0.5]}),
        P(s, "print", "Il 19 luglio", F["ft"], "La morte di Favre, in un'illustrazione dell'epoca", "infarto,", credit=cr(F["ft"], "Illustrazione dell'epoca", "print"), zoom=[1.0, 1.1]),
        P(s, "print", "Sette mesi dopo", F["du"], "La caduta dell'ultimo diaframma, 1880", "diaframma", credit=cr(F["du"], "Illustrazione dell'epoca", "print"), zoom=[1.0, 1.1]),
        P(s, "photo", "E la compagnia", F["po"], "Göschenen: l'ingresso nord della galleria", "eredi,", credit=cr(F["po"]), zoom=[1.0, 1.1]),
    ],
    closing=closing(s, "E tu, da", "E tu, da"),
    sfx=[],
)

# ---------------------------------------------------------------- Montesacro 6 · piazza Sempione
s = "montesacro_6"
STREET[s] = ("Piazza", "Sempione")
F = {k: T(s, i) for k, i in dict(pa=1, sa=5, ww=21, wa=37, ge=31, ina=28, me=29, tu=25, ps=39).items()}
V56[s] = dict(
    zone="Città Giardino", subs_from=C(s, "È piazza"), music="otto_3",
    hook3={"img": F["sa"], "credit": cr(F["sa"], "John Singer Sargent", "print"), "zoom": (1.0, 1.08), "dark": 0.28},
    scenes=[
        plaque(s, "È piazza", "Montesacro · Municipio III"),
        P(s, "photo", "È un passo", F["pa"], "Il passo del Sempione, tra Svizzera e Italia", "Svizzera", credit=cr(F["pa"]), zoom=[1.0, 1.1]),
        D(s, "Nel 1800", "1800", "Napoleone vuole", "una strada per le carrozze"),
        P(s, "print", "per le carrozze", F["ww"], "La strada del Sempione, dipinta da William West", "comodo", credit=cr(F["ww"], "William West", "print"), zoom=[1.0, 1.1]),
        P(s, "photo", "Nel maggio", F["wa"], "Un muro della strada di Napoleone, al Sempione", "Parigi", credit=cr(F["wa"]), zoom=[1.0, 1.1]),
        P(s, "print", "Ma la strada", F["sa"], "Il passo del Sempione, dipinto da John Singer Sargent", "pronta.", zoom=[1.1, 1.2], **{"from": [0.4, 0.5], "to": [0.6, 0.5]}),
        D(s, "Si inaugura", "9 OTTOBRE 1805", "la strada è pronta"),
        P(s, "photo", "E Napoleone,", F["ge"], "La lapide di Napoleone, sul passo", "passerà", credit=cr(F["ge"]), zoom=[1.0, 1.12]),
        P(s, "print", "Un secolo", F["ina"], "L'inaugurazione del traforo del Sempione, 1906", "1906,", credit=cr(F["ina"], "Foto d'epoca", "print"), zoom=[1.0, 1.1]),
        P(s, "print", "si apre il", F["tu"], "Dentro la galleria del Sempione, nel 1906", "traforo", credit=cr(F["tu"], "Foto d'epoca", "print"), zoom=[1.0, 1.1]),
        P(s, "print", "per settantasei", F["me"], "Il manifesto di Leopoldo Metlicovitz per l'Esposizione del 1906", "lunga", credit=cr(F["me"], "Leopoldo Metlicovitz", "print"), zoom=[1.0, 1.1]),
    ],
    closing=closing(s, "E tu, piazza", "E tu, piazza", img=F["ps"], credit=cr(F["ps"]), zoom=(1.1, 1.0), chip="Piazza Sempione, a Città Giardino"),
    sfx=[],
)

# ---------------------------------------------------------------- Pietralata 5 · via di Ponte Mammolo
s = "pietralata_5"
STREET[s] = ("Via", "di Ponte Mammolo")
F = {k: T(s, i) for k, i in dict(va=18, pa=17, bl=7, so=16, p16=12, ju=20).items()}
V56[s] = dict(
    zone="Ponte Mammolo", subs_from=C(s, "È via"), music="antica_4",
    hook3={"img": F["va"], "credit": cr(F["va"], "Giuseppe Vasi", "print"), "zoom": (1.0, 1.08), "dark": 0.28},
    scenes=[
        P(s, "photo", "E il ponte,", T(s, 19), "Giulia Mamea, in un busto al Louvre", "imperatrice.", credit=cr(T(s, 19), "Museo del Louvre"), zoom=[1.0, 1.1]),
        plaque(s, "È via", "Ponte Mammolo · Municipio IV"),
        P(s, "print", "Il ponte antico", F["pa"], "«Ponte di Mammea, ora Ponte Mammolo», in un dipinto", "Mammeus.", credit=cr(F["pa"], "Achille Parboni"), zoom=[1.0, 1.1]),
        P(s, "photo", "Secondo un'ipotesi,", F["ju"], None, None, credit=cr(F["ju"]), namecard={"title": "Giulia Mamea", "sub": "madre di Alessandro Severo, in un busto", "cue": C(s, "Mamea,")},
          zoom=[1.0, 1.08]),
        D(s, "Secondo un'altra,", "MARMOREUS", "coperto di travertino"),
        P(s, "print", "perché il ponte", F["pa"], "Il ponte antico, nel dipinto di Achille Parboni", "travertino.", zoom=[1.2, 1.3], **{"from": [0.5, 0.5], "to": [0.4, 0.5]}),
        P(s, "print", "Di storie,", F["so"], "L'osteria al Ponte Mammolo, dipinta da Jørgen Sonne nel 1835", "storie,", credit=cr(F["so"], "Jørgen Sonne", "print"), zoom=[1.0, 1.1]),
        D(s, "Nel 1111,", "1111", "Enrico V e il papa", "s'incontrano qui vicino"),
        P(s, "print", "si incontrano", F["bl"], "Il ponte antico, in una stampa dell'Ottocento", "papa.", credit=cr(F["bl"], "The British Library", "print"), zoom=[1.0, 1.12]),
        P(s, "print", "Nel 1849,", F["va"], "Il ponte antico, nell'incisione di Giuseppe Vasi", "saltare.", zoom=[1.2, 1.3], **{"from": [0.5, 0.55], "to": [0.4, 0.55]}),
        P(s, "photo", "Il ponte nuovo", F["p16"], "Il Ponte Mammolo di oggi, sull'Aniene", "valle.", credit=cr(F["p16"]), zoom=[1.0, 1.1]),
        M(s, "Del vecchio", "Via di Ponte Mammolo, sull'Aniene", chip_at="ruderi,", zoom=[1.18, 1.1]),
    ],
    closing=closing(s, "E tu, li", "E tu, li"),
    sfx=[],
)

# ---------------------------------------------------------------- Pietralata 6 · via Feronia
s = "pietralata_6"
STREET[s] = ("Via", "Feronia")
F = {k: T(s, i) for k, i in dict(lf=2, mu=22, tc=66, tc2=70, la=47, lf2=5).items()}
V56[s] = dict(
    zone="Pietralata", subs_from=C(s, "È via"), music="antica_2",
    hook3={"img": F["tc"], "credit": cr(F["tc"]), "zoom": (1.0, 1.08), "dark": 0.30},
    scenes=[
        plaque(s, "È via", "Pietralata · Municipio IV"),
        P(s, "photo", "Feronia era", F["lf2"], "Lucus Feroniae, il santuario di Feronia", "boschi", credit=cr(F["lf2"]), zoom=[1.0, 1.08]),
        dict(D(s, "La pregavano", "SCHIAVI LIBERATI", "e malati:", "i suoi devoti"), lead=-0.2),
        P(s, "photo", "Il suo santuario", F["lf"], "Lucus Feroniae, vicino a Capena", "Capena,", credit=cr(F["lf"]), zoom=[1.0, 1.1]),
        P(s, "photo", "Il suo culto", F["mu"], "Il museo di Lucus Feroniae", "culto", credit=cr(F["mu"]), zoom=[1.0, 1.1]),
        P(s, "photo", "nell'area sacra", F["la"], "L'area sacra di Largo Argentina", "Argentina,", credit=cr(F["la"]), zoom=[1.0, 1.1]),
        P(s, "photo", "il tempio che", F["tc2"], "Il tempio C di Largo Argentina", "tempio C.", credit=cr(F["tc2"]), zoom=[1.0, 1.12]),
        D(s, "Il mito racconta", "ERILO", "tre corpi,", "tre anime"),
        P(s, "photo", "Così, quando", F["tc"], "Il tempio C, dedicato a Feronia", "Evandro", zoom=[1.2, 1.3], **{"from": [0.4, 0.5], "to": [0.55, 0.5]}),
        M(s, "A Pietralata,", "Via Feronia, a Pietralata", zoom=[1.18, 1.1]),
    ],
    closing=closing(s, "E tu, quale", "E tu, quale"),
    sfx=[],
)

# ---------------------------------------------------------------- Centocelle 5 · via di Centocelle
s = "centocelle_5"
STREET[s] = ("Via", "di Centocelle")
F = {k: T(s, i) for k, i in dict(f03=35, sv=29, ff=30, pau=14, pca=41, pi=42, ar=55, pau2=15).items()}
V56[s] = dict(
    zone="Centocelle", subs_from=C(s, "È via"), music="otto_4",
    hook3={"img": F["pau"], "credit": cr(F["pau"], "Agence Meurisse", "print"), "zoom": (1.1, 1.2), "dark": 0.22},
    scenes=[
        plaque(s, "È via", "Centocelle · Municipi V e VII"),
        P(s, "print", "Uno degli", F["sv"], "Il Flyer dei fratelli Wright, in un disegno del 1903", "aereo.", credit=cr(F["sv"], "Fratelli Wright", "print"), zoom=[1.0, 1.08]),
        D(s, "Il 15 aprile", "15 APRILE 1909", "Wilbur Wright", "a Centocelle"),
        P(s, "print", "Wilbur Wright comincia", F["pau"], "Wilbur Wright atterra a Pau, due mesi prima di Roma", "dimostrazioni", credit=cr(F["pau"], "Agence Meurisse", "print"), zoom=[1.0, 1.1]),
        P(s, "photo", "il primo velivolo", F["f03"], "Il primo Flyer, del 1903, oggi allo Smithsonian", "volato.", credit=cr(F["f03"], "Smithsonian")),
        P(s, "print", "Con lui", F["pau2"], "Wright in volo a Pau, davanti al re di Spagna", "folle", credit=cr(F["pau2"], "Cartolina del 1909", "print"), zoom=[1.0, 1.1]),
        P(s, "photo", "Wright qui", F["pca"], "Il prato dell'ex aeroporto di Centocelle", "insegna", credit=cr(F["pca"]), zoom=[1.0, 1.1]),
        D(s, "È la prima", "PRIMA SCUOLA DI VOLO", "il primo allievo:", "Mario Calderara"),
        P(s, "photo", "Il 24 aprile,", F["pi"], "La vecchia pista di Centocelle", "film", credit=cr(F["pi"]), zoom=[1.0, 1.1]),
        P(s, "photo", "Il campo diventa", "File:Veduta del Parco di Centocelle al tramonto.jpg", "Il parco di Centocelle al tramonto", "aeroporto",
          credit=cr("File:Veduta del Parco di Centocelle al tramonto.jpg"), zoom=[1.0, 1.1]),
        dict(D(s, "nel 1920", "1920", "da qui parte", "il raid Roma-Tokyo"), lead=-0.1),
        P(s, "photo", "Oggi, al posto", F["ar"], "Il parco archeologico di Centocelle", "parco", credit=cr(F["ar"]), zoom=[1.0, 1.1]),
    ],
    closing=closing(s, "E tu, se", "E tu, se"),
    sfx=[],
)

# ---------------------------------------------------------------- Centocelle 6 · via Prenestina
s = "centocelle_6"
STREET[s] = ("Via", "Prenestina")
F = {k: T(s, i) for k, i in dict(sa=10, ra=20, rc=23, nm=36, fm=8, pm=39, pp=65, al=69).items()}
V56[s] = dict(
    zone="Centocelle", subs_from=C(s, "È via"), music="antica_3",
    hook3={"img": F["nm"], "credit": cr(F["nm"]), "zoom": (1.15, 1.25), "dark": 0.30},
    scenes=[
        plaque(s, "È via", "Centocelle · Municipio V"),
        D(s, "All'inizio", "VIA GABINA", "fino a Gabii"),
        P(s, "photo", "Poi fu allungata", F["pp"], "Palestrina, l'antica Praeneste", "Palestrina,", credit=cr(F["pp"]), zoom=[1.15, 1.25], **{"from": [0.3, 0.5], "to": [0.6, 0.5]}),
        P(s, "print", "Uscendo da", F["pm"], "Porta Maggiore, in un'incisione di Étienne Dupérac", "Maggiore,", credit=cr(F["pm"], "Étienne Dupérac", "print"), zoom=[1.0, 1.1]),
        M(s, "Gordiani", "La Prenestina, tra Villa Gordiani e Centocelle", zoom=[1.18, 1.1]),
        P(s, "print", "A Praeneste", F["rc"], "Il santuario della Fortuna Primigenia, ricostruito in un disegno", "santuario", credit=cr(F["rc"], "Disegno di ricostruzione", "print"), zoom=[1.0, 1.1]),
        P(s, "photo", "Arrivavano", F["ra"], "Le rampe del santuario, oggi", "fedeli", credit=cr(F["ra"]), zoom=[1.0, 1.1]),
        P(s, "photo", "Le risposte", F["fm"], "Il mosaico dei pesci, nell'antro delle Sorti", "sorti.", credit=cr(F["fm"]), zoom=[1.0, 1.1]),
        P(s, "print", "Ma i fedeli", F["al"], "Un altare del tempio della Fortuna, in una stampa", "toccarle:", credit=cr(F["al"], "Rijksmuseum", "print"), zoom=[1.0, 1.1]),
        D(s, "a estrarle", "UN BAMBINO", "estraeva", "le sorti"),
        P(s, "photo", "che rappresentava", F["nm"], "Il mosaico del Nilo, dal santuario di Praeneste", "Giove", credit=cr(F["nm"]), zoom=[1.0, 1.15], **{"from": [0.5, 0.5], "to": [0.4, 0.5]}),
    ],
    closing=closing(s, "E tu, se", "E tu, se"),
    sfx=[],
)

# ---------------------------------------------------------------- Torre Angela 5 · via di Torrenova
s = "torreangela_5"
STREET[s] = ("Via", "di Torrenova")
F = {k: T(s, i) for k, i in dict(bt=0, mb=2, cl=20, me=13, bc=7).items()}
V56[s] = dict(
    zone="Torre Angela", subs_from=C(s, "È via"), music="rinasc_3",
    hook3={"img": F["bt"], "credit": cr(F["bt"]), "zoom": (1.0, 1.08), "dark": 0.28},
    scenes=[
        plaque(s, "È via", "Torre Angela · Municipio VI"),
        P(s, "photo", "Dalla tenuta", F["bt"], "Le merlature del castello di Torrenova", "Casilina.", zoom=[1.15, 1.25], **{"from": [0.4, 0.5], "to": [0.6, 0.5]}),
        D(s, "Nel 1562", "1562", "la tenuta", "passa ai Cenci"),
        M(s, "e Francesco", "Via di Torrenova, tra Torre Angela e la Casilina", chip_at="ettari.", zoom=[1.18, 1.1]),
        P(s, "photo", "Poi Francesco", F["mb"], "La lapide per Beatrice Cenci, in via di Monserrato", "accusati", credit=cr(F["mb"]), zoom=[1.0, 1.1]),
        P(s, "print", "Dopo l'esecuzione", F["bc"], "Il ritratto detto di Beatrice Cenci", "Beatrice", credit=cr(F["bc"], "attribuito a Ginevra Cantofoli", "print"), zoom=[1.0, 1.1]),
        P(s, "photo", "Torrenova la compra", F["me"], "Una medaglia di papa Clemente VIII", "Aldobrandini,", credit=cr(F["me"], "Scuola romana", "photo"), zoom=[1.0, 1.1]),
        P(s, "print", "parente proprio", F["cl"], "Clemente VIII, nel ritratto del Cavalier d'Arpino", "Clemente", credit=cr(F["cl"], "Cavalier d'Arpino", "print"), zoom=[1.0, 1.1]),
        P(s, "photo", "Attorno alla", F["bt"], "Il castello di Torrenova", "merlato,", zoom=[1.0, 1.1]),
        P(s, "photo", "Ma se lo", F["me"], "Clemente VIII, nella medaglia del 1592", "gode", zoom=[1.2, 1.3]),
        D(s, "e lì muore", "1601", "muore in guerra,", "in Ungheria"),
    ],
    closing=closing(s, "E tu, passando", "E tu, passando"),
    sfx=[],
)

# ---------------------------------------------------------------- Torre Angela 6 · via Icaro
s = "torreangela_6"
STREET[s] = ("Via", "Icaro")
F = {k: T(s, i) for k, i in dict(br=13, vd=16, th=18, bl=0, sa=17, ru=12, st=9).items()}
V56[s] = dict(
    zone="Torre Angela", subs_from=C(s, "È via"), music="antica_1",
    hook3={"img": F["ru"], "credit": cr(F["ru"]), "zoom": (1.0, 1.08), "dark": 0.26},
    scenes=[
        plaque(s, "È via", "Torre Angela · Municipio VI"),
        P(s, "print", "Nel mito greco,", F["vd"], "Dedalo e Icaro, dipinti da Antoon van Dyck", "Dedalo,", credit=cr(F["vd"], "Antoon van Dyck", "print"), zoom=[1.0, 1.1]),
        P(s, "photo", "Il re Minosse,", F["ru"], "Dedalo e Icaro, nel bozzetto di Rubens", "Minosse,", zoom=[1.15, 1.25]),
        D(s, "li rinchiude", "IL LABIRINTO", "padre e figlio,", "prigionieri"),
        P(s, "print", "Per scappare,", F["th"], "Dedalo attacca le ali a Icaro, dipinto di Pieter Thijs", "ali", credit=cr(F["th"], "Pieter Thijs", "print"), zoom=[1.0, 1.1]),
        P(s, "print", "Raccomanda", F["sa"], "Dedalo e Icaro, di Andrea Sacchi", "Raccomanda", credit=cr(F["sa"], "Andrea Sacchi", "print"), zoom=[1.0, 1.1]),
        P(s, "print", "Ma Icaro", F["bl"], "La caduta di Icaro, di Merry-Joseph Blondel", "sole.", credit=cr(F["bl"], "Merry-Joseph Blondel", "print"), zoom=[1.0, 1.1]),
        P(s, "print", "Il calore", F["br"], "La caduta di Icaro: le gambe nell'acqua, in basso (Bruegel)", "mare.", credit=cr(F["br"], "da Pieter Bruegel il Vecchio", "print"),
          zoom=[1.0, 1.25], **{"from": [0.5, 0.5], "to": [0.62, 0.72]}),
        P(s, "print", "Dedalo arriva", F["st"], "Paesaggio con la caduta di Icaro, di Jan van Stinemolen", "Sicilia,", credit=cr(F["st"], "Jan van Stinemolen", "print"), zoom=[1.0, 1.1]),
        M(s, "A Torre Angela,", "Via Icaro e via Dedalo, una accanto all'altra", chip_at="Dedalo:", zoom=[1.18, 1.1]),
        P(s, "print", "padre e figlio,", F["th"], "Padre e figlio, nel dipinto di Pieter Thijs", "padre", zoom=[1.2, 1.3]),
    ],
    closing=closing(s, "E tu, da", "E tu, da"),
    sfx=[sfx("sea", C(s, "mare."), -20, 0.0, dur=3.5, fade_out=1.5)],
)

# ---------------------------------------------------------------- Cinecittà 5 · via Marco Valerio Corvo
s = "cinecitta_5"
STREET[s] = ("Via", "Marco Valerio Corvo")
F = {k: T(s, i) for k, i in dict(go=2, vc=9, tt=8, dr=17, au=21, lc=7).items()}
V56[s] = dict(
    zone="Cinecittà", subs_from=C(s, "È via"), music="antica_3",
    hook3={"img": F["vc"], "credit": cr(F["vc"], "Rijksmuseum", "print"), "zoom": (1.0, 1.08), "dark": 0.28},
    scenes=[
        plaque(s, "È via", "Appio Claudio · Municipio VII"),
        D(s, "Siamo nel", "349 a.C.", "Roma contro i Galli"),
        P(s, "print", "e un guerriero", F["vc"], "Valerio e il guerriero gallo, in una stampa", "duello.", zoom=[1.1, 1.2], **{"from": [0.5, 0.5], "to": [0.45, 0.45]}),
        P(s, "print", "Si fa avanti", F["go"], None, None, credit=cr(F["go"], "Hendrick Goltzius", "print"),
          namecard={"title": "Marco Valerio Corvo", "sub": "nell'incisione di Hendrick Goltzius (1586)", "cue": C(s, "Valerio.")}, zoom=[1.0, 1.08]),
        P(s, "photo", "La tradizione", F["au"], "Un corvo, disegnato da John James Audubon", "corvo.", credit=cr(F["au"], "John James Audubon", "print"), zoom=[1.05, 1.2], **{"from": [0.45, 0.5], "to": [0.3, 0.45]}),
        D(s, "Da quel giorno", "CORVO", "il suo nuovo nome"),
        P(s, "print", "L'anno dopo,", F["tt"], "Valerio Corvo, su un quadro di piastrelle olandese", "console.", credit=cr(F["tt"], "Rijksmuseum", "print"), zoom=[1.0, 1.1]),
        D(s, "Sarà console", "6 VOLTE CONSOLE", "e 2 volte dittatore"),
        P(s, "print", "e vincerà", F["go"], "Marco Valerio Corvo, nell'incisione di Goltzius", "Sanniti,", zoom=[1.2, 1.3], **{"from": [0.5, 0.35], "to": [0.5, 0.3]}),
        P(s, "print", "Augusto, secoli", F["lc"], "Valerio Corvino, nella Cronaca di Norimberga (1493)", "statua", credit=cr(F["lc"], "Liber Chronicarum", "print"), zoom=[1.0, 1.1], crop=(0.24, 0.05, 0.82, 0.62)),
        P(s, "print", "E Valerio?", F["dr"], "Un corvo, nell'illustrazione di Gustave Doré", "cento", credit=cr(F["dr"], "Gustave Doré", "print"), zoom=[1.0, 1.1]),
    ],
    closing=closing(s, "E tu, in", "E tu, in"),
    sfx=[sfx("battle", C(s, "duello."), -24, 0.0, dur=3.0, fade_out=1.5)],
)

# ---------------------------------------------------------------- Cinecittà 6 · via Quintilio Varo
s = "cinecitta_6"
STREET[s] = ("Via", "Quintilio Varo")
F = {k: T(s, i) for k, i in dict(ko=1, ce=15, ma=4, fo=21, au=22, de=6).items()}
V56[s] = dict(
    zone="Cinecittà", subs_from=C(s, "È via"), music="antica_4",
    hook3={"img": F["ko"], "credit": cr(F["ko"], "Otto Albert Koch", "print"), "zoom": (1.0, 1.08), "dark": 0.28},
    scenes=[
        plaque(s, "È via", "Appio Claudio · Municipio VII"),
        P(s, "photo", "Publio Quintilio", F["au"], "Augusto, nella statua di Prima Porta", "Augusto:", credit=cr(F["au"]), zoom=[1.0, 1.1]),
        D(s, "Nel 7 dopo", "7 d.C.", "Varo in Germania"),
        P(s, "photo", "per portare", F["ma"], "Una maschera da cavaliere romano, trovata a Kalkriese", "leggi", credit=cr(F["ma"]), zoom=[1.0, 1.1]),
        P(s, "photo", "Varo si fida", F["fo"], "La foresta di Teutoburgo, a Kalkriese", "Arminio,", credit=cr(F["fo"]), zoom=[1.0, 1.1]),

        dict(P(s, "print", "Nel settembre", F["ko"], "La battaglia di Teutoburgo, dipinta da Otto Albert Koch (1909)", "attaccano.", zoom=[1.1, 1.2], **{"from": [0.5, 0.45], "to": [0.5, 0.55]}), lead=0.3),
        D(s, "Tre legioni", "3 LEGIONI", "annientate"),
        P(s, "photo", "Varo, sconfitto,", F["ce"], "La lapide di Marco Celio, centurione caduto con Varo", "vita.", credit=cr(F["ce"]), zoom=[1.0, 1.12]),
        P(s, "photo", "Svetonio racconta", F["de"], "Monete d'argento trovate sul campo di battaglia", "incubo", credit=cr(F["de"]), zoom=[1.0, 1.1]),
        D(s, "Anche nel sonno", "«VARO, RENDIMI LE LEGIONI!»", "Augusto,", "secondo Svetonio"),
    ],
    closing=closing(s, "E tu, se", "E tu, se"),
    sfx=[sfx("battle", C(s, "attaccano."), -22, 0.0, dur=3.0, fade_out=1.5)],
)

# ---------------------------------------------------------------- Garbatella 5 · via delle Sette Chiese
s = "garbatella_5"
STREET[s] = ("Via", "delle Sette Chiese")
F = {k: T(s, i) for k, i in dict(la=0, vg=3, ss=64, fn=40, me=2).items()}
V56[s] = dict(
    zone="Garbatella", subs_from=C(s, "È via"), music="rinasc_4",
    hook3={"img": F["la"], "credit": cr(F["la"], "Antoine Lafréry", "print"), "zoom": (1.0, 1.08), "dark": 0.28},
    scenes=[
        plaque(s, "È via", "Tor Marancia · Municipio VIII"),
        P(s, "print", "Sono le quattro", F["la"], "Le sette chiese di Roma, nella stampa di Antoine Lafréry (1575)", "basiliche", zoom=[1.0, 1.1]),
        P(s, "print", "Il giro si", F["me"], "I pellegrini tra le sette chiese, in un'altra stampa", "Medioevo.", credit=cr(F["me"], "Speculum Romanae Magnificentiae", "print"),
          zoom=[1.15, 1.3], **{"from": [0.5, 0.6], "to": [0.4, 0.6]}),
        P(s, "photo", "Nel Cinquecento", F["fn"], "San Filippo Neri, in un dipinto di Giuseppe Angeli", "Filippo", credit=cr(F["fn"]), zoom=[1.0, 1.1]),
        D(s, "È un anello", "20 KM", "a piedi"),
        P(s, "photo", "ci voleva", F["vg"], "Via delle Sette Chiese, oggi", "giornate.", credit=cr(F["vg"]), zoom=[1.0, 1.1]),
        M(s, "Questa via,", "Via delle Sette Chiese, tra Garbatella e Tor Marancia", chip_at="Paradisi,", zoom=[1.18, 1.1]),
        P(s, "photo", "collega San", F["ss"], "San Sebastiano fuori le mura, sull'Appia", "San Sebastiano,", credit=cr(F["ss"]), zoom=[1.0, 1.1]),
        D(s, "passando tra", "LE CATACOMBE", "Commodilla · Domitilla", "San Callisto"),
        P(s, "photo", "Ancora oggi,", F["ss"], "San Sebastiano, una delle sette chiese", "notte.", zoom=[1.2, 1.3]),
    ],
    closing=closing(s, "E tu, quante", "E tu, quante"),
    sfx=[],
)

# ---------------------------------------------------------------- Torrino 6 · via Ciro il Grande
s = "torrino_6"
STREET[s] = ("Via", "Ciro il Grande")
F = {k: T(s, i) for k, i in dict(cy=1, tr=11, to=22, pa=23, fr=6).items()}
V56[s] = dict(
    zone="EUR", subs_from=C(s, "È via"), music="antica_2",
    hook3={"img": F["cy"], "credit": cr(F["cy"], "Mike Peel"), "zoom": (1.0, 1.08), "dark": 0.26},
    scenes=[
        plaque(s, "È via", "EUR · Municipio IX"),
        P(s, "photo", "Ciro Secondo", T("torrino_6b", 5), "Il genio alato di Pasargade, la città di Ciro", "Persia", credit=cr(T("torrino_6b", 5)), zoom=[1.0, 1.1]),
        P(s, "photo", "unisce le", F["pa"], "Pasargade, oggi, in Iran", "enorme.", credit=cr(F["pa"]), zoom=[1.0, 1.1]),
        D(s, "Nel 539", "539 a.C.", "Ciro prende Babilonia"),
        P(s, "photo", "senza combattere,", T("extra_c", 8), "Babilonia: i draghi della porta di Ishtar, oggi a Berlino", "propaganda.", credit=cr(T("extra_c", 8)), zoom=[1.0, 1.1]),
        P(s, "photo", "Per farsi", F["fr"], "Il cilindro di Ciro, d'argilla", "argilla,", credit=cr(F["fr"]), zoom=[1.0, 1.12]),
        P(s, "print", "che viene sepolto", F["tr"], "Il testo del cilindro, in cuneiforme, in una trascrizione", "fondamenta", credit=cr(F["tr"], "T. G. Pinches", "print"), zoom=[1.0, 1.15]),
        D(s, "Il cilindro lo", "1879", "ritrovato", "a Babilonia"),
        P(s, "photo", "Oggi è al", F["cy"], "Il cilindro di Ciro, al British Museum", "British", zoom=[1.15, 1.25]),
        P(s, "print", "Di lui si", T("torrino_6b", 7), "Un bassorilievo di Pasargade, in una tavola dell'Ottocento", "religioni", credit=cr(T("torrino_6b", 7), "New York Public Library", "print"), zoom=[1.0, 1.1]),
        P(s, "photo", "Muore nel", T(s, 18), "La tomba di Ciro, a Pasargade", "Pasargade.", credit=cr(T(s, 18)), zoom=[1.0, 1.1]),
    ],
    closing=closing(s, "E tu, che", "E tu, che"),
    sfx=[],
)

# ---------------------------------------------------------------- Marconi 6 · via della Magliana
s = "marconi_6"
STREET[s] = ("Via", "della Magliana")
F = {k: T(s, i) for k, i in dict(e1=2, e2=3, i1=0, fi=4, dp=27, lx=25, gi=7).items()}
V56[s] = dict(
    zone="Magliana", subs_from=C(s, "È via"), music="rinasc_1",
    hook3={"img": F["e1"], "credit": cr(F["e1"]), "zoom": (1.0, 1.08), "dark": 0.28},
    scenes=[
        plaque(s, "È via", "Magliana · Municipio XI"),
        P(s, "photo", "Un castello", F["e2"], "Il castello della Magliana", "Tevere.", credit=cr(F["e2"]), zoom=[1.0, 1.1]),
        D(s, "Nell'undicesimo", "XI SECOLO", "del monastero", "di Santa Cecilia"),
        P(s, "photo", "Poi i papi", F["i1"], "Dentro il castello della Magliana", "residenza", credit=cr(F["i1"]), zoom=[1.0, 1.1]),
        P(s, "photo", "e Giulio", F["gi"], "Mattonelle con lo stemma di Giulio II, forse dalla Magliana", "Giulio", credit=cr(F["gi"]), zoom=[1.0, 1.1]),
        P(s, "print", "Ma il momento", F["lx"], "Leone X, nel ritratto di Raffaello", "Leone", credit=cr(F["lx"], "Raffaello", "print"), zoom=[1.0, 1.1]),
        D(s, "Ci fa lavorare", "BRAMANTE", "e", "MICHELANGELO"),
        P(s, "photo", "e la villa", F["fi"], "Una finestra del castello", "concerti", credit=cr(F["fi"]), zoom=[1.0, 1.1]),
        P(s, "photo", "Gli allievi", F["dp"], "Dio Padre benedicente, dalla villa della Magliana (bottega di Raffaello)", "Louvre,", credit=cr(F["dp"]), zoom=[1.0, 1.12]),
        P(s, "photo", "Il castello c'è", F["e1"], "Il castello, in via Luigi Ercole Morselli", "Morselli.", zoom=[1.15, 1.25]),
    ],
    closing=closing(s, "E tu, sapevi", "E tu, sapevi"),
    sfx=[],
)

# ---------------------------------------------------------------- Monteverde 5 · via di San Pancrazio
s = "monteverde_5"
STREET[s] = ("Via", "di San Pancrazio")
F = {k: T(s, i) for k, i in dict(ba=21, fa=0, it=8, de=17, pe=23, p68=24).items()}
V56[s] = dict(
    zone="Monteverde", subs_from=C(s, "È via"), music="antica_2",
    hook3={"img": F["pe"], "credit": cr(F["pe"]), "zoom": (1.0, 1.08), "dark": 0.28},
    scenes=[
        plaque(s, "È via", "Monteverde · Municipio XII"),
        D(s, "Pancrazio nasce", "289", "nasce in Frigia"),
        P(s, "photo", "Rimasto orfano,", F["it"], "Dentro la basilica di San Pancrazio", "cristiani.", credit=cr(F["it"]), zoom=[1.0, 1.1]),
        D(s, "Nel 303", "303", "la persecuzione", "di Diocleziano"),
        P(s, "photo", "Pancrazio rifiuta", F["de"], "Nella basilica, il punto dove la tradizione dice che fu ucciso", "ucciso", credit=cr(F["de"]), zoom=[1.0, 1.1]),
        P(s, "photo", "Ha circa", F["fa"], "La facciata di San Pancrazio", "Ha circa", credit=cr(F["fa"]), zoom=[1.0, 1.1]),
        P(s, "photo", "La sua fama", F["p68"], "Porta San Pancrazio", "Porta", credit=cr(F["p68"]), zoom=[1.0, 1.1]),
        P(s, "photo", "diventa Porta", F["pe"], "Porta San Pancrazio, dall'esterno", "diventa", zoom=[1.15, 1.25]),
        P(s, "photo", "Sulla sua tomba", F["fa"], "La basilica di San Pancrazio, sulla via Aurelia antica", "Simmaco", zoom=[1.15, 1.25]),
    ],
    closing=closing(s, "E tu, sei", "E tu, sei"),
    sfx=[],
)

# ---------------------------------------------------------------- Monteverde 6 · piazza Rosolino Pilo
s = "monteverde_6"
STREET[s] = ("Piazza", "Rosolino Pilo")
F = {k: T(s, i) for k, i in dict(pi=0, ma=13, mo=12, bu=15, sm=27, smp=22, an=11, pa=49).items()}
V56[s] = dict(
    zone="Monteverde", subs_from=C(s, "È piazza"), music="otto_1",
    hook3={"img": F["mo"], "credit": cr(F["mo"]), "zoom": (1.0, 1.08), "dark": 0.28},
    scenes=[
        plaque(s, "È piazza", "Monteverde · Municipio XII"),
        P(s, "print", "Rosolino Pilo nasce", F["pi"], None, None, credit=cr(F["pi"], "Storia dei Mille", "print"),
          namecard={"title": "Rosolino Pilo", "sub": "1820-1860, in una stampa dell'epoca", "cue": C(s, "nasce")}, zoom=[1.0, 1.08]),
        D(s, "All'anagrafe", "ROSOLINO", "ma si firmava:", "Rosalino"),
        P(s, "print", "Da giovane", F["ma"], "Rosolino Pilo, in un disegno di Matania", "Borboni,", credit=cr(F["ma"], "Matania", "print"), zoom=[1.0, 1.1]),
        P(s, "photo", "Nel marzo", F["bu"], "Il busto di Rosolino Pilo, a Palermo", "1860", credit=cr(F["bu"]), zoom=[1.0, 1.1]),
        D(s, "spedizione di", "MARZO 1860", "le voci", "su Garibaldi"),
        P(s, "print", "Pilo non aspetta:", F["pa"], "«La partenza dei Mille», dipinto di Tetar van Elven (1889)", "Corrao", credit=cr(F["pa"], "Pierre Tetar van Elven", "print"),
          zoom=[1.0, 1.1], crop=(0.025, 0.05, 0.975, 0.95)),
        D(s, "e il 10", "10 APRILE 1860", "sbarco a Messina"),
        P(s, "print", "In Sicilia", F["an"], "Palermo, maggio 1860, in una stampa", "Palermo", credit=cr(F["an"], "Stampa del 1860", "print"), zoom=[1.0, 1.1]),
        P(s, "print", "Il 21 maggio,", F["sm"], "L'abbazia di San Martino delle Scale, in una xilografia", "Scale,", credit=cr(F["sm"], "Xilografia dell'Ottocento", "print"), zoom=[1.0, 1.1]),
        P(s, "photo", "viene colpito", F["smp"], "San Martino delle Scale, oggi", "testa.", credit=cr(F["smp"]), zoom=[1.0, 1.1]),
        P(s, "photo", "Sei giorni", F["mo"], "Il monumento a Rosolino Pilo, in San Domenico a Palermo", "insorge,", zoom=[1.15, 1.25]),
    ],
    closing=closing(s, "E tu, passando", "E tu, passando"),
    sfx=[],
)

# ---------------------------------------------------------------- Aurelio 5 · via Baldo degli Ubaldi
s = "aurelio_5"
STREET[s] = ("Via", "Baldo degli Ubaldi")
F = {k: T(s, i) for k, i in dict(bu=5, rk=7, la=15, lf=8, pr=0, me=2, ca=12).items()}
V56[s] = dict(
    zone="Aurelio", subs_from=C(s, "È via"), music="medievale_b",
    hook3={"img": F["la"], "credit": cr(F["la"]), "zoom": (1.0, 1.08), "dark": 0.28},
    scenes=[
        plaque(s, "È via", "Aurelio · Municipio XIII"),
        P(s, "print", "Baldo nasce", F["ca"], None, None, credit=cr(F["ca"], "Cristofano dell'Altissimo", "print"),
          namecard={"title": "Baldo degli Ubaldi", "sub": "1327-1400, ritratto di Cristofano dell'Altissimo", "cue": C(s, "nasce")}, zoom=[1.0, 1.08]),
        P(s, "print", "Studia con", F["rk"], "Baldo, in un ritratto inciso", "Bartolo", credit=cr(F["rk"], "Rijksmuseum", "print"), zoom=[1.0, 1.1]),
        P(s, "print", "e diventa", F["bu"], "Baldo, «iurisconsultus», in un ritratto", "professore.", credit=cr(F["bu"], "Ritratto antico", "print"), zoom=[1.0, 1.1]),
        D(s, "Firenze,", "6 UNIVERSITÀ", "Bologna · Perugia · Pisa", "Firenze · Padova · Pavia"),
        P(s, "print", "Fa anche", F["pr"], "La copertina di un suo libro di pratica giudiziaria", "mercanti", credit=cr(F["pr"], "Biblioteca", "print"), zoom=[1.0, 1.1]),
        D(s, "A lui si", "LA CAMBIALE", "il primo studio", "è suo"),
        P(s, "print", "Nel 1390", F["lf"], "Un manoscritto della sua Lectura feudorum", "Pavia,", credit=cr(F["lf"], "BEIC", "print"), zoom=[1.0, 1.12]),
        P(s, "photo", "La sua grande", F["la"], "La lapide di Baldo, all'Università di Pavia", "lapide", credit=cr(F["la"], "Giovanni Dall'Orto"), zoom=[1.05, 1.15]),
        P(s, "photo", "A Roma,", F["me"], "La fermata Baldo degli Ubaldi della metro A", "metro", credit=cr(F["me"]), zoom=[1.0, 1.1]),
    ],
    closing=closing(s, "E tu, in", "E tu, in"),
    sfx=[],
)

# ---------------------------------------------------------------- Aurelio 6 · via di Porta Cavalleggeri
s = "aurelio_6"
STREET[s] = ("Via", "di Porta Cavalleggeri")
F = {k: T(s, i) for k, i in dict(mv=0, pc=8, p18=15, va=19, li=20, gp=25, rk=33).items()}
V56[s] = dict(
    zone="Aurelio", subs_from=C(s, "È via"), music="rinasc_2",
    hook3={"img": F["li"], "credit": cr(F["li"], "Johannes Lingelbach", "print"), "zoom": (1.0, 1.08), "dark": 0.28},
    scenes=[
        plaque(s, "È via", "Aurelio · Municipio XIII"),
        P(s, "print", "Erano la guardia", F["va"], "Porta Cavalleggeri, nell'incisione di Giuseppe Vasi", "cavallo", credit=cr(F["va"], "Giuseppe Vasi", "print"), zoom=[1.0, 1.1]),
        P(s, "photo", "Quando Pio", F["pc"], "Porta Cavalleggeri, oggi", "caserma,", credit=cr(F["pc"]), zoom=[1.0, 1.1]),
        P(s, "print", "Prima si", F["p18"], "Porta Cavalleggeri intorno al 1800", "Torrione.", credit=cr(F["p18"], "Stampa del 1800", "print"), zoom=[1.0, 1.1]),
        D(s, "Il 6 maggio", "6 MAGGIO 1527", "all'alba"),
        P(s, "print", "Una nebbia", F["rk"], "La presa di Roma del 1527, in una stampa", "nebbia", credit=cr(F["rk"], "Rijksmuseum", "print"), zoom=[1.0, 1.1]),
        P(s, "photo", "A guidarli", F["gp"], "L'assalto al Borgo, dipinto su un piatto di Urbino (1540 circa)", "Borbone.", credit=cr(F["gp"], "Bottega di Guido Durantino"), zoom=[1.0, 1.1]),
        P(s, "print", "Poche ore", F["li"], "Il Sacco di Roma, dipinto da Johannes Lingelbach", "archibugiata.", zoom=[1.1, 1.2], **{"from": [0.5, 0.5], "to": [0.4, 0.5]}),
        D(s, "tra loro", "ALMENO IN 6", "rivendicano il colpo:", "tra loro Benvenuto Cellini"),
        P(s, "print", "Poi i soldati", F["rk"], "Roma presa nel 1527, in una stampa", "Sacco", zoom=[1.2, 1.3]),
    ],
    closing=closing(s, "E tu, passando", "E tu, passando", img=F["mv"], credit=cr(F["mv"]), zoom=(1.1, 1.0), chip="Le mura vaticane a Porta Cavalleggeri"),
    sfx=[sfx("battle", C(s, "assalta"), -22, 0.0, dur=3.0, fade_out=1.5)],
)

# ---------------------------------------------------------------- Primavalle 5 · via Federico Borromeo
s = "primavalle_5"
STREET[s] = ("Via", "Federico Borromeo")
F = {k: T(s, i) for k, i in dict(po=10, fa=14, pp=4, pi=29, it=26, mo=0, sc=3).items()}
V56[s] = dict(
    zone="Primavalle", subs_from=C(s, "È via"), music="rinasc_3",
    hook3={"img": F["it"], "credit": cr(F["it"]), "zoom": (1.0, 1.08), "dark": 0.28},
    scenes=[
        plaque(s, "È via", "Primavalle · Municipio XIV"),
        P(s, "print", "Federico Borromeo nasce", F["po"], None, None, credit=cr(F["po"], "attribuito a Giulio Cesare Procaccini", "print"),
          namecard={"title": "Federico Borromeo", "sub": "1564-1631", "cue": C(s, "nasce")}, zoom=[1.0, 1.08]),
        P(s, "photo", "Perde il padre", F["mo"], "Il monumento a Federico Borromeo, all'Ambrosiana", "Carlo", credit=cr(F["mo"], "Giovanni Dall'Orto"), zoom=[1.0, 1.1]),
        D(s, "Nel 1595", "1595", "arcivescovo", "di Milano"),
        P(s, "photo", "E appena", F["pp"], "La prima pietra dell'Ambrosiana, posta da Federico nel 1609", "manoscritti", credit=cr(F["pp"]), zoom=[1.0, 1.1]),
        P(s, "photo", "Con quei libri", F["fa"], "La Biblioteca Ambrosiana, a Milano", "Ambrosiana:", credit=cr(F["fa"]), zoom=[1.0, 1.1]),
        P(s, "photo", "prime biblioteche pubbliche e", F["it"], "Una sala dell'Ambrosiana", "gratuite", zoom=[1.15, 1.25]),
        P(s, "photo", "Nel milleseicentodiciotto", F["pi"], "L'ingresso della Pinacoteca Ambrosiana", "pinacoteca,", credit=cr(F["pi"]), zoom=[1.0, 1.1]),
        P(s, "print", "Due secoli", F["sc"], "Federico Borromeo tra gli appestati, dipinto di Luigi Scaramuccia", "Manzoni", credit=cr(F["sc"], "Luigi Scaramuccia", "print"), zoom=[1.0, 1.1]),
    ],
    closing=closing(s, "E tu, qual", "E tu, qual"),
    sfx=[],
)

# ---------------------------------------------------------------- Primavalle 6 · via Pasquale II
s = "primavalle_6"
STREET[s] = ("Via", "Pasquale II")
F = {k: T(s, i) for k, i in dict(pa=2, ka=19, ki=29, he=22, mo=30, po=36, ch=1).items()}
V56[s] = dict(
    zone="Primavalle", subs_from=C(s, "È via"), music="medievale_b",
    hook3={"img": F["ka"], "credit": cr(F["ka"], "Vinzenz Katzler", "print"), "zoom": (1.0, 1.08), "dark": 0.28},
    scenes=[
        plaque(s, "È via", "Primavalle · Municipio XIV"),
        P(s, "print", "Pasquale Secondo è", F["pa"], None, None, credit=cr(F["pa"], "Oleografia Panigati", "print"),
          namecard={"title": "Pasquale II", "sub": "papa dal 1099 al 1118", "cue": C(s, "1099.")}, zoom=[1.0, 1.08]),
        P(s, "print", "È l'epoca", F["ch"], "Un documento di Pasquale II, del 1101", "investiture:", credit=cr(F["ch"], "Pasquale II", "print"), zoom=[1.0, 1.12]),
        D(s, "Nel 1111", "1111", "l'accordo sembra fatto"),
        P(s, "print", "Il re di", F["he"], "Enrico V, in una miniatura", "Enrico", credit=cr(F["he"], "Miniatura medievale", "print"), zoom=[1.0, 1.1]),
        P(s, "print", "Il 12 febbraio", F["mo"], "L'antica basilica di San Pietro, in un modello", "Pietro.", credit=cr(F["mo"], "Modello", "print"), zoom=[1.0, 1.1]),
        P(s, "print", "Ma i vescovi", F["po"], "Il portico dell'antica San Pietro, in un'incisione", "protestano:", credit=cr(F["po"], "Giovanni Battista Falda", "print"), zoom=[1.0, 1.1]),
        P(s, "print", "Il papa risponde:", F["ki"], "Enrico V e papa Pasquale, nel 1111 (Frank Kirchbach)", "incoronazione.", credit=cr(F["ki"], "Frank Kirchbach", "print"), zoom=[1.0, 1.1]),
        P(s, "print", "E gli uomini", F["ka"], "La cattura di Pasquale II, dipinta da Vinzenz Katzler", "sequestrano,", zoom=[1.1, 1.2], **{"from": [0.5, 0.5], "to": [0.45, 0.5]}),
        P(s, "print", "Roma si ribella,", F["pa"], "Pasquale II, papa prigioniero", "ribella,", zoom=[1.2, 1.3], **{"from": [0.5, 0.4], "to": [0.5, 0.35]}),
        D(s, "per due", "2 MESI", "prigioniero", "in Sabina"),
    ],
    closing=closing(s, "E tu, al", "E tu, al"),
    sfx=[],
)

# ---------------------------------------------------------------- Cassia 5 · via Veientana
s = "cassia_5"
STREET[s] = ("Via", "Veientana")
F = {k: T(s, i) for k, i in dict(te=3, tu=4, mu=6, ma=21, tf=9, po=24).items()}
V56[s] = dict(
    zone="Grottarossa", subs_from=C(s, "È via"), music="antica_4",
    hook3={"img": F["tu"], "credit": cr(F["tu"]), "zoom": (1.0, 1.08), "dark": 0.26},
    scenes=[
        plaque(s, "È via", "Grottarossa · Municipio XV"),
        P(s, "print", "Da Veio,", F["ma"], "Veio, nella carta di William Gell (1834)", "etrusca", credit=cr(F["ma"], "William Gell", "print"), zoom=[1.0, 1.1]),
        D(s, "Nel 396", "396 a.C.", "dopo anni di assedio"),
        P(s, "photo", "Roma nomina", T("extra_c", 23), None, None, credit=cr(T("extra_c", 23)),
          namecard={"title": "Marco Furio Camillo", "sub": "nell'affresco di Taddeo di Bartolo, a Siena", "cue": C(s, "Camillo.")}, zoom=[1.0, 1.08]),
        P(s, "photo", "Camillo fa", F["tu"], "Un cunicolo scavato nel tufo, a Veio", "tunnel", zoom=[1.1, 1.2]),
        P(s, "photo", "I soldati", F["te"], "I resti di un tempio di Veio", "Giunone,", credit=cr(F["te"]), zoom=[1.0, 1.1]),
        P(s, "print", "e aprono", F["mu"], "Le mura di Veio, disegnate da Luigi Canina", "porte", credit=cr(F["mu"], "Luigi Canina", "print"), zoom=[1.0, 1.1]),
        P(s, "photo", "Il bottino", F["po"], "Decorazioni del santuario di Portonaccio, a Veio", "bottino", credit=cr(F["po"]), zoom=[1.0, 1.1]),
        D(s, "E la statua", "GIUNONE REGINA", "portata a Roma"),
        P(s, "photo", "Roma festeggia", F["tf"], "I tufi di Veio, oggi parco", "giorni.", credit=cr(F["tf"]), zoom=[1.0, 1.1]),
        D(s, "Camillo sarà", "5 VOLTE DITTATORE", "il secondo fondatore", "di Roma"),
    ],
    closing=closing(s, "E tu, sulla", "E tu, sulla"),
    sfx=[],
)

# ---------------------------------------------------------------- Cassia 6 · piazzale di Ponte Milvio
s = "cassia_6"
STREET[s] = ("Piazzale", "di Ponte Milvio")
F = {k: T(s, i) for k, i in dict(hd=5, pi=28, sv=0, to=9, mo=20, le=24, rk=31, po=22).items()}
V56[s] = dict(
    zone="Ponte Milvio", subs_from=C(s, "È piazzale"), music="antica_1",
    hook3={"img": F["pi"], "credit": cr(F["pi"], "Giovanni Battista Piranesi", "print"), "zoom": (1.0, 1.08), "dark": 0.28},
    scenes=[
        plaque(s, "È piazzale", "Ponte Milvio · Municipio XV"),
        P(s, "print", "Il ponte, all'inizio", F["rk"], "Ponte Milvio, in una veduta del Settecento", "legno,", credit=cr(F["rk"], "Rijksmuseum", "print"), zoom=[1.0, 1.1]),
        D(s, "probabilmente un", "MOLVIO", "probabilmente", "il costruttore"),
        P(s, "photo", "Nel 109", F["po"], "L'ingresso di Ponte Milvio, sotto la torretta", "109", credit=cr(F["po"]), zoom=[1.0, 1.1]),
        D(s, "censore", "109 a.C.", "il ponte diventa", "di pietra"),
        P(s, "print", "lo ricostruisce", F["pi"], "Le arcate in pietra, nell'incisione di Piranesi", "muratura.", zoom=[1.15, 1.25]),
        P(s, "print", "Nel 63", F["le"], "Cicerone contro Catilina, in una caricatura dell'Ottocento", "Catilina.", credit=cr(F["le"], "John Leech", "print"), zoom=[1.0, 1.1]),
        P(s, "photo", "Proprio su", F["sv"], "Ponte Milvio, sul Tevere", "Volturcio,", credit=cr(F["sv"]), zoom=[1.0, 1.1]),
        D(s, "Sono la prova.", "LE LETTERE", "la prova", "della congiura"),
        P(s, "photo", "Il giorno dopo", F["hd"], "Ponte Milvio oggi", "Senato.", credit=cr(F["hd"]), zoom=[1.0, 1.1]),
        P(s, "photo", "Nel Medioevo", F["to"], "La torretta di Ponte Milvio", "Mollo.", credit=cr(F["to"]), zoom=[1.0, 1.1]),
        P(s, "photo", "E del ponte", F["mo"], "Le arcate di Ponte Milvio", "arcate", credit=cr(F["mo"]), zoom=[1.0, 1.1]),
    ],
    closing=closing(s, "E tu, quando", "E tu, quando"),
    sfx=[],
)

# ---------------------------------------------------------------- Garbatella 6 · via Caffaro
s = "garbatella_6"
STREET[s] = ("Via", "Caffaro")
F = {"cs": T("garbatella_6b", 1), "sg": T("garbatella_6b", 0), "pm": T(s, 31), "md": T(s, 34), "pd": T(s, 29), "em": T(s, 24)}
V56[s] = dict(
    zone="Garbatella", subs_from=C(s, "È via"), music="medievale_b",
    hook3={"img": F["pm"], "credit": cr(F["pm"]), "zoom": (1.0, 1.08), "dark": 0.28},
    scenes=[
        P(s, "print", "e la consegnò", T("garbatella_6", 34), "Una crociata genovese, nelle Cronache di Froissart", "settanta.", credit=cr(T("garbatella_6", 34), "Cronache di Jean Froissart", "print"), zoom=[1.15, 1.25]),
        plaque(s, "È via", "Garbatella · Municipio VIII"),
        P(s, "photo", "Caffaro nasce", F["cs"], None, None, credit=cr(F["cs"]),
          namecard={"title": "Caffaro", "sub": "la sua statua a Genova, alla Villetta Di Negro", "cue": C(s, "nasce")}, zoom=[1.0, 1.08]),
        D(s, "Il primo agosto", "1° AGOSTO 1100", "si imbarca", "per la Terrasanta"),
        P(s, "print", "dove i crociati", F["md"], "Una crociata genovese, nelle Cronache di Froissart", "Gerusalemme.", credit=cr(F["md"], "Cronache di Jean Froissart", "print"), zoom=[1.0, 1.1]),
        P(s, "photo", "E comincia", F["em"], "Genova: la torre degli Embriaci, medievale", "annotare", credit=cr(F["em"]), zoom=[1.0, 1.1]),
        P(s, "photo", "Lo fa di", F["pm"], "Il porto di Genova nel Medioevo, in una ricostruzione", "secolo.", zoom=[1.15, 1.25]),
        D(s, "Nel 1152,", "1152", "consegna il libro", "ai consoli"),
        P(s, "photo", "Loro lo fanno", F["pm"], "Genova nel Medioevo, in una ricostruzione", "notaio,", zoom=[1.2, 1.3], **{"from": [0.3, 0.5], "to": [0.6, 0.5]}),
        P(s, "photo", "e lo conservano", F["pd"], "Genova, l'ingresso del palazzo Ducale", "archivio", credit=cr(F["pd"]), zoom=[1.0, 1.1]),
        P(s, "photo", "Così i suoi", F["cs"], "Caffaro, nella statua della Villetta Di Negro", "laico.", zoom=[1.2, 1.3], **{"from": [0.5, 0.35], "to": [0.5, 0.3]}),
    ],
    closing=closing(s, "E tu, se", "E tu, se"),
    sfx=[sfx("quill", C(s, "annotare"), -20, 0.0, dur=3.0, fade_out=1.0)],
)

# ---------------------------------------------------------------- Torrino 5 · viale Egeo
s = "torrino_5"
STREET[s] = ("Viale", "Egeo")
F = {"fu": T(s, 28), "ci": T(s, 29), "ch": T(s, 47), "or": T(s, 52), "bm": T(s, 25), "ae": T("torrino_5b", 1), "ky": T("torrino_5b", 9)}
V56[s] = dict(
    zone="EUR", subs_from=C(s, "È viale"), music="antica_3",
    hook3={"img": F["ch"], "credit": cr(F["ch"], "Frederic Edwin Church", "print"), "zoom": (1.0, 1.08), "dark": 0.26},
    scenes=[
        plaque(s, "È viale", "EUR · Municipio IX"),
        P(s, "print", "Nel mito greco,", F["ae"], None, None, credit=cr(F["ae"], "Pittore di Codro", "print"),
          namecard={"title": "Egeo", "sub": "re di Atene, su una coppa del V secolo a.C.", "cue": C(s, "Atene.")}, zoom=[1.0, 1.08]),
        D(s, "Ogni anno", "7 + 7", "giovani ateniesi", "per il Minotauro"),
        P(s, "print", "Suo figlio", F["ci"], "Teseo e il Minotauro, dipinto di Cima da Conegliano", "Teseo", credit=cr(F["ci"], "Cima da Conegliano", "print"), zoom=[1.0, 1.1]),
        P(s, "photo", "Il padre gli", F["bm"], "Teseo e il Minotauro, su un vaso greco", "sola:", credit=cr(F["bm"]), zoom=[1.0, 1.1]),
        D(s, "issa le", "VELE BIANCHE", "se Teseo vince"),
        P(s, "print", "Teseo uccide", F["fu"], "Arianna guarda Teseo contro il Minotauro (Füssli)", "Arianna.", credit=cr(F["fu"], "Johann Heinrich Füssli", "print"), zoom=[1.0, 1.1]),
        D(s, "Ma sulla via", "VELE NERE", "Teseo dimentica"),
        P(s, "print", "Egeo vede", F["ch"], "Il mare Egeo, dipinto da Frederic Edwin Church", "nere.", zoom=[1.15, 1.25], **{"from": [0.4, 0.5], "to": [0.6, 0.5]}),
        P(s, "photo", "Crede che", F["ky"], "Egeo, sulla coppa del Pittore di Codro", "mare.", credit=cr(F["ky"]), zoom=[1.1, 1.2]),
        P(s, "print", "Da allora,", F["or"], "Il mar Egeo, nella carta di Abramo Ortelio (1584)", "Egeo.", credit=cr(F["or"], "Abramo Ortelio", "print"), zoom=[1.0, 1.15]),
    ],
    closing=closing(s, "E tu, su", "E tu, su"),
    sfx=[sfx("sea", C(s, "mare."), -20, 0.0, dur=3.0, fade_out=1.5)],
)

# ---------------------------------------------------------------- Ostia 5 · piazza dei Ravennati
s = "ostia_5"
STREET[s] = ("Piazza", "dei Ravennati")
F = {"sc": T(s, 2), "nb": T(s, 1), "bo": T(s, 4), "ac": T(s, 0), "sa": T("ostia_5b", 2),
     "lt": "File:Lido di ostia beach lungomare toscanelli.jpg"}
V56[s] = dict(
    zone="Ostia", subs_from=C(s, "È piazza"), music="otto_2",
    hook3={"img": F["sc"], "credit": cr(F["sc"]), "zoom": (1.0, 1.08), "dark": 0.28},
    scenes=[
        plaque(s, "È piazza", "Ostia Levante · Municipio X"),
        P(s, "photo", "Erano braccianti", F["sc"], "Il monumento agli Scariolanti, a Ostia Antica", "risaie.", zoom=[1.15, 1.25]),
        P(s, "photo", "A Ravenna", F["nb"], "La lapide per Nullo Baldini, tra i fondatori della cooperativa", "cooperativa", credit=cr(F["nb"]), zoom=[1.0, 1.1]),
        M(s, "Nel 1884", "Piazza dei Ravennati, a Ostia Levante", zoom=[1.18, 1.1]),
        D(s, "l'appalto per", "1884", "l'appalto", "della bonifica"),
        P(s, "photo", "Partono in", F["bo"], "Ostia Antica, il borgo dei braccianti", "Bazzini.", credit=cr(F["bo"]), zoom=[1.0, 1.1]),
        P(s, "print", "Quando arrivano,", F["sa"], "Il camposanto di Ostia Antica, dipinto da Sartorio nel 1904", "paglia.", credit=cr(F["sa"], "Giulio Aristide Sartorio", "print"), zoom=[1.0, 1.1]),
        D(s, "E la malaria,", "1 SU 5", "ucciso", "dalla malaria"),
        P(s, "photo", "Si stabiliscono", F["ac"], "Il monumento ad Andrea Costa, nel borgo dei braccianti", "canali", credit=cr(F["ac"]), zoom=[1.0, 1.1]),
        P(s, "photo", "Dove c'erano", F["lt"], "Il lungomare di Ostia, oggi", "Ostia.", credit=cr(F["lt"]), zoom=[1.0, 1.1]),
    ],
    closing=closing(s, "E tu, quando", "E tu, quando"),
    sfx=[],
)

# ---------------------------------------------------------------- Ostia 6 · lungomare Duilio
s = "ostia_6"
STREET[s] = ("Lungomare", "Duilio")
F = {"col": T(s, 0), "ba": T(s, 1), "sp": T(s, 3), "rk": T(s, 4), "qc": T("ostia_6b", 0), "pe": T("ostia_6b", 1),
     "pt": "File:Pontile di Lido di Ostia, Lido di Ostia Pier, March 2020.jpeg"}
V56[s] = dict(
    zone="Ostia", subs_from=C(s, "È lungomare"), music="antica_1",
    hook3={"img": F["col"], "credit": cr(F["col"]), "zoom": (1.0, 1.08), "dark": 0.26},
    scenes=[
        plaque(s, "È lungomare", "Ostia Levante · Municipio X"),
        D(s, "Gaio Duilio", "260 a.C.", "console:", "Gaio Duilio"),
        P(s, "print", "Cartagine domina", F["pe"], "Una nave da guerra romana, in un disegno", "terraferma.", credit=cr(F["pe"], "Disegno", "print"), zoom=[1.0, 1.1]),
        P(s, "print", "Allora Duilio", F["qc"], "Il «corvo»: il ponte con l'uncino, in una ricostruzione", "corvo.", credit=cr(F["qc"], "Lutatius", "print"), zoom=[1.0, 1.1]),
        D(s, "A Milazzo,", "MILAZZO", "260 a.C."),
        P(s, "print", "i corvi si", F["qc"], "Il corvo si abbatte sulla nave nemica", "agganciano.", zoom=[1.2, 1.3], **{"from": [0.4, 0.5], "to": [0.6, 0.5]}),
        P(s, "print", "I Romani passano", F["pe"], "Una nave romana, con i ponti per l'abbordaggio", "terra.", zoom=[1.2, 1.3]),
        D(s, "Cartagine perde.", "VITTORIA", "la prima di Roma", "in mare"),
        P(s, "print", "Duilio ottiene", F["sp"], "La colonna rostrata di Duilio, in una stampa del Cinquecento", "trionfo,", credit=cr(F["sp"], "Speculum Romanae Magnificentiae", "print"), zoom=[1.0, 1.1]),
        P(s, "photo", "e nel Foro", F["col"], "La colonna rostrata, ai Musei Capitolini", "rostri", zoom=[1.1, 1.2]),
        P(s, "photo", "La colonna è", F["ba"], "La base antica, con l'iscrizione", "base,", credit=cr(F["ba"]), zoom=[1.0, 1.12]),
    ],
    closing=closing(s, "E tu, dal", "E tu, dal", img=F["pt"], credit=cr(F["pt"]), zoom=(1.1, 1.0), chip="Il pontile di Ostia"),
    sfx=[sfx("sea", C(s, "Milazzo,"), -21, 0.0, dur=3.0, fade_out=1.5)],
)

# ---------------------------------------------------------------- Marconi 5 · via Giuseppe Ravizza
s = "marconi_5"
STREET[s] = ("Via", "Giuseppe Ravizza")
F = {"bk": T(s, 31), "t1": T("marconi_5c", 24), "t2": T("marconi_5c", 31), "t3": T(s, 13), "pk": "File:Piano (AM 1998.60.170-1).jpg"}
V56[s] = dict(
    zone="Marconi", subs_from=C(s, "È via"), music="otto_3",
    hook3={"img": F["t1"], "credit": cr(F["t1"]), "zoom": (1.0, 1.08), "dark": 0.28},
    scenes=[
        plaque(s, "È via", "Marconi · Municipio XI"),
        D(s, "Giuseppe Ravizza nasce", "NOVARA, 1811"),
        P(s, "print", "Si laurea", F["bk"], "Un libro di storia scritto da Giuseppe Ravizza", "tutore.", credit=cr(F["bk"], "Giuseppe Ravizza", "print"), zoom=[1.0, 1.1]),
        P(s, "photo", "Ma la toga", F["t2"], "Una macchina per scrivere dell'Ottocento, al Museo della Scienza di Milano", "macchina.", credit=cr(F["t2"]), zoom=[1.0, 1.1]),
        M(s, "si mette a", "Via Giuseppe Ravizza, a Marconi", zoom=[1.18, 1.1]),
        D(s, "costruisce il", "1837", "il primo prototipo"),
        P(s, "photo", "con i tasti", F["pk"], "I tasti di un pianoforte dell'Ottocento", "pianoforte.", credit=cr(F["pk"], "Auckland Museum"), zoom=[1.1, 1.25], **{"from": [0.5, 0.6], "to": [0.5, 0.7]}),
        D(s, "Per questo", "CEMBALO SCRIVANO", "il nome della sua macchina"),
        P(s, "photo", "Nel 1855", F["t3"], "Una macchina per scrivere a indice, al Museo della Scienza di Milano", "brevetta.", credit=cr(F["t3"]), zoom=[1.0, 1.1]),
        D(s, "L'anno dopo", "MEDAGLIA D'ORO", "Torino, 1856"),
        P(s, "photo", "Lo mette", F["t1"], "Una macchina per scrivere dell'Ottocento", "lire,", zoom=[1.15, 1.25]),
        P(s, "print", "E finché", F["bk"], "Il nome di Giuseppe Ravizza, sul suo libro", "primo.", zoom=[1.2, 1.3], **{"from": [0.5, 0.6], "to": [0.5, 0.65]}),
    ],
    closing=closing(s, "E tu, in", "E tu, in"),
    sfx=[],
)
