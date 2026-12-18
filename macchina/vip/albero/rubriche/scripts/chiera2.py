"""CHI ERA? v2 — narrated, image-led version of the street-name rubric.

Steps:
  python3 chiera2.py plan <slug>      writes material/chiera2_<slug>.json (prototype plan: narration, images, timings)
  python3 chiera2.py preview <slug> t1 t2 ...   saves full-size frames to work/chiera2/preview/
  python3 chiera2.py render <slug>    writes out/chi-era-v2-<slug>.mp4

The render step only reads the plan JSON plus the files it points to (voice, word timings, images, recording).
In production the plan would be written by Claude from the cited sources; here it is written by hand from
the same cached Wikipedia/Wikidata texts used for v1 (see "sources" in the plan).
"""
import json
import math
import os
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chiera_render as cr  # noqa: E402  (plaque)
import davicino_style as ds  # noqa: E402
import reelkit as rk  # noqa: E402
from reelkit import CREAM, INK, OW, OH, FPS, font, ease_out, ease_io, smooth, clamp01  # noqa: E402

ROOT = rk.ROOT
W2 = f"{ROOT}/work/chiera2"
DL = f"{W2}/dl"
IMG = f"{ROOT}/dl/img"
GOLD = (242, 193, 78)
MUSIC = f"{ROOT}/dl/music/lettura_3.mp3"
VO = 0.2          # voice starts here
XF = 0.45         # crossfade between segments
END_HOLD = 3.1    # end card length

