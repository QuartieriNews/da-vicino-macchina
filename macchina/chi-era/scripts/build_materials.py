#!/usr/bin/env python3
"""Materiale delle 15 puntate di «Chi era?»: testo, immagini, scene e crediti.

  python3 build_materials.py [slug ...]     scrive material/<slug>.json e controlla gli appigli (cue) nel testo
Le immagini si indicano con il titolo del file su Wikimedia Commons; il percorso locale viene da data/img/credits.json.
"""
import json, os, re, sys, unicodedata

ROOT = "/home/claude/davicino"
DB = json.load(open(f"{ROOT}/data/img/credits.json"))
REC = f"{ROOT}/data/audio/battistini_1906.ogg"


def P(title):
    if title in DB:
        return DB[title]["path"]
    # titolo lungo scritto a memoria: basta che l'inizio sia unico
    stem = title.rsplit(".", 1)[0][:60]
    hits = [k for k in DB if k.startswith(stem)]
    if len(hits) == 1:
        return DB[hits[0]]["path"]
    raise SystemExit(f"immagine non scaricata o ambigua: {title} ({len(hits)})")


def norm(w):
    w = unicodedata.normalize("NFD", w.lower())
    w = "".join(c for c in w if unicodedata.category(c) != "Mn")
    return re.sub(r"[^\w]", "", w)


CIAO = "Ci passi ogni giorno."
SFX = f"{ROOT}/data/sfx"
# Aurelio è il prototipo della versione 2: più tagli, dettagli sui dipinti, neve e fuoco animati, effetti sonori
AURELIO_SCENES = [
    {"type": "print", "cue": "Ildebrando", "img": "File:Gregorius VII. Gregorio VII.jpg", "credit": "G. B. de' Cavalieri, 1580 circa · pubblico dominio",
     "crop": [0.12, 0.1, 0.88, 0.8], "zoom": [1.0, 1.07],
     "namecard": {"title": "Ildebrando di Soana", "sub": "il futuro Gregorio VII", "cue": "nasce"}},
    {"type": "print", "cue": ["nel", 1], "img": "File:Exultet Rolls of Southern Italy, detail of Pope Gregory VII.jpg",
     "credit": "Rotolo dell'Exultet, 1087 circa · pubblico dominio", "zoom": [1.0, 1.07],
     "chip": {"text": "1073 · papa Gregorio VII", "cue": ["papa", 1]}},
    {"type": "print", "cue": "Vuole", "img": "File:Investiturewoodcut.png", "credit": "Da P. Van Ness Myers, 1905 · ReneeWrites, CC BY 4.0", "zoom": [1.0, 1.06],
     "chip": {"text": "La lotta per le investiture", "cue": ["papa", 2]}},
    {"type": "print", "cue": "Quando", "img": "File:Friedrich Hottenroth - Henry IV laughs about his excommunication, 1076.jpg",
     "credit": "Friedrich Hottenroth, 1875 circa · pubblico dominio", "zoom": [1.0, 1.07],
     "namecard": {"title": "Enrico IV", "sub": "re di Germania · scomunicato nel 1076", "cue": ["Enrico", 1]}},
    {"type": "photo", "cue": ["Nel", 2], "img": "File:Каносса.jpg", "credit": "Eduard Schwoiser, 1862 · pubblico dominio",
     "zoom": [1.0, 1.10], "from": [0.5, 0.40], "to": [0.42, 0.52], "fx": {"kind": "snow", "seed": 5},
     "chip": {"text": "Canossa · gennaio 1077", "cue": "1077,"}},
    {"type": "photo", "cue": ["Enrico", 2], "img": "File:Henry IV the Holy Roman Emperor waiting for 3 days in Canossa.jpg",
     "credit": "Libro dei martiri di John Foxe, 1563 · pubblico dominio", "zoom": [1.05, 1.16], "from": [0.38, 0.60], "to": [0.55, 0.58],
     "fx": {"kind": "snow", "seed": 5}, "dark": 0.5,
     "quote": {"lines": ["tre giorni", "e tre notti"], "cue": ["tre", 1], "size": 120, "pitch": 128}},
    {"type": "photo", "cue": "davanti", "img": "File:Mathilde und Hugo von Cluny als Fürsprecher Heinrichs IV. (cropped).jpg",
     "credit": "Donizone, Vita di Matilde, 1115 circa · pubblico dominio", "zoom": [1.0, 1.06], "from": [0.36, 0.55], "to": [0.62, 0.48],
     "chip": {"text": "Enrico chiede a Matilde di Canossa di intercedere", "cue": "Canossa,"}},
    {"type": "photo", "cue": ["Da", 1], "img": "File:Canossa castle - castello di Canossa.jpg", "credit": "Foto Fabiour · CC BY-SA 4.0",
     "zoom": [1.0, 1.07], "dark": 0.2, "quote": {"lines": ["«andare", "a Canossa»"], "cue": "andare", "size": 130, "pitch": 140}},
    {"type": "print", "cue": ["Ma", 2], "img": "File:Exil und Tod Gregors VII..JPG", "credit": "Cronaca di Ottone di Frisinga, XII secolo · pubblico dominio",
     "crop": [0.03, 0.03, 0.93, 0.285], "maxw": 940, "top": 470, "zoom": [1.0, 1.07],
     "chip": {"text": "1084 · Enrico IV a Roma, Gregorio in fuga", "cue": "1084"}},
    {"type": "photo", "cue": ["Gregorio", 4], "img": "File:Piranesi-16056.jpg", "credit": "G. B. Piranesi, 1754 circa · pubblico dominio",
     "zoom": [1.0, 1.08], "from": [0.40, 0.48], "to": [0.42, 0.44], "chip": {"text": "Castel Sant'Angelo", "cue": "Castel"}},
    {"type": "print", "cue": ["Lo", 2], "img": "File:Lodovico Pogliaghi - The Normans sacking Rome, 1084.png", "credit": "Lodovico Pogliaghi, 1892 · pubblico dominio",
     "zoom": [1.0, 1.08], "fx": {"kind": "fire", "cue": "saccheggiano"},
     "chip": {"text": "Il sacco dei Normanni di Roberto il Guiscardo", "cue": "Normanni,"}},
    {"type": "print", "cue": "Costretto", "img": "File:Exil und Tod Gregors VII..JPG", "credit": "Cronaca di Ottone di Frisinga, XII secolo · pubblico dominio",
     "crop": [0.03, 0.285, 0.93, 0.56], "maxw": 940, "top": 470, "zoom": [1.0, 1.07]},
    {"type": "photo", "cue": "Salerno", "img": "File:Tomb of Gregorius VII 2.jpg", "credit": "Foto Adert · CC BY-SA 4.0",
     "zoom": [1.0, 1.07], "from": [0.5, 0.55], "to": [0.5, 0.62], "chip": {"text": "Salerno · la sua tomba, in cattedrale", "cue": ["nel", 4]}},
]
AURELIO_SFX = [
    {"file": f"{SFX}/bells_toll.wav", "cue": ["papa", 1], "offset": -0.15, "gain_db": -14},
    {"file": f"{SFX}/blizzard.wav", "cue": ["Nel", 2], "offset": -0.7, "gain_db": -16.5},
    {"file": f"{SFX}/gate_reverb.wav", "cue": "chiude", "offset": 0.0, "gain_db": -7},
    {"file": f"{SFX}/fire.wav", "cue": "saccheggiano", "offset": -0.3, "gain_db": -17, "dur": 4.6, "fade_out": 1.5},
]

EP = {}

