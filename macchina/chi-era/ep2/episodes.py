"""Seconde puntate di «Chi era?»: un secondo personaggio per ogni quartiere.
Stessa grafica e stessi account delle prime; musica d'epoca già pagata (diversa da quella della prima puntata dello stesso account).
Immagini: Wikimedia Commons (scaricate con scripts/getimg.py) e magazzino comune QuartieriNews/da-vicino-materiali (ep2/reuse.py).
Suoni: data/sfx/*.wav a -20 LUFS (i nuovi da ElevenLabs, flow uAzEWzFpWbBVAgZSib6n; gli altri già nel magazzino)."""
import sys
sys.path.insert(0, "/home/claude/davicino/ep2")
from texts2 import T2

SFX = "/home/claude/davicino/data/sfx"
AUTO = {"under_db": -14.0, "end_db": -7.0, "keep": 0.4}
BASE = {  # slug della prima puntata, tipo e nome della via, musica
    "prati_2": ("prati", "Via", "Pietro della Valle", "rinasc_1"),
    "trieste_2": ("trieste", "Piazza", "Giovanni Winckelmann", "rinasc_2"),
    "montesacro_2": ("montesacro", "Via", "Jacopo Sannazzaro", "rinasc_3"),
    "pietralata_2": ("pietralata", "Via", "Mozart", "otto_2"),
    "centocelle_2": ("centocelle", "Via", "Domenico Panaroli", "rinasc_4"),
    "torreangela_2": ("torreangela", "Via", "Jacopo Torriti", "medievale_a"),
    "cinecitta_2": ("cinecitta", "Viale", "Spartaco", "antica_3"),
    "garbatella_2": ("garbatella", "Via", "Francesco Antonio Pigafetta", "rinasc_2"),
    "torrino_2": ("torrino", "Via", "Sant'Andrea Corsini", "medievale_b"),
    "ostia_2": ("ostia", "Piazza", "Giuliano della Rovere", "rinasc_4"),
    "marconi_2": ("marconi", "Via", "Bartolomeo Cristofori", "rinasc_1"),
    "monteverde_2": ("monteverde", "Via", "Edoardo Jenner", "otto_4"),
    "aurelio_2": ("aurelio", "Via", "Maria Malibran", "otto_3"),
    "primavalle_2": ("primavalle", "Via", "Giuseppe Mezzofanti", "otto_1"),
    "cassia_2": ("cassia", "Via", "Flaminia", "antica_1"),
}
PD = "pubblico dominio"


def sfx(name, cue, gain, offset=0.0, **kw):
    return dict(file=f"{SFX}/{name}.wav", cue=cue, gain_db=gain, offset=offset, **kw)


E = {}

# ---------------------------------------------------------------- I · Prati · Pietro Della Valle
E["prati_2"] = dict(
    opening={"img": "File:Chiesa Sacro Cuore del Suffragio Rome.jpg", "credit": "Foto acediscovery · CC BY 4.0", "from": [0.5, 0.42], "to": [0.5, 0.36]},
    scenes=[
        {"type": "print", "cue": ["Pietro", 2], "img": "File:Pietro Della Valle.jpg", "credit": f"Thomas Hirschmann, XVII secolo · {PD}",
         "crop": [0.0, 0.0, 1.0, 0.78], "zoom": [1.0, 1.07],
         "namecard": {"title": "Pietro Della Valle", "sub": "viaggiatore romano · 1586–1652", "cue": "nobile"}},
        {"type": "date", "cue": ["Nel", 2], "big": "1614", "small": ["parte per l'Oriente", "dopo una delusione d'amore"]},
        {"type": "print", "cue": "Costantinopoli,", "img": "File:Pietro della Valle Reißbeschreibung.jpg", "credit": f"Frontespizio dei Viaggi, edizione tedesca del 1674 · {PD}",
         "zoom": [1.0, 1.07], "chip": {"text": "I suoi Viaggi, tradotti in tutta Europa", "cue": "piramidi,"}},
        {"type": "print", "cue": "Baghdad", "img": "File:Sitti Maani Gioerida della Valle.jpg", "credit": f"Da Jan van Hasselt, 1627 · {PD}",
         "crop": [0.0, 0.0, 1.0, 0.8], "zoom": [1.0, 1.07],
         "namecard": {"title": "Sitti Maani", "sub": "sposa Pietro a Baghdad nel 1616", "cue": "Sitti"}},
        {"type": "photo", "cue": "Persepoli", "img": "File:Copper engraving of Persepolis.jpg", "credit": f"Persepoli in un'incisione del 1724 · {PD}",
         "zoom": [1.05, 1.18], "from": [0.35, 0.5], "to": [0.62, 0.5],
         "chip": {"text": "Il primo europeo a descrivere il cuneiforme", "cue": "primo"}},
        {"type": "print", "cue": "Quando", "img": "File:Pietro della Valle - Voyages de Pietro della Valle.jpg", "credit": f"Pietro e Maani nei Voyages de Pietro della Valle · {PD}",
         "zoom": [1.0, 1.08], "chip": {"text": "Pietro e Maani", "cue": "mummificare"}},
        {"type": "photo", "cue": "fino", "img": "File:Santa Maria in Aracoeli Rome interior.jpg", "credit": "Foto MatthiasKabel · CC BY-SA 3.0",
         "zoom": [1.0, 1.08], "from": [0.5, 0.62], "to": [0.5, 0.48], "chip": {"text": "Santa Maria in Aracoeli, Roma", "cue": "seppellisce"}},
        {"type": "photo", "cue": "dall'Oriente", "img": "File:Turkish Angora cat.jpg", "credit": "Foto SlowPhoton · CC BY-SA 4.0",
         "zoom": [1.0, 1.08], "from": [0.5, 0.42], "to": [0.5, 0.38], "chip": {"text": "Il gatto d'Angora", "cue": "gatti"}},
    ],
    closing={"cue": "Ora", "img": "File:Roma. Il nuovo quartiere dei Prati, visto dal Pincio (xilografia).jpg", "credit": "Xilografia dell'Ottocento · CC0", "from": [0.5, 0.5]},
    sfx=[sfx("caravan", "parte", -16, -0.2, dur=5.5, fade_out=1.8), sfx("quill", "copia", -16, 0.0, dur=2.6, fade_out=0.6),
         sfx("bells_n", "seppellisce", -21, -0.2, dur=3.6, fade_out=1.4)],
    credits_short="acediscovery (CC BY 4.0); Thomas Hirschmann; edizione tedesca dei Viaggi, 1674; da Jan van Hasselt; incisione di Persepoli, 1724; "
                  "Voyages de Pietro della Valle (pubblico dominio); MatthiasKabel (CC BY-SA 3.0); SlowPhoton (CC BY-SA 4.0); xilografia dell'Ottocento (CC0).",
)

