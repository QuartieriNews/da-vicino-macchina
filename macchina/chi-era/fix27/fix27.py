"""Correzioni del 27 novembre 2026 (macchina «da vicino»): reel di Chi era? fermi per la regola dei nomi
(«quartiere Prati» nella prima frase e nella prima scritta) o per un fatto da verificare segnalato dai revisori."""
NARR = {
    "prati_2": [("A Prati c'è la via", "Nel quartiere Prati c'è la via"),
                ("E tu, ne hai mai visto uno, in via Pietro della Valle?", "E tu, la conoscevi la storia di via Pietro della Valle?")],
    "prati_3": [("A Prati c'è la via", "Nel quartiere Prati c'è la via"),
                ("Crescenzio viene catturato e ucciso.", "Crescenzio viene catturato e decapitato sugli spalti: il suo corpo viene appeso a Monte Mario."),
                ("E tu, sei mai salito in cima a Castel Sant'Angelo?", "E tu, passando in via Crescenzio, avevi mai pensato a quell'assedio?")],
    "prati_5": [("A Prati c'è la via", "Nel quartiere Prati c'è la via"),
                ("E tu, da via Federico Cesi, che cosa vorresti guardare da lontano?", "E tu, lo sapevi che via Federico Cesi ricorda la nascita della parola telescopio?")],
    "prati_6": [("A Prati c'è la via", "Nel quartiere Prati c'è la via"),
                ("E tu, in via Muzio Clementi, hai mai sentito suonare un pianoforte da una finestra?", "E tu, sapevi chi era Muzio Clementi, quando passi nella sua via?")],
    "garbatella_3": [("È la più antica scritta che conosciamo in volgare, l'antenato dell'italiano.",
                      "È una delle più antiche scritte in volgare che conosciamo, l'antenato dell'italiano.")],
    "monteverde_4": [("Il 3 giugno 1849 muore sotto il fuoco nemico, sul Gianicolo, quasi nelle stesse ore in cui a Villa Corsini cade un altro varesino, Enrico Dandolo.",
                      "Il 3 giugno 1849 muore sul Gianicolo, nella battaglia per il Casino dei Quattro Venti di Villa Corsini. Quasi nelle stesse ore, lì, cade un altro varesino, Enrico Dandolo."),
                     ("E tu, fino a dove arrivi a piedi, da Monteverde al Gianicolo?", "E tu, sapevi che via Daverio ricorda la battaglia di Villa Corsini, sul Gianicolo?")],
    "centocelle_6": [],
}
CLOSE = {
    "prati_2": ["La conoscevi la storia", "di via Pietro della Valle?"],
    "prati_3": ["Avevi mai pensato", "all'assedio del castello?"],
    "prati_5": ["Sapevi che la via ricorda", "la parola telescopio?"],
    "prati_6": ["Sapevi chi era", "Muzio Clementi?"],
    "monteverde_4": ["Sapevi che via Daverio", "ricorda Villa Corsini?"],
}
# 29 novembre: note di Riccardo nella coda.
NARR["primavalle_4"] = [("E tu, che cosa ci faresti, in una villa sulla collina?", "E tu, qual è il tuo angolo preferito della Pineta Sacchetti?")]
CLOSE["primavalle_4"] = ["Qual è il tuo angolo preferito", "della Pineta Sacchetti?"]
NARR["torreangela_3"] = [("Un certo Pietro Monaca: un uomo, non una suora.", "Un certo Pietro Monaca: un uomo, e non una suora.")]  # la voce del 29/11 lo leggeva «Un uomo? No, una suora»
# Solo per la voce (scripts/voice.py): «1317 è pronunciato male» (Torre Angela 3).
SAY = {"torreangela_3": [("nel 1317.", "nel milletrecentodiciassette.")]}
ZONE = {"prati_2": "Quartiere Prati", "prati_3": "Quartiere Prati", "prati_5": "Quartiere Prati", "prati_6": "Quartiere Prati"}


import difflib, re, unicodedata


def _norm(w):
    w = unicodedata.normalize("NFKD", w).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9']", "", w)


def _remap(orig, new, ep):
    """Le scene entrano su [parola, n] (n-esima volta, da 1): se il testo cambia, n si ricalcola sul testo nuovo
    seguendo l'allineamento parola per parola fra testo vecchio e nuovo."""
    o = [_norm(w) for w in orig.split()]
    n = [_norm(w) for w in new.split()]
    sm = difflib.SequenceMatcher(None, o, n, autojunk=False)
    pos = {}
    for a, b, size in sm.get_matching_blocks():
        for k in range(size):
            pos[a + k] = b + k

    def fix(c):
        w, k = _norm(c[0]), c[1]
        idx = [i for i, t in enumerate(o) if t == w]
        if k - 1 >= len(idx) or idx[k - 1] not in pos:
            return c
        j = pos[idx[k - 1]]
        return [c[0], sum(1 for t in n[:j + 1] if t == w)]

    def walk(x):
        if isinstance(x, dict):
            for key, v in x.items():
                if key in ("cue", "q_cue", "after", "end") and isinstance(v, (list, tuple)) and len(v) == 2 and isinstance(v[0], str) and isinstance(v[1], int):
                    x[key] = fix(v)
                else:
                    walk(v)
        elif isinstance(x, list):
            for v in x:
                walk(v)
    walk(ep)


def apply(EP):
    for s, subs in NARR.items():
        if s not in EP:
            continue
        orig = EP[s]["narration"]
        for a, b in subs:
            assert a in EP[s]["narration"], (s, a)
            EP[s]["narration"] = EP[s]["narration"].replace(a, b)
        if orig != EP[s]["narration"]:
            _remap(orig, EP[s]["narration"], EP[s])
    for s, q in CLOSE.items():
        if s in EP and isinstance(EP[s].get("closing"), dict):
            EP[s]["closing"]["question"] = q
    for s, z in ZONE.items():
        if s in EP and isinstance(EP[s].get("hook3"), dict):
            EP[s]["hook3"]["zone"] = z
    # prati_6: dopo l'accelerazione del 5% la foto della Hofburg e il cartello «PARITÀ» erano a 1,47 s:
    # la foto parte su «musiche» invece che su «Sono».
    if "prati_6" in EP:
        for sc in EP["prati_6"]["scenes"]:
            if sc.get("type") == "photo" and sc.get("cue") == ["Sono", 1]:
                sc["cue"] = ["musiche", 1]
