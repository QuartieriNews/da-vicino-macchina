"""Versione 2 di «Chi era?»: per ogni puntata, i campi che sostituiscono quelli della prima versione in build_materials.py.

Musica: quattro brani per epoca (ElevenLabs, flow uAzEWzFpWbBVAgZSib6n), livellati in automatico sotto la voce (music_auto).
Suoni: data/sfx/*.wav, tutti portati a -20 LUFS: il guadagno è quindi rispetto alla voce (circa -20 LUFS).
"""
from texts import T

ROOT = "/home/claude/davicino"
SFX = f"{ROOT}/data/sfx"
AUTO = {"under_db": -14.0, "end_db": -7.0, "keep": 0.4}


def sfx(name, cue, gain, offset=0.0, **kw):
    return dict(file=f"{SFX}/{name}.wav", cue=cue, gain_db=gain, offset=offset, **kw)


V2 = {slug: {"narration": text} for slug, text in T.items()}

# ---------------------------------------------------------------- I · Prati (Medioevo)
V2["prati"].update(
    music="medievale_a", music_auto=AUTO,
    scenes=[
        {"type": "print", "cue": "Nicola", "img": "File:Cola di Rienzo tribuno di Roma.jpg", "credit": "Ritratto inciso · pubblico dominio", "zoom": [1.0, 1.07],
         "namecard": {"title": "Cola di Rienzo", "sub": "tribuno di Roma · 1313–1354", "cue": "nasce"}},
        {"type": "photo", "cue": "Diventa", "img": "File:Bronce de Vespasiano.jpg", "credit": "Lex de imperio Vespasiani · foto Paulusgreat, pubblico dominio",
         "zoom": [1.05, 1.16], "from": [0.5, 0.30], "to": [0.5, 0.52], "dark": 0.1,
         "chip": {"text": "La legge di Vespasiano, ritrovata da Cola in Laterano", "cue": "iscrizioni"}},
        {"type": "print", "cue": ["Nel", 2], "img": "File:Cola di Rienzo brings the new constitution to the Romans.jpg", "credit": "Hermann Vogel · pubblico dominio",
         "zoom": [1.0, 1.07], "chip": {"text": "1347 · tribuno di Roma", "cue": "tribuno."}},
        {"type": "photo", "cue": "Cacciato", "img": "File:Campidoglio - Cola di Rienzo 1260047.JPG", "credit": "Monumento di G. Masini, 1887 · foto Lalupa, CC BY-SA 3.0",
         "zoom": [1.0, 1.10], "from": [0.5, 0.35], "to": [0.5, 0.28], "dark": 0.15},
        {"type": "print", "cue": "Quando", "img": "File:Giovanni Battista Piranesi, Piazza del Campidoglio, 1774, KKSgb9860-111, Statens Museum for Kunst.jpg",
         "credit": "G. B. Piranesi, 1774 · pubblico dominio", "maxw": 1000, "crop": [0.03, 0.04, 0.97, 0.96], "zoom": [1.0, 1.06],
         "fx": {"kind": "fire", "cue": "rivolta"}, "chip": {"text": "8 ottobre 1354 · l'assalto al Campidoglio", "cue": "1354,"}},
        {"type": "print", "cue": "Cinque", "img": "File:Illustration of the last scene of Act3 of 'Rienzi' by Wagner at the Théâtre Lyrique 1869 - Bauer 1983p31.jpg",
         "credit": "Rienzi al Théâtre Lyrique, 1869 · pubblico dominio", "maxw": 1000, "zoom": [1.0, 1.07],
         "chip": {"text": "Rienzi, l'opera di Wagner (1842)", "cue": "Rienzi."}},
    ],
    sfx=[sfx("riot", "rivolta", -12, -0.3, dur=5.5, fade_out=1.5)],
    credits_short="Jordiferrer (CC BY-SA 4.0); Paulusgreat; Hermann Vogel; G. B. Piranesi, 1774; Théâtre Lyrique, 1869; cartolina d'epoca (pubblico dominio); Lalupa (CC BY-SA 3.0).",
)