# ---------------------------------------------------------------- II · Trieste-Salario · Johann Joachim Winckelmann
E["trieste_2"] = dict(
    opening={"img": "File:Arco Quartiere coppedè.jpg", "credit": "Foto Livioandronico2013 · CC BY-SA 4.0", "from": [0.5, 0.45], "to": [0.5, 0.40]},
    scenes=[
        {"type": "print", "cue": "Johann", "img": "File:Angelika Kauffmann - Bildnis Johann Joachim Winckelmann (1764).jpg",
         "credit": f"Angelika Kauffmann, 1764 · {PD}", "crop": [0.0, 0.0, 1.0, 0.82], "zoom": [1.0, 1.07],
         "namecard": {"title": "Winckelmann", "sub": "Johann Joachim · archeologo · 1717–1768", "cue": "nasce"}},
        {"type": "date", "cue": "Studia", "big": "1755", "small": ["dalla Germania", "arriva a Roma"]},
        {"type": "photo", "cue": "Davanti", "img": "File:Belvedere Apollo Pio-Clementino Inv1015.jpg", "credit": f"Apollo del Belvedere · foto Marie-Lan Nguyen, {PD}",
         "zoom": [1.0, 1.08], "from": [0.5, 0.3], "to": [0.5, 0.36], "chip": {"text": "L'Apollo del Belvedere", "cue": "Belvedere"}},
        {"type": "photo", "cue": "Laocoonte", "img": "File:Laocoon Pio-Clementino Inv1059-1064-1067.jpg", "credit": f"Il Laocoonte, Musei Vaticani · foto Marie-Lan Nguyen, {PD}",
         "zoom": [1.05, 1.14], "from": [0.5, 0.35], "to": [0.5, 0.42]},
        {"type": "print", "cue": "cardinale", "img": "File:Johann Joachim Winckelmann (Anton von Maron 1768).jpg", "credit": f"Anton von Maron, 1767 · {PD}",
         "crop": [0.0, 0.0, 1.0, 0.8], "zoom": [1.0, 1.07], "chip": {"text": "Bibliotecario del cardinale Albani", "cue": "biblioteca,"}},
        {"type": "date", "cue": ["nel", 3], "big": "1764", "small": ["soprintendente", "alle antichità di Roma"]},
        {"type": "photo", "cue": "Per", "img": "File:Laocoon Pio-Clementino Inv1059-1064-1067.jpg", "credit": f"Il Laocoonte, Musei Vaticani · foto Marie-Lan Nguyen, {PD}",
         "zoom": [1.25, 1.35], "from": [0.42, 0.3], "to": [0.45, 0.3], "dark": 0.55,
         "quote": {"lines": ["«nobile semplicità", "e quieta grandezza»"], "cue": "semplicità", "size": 96, "pitch": 112}},
        {"type": "photo", "cue": "un'idea", "img": "File:Villa Albani Roma.jpg", "credit": f"Villa Albani · foto Patafisik, {PD}",
         "zoom": [1.0, 1.08], "from": [0.45, 0.5], "to": [0.55, 0.5], "chip": {"text": "Villa Albani, Roma", "cue": "Canova"}},
        {"type": "date", "cue": ["Nel", 4], "big": "1768", "small": ["di ritorno da Vienna", "con medaglie d'oro in dono"]},
        {"type": "photo", "cue": "ferma", "img": "File:Das Cenotaph für Johann Joachim Winckelmann in Triest 01.jpg",
         "credit": "Il cenotafio di Winckelmann a Trieste · foto JensKunstfreund, CC BY-SA 4.0", "zoom": [1.0, 1.08], "from": [0.5, 0.45], "to": [0.5, 0.5],
         "dark": 0.2, "chip": {"text": "Trieste", "cue": "Trieste,"}},
        {"type": "photo", "cue": "vicino", "img": "File:Angelika Kauffmann - Bildnis Johann Joachim Winckelmann (1764).jpg",
         "credit": f"Angelika Kauffmann, 1764 · {PD}", "zoom": [1.15, 1.25], "from": [0.5, 0.3], "to": [0.5, 0.28], "dark": 0.6,
         "quote": {"lines": ["8 giugno", "1768"], "cue": "accoltella", "size": 120, "pitch": 128}},
    ],
    closing={"cue": "Ora", "img": "File:Mausoleo di Santa Costanza - esterno.jpg", "credit": "Foto Grosseto2 · CC BY 4.0", "from": [0.5, 0.5]},
    sfx=[sfx("coin", "medaglie", -13, 0.1), sfx("inn", "locanda", -15, -0.2, dur=4.6, fade_out=1.5)],
    credits_short="Livioandronico2013 (CC BY-SA 4.0); Angelika Kauffmann, 1764; Marie-Lan Nguyen; Anton von Maron, 1767; Patafisik (pubblico dominio); "
                  "JensKunstfreund (CC BY-SA 4.0); Grosseto2 (CC BY 4.0).",
)

# ---------------------------------------------------------------- III · Montesacro · Jacopo Sannazaro
E["montesacro_2"] = dict(
    opening={"img": "File:Q16 Montesacro - città Giardino 2988.JPG", "credit": "Foto Lalupa · CC BY-SA 3.0", "from": [0.5, 0.5], "to": [0.46, 0.5]},
    scenes=[
        {"type": "print", "cue": ["Jacopo", 2], "img": "File:Titian (c. 1488-Venice 1576) - Portrait of Jacopo Sannazaro (1458-1530) - RCIN 407190 - Royal Collection.jpg",
         "credit": f"Tiziano (attribuito), 1514–18 circa · {PD}", "zoom": [1.0, 1.07],
         "namecard": {"title": "Jacopo Sannazaro", "sub": "poeta · 1457–1530", "cue": "poeta"}},
        {"type": "photo", "cue": "Alla", "img": "File:Nicolas Poussin - Et in Arcadia ego (deuxième version).jpg", "credit": f"Nicolas Poussin, Et in Arcadia ego, 1638 · {PD}",
         "zoom": [1.05, 1.14], "from": [0.3, 0.5], "to": [0.45, 0.5], "chip": {"text": "L'Arcadia: pastori, boschi e malinconia", "cue": "pastori"}},
        {"type": "photo", "cue": "amori", "img": "File:Nicolas Poussin - Et in Arcadia ego (deuxième version).jpg", "credit": f"Nicolas Poussin, Et in Arcadia ego, 1638 · {PD}",
         "zoom": [1.35, 1.45], "from": [0.45, 0.55], "to": [0.58, 0.52], "dark": 0.1},
        {"type": "date", "cue": "Quando", "big": "1501", "small": ["il re Federico fugge in Francia", "e Sannazaro lo segue"]},
        {"type": "photo", "cue": "proprio", "img": "File:Iacopo sannazzaro, arcadia, per sigismondo mayr, napoli 1504 (na., bibl. nazionale).jpg",
         "credit": "Arcadia, Napoli 1504 (Biblioteca Nazionale) · foto Sailko, CC BY-SA 4.0", "zoom": [1.05, 1.16], "from": [0.55, 0.45], "to": [0.62, 0.5],
         "chip": {"text": "Arcadia, Napoli 1504", "cue": "1504,"}},
        {"type": "photo", "cue": "diventa", "img": "File:Iacopo sannazzaro, arcadia, per sigismondo mayr, napoli 1504 (na., bibl. nazionale).jpg",
         "credit": "Arcadia, Napoli 1504 (Biblioteca Nazionale) · foto Sailko, CC BY-SA 4.0", "zoom": [1.4, 1.5], "from": [0.62, 0.4], "to": [0.64, 0.5],
         "chip": {"text": "Uno dei libri più letti d'Europa", "cue": "letti"}},
        {"type": "date", "cue": "darà", "big": "1690", "small": ["a Roma nasce", "l'Accademia dell'Arcadia"]},
        {"type": "photo", "cue": "Tornato", "img": "File:Chiesa di Santa Maria del Parto a Mergellina 2.JPG", "credit": "Foto Mentnafunangann · CC BY-SA 3.0",
         "zoom": [1.0, 1.08], "from": [0.5, 0.5], "to": [0.5, 0.42], "chip": {"text": "Santa Maria del Parto, Mergellina", "cue": "Mergellina"}},
        {"type": "photo", "cue": "Sulla", "img": "File:Tomba sannazaro, view.JPG", "credit": "La tomba di Sannazaro · foto Mentnafunangann, CC BY-SA 3.0",
         "zoom": [1.0, 1.1], "from": [0.5, 0.55], "to": [0.5, 0.45], "chip": {"text": "La tomba, con Apollo e Minerva", "cue": "Minerva:"}},
        {"type": "print", "cue": "incidono", "img": "File:Tomba sannazaro, minerva (giuditta) dell'ammannati.jpg", "credit": "Minerva, detta Giuditta · foto Mentnafunangann, CC BY-SA 3.0",
         "maxw": 560, "maxh": 820, "zoom": [1.0, 1.06], "chip": {"text": "Sotto Minerva, il nome IUDITH", "cue": "Giuditta."}},
    ],
    closing={"cue": "Ora", "img": "File:Roma - Chiesa dei Santi Angeli Custodi - 2023-09-30 18-59-35 001.JPG", "credit": "Foto Albarubescens · CC BY-SA 4.0", "from": [0.5, 0.5]},
    sfx=[sfx("pasture", "pastori", -18, -0.3, dur=6.5, fade_in=0.6, fade_out=2.0), sfx("bells_n", "chiesa", -20, -0.2, dur=4.0, fade_out=1.5)],
    credits_short="Lalupa (CC BY-SA 3.0); Tiziano; Nicolas Poussin (pubblico dominio); Sailko (CC BY-SA 4.0); Mentnafunangann (CC BY-SA 3.0); Albarubescens (CC BY-SA 4.0).",
)