# ------------------------------------------------------------------ plans --
PLANS = {
    "ostia": {
        "account_material": "chiera_ostia.json",
        "voice": f"{W2}/voce/anco_b.mp3",
        "words": f"{W2}/voce/anco_b_words.json",
        "voice_meta": {"generation_id": "hfHSb3aXfyRsuRVORpxA", "model": "eleven_v4",
                       "voice": "Luca - Warm Italian Narrator (1s5ETcPtsJ9W2cUUQrDb)", "credits": 598,
                       "price_usd": 0.109, "characters": 598},
        "narration": ("[warmly] Piazza Anco Marzio. Ci passi ogni giorno, ma chi era?\n"
                      "Secondo la tradizione, Anco Marzio fu il quarto re di Roma, dal 641 al 616 avanti Cristo.\n"
                      "Era nipote di Numa Pompilio, il re amante della pace. Ma lui fece la guerra ai Latini, fino a "
                      "conquistare Ficana, vicino all'odierna Acilia.\n"
                      "A Roma diede il primo ponte di legno sul Tevere, il Ponte Sublicio, e la via Ostiense, con le "
                      "saline.\n"
                      "E alla foce del Tevere fondò Ostia, la prima colonia romana: come se già sapesse che lì "
                      "sarebbero arrivate le ricchezze di tutto il mondo.\n"
                      "Ora lo sai: questa piazza porta il nome del re che fondò Ostia."),
        "plaque": ["PIAZZA", "ANCO MARZIO", "MUNICIPIO X"],
        "hook_small": "Ci passi ogni giorno.",
        "hook_big": "Ma chi era?",
        "closing_place": "piazza",
        "segments": [
            {"at": None, "kind": "photo", "img": f"{IMG}/ancomarzio7.jpg", "cam": [[0.5, 0.55, 1.02], [0.47, 0.52, 1.12]],
             "credit": "Foto Panek · CC BY-SA 4.0", "hook": True},
            {"at": ["Secondo", 1], "kind": "framed", "img": f"{DL}/anco_1606.jpg", "crop": [0.21, 0.095, 0.91, 0.67],
             "credit": "T. Galle, Illustrium imagines, 1606 · pubblico dominio"},
            {"at": ["Era", 2], "kind": "medal", "img": f"{DL}/anco_coin_numa.jpg", "circle": [0.247, 0.5, 0.236],
             "credit": "Foto Johny SYSEL · CC BY 4.0"},
            {"at": ["Ma", 2], "kind": "map", "credit": "Mappa schematica"},
            {"at": ["la", 4], "kind": "framed", "img": f"{DL}/anco_inscription.jpg", "crop": [0, 0, 1, 1],
             "credit": "Foto JLee916 · CC BY-SA 4.0", "dark": True},
            {"at": ["che", 1], "kind": "photo", "img": f"{DL}/corporazioni.jpg", "cam": [[0.42, 0.5, 1.0], [0.5, 0.5, 1.10]],
             "credit": "Foto Francesca C. · CC BY-SA 4.0"},
            {"at": ["Ora", 1], "kind": "photo", "img": f"{IMG}/ancomarzio7.jpg", "cam": [[0.62, 0.5, 1.15], [0.55, 0.5, 1.02]],
             "credit": "Foto Panek · CC BY-SA 4.0", "small_plaque": True},
        ],
        "namecard": {"at": ["Anco", 2], "until": ["Era", 2], "title": "ANCO MARZIO", "sub": "IV re di Roma · 641–616 a.C."},
        "chips": [
            {"at": ["Era", 2], "until": ["Ma", 2], "text": "Numa Pompilio e Anco Marzio su un denario romano"},
            {"at": ["la", 4], "until": ["che", 1], "text": "Ostia antica · iscrizione in onore di Anco Marzio, II sec. d.C."},
            {"at": ["che", 1], "until": ["Ora", 1], "text": "Ostia antica · Piazzale delle Corporazioni"},
        ],
        "map_events": {"river": ["Ma", 2], "ficana": ["Ficana", 1], "ponte": ["primo", 1], "ostiense": ["via", 1],
                       "ostia": ["fondò", 1]},
        "end_sources": "Fonti: Wikipedia, Wikidata, Wikimedia Commons",
        "end_credits": ["Immagini: Panek, JLee916, Francesca C. (CC BY-SA 4.0); Johny SYSEL (CC BY 4.0);",
                        "T. Galle 1606 (pubblico dominio). Mappa schematica."],
        "sources": [
            {"url": "https://it.wikipedia.org/wiki/Anco_Marzio",
             "what": "quarto re di Roma (tradizione), regno 641-616 a.C., nipote di Numa Pompilio «amante della pace», "
                     "guerra ai Latini e conquista di Ficana «nei pressi di Acilia», primo ponte di legno sul Tevere "
                     "(Pons Sublicius), via Ostiense con le saline, fondazione di Ostia prima colonia romana alla foce "
                     "del Tevere, il presentimento delle ricchezze del mondo"},
            {"url": "https://www.wikidata.org/wiki/Q206741", "what": "identità, descrizione"},
            {"url": "https://www.openstreetmap.org/", "what": "nome e posizione della piazza"},
        ],
        "images": [
            {"file": "ancomarzio7.jpg", "page": "https://commons.wikimedia.org/wiki/File:Villa_papagni_piazza_anco_marzio.jpg",
             "author": "Panek", "license": "CC BY-SA 4.0", "what": "Villa Papagni, piazza Anco Marzio (Lido di Ostia)"},
            {"file": "anco_1606.jpg", "page": "https://commons.wikimedia.org/wiki/File:Illustrivm_Imagines_(1606)_-_039.jpg",
             "author": "Theodoor Galle, Illustrium imagines (1606)", "license": "Pubblico dominio",
             "what": "ritratto inciso «Ancus Marcius rex»"},
            {"file": "anco_coin_numa.jpg", "page": "https://commons.wikimedia.org/wiki/File:C._Marcius_Censorinus_Cr346-1b.jpg",
             "author": "Johny SYSEL", "license": "CC BY 4.0",
             "what": "denario di C. Marcio Censorino: teste di Numa Pompilio e Anco Marzio"},
            {"file": "anco_inscription.jpg", "page": "https://commons.wikimedia.org/wiki/File:Ostia,_honorary_inscription_for_Ancus_Marcius.jpg",
             "author": "JLee916", "license": "CC BY-SA 4.0", "what": "Ostia, iscrizione onoraria per Anco Marzio, II sec. d.C."},
            {"file": "corporazioni.jpg",
             "page": "https://commons.wikimedia.org/wiki/File:Lo_spazio_commerciale_dei_Navicularii_di_Turris_Libisonis_(attuale_Porto_Torers,_Sardegna)_nel_foro_di_Ostia_Antica;_mosaico_pavimentale.jpg",
             "author": "Francesca C.", "license": "CC BY-SA 4.0",
             "what": "Ostia antica, Piazzale delle Corporazioni: mosaico dei navicularii di Turris Libisonis"},
        ],
    },
    "primavalle": {
        "account_material": "chiera_primavalle.json",
        "voice": f"{W2}/voce/bat_b.mp3",
        "words": f"{W2}/voce/bat_b_words.json",
        "voice_meta": {"generation_id": "SqR5E794WIvdHWiYTsky", "model": "eleven_v4",
                       "voice": "Luca - Warm Italian Narrator (1s5ETcPtsJ9W2cUUQrDb)", "credits": 592,
                       "price_usd": 0.108, "characters": 592},
        "narration": ("[warmly] Battistini: per molti è solo il capolinea della metro A. Ma chi era?\n"
                      "Mattia Battistini nasce a Roma nel 1856. Si iscrive a medicina, ma lascia gli studi per il "
                      "canto, e a ventidue anni debutta al Teatro Argentina.\n"
                      "Canta nei grandi teatri, da Buenos Aires a Londra. Dal 1892, per ventitré stagioni di fila, è "
                      "la stella dell'opera in Russia, il cantante preferito dello zar: lo chiamano «il re dei baritoni "
                      "e il baritono dei re».\n"
                      "Massenet adatta per lui la parte di Werther, nata per tenore.\n"
                      "Ascolta la sua voce: è il 1906.\n"
                      "Ora lo sai: la metro A finisce sulla via del re dei baritoni."),
        "plaque": ["VIA", "MATTIA BATTISTINI", "MUNICIPIO XIV"],
        "hook_small": "Per molti è solo il capolinea della metro A.",
        "hook_layout": {"small": 338, "big": 424, "plaque": 858},
        "hook_big": "Ma chi era?",
        "segments": [
            {"at": None, "kind": "photo", "img": f"{DL}/metro_2022b.jpg", "cam": [[0.37, 0.10, 1.45], [0.39, 0.10, 1.55]],
             "credit": "Foto CAPTAIN RAJU · CC BY-SA 4.0", "hook": True},
            {"at": ["Mattia", 1], "kind": "photo", "img": f"{DL}/bat_1895.jpg", "cam": [[0.5, 0.40, 1.30], [0.5, 0.36, 1.45]],
             "credit": "Foto 1895 · pubblico dominio (Polona)", "sepia": True},
            {"at": ["Si", 1], "kind": "photo", "img": f"{DL}/bat_1900.jpg", "cam": [[0.5, 0.30, 1.35], [0.5, 0.50, 1.15]],
             "credit": "Foto 1900 ca. · pubblico dominio (Polona)", "sepia": True},
            {"at": ["Canta", 1], "kind": "framed", "img": f"{DL}/bat_diario1888.png", "crop": [0, 0, 1, 1],
             "credit": "Diario Illustrado, Lisbona 1888 · pubblico dominio"},
            {"at": ["Dal", 1], "kind": "framed", "img": f"{DL}/bat_onegin1902.jpg", "crop": [0, 0, 1, 1],
             "credit": "In «Eugenio Onegin», 1902 · pubblico dominio", "sepia": True},
            {"at": ["lo", 1], "kind": "photo", "img": f"{DL}/bat_tell.png", "cam": [[0.5, 0.35, 1.05], [0.5, 0.30, 1.16]],
             "credit": "Come Guglielmo Tell, 1912 ca. · pubblico dominio", "sepia": True},
            {"at": ["Massenet", 1], "kind": "photo", "img": f"{DL}/bat_fischer1910.jpg",
             "cam": [[0.42, 0.58, 1.55], [0.42, 0.52, 1.75]],
             "credit": "Foto Karl Fischer, 1910 ca. · pubblico dominio", "sepia": True},
            {"at": ["Ascolta", 1], "kind": "record", "img": f"{DL}/bat_1895.jpg", "crop": [0.12, 0.10, 0.88, 0.70],
             "credit": "Registrazione Victor 92046, 1906 · pubblico dominio", "sepia": True},
            {"at": ["Ora", 1], "kind": "photo", "img": f"{DL}/metro_capolinea.jpg", "cam": [[0.55, 0.45, 1.18], [0.5, 0.45, 1.05]],
             "credit": "Foto Blackcat · CC BY-SA 4.0", "small_plaque": True},
        ],
        "namecard": {"at": ["Mattia", 1], "until": ["Si", 1], "title": "MATTIA BATTISTINI",
                     "sub": "baritono · Roma 1856 – Contigliano 1928"},
        "chips": [
            {"at": ["debutta", 1], "until": ["Canta", 1], "text": "1878 · debutto al Teatro Argentina, Roma"},
            {"at": ["Canta", 1], "until": ["Dal", 1], "text": "Buenos Aires · Madrid · Londra · Vienna · Parigi"},
            {"at": ["Dal", 1], "until": ["lo", 1], "text": "Russia · 23 stagioni di fila, 1892–1916"},
            {"at": ["Massenet", 1], "until": ["Ascolta", 1], "text": "Werther · San Pietroburgo, 1902"},
        ],
        "quote": {"at": ["lo", 1], "until": ["Massenet", 1], "text": "«Re dei baritoni\ne baritono dei re»"},
        "recording": {"after": ["1906", 1], "src": f"{DL}/ernani1906.mp3", "t0": 11.3, "dur": 5.2, "pad": 0.3,
                      "title": "LA SUA VOCE", "sub": "1906 · Verdi, Ernani: «O sommo Carlo»",
                      "page": "https://commons.wikimedia.org/wiki/File:Mattia_Battistini,_Emilia_Corsi,_Luigi_Colazza,_Aristodemo_Sillich,_Giuseppi_Verdi,_O_sommo_Carlo_(Ernani).ogg",
                      "rights": "Victor 92046, registrata a novembre 1906; su Wikimedia Commons con {{PD-old}} "
                                "(fonte Internet Archive, trasferimento digitale di Tim Ecker); interpreti e compositore "
                                "morti fra il 1901 e il 1928"},
        "end_sources": "Fonti: Wikipedia, Wikidata, Wikimedia Commons",
        "end_credits": ["Immagini: CAPTAIN RAJU, Blackcat (CC BY-SA 4.0); foto storiche e registrazione",
                        "del 1906 (pubblico dominio)."],
        "sources": [
            {"url": "https://it.wikipedia.org/wiki/Mattia_Battistini",
             "what": "baritono, nato a Roma nel 1856, iscritto a medicina e poi dedicato al canto, debutto al Teatro "
                     "Argentina l'11 dicembre 1878, teatri da Buenos Aires a Londra, dal 1892 23 stagioni consecutive "
                     "in Russia (fino al 1916), favorito dello zar, «Re dei baritoni e baritono dei re», Werther adattato "
                     "per lui da Massenet (San Pietroburgo 1902), morto a Contigliano nel 1928"},
            {"url": "https://www.wikidata.org/wiki/Q963005", "what": "date e luoghi (solo gli anni nel video)"},
            {"url": "https://it.wikipedia.org/wiki/Battistini_(metropolitana_di_Roma)",
             "what": "capolinea nord-occidentale della linea A, all'incrocio con via Mattia Battistini, Primavalle"},
        ],
        "images": [
            {"file": "metro_2022b.jpg", "page": "https://commons.wikimedia.org/wiki/File:Battistini_Metro_A_Station_in_2022.02.jpg",
             "author": "CAPTAIN RAJU", "license": "CC BY-SA 4.0", "what": "stazione Battistini, metro A"},
            {"file": "bat_1895.jpg", "page": "https://commons.wikimedia.org/wiki/File:Battistini_Mattia_1895_(5661229).jpg",
             "author": "autore sconosciuto (Polona Digital Library)", "license": "Pubblico dominio", "what": "ritratto, 1895"},
            {"file": "bat_1900.jpg", "page": "https://commons.wikimedia.org/wiki/File:Battistini_Mattia_ca_1900_(88462839).jpg",
             "author": "autore sconosciuto (Polona Digital Library)", "license": "Pubblico dominio", "what": "in costume, 1900 ca."},
            {"file": "bat_diario1888.png", "page": "https://commons.wikimedia.org/wiki/File:O_Barytono_Battistini_-_Diario_Illustrado_(14Nov1888).png",
             "author": "Francisco Pastor Muntó (Diario Illustrado, 14 nov. 1888)", "license": "Pubblico dominio",
             "what": "ritratto inciso"},
            {"file": "bat_onegin1902.jpg", "page": "https://commons.wikimedia.org/wiki/File:Mattia_Battistini_onegin_1902.jpg",
             "author": "autore sconosciuto", "license": "Pubblico dominio", "what": "in «Eugenio Onegin», 1902"},
            {"file": "bat_tell.png", "page": "https://commons.wikimedia.org/wiki/File:Rossini_-_Guillaume_Tell_-_Mattia_Battistini_as_Tell.png",
             "author": "autore sconosciuto", "license": "Pubblico dominio", "what": "come Guglielmo Tell, 1912 ca."},
            {"file": "bat_fischer1910.jpg", "page": "https://commons.wikimedia.org/wiki/File:Karl_Fischer_Mattia_Battistini_c1910.jpg",
             "author": "Karl Fischer", "license": "Pubblico dominio", "what": "ritratto con dedica, 1910 ca."},
            {"file": "metro_capolinea.jpg", "page": "https://commons.wikimedia.org/wiki/File:Roma_metro_A_capolinea_Battistini.jpg",
             "author": "Blackcat", "license": "CC BY-SA 4.0", "what": "capolinea Battistini, metro A"},
        ],
    },
}