# ---------------------------------------------------------------- X · Ostia (Roma antica)
OSTIA_RIVER = [[12.4702, 41.9203], [12.4743, 41.9068], [12.4636, 41.8991], [12.4718, 41.8916], [12.4796, 41.8886], [12.4699, 41.8774], [12.477, 41.863], [12.4606, 41.8554], [12.4713, 41.847], [12.4404, 41.8264], [12.4231, 41.8321], [12.4163, 41.8012], [12.4105, 41.7978], [12.3856, 41.7958], [12.3444, 41.8056], [12.3392, 41.7963], [12.3082, 41.7978], [12.2858, 41.7885], [12.2782, 41.7717], [12.2864, 41.7563], [12.254, 41.7452], [12.236, 41.741]]
OSTIA_COAST = [[12.150, 41.96], [12.196, 41.857], [12.207, 41.80], [12.218, 41.770], [12.232, 41.742], [12.255, 41.737], [12.280, 41.730], [12.310, 41.715], [12.360, 41.690], [12.42, 41.65]]
OSTIA_MAP = {
    "sea": OSTIA_COAST + [[12.0, 41.60], [12.0, 41.96]], "coast": OSTIA_COAST, "river": OSTIA_RIVER,
    "bbox": [12.20, 12.52, 41.70, 41.92], "box": [30, 400, 1050, 1270], "credit": "Mappa schematica", "sea_color": "#125072",
    "sea_label": {"text": "mar Tirreno", "top": 1215, "left": 60}, "river_label": {"text": "Tevere", "top": 690, "left": 610},
}
V2["ostia"].update(
    music="antica_2", music_auto=AUTO,
    scenes=[
        {"type": "print", "cue": "Secondo", "img": "File:Portret van Ancus Martius, RP-P-OB-7632.jpg", "credit": "Ritratto inciso, Rijksmuseum · CC0",
         "crop": [0.08, 0.10, 0.92, 0.72], "zoom": [1.0, 1.07],
         "namecard": {"title": "Anco Marzio", "sub": "IV re di Roma · 641–616 a.C.", "cue": ["Anco", 2]}},
        {"type": "coin", "cue": ["Era", 2], "img": "File:C. Marcius Censorinus Cr346-1b.jpg", "credit": "Foto Johny SYSEL · CC BY 4.0",
         "circle": [0.2497, 0.4932, 0.485], "chip": {"text": "Numa Pompilio e Anco Marzio su un denario romano", "cue": "Numa"}},
        dict(OSTIA_MAP, type="map", cue=["Ma", 2], places=[
            {"name": "Ficana", "sub": "vicino all'odierna Acilia", "lon": 12.3595, "lat": 41.7982, "cue": "Ficana", "side": "below"},
            {"name": "Roma", "lon": 12.4830, "lat": 41.8932, "cue": ["Roma", 2], "big": True, "side": "right"},
            {"name": "Ponte Sublicio", "lon": 12.4752, "lat": 41.8833, "cue": "Sublicio", "side": "left"}], routes=[]),
        {"type": "photo", "cue": ["prima", 1], "img": "File:Italy-0567 - Mamertine Prison (5173509800).jpg", "credit": "Carcere Mamertino · foto Dennis G. Jarvis, CC BY-SA 2.0",
         "zoom": [1.0, 1.08], "dark": 0.1, "chip": {"text": "Il Tulliano, il carcere più antico di Roma", "cue": "prigione."}},
        dict(OSTIA_MAP, type="map", cue="Aprì", places=[
            {"name": "Ficana", "sub": "vicino all'odierna Acilia", "lon": 12.3595, "lat": 41.7982, "cue": "Ficana", "side": "below"},
            {"name": "Roma", "lon": 12.4830, "lat": 41.8932, "cue": ["Roma", 2], "big": True, "side": "right"},
            {"name": "Ponte Sublicio", "lon": 12.4752, "lat": 41.8833, "cue": "Sublicio", "side": "left"},
            {"name": "Ostia", "sub": "la prima colonia romana", "lon": 12.2929, "lat": 41.7577, "cue": "Ostia,", "big": True, "side": "right"}],
             routes=[{"points": [[12.4815, 41.8765], [12.4769, 41.8587], [12.4565, 41.8375], [12.4300, 41.8090], [12.3980, 41.7900], [12.3600, 41.7905], [12.3300, 41.7740], [12.2960, 41.7577]],
                      "cue": "Ostiense,", "label": "via Ostiense", "label_top": 872, "label_left": 775}]),
        {"type": "photo", "cue": "come", "img": "File:Decumano Maximus scavi di ostia antica.JPG", "credit": "Ostia antica · foto Stefano Bolognini, CC BY 3.0",
         "zoom": [1.0, 1.10], "from": [0.5, 0.55], "to": [0.5, 0.45], "chip": {"text": "Ostia antica · il Decumano Massimo", "cue": "ricchezze"}},
    ],
    sfx=[sfx("sea", "foce", -13, -0.5, dur=7.0, fade_in=0.8, fade_out=2.0)],
    credits_short="Panek (CC BY-SA 4.0); Rijksmuseum (CC0); Johny SYSEL (CC BY 4.0); Dennis G. Jarvis (CC BY-SA 2.0); Stefano Bolognini (CC BY 3.0). Mappa: OpenStreetMap.",
)

# ---------------------------------------------------------------- XV · Cassia (Roma antica)
V2["cassia"].update(
    music="antica_4", music_auto=AUTO,
    scenes=[
        {"type": "photo", "cue": ["La", 1], "img": "File:Tomba di Nerone sulla Cassia 18.jpg", "credit": "Foto Saverio.G · CC BY-SA 4.0", "zoom": [1.0, 1.07], "dark": 0.2,
         "quote": {"lines": ["«Tomba di Nerone»"], "cue": ["Tomba", 2], "size": 112}},
        {"type": "print", "cue": "In", "img": "File:Grafmonument aan de Via Cassia, RP-P-OB-105.447.jpg", "credit": "Stampa del 1558, Rijksmuseum · CC0", "zoom": [1.0, 1.07],
         "namecard": {"title": "Publio Vibio Mariano", "sub": "proconsole · III secolo d.C.", "cue": "Publio"}},
        {"type": "print", "cue": "leggenda", "img": "File:Grafmonument aan de Via Cassia, RP-P-2016-887-21.jpg", "credit": "Stampa del 1551, Rijksmuseum · CC0", "zoom": [1.0, 1.07],
         "chip": {"text": "La «Tomba di Nerone» in una stampa del 1551", "cue": "Medioevo."}},
        {"type": "photo", "cue": "dicembre", "img": "File:Jacques-Louis David - The Coronation of Napoleon (1805-1807).jpg", "credit": "J.-L. David, L'incoronazione di Napoleone · pubblico dominio",
         "zoom": [1.25, 1.35], "from": [0.30, 0.5], "to": [0.62, 0.5], "chip": {"text": "Notre-Dame · 2 dicembre 1804", "cue": "l'incoronazione"}},
        {"type": "photo", "cue": "parte", "img": "File:T2- d548 - Fig. 306. — Le ballon lancé le jour du couronnement de Napoléon Ier.png",
         "credit": "Louis Figuier, Les merveilles de la science · pubblico dominio", "zoom": [1.0, 1.06], "from": [0.5, 0.70], "to": [0.5, 0.30], "dark": 0.05,
         "fx": {"kind": "twinkle", "seed": 7, "n": 45, "box": [0.22, 0.12, 0.78, 0.55], "color": [255, 220, 150]}},
        {"type": "date", "cue": "Dopo", "big": "1600 KM", "small": ["da Parigi alla Cassia", "in circa 22 ore"]},
        {"type": "photo", "cue": "perde", "img": "File:Lago di Bracciano con Trevignano Romano.jpg", "credit": "Foto Tulumnes · CC BY-SA 4.0", "zoom": [1.0, 1.08],
         "chip": {"text": "Il lago di Bracciano", "cue": "Bracciano."}},
        {"type": "photo", "cue": ["Un", 2], "img": "File:Tomba di Nerone-2020.jpg", "credit": "Foto Max1512 · CC BY-SA 4.0", "zoom": [1.0, 1.07], "dark": 0.3,
         "quote": {"lines": ["«un cattivo", "presagio»"], "cue": "cattivo", "size": 120, "pitch": 130}},
    ],
    sfx=[sfx("balloon", "schianta", -10, -1.2)],
    credits_short="Saverio.G, Max1512, Tulumnes (CC BY-SA 4.0); stampe del 1551 e del 1558, Rijksmuseum (CC0); J.-L. David; Louis Figuier (pubblico dominio).",
)