# ---------------------------------------------------------------- IV · Pietralata · Wolfgang Amadeus Mozart
E["pietralata_2"] = dict(
    opening={"img": "File:Pietralata 2007.JPG", "credit": "Foto MarteN253 · CC BY-SA 3.0", "from": [0.5, 0.5], "to": [0.45, 0.5]},
    scenes=[
        {"type": "print", "cue": "Wolfgang", "img": "File:Wolfgang Amadé Mozart as a Boy.jpg", "credit": f"Mozart bambino, da C. L. Bode · {PD}", "zoom": [1.0, 1.07],
         "namecard": {"title": "Mozart", "sub": "Wolfgang Amadeus · compositore · 1756–1791", "cue": "nasce"}},
        {"type": "photo", "cue": "batte", "img": "File:Leopold Mozart and His Children Maria Anna and Wolfgang Giving a Concert in Paris MET DP872110.jpg",
         "credit": "J.-B. Delafosse da Carmontelle, 1764 · Metropolitan Museum, CC0", "zoom": [1.0, 1.12], "from": [0.5, 0.3], "to": [0.5, 0.58],
         "chip": {"text": "In concerto con il padre e la sorella", "cue": "corti"}},
        {"type": "print", "cue": "Nell'aprile", "img": "File:Portrait of Wolfgang Amadeus Mozart at the age of 13 in Verona, 1770.jpg",
         "credit": f"Ritratto di Verona, 1770 · {PD}", "zoom": [1.0, 1.07], "chip": {"text": "1770 · a quattordici anni, verso Roma", "cue": "quattordici"}},
        {"type": "photo", "cue": "Nella", "img": "File:Roma interno della Cappella Sistina nel Vaticano.jpg", "credit": f"La Cappella Sistina in un'incisione · {PD}",
         "zoom": [1.05, 1.14], "from": [0.5, 0.5], "to": [0.5, 0.4], "chip": {"text": "La Cappella Sistina", "cue": "Sistina"}},
        {"type": "photo", "cue": "brano", "img": "File:Miserere a 5.e voci - del secondo tuono - Della Capella Pontificia - Di D. Gregorio Allegri Romano - Il Choro risponda Salmegiando vocalmente nella corda di Gesolreut - btv1b108761243 (01 of 12).jpg",
         "credit": f"Il Miserere di Gregorio Allegri, copia del Settecento (BnF) · {PD}", "zoom": [1.05, 1.14], "from": [0.4, 0.4], "to": [0.45, 0.45],
         "chip": {"text": "Copiarlo era vietato", "cue": "copie:"}},
        {"type": "photo", "cue": ["Mozart", 3], "img": "File:Miserere a 5.e voci - del secondo tuono - Della Capella Pontificia - Di D. Gregorio Allegri Romano - Il Choro risponda Salmegiando vocalmente nella corda di Gesolreut - btv1b108761243 (02 of 12).jpg",
         "credit": f"Il Miserere di Gregorio Allegri, copia del Settecento (BnF) · {PD}", "zoom": [1.2, 1.3], "from": [0.5, 0.45], "to": [0.55, 0.5], "dark": 0.55,
         "quote": {"lines": ["tutto", "a memoria"], "cue": "memoria.", "size": 124, "pitch": 132}},
        {"type": "date", "cue": "Due", "big": "2 GIORNI", "small": ["dopo, torna in Sistina", "per qualche correzione"]},
        {"type": "print", "cue": "minaccia", "img": "File:Giovanni Domenico Porta – Ritratto di papa Clemente XIV (c. 1770).jpg", "credit": f"Giovanni Domenico Porta, 1770 circa · {PD}",
         "crop": [0.0, 0.0, 1.0, 0.8], "zoom": [1.0, 1.07], "namecard": {"title": "Clemente XIV", "sub": "papa dal 1769 al 1774", "cue": "Clemente"}},
        {"type": "photo", "cue": "cavaliere", "img": "File:Mozart Bologna portrait copy.jpg", "credit": f"Ritratto di Bologna, 1777 (copia di A. M. Nardi) · {PD}",
         "zoom": [1.15, 1.25], "from": [0.5, 0.42], "to": [0.5, 0.5], "chip": {"text": "La croce dello Speron d'oro, nel ritratto del 1777", "cue": "Speron"}},
    ],
    closing={"cue": "Ora", "img": "File:Chiesa san michele arcangelo a pietralata.JPG", "credit": "Foto Marten253 · CC BY-SA 3.0", "from": [0.5, 0.5]},
    sfx=[sfx("harpsichord", "clavicembalo,", -17, 0.0, dur=3.8, fade_out=1.2), sfx("choir", "Miserere", -17, -0.2, dur=6.5, fade_in=0.5, fade_out=2.0),
         sfx("quill", "trascrive", -16, 0.0, dur=2.6, fade_out=0.6)],
    credits_short="MarteN253 (CC BY-SA 3.0); da C. L. Bode; J.-B. Delafosse, Metropolitan Museum (CC0); ritratto di Verona, 1770; Cappella Sistina, incisione; "
                  "manoscritto del Miserere, BnF; G. D. Porta; ritratto di Bologna, copia di A. M. Nardi (pubblico dominio); Marten253 (CC BY-SA 3.0).",
)

# ---------------------------------------------------------------- V · Centocelle · Domenico Panaroli
E["centocelle_2"] = dict(
    opening={"img": "File:Piazzadeimirti.jpg", "credit": "Foto Vermanio · CC BY-SA 4.0", "from": [0.5, 0.5], "to": [0.45, 0.5]},
    scenes=[
        {"type": "photo", "cue": ["Domenico", 2], "img": "File:Sant'ivo alla sapienza, cortile 02.JPG", "credit": "Sant'Ivo alla Sapienza · foto sailko, CC BY-SA 3.0",
         "zoom": [1.0, 1.08], "from": [0.5, 0.4], "to": [0.5, 0.32], "dark": 0.15,
         "namecard": {"title": "Domenico Panaroli", "sub": "medico e botanico · 1587–1657", "cue": "medico"}},
        {"type": "print", "cue": "Papa", "img": "File:Retrato del Papa Inocencio X. Roma, by Diego Velázquez.jpg", "credit": f"Diego Velázquez, 1650 · {PD}",
         "crop": [0.05, 0.0, 0.95, 0.75], "zoom": [1.0, 1.07], "namecard": {"title": "Innocenzo X", "sub": "papa dal 1644 al 1655", "cue": "Innocenzo"}},
        {"type": "photo", "cue": "Scrive", "img": "File:Chiesa di Sant'Ivo alla Sapienza, before 1976 - Archivio Accademia delle Scienze Torino, MAF 0030.jpg",
         "credit": f"Sant'Ivo alla Sapienza · Archivio dell'Accademia delle Scienze di Torino, {PD}", "zoom": [1.0, 1.08], "from": [0.5, 0.45], "to": [0.5, 0.38],
         "chip": {"text": "Aerologia, 1642: l'aria e la salute", "cue": "atmosferico"}},
        {"type": "photo", "cue": ["Ma", 2], "img": "File:Colosseopiranesi.jpg", "credit": f"G. B. Piranesi, il Colosseo · {PD}",
         "zoom": [1.05, 1.15], "from": [0.4, 0.5], "to": [0.6, 0.5], "dark": 0.1},
        {"type": "date", "cue": ["Nel", 2], "big": "1643", "small": ["il Colosseo:", "case, botteghe e ladri"]},
        {"type": "photo", "cue": "sotto", "img": "File:Christoffer Wilhelm Eckersberg - View of the interior of the Colosseum - Google Art Project.jpg",
         "credit": f"C. W. Eckersberg, 1815 circa · {PD}", "zoom": [1.0, 1.1], "from": [0.5, 0.45], "to": [0.5, 0.55],
         "chip": {"text": "Il Colosseo invaso dalle piante, in un dipinto del 1815", "cue": "vegetazione."}},
        {"type": "photo", "cue": ["Panaroli", 3], "img": "File:Eckersberg, CW - Et parti af det indre af Colosseum - 1816.jpg", "credit": f"C. W. Eckersberg, 1816 · {PD}",
         "zoom": [1.05, 1.16], "from": [0.45, 0.6], "to": [0.55, 0.5], "fx": {"kind": "dust", "seed": 4, "n": 50},
         "chip": {"text": "1643 · il primo elenco delle piante del Colosseo", "cue": "primo"}},
    ],
    closing={"cue": "Ora", "img": "File:Veduta del Parco di Centocelle al tramonto.jpg", "credit": "Foto Leonardo Falcioni · CC BY-SA 4.0", "from": [0.5, 0.5]},
    sfx=[sfx("ruinwind", "Colosseo", -19, -0.4, dur=7.0, fade_in=0.8, fade_out=2.5), sfx("quill", "l'elenco", -16, 0.0, dur=2.6, fade_out=0.6)],
    credits_short="Vermanio (CC BY-SA 4.0); sailko (CC BY-SA 3.0); Diego Velázquez; Archivio dell'Accademia delle Scienze di Torino; G. B. Piranesi; "
                  "C. W. Eckersberg (pubblico dominio); Leonardo Falcioni (CC BY-SA 4.0).",
)

