"""Officina «da vicino»: una puntata nuova di Chi era? (formato 3) da una scheda del registro dei soggetti.

  python3 chi_era_nuovo.py specs/<slug>.json     scrive /home/claude/davicino/material/<slug>.json

La scheda (specs) ha: slug, account, color, mun, street {kind,name}, narration, music, fonti, opening {file,text,credit,zone},
scenes [...], closing {...}. Ogni «cue» si scrive come frase d'aggancio ("@Proprio lì"): il codice la cerca nel copione e
la trasforma in [parola, occorrenza] come vuole reel.py. Le immagini si danno come titolo Commons ("File:…") e si risolvono
con il registro dei crediti di getimg.py (data/img/credits.json).
"""
import json, re, sys, unicodedata
ROOT = "/home/claude/davicino"

def norm(w):
    w = unicodedata.normalize("NFD", w.lower())
    w = "".join(c for c in w if unicodedata.category(c) != "Mn")
    return re.sub(r"[^\w]", "", w)

def pulisci_autore(a):
    a = re.sub(r"\s+", " ", a).strip()
    a = re.sub(r"No machine-readable author provided\.\s*", "", a)
    a = re.sub(r"\s*assumed \(based on.*$|\s*assumed.*$", "", a)
    a = re.sub(r"(Unknown author)+|Anonyme, dessinateur|Anonymous", "autore ignoto", a)
    return a[:50].strip(" ,;")

def risolvi_cue(narr, anchor):
    toks = narr.split(); nt = [norm(t) for t in toks]
    a = [norm(t) for t in anchor.split()]
    for i in range(len(nt) - len(a) + 1):
        if nt[i:i + len(a)] == a:
            occ = sum(1 for t in nt[:i + 1] if t == nt[i])
            return [toks[i].strip(".,;:!?«»\"()"), occ]
    raise SystemExit(f"aggancio non trovato: {anchor!r}")

def main(p):
    s = json.load(open(p)); narr = s["narration"]
    cred = json.load(open(f"{ROOT}/data/img/credits.json"))
    crediti = []
    def walk(o):
        if isinstance(o, dict):
            for k, v in list(o.items()):
                if isinstance(v, str) and v.startswith("@") and k in ("cue", "q_cue"):
                    o[k] = risolvi_cue(narr, v[1:])
                elif k == "file" and isinstance(v, str) and v.startswith("File:"):
                    r = cred[v]; o[k] = r["path"]
                    lic = r.get("license") or ""; art = pulisci_autore(r.get("artist") or "")
                    if "credit" not in o:
                        o["credit"] = (f"Foto {art} · {lic}" if art and "dominio" not in lic.lower() and "public" not in lic.lower() and lic != "CC0"
                                       else (f"{art} · pubblico dominio" if art else "pubblico dominio"))
                    crediti.append(f"{art or 'autore ignoto'} ({lic})")
                else:
                    walk(v)
        elif isinstance(o, list):
            for v in o: walk(v)
    for k in ("opening", "scenes", "closing"):
        walk(s[k])
    for sc in s["scenes"]:
        for k in ("chip", "namecard"):
            if isinstance(sc.get(k), dict) and isinstance(sc[k].get("cue"), str):
                sc[k]["cue"] = risolvi_cue(narr, sc[k]["cue"].lstrip("@"))
    slug = s["slug"]
    m = {"slug": slug, "account": s["account"], "color": s["color"], "mun": s["mun"], "street": s["street"],
         "hook": s.get("hook", "Ci passi ogni giorno."), "narration": narr,
         "voice": f"{ROOT}/work/{slug}/voice.wav", "words": f"{ROOT}/work/{slug}/words.json", "music": s["music"],
         "image_credits": "Immagini: " + "; ".join(dict.fromkeys(crediti)) + "; mappa © OpenStreetMap.",
         "sfx": s.get("sfx", []), "music_auto": {"under_db": -14.0, "end_db": -7.0, "keep": 0.4},
         "question_cue": risolvi_cue(narr, s["question_cue"]), "format": 3, "hook3": s["opening"],
         "subs_from": risolvi_cue(narr, s["subs_from"]), "fonti": s["fonti"], "opening": s["opening"],
         "scenes": s["scenes"], "closing": s["closing"]}
    json.dump(m, open(f"{ROOT}/material/{slug}.json", "w"), ensure_ascii=False, indent=1)
    print("scritto", f"material/{slug}.json", len(narr.split()), "parole")

if __name__ == "__main__":
    main(sys.argv[1])