# ---------------------------------------------------------------- XII · Monteverde (Seicento)
V2["monteverde"].update(
    music="rinasc_1", music_auto=AUTO,
    scenes=[
        {"type": "print", "cue": ["Olimpia", 2], "img": "File:Portrait of Olimpia Maidalchini Pamphilj by Diego Velázquez.jpg", "credit": "Ritratto attribuito a Velázquez · pubblico dominio",
         "zoom": [1.0, 1.07], "namecard": {"title": "Olimpia Maidalchini", "sub": "«la papessa» · 1592–1657", "cue": "Maidalchini"}},
        {"type": "date", "cue": "Resta", "big": "1612", "small": ["il secondo marito:", "Pamphilio Pamphilj"]},
        {"type": "photo", "cue": ["Il", 2], "img": "File:Retrato del Papa Inocencio X. Roma, by Diego Velázquez.jpg", "credit": "Diego Velázquez, 1650 · pubblico dominio",
         "zoom": [1.35, 1.5], "from": [0.48, 0.28], "to": [0.48, 0.34], "chip": {"text": "Innocenzo X nel ritratto di Velázquez", "cue": "Innocenzo"}},
        {"type": "print", "cue": ["chi", 2], "img": "File:La Principessa Olimpia Maidalchini a Colloquio con il Pontefice Innocenzo X.jpg", "credit": "Guglielmo De Sanctis · pubblico dominio",
         "maxw": 1000, "zoom": [1.0, 1.07], "chip": {"text": "Olimpia e Innocenzo X, dipinto di G. De Sanctis", "cue": "passare"}},
        {"type": "photo", "cue": ["Roma", 1], "img": "File:Alessandro algardi, Ritratto di Olimpia Maidalchini, 1646-1647.jpg", "credit": "Busto di Alessandro Algardi · foto Sailko, CC BY 3.0",
         "zoom": [1.0, 1.08], "from": [0.5, 0.40], "to": [0.5, 0.36], "dark": 0.35,
         "quote": {"lines": ["«la papessa»", "«la Pimpaccia»"], "cue": "papessa,", "size": 112, "top": 1000, "pitch": 124}},
        {"type": "print", "cue": "Quando", "img": "File:Piazza Navona Rome Italy.jpg", "credit": "Fotocromia di fine Ottocento · Snapshots Of The Past, CC BY-SA 2.0",
         "maxw": 1000, "zoom": [1.0, 1.07], "chip": {"text": "Piazza Navona e Palazzo Pamphilj", "cue": ["Pamphilj", 2]}},
        {"type": "photo", "cue": "nuovo", "img": "File:San Martino al Cimino 2011 11 01 tomba Donna Olimpia.jpg", "credit": "Foto Blackcat · CC BY-SA 3.0", "zoom": [1.0, 1.07],
         "chip": {"text": "1657 · la sua tomba a San Martino al Cimino", "cue": "1657,"}},
    ],
    closing={"cue": "Ora", "img": "File:Ponte Sisto at night.jpg", "credit": "Foto Livioandronico2013 · CC BY-SA 4.0", "from": [0.5, 0.5],
             "fx": {"kind": "fire", "cue": "carrozza", "seed": 13}},
    sfx=[sfx("carriage", "carrozza", -11, -0.4, fade_out=1.5, dur=5.5)],
    credits_short="LPLT, Livioandronico2013 (CC BY-SA 4.0); ritratto attribuito a Velázquez; Diego Velázquez; Guglielmo De Sanctis (pubblico dominio); Sailko (CC BY 3.0); Snapshots Of The Past (CC BY-SA 2.0); Blackcat (CC BY-SA 3.0).",
)

# ---------------------------------------------------------------- XIV · Primavalle (Ottocento): stesso testo e stessa voce, scene ritoccate
V2.pop("primavalle", None)
V2["primavalle"] = dict(
    music="otto_2", music_auto=AUTO,
    sfx=[sfx("applause", "Ora", -15, -0.6, dur=4.5, fade_in=0.3, fade_out=2.5)],
)

V2["primavalle"]["scene_patch"] = {
    2: {"type": "print", "cue": "Canta", "img": "File:Mattia Battistini (BM 1887,0312.65).jpg", "credit": "Caricatura del 1887, British Museum · pubblico dominio",
        "zoom": [1.0, 1.07], "chip": {"text": "Dall'Europa all'America, in una caricatura del 1887", "cue": "Londra."}}}
V2["primavalle"]["credits_short"] = ("CAPTAIN RAJU, Beshevl, Nikolai Bulykin, Blackcat (CC BY-SA 4.0); Ersugo (CC BY 4.0); caricatura del 1887, British Museum; "
                                     "manifesto di Werther; Jensens; registrazione Victor 92046, 1906 (pubblico dominio).")