# ---------------------------------------------------------------- VI · Torre Angela · Jacopo Torriti
E["torreangela_2"] = dict(
    opening={"img": "File:Station of Line C Metro in Rome Torre Angela.JPG", "credit": "Foto Livioandronico2013 · CC BY-SA 4.0", "from": [0.5, 0.5], "to": [0.55, 0.5]},
    scenes=[
        {"type": "print", "cue": ["Jacopo", 2], "img": "File:Sainte Lucie Jacopo Torriti Musée de Genoble 04082017 1.jpg",
         "credit": "Santa Lucia, attribuita a Jacopo Torriti · Musée de Grenoble, CC0", "zoom": [1.0, 1.07],
         "namecard": {"title": "Jacopo Torriti", "sub": "pittore e mosaicista · XIII secolo", "cue": "pittore"}},
        {"type": "photo", "cue": "Di", "img": "File:Sainte Lucie Jacopo Torriti Musée de Genoble 04082017 1.jpg", "credit": "Santa Lucia, attribuita a Jacopo Torriti · Musée de Grenoble, CC0",
         "zoom": [1.25, 1.35], "from": [0.5, 0.3], "to": [0.5, 0.34], "dark": 0.55,
         "quote": {"lines": ["di lui", "sappiamo pochissimo"], "cue": "pochissimo:", "size": 104, "pitch": 118}},
        {"type": "print", "cue": "Nel", "img": "File:Nicolaus IV in San Giovanni in Laterano apse mosaic.jpg", "credit": f"Niccolò IV nel mosaico del Laterano · {PD}",
         "maxw": 560, "maxh": 820, "zoom": [1.0, 1.06], "namecard": {"title": "Niccolò IV", "sub": "papa dal 1288 al 1292", "cue": "Niccolò"}},
        {"type": "photo", "cue": "mosaico", "img": "File:Apse decorated with mosaics, Arch Basilica of St John Lateran, Rome, Italy (46411564262).jpg",
         "credit": "San Giovanni in Laterano · foto Deb Nystrom, CC BY 2.0", "zoom": [1.0, 1.1], "from": [0.5, 0.45], "to": [0.5, 0.5],
         "chip": {"text": "L'abside di San Giovanni in Laterano", "cue": "Laterano."}},
        {"type": "photo", "cue": "Lì,", "img": "File:Detail, Apse Mosaic, St. John Lateran, Rome, Italy (46020766322).jpg", "credit": "Foto Deb Nystrom · CC BY 2.0",
         "zoom": [1.05, 1.16], "from": [0.4, 0.55], "to": [0.6, 0.55], "fx": {"kind": "twinkle", "seed": 3, "n": 40, "box": [0.05, 0.1, 0.95, 0.7], "color": [255, 220, 150]}},
        {"type": "date", "cue": "firma:", "big": "LA FIRMA", "small": ["«Iacobus Torriti pictor", "hoc opus fecit»"]},
        {"type": "photo", "cue": "Pochi", "img": "File:Apse mosaic SM Maggiore.jpg", "credit": f"Santa Maria Maggiore · foto Jastrow, {PD}",
         "zoom": [1.0, 1.1], "from": [0.5, 0.5], "to": [0.5, 0.45], "chip": {"text": "L'Incoronazione della Vergine, Santa Maria Maggiore", "cue": "l'Incoronazione"}},
        {"type": "photo", "cue": "figure", "img": "File:Jacopo Torriti, Santi e papa Niccolò IV, mosaici dell'abside di Santa Maria Maggiore a Roma.jpg",
         "credit": "Foto Fabrizio Garrisi · CC0", "zoom": [1.05, 1.15], "from": [0.45, 0.5], "to": [0.55, 0.5],
         "fx": {"kind": "twinkle", "seed": 8, "n": 55, "box": [0.05, 0.05, 0.95, 0.9], "color": [255, 220, 150]}},
    ],
    closing={"cue": "Ora", "img": "File:Basilica di Santa Maria Maggiore abside a Roma.jpg", "credit": "Foto Wolfgang Moroder · CC BY-SA 3.0", "from": [0.5, 0.45]},
    sfx=[sfx("brush", "lavora", -18, 0.0, dur=2.5, fade_out=0.8), sfx("mosaic", "mosaico", -15, 0.0, dur=3.5, fade_out=1.0),
         sfx("mosaic", "fondo", -18, 0.0, dur=3.0, fade_out=1.0)],
    credits_short="Livioandronico2013 (CC BY-SA 4.0); Musée de Grenoble (CC0); mosaico del Laterano (pubblico dominio); Deb Nystrom (CC BY 2.0); "
                  "Jastrow (pubblico dominio); Fabrizio Garrisi (CC0); Wolfgang Moroder (CC BY-SA 3.0).",
)

# ---------------------------------------------------------------- VII · Cinecittà · Spartaco
CAMPANIA_COAST = [[13.56, 41.24], [13.75, 41.24], [13.88, 41.11], [13.94, 41.02], [14.03, 40.92], [14.06, 40.86], [14.08, 40.79], [14.12, 40.82],
                  [14.19, 40.80], [14.25, 40.835], [14.31, 40.83], [14.36, 40.80], [14.44, 40.75], [14.48, 40.70], [14.43, 40.65], [14.37, 40.63],
                  [14.33, 40.58], [14.42, 40.60], [14.55, 40.62], [14.70, 40.66], [14.80, 40.67]]