# ---------------------------------------------------------------- I · Prati
EP["prati"] = dict(
    account="Prati", color="#8E3B46", mun="I", music="bed_b",
    street={"kind": "Via", "name": "Cola di Rienzo"}, hook=CIAO,
    narration="Via Cola di Rienzo. Ci passi ogni giorno. Ma chi era? Nicola di Lorenzo nasce a Roma nel 1313, figlio di un oste e di una lavandaia. "
              "Diventa notaio e oratore brillante, e nel 1347 sale in Campidoglio e governa Roma con il titolo di tribuno. "
              "Cacciato dalla città, fugge travestito da frate. Quando torna, il popolo gli si rivolta contro: prova a scappare vestito da poveraccio, "
              "ma lo riconoscono dai braccialetti dorati, e lo uccidono. Era il 1354. Ora lo sai: nel 1889 il nuovo rione Prati gli dedicò la sua strada principale.",
    opening={"img": "File:Mercato dell' Unità - Via Cola di Rienzo - Roma.jpg", "credit": "Foto Jordiferrer · CC BY-SA 4.0", "from": [0.5, 0.5], "to": [0.46, 0.5]},
    scenes=[
        {"type": "photo", "cue": "Nicola", "img": "File:Roma - Monumento a Cola di Rienzo.jpg", "credit": "Foto Piroetta · CC BY-SA 4.0",
         "zoom": [1.0, 1.08], "from": [0.5, 0.42], "to": [0.5, 0.36],
         "namecard": {"title": "Cola di Rienzo", "sub": "tribuno di Roma · 1313–1354", "cue": "Lorenzo"}},
        {"type": "print", "cue": "Diventa", "img": "File:Cola di Rienzo brings the new constitution to the Romans.jpg", "credit": "Hermann Vogel · pubblico dominio",
         "chip": {"text": "1347 · tribuno di Roma", "cue": "tribuno"}},
        {"type": "print", "cue": "Cacciato", "img": "File:Giovanni Battista Piranesi, Piazza del Campidoglio, 1774, KKSgb9860-111, Statens Museum for Kunst.jpg",
         "credit": "G. B. Piranesi, 1774 · pubblico dominio", "maxw": 1000, "crop": [0.03, 0.04, 0.97, 0.96],
         "chip": {"text": "Il Campidoglio, inciso da Piranesi", "cue": "torna"}},
        {"type": "date", "cue": ["Era", 2], "big": "1354", "small": ["8 ottobre"]},
    ],
    closing={"cue": "Ora", "img": "File:Via cola di rienzo.jpg", "credit": "Cartolina d'epoca · pubblico dominio", "from": [0.5, 0.5]},
    credits_short="Jordiferrer (CC BY-SA 4.0); Piroetta (CC BY-SA 4.0); Hermann Vogel; G. B. Piranesi, 1774; cartolina d'epoca (pubblico dominio).",
)

# ---------------------------------------------------------------- II · Trieste-Salario
EP["trieste"] = dict(
    account="Trieste-Salario", color="#2F5D8A", mun="II", music="bed_a",
    street={"kind": "Viale", "name": "Regina Margherita"}, hook=CIAO,
    narration="Viale Regina Margherita. Ci passi ogni giorno. Ma chi era? Margherita di Savoia, nata a Torino nel 1851, fu la prima regina d'Italia, moglie di Umberto Primo. "
              "Tra i tanti omaggi popolari che le furono dedicati c'è anche la pizza Margherita. Era un'alpinista esperta, cosa rara per una donna del suo tempo: "
              "nel 1893 salì di persona sul Monte Rosa per inaugurare la Capanna Margherita, ancora oggi il rifugio più alto d'Europa. "
              "E fu grazie a una borsa di studio concessa da lei che il giovane Giacomo Puccini poté studiare al Conservatorio di Milano. "
              "Ora lo sai: questo viale porta il nome della prima regina d'Italia.",
    display=[["Umberto", "Primo.", "I."]],
    opening={"img": "File:Roma - Salario - Viale Regina Margherita.jpg", "credit": "Foto Markos90 · CC BY-SA 3.0", "from": [0.5, 0.55], "to": [0.5, 0.5]},
    scenes=[
        {"type": "print", "cue": ["Margherita", 2], "img": "File:Ritratto di S.M. Margherita di Savoia.png", "credit": "Pasquale Di Criscito, 1878 · pubblico dominio",
         "namecard": {"title": "Margherita di Savoia", "sub": "prima regina d'Italia · 1851–1926", "cue": "nata"}},
        {"type": "photo", "cue": "Tra", "img": "File:Pizza-napoletana.jpg", "credit": "Foto Fabryx98 · CC BY-SA 4.0", "zoom": [1.0, 1.08],
         "chip": {"text": "La pizza Margherita", "cue": "pizza"}},
        {"type": "print", "cue": ["Era", 2], "img": "File:16-12-30 Margherita di Savoia - Giuseppe Bertini (1890).jpg",
         "credit": "Giuseppe Bertini, 1890 · foto Bettylella, CC BY-SA 4.0", "crop": [0.21, 0.15, 0.79, 0.80]},
        {"type": "print", "cue": "1893", "img": "File:Capanna Regina Margherita from Southwest.jpg", "credit": "Foto Capricorn4049 · CC BY-SA 4.0", "maxw": 1000,
         "chip": {"text": "Monte Rosa · la Capanna Margherita", "cue": "Capanna"}},
        {"type": "date", "cue": "E", "big": "1880", "small": ["una borsa di studio della regina", "per il giovane Giacomo Puccini"]},
    ],
    closing={"cue": "Ora", "img": "File:Viale Regina Margherita (Roma) - panoramio.jpg", "credit": "Foto Antonio Buttinelli · CC BY-SA 3.0", "from": [0.5, 0.5]},
    credits_short="Markos90 (CC BY-SA 3.0); Pasquale Di Criscito, 1878 (pubblico dominio); Fabryx98, Bettylella, Capricorn4049 (CC BY-SA 4.0); Antonio Buttinelli (CC BY-SA 3.0).",
)

# ---------------------------------------------------------------- III · Montesacro
EP["montesacro"] = dict(
    account="Montesacro", color="#4F6B3A", mun="III", music="bed_b",
    street={"kind": "Piazza", "name": "Menenio Agrippa"}, hook=CIAO,
    narration="Piazza Menenio Agrippa. Ci passi ogni giorno. Ma chi era? Agrippa Menenio fu console di Roma nel 503 avanti Cristo. "
              "Nove anni dopo, secondo la tradizione, la plebe in rivolta contro i patrizi lasciò la città e si ritirò proprio qui, sul Monte Sacro. "
              "A convincerla a tornare fu lui, con un racconto: se le braccia smettono di lavorare, lo stomaco resta senza cibo, e alla fine deperisce tutto il corpo, braccia comprese. "
              "Morì poco dopo, così povero che il funerale lo pagò lo Stato, e la plebe fece una colletta per i suoi figli. "
              "Ora lo sai: questa piazza ricorda l'uomo che fece scendere la plebe dal Monte Sacro.",
    opening={"img": "File:Roma - Ponte Nomentano - 202109231154.jpg", "credit": "Foto Lolli 6207 · CC BY-SA 4.0", "from": [0.5, 0.5], "to": [0.5, 0.45]},
    scenes=[
        {"type": "date", "cue": ["Agrippa", 2], "big": "503", "small": ["avanti Cristo"], "top": 500,
         "namecard": {"title": "Menenio Agrippa", "sub": "console di Roma · morto nel 493 a.C.", "cue": "console"}},
        {"type": "print", "cue": "Nove", "img": "File:Uprising of the plebeyans, c. 494 (First secessio plebis).jpg", "credit": "Incisione del 1872 circa · pubblico dominio", "maxw": 1000,
         "chip": {"text": "494 a.C. · la plebe sul Monte Sacro", "cue": "Sacro"}},
        {"type": "photo", "cue": ["A", 1], "img": "File:Q16 Montesacro - riserva Valle Aniene 2989.JPG", "credit": "Foto Lalupa · CC BY-SA 3.0", "zoom": [1.0, 1.08], "dark": 0.25,
         "quote": {"lines": ["le braccia", "e lo stomaco"], "cue": "braccia", "size": 112}},
        {"type": "print", "cue": "Morì", "img": "File:L06 739 Mausoleum von Menenius Agrippa.jpg", "credit": "Foto Falk2 · CC BY-SA 4.0", "maxw": 1000,
         "chip": {"text": "Via Nomentana · il sepolcro detto di Menenio Agrippa", "cue": "funerale"}},
    ],
    closing={"cue": "Ora", "img": "File:Monte Sacro (Rome) from Ryanair aircraft.jpg", "credit": "Foto Luca Aless · CC BY-SA 3.0", "from": [0.5, 0.5]},
    credits_short="Lolli 6207, Falk2 (CC BY-SA 4.0); incisione del 1872 circa (pubblico dominio); Lalupa, Luca Aless (CC BY-SA 3.0).",
)