# ---------------------------------------------------------------- III · Montesacro (Roma antica)
V2["montesacro"].update(
    music="antica_3", music_auto=AUTO,
    scenes=[
        {"type": "date", "cue": ["Agrippa", 2], "big": "503", "small": ["avanti Cristo"], "top": 500,
         "namecard": {"title": "Menenio Agrippa", "sub": "console di Roma · morto nel 493 a.C.", "cue": "console"}},
        {"type": "print", "cue": "Nove", "img": "File:Uprising of the plebeyans, c. 494 (First secessio plebis).jpg", "credit": "Incisione del 1872 circa · pubblico dominio",
         "maxw": 1000, "zoom": [1.0, 1.08], "chip": {"text": "494 a.C. · la plebe lascia Roma", "cue": "lascia"}},
        {"type": "photo", "cue": "proprio", "img": "File:Q16 Montesacro - riserva Valle Aniene 2989.JPG", "credit": "Foto Lalupa · CC BY-SA 3.0", "zoom": [1.0, 1.08], "dark": 0.25,
         "quote": {"lines": ["Roma resta", "senza braccia"], "cue": ["senza", 1], "size": 112}},
        {"type": "print", "cue": ["A", 1], "img": "File:Wenceslas Hollar - The belly and the members 2.jpg", "credit": "Wenceslaus Hollar, Seicento · pubblico dominio",
         "maxw": 960, "zoom": [1.0, 1.08], "chip": {"text": "La favola del ventre e delle membra", "cue": "racconto:"}},
        {"type": "print", "cue": "stomaco", "img": "File:Page 73 illustration from The Fables of Æsop (Jacobs).png",
         "credit": "Richard Heighway, The Fables of Æsop · pubblico dominio", "maxw": 980, "zoom": [1.0, 1.06]},
        {"type": "print", "cue": "torna,", "img": "File:Tribuno della plebe - Vecellio Cesare - 1860.jpg", "credit": "Cesare Vecellio, Habiti antichi · pubblico dominio",
         "crop": [0.02, 0.02, 0.50, 0.98], "zoom": [1.0, 1.07], "chip": {"text": "Un tribuno della plebe, nel libro di Cesare Vecellio", "cue": "tribuni"}},
        {"type": "photo", "cue": ["Menenio", 3], "img": "File:Mausoleo di Menenio Agrippa 03.jpg", "credit": "Foto Saverio.G · CC BY-SA 4.0", "zoom": [1.0, 1.08],
         "chip": {"text": "Via Nomentana · il sepolcro detto di Menenio Agrippa", "cue": "funerale"}},
    ],
    sfx=[sfx("murmur", "lascia", -14, -0.3, dur=7.5, fade_in=0.8, fade_out=2.0)],
    credits_short="Lolli 6207, Saverio.G (CC BY-SA 4.0); incisione del 1872 circa; Wenceslaus Hollar; Richard Heighway; Cesare Vecellio (pubblico dominio); Lalupa, Luca Aless (CC BY-SA 3.0).",
)

# ---------------------------------------------------------------- IV · Pietralata (Roma antica)
V2["pietralata"].update(
    music="antica_1", music_auto=AUTO,
    scenes=[
        {"type": "coin", "cue": "Figlia", "img": "File:Galla Placidia (rechts) und ihre Kinder.jpg", "credit": "Medaglione d'oro e vetro, V secolo · pubblico dominio",
         "circle": [0.5, 0.5, 0.48], "namecard": {"title": "Galla Placidia", "sub": "imperatrice · 390 circa – 450", "cue": ["Galla", 2]}},
        {"type": "photo", "cue": ["Nel", 1], "img": "File:Visigoths sack Rome.jpg", "credit": "Joseph-Noël Sylvestre, 1890 · pubblico dominio",
         "zoom": [1.0, 1.08], "from": [0.5, 0.45], "to": [0.5, 0.38], "fx": {"kind": "fire", "cue": "saccheggiano", "seed": 21},
         "chip": {"text": "410 · i Visigoti saccheggiano Roma", "cue": "410"}},
        {"type": "photo", "cue": "Poi", "img": "File:Ataúlfo by Raimundo Madrazo.jpg", "credit": "Raimundo de Madrazo · pubblico dominio",
         "zoom": [1.05, 1.15], "from": [0.5, 0.30], "to": [0.5, 0.26], "chip": {"text": "Ataulfo, re dei Visigoti", "cue": "Ataulfo"}},
        {"type": "print", "cue": "dono", "img": "File:Athaulf's Vermählung mit Placidia - Oscar Pletsch, 1855 - Die deutsche Geschichte in Bildern, 1862.jpg",
         "credit": "Oscar Pletsch, 1855 · pubblico dominio", "maxw": 1000, "zoom": [1.0, 1.07], "chip": {"text": "414 · le nozze, a Narbona", "cue": "bottino"}},
        {"type": "print", "cue": "Rimasta", "img": "File:Hermann Knackfuß - Galla Placidia with Alarich.jpg", "credit": "Hermann Knackfuß · pubblico dominio", "maxw": 1000,
         "zoom": [1.0, 1.07], "chip": {"text": "Riconsegnata ai Romani in cambio di grano", "cue": "grano."}},
        {"type": "coin", "cue": ["Sposa", 2], "img": "File:GallaPlacidia.JPG", "credit": "Foto Smalljim · CC BY-SA 3.0", "circle": [0.52, 0.48, 0.44],
         "chip": {"text": "Galla Placidia Augusta su un medaglione d'oro", "cue": "Augusta."}},
        {"type": "coin", "cue": "Quando", "img": "File:Gold Solidus of Valentinian III, 426-430.jpg", "credit": "Solido d'oro, American Numismatic Society · CC0",
         "circle": [0.5, 0.5, 0.49], "chip": {"text": "Il figlio, Valentiniano III, su un solido d'oro", "cue": "Valentiniano"}},
        {"type": "photo", "cue": "Ravenna,", "img": "File:Mausoleum of Galla Placidia (Ravenna) - Dome interior.jpg", "credit": "Foto Commonists · CC BY-SA 4.0",
         "zoom": [1.0, 1.10], "from": [0.5, 0.5], "to": [0.5, 0.42], "fx": {"kind": "twinkle", "seed": 5, "n": 70, "box": [0.05, 0.08, 0.95, 0.8]},
         "chip": {"text": "Ravenna · Mausoleo di Galla Placidia", "cue": "mausoleo"}},
    ],
    sfx=[sfx("fire_n", "saccheggiano", -15, -0.3, dur=4.0, fade_out=1.5)],
    credits_short="Marten253, Smalljim (CC BY-SA 3.0); medaglione del V secolo; J.-N. Sylvestre; R. de Madrazo; Oscar Pletsch, 1855; Hermann Knackfuß (pubblico dominio); ANS (CC0); Commonists (CC BY-SA 4.0).",
)