CAMPANIA_MAP = {
    "sea": CAMPANIA_COAST + [[14.80, 40.40], [13.40, 40.40], [13.40, 41.24]], "coast": CAMPANIA_COAST,
    "river": [[14.50, 41.20], [14.40, 41.17], [14.30, 41.12], [14.21, 41.11], [14.10, 41.06], [13.99, 41.04], [13.94, 41.02]],
    "bbox": [13.62, 14.78, 40.52, 41.32], "box": [30, 420, 1050, 1250], "credit": "Mappa schematica", "sea_color": "#125072",
    "sea_label": {"text": "mar Tirreno", "top": 1150, "left": 70}, "river_label": {"text": "Volturno", "top": 560, "left": 120},
}
E["cinecitta_2"] = dict(
    opening={"img": "File:Chiesa Parrocchiale di San Giovanni Bosco (Rome) in 2022.01.jpg", "credit": "Foto CAPTAIN RAJU · CC BY-SA 4.0", "from": [0.5, 0.45], "to": [0.5, 0.40]},
    scenes=[
        {"type": "photo", "cue": ["Spartaco", 2], "img": "File:Spartacus by Denis Foyatier 1.jpg", "credit": f"Denis Foyatier, Spartaco, 1830 · {PD}",
         "zoom": [1.0, 1.08], "from": [0.5, 0.3], "to": [0.5, 0.38],
         "namecard": {"title": "Spartaco", "sub": "gladiatore trace · morto nel 71 a.C.", "cue": "guerriero"}},
        {"type": "photo", "cue": "Intorno", "img": "File:Retiarius vs secutor from Borghese mosaic.jpg", "credit": f"Mosaico dei gladiatori, Galleria Borghese · {PD}",
         "zoom": [1.05, 1.15], "from": [0.45, 0.5], "to": [0.55, 0.5], "chip": {"text": "Capua · una scuola di gladiatori", "cue": "Capua."}},
        {"type": "print", "cue": "Nel", "img": "File:Lodovico Pogliaghi - Escape of Spartacus and his fellowmen, revolt of Capua 73 BC asi.jpg",
         "credit": f"Lodovico Pogliaghi, 1885 circa · {PD}", "maxw": 620, "maxh": 860, "zoom": [1.0, 1.06], "chip": {"text": "73 a.C. · la fuga da Capua", "cue": "fugge"}},
        dict(CAMPANIA_MAP, type="map", cue="Si", places=[
            {"name": "Capua", "sub": "la scuola di gladiatori", "lon": 14.255, "lat": 41.083, "side": "right"},
            {"name": "Napoli", "lon": 14.25, "lat": 40.85, "side": "left"},
            {"name": "Vesuvio", "sub": "il rifugio dei ribelli", "lon": 14.426, "lat": 40.821, "cue": "Vesuvio,", "side": "right", "big": True}]),
        {"type": "photo", "cue": "uniscono", "img": "File:Spartacus-Vincenzo Vela-MAHG 1896-0007-IMG 8634.JPG", "credit": "Vincenzo Vela, Spartaco · foto Rama, CC BY-SA 3.0",
         "zoom": [1.0, 1.08], "from": [0.5, 0.35], "to": [0.5, 0.42], "dark": 0.15},
        {"type": "date", "cue": "diventano", "big": "9", "small": ["volte almeno", "batte gli eserciti di Roma"]},
        {"type": "print", "cue": "Solo", "img": "File:Tod des Spartacus by Hermann Vogel.jpg", "credit": f"Hermann Vogel, 1882 · {PD}",
         "zoom": [1.0, 1.07], "chip": {"text": "71 a.C. · la morte di Spartaco", "cue": "muore"}},
        {"type": "photo", "cue": "prigionieri", "img": "File:Via appia.jpg", "credit": "La via Appia antica · foto Kleuske, CC BY-SA 3.0",
         "zoom": [1.0, 1.1], "from": [0.5, 0.6], "to": [0.5, 0.45], "dark": 0.2, "chip": {"text": "La via Appia, da Capua a Roma", "cue": "Appia,"}},
    ],
    closing={"cue": "Ora", "img": "File:Roma - Basilica di San Giovanni Bosco - 2023-10-01 01-43-14 001.JPG", "credit": "Foto Justinawind · CC BY-SA 4.0", "from": [0.5, 0.5]},
    sfx=[sfx("arena", "gladiatori", -19, -0.2, dur=5.0, fade_in=0.4, fade_out=1.8), sfx("drumroll", "sconfiggono", -15, -0.1),
         sfx("battle", "battaglia,", -19, -0.3, dur=3.6, fade_out=1.5)],
    credits_short="CAPTAIN RAJU (CC BY-SA 4.0); Denis Foyatier; mosaico Borghese; Lodovico Pogliaghi (pubblico dominio); Rama (CC BY-SA 3.0); Hermann Vogel (pubblico dominio); "
                  "Kleuske (CC BY-SA 3.0); Justinawind (CC BY-SA 4.0).",
)

# ---------------------------------------------------------------- VIII · Garbatella · Antonio Pigafetta
E["garbatella_2"] = dict(
    opening={"img": "File:Garbatella 1.JPG", "credit": "Foto Croberto68 · CC BY-SA 3.0", "from": [0.5, 0.5], "to": [0.45, 0.5]},
    scenes=[
        {"type": "photo", "cue": ["Antonio", 2], "img": "File:Antonio Pigafetta - panoramio.jpg", "credit": "Il monumento a Pigafetta, Vicenza · foto Aleksandr Pakhomov, CC BY 3.0",
         "zoom": [1.0, 1.1], "from": [0.42, 0.45], "to": [0.42, 0.4],
         "namecard": {"title": "Antonio Pigafetta", "sub": "navigatore e scrittore · nato verso il 1492", "cue": "nasce"}},
        {"type": "print", "cue": "Nel", "img": "File:Ferdinand Magellanus, PA04551.jpg", "credit": f"Ritratto inciso di Magellano · {PD}",
         "crop": [0.0, 0.0, 1.0, 0.85], "zoom": [1.0, 1.07], "namecard": {"title": "Ferdinando Magellano", "sub": "navigatore portoghese", "cue": "Ferdinando"}},
        {"type": "print", "cue": "annota", "img": "File:Antonio Pigafetta Magellanstraße.jpg", "credit": f"Lo stretto di Magellano, dal racconto di Pigafetta · {PD}",
         "maxw": 960, "zoom": [1.0, 1.07], "chip": {"text": "Dal suo racconto: lo stretto di Magellano", "cue": "giorno"}},
        {"type": "date", "cue": "Nelle", "big": "1521", "small": ["nelle Filippine", "muore Magellano"]},
        {"type": "photo", "cue": ["Nel", 2], "img": "File:Ortelius - Maris Pacifici 1589.jpg", "credit": f"Abraham Ortelius, Maris Pacifici, 1589 · {PD}",
         "zoom": [1.45, 1.7], "from": [0.62, 0.6], "to": [0.65, 0.64], "chip": {"text": "La Victoria, nella carta di Ortelius (1589)", "cue": "Victoria,"}},
        {"type": "photo", "cue": "giro", "img": "File:Ortelius - Maris Pacifici 1589.jpg", "credit": f"Abraham Ortelius, Maris Pacifici, 1589 · {PD}",
         "zoom": [1.0, 1.08], "from": [0.45, 0.5], "to": [0.55, 0.5], "dark": 0.55,
         "quote": {"lines": ["il primo", "giro del mondo"], "cue": "giro", "size": 120, "pitch": 128}},
        {"type": "date", "cue": "Alle", "big": "UN GIORNO", "small": ["perso dal calendario di bordo", "alle isole di Capo Verde"]},
        {"type": "photo", "cue": "anche", "img": "File:Antonio Pigafetta - panoramio.jpg", "credit": "Il monumento a Pigafetta, Vicenza · foto Aleksandr Pakhomov, CC BY 3.0",
         "zoom": [1.3, 1.4], "from": [0.42, 0.35], "to": [0.42, 0.32], "chip": {"text": "Il suo diario era esatto", "cue": "errori."}},
        {"type": "date", "cue": ["Il", 4], "big": "1797", "small": ["ritrovato il suo racconto", "creduto perduto"]},
    ],
    closing={"cue": "Ora", "img": "File:Garbatella piazza.jpg", "credit": "Foto Torvindus · CC BY-SA 3.0", "from": [0.5, 0.5]},
    sfx=[sfx("quill", "annota", -16, 0.0, dur=2.6, fade_out=0.6), sfx("ship", "nave,", -17, -0.3, dur=6.0, fade_in=0.5, fade_out=2.0)],
    credits_short="Croberto68 (CC BY-SA 3.0); Aleksandr Pakhomov (CC BY 3.0); ritratto inciso di Magellano; mappa dal racconto di Pigafetta; Abraham Ortelius, 1589 (pubblico dominio); "
                  "Torvindus (CC BY-SA 3.0).",
)