# ---------------------------------------------------------------- IV · Pietralata
EP["pietralata"] = dict(
    account="Pietralata", color="#A1462F", mun="IV", music="bed_a",
    street={"kind": "Via", "name": "Galla Placidia"}, hook=CIAO,
    narration="Via Galla Placidia. Ci passi ogni giorno. Ma chi era? Figlia dell'imperatore Teodosio, Galla Placidia nasce a Costantinopoli alla fine del quarto secolo. "
              "Ancora giovane finisce ostaggio dei Visigoti, e poi diventa la loro regina, sposando il re Ataulfo. "
              "Rimasta vedova, torna dai Romani, sposa il generale Costanzo, che diventerà imperatore, e riceve il titolo di Augusta. "
              "Quando il figlio Valentiniano sale al trono da bambino, è lei a governare l'Impero d'Occidente, per dodici anni. "
              "A Ravenna, sotto un cielo di stelle, c'è il mausoleo che porta il suo nome. Ora lo sai: questa via porta il nome di un'imperatrice.",
    opening={"img": "File:Chiesa san michele arcangelo a pietralata.JPG", "credit": "Foto Marten253 · CC BY-SA 3.0", "from": [0.5, 0.5], "to": [0.5, 0.46]},
    scenes=[
        {"type": "photo", "cue": "Figlia", "img": "File:Ravenna, Mausoleo di Galla Placidia, Mosaic 008.JPG", "credit": "Foto Mattis · CC BY-SA 3.0", "zoom": [1.0, 1.08],
         "namecard": {"title": "Galla Placidia", "sub": "imperatrice · 390 circa – 450", "cue": ["Galla", 2]}},
        {"type": "print", "cue": "Ancora", "img": "File:Hermann Knackfuß - Galla Placidia with Alarich.jpg", "credit": "Hermann Knackfuß · pubblico dominio", "maxw": 1000,
         "chip": {"text": "Galla Placidia tra i Visigoti, di Hermann Knackfuß", "cue": "ostaggio"}},
        {"type": "print", "cue": "sposando", "img": "File:Athaulf's Vermählung mit Placidia - Oscar Pletsch, 1855 - Die deutsche Geschichte in Bildern, 1862.jpg",
         "credit": "Oscar Pletsch, 1855 · pubblico dominio", "maxw": 1000, "chip": {"text": "414 · le nozze con Ataulfo", "cue": "Ataulfo"}},
        {"type": "coin", "cue": "sposa", "img": "File:GallaPlacidia.JPG", "credit": "Foto Smalljim · CC BY-SA 3.0", "circle": [0.52, 0.48, 0.44],
         "chip": {"text": "Galla Placidia Augusta su un medaglione d'oro", "cue": "Augusta"}},
        {"type": "date", "cue": "Quando", "big": "12 anni", "small": ["al governo dell'Impero d'Occidente", "per il figlio Valentiniano"]},
        {"type": "photo", "cue": "Ravenna", "img": "File:Mausoleum of Galla Placidia ceiling mosaics.jpg", "credit": "Foto Petar Milošević · CC BY-SA 4.0", "zoom": [1.0, 1.09],
         "chip": {"text": "Ravenna · Mausoleo di Galla Placidia", "cue": "mausoleo"}},
    ],
    closing={"cue": "Ora", "img": "File:Chiesa san michele arcangelo a pietralata.JPG", "credit": "Foto Marten253 · CC BY-SA 3.0", "from": [0.5, 0.5]},
    credits_short="Marten253, Mattis, Smalljim (CC BY-SA 3.0); Hermann Knackfuß; Oscar Pletsch, 1855 (pubblico dominio); Petar Milošević (CC BY-SA 4.0).",
)

# ---------------------------------------------------------------- V · Centocelle
EP["centocelle"] = dict(
    account="Centocelle", color="#6A4C8C", mun="V", music="bed_b",
    street={"kind": "Piazza", "name": "San Felice da Cantalice"}, hook="Ci passi davanti alla chiesa.",
    narration="Piazza San Felice da Cantalice. Ci passi davanti alla chiesa. Ma chi era? Felice nasce nel 1515 a Cantalice, in una famiglia di contadini poveri. "
              "Fa il pastore e il bracciante fino a ventotto anni, poi entra tra i frati cappuccini. "
              "Lo mandano a Roma, e per quarant'anni gira scalzo per le strade con un sacco sulle spalle, a chiedere l'elemosina per i poveri e i malati. "
              "A chi gli dà qualcosa risponde «Deo gratias», e così lo chiamano Frate Deo gratias. Nel 1712 diventa il primo cappuccino proclamato santo. "
              "Ora lo sai: la chiesa di questa piazza è dedicata a lui.",
    opening={"img": "File:Prenestino-Centocelle - S. Felice da Cantalice 1.JPG", "credit": "Foto Croberto68 · CC BY-SA 3.0", "from": [0.5, 0.5], "to": [0.5, 0.45]},
    scenes=[
        {"type": "photo", "cue": ["Felice", 2], "img": "File:Cantalice - Torre del Cassero.JPG", "credit": "Foto 66colpi · CC BY-SA 4.0", "zoom": [1.0, 1.08],
         "namecard": {"title": "Felice da Cantalice", "sub": "frate cappuccino · 1515–1587", "cue": "nasce"}},
        {"type": "print", "cue": "Fa", "img": "File:Carlo Ceresa - The Vision of St Felix of Cantalice - WGA04651.jpg", "credit": "Carlo Ceresa · pubblico dominio",
         "chip": {"text": "San Felice da Cantalice, dipinto di Carlo Ceresa", "cue": "cappuccini"}},
        {"type": "print", "cue": ["Lo", 1], "img": "File:Rubens Felice da Cantalice.JPG", "credit": "Cerchia di Rubens · pubblico dominio",
         "chip": {"text": "Con il sacco del questuante", "cue": "sacco"}},
        {"type": "photo", "cue": ["chi", 2], "img": "File:Prenestino-Centocelle - S. Felice da Cantalice 3.JPG", "credit": "Foto Croberto68 · CC BY-SA 3.0", "zoom": [1.0, 1.07], "dark": 0.30, "from": [0.5, 0.42], "to": [0.5, 0.38],
         "quote": {"lines": ["«Deo gratias»"], "cue": "Deo", "size": 130}},
        {"type": "date", "cue": ["Nel", 2], "big": "1712", "small": ["il primo cappuccino", "proclamato santo"]},
    ],
    closing={"cue": "Ora", "img": "File:Prenestino-Centocelle - S. Felice da Cantalice 1.JPG", "credit": "Foto Croberto68 · CC BY-SA 3.0", "from": [0.5, 0.5]},
    credits_short="Croberto68 (CC BY-SA 3.0); 66colpi (CC BY-SA 4.0); Carlo Ceresa; cerchia di Rubens (pubblico dominio).",
)