# ---------------------------------------------------------------- V · Centocelle (Cinquecento)
V2["centocelle"].update(
    music="rinasc_3", music_auto=AUTO,
    scenes=[
        {"type": "photo", "cue": ["Felice", 2], "img": "File:Cantalice - Torre del Cassero.JPG", "credit": "Foto 66colpi · CC BY-SA 4.0", "zoom": [1.0, 1.08],
         "namecard": {"title": "Felice da Cantalice", "sub": "frate cappuccino · 1515–1587", "cue": "nasce"}},
        {"type": "print", "cue": "Fa", "img": "File:Carlo Ceresa - The Vision of St Felix of Cantalice - WGA04651.jpg", "credit": "Carlo Ceresa · pubblico dominio", "zoom": [1.0, 1.07],
         "chip": {"text": "San Felice da Cantalice, dipinto di Carlo Ceresa", "cue": "cappuccini."}},
        {"type": "print", "cue": ["Lo", 1], "img": "File:Rubens Felice da Cantalice.JPG", "credit": "Cerchia di Rubens · pubblico dominio", "zoom": [1.0, 1.07],
         "chip": {"text": "Con il sacco del questuante", "cue": "sacco"}},
        {"type": "photo", "cue": ["chi", 2], "img": "File:Prenestino-Centocelle - S. Felice da Cantalice 3.JPG", "credit": "Foto Croberto68 · CC BY-SA 3.0", "zoom": [1.0, 1.07],
         "dark": 0.30, "from": [0.5, 0.42], "to": [0.5, 0.38], "quote": {"lines": ["«Deo gratias»"], "cue": "Deo", "size": 130}},
        {"type": "photo", "cue": ["Un", 2], "img": "File:Rubens Felice da Cantalice.JPG", "credit": "Cerchia di Rubens · pubblico dominio",
         "zoom": [1.9, 2.1], "from": [0.60, 0.56], "to": [0.58, 0.60], "dark": 0.1, "chip": {"text": "Una moneta, per scherzo, nel sacco", "cue": "moneta"}},
        {"type": "photo", "cue": ["Nel", 3], "img": "File:San Félix Cantalicio con la Virgen y el Niño (Bartolomé Esteban Murillo).jpg",
         "credit": "Murillo, 1668 · foto Jl FilpoC, CC BY-SA 4.0", "zoom": [1.0, 1.08], "from": [0.5, 0.55], "to": [0.5, 0.45],
         "fx": {"kind": "dust", "seed": 6, "n": 60}, "chip": {"text": "1712 · il primo santo cappuccino", "cue": "santo."}},
    ],
    sfx=[sfx("coin", "moneta", -9, -0.1), sfx("bells_n", "santo.", -15, -0.2, dur=5.5, fade_out=2.0)],
    credits_short="Croberto68 (CC BY-SA 3.0); 66colpi, Jl FilpoC (CC BY-SA 4.0); Carlo Ceresa; cerchia di Rubens; Murillo (pubblico dominio).",
)

# ---------------------------------------------------------------- VI · Torre Angela (Rinascimento)
V2["torreangela"].update(
    music="rinasc_4", music_auto=AUTO,
    scenes=[
        {"type": "photo", "cue": "Un", "img": "File:Amico Aspertini - Saint Sebastian.jpg", "credit": "Amico Aspertini, San Sebastiano · pubblico dominio",
         "zoom": [1.0, 1.06], "from": [0.5, 0.30], "to": [0.5, 0.40], "namecard": {"title": "Amico Aspertini", "sub": "pittore · 1474 circa – 1552", "cue": "pittore"}},
        {"type": "photo", "cue": "Giorgio", "img": "File:Giorgio Vasari, San Luca che dipinge la Vergine (allegoria della pittura), 1570, 09 autoritratto di vasari.jpg",
         "credit": "Foto Sailko · CC BY 3.0", "zoom": [1.05, 1.15], "from": [0.42, 0.45], "to": [0.48, 0.42],
         "chip": {"text": "Giorgio Vasari, autoritratto nei panni di san Luca", "cue": "Vasari"}},
        {"type": "photo", "cue": ["era", 2], "img": "File:Amico aspertini (attr.), adorazione dei magi con stemma vitelli, 01.jpg",
         "credit": "Amico Aspertini (attr.) · foto Francesco Bini, CC BY-SA 4.0", "zoom": [1.0, 1.10], "from": [0.45, 0.5], "to": [0.55, 0.46], "dark": 0.30,
         "quote": {"lines": ["il chiaro con una mano,", "lo scuro con l'altra"], "cue": "chiaro", "size": 92, "pitch": 104}},
        {"type": "print", "cue": ["Da", 2], "img": "File:Drawing, sketch-book (BM 1898,1123.3.39).jpg", "credit": "Taccuino di Aspertini, British Museum · pubblico dominio",
         "maxw": 1000, "zoom": [1.0, 1.08], "chip": {"text": "Disegni dall'antico, in un taccuino di Aspertini", "cue": "sarcofagi,"}},
        {"type": "print", "cue": ["Uno", 1], "img": "File:Aspertini wolfegg.jpg", "credit": "Amico Aspertini, Codex Wolfegg · pubblico dominio", "maxw": 1000, "zoom": [1.0, 1.07],
         "chip": {"text": "Il Codice Wolfegg", "cue": "Wolfegg,"}},
        {"type": "print", "cue": "Tornato", "img": "File:Amico Aspertini, Oratorio di Santa Cecilia, Martyrdom of Valerian and his brother Tiburtius.jpg",
         "credit": "Amico Aspertini · pubblico dominio", "zoom": [1.0, 1.07], "chip": {"text": "Bologna · Oratorio di Santa Cecilia", "cue": "Cecilia"}},
    ],
    sfx=[sfx("brush", "chiaro", -13, -0.2, dur=3.5, fade_out=1.0), sfx("quill", "taccuini", -16, 0.0, dur=4.0, fade_in=0.3, fade_out=1.2)],
    credits_short="Livioandronico2013, Francesco Bini (CC BY-SA 4.0); Sailko (CC BY 3.0); Amico Aspertini; taccuino del British Museum (pubblico dominio).",
)