# ------------------------------------------------------------------ words --
def clean(s):
    return s.strip(".,:;!?«»\"'").lower()


def load_words(path):
    return [w for w in json.load(open(path))["words"] if w.get("type") == "word" and not w["text"].startswith("[")]


def word_index(words, anchor):
    text, nth = anchor
    k = 0
    for i, w in enumerate(words):
        if clean(w["text"]) == clean(text):
            k += 1
            if k == nth:
                return i
    raise KeyError(anchor)


class Timeline:
    """Word times on the video clock: voice offset, plus the recording gap after a given word."""

    def __init__(self, words, gap_after=None, gap=0.0):
        self.words = words
        self.cut = word_index(words, gap_after) if gap_after else None
        self.gap = gap

    def shift(self, i):
        return self.gap if (self.cut is not None and i > self.cut) else 0.0

    def start(self, i):
        return VO + self.words[i]["start"] + self.shift(i)

    def end(self, i):
        return VO + self.words[i]["end"] + self.shift(i)

    def at(self, anchor, lead=0.12):
        return self.start(word_index(self.words, anchor)) - lead


# ----------------------------------------------------------------- layers --
def text_layer(text, fnt, fill, maxw=900, line_h=None, align="center", shadow=True, w=OW):
    tmp = Image.new("RGBA", (w, 10), (0, 0, 0, 0))
    d = ImageDraw.Draw(tmp)
    lines = []
    for para in text.split("\n"):
        lines += rk.wrap(d, para, fnt, maxw)
    asc, desc = fnt.getmetrics()
    lh = line_h or int((asc + desc) * 1.12)
    h = lh * len(lines) + desc + 30
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    y = asc + 10
    for ln in lines:
        if align == "center":
            d.text((w / 2, y), ln, font=fnt, fill=fill, anchor="ls" if False else "ms")
        else:
            d.text((60, y), ln, font=fnt, fill=fill, anchor="ls")
        y += lh
    return rk.shadowed(im, blur=8, alpha=130, offset=(0, 3)) if shadow else im