# ---------------------------------------------------------------- VI · Torre Angela
EP["torreangela"] = dict(
    account="Torre Angela", color="#A85A22", mun="VI", music="bed_a",
    street={"kind": "Via", "name": "Amico Aspertini"}, hook=CIAO,
    narration="Via Amico Aspertini. Ci passi ogni giorno. Ma chi era? Un pittore del Rinascimento, nato a Bologna intorno al 1474, figlio e fratello di pittori. "
              "Giorgio Vasari lo descrive come un tipo eccentrico, così veloce da sembrare incredibile: era ambidestro, e dipingeva il chiaro con una mano e lo scuro con l'altra, nello stesso momento. "
              "Da giovane viene a Roma con il padre, e passa le giornate tra rovine, chiese e grotte a disegnare sarcofagi e statue antiche. "
              "Tornato a Bologna, affresca l'oratorio di Santa Cecilia insieme a Francesco Francia e Lorenzo Costa. "
              "Ora lo sai: questa via porta il nome di un pittore con due mani da maestro.",
    opening={"img": "File:Station of Line C Metro in Rome Torre Angela.JPG", "credit": "Foto Livioandronico2013 · CC BY-SA 4.0", "from": [0.5, 0.5], "to": [0.46, 0.5]},
    scenes=[
        {"type": "photo", "cue": "Un", "img": "File:Amico Aspertini - Saint Sebastian.jpg", "credit": "Amico Aspertini, San Sebastiano · pubblico dominio",
         "zoom": [1.0, 1.06], "from": [0.5, 0.30], "to": [0.5, 0.40],
         "namecard": {"title": "Amico Aspertini", "sub": "pittore · 1474 circa – 1552", "cue": "pittore"}},
        {"type": "photo", "cue": "Giorgio", "img": "File:Amico aspertini (attr.), adorazione dei magi con stemma vitelli, 01.jpg",
         "credit": "Amico Aspertini (attr.) · foto Francesco Bini, CC BY-SA 4.0", "zoom": [1.0, 1.08], "dark": 0.30,
         "quote": {"lines": ["il chiaro con una mano,", "lo scuro con l'altra"], "cue": "chiaro", "size": 92, "pitch": 104}},
        {"type": "print", "cue": ["Da", 2], "img": "File:Aspertini wolfegg.jpg", "credit": "Amico Aspertini, Codex Wolfegg · pubblico dominio", "maxw": 1000,
         "chip": {"text": "Disegni dall'antico, Codex Wolfegg", "cue": "sarcofagi"}},
        {"type": "print", "cue": "Tornato", "img": "File:Amico Aspertini, Oratorio di Santa Cecilia, Martyrdom of Valerian and his brother Tiburtius.jpg",
         "credit": "Amico Aspertini · pubblico dominio", "chip": {"text": "Bologna · Oratorio di Santa Cecilia", "cue": "Cecilia"}},
    ],
    closing={"cue": "Ora", "img": "File:Station of Line C Metro in Rome Torre Angela.JPG", "credit": "Foto Livioandronico2013 · CC BY-SA 4.0", "from": [0.5, 0.5]},
    credits_short="Livioandronico2013 (CC BY-SA 4.0); Amico Aspertini (pubblico dominio); Francesco Bini (CC BY-SA 4.0).",
)

# ---------------------------------------------------------------- VII · Cinecittà
EP["cinecitta"] = dict(
    account="Cinecittà", color="#23434F", mun="VII", music="bed_b",
    street={"kind": "Viale", "name": "San Giovanni Bosco"}, hook="Ci passi sotto la grande cupola.",
    narration="Viale San Giovanni Bosco. Ci passi sotto la grande cupola. Ma chi era? Giovanni Bosco nasce nel 1815 a Castelnuovo d'Asti, figlio di contadini. "
              "Da ragazzo impara i giochi di prestigio e le acrobazie dei saltimbanchi: così attira i coetanei, ma prima dello spettacolo li fa pregare. "
              "Per pagarsi gli studi fa il garzone, il cameriere, lo stalliere. Diventato prete a Torino, apre l'oratorio di Valdocco, e fonda i Salesiani. "
              "Ora lo sai: la basilica consacrata qui nel 1959 porta il suo nome, e anche questo viale.",
    opening={"img": "File:Roma - Basilica di San Giovanni Bosco - 2023-10-01 01-43-14 001.JPG", "credit": "Foto Justinawind · CC BY-SA 4.0", "from": [0.5, 0.5], "to": [0.5, 0.45]},
    scenes=[
        {"type": "photo", "cue": ["Giovanni", 2], "img": "File:Lyon 5e - Cimetière de Loyasse - Allée 6 - Tombe des Salésiens de Don Bosco - Statue (Pierre Vermare).jpg",
         "credit": "Statua di Pierre Vermare · foto Romainbehar, CC0", "zoom": [1.0, 1.07], "from": [0.5, 0.35], "to": [0.5, 0.30],
         "namecard": {"title": "Giovanni Bosco", "sub": "sacerdote · 1815–1888", "cue": "nasce"}},
        {"type": "date", "cue": "Da", "big": "SALTIMBANCO", "small": ["giochi di prestigio e acrobazie", "per portare i ragazzi a pregare"]},
        {"type": "date", "cue": "Per", "big": "GARZONE", "small": ["cameriere, stalliere:", "così si paga gli studi"]},
        {"type": "photo", "cue": "Diventato", "img": "File:StatuaSanGiovanniBoscoValdocco.JPG", "credit": "Foto Georgius LXXXIX · CC BY 3.0", "zoom": [1.0, 1.07],
         "chip": {"text": "Torino · Valdocco", "cue": "Valdocco"}},
    ],
    closing={"cue": "Ora", "img": "File:Chiesa Parrocchiale di San Giovanni Bosco (Rome) in 2022.01.jpg", "credit": "Foto CAPTAIN RAJU · CC BY-SA 4.0", "from": [0.5, 0.5]},
    credits_short="Justinawind, CAPTAIN RAJU (CC BY-SA 4.0); statua di Pierre Vermare, foto Romainbehar (CC0); Georgius LXXXIX (CC BY 3.0).",
)

# ---------------------------------------------------------------- VIII · Garbatella
EP["garbatella"] = dict(
    account="Garbatella", color="#B04E37", mun="VIII", music="bed_a",
    street={"kind": "Piazza", "name": "Benedetto Brin"}, hook=CIAO,
    narration="Piazza Benedetto Brin. Ci passi ogni giorno. Ma chi era? Benedetto Brin, torinese, classe 1833, era un ingegnere navale. "
              "Progettò le corazzate Duilio e Dandolo, così potenti da allarmare la marina britannica. "
              "Calcolò che una corazza di ferro di cinquantacinque centimetri avrebbe resistito anche ai cannoni più grandi: "
              "le prove a La Spezia, nel 1876, gli diedero ragione davanti a ufficiali stranieri. Fu più volte ministro della Marina, e anche degli Esteri. "
              "Ora lo sai: qui, il 18 febbraio 1920, il re posò la prima pietra della Garbatella, nata per i lavoratori del porto fluviale. "
              "Per questo tante sue strade ricordano il mondo del mare.",
    opening={"img": "File:Garbatella 01633.JPG", "credit": "Foto Lalupa · CC BY-SA 3.0", "from": [0.5, 0.5], "to": [0.5, 0.45]},
    scenes=[
        {"type": "photo", "cue": ["Benedetto", 2], "img": "File:Busto di Benedetto Brin, vista frontale intera, Livorno, 2022, 02.jpg", "credit": "Foto Marcxosm · CC BY 4.0",
         "zoom": [1.0, 1.07], "from": [0.5, 0.32], "to": [0.5, 0.28],
         "namecard": {"title": "Benedetto Brin", "sub": "ingegnere navale · 1833–1898", "cue": "torinese"}},
        {"type": "print", "cue": "Progettò", "img": "File:Caio Duilio - The British Navy, Volume I - 1882.png", "credit": "Eduardo de Martino, 1882 · pubblico dominio", "maxw": 1000,
         "chip": {"text": "La Duilio in un libro inglese del 1882", "cue": "britannica"}},
        {"type": "print", "cue": "Calcolò", "img": "File:Caio Duilio (ship, 1880) - Launch - L'Illustrazione Italiana.jpg", "credit": "L'Illustrazione Italiana, 1876 · pubblico dominio", "maxw": 1000,
         "chip": {"text": "1876 · il varo della Duilio a Castellammare", "cue": "Spezia"}},
        {"type": "date", "cue": "Fu", "big": "MINISTRO", "small": ["della Marina e degli Esteri"]},
    ],
    closing={"cue": "Ora", "img": "File:Garbatella 01633.JPG", "credit": "Foto Lalupa · CC BY-SA 3.0", "from": [0.5, 0.5]},
    credits_short="Lalupa (CC BY-SA 3.0); Marcxosm (CC BY 4.0); Eduardo de Martino, 1882; L'Illustrazione Italiana, 1876 (pubblico dominio).",
)