# ---------------------------------------------------------------- VII · Cinecittà (Ottocento)
V2["cinecitta"].update(
    music="otto_1", music_auto=AUTO,
    scenes=[
        {"type": "print", "cue": ["Giovanni", 2], "img": "File:Castelnuovo Don Bosco - Casa natale di Don Bosco 2012.jpg", "credit": "Foto Castelnuovodonbosco · CC BY-SA 3.0",
         "maxw": 1000, "zoom": [1.0, 1.07], "fx": {"kind": "snow", "seed": 8, "amount": 0.45, "wind": 40},
         "namecard": {"title": "Giovanni Bosco", "sub": "sacerdote · 1815–1888", "cue": "nasce"}},
        {"type": "photo", "cue": "nove", "img": "File:Roncogno, chiesa di Sant'Anna - Statua san Giovanni Bosco.jpg", "credit": "Foto Syrio · CC BY-SA 4.0",
         "zoom": [1.0, 1.08], "from": [0.5, 0.45], "to": [0.5, 0.40], "chip": {"text": "Il sogno dei nove anni: i ragazzi", "cue": "sogno"}},
        {"type": "date", "cue": "Impara", "big": "SALTIMBANCO", "small": ["giochi di prestigio e acrobazie", "per portare i ragazzi a pregare"]},
        {"type": "photo", "cue": "così", "img": "File:Bolzano, chiesa di San Giovanni Bosco - Statua don Bosco.jpg", "credit": "Foto Syrio · CC BY-SA 4.0",
         "zoom": [1.0, 1.08], "from": [0.5, 0.45], "to": [0.5, 0.40]},
        {"type": "date", "cue": "Per", "big": "GARZONE", "small": ["cameriere, stalliere:", "così si paga gli studi"]},
        {"type": "photo", "cue": "Diventato", "img": "File:Torino - Basilica di Maria Ausiliatrice - 2025-09-21 10-54-05 001.jpeg", "credit": "Foto Monishot · CC BY-SA 4.0",
         "zoom": [1.0, 1.07], "from": [0.5, 0.45], "to": [0.5, 0.40]},
        {"type": "photo", "cue": "trova", "img": "File:Statua di San Giovanni Bosco davanti a Santa Maria Ausiliatrice a Torino.jpg", "credit": "Foto TorinoDoc · CC BY 4.0",
         "zoom": [1.12, 1.25], "from": [0.5, 0.55], "to": [0.5, 0.50], "chip": {"text": "Torino · Valdocco, dove nascono i Salesiani", "cue": "Valdocco:"}},
    ],
    sfx=[sfx("drumroll", "batte", -12, -0.6), sfx("children", ["ragazzi", 2], -15, -0.2, dur=5.5, fade_in=0.5, fade_out=2.0)],
    credits_short="Justinawind, Syrio, Monishot, CAPTAIN RAJU (CC BY-SA 4.0); Castelnuovodonbosco (CC BY-SA 3.0); TorinoDoc (CC BY 4.0).",
)

# ---------------------------------------------------------------- VIII · Garbatella (Ottocento)
V2["garbatella"].update(
    music="otto_4", music_auto=AUTO,
    scenes=[
        {"type": "print", "cue": ["Benedetto", 2], "img": "File:Benedetto Brin, ministro della marina.jpg", "credit": "Ritratto inciso · pubblico dominio", "zoom": [1.0, 1.07],
         "namecard": {"title": "Benedetto Brin", "sub": "ingegnere navale · 1833–1898", "cue": "torinese,"}},
        {"type": "print", "cue": "Progettò", "img": "File:Caio Duilio - The British Navy, Volume I - 1882.png", "credit": "Eduardo de Martino, 1882 · pubblico dominio", "maxw": 1000,
         "zoom": [1.0, 1.07], "chip": {"text": "La Duilio in un libro inglese del 1882", "cue": "Duilio"}},
        {"type": "print", "cue": "armate", "img": "File:Sparo del cannone da 100 sulla corazzata “Italia” (xilografia).jpg", "credit": "Xilografia da Gennaro D'Amato · CC0",
         "maxw": 1000, "zoom": [1.0, 1.08], "chip": {"text": "Lo sparo del cannone da cento tonnellate", "cue": "britannica."}},
        {"type": "photo", "cue": "Poi", "img": "File:'Italia,' first class ironclad of the Italian Navy LCCN2003672917 cropped.jpg", "credit": "Stampa a colori, Library of Congress · pubblico dominio",
         "zoom": [1.25, 1.32], "from": [0.30, 0.5], "to": [0.62, 0.5], "chip": {"text": "La corazzata Italia, con lo scafo d'acciaio", "cue": "d'acciaio."}},
        {"type": "photo", "cue": "volle", "img": "File:Orneore metelli, le acciaierie di terni, anni 1922-1938 ca., 02 m.jpg", "credit": "Orneore Metelli · foto Francesco Bini, CC BY-SA 4.0",
         "zoom": [1.20, 1.30], "from": [0.40, 0.5], "to": [0.58, 0.48], "chip": {"text": "Le acciaierie di Terni, dipinte da Orneore Metelli", "cue": "Terni,"}},
        {"type": "date", "cue": ["Fu", 2], "big": "MINISTRO", "small": ["della Marina e degli Esteri"]},
    ],
    sfx=[sfx("cannon", "tonnellate,", -8, -0.1)],
    credits_short="Lalupa (CC BY-SA 3.0); ritratto inciso; Eduardo de Martino, 1882; stampa della Library of Congress (pubblico dominio); xilografia da G. D'Amato (CC0); Francesco Bini (CC BY-SA 4.0).",
)

