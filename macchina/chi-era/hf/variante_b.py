#!/usr/bin/env python3
"""Chi era?, variante B del test di gennaio (claude/revisione-rubriche-2027.md, sezione 3): cartello entro 3 s.

  python3 variante_b.py <slug> "<inizio vecchio>" "<inizio nuovo>" [--senza <parola>:<n> ...]

Prende material/<slug>.json, sostituisce nel copione <inizio vecchio> (deve esserci una volta sola) con <inizio nuovo>,
che nomina la via nella prima frase («Alla Garbatella, largo Alvaro Amici porta il nome di …»), e scrive
material/<slug>b.json con:
- tutti gli agganci («cue», «q_cue», …) ricalcolati sul copione nuovo (allineamento delle parole, gratis);
- la scena della targa (type «plaque») agganciata alla prima parola del tipo di via («largo», «viale», …);
- le scene il cui aggancio è sparito tolte (con un avviso), come quelle date con --senza parola:occorrenza;
- sottotitoli dalla prima parola, voce e tempi in work/<slug>b/ (la voce nuova si fa a parte, una lettura sola).
Non chiama nessun servizio.
"""
import copy, difflib, json, re, sys, unicodedata

ROOT = "/home/claude/davicino"


def norm(w):
    w = unicodedata.normalize("NFD", w.lower())
    w = "".join(c for c in w if unicodedata.category(c) != "Mn")
    return re.sub(r"[^\w]", "", w)


def pulisci(t):
    return t.strip(".,;:!?«»\"()")


def indice(toks, cue):
    w, occ = norm(cue[0]), cue[1]
    n = 0
    for i, t in enumerate(toks):
        if norm(t) == w:
            n += 1
            if n == occ:
                return i
    raise SystemExit(f"aggancio {cue} non trovato nel copione vecchio")


def main():
    argv = sys.argv[1:]
    senza = []
    while "--senza" in argv:
        k = argv.index("--senza")
        p, o = argv[k + 1].rsplit(":", 1)
        senza.append((norm(p), int(o)))
        del argv[k:k + 2]
    slug, vecchio, nuovo = argv[0], argv[1], argv[2]
    m = json.load(open(f"{ROOT}/material/{slug}.json"))
    narr = m["narration"]
    if narr.count(vecchio) != 1:
        raise SystemExit(f"«{vecchio[:40]}…» compare {narr.count(vecchio)} volte nel copione")
    narr2 = narr.replace(vecchio, nuovo)
    a, b = narr.split(), narr2.split()
    na, nb = [norm(t) for t in a], [norm(t) for t in b]
    mappa = {}
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, na, nb, autojunk=False).get_opcodes():
        if op == "equal":
            for k in range(i2 - i1):
                mappa[i1 + k] = j1 + k

    def nuovo_cue(cue):
        i = indice(a, cue)
        if (norm(cue[0]), cue[1]) in senza or i not in mappa:
            return None
        j = mappa[i]
        return [pulisci(b[j]), sum(1 for t in nb[:j + 1] if t == nb[j])]

    tipo = norm(m["street"]["kind"])
    j_via = next(j for j, t in enumerate(nb) if t == tipo)
    cue_via = [pulisci(b[j_via]), sum(1 for t in nb[:j_via + 1] if t == nb[j_via])]
    n = copy.deepcopy(m)
    n["slug"] = slug + "b"
    n["narration"] = narr2
    n["voice"] = f"{ROOT}/work/{slug}b/voice.wav"
    n["words"] = f"{ROOT}/work/{slug}b/words.json"
    n["subs_from"] = [pulisci(b[0]), 1]
    n["variante"] = "chiera-cartello-B"
    scene = []
    for sc in n["scenes"]:
        if sc.get("type") == "plaque":
            sc["cue"] = cue_via
        else:
            c = nuovo_cue(sc["cue"])
            if c is None:
                print(f"tolta la scena {sc.get('type')} agganciata a {sc['cue']} ({(sc.get('chip') or {}).get('text', '')})")
                continue
            sc["cue"] = c
        if isinstance(sc.get("chip"), dict) and sc["chip"].get("cue"):
            c = nuovo_cue(sc["chip"]["cue"])
            if c is None:
                sc.pop("chip")
            else:
                sc["chip"]["cue"] = c
        scene.append(sc)
    scene.sort(key=lambda s: indice(b, s["cue"]))
    n["scenes"] = scene

    def giro(o):
        if isinstance(o, dict):
            for k, v in o.items():
                if k in ("cue", "q_cue", "question_cue") and isinstance(v, list) and len(v) == 2 and isinstance(v[1], int):
                    c = nuovo_cue(v)
                    if c is None:
                        raise SystemExit(f"aggancio {k}={v} sparito: va scelto a mano")
                    o[k] = c
                else:
                    giro(v)
        elif isinstance(o, list):
            for v in o:
                giro(v)
    for k in [k for k in n if k not in ("scenes", "subs_from")]:
        if k in ("question_cue",) and isinstance(n[k], list):
            n[k] = nuovo_cue(n[k]) or n[k]
        else:
            giro(n[k])
    json.dump(n, open(f"{ROOT}/material/{slug}b.json", "w"), ensure_ascii=False, indent=1)
    t_via = len(" ".join(b[:j_via + 1]).split())
    print(f"scritto material/{slug}b.json: targa sulla parola {t_via} («{b[j_via]}»), {len(b)} parole (prima {len(a)})")
    print("inizio:", " ".join(b[:30]))


main()