# ---------------------------------------------------------------- IX · Torrino
EP["torrino"] = dict(
    account="Torrino", color="#3E7A6C", mun="IX", music="bed_b",
    street={"kind": "Viale", "name": "Beato Battista Spagnoli"}, hook=CIAO,
    narration="Viale Beato Battista Spagnoli. Ci passi ogni giorno. Ma chi era? Battista Spagnoli, detto il Mantovano, nasce a Mantova nel 1448 e diventa frate carmelitano. "
              "È uno dei poeti più prolifici del suo secolo: scrive più di cinquantamila versi. "
              "Le sue ecloghe diventano un classico della scuola: Lutero ricorderà che fu il primo poeta che lesse da bambino, ed Erasmo lo chiama il Virgilio cristiano. "
              "Persino Shakespeare lo cita, in Pene d'amor perdute, come il «vecchio Mantovano». Ora lo sai: questo viale porta il nome di un poeta citato da Shakespeare.",
    opening={"img": "File:Quartiere Torrino, Roma Sud.jpg", "credit": "Foto Taliesin · CC BY-SA 3.0", "from": [0.5, 0.5], "to": [0.46, 0.5]},
    scenes=[
        {"type": "print", "cue": ["Battista", 2], "img": "File:Baptista Mantuanus (page 56 crop).jpg", "credit": "Ritratto del Mantovano · pubblico dominio",
         "namecard": {"title": "Battista Spagnoli", "sub": "il Mantovano · 1448–1516", "cue": "Mantovano"}},
        {"type": "date", "cue": ["È", 2], "big": "50.000", "small": ["versi"]},
        {"type": "coin", "cue": "Le", "img": "File:Mea, medaglia di battista spagnoli, beato, teologo e poeta carmelitano, 1500-15 ca. 01.jpg",
         "credit": "Foto Sailko · CC BY 3.0", "circle": [0.5, 0.5, 0.47], "chip": {"text": "Medaglia di Battista Spagnoli, inizio Cinquecento", "cue": "Lutero"}},
        {"type": "print", "cue": "Persino", "img": "File:First-page-first-folio-love's-labors-lost.jpg", "credit": "Foto Thedarklady154 · CC BY-SA 4.0", "maxw": 1000,
         "chip": {"text": "Love's Labour's Lost nel First Folio del 1623", "cue": "Pene"}},
    ],
    closing={"cue": "Ora", "img": "File:Quartiere Torrino, Roma Sud.jpg", "credit": "Foto Taliesin · CC BY-SA 3.0", "from": [0.5, 0.5]},
    credits_short="Taliesin (CC BY-SA 3.0); ritratto del Mantovano (pubblico dominio); Sailko (CC BY 3.0); Thedarklady154 (CC BY-SA 4.0).",
)

# ---------------------------------------------------------------- X · Ostia
OSTIA_RIVER = [[12.4702, 41.9203], [12.4743, 41.9068], [12.4636, 41.8991], [12.4718, 41.8916], [12.4796, 41.8886], [12.4699, 41.8774], [12.477, 41.863], [12.4606, 41.8554], [12.4713, 41.847], [12.4404, 41.8264], [12.4231, 41.8321], [12.4163, 41.8012], [12.4105, 41.7978], [12.3856, 41.7958], [12.3444, 41.8056], [12.3392, 41.7963], [12.3082, 41.7978], [12.2858, 41.7885], [12.2782, 41.7717], [12.2864, 41.7563], [12.254, 41.7452], [12.236, 41.741]]
OSTIA_COAST = [[12.150, 41.96], [12.196, 41.857], [12.207, 41.80], [12.218, 41.770], [12.232, 41.742], [12.255, 41.737], [12.280, 41.730], [12.310, 41.715], [12.360, 41.690], [12.42, 41.65]]
EP["ostia"] = dict(
    account="Ostia", color="#1F6E9C", mun="X", music="bed_b",
    street={"kind": "Piazza", "name": "Anco Marzio"}, hook=CIAO,
    narration="Piazza Anco Marzio. Ci passi ogni giorno. Ma chi era? Secondo la tradizione, Anco Marzio fu il quarto re di Roma, dal 641 al 616 avanti Cristo. "
              "Era nipote di Numa Pompilio, il re amante della pace. Ma lui fece la guerra ai Latini, fino a conquistare Ficana, vicino all'odierna Acilia. "
              "A Roma diede il primo ponte di legno sul Tevere, il Ponte Sublicio, e la via Ostiense, con le saline. "
              "E alla foce del Tevere fondò Ostia, la prima colonia romana: come se già sapesse che lì sarebbero arrivate le ricchezze di tutto il mondo. "
              "Ora lo sai: questa piazza porta il nome del re che fondò Ostia.",
    opening={"img": "File:Villa papagni 1.jpg", "credit": "Foto Panek · CC BY-SA 4.0", "from": [0.5, 0.55], "to": [0.46, 0.55]},
    scenes=[
        {"type": "print", "cue": "Secondo", "img": "File:Illustrivm Imagines (1606) - 039.jpg", "credit": "T. Galle, Illustrium imagines, 1606 · pubblico dominio",
         "crop": [0.08, 0.06, 0.92, 0.80], "maxh": 760,
         "namecard": {"title": "Anco Marzio", "sub": "IV re di Roma · 641–616 a.C.", "cue": ["Anco", 2]}},
        {"type": "coin", "cue": ["Era", 2], "img": "File:C. Marcius Censorinus Cr346-1b.jpg", "credit": "Foto Johny SYSEL · CC BY 4.0",
         "circle": [0.2497, 0.4932, 0.485], "chip": {"text": "Numa Pompilio e Anco Marzio su un denario romano", "cue": "Numa"}},
        {"type": "map", "cue": ["Ma", 2], "credit": "Mappa schematica",
         "bbox": [12.20, 12.52, 41.70, 41.92], "box": [30, 400, 1050, 1270],
         "sea": OSTIA_COAST + [[12.0, 41.60], [12.0, 41.96]], "coast": OSTIA_COAST, "sea_color": "#125072",
         "sea_label": {"text": "mar Tirreno", "top": 1215, "left": 60},
         "river": OSTIA_RIVER, "river_label": {"text": "Tevere", "top": 690, "left": 610},
         "places": [
             {"name": "Ficana", "sub": "vicino all'odierna Acilia", "lon": 12.3595, "lat": 41.7982, "cue": "Ficana", "side": "below"},
             {"name": "Roma", "lon": 12.4830, "lat": 41.8932, "cue": ["Roma", 2], "big": True, "side": "right"},
             {"name": "Ponte Sublicio", "lon": 12.4752, "lat": 41.8833, "cue": "Sublicio", "side": "left"},
             {"name": "Ostia", "sub": "la prima colonia romana", "lon": 12.2929, "lat": 41.7577, "cue": "Ostia", "big": True, "side": "right"}],
         "routes": [{"points": [[12.4815, 41.8765], [12.4769, 41.8587], [12.4565, 41.8375], [12.4300, 41.8090], [12.3980, 41.7900], [12.3600, 41.7905], [12.3300, 41.7740], [12.2960, 41.7577]],
                     "cue": "Ostiense", "label": "via Ostiense", "label_top": 872, "label_left": 775}]},
        {"type": "print", "cue": "come", "img": "File:55 Piazzale delle Corporazioni Ostia Antica 2006-09-08.jpg", "credit": "Foto Marie-Lan Nguyen · CC BY 2.5", "maxw": 1000,
         "chip": {"text": "Ostia antica · Piazzale delle Corporazioni", "cue": "ricchezze"}},
    ],
    closing={"cue": "Ora", "img": "File:Villa papagni 1.jpg", "credit": "Foto Panek · CC BY-SA 4.0", "from": [0.5, 0.55]},
    credits_short="Panek (CC BY-SA 4.0); T. Galle, 1606 (pubblico dominio); Johny SYSEL (CC BY 4.0); Marie-Lan Nguyen (CC BY 2.5). Mappa: OpenStreetMap.",
)