def chip_layer(text, accent):
    f = font("inter_semibold", 34)
    tw = f.getlength(text)
    w, h = int(tw + 56), 70
    im = Image.new("RGBA", (w + 40, h + 40), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([20, 20, 20 + w, 20 + h], 35, fill=CREAM + (248,))
    d.rounded_rectangle([20, 20, 20 + 14, 20 + h], 7, fill=accent + (255,))
    d.text((20 + 34, 20 + h / 2 + 1), text, font=f, fill=INK + (255,), anchor="lm")
    return rk.shadowed(im, blur=10, alpha=110, offset=(0, 4))


def namecard_layer(title, sub, accent):
    ft, fs = font("bebas", 104), font("inter_semibold", 36)
    w = int(max(ft.getlength(title), fs.getlength(sub)) + 110)
    h = 196
    im = Image.new("RGBA", (w + 40, h + 40), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([20, 20, 20 + w, 20 + h], 26, fill=CREAM + (250,))
    d.rectangle([20, 20, 36, 20 + h], fill=accent + (255,))
    d.text((20 + 58, 20 + 110), title, font=ft, fill=INK + (255,), anchor="ls")
    d.text((20 + 60, 20 + 165), sub, font=fs, fill=(88, 94, 104, 255), anchor="ls")
    return rk.shadowed(im, blur=12, alpha=120, offset=(0, 5))


def credit_layer(text):
    f = font("inter_medium", 24)
    w = int(f.getlength(text)) + 30
    im = Image.new("RGBA", (w, 44), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((w - 10, 30), text, font=f, fill=CREAM + (225,), anchor="rs")
    return rk.shadowed(im, blur=5, alpha=170, offset=(0, 2))


def sepia(img, amount=0.55):
    g = img.convert("L")
    tint = Image.merge("RGB", [g.point(lambda v: min(255, int(v * 1.07 + 8))), g.point(lambda v: int(v * 0.98 + 4)),
                               g.point(lambda v: int(v * 0.84))])
    return Image.blend(img.convert("RGB"), tint, amount)


def prescale(img, factor=1.35):
    """Resize so the image covers the frame at zoom 1 with some margin; keeps the camera cheap."""
    w, h = img.size
    tw, th = OW * factor, OH * factor
    s = max(tw / w, th / h)
    if s < 1:
        img = img.resize((max(1, int(w * s)), max(1, int(h * s))), Image.LANCZOS)
    return img


GRAD = None


def legibility():
    """Dark gradients at the top (label) and bottom (subtitles)."""
    global GRAD
    if GRAD is None:
        y = np.arange(OH, dtype=np.float32)
        top = np.clip(1 - y / 430, 0, 1) ** 1.6 * 0.55
        bot = np.clip((y - 1050) / 700, 0, 1) ** 1.3 * 0.72
        a = np.maximum(top, bot)
        m = Image.fromarray((np.repeat(a[:, None], OW, axis=1) * 255).astype(np.uint8))
        GRAD = Image.new("RGBA", (OW, OH), (6, 10, 18, 0))
        GRAD.putalpha(m)
    return GRAD


def framed_card(img, maxw=800, maxh=820, border=18, upscale_max=2.8):
    w, h = img.size
    s = min(maxw / w, maxh / h, upscale_max)
    im = img.resize((int(w * s), int(h * s)), Image.LANCZOS).convert("RGB")
    W, H = im.width + 2 * border, im.height + 2 * border
    card = Image.new("RGBA", (W + 120, H + 120), (0, 0, 0, 0))
    sh = Image.new("L", card.size, 0)
    ImageDraw.Draw(sh).rectangle([60 + 8, 60 + 22, 60 + W + 8, 60 + H + 22], fill=170)
    sh = sh.filter(ImageFilter.GaussianBlur(24))
    shadow = Image.new("RGBA", card.size, (5, 8, 16, 0))
    shadow.putalpha(sh)
    card.alpha_composite(shadow)
    paper = Image.new("RGBA", (W, H), (250, 247, 240, 255))
    paper.paste(im, (border, border))
    card.alpha_composite(paper, (60, 60))
    return card


def medal_card(img, circle, diameter=780):
    cx, cy, r = circle
    w, h = img.size
    R = r * w
    box = (cx * w - R, cy * h - R, cx * w + R, cy * h + R)
    im = img.resize((diameter, diameter), Image.LANCZOS, box=box).convert("RGB")
    mask = Image.new("L", (diameter * 3, diameter * 3), 0)
    ImageDraw.Draw(mask).ellipse([0, 0, diameter * 3 - 1, diameter * 3 - 1], fill=255)
    mask = mask.resize((diameter, diameter), Image.LANCZOS)
    pad = 70
    out = Image.new("RGBA", (diameter + 2 * pad, diameter + 2 * pad), (0, 0, 0, 0))
    sh = Image.new("L", out.size, 0)
    ImageDraw.Draw(sh).ellipse([pad + 6, pad + 20, pad + diameter + 6, pad + diameter + 20], fill=170)
    sh = sh.filter(ImageFilter.GaussianBlur(22))
    shadow = Image.new("RGBA", out.size, (5, 8, 16, 0))
    shadow.putalpha(sh)
    out.alpha_composite(shadow)
    face = Image.new("RGBA", (diameter, diameter), (0, 0, 0, 0))
    face.paste(im, (0, 0), mask)
    out.alpha_composite(face, (pad, pad))
    d = ImageDraw.Draw(out)
    d.ellipse([pad - 4, pad - 4, pad + diameter + 4, pad + diameter + 4], outline=GOLD + (230,), width=8)
    return out


# --------------------------------------------------------------- the map --
MAP_K = 34.0  # px per km
MAP_C = (12.355, 41.815)
MAP_CY = 780


def proj(lat, lon):
    return (OW / 2 + (lon - MAP_C[0]) * 83.0 * MAP_K, MAP_CY - (lat - MAP_C[1]) * 111.0 * MAP_K)


TIBER = [(41.905, 12.468), (41.897, 12.474), (41.890, 12.478), (41.881, 12.474), (41.872, 12.470), (41.863, 12.469),
         (41.853, 12.463), (41.845, 12.451), (41.839, 12.437), (41.833, 12.424), (41.825, 12.412), (41.816, 12.400),
         (41.806, 12.388), (41.798, 12.372), (41.790, 12.352), (41.782, 12.335), (41.772, 12.316), (41.762, 12.300),
         (41.756, 12.285), (41.750, 12.265), (41.745, 12.248), (41.741, 12.234)]
COAST = [(41.86, 12.17), (41.80, 12.205), (41.765, 12.222), (41.741, 12.232), (41.728, 12.268), (41.712, 12.308),
         (41.69, 12.35), (41.66, 12.41)]
OSTIENSE = [(41.876, 12.481), (41.858, 12.477), (41.845, 12.465), (41.830, 12.445), (41.815, 12.420),
            (41.800, 12.395), (41.788, 12.370), (41.778, 12.345), (41.768, 12.320), (41.758, 12.297)]
PLACES = {"roma": ((41.893, 12.483), "Roma", None), "ponte": ((41.881, 12.474), "Ponte Sublicio", None),
          "ficana": ((41.776, 12.352), "Ficana", "vicino all'odierna Acilia"),
          "ostia": ((41.755, 12.292), "Ostia", "la prima colonia romana")}


def poly_part(pts, prog):
    """First `prog` (0..1) of a polyline, by length."""
    if prog <= 0:
        return pts[:1]
    seg = [math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]
    total = sum(seg) * clamp01(prog)
    out = [pts[0]]
    for i, L in enumerate(seg):
        if total >= L:
            out.append(pts[i + 1])
            total -= L
        else:
            a = total / L if L else 0
            out.append((pts[i][0] + (pts[i + 1][0] - pts[i][0]) * a, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * a))
            break
    return out


def dashed(d, pts, fill, width, dash=22, gap=14):
    acc, on = 0.0, True
    for i in range(len(pts) - 1):
        (x0, y0), (x1, y1) = pts[i], pts[i + 1]
        L = math.dist((x0, y0), (x1, y1))
        p = 0.0
        while p < L:
            step = min((dash if on else gap) - acc, L - p)
            if on:
                a, b = p / L, (p + step) / L
                d.line([(x0 + (x1 - x0) * a, y0 + (y1 - y0) * a), (x0 + (x1 - x0) * b, y0 + (y1 - y0) * b)],
                       fill=fill, width=width)
            p += step
            acc += step
            if acc >= (dash if on else gap) - 1e-6:
                acc, on = 0.0, not on


class MapDrawer:
    def __init__(self, accent, tl, events):
        self.accent = accent
        self.ground = ds.dotted_ground(OW, OH, accent, seed=11)
        sea = Image.new("RGBA", (OW, OH), (0, 0, 0, 0))
        coast = [proj(*p) for p in COAST]
        poly = coast + [(coast[-1][0], OH + 50), (-50, OH + 50), (-50, coast[0][1])]
        sd = ImageDraw.Draw(sea)
        sd.polygon(poly, fill=ds.shade(accent, -0.10, 1.05) + (255,))
        sd.line(coast, fill=CREAM + (120,), width=4)
        self.base = Image.alpha_composite(self.ground.convert("RGBA"), sea)
        self.t = {k: tl.at(v, lead=0.05) for k, v in events.items()}
        self.river = [proj(*p) for p in TIBER]
        self.road = [proj(*p) for p in OSTIENSE]
        self.f_big = font("inter_bold", 42)
        self.f_small = font("inter_medium", 30)
        self.f_note = font("inter_medium", 24)

    def frame(self, t):
        im = self.base.copy()
        d = ImageDraw.Draw(im)
        # river
        rp = poly_part(self.river, (t - self.t["river"]) / 1.4)
        if len(rp) > 1:
            d.line(rp, fill=(150, 205, 235, 255), width=18, joint="curve")
            d.line(rp, fill=(196, 228, 246, 255), width=8, joint="curve")
        # via Ostiense
        if t >= self.t["ostiense"]:
            op = poly_part(self.road, (t - self.t["ostiense"]) / 1.3)
            if len(op) > 1:
                dashed(d, op, GOLD + (255,), 7)
        lay = Image.new("RGBA", (OW, OH), (0, 0, 0, 0))
        ld = ImageDraw.Draw(lay)
        for key, ((lat, lon), name, sub) in PLACES.items():
            t0 = self.t["river"] + 0.3 if key == "roma" else self.t[key]
            a = clamp01((t - t0) / 0.35)
            if a <= 0:
                continue
            x, y = proj(lat, lon)
            r = 15 * ease_out(a, 3) * (1 + 0.25 * math.exp(-max(0, t - t0) * 4))
            if key == "ostia":  # pulse
                pr = 15 + 60 * ((t - t0) % 1.4) / 1.4
                pa = int(160 * (1 - ((t - t0) % 1.4) / 1.4))
                ld.ellipse([x - pr, y - pr, x + pr, y + pr], outline=GOLD + (pa,), width=5)
            ld.ellipse([x - r, y - r, x + r, y + r], fill=GOLD + (255,), outline=INK + (255,), width=4)
            al = int(255 * smooth(a))
            if key in ("roma", "ponte"):
                tx, anchor = x + 30, "ls"
                if key == "ponte":
                    tx, anchor = x - 30, "rs"
                ld.text((tx, y + 12), name, font=self.f_big, fill=CREAM + (al,), anchor=anchor)
            else:
                ld.text((x + 30, y + 12), name, font=self.f_big, fill=CREAM + (al,), anchor="ls")
                if sub:
                    ld.text((x + 31, y + 50), sub, font=self.f_small, fill=CREAM + (int(al * 0.9),), anchor="ls")
        # road label
        if t >= self.t["ostiense"] + 0.6:
            a = smooth((t - self.t["ostiense"] - 0.6) / 0.4)
            x, y = proj(41.822, 12.432)
            ld.text((x + 18, y + 40), "via Ostiense", font=self.f_small, fill=GOLD + (int(255 * a),), anchor="ls")
        # river label
        if t >= self.t["river"] + 0.9:
            a = smooth((t - self.t["river"] - 0.9) / 0.4)
            x, y = proj(41.852, 12.462)
            ld.text((x - 24, y + 8), "Tevere", font=font("serif_i", 46), fill=(196, 228, 246, int(255 * a)), anchor="rs")
        x, y = proj(41.70, 12.215)
        ld.text((x, y), "mar Tirreno", font=font("serif_i", 44), fill=CREAM + (150,), anchor="ms")
        im.alpha_composite(rk.shadowed(lay, blur=6, alpha=140, offset=(0, 2)))
        return im.convert("RGB")


# -------------------------------------------------------------- subtitles --
STOP = {"di", "a", "da", "in", "con", "su", "per", "tra", "fra", "il", "lo", "la", "i", "gli", "le", "un", "una",
        "uno", "del", "della", "dei", "delle", "al", "alla", "ai", "nel", "nella", "e", "che", "via", "metro", "re",
        "è", "ma", "se", "lì", "lui"}


def build_chunks(words, idxs, maxc=30):
    """Balanced caption lines (about maxc characters), broken preferably after punctuation; two lines per
    caption (three when the last one would be a short orphan); a caption never spans a sentence end."""
    sents, cur = [], []
    for i in idxs:
        cur.append(i)
        if words[i]["text"][-1] in ".?!" and words[i]["text"] not in ("A.",):
            sents.append(cur)
            cur = []
    if cur:
        sents.append(cur)
    txt = lambda ids: " ".join(words[j]["text"] for j in ids)  # noqa: E731

    def split(ids):
        L = len(txt(ids))
        n = max(1, math.ceil(L / maxc))
        while True:
            if n == 1:
                lines = [ids]
            else:
                cum, c = [], 0
                for k, i in enumerate(ids):
                    c += len(words[i]["text"]) + (1 if k else 0)
                    cum.append(c)
                lines, start = [], 0
                for j in range(1, n):
                    target = L * j / n
                    best, score = None, 1e9
                    for k in range(start + 1, len(ids) - (n - j) + 1):
                        prev = words[ids[k - 1]]["text"]
                        sc = abs(cum[k - 1] - target) - (7 if prev[-1] in ",;:" else 0)
                        if prev.lower().strip("«»") in STOP:
                            sc += 9
                        if sc < score:
                            best, score = k, sc
                    lines.append(ids[start:best])
                    start = best
                lines.append(ids[start:])
            if max(len(txt(x)) for x in lines) <= maxc + 7 or n >= len(ids):
                return lines
            n += 1

    chunks = []
    for sent in sents:
        lines = split(sent)
        k = 0
        while k < len(lines):
            rest = len(lines) - k
            if rest == 3 and len(txt(lines[k + 2])) < 20:
                chunks.append(lines[k:k + 3])
                k += 3
            else:
                chunks.append(lines[k:k + 2])
                k += 2
    return chunks


class Subtitles:
    def __init__(self, tl, idxs):
        self.tl, self.words = tl, tl.words
        self.chunks = build_chunks(self.words, idxs)
        self.f = font("inter_semibold", 50)

    def layer(self, t):
        for k, ch in enumerate(self.chunks):
            first, last = ch[0][0], ch[-1][-1]
            t0 = self.tl.start(first) - 0.08
            nxt = self.chunks[k + 1][0][0] if k + 1 < len(self.chunks) else None
            t1 = min(self.tl.start(nxt) - 0.08, self.tl.end(last) + 0.7) if nxt is not None else self.tl.end(last) + 0.6
            if t0 <= t < t1:
                return self.draw(ch, t, t0, t1)
        return None

    def draw(self, ch, t, t0, t1):
        im = Image.new("RGBA", (OW, 220), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        lh = 70
        a_in = smooth((t - t0) / 0.12) * (1 - smooth((t - t1 + 0.12) / 0.12))
        for li, ln in enumerate(ch):
            text = " ".join(self.words[i]["text"] for i in ln)
            tw = d.textlength(text, font=self.f)
            x = OW / 2 - tw / 2
            y = 62 + li * lh
            d.rounded_rectangle([x - 22, y - 50, x + tw + 22, y + 18], 16, fill=(10, 14, 22, int(176 * a_in)))
            for i in ln:
                w = self.words[i]
                s = self.tl.start(i)
                said = t >= s
                current = s <= t < self.tl.end(i) + 0.05
                col = GOLD if current else CREAM
                alpha = 255 if said else 120
                d.text((x, y), w["text"], font=self.f, fill=col + (int(alpha * a_in),), anchor="ls")
                x += d.textlength(w["text"] + " ", font=self.f)
        return im


# ------------------------------------------------------------- recording --
def recording_envelope(src, t0, dur, fps=FPS):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t0), "-t", str(dur), "-i", src, "-ac", "1", "-ar", "16000",
                          "-f", "s16le", "-"], capture_output=True).stdout
    a = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    n = int(dur * fps)
    hop = len(a) // max(n, 1)
    env = np.array([np.sqrt(np.mean(a[i * hop:(i + 1) * hop] ** 2)) for i in range(n)])
    return env / (env.max() + 1e-6)


# ---------------------------------------------------------------- render --
class Reel:
    def __init__(self, slug):
        self.slug = slug
        self.p = json.load(open(f"{ROOT}/material/chiera2_{slug}.json"))
        m = json.load(open(f"{ROOT}/material/{self.p['account_material']}"))
        self.account = m["account"]
        self.accent = ds.hex2rgb(m["color"])
        words = load_words(self.p["words"])
        rec = self.p.get("recording")
        self.gap = (rec["dur"] + 2 * rec["pad"]) if rec else 0.0
        self.tl = Timeline(words, rec["after"] if rec else None, self.gap)
        self.voice_end = self.tl.end(len(words) - 1)
        self.t_end = self.voice_end + 0.45
        self.dur = self.t_end + END_HOLD
        # segments
        self.segs = []
        for s in self.p["segments"]:
            t0 = 0.0 if s["at"] is None else self.tl.at(s["at"])
            self.segs.append(dict(s, t0=t0))
        for i, s in enumerate(self.segs):
            s["t1"] = self.segs[i + 1]["t0"] if i + 1 < len(self.segs) else self.t_end
        self.segs.append({"kind": "end", "t0": self.t_end, "t1": self.dur + 1, "credit": None})
        self.hook_end = self.segs[1]["t0"]
        if rec:
            ci = self.tl.cut
            self.rec_t0 = self.tl.end(ci) + rec["pad"]
            self.rec_t1 = self.rec_t0 + rec["dur"]
            self.env = recording_envelope(rec["src"], rec["t0"], rec["dur"])
        # subtitles: everything after the hook sentence
        first_after_hook = next(i for i, w in enumerate(words) if self.tl.start(i) >= self.hook_end)
        self.subs = Subtitles(self.tl, list(range(first_after_hook, len(words))))
        self.label, self.labpos = rk.label("CHI ERA?", GOLD, sub=self.account)
        self.prep()

    # ---- assets
    def prep(self):
        self.ground = ds.dotted_ground(int(OW * 1.06), int(OH * 1.06), self.accent, seed=sum(map(ord, self.slug)))
        pl, ppad = cr.plaque(*self.p["plaque"], seed=7)
        self.plaque = pl
        self.plaque_small = pl.resize((int(pl.width * 0.55), int(pl.height * 0.55)), Image.LANCZOS)
        self.hook_small = text_layer(self.p["hook_small"], font("inter_semibold", 50), CREAM + (255,), maxw=900)
        self.hook_big = text_layer(self.p["hook_big"], font("serif_i", 170), CREAM + (255,), maxw=1000)
        nc = self.p.get("namecard")
        self.namecard = namecard_layer(nc["title"], nc["sub"], self.accent) if nc else None
        self.chips = [dict(c, layer=chip_layer(c["text"], self.accent)) for c in self.p.get("chips", [])]
        q = self.p.get("quote")
        self.quote = text_layer(q["text"], font("serif_i", 112), CREAM + (255,), maxw=980, line_h=118) if q else None
        for s in self.segs:
            k = s["kind"]
            if k in ("photo", "framed", "medal", "record"):
                img = rk.load(s["img"])
                if "crop" in s:
                    x0, y0, x1, y1 = s["crop"]
                    w, h = img.size
                    img = img.crop((int(x0 * w), int(y0 * h), int(x1 * w), int(y1 * h)))
                if s.get("sepia"):
                    img = sepia(img, 0.5)
                if k == "photo":
                    s["im"] = prescale(img)
                elif k == "framed":
                    s["card"] = framed_card(img)
                elif k == "medal":
                    s["card"] = medal_card(img, s["circle"])
                elif k == "record":
                    s["card"] = framed_card(img, maxw=540, maxh=580)
            if k == "map":
                s["map"] = MapDrawer(self.accent, self.tl, self.p["map_events"])
            if s.get("credit"):
                s["credit_layer"] = credit_layer(s["credit"])
        rec = self.p.get("recording")
        if rec:
            self.rec_title = text_layer(rec["title"], font("bebas", 130), CREAM + (255,), maxw=1000)
            self.rec_sub = text_layer(rec["sub"], font("inter_semibold", 40), CREAM + (235,), maxw=980)
        self.endc = ds.end_card(self.account, "Ogni martedì · Chi era?", self.p["end_sources"],
                                ai_line="Voce e video realizzati con l'IA da fonti aperte")
        cl = Image.new("RGBA", (OW, 120), (0, 0, 0, 0))
        cd = ImageDraw.Draw(cl)
        for i, ln in enumerate(self.p["end_credits"]):
            cd.text((OW / 2, 40 + i * 36), ln, font=font("inter_medium", 25), fill=CREAM + (200,), anchor="ms")
        self.end_credits = rk.shadowed(cl, blur=5, alpha=120)
        clos = self.p.get("closing_place")
        self.ground_end = ds.dotted_ground(OW, OH, self.accent, seed=99)

    # ---- one segment's picture at time t
    def seg_frame(self, s, t):
        k = s["kind"]
        u = clamp01((t - s["t0"]) / max(0.1, s["t1"] - s["t0"] + XF))
        if k == "photo":
            (cx0, cy0, z0), (cx1, cy1, z1) = s["cam"]
            e = ease_io(u) * 0.6 + u * 0.4
            f = rk.view(s["im"], cx0 + (cx1 - cx0) * e, cy0 + (cy1 - cy0) * e, z0 + (z1 - z0) * e,
                        resample=Image.BILINEAR).convert("RGBA")
            f.alpha_composite(legibility())
            return f
        if k in ("framed", "medal", "record"):
            z = 1.0 + 0.03 * u
            f = rk.view(self.ground, 0.5, 0.5, z, resample=Image.BILINEAR).convert("RGBA")
            card = s["card"]
            sc = (1.0 + 0.05 * u) if k != "record" else 1.0
            if k == "medal":
                card = card.rotate(-6 + 8 * u, resample=Image.BICUBIC)
            cw, ch = card.size
            if sc != 1.0:
                card = card.resize((int(cw * sc), int(ch * sc)), Image.BILINEAR)
                cw, ch = card.size
            cy = 790 if k == "framed" else (720 if k == "medal" else 680)
            f.alpha_composite(card, (int(OW / 2 - cw / 2), int(cy - ch / 2)))
            if k == "record":
                self.draw_record(f, t)
            return f
        if k == "map":
            return s["map"].frame(t).convert("RGBA")
        if k == "end":
            f = self.ground_end.convert("RGBA")
            a = smooth((t - s["t0"] - 0.15) / 0.5)
            rk.paste_layer(f, self.endc, (0, 520 + (1 - a) * 40), opacity=a)
            rk.paste_layer(f, self.end_credits, (0, 1300), opacity=smooth((t - s["t0"] - 0.6) / 0.5))
            return f
        raise ValueError(k)

    def draw_record(self, f, t):
        rk.paste_layer(f, self.rec_title, (0, 1000), opacity=1.0)
        rk.paste_layer(f, self.rec_sub, (0, 1132), opacity=1.0)
        wa = smooth((t - self.rec_t0 + 0.25) / 0.25) * (1 - smooth((t - self.rec_t1 - 0.1) / 0.3))
        if wa <= 0:
            return
        n = len(self.env)
        bars, bw, gap = 46, 12, 7
        total = bars * (bw + gap)
        x0 = OW / 2 - total / 2
        prog = clamp01((t - self.rec_t0) / (self.rec_t1 - self.rec_t0))
        d = ImageDraw.Draw(f)
        for b in range(bars):
            i0 = int(b / bars * n)
            i1 = max(i0 + 1, int((b + 1) / bars * n))
            v = float(self.env[i0:i1].mean())
            live = 0.0
            if self.rec_t0 <= t <= self.rec_t1:
                live = float(self.env[min(n - 1, int(prog * n))])
            hgt = 16 + 150 * v * (0.55 + 0.45 * live)
            played = (b + 0.5) / bars <= prog
            col = GOLD + (255,) if played else CREAM + (110,)
            x = x0 + b * (bw + gap)
            d.rounded_rectangle([x, 1265 - hgt / 2, x + bw, 1265 + hgt / 2], 6, fill=col[:3] + (int(col[3] * wa),))

    # ---- full frame
    def frame(self, t):
        # background with crossfades
        cur = max(i for i, s in enumerate(self.segs) if s["t0"] <= t) if t >= 0 else 0
        s = self.segs[cur]
        f = self.seg_frame(s, t)
        if cur > 0:
            a = (t - s["t0"]) / XF
            if a < 1:
                prev = self.seg_frame(self.segs[cur - 1], t)
                f = Image.blend(prev, f, smooth(a))
        # hook
        if t < self.hook_end + 0.4:
            a = 1 - smooth((t - self.hook_end + 0.1) / 0.4)
            f = Image.blend(f, Image.new("RGBA", f.size, (6, 10, 18, 255)), 0.30 * a)
            hl = self.p.get("hook_layout", {"small": 380, "big": 470, "plaque": 1010})
            rk.paste_layer(f, self.hook_small, (0, hl["small"]), opacity=a * smooth(t / 0.15))
            bs = 0.86 + 0.14 * ease_out(t / 0.35, 3)
            rk.paste_layer(f, self.hook_big, (0, hl["big"]), opacity=a * smooth(t / 0.12), scale=bs)
            pl = self.plaque if t > 1.0 else cr.sheen(self.plaque, clamp01((t - 0.05) / 0.95))
            ps = 1.0 + 0.05 * (1 - ease_out(t / 0.35, 3))
            pw, ph = pl.size
            if ps != 1:
                pl = pl.resize((int(pw * ps), int(ph * ps)), Image.BICUBIC)
            rk.paste_layer(f, pl, (OW / 2 - pl.width / 2, hl["plaque"] - pl.height / 2), opacity=a)
        # small plaque on the closing photo
        last_photo = self.segs[-2]
        if last_photo.get("small_plaque") and t >= last_photo["t0"]:
            a = smooth((t - last_photo["t0"] - 0.2) / 0.5) * (1 - smooth((t - self.t_end) / 0.3))
            sp = self.plaque_small
            rk.paste_layer(f, sp, (OW / 2 - sp.width / 2, 300 + (1 - a) * 30), opacity=a)
        # name card
        nc = self.p.get("namecard")
        if nc and self.namecard is not None:
            t0, t1 = self.tl.at(nc["at"], lead=0.0), self.tl.at(nc["until"], lead=0.25)
            if t0 <= t < t1 + 0.3:
                a = smooth((t - t0) / 0.35) * (1 - smooth((t - t1) / 0.3))
                rk.paste_layer(f, self.namecard, (40 - (1 - ease_out((t - t0) / 0.5)) * 80, 1040), opacity=a)
        # chips
        for c in self.chips:
            t0, t1 = self.tl.at(c["at"], lead=-0.05), self.tl.at(c["until"], lead=0.25)
            if t0 <= t < t1 + 0.3:
                a = smooth((t - t0) / 0.3) * (1 - smooth((t - t1) / 0.3))
                L = c["layer"]
                rk.paste_layer(f, L, (OW / 2 - L.width / 2, 1110 + (1 - ease_out((t - t0) / 0.4)) * 30), opacity=a)
        # quote
        q = self.p.get("quote")
        if q and self.quote is not None:
            t0, t1 = self.tl.at(q["at"], lead=0.0), self.tl.at(q["until"], lead=0.25)
            if t0 <= t < t1 + 0.3:
                a = smooth((t - t0) / 0.4) * (1 - smooth((t - t1) / 0.3))
                band = rk.darken_band(f.convert("RGB"), 560, 860, strength=0.5 * a, feather=170).convert("RGBA")
                f = band
                rk.paste_layer(f, self.quote, (0, 560 + (1 - ease_out((t - t0) / 0.6)) * 30), opacity=a)
        # credit of the current segment
        if s.get("credit_layer") is not None and t < self.t_end:
            L = s["credit_layer"]
            a = smooth((t - s["t0"] - 0.1) / 0.3)
            rk.paste_layer(f, L, (OW - L.width - 22, 296), opacity=a)
        # subtitles (not during the hook or the recording)
        in_rec = self.p.get("recording") is not None and self.rec_t0 - 0.1 <= t <= self.rec_t1
        if self.hook_end - 0.05 <= t < self.t_end and not in_rec:
            sub = self.subs.layer(t)
            if sub is not None:
                rk.paste_layer(f, sub, (0, 1290), opacity=1.0)
        if t < self.t_end + 0.2:
            rk.paste_layer(f, self.label, self.labpos, opacity=1.0 - smooth((t - self.t_end) / 0.2))
        return f.convert("RGB")

    # ---- audio
    def audio(self, out):
        p = self.p
        rec = p.get("recording")
        dur = self.dur
        if not rec:
            return rk.mix_audio(out, dur, MUSIC, music_start=0.0, voice=p["voice"], voice_at=VO, bed_db=-21,
                                fade_out=1.6)
        cut = self.tl.words[self.tl.cut]["end"] + 0.02
        gap = self.gap
        r0 = self.rec_t0
        r1 = self.rec_t1
        A, B = r0 - 0.5, r1 + 0.2
        duck = (f"volume=eval=frame:volume='if(lt(t,{A:.3f}),1,if(lt(t,{A + 0.5:.3f}),1-0.93*(t-{A:.3f})/0.5,"
                f"if(lt(t,{B:.3f}),0.07,if(lt(t,{B + 0.9:.3f}),0.07+0.93*(t-{B:.3f})/0.9,1))))'")
        mdur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", MUSIC],
                                    capture_output=True, text=True).stdout.strip())
        tempo = ""
        if mdur < dur + 0.3:  # stretch the bed a little so it covers the whole reel
            tempo = f"atempo={max(0.9, mdur / (dur + 0.4)):.4f},"
        fc = (f"[0:a]{tempo}atrim=start=0:duration={dur},asetpts=PTS-STARTPTS,volume=-21dB,{duck},apad[m];"
              f"[1:a]asplit=2[va][vb];[va]atrim=0:{cut:.3f},asetpts=PTS-STARTPTS[v1];"
              f"[vb]atrim=start={cut:.3f},asetpts=PTS-STARTPTS,adelay={int((VO + cut + gap) * 1000)}|"
              f"{int((VO + cut + gap) * 1000)}[v2];"
              f"[v1]adelay={int(VO * 1000)}|{int(VO * 1000)}[v1d];"
              f"[2:a]atrim=start={rec['t0']}:duration={rec['dur']},asetpts=PTS-STARTPTS,highpass=f=90,lowpass=f=6000,"
              f"loudnorm=I=-23:TP=-6:LRA=11,afade=t=in:st=0:d=0.25,afade=t=out:st={rec['dur'] - 0.8}:d=0.8,"
              f"aresample=44100,adelay={int(r0 * 1000)}|{int(r0 * 1000)}[r];"
              f"[m][v1d][v2][r]amix=inputs=4:duration=first:dropout_transition=0:normalize=0,"
              f"afade=t=out:st={dur - 1.6}:d=1.6,"
              f"acompressor=threshold=-24dB:ratio=2.5:attack=8:release=250:makeup=3,"
              f"loudnorm=I=-14:TP=-2:LRA=11,alimiter=limit=0.82:level=false,aresample=48000[a]")
        tmp = out[:-4] + ".part.m4a"
        cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", MUSIC, "-i", p["voice"], "-i", rec["src"],
               "-filter_complex", fc, "-map", "[a]", "-t", f"{dur:.3f}", "-c:a", "aac", "-b:a", "192k", tmp]
        r = subprocess.run(cmd)
        if r.returncode == 0:
            os.replace(tmp, out)
        return r.returncode == 0

    def render(self):
        name = f"chi-era-v2-{self.slug}"
        n = int(round(self.dur * FPS))
        print(name, "duration", round(self.dur, 2), "segments", [(s["kind"], round(s["t0"], 2)) for s in self.segs])
        assert rk.run_frames(name, n, self.frame)
        audio = f"{ROOT}/work/{name}_audio.m4a"
        assert self.audio(audio)
        assert rk.mux(f"{ROOT}/work/{name}_video.mp4", audio, f"{ROOT}/out/{name}.mp4")
        print("done", name)


def write_plan(slug):
    p = dict(PLANS[slug])
    p["slug"] = slug
    p["written_by"] = "Claude (prototipo), solo dalle fonti in 'sources'; immagini da Wikimedia Commons con licenza libera"
    json.dump(p, open(f"{ROOT}/material/chiera2_{slug}.json", "w"), ensure_ascii=False, indent=1)
    print("plan written", slug)


if __name__ == "__main__":
    cmd, slug = sys.argv[1], sys.argv[2]
    if cmd == "plan":
        write_plan(slug)
    elif cmd == "preview":
        r = Reel(slug)
        os.makedirs(f"{W2}/preview", exist_ok=True)
        print("duration", round(r.dur, 2), [(s["kind"], round(s["t0"], 2)) for s in r.segs])
        for tt in sys.argv[3:]:
            r.frame(float(tt)).save(f"{W2}/preview/{slug}_{float(tt):05.2f}.jpg", quality=88)
    elif cmd == "render":
        Reel(slug).render()