# ---------------------------------------------------------------- IX · Torrino · sant'Andrea Corsini
E["torrino_2"] = dict(
    opening={"img": "File:Quartiere Torrino, Roma Sud.jpg", "credit": "Foto Taliesin · CC BY-SA 3.0", "from": [0.45, 0.5], "to": [0.5, 0.5]},
    scenes=[
        {"type": "print", "cue": "Andrea", "img": "File:Guido Reni (1575-1642) - Sint Andreas Corsini (1639) - Bologna Pinacoteca Nazionale - 26-04-2010 11-08-32.jpg",
         "credit": f"Guido Reni, 1639 · {PD}", "crop": [0.0, 0.0, 1.0, 0.72], "zoom": [1.0, 1.07],
         "namecard": {"title": "Andrea Corsini", "sub": "santo · 1301–1374", "cue": "nasce"}},
        {"type": "photo", "cue": "Da", "img": "File:Cappella Corsini in Santa Maria del Carmine a Firenze.jpg", "credit": "Foto Neridibicci · CC BY-SA 4.0",
         "zoom": [1.0, 1.06], "from": [0.5, 0.25], "to": [0.5, 0.6], "chip": {"text": "Santa Maria del Carmine, Firenze", "cue": "carmelitano."}},
        {"type": "photo", "cue": "Studia", "img": "File:Avignon, Palais des Papes MET DP137988.jpg", "credit": "Édouard Baldus, 1859 circa · Metropolitan Museum, CC0",
         "zoom": [1.05, 1.15], "from": [0.45, 0.5], "to": [0.55, 0.5], "chip": {"text": "Avignone · il Palazzo dei papi", "cue": "Avignone,"}},
        {"type": "print", "cue": ["Nel", 2], "img": "File:Fiesole Cattedrale di San Romolo.jpg", "credit": f"La cattedrale di Fiesole, 1894 · {PD}",
         "zoom": [1.0, 1.07], "chip": {"text": "1349 · vescovo di Fiesole", "cue": "Fiesole:"}},
        {"type": "photo", "cue": "Secondo", "img": "File:S.m. del carmine, int., cappella corsini, g.b. foggini, apparizione di maria a s.andrea corsini.JPG",
         "credit": "G. B. Foggini, cappella Corsini · foto Sailko, CC BY 3.0", "zoom": [1.0, 1.1], "from": [0.5, 0.4], "to": [0.5, 0.5],
         "chip": {"text": "La Madonna appare ad Andrea", "cue": "Madonna."}},
        {"type": "date", "cue": "manda", "big": "BOLOGNA", "small": ["a mettere pace", "tra le fazioni in lotta"]},
        {"type": "photo", "cue": "Si", "img": "File:Luca giordano, sant'Andrea Corsini assunto in paradiso, 1682, 02.JPG", "credit": "Luca Giordano, 1682 · foto Sailko, CC BY 3.0",
         "zoom": [1.05, 1.15], "from": [0.45, 0.5], "to": [0.55, 0.45], "chip": {"text": "6 gennaio 1374", "cue": "dell'Epifania"}},
        {"type": "print", "cue": ["Nel", 3], "img": "File:Portrait of Pope Clement XII Corsini (Vatican Museums, Vatican City).jpg", "credit": f"Da Agostino Masucci · {PD}",
         "crop": [0.0, 0.0, 1.0, 0.8], "zoom": [1.0, 1.07], "namecard": {"title": "Clemente XII Corsini", "sub": "papa dal 1730 al 1740", "cue": "Clemente"}},
    ],
    closing={"cue": "Ora", "img": "File:Quartiere Torrino, Roma Sud.jpg", "credit": "Foto Taliesin · CC BY-SA 3.0", "from": [0.6, 0.5]},
    sfx=[sfx("bells_toll", "Natale", -17, -0.1)],
    credits_short="Taliesin (CC BY-SA 3.0); Guido Reni; Neridibicci (CC BY-SA 4.0); Édouard Baldus (CC0); cattedrale di Fiesole, 1894 (pubblico dominio); Sailko (CC BY 3.0); "
                  "da Agostino Masucci (pubblico dominio).",
)

# ---------------------------------------------------------------- X · Ostia · Giuliano della Rovere (Giulio II)
E["ostia_2"] = dict(
    opening={"img": "File:Pontile di Lido di Ostia, Lido di Ostia Pier, March 2020.jpeg", "credit": "Foto Base SUD · CC BY-SA 4.0", "from": [0.5, 0.5], "to": [0.45, 0.5]},
    scenes=[
        {"type": "photo", "cue": ["Giuliano", 2], "img": "File:Melozzo da Forlì 001.jpg", "credit": f"Melozzo da Forlì, 1477 · {PD}",
         "zoom": [1.2, 1.35], "from": [0.6, 0.58], "to": [0.55, 0.55],
         "namecard": {"title": "Giuliano della Rovere", "sub": "il futuro Giulio II · 1443–1513", "cue": "nasce"}},
        {"type": "photo", "cue": ["Nel", 2], "img": "File:Castello di Giulio II Ostia Antica.jpg", "credit": "Foto NateBergin · CC BY 4.0",
         "zoom": [1.0, 1.1], "from": [0.4, 0.5], "to": [0.55, 0.5], "chip": {"text": "1483 · il castello di Ostia", "cue": "castello"}},
        {"type": "photo", "cue": "Anni", "img": "File:Ostia antica, castello di giulio II, stemma 05 della rovere.JPG", "credit": "Foto Sailko · CC BY 3.0",
         "zoom": [1.0, 1.1], "from": [0.5, 0.4], "to": [0.5, 0.48], "chip": {"text": "La quercia dei Della Rovere, sul castello", "cue": "rifugio."}},
        {"type": "print", "cue": ["Nel", 3], "img": "File:Raffaello Sanzio - Ritratto di Papa Giulio II (National Gallery, London).jpg", "credit": f"Raffaello, 1511 · {PD}",
         "crop": [0.0, 0.0, 1.0, 0.8], "zoom": [1.0, 1.07], "namecard": {"title": "Giulio II", "sub": "papa dal 1503 al 1513", "cue": "Giulio"}},
        {"type": "photo", "cue": "Chiama", "img": "File:Sistine Chapel Ceiling by Michelangelo (48466104216).jpg", "credit": f"Foto Gary Todd · {PD}",
         "zoom": [1.05, 1.16], "from": [0.4, 0.5], "to": [0.6, 0.5], "chip": {"text": "La volta della Cappella Sistina, di Michelangelo", "cue": "Michelangelo"}},
        {"type": "date", "cue": "fonda", "big": "1506", "small": ["nascono i Musei Vaticani", "e la Guardia Svizzera"]},
        {"type": "photo", "cue": "invece,", "img": "File:Rocca di Ostia.jpg", "credit": "Foto Kaga tau · CC BY-SA 4.0",
         "zoom": [1.05, 1.15], "from": [0.45, 0.5], "to": [0.55, 0.5], "dark": 0.15},
        {"type": "date", "cue": ["nel", 4], "big": "1557", "small": ["la piena del Tevere", "porta il fiume lontano"]},
    ],
    closing={"cue": "Ora", "img": "File:Castello di Giulio II ad Ostia Antica ( Roma).jpg", "credit": "Foto Giuseppe Rampolla · CC BY-SA 4.0", "from": [0.5, 0.5]},
    sfx=[sfx("sea", "costa", -20, -0.2, dur=5.0, fade_in=0.8, fade_out=2.0), sfx("gate_reverb", "rifugio.", -8, 0.0),
         sfx("flood", "piena", -16, -0.2, dur=5.0, fade_in=0.4, fade_out=2.0)],
    credits_short="Base SUD (CC BY-SA 4.0); Melozzo da Forlì; NateBergin (CC BY 4.0); Sailko (CC BY 3.0); Raffaello; Gary Todd (pubblico dominio); "
                  "Kaga tau, Giuseppe Rampolla (CC BY-SA 4.0).",
)