# ---------------------------------------------------------------- XI · Marconi
EP["marconi"] = dict(
    account="Marconi", color="#7E5A2E", mun="XI", music="bed_a",
    street={"kind": "Via", "name": "Oderisi da Gubbio"}, hook=CIAO,
    narration="Via Oderisi da Gubbio. Ci passi ogni giorno. Ma chi era? Un miniatore del Duecento: decorava a mano le pagine dei libri. "
              "Nasce a Gubbio intorno al 1240, vive a Bologna, e muore a Roma nel 1299. "
              "Nessun libro porta la sua firma, ma gli attribuiscono, per esempio, la Bibbia di Corradino, oggi a Baltimora. "
              "La sua fama era enorme: Dante lo incontra in Purgatorio, tra i superbi, e gli fa dire che la gloria passa in fretta: "
              "«Credette Cimabue ne la pittura tener lo campo, e ora ha Giotto il grido». Ora lo sai: questa via ricorda un artista che Dante incontrò nell'aldilà.",
    opening={"img": "File:Drinking fountain in Via Oderisi da Gubbio, Rome, Italy.jpg", "credit": "Foto Dieterdreist · CC BY 4.0", "from": [0.5, 0.5], "to": [0.5, 0.45]},
    scenes=[
        {"type": "photo", "cue": "Un", "img": "File:Bologna, biblia sacra, 1250-60 circa, pluteo 1 dex 7, 02.jpg", "credit": "Foto Sailko · CC BY 3.0", "zoom": [1.0, 1.08],
         "chip": {"text": "Miniature bolognesi del Duecento", "cue": "libri"}},
        {"type": "print", "cue": "Nasce", "img": "File:Gubbio palazzo dei Consoli xilografia.jpg", "credit": "Giuseppe Barberis · pubblico dominio",
         "namecard": {"title": "Oderisi da Gubbio", "sub": "miniatore · 1240 circa – 1299", "cue": ["Gubbio", 2]}},
        {"type": "photo", "cue": "Nessun", "img": "File:Bologna, biblia sacra, 1250-60 circa, pluteo 1 dex 3, 02.jpg", "credit": "Foto Sailko · CC BY 3.0", "zoom": [1.0, 1.08],
         "chip": {"text": "Una Bibbia miniata a Bologna, 1250 circa", "cue": "Corradino"}},
        {"type": "print", "cue": "fama", "img": "File:Attilio Razzolini - La Divina Commedia, 1902, 048 - Purgatorio Canto XI.jpg", "credit": "Attilio Razzolini, 1902 · pubblico dominio", "maxw": 1000,
         "chip": {"text": "Purgatorio, canto XI · i superbi", "cue": "superbi"}},
        {"type": "photo", "cue": "Credette", "img": "File:Bologna, biblia sacra, 1250 circa, pluteo 6 dex 1, 02.jpg", "credit": "Foto Sailko · CC BY 3.0", "zoom": [1.0, 1.06], "dark": 0.42,
         "quote": {"lines": ["«Credette Cimabue", "ne la pittura", "tener lo campo,", "e ora ha Giotto", "il grido»"], "cue": "Credette", "size": 92, "top": 470, "pitch": 104},
         "hide_subs": True},
    ],
    closing={"cue": ["Ora", 2], "img": "File:Drinking fountain in Via Oderisi da Gubbio, Rome, Italy.jpg", "credit": "Foto Dieterdreist · CC BY 4.0", "from": [0.5, 0.5]},
    credits_short="Dieterdreist (CC BY 4.0); Sailko (CC BY 3.0); Giuseppe Barberis; Attilio Razzolini, 1902 (pubblico dominio).",
)

# ---------------------------------------------------------------- XII · Monteverde
EP["monteverde"] = dict(
    account="Monteverde", color="#2F6B45", mun="XII", music="bed_b",
    street={"kind": "Via di", "name": "Donna Olimpia"}, hook=CIAO,
    narration="Via di Donna Olimpia. Ci passi ogni giorno. Ma chi era? Olimpia Maidalchini nasce a Viterbo nel 1592. Il padre la vuole in convento, ma lei si rifiuta. "
              "Sposa giovanissima, resta presto vedova, e si risposa con un nobile romano, Pamphilio Pamphilj. "
              "Il fratello di lui diventa papa, Innocenzo Decimo, e chi vuole arrivare al papa deve passare da lei. "
              "Roma la chiama la papessa, e Pasquino non la risparmia. Morto il papa, lascia Roma: muore in esilio, di peste, nel 1657, lasciando due milioni di scudi. "
              "Ora lo sai. E se il 7 gennaio vedi passare una carrozza in fiamme, la leggenda dice che è lei.",
    display=[["Innocenzo", "Decimo,", "X,"]],
    opening={"img": "File:Casino del Bel Respiro, villa Doria Pamphilj.JPG", "credit": "Foto LPLT · CC BY-SA 4.0", "from": [0.5, 0.5], "to": [0.47, 0.5]},
    scenes=[
        {"type": "print", "cue": ["Olimpia", 2], "img": "File:Portrait of Olimpia Maidalchini Pamphilj by Diego Velázquez.jpg", "credit": "Ritratto attribuito a Velázquez · pubblico dominio",
         "namecard": {"title": "Olimpia Maidalchini", "sub": "«la papessa» · 1592–1657", "cue": "Maidalchini"}},
        {"type": "date", "cue": "Sposa", "big": "1612", "small": ["il secondo marito:", "Pamphilio Pamphilj"]},
        {"type": "print", "cue": ["Il", 2], "img": "File:La Principessa Olimpia Maidalchini a Colloquio con il Pontefice Innocenzo X.jpg", "credit": "Guglielmo De Sanctis · pubblico dominio",
         "maxw": 1000, "chip": {"text": "Olimpia e Innocenzo X, dipinto di Guglielmo De Sanctis", "cue": "Innocenzo"}},
        {"type": "photo", "cue": ["Roma", 1], "img": "File:Pasquino-Rome-May-2009.jpg", "credit": "Foto Acediscovery · CC BY 4.0", "zoom": [1.0, 1.07],
         "chip": {"text": "Pasquino, la statua parlante", "cue": "Pasquino"}},
        {"type": "photo", "cue": "Morto", "img": "File:San Martino al Cimino 2011 11 01 tomba Donna Olimpia.jpg", "credit": "Foto Blackcat · CC BY-SA 3.0", "zoom": [1.0, 1.07],
         "chip": {"text": "La sua tomba, nell'abbazia di San Martino al Cimino", "cue": "esilio"}},
    ],
    closing={"cue": "Ora", "img": "File:Ponte Sisto at night.jpg", "credit": "Foto Livioandronico2013 · CC BY-SA 4.0", "from": [0.5, 0.5]},
    credits_short="LPLT, Livioandronico2013 (CC BY-SA 4.0); ritratto attribuito a Velázquez; Guglielmo De Sanctis (pubblico dominio); Acediscovery (CC BY 4.0); Blackcat (CC BY-SA 3.0).",
)

