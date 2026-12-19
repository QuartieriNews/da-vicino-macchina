# Puntate del 17 novembre 2026 (dal documento claude/scritto-qui-puntate-62-78.md): per ora solo le due confermate da
# Riccardo e non ancora nel pacco, Ostia 5 (72) e Monteverde 5 (74). Le altre si aggiungono copiandole dallo stesso
# documento. Caricato da episodes.py dopo episodes2.py (stessi helper: _ep, EP).

_ZOLA = {"title": "Roma", "author": "Émile Zola", "publisher": "Charpentier", "year": "1896", "genre": "Romanzo"}

_ep("72", "scritto-qui-ostia-5-la-meta-di-sophia", "Acilia", "os5c", "Umbriel",
    "Una pompa di benzina che indovina il futuro?", "Ad Acilia, nel municipio di Ostia", "Un romanzo del 2008", "Baliani.", "Lungo",
    ["Acilia,|lungo il Tevere.", "Lungo il fiume|c'è una pompa di benzina.", "La pompa|non dice quanto devi pagare.",
     "Se indovini la cifra,|e paghi in vecchie lire,", "la vecchia benzinaia,|in tuta da meccanico,", "ti fa una profezia.",
     "Da queste parti|vive gente strana:", "un uomo|che ama stare sott'acqua,", "un allevatore|che fa cantare Bach|alle sue rane.",
     "Ma a sentirle,|gracidano e basta.", "Quale profezia|ti toccherà?", "Questa storia|è in un libro:", "La metà di Sophia,",
     "di Marco Baliani.", "E tu, ad Acilia,", "che cosa chiederesti|alla benzinaia?"],
    {"title": "La metà di Sophia", "author": "Marco Baliani", "publisher": "Rizzoli", "year": "2008", "genre": "Romanzo"},
    "E tu, ad Acilia, che cosa chiederesti alla benzinaia?", "M. Baliani, La metà di Sophia (Rizzoli, 2008)")

_ep("74", "scritto-qui-monteverde-5-roma-zola", "Villa Pamphili", "mv5c", "Umbriel",
    "Dove Roma sparisce?", "A Villa Pamphili, a Monteverde", "Un romanzo del 1896", "Zola.", "Pierre",
    ["Villa Pamphili,|1894.", "Pierre, prete francese,|gira le ville di Roma.", "Qui ritrova|i pini a ombrello,",
     "e le querce,|con i rami contorti.", "Le querce|fanno ombra sui viali.", "Il laghetto|è pieno di sogno,",
     "con i salici piangenti.", "Poi, lungo un muretto,|si ferma.", "Roma è sparita.", "Resta solo|la cupola di San Pietro,",
     "enorme,|tra due colline.", "Che cosa vede, Pierre,|in quella cupola?", "Questa storia|è in un libro:", "Roma,",
     "di Émile Zola.", "E tu, a Villa Pamphili,", "da dove guardi|San Pietro?"],
    _ZOLA, "E tu, a Villa Pamphili, da dove guardi San Pietro?", "É. Zola, Rome (Charpentier, 1896), cap. IX")


def _S(k, rows):
    EP[k]["shots"] = [(img, anc, dict(cx=cx, cy=cy, z0=z0, z1=z1, tag=tag, **({"grade": g} if g else {})))
                      for img, anc, cx, cy, z0, z1, tag, g in rows]


_S("72", [("os5_iss", None, .5, .5, 1.0, 1.12, "Acilia e il Tevere, dallo spazio", None),
          ("os5_pompa", ("Lungo",), .5, .5, 1.0, 1.12, "", None),
          ("os5_pompa", ("La",), .3, .6, 1.5, 1.3, "", None),
          ("os5_lire", ("Se",), .5, .5, 1.0, 1.15, "", None),
          ("os5_pompa", ("la", 1), .7, .4, 1.4, 1.6, "", None),
          ("os5_baretto", ("Da",), .5, .5, 1.0, 1.1, "Acilia", None),
          ("os5_iss", ("un",), .55, .45, 1.6, 1.8, "Il Tevere vicino ad Acilia, dallo spazio", None),
          ("os5_rana", ("un", 1), .5, .5, 1.0, 1.12, "", None),
          ("os5_pino", ("Quale",), .5, .5, 1.0, 1.1, "Acilia", "dusk"),
          ("os5_iss", ("Questa",), .45, .5, 1.3, 1.15, "Acilia e il Tevere, dallo spazio", None)])
_S("74", [("mv5_casino", None, .5, .5, 1.0, 1.12, "Villa Pamphili", None),
          ("mv5_viale", ("Pierre,",), .5, .5, 1.0, 1.12, "Villa Pamphili", None),
          ("mv5_cipresso", ("e",), .5, .5, 1.0, 1.1, "Villa Pamphili", None),
          ("mv5_viale", ("Le",), .3, .6, 1.4, 1.25, "Villa Pamphili", None),
          ("mv5_lago", ("Il",), .5, .5, 1.0, 1.12, "Il laghetto, Villa Pamphili", None),
          ("mv5_1915", ("Poi,",), .5, .5, 1.0, 1.12, "Villa Pamphili nel 1915", None),
          ("mv5_viale", ("Resta",), .35, .3, 1.6, 1.8, "Villa Pamphili", None),
          ("mv5_casino", ("Che",), .35, .5, 1.4, 1.25, "Villa Pamphili", "dusk"),
          ("mv5_lago", ("Questa",), .5, .5, 1.3, 1.15, "Il laghetto, Villa Pamphili", None)])


# Anchors above name the exact token as written (case and punctuation) and its occurrence among exact matches;
# the renderer matches words case-insensitively, so convert each to its occurrence among normalised matches.
def _norm5(s):
    import re as _re, unicodedata as _u
    s = _u.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return _re.sub(r"[^a-z0-9]", "", s)


for _k in ("72", "74"):
    _toks = " ".join(c.replace("|", " ") for c in EP[_k]["chunks"]).split()
    _new = []
    for _img, _anc, _kw in EP[_k]["shots"]:
        if _anc is not None:
            _w, _n = _anc[0], (_anc[1] if len(_anc) > 1 else 0)
            _i = [i for i, t in enumerate(_toks) if t == _w][_n]
            _anc = (_w, sum(1 for t in _toks[:_i] if _norm5(t) == _norm5(_w)))
        _new.append((_img, _anc, _kw))
    EP[_k]["shots"] = _new