# ---------------------------------------------------------------- XI · Marconi · Bartolomeo Cristofori
E["marconi_2"] = dict(
    opening={"img": "File:Ponte Marconi 1180544.JPG", "credit": "Foto Lalupa · CC BY-SA 3.0", "from": [0.5, 0.5], "to": [0.45, 0.5]},
    scenes=[
        {"type": "photo", "cue": ["Bartolomeo", 2], "img": "File:Bartolomeo cristofori, clavicembalo d'ebano, ante 1700.jpg",
         "credit": "Clavicembalo di Cristofori, prima del 1700 · foto Francesco Bini, CC BY-SA 4.0", "zoom": [1.05, 1.15], "from": [0.45, 0.5], "to": [0.55, 0.5],
         "namecard": {"title": "Bartolomeo Cristofori", "sub": "costruttore di strumenti · 1655–1732", "cue": "nasce"}},
        {"type": "print", "cue": "Verso", "img": "File:Antonio franchi, ritratto del gran principe ferdinando, 1690-95 ca..JPG", "credit": "Antonio Franchi, 1690 circa · foto Sailko, CC BY-SA 3.0",
         "crop": [0.0, 0.0, 1.0, 0.82], "zoom": [1.0, 1.07], "namecard": {"title": "Ferdinando de' Medici", "sub": "gran principe di Toscana", "cue": "Ferdinando"}},
        {"type": "photo", "cue": "chiede", "img": "File:Bartolomeo cristofori, clavicembalo d'ebano, ante 1700.jpg",
         "credit": "Clavicembalo di Cristofori, prima del 1700 · foto Francesco Bini, CC BY-SA 4.0", "zoom": [1.3, 1.4], "from": [0.5, 0.55], "to": [0.45, 0.55], "dark": 0.55,
         "quote": {"lines": ["non pizzicare", "ma percuotere"], "cue": "pizzichi", "size": 112, "pitch": 124}},
        {"type": "photo", "cue": ["Cristofori", 3], "img": "File:Piano action model Kraków.jpg", "credit": "Un modello di meccanica a martelletti · foto Yurii Bulka, CC0",
         "zoom": [1.05, 1.16], "from": [0.45, 0.5], "to": [0.55, 0.48], "chip": {"text": "La meccanica a martelletti", "cue": "martelletti:"}},
        {"type": "photo", "cue": "fortepiano,", "img": "File:Grand Piano MET DP300906.jpg", "credit": "Fortepiano di Cristofori, 1720 · Metropolitan Museum, CC0",
         "zoom": [1.0, 1.1], "from": [0.45, 0.5], "to": [0.55, 0.5], "chip": {"text": "Il fortepiano del 1720, a New York", "cue": "l'antenato"}},
        {"type": "print", "cue": ["Nel", 2], "img": "File:Bartolomeo Cristofori.jpg", "credit": f"L'unico ritratto di Cristofori, 1726 · {PD}",
         "maxw": 660, "maxh": 860, "zoom": [1.0, 1.06], "chip": {"text": "In mano, il disegno della meccanica", "cue": "disegno"}},
        {"type": "date", "cue": "Dei", "big": "3", "small": ["fortepiani di Cristofori", "arrivati fino a noi"]},
        {"type": "photo", "cue": ["uno,", 2], "img": "File:Piano forte Cristofori 1722.JPG", "credit": "Il fortepiano del 1722 · foto LPLT, CC BY-SA 3.0",
         "zoom": [1.0, 1.1], "from": [0.45, 0.5], "to": [0.55, 0.5], "chip": {"text": "Il fortepiano del 1722, a Roma", "cue": "1722,"}},
        {"type": "photo", "cue": "Museo", "img": "File:Museo degli strumenti musicali a Roma.jpg", "credit": "Foto Carlo Dani · CC BY-SA 4.0",
         "zoom": [1.0, 1.08], "from": [0.5, 0.5], "to": [0.5, 0.45], "chip": {"text": "Museo nazionale degli strumenti musicali", "cue": "strumenti"}},
    ],
    closing={"cue": "Ora", "img": "File:Ponte G. Marconi visto di tre quarti.jpg", "credit": "Foto Aquila12 · CC BY-SA 4.0", "from": [0.5, 0.5]},
    sfx=[sfx("harpsichord", "clavicembali.", -17, 0.0, dur=3.5, fade_out=1.2), sfx("harpsichord", "percuota.", -15, 0.0, dur=3.8, fade_out=1.4)],
    credits_short="Lalupa (CC BY-SA 3.0); Francesco Bini (CC BY-SA 4.0); Sailko (CC BY-SA 3.0); Yurii Bulka, Metropolitan Museum (CC0); ritratto del 1726 (pubblico dominio); "
                  "LPLT (CC BY-SA 3.0); Carlo Dani, Aquila12 (CC BY-SA 4.0).",
)

# ---------------------------------------------------------------- XII · Monteverde · Edward Jenner
E["monteverde_2"] = dict(
    opening={"img": "File:Q12 - c ne Gianicolense a Ponte Bianco P1000404.JPG", "credit": "Foto Lalupa · CC BY-SA 3.0", "from": [0.5, 0.5], "to": [0.45, 0.5]},
    scenes=[
        {"type": "print", "cue": "Edward", "img": "File:Edward Jenner (par Fontaine).jpg", "credit": f"Jean Mathias Fontaine · {PD}",
         "crop": [0.0, 0.0, 1.0, 0.75], "zoom": [1.0, 1.07], "namecard": {"title": "Edward Jenner", "sub": "medico · 1749–1823", "cue": "medico"}},
        {"type": "print", "cue": "curioso", "img": "File:Edward Jenner. Pastel by John Raphael Smith. Wellcome L0026138.jpg",
         "credit": "John Raphael Smith · Wellcome Collection, CC BY 4.0", "zoom": [1.0, 1.07], "chip": {"text": "1789 · entra nella Royal Society", "cue": "Royal"}},
        {"type": "date", "cue": "vero", "big": "1 SU 6", "small": ["i malati di vaiolo", "che morivano in Europa"]},
        {"type": "photo", "cue": ["Jenner", 3], "img": "File:A physician inspects the growth of cowpox on a milking maid's hand. Wellcome V0011690.jpg",
         "credit": "Wellcome Collection · CC BY 4.0", "zoom": [1.0, 1.1], "from": [0.45, 0.5], "to": [0.55, 0.5],
         "chip": {"text": "Il vaiolo bovino, sulla mano di chi munge", "cue": "bovino,"}},
        {"type": "photo", "cue": ["Nel", 2], "img": "File:The hand of Sarah Nelmes infected with the cowpox. Wellcome L0043483.jpg", "credit": "Wellcome Collection · CC BY 4.0",
         "zoom": [1.05, 1.15], "from": [0.45, 0.5], "to": [0.55, 0.5], "chip": {"text": "La mano di Sarah Nelmes, 1796", "cue": "mano"}},
        {"type": "photo", "cue": "James", "img": "File:Jenner phipps 01 (cropped).jpg", "credit": f"Ernest Board, 1910 circa · {PD}",
         "zoom": [1.05, 1.15], "from": [0.4, 0.5], "to": [0.55, 0.5], "chip": {"text": "James Phipps, 9 anni", "cue": "giardiniere."}},
        {"type": "print", "cue": "Nasce", "img": "File:Jenner cartoon from 1802.jpg", "credit": f"James Gillray, 1802 · {PD}", "zoom": [1.0, 1.07],
         "chip": {"text": "1802 · la satira di Gillray sui vaccinati", "cue": "crollano,"}},
        {"type": "print", "cue": "Napoleone", "img": "File:Vaccinations-Attest Schutzblattern 1828.jpg", "credit": f"Certificato di vaccinazione, 1828 · {PD}",
         "zoom": [1.0, 1.07], "chip": {"text": "Un certificato di vaccinazione del 1828", "cue": "obbligatoria"}},
    ],
    closing={"cue": "Ora", "img": "File:Q12 Gianicolense - Madonnella del Divino Amore (Pz Donna Olimpia) 1.JPG", "credit": f"Foto Croberto68 · {PD}", "from": [0.5, 0.5]},
    sfx=[sfx("cows", "munge", -18, -0.1, dur=4.0, fade_out=1.5)],
    credits_short="Lalupa (CC BY-SA 3.0); Jean Mathias Fontaine (pubblico dominio); Wellcome Collection (CC BY 4.0); Ernest Board; James Gillray; certificato del 1828; "
                  "Croberto68 (pubblico dominio).",
)

# ---------------------------------------------------------------- XIII · Aurelio · Maria Malibran
E["aurelio_2"] = dict(
    opening={"img": "File:Malibran Maria-Cantante-XIII Municipio-Rm-Lazio-Capasso.jpg", "credit": "Foto Livia Capasso · CC BY-SA 4.0", "from": [0.5, 0.5], "to": [0.5, 0.48]},
    scenes=[
        {"type": "print", "cue": ["Maria", 2], "img": "File:Portrait de Maria Malibran (Scheffer).jpg", "credit": f"Ary Scheffer · {PD}",
         "crop": [0.0, 0.0, 1.0, 0.8], "zoom": [1.0, 1.07], "namecard": {"title": "Maria Malibran", "sub": "cantante lirica · 1808–1836", "cue": "nasce"}},
        {"type": "print", "cue": "Ha", "img": "File:La Malibran en Desdémone - François Bouchot.JPG", "credit": f"François Bouchot, 1831 · {PD}",
         "zoom": [1.0, 1.07], "chip": {"text": "Più di tre ottave", "cue": "ottave,"}},
        {"type": "date", "cue": "In", "big": "NEW YORK", "small": ["sposa il banchiere", "Eugène Malibran"]},
        {"type": "photo", "cue": "Venezia", "img": "File:Teatro La Fenice (Venice) - Facade.jpg", "credit": "Foto Didier Descouens · CC BY-SA 4.0",
         "zoom": [1.0, 1.1], "from": [0.5, 0.5], "to": [0.5, 0.45], "chip": {"text": "Venezia · il Teatro La Fenice", "cue": "Fenice"}},
        {"type": "print", "cue": ["Nel", 2], "img": "File:Maria Malibran - buste - Guillaume Geefs - btv1b525259700 (1 of 5).jpg", "credit": f"Guillaume Geefs, busto di Maria Malibran (BnF) · {PD}",
         "zoom": [1.0, 1.07], "chip": {"text": "1836 · muore a 28 anni", "cue": "ventotto"}},
    ],
    closing={"cue": "Ora", "img": "File:Villa Carpegna - la villa P1000740.JPG", "credit": "Foto Lalupa · CC BY-SA 3.0", "from": [0.5, 0.5]},
    sfx=[sfx("applause", ["tenore", 2], -18, 0.1, dur=4.0, fade_out=1.5), sfx("horse", "cavallo,", -15, -0.3, dur=4.5, fade_out=1.2)],
    credits_short="Livia Capasso (CC BY-SA 4.0); Ary Scheffer; François Bouchot (pubblico dominio); Didier Descouens (CC BY-SA 4.0); Guillaume Geefs (pubblico dominio); Lalupa (CC BY-SA 3.0).",
)