# ---------------------------------------------------------------- XIII · Aurelio
EP["aurelio"] = dict(
    account="Aurelio", color="#7F6219", mun="XIII", music="canossa",
    street={"kind": "Via", "name": "Gregorio VII"}, hook=CIAO,
    narration="Via Gregorio Settimo. Ci passi ogni giorno. Ma chi era? Ildebrando nasce intorno al 1015 a Soana, e nel 1073 diventa papa con il nome di Gregorio Settimo. "
              "Vuole che sia il papa, e non l'imperatore, a nominare i vescovi. Quando l'imperatore Enrico Quarto si ribella, Gregorio lo scomunica. "
              "Nel gennaio del 1077, sotto una bufera di neve, Enrico aspetta in ginocchio per tre giorni e tre notti davanti al castello di Canossa, per ottenere il perdono del papa. "
              "Da qui nasce il nostro «andare a Canossa». Ma Enrico si vendica: nel 1084 entra a Roma, e Gregorio si chiude in Castel Sant'Angelo. "
              "Lo liberano i Normanni, che però saccheggiano la città. Costretto a fuggire, muore in esilio a Salerno nel 1085. "
              "Ora lo sai: questa via porta il nome del papa di Canossa.",
    display=[["Gregorio", "Settimo.", "VII."], ["Enrico", "Quarto", "IV"]],
    sfx=AURELIO_SFX, music_delay=0.4,
    # musica a punti (secondi del video, dB): introduzione più presente, culmine da «andare a Canossa» più basso sotto la voce, coda sul cartello
    music_env=[[0, -10], [23.2, -10], [24.4, -16], [35.7, -16], [36.4, -20], [56.6, -20], [57.4, -14], [60.5, -14], [61.4, -4]],
    opening={"img": "File:Via San Gregorio VII (Roma).jpg", "credit": "Foto Ruthven · CC0", "from": [0.5, 0.5], "to": [0.5, 0.45]},
    scenes=AURELIO_SCENES,
    closing={"cue": "Ora", "img": "File:Via San Gregorio VII (Roma).jpg", "credit": "Foto Ruthven · CC0", "from": [0.5, 0.5]},
    credits_short="Ruthven (CC0); G. B. de' Cavalieri; rotolo dell'Exultet; F. Hottenroth; E. Schwoiser; J. Foxe; Donizone; Ottone di Frisinga; G. B. Piranesi; L. Pogliaghi (pubblico dominio); ReneeWrites (CC BY 4.0); Fabiour, Adert (CC BY-SA 4.0).",
)

# ---------------------------------------------------------------- XIV · Primavalle
EP["primavalle"] = dict(
    account="Primavalle", color="#9C3F5E", mun="XIV", music="bed_b",
    street={"kind": "Via", "name": "Mattia Battistini"}, hook="Il capolinea della metro A.",
    narration="Battistini. Per molti è solo il capolinea della metro A. Ma chi era? Mattia Battistini nasce a Roma nel 1856. "
              "Si iscrive a medicina, ma lascia gli studi per il canto, e a ventidue anni debutta al Teatro Argentina. Canta nei grandi teatri, da Buenos Aires a Londra. "
              "Dal 1892, per ventitré stagioni di fila, è la stella dell'opera in Russia, il cantante preferito dello zar: lo chiamano «il re dei baritoni e il baritono dei re». "
              "Massenet adatta per lui la parte di Werther, nata per tenore. Ascolta la sua voce: è il 1906. Ora lo sai: la metro A finisce sulla via del re dei baritoni.",
    recording={"file": REC, "start": 11.0, "dur": 5.4, "gain_db": 2.5, "after": "1906."},
    opening={"img": "File:Battistini Metro A Station in 2022.01.jpg", "credit": "Foto CAPTAIN RAJU · CC BY-SA 4.0", "from": [0.5, 0.55], "to": [0.46, 0.55]},
    scenes=[
        {"type": "photo", "cue": "Mattia", "img": "File:Busto Mattia Battistini.jpg", "credit": "Foto Ersugo · CC BY 4.0", "zoom": [1.0, 1.07], "from": [0.5, 0.4], "to": [0.5, 0.36],
         "namecard": {"title": "Mattia Battistini", "sub": "baritono · 1856–1928", "cue": "nasce"}},
        {"type": "photo", "cue": "Si", "img": "File:Roma - Museo del Teatro Argentina - 2024-09-22 09-52-14 001.jpg", "credit": "Foto Beshevl · CC BY-SA 4.0", "zoom": [1.0, 1.07],
         "chip": {"text": "1878 · debutto al Teatro Argentina, Roma", "cue": "Argentina"}},
        {"type": "print", "cue": "Canta", "img": "File:O Barytono Battistini - Diario Illustrado (14Nov1888).png", "credit": "Diario Illustrado, Lisbona 1888 · pubblico dominio", "maxh": 600,
         "chip": {"text": "Buenos Aires, Madrid, Londra, Vienna, Parigi", "cue": "Londra"}},
        {"type": "photo", "cue": "Dal", "img": "File:Санкт-Петербург, Мариинский театр, фасад (edited version).jpg", "credit": "Foto Nikolai Bulykin · CC BY-SA 4.0", "zoom": [1.0, 1.07],
         "chip": {"text": "Russia · 23 stagioni di fila, 1892–1916", "cue": "Russia"}},
        {"type": "photo", "cue": ["lo", 1], "img": "File:Teatro di Argentina Roma.jpg", "credit": "Foto Jensens · pubblico dominio", "zoom": [1.0, 1.06], "dark": 0.35,
         "quote": {"lines": ["«il re dei baritoni", "e il baritono dei re»"], "cue": "chiamano", "size": 100, "pitch": 112}},
        {"type": "print", "cue": "Massenet", "img": "File:Théâtre National de l'Opéra-Comique. Drame lyrique d'après Goethe par MM. Edouard Blau, Paul Milliet et Georges Hartmann. Werther... Musique de J. Massenet... (affiche) - btv1b90155718.jpg",
         "credit": "Manifesto di Werther, 1893 · pubblico dominio", "chip": {"text": "Werther · San Pietroburgo, 1902", "cue": "Werther"}},
        {"type": "voice", "cue": "Ascolta", "img": "File:Busto Mattia Battistini.jpg", "crop": [0.22, 0.08, 0.80, 0.62], "credit": "Registrazione Victor 92046, 1906 · pubblico dominio",
         "sub": "1906 · Verdi, Ernani: «O sommo Carlo»"},
    ],
    closing={"cue": "Ora", "img": "File:Roma metro A capolinea Battistini.jpg", "credit": "Foto Blackcat · CC BY-SA 4.0", "from": [0.5, 0.5]},
    credits_short="CAPTAIN RAJU, Beshevl, Nikolai Bulykin, Blackcat (CC BY-SA 4.0); Ersugo (CC BY 4.0); Diario Illustrado, 1888; manifesto di Werther; Jensens; registrazione Victor 92046, 1906 (pubblico dominio).",
)

# ---------------------------------------------------------------- XV · Cassia
EP["cassia"] = dict(
    account="Cassia", color="#4B4F7A", mun="XV", music="bed_a",
    street={"kind": "Via", "name": "Vibio Mariano"}, hook=CIAO,
    narration="Via Vibio Mariano. Ci passi ogni giorno. Ma chi era? La sua tomba la conosci benissimo: è quella che tutti chiamano «Tomba di Nerone». Ma Nerone non c'entra. "
              "In quel sarcofago, nel terzo secolo, fu sepolto Publio Vibio Mariano, proconsole e governatore della Sardegna, con la moglie Regina Maxima. "
              "La leggenda di Nerone nasce nel Medioevo. E nel dicembre del 1804 la tomba entra nella storia un'altra volta: "
              "il pallone partito da Parigi per l'incoronazione di Napoleone, dopo milleseicento chilometri, ci si schianta contro. Un cattivo presagio, si disse. "
              "Ora lo sai: la Tomba di Nerone è la sua.",
    opening={"img": "File:Tomba di Nerone sulla Cassia 04.jpg", "credit": "Foto Saverio.G · CC BY-SA 4.0", "from": [0.5, 0.5], "to": [0.46, 0.5]},
    scenes=[
        {"type": "photo", "cue": ["La", 1], "img": "File:Tomba di Nerone sulla Cassia 18.jpg", "credit": "Foto Saverio.G · CC BY-SA 4.0", "zoom": [1.0, 1.07], "dark": 0.2,
         "quote": {"lines": ["«Tomba di Nerone»"], "cue": ["Tomba", 2], "size": 112}},
        {"type": "print", "cue": ["Ma", 2], "img": "File:Grafmonument aan de Via Cassia, RP-P-OB-105.447.jpg", "credit": "Stampa del 1558, Rijksmuseum · CC0",
         "namecard": {"title": "Publio Vibio Mariano", "sub": "proconsole · III secolo d.C.", "cue": "Publio"}},
        {"type": "print", "cue": "leggenda", "img": "File:Grafmonument aan de Via Cassia, RP-P-2016-887-21.jpg", "credit": "Stampa del 1551, Rijksmuseum · CC0",
         "chip": {"text": "La «Tomba di Nerone» in una stampa del 1551", "cue": "Medioevo"}},
        {"type": "date", "cue": "dicembre", "big": "1804", "small": ["il pallone di Garnerin", "per l'incoronazione di Napoleone"]},
        {"type": "date", "cue": "dopo", "big": "1600 KM", "small": ["da Parigi alla Cassia", "in circa 22 ore"]},
        {"type": "photo", "cue": "Un", "img": "File:Tomba di Nerone-2020.jpg", "credit": "Foto Max1512 · CC BY-SA 4.0", "zoom": [1.0, 1.07], "dark": 0.3,
         "quote": {"lines": ["«un cattivo", "presagio»"], "cue": "cattivo", "size": 120, "pitch": 130}},
    ],
    closing={"cue": "Ora", "img": "File:Tomba di Nerone sulla Cassia 04.jpg", "credit": "Foto Saverio.G · CC BY-SA 4.0", "from": [0.5, 0.5]},
    credits_short="Saverio.G, Max1512 (CC BY-SA 4.0); stampe del 1551 e del 1558, Rijksmuseum (CC0).",
)