# ---------------------------------------------------------------- II · Trieste-Salario (Ottocento)
V2["trieste"].update(
    music="otto_3", music_auto=AUTO,
    display=[["Umberto", "Primo.", "I."]],
    scenes=[
        {"type": "print", "cue": ["Margherita", 2], "img": "File:Ritratto di S.M. Margherita di Savoia.png", "credit": "Pasquale Di Criscito, 1878 · pubblico dominio", "zoom": [1.0, 1.07],
         "namecard": {"title": "Margherita di Savoia", "sub": "prima regina d'Italia · 1851–1926", "cue": "nasce"}},
        {"type": "print", "cue": "Elegante", "img": "File:16-12-30 Margherita di Savoia - Giuseppe Bertini (1890).jpg",
         "credit": "Giuseppe Bertini, 1890 · foto Bettylella, CC BY-SA 4.0", "crop": [0.21, 0.15, 0.79, 0.80], "zoom": [1.0, 1.07],
         "chip": {"text": "1878 · l'ode di Carducci «Alla regina d'Italia»", "cue": "Carducci"}},
        {"type": "photo", "cue": "Napoli,", "img": "File:Pizza-napoletana.jpg", "credit": "Foto Fabryx98 · CC BY-SA 4.0", "zoom": [1.0, 1.10],
         "chip": {"text": "Pomodoro, mozzarella e basilico", "cue": "pomodoro,"}},
        {"type": "print", "cue": ["Era", 2], "img": "File:Capanna Regina Margherita from Southwest.jpg", "credit": "Foto Capricorn4049 · CC BY-SA 4.0", "maxw": 1000,
         "zoom": [1.0, 1.08], "fx": {"kind": "snow", "seed": 11, "amount": 0.7, "wind": 120},
         "chip": {"text": "Monte Rosa, 4554 metri · la Capanna Margherita", "cue": "Capanna"}},
        {"type": "date", "cue": "grazie", "big": "1880", "small": ["una borsa di studio della regina", "per il giovane Giacomo Puccini"]},
    ],
    sfx=[sfx("blizzard_n", "sale", -17, -0.3, dur=6.5, fade_in=0.8, fade_out=2.0)],
    credits_short="Markos90 (CC BY-SA 3.0); Pasquale Di Criscito, 1878 (pubblico dominio); Fabryx98, Bettylella, Capricorn4049 (CC BY-SA 4.0); Antonio Buttinelli (CC BY-SA 3.0).",
)

# ---------------------------------------------------------------- IX · Torrino (Rinascimento)
V2["torrino"].update(
    music="rinasc_2", music_auto=AUTO,
    scenes=[
        {"type": "print", "cue": ["Battista", 2], "img": "File:Baptista Mantuanus Carmelita, PA09162 (cropped).jpg", "credit": "Ritratto di Melchior Schwarzenberger · pubblico dominio",
         "zoom": [1.0, 1.07], "namecard": {"title": "Battista Spagnoli", "sub": "il Mantovano · 1448–1516", "cue": "Mantovano,"}},
        {"type": "coin", "cue": "diventa", "img": "File:Mea, medaglia di battista spagnoli, beato, teologo e poeta carmelitano, 1500-15 ca. 01.jpg",
         "credit": "Foto Sailko · CC BY 3.0", "circle": [0.5, 0.5, 0.47], "chip": {"text": "Medaglia di Battista Spagnoli, inizio Cinquecento", "cue": "carmelitano:"}},
        {"type": "print", "cue": "amico", "img": "File:Andrea Mantegna, Camera degli Sposi, 1465-74, parete della Corte.jpg", "credit": "Andrea Mantegna, Camera degli Sposi · pubblico dominio",
         "maxw": 1000, "zoom": [1.0, 1.07], "chip": {"text": "Mantegna dipinge la corte dei Gonzaga", "cue": "Mantegna"}},
        {"type": "photo", "cue": "frequenta", "img": "File:Tizian - Porträt der Isabella d'Este.jpg", "credit": "Tiziano, Isabella d'Este · pubblico dominio",
         "zoom": [1.0, 1.07], "from": [0.5, 0.32], "to": [0.5, 0.28], "chip": {"text": "Isabella d'Este, ritratta da Tiziano", "cue": "Isabella"}},
        {"type": "date", "cue": "Scrive", "big": "50.000", "small": ["versi in latino"]},
        {"type": "photo", "cue": "Le", "img": "File:Martin Luther as an Augustinian Monk MET DP102205.jpg", "credit": "Lucas Cranach il Vecchio, 1520, Met Museum · CC0",
         "zoom": [1.0, 1.08], "from": [0.5, 0.40], "to": [0.5, 0.35], "chip": {"text": "Martin Lutero, inciso da Cranach", "cue": "Lutero"}},
        {"type": "photo", "cue": "Erasmo", "img": "File:Erasmus of Rotterdam MET DP102202.jpg", "credit": "Albrecht Dürer, 1526, Met Museum · CC0",
         "zoom": [1.0, 1.08], "from": [0.55, 0.5], "to": [0.6, 0.45], "chip": {"text": "Erasmo da Rotterdam, inciso da Dürer", "cue": "Virgilio"}},
        {"type": "print", "cue": "Persino", "img": "File:Love's Labour's Lost, 1598.jpg", "credit": "University of Edinburgh Heritage Collections · CC BY 3.0", "maxw": 1000,
         "zoom": [1.0, 1.07], "chip": {"text": "Pene d'amor perdute, edizione del 1598", "cue": "Pene"}},
        {"type": "photo", "cue": "molti", "img": "File:Virgil mosaic in the Bardo National Museum (Tunis) (12241228546).jpg", "credit": "Mosaico del Bardo, Tunisi · foto Boyd Dwyer, pubblico dominio",
         "zoom": [1.05, 1.14], "from": [0.5, 0.42], "to": [0.5, 0.38], "chip": {"text": "Virgilio, l'altro Mantovano, in un mosaico romano", "cue": "creduto"}},
    ],
    sfx=[sfx("quill", "Scrive", -15, -0.2, dur=3.5, fade_in=0.3, fade_out=1.0)],
    credits_short="Taliesin (CC BY-SA 3.0); M. Schwarzenberger, Mantegna, Tiziano, mosaico del Bardo (pubblico dominio); Sailko (CC BY 3.0); Met Museum (CC0); University of Edinburgh (CC BY 3.0).",
)