# ---------------------------------------------------------------- XIV · Primavalle · Giuseppe Mezzofanti
E["primavalle_2"] = dict(
    opening={"img": "File:Quartiere XXVII Primavalle, Roma, Italy - panoramio - Laci30 (12).jpg", "credit": "Foto Laci30 · CC BY 3.0", "from": [0.5, 0.5], "to": [0.45, 0.5]},
    scenes=[
        {"type": "print", "cue": ["Giuseppe", 2], "img": "File:Bust of Cardinal Mezzofanti in the University Library of Bologna.jpg",
         "credit": f"Busto di Mezzofanti, Biblioteca universitaria di Bologna · {PD}", "maxw": 620, "maxh": 860, "crop": [0.0, 0.0, 1.0, 0.78], "zoom": [1.0, 1.06],
         "namecard": {"title": "Giuseppe Mezzofanti", "sub": "cardinale e poliglotta · 1774–1849", "cue": "nasce"}},
        {"type": "photo", "cue": "Fin", "img": "File:Archiginnasio di Bologna e cortile1.jpg", "credit": "L'Archiginnasio, Bologna · foto Ugeorge, CC BY-SA 4.0",
         "zoom": [1.0, 1.1], "from": [0.45, 0.5], "to": [0.55, 0.5], "chip": {"text": "Bologna", "cue": "scuola"}},
        {"type": "photo", "cue": "parlando", "img": "File:Complutensian Polyglot Bible, open face.jpg", "credit": f"La Bibbia poliglotta complutense, 1514–17 · {PD}",
         "zoom": [1.0, 1.08], "from": [0.45, 0.5], "to": [0.55, 0.5], "chip": {"text": "Svedese, tedesco, spagnolo…", "cue": "svedese,"}},
        {"type": "photo", "cue": "Diventa", "img": "File:Complutensian Polyglot Bible, open face.jpg", "credit": f"La Bibbia poliglotta complutense, 1514–17 · {PD}",
         "zoom": [1.45, 1.55], "from": [0.35, 0.4], "to": [0.42, 0.45], "chip": {"text": "Ebraico, greco e latino, fianco a fianco", "cue": "ebraico,"}},
        {"type": "date", "cue": ["Il", 2], "big": "4 MESI", "small": ["per imparare", "il cinese"]},
        {"type": "photo", "cue": "Lord", "img": "File:George Gordon Byron, 6th Baron Byron by Richard Westall (2).jpg", "credit": f"Richard Westall, 1813 · {PD}",
         "zoom": [1.1, 1.2], "from": [0.5, 0.32], "to": [0.5, 0.3], "dark": 0.45,
         "quote": {"lines": ["«un mostro", "delle lingue»"], "cue": "mostro", "size": 118, "pitch": 126}},
        {"type": "date", "cue": "perfezione", "big": "38 + 40", "small": ["lingue: 38 quasi perfette", "e 40 un po' meno"]},
        {"type": "photo", "cue": ["Nel", 2], "img": "File:Roma. Biblioteca Vaticana - Anderson. LCCN91783868.jpg",
         "credit": f"La Biblioteca Vaticana, foto Anderson, 1855 circa · {PD}", "zoom": [1.0, 1.1], "from": [0.45, 0.5], "to": [0.55, 0.5],
         "chip": {"text": "1833 · custode della Biblioteca Vaticana; 1838 · cardinale", "cue": "Biblioteca"}},
    ],
    closing={"cue": "Ora", "img": "File:Roma, chiesa di Santa Maria della Salute - Esterno.jpg", "credit": "Foto Pufui PcPifpef · CC BY-SA 4.0", "from": [0.5, 0.5]},
    sfx=[sfx("babel", "parlando", -17, -0.2, dur=5.0, fade_in=0.5, fade_out=1.8)],
    credits_short="Laci30 (CC BY 3.0); busto di Mezzofanti (pubblico dominio); Ugeorge (CC BY-SA 4.0); Bibbia poliglotta complutense; Richard Westall; "
                  "foto Anderson della Biblioteca Vaticana (pubblico dominio); Pufui PcPifpef (CC BY-SA 4.0).",
)

# ---------------------------------------------------------------- XV · Cassia · Gaio Flaminio (via Flaminia)
E["cassia_2"] = dict(
    opening={"img": "File:RomaViaFlaminiaArcoMalborghetto4.jpg", "credit": f"L'arco di Malborghetto sulla Flaminia · foto MM, {PD}", "from": [0.5, 0.5], "to": [0.45, 0.5]},
    scenes=[
        {"type": "photo", "cue": ["Flaminia", 2], "img": "File:Via Flaminia, Italy (44136840285).jpg", "credit": "L'antica via Flaminia · foto Carole Raddato, CC BY-SA 2.0",
         "zoom": [1.0, 1.1], "from": [0.5, 0.55], "to": [0.5, 0.45], "dark": 0.1,
         "namecard": {"title": "Gaio Flaminio", "sub": "console romano · morto nel 217 a.C.", "cue": "Gaio"}},
        {"type": "photo", "cue": "Nel", "img": "File:Ponte Milvio HD.jpg", "credit": "Ponte Milvio · foto Livioandronico2013, CC BY-SA 4.0",
         "zoom": [1.05, 1.15], "from": [0.4, 0.5], "to": [0.55, 0.5], "chip": {"text": "220 a.C. · da Roma a Rimini", "cue": "Rimini."}},
        {"type": "date", "cue": "costruisce", "big": "CIRCO", "small": ["Flaminio,", "il primo circo stabile di Roma"]},
        {"type": "print", "cue": ["Nel", 2], "img": "File:Hannibal Barca bust from Capua photo.jpg", "credit": f"Busto detto di Annibale, da Capua · foto Fratelli Alinari, {PD}",
         "zoom": [1.0, 1.07], "namecard": {"title": "Annibale", "sub": "generale cartaginese", "cue": "Annibale"}},
        {"type": "date", "cue": ["Per", 2], "big": "217 a.C.", "small": ["il console parte di nascosto", "verso il suo esercito"]},
        {"type": "photo", "cue": ["Ma", 2], "img": "File:Lago Trasimeno visto da Tuoro sul Trasimeno.jpg", "credit": "Il lago Trasimeno da Tuoro · foto PROPOLI87, CC BY-SA 4.0",
         "zoom": [1.0, 1.1], "from": [0.4, 0.5], "to": [0.55, 0.5], "dark": 0.3, "chip": {"text": "Il lago Trasimeno", "cue": "nebbia,"}},
        {"type": "print", "cue": "cadono", "img": "File:Battaglia del lago Trasimeno (Galleria delle carte geografiche).jpg",
         "credit": f"La battaglia del Trasimeno, Galleria delle carte geografiche, 1580 circa · {PD}", "maxw": 960, "zoom": [1.0, 1.07]},
    ],
    closing={"cue": "Ora", "img": "File:Ponte Milvio Roma DSC00400.JPG", "credit": "Foto Gianni o O · CC BY-SA 4.0", "from": [0.5, 0.5]},
    sfx=[sfx("battle", "imboscata,", -17, -0.3, dur=5.0, fade_out=2.0)],
    credits_short="MM (pubblico dominio); Carole Raddato (CC BY-SA 2.0); Livioandronico2013 (CC BY-SA 4.0); Fratelli Alinari; Galleria delle carte geografiche (pubblico dominio); "
                  "PROPOLI87, Gianni o O (CC BY-SA 4.0).",
)


def make(EP):
    out = {}
    for slug, (first, kind, name, music) in BASE.items():
        e1 = EP[first]
        out[slug] = {"account": e1["account"], "color": e1["color"], "mun": e1["mun"], "music": music, "music_auto": AUTO,
                     "street": {"kind": kind, "name": name}, "hook": "Ci passi ogni giorno.", "narration": T2[slug],
                     "scenes": [], "sfx": [], "credits_short": ""}
        out[slug].update(E.get(slug, {}))
    return out