# ---------------------------------------------------------------- versione 2
# Testi, scene, musiche e suoni nuovi delle altre puntate: v2/episodes.py (Aurelio è qui sopra)
sys.path.insert(0, f"{ROOT}/v2")
from episodes import V2
for _slug, _over in ([] if os.environ.get("NO_V2") else V2.items()):     # NO_V2=1: le puntate come nella versione 1
    _over = dict(_over)
    _patch = _over.pop("scene_patch", None)
    EP[_slug].update(_over)
    if _patch:
        EP[_slug]["scenes"] = [_patch.get(i, s) for i, s in enumerate(EP[_slug]["scenes"])]

# ---------------------------------------------------------------- seconde puntate (ep2/episodes.py)
sys.path.insert(0, f"{ROOT}/ep2")
import episodes2_loader  # noqa: E402  (vedi ep2/episodes2_loader.py)
EP.update(episodes2_loader.load(EP))

# ---------------------------------------------------------------- formato 3 (v3/episodes3.py, linee guida del 12 novembre 2026)
if not os.environ.get("NO_V3"):
    sys.path.insert(0, f"{ROOT}/v3")
    import importlib.util as _ilu
    _sp = _ilu.spec_from_file_location("episodes3", f"{ROOT}/v3/episodes3.py")
    _m3 = _ilu.module_from_spec(_sp)
    _sp.loader.exec_module(_m3)
    EP.update(_m3.make(EP))
    # puntate 3 e 4 (v34/episodes34.py)
    _sp4 = _ilu.spec_from_file_location("episodes34", f"{ROOT}/v34/episodes34.py")
    _m4 = _ilu.module_from_spec(_sp4)
    _sp4.loader.exec_module(_m4)
    EP.update(_m4.make(EP))
    # puntate 5 e 6 (v56/episodes56.py, 17 novembre 2026)
    _sp6 = _ilu.spec_from_file_location("episodes56", f"{ROOT}/v56/episodes56.py")
    _m6 = _ilu.module_from_spec(_sp6)
    _sp6.loader.exec_module(_m6)
    EP.update(_m6.make(EP))
    # correzioni del 27 novembre 2026 (apertura «quartiere» e fatti da verificare)
    _spf = _ilu.spec_from_file_location("fix27", f"{ROOT}/fix27/fix27.py")
    _mf = _ilu.module_from_spec(_spf)
    _spf.loader.exec_module(_mf)
    _mf.apply(EP)


# ---------------------------------------------------------------- controllo e scrittura
def check_cue(tokens, cue, where):
    text, nth = (cue, 1) if isinstance(cue, str) else cue
    k = 0
    for i, t in enumerate(tokens):
        if norm(t) == norm(text):
            k += 1
            if k == nth:
                return " ".join(tokens[max(0, i - 3):i]) + " [" + t + "] " + " ".join(tokens[i + 1:i + 4])
    raise SystemExit(f"{where}: appiglio non trovato {cue}")


def build(slug):
    e = json.loads(json.dumps(EP[slug]))
    m = {"slug": slug, "account": e["account"], "color": e["color"], "mun": e["mun"], "street": e["street"], "hook": e["hook"],
         "narration": e["narration"], "voice": f"{ROOT}/work/{slug}/voice.wav", "words": f"{ROOT}/work/{slug}/words.json",
         "music": f"{ROOT}/music/{e['music']}.mp3",
         "image_credits": "Immagini: " + e["credits_short"]}
    if slug == "marconi":
        m["sources_short"] = "Wikipedia, Wikisource, Wikidata, Wikimedia Commons"
    for k in ("recording", "display", "sfx", "music_gain_db", "music_start", "music_lift_db", "music_env", "music_delay", "music_auto", "question_cue"):
        if k in e:
            m[k] = e[k]
    tokens = re.sub(r"\s+", " ", e["narration"]).strip().split(" ")
    report = []

    def fix(spec, where):
        if "img" in spec:
            spec["file"] = P(spec.pop("img"))
        for key in ("cue",):
            if key in spec:
                report.append(f"  {where:>10}: {check_cue(tokens, spec[key], where)}")
        for sub in ("namecard", "chip", "quote", "fx"):
            if sub in spec and "cue" in spec[sub]:
                report.append(f"  {where + '.' + sub:>10}: {check_cue(tokens, spec[sub]['cue'], where)}")
        for pl in spec.get("places", []) + spec.get("routes", []):
            if "cue" in pl:
                report.append(f"  {'luogo':>10}: {check_cue(tokens, pl['cue'], where)}")
        return spec

    if e.get("format") == 3:
        m["format"] = 3
        m["hook3"] = fix(e["hook3"], "aggancio")
        m["subs_from"] = e["subs_from"]
        report.append(f"  {'sottotit.':>10}: {check_cue(tokens, e['subs_from'], 'sottotitoli')}")
        report.append(f"  {'domanda':>10}: {check_cue(tokens, e['closing']['q_cue'], 'domanda')}")
        m["fonti"] = e.get("fonti", "")
        e["opening"] = dict(e["hook3"])
    m["opening"] = fix(e["opening"], "apertura")
    m["scenes"] = [fix(s, f"scena{i + 1}") for i, s in enumerate(e["scenes"])]
    m["closing"] = fix(e["closing"], "chiusura")
    if "recording" in m:
        report.append(f"  {'registr.':>10}: {check_cue(tokens, m['recording']['after'], 'registrazione')}")
    for x in m.get("sfx", []):
        if x.get("cue"):
            report.append(f"  {'suono':>10}: {check_cue(tokens, x['cue'], 'suono')}  ({x['file'].rsplit('/', 1)[-1]})")
    json.dump(m, open(f"{ROOT}/material/{slug}.json", "w"), ensure_ascii=False, indent=1)
    print(f"{slug}: {len(tokens)} parole, {len(m['scenes'])} scene")
    print("\n".join(report))


if __name__ == "__main__":
    args = sys.argv[1:]
    if args and args[0] == "--text":
        # solo il testo, per generare le voci prima che le immagini siano pronte
        for slug in (args[1:] or list(EP)):
            path = f"{ROOT}/material/{slug}.json"
            try:
                m = json.load(open(path))
            except FileNotFoundError:
                m = {"slug": slug}
            m["narration"] = EP[slug]["narration"]
            json.dump(m, open(path, "w"), ensure_ascii=False, indent=1)
        print("testi scritti")
    else:
        for slug in (args or list(EP)):
            build(slug)