# ---------------------------------------------------------------- XI · Marconi (Medioevo)
V2["marconi"].update(
    music="medievale_b", music_auto=AUTO,
    scenes=[
        {"type": "photo", "cue": "Un", "img": "File:Bologna, biblia sacra, 1250-60 circa, pluteo 1 dex 7, 02.jpg", "credit": "Foto Sailko · CC BY 3.0", "zoom": [1.0, 1.10],
         "from": [0.5, 0.45], "to": [0.5, 0.55], "chip": {"text": "Miniature bolognesi del Duecento", "cue": "libri."}},
        {"type": "print", "cue": "Nasce", "img": "File:Gubbio palazzo dei Consoli xilografia.jpg", "credit": "Giuseppe Barberis · pubblico dominio", "zoom": [1.0, 1.07],
         "namecard": {"title": "Oderisi da Gubbio", "sub": "miniatore · 1240 circa – 1299", "cue": ["Gubbio", 2]}},
        {"type": "photo", "cue": "Gli", "img": "File:Bologna, biblia sacra, 1250-60 circa, pluteo 1 dex 3, 02.jpg", "credit": "Foto Sailko · CC BY 3.0", "zoom": [1.0, 1.08],
         "chip": {"text": "Una Bibbia miniata a Bologna, 1250 circa", "cue": "Corradino,"}},
        {"type": "print", "cue": "Dante", "img": "File:Houghton Library Inc 4877 (B), y i verso.png", "credit": "Commedia con il commento di Landino, Houghton Library · pubblico dominio",
         "zoom": [1.0, 1.08], "chip": {"text": "«Oderisi miniatore» tra i superbi, in un'incisione del Quattrocento", "cue": "superbi"}},
        {"type": "photo", "cue": "saluta", "img": "File:Bologna, biblia sacra, 1250-60 circa, pluteo 1 dex 7, 03.jpg", "credit": "Foto Sailko · CC BY 3.0", "zoom": [1.0, 1.09],
         "from": [0.5, 0.55], "to": [0.5, 0.45], "chip": {"text": "«l'onor d'Agobbio», lo chiama Dante", "cue": ["Gubbio", 3]}},
        {"type": "print", "cue": ["Ma", 2], "img": "File:Attilio Razzolini - La Divina Commedia, 1902, 048 - Purgatorio Canto XI.jpg", "credit": "Attilio Razzolini, 1902 · pubblico dominio",
         "maxw": 1000, "zoom": [1.0, 1.07], "chip": {"text": "Purgatorio, canto XI", "cue": "Franco"}},
        {"type": "photo", "cue": "«Credette", "img": "File:Cimabue 032.jpg", "credit": "Cimabue, Maestà · pubblico dominio", "zoom": [1.0, 1.08], "dark": 0.45,
         "quote": {"lines": ["«Credette Cimabue", "ne la pittura", "tener lo campo,"], "cue": "«Credette", "size": 96, "top": 520, "pitch": 108}, "hide_subs": True},
        {"type": "photo", "cue": ["ora", 1], "img": "File:Madonna di Ognissanti by Giotto.jpg", "credit": "Giotto, Madonna di Ognissanti · pubblico dominio", "zoom": [1.0, 1.08], "dark": 0.45,
         "quote": {"lines": ["e ora ha Giotto", "il grido»"], "cue": ["ora", 1], "size": 104, "top": 560, "pitch": 116}, "hide_subs": True},
    ],
    closing={"cue": ["Ora", 2], "img": "File:Drinking fountain in Via Oderisi da Gubbio, Rome, Italy.jpg", "credit": "Foto Dieterdreist · CC BY 4.0", "from": [0.5, 0.5]},
    sfx=[sfx("quill", "decorava", -15, -0.2, dur=4.0, fade_in=0.3, fade_out=1.2)],
    credits_short="Dieterdreist (CC BY 4.0); Sailko (CC BY 3.0); Giuseppe Barberis; Houghton Library; Attilio Razzolini, 1902; Cimabue; Giotto (pubblico dominio).",
)
