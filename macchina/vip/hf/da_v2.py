"""Dalla scheda v2 di un VIP già fatto (pagina «Tutti i reel VIP», dati/specs.json) alla scheda pronta per crea_hf_vip.py.

  python3 da_v2.py <slug> <cartella dati> <scheda-pronta.json>

<cartella dati>: specs.json, nomi.json, parole.json della pagina «Tutti i reel VIP» (artefatto f2a47bbc-…, cartella dati/).
Foto, voce e musica vengono dal magazzino (variabile MAGAZZINO, default /home/claude/da-vicino-materiali), con i nomi
stabili di nomi.json e i crediti di immagini/catalogo-vip.csv. Serve a rifare in HyperFrames, senza spesa, i reel VIP
che esistono già, e come modello per le schede nuove dell'officina.
"""
import csv
import json
import os
import re
import sys

QUIZ = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "quiz")
sys.path.insert(0, QUIZ)
from testo import tok  # noqa: E402

MAG = os.environ.get("MAGAZZINO", "/home/claude/da-vicino-materiali")
REGOLE = os.path.join(os.path.dirname(QUIZ), "..", "stato", "regole.json")


def crediti():
    out = {}
    import glob
    righe = [r for f in sorted(glob.glob(f"{MAG}/immagini/catalogo-*.csv")) for r in csv.DictReader(open(f, encoding="utf-8"))]
    for r in righe:
        autore = re.sub(r"^(sconosciuto|unknown|ignoto)$", "autore sconosciuto", (r.get("autore") or "").strip(), flags=re.I)
        autore = re.sub(r"(Unknown author)+|(Autore sconosciuto)+", "autore sconosciuto", re.sub(r"^(Foto|Photo|Photograph)\s+", "", autore)) or "autore sconosciuto"
        lic = (r.get("licenza") or "").strip()
        if len(autore) > 40:                          # crediti lunghi (citazioni di libri): nome breve a schermo
            autore = autore[:38].rsplit(" ", 1)[0].rstrip(",:;") + "…"
        out[r["file"]] = f"Foto {autore}" + (f" · {lic}" if lic else "")
    return out


def main():
    slug, dati, out = sys.argv[1:4]
    S = json.load(open(f"{dati}/specs.json"))[slug]
    N = json.load(open(f"{dati}/nomi.json"))
    P = json.load(open(f"{dati}/parole.json"))[slug]["words"]
    C = crediti()
    acc = slug.split("-")[1]
    pagine = {p["id"]: p for p in json.load(open(REGOLE))["pagine"]}
    pg = pagine.get(acc, {"nome": acc.replace("-", " ").title(), "colore": "#8E3B46"})
    pics = {}
    for b in S["beats"]:
        for k in [b.get("pic"), b.get("portrait")] + [p.get("pic") for p in b.get("pics", [])]:
            if k and str(k) not in pics:
                f = N.get(f"immagini:{k}")
                if not f:
                    raise SystemExit(f"foto {k} non è nel magazzino (nomi.json)")
                pics[str(k)] = {"file": f"{MAG}/immagini/{f}", "credit": C.get(f, "Foto Wikimedia Commons")}
    musica = S.get("music", {}).get("reuse")
    musica = N.get(f"musica:{musica}") if musica else next((v for k, v in N.items() if k.startswith(f"musica:{slug}")), None)
    parole = [[t, round(w["start"], 3), round(w["end"], 3)] for w in P if w.get("type", "word") == "word" for t in (tok(w["text"]) or [""])]
    scheda = {k: v for k, v in S.items() if k not in ("caption", "music", "direction", "poster_t")}
    scheda.update({"id": slug, "pagina": pg["nome"], "color": pg.get("colore", "#8E3B46"), "pics": pics,
                   "voce_file": f"{MAG}/voci/{N['voci:' + slug]}", "parole": parole,
                   "music": f"{MAG}/musica/{musica}" if musica else None,
                   "sources_line": "Fonti in didascalia · Foto Wikimedia Commons" + (" · Mappa © OpenStreetMap" if any(b["kind"] == "map" for b in S["beats"]) else "")})
    json.dump(scheda, open(out, "w"), ensure_ascii=False, indent=1)
    print("scheda pronta:", out, len(S["beats"]), "scene,", len(pics), "foto,", len(parole), "parole")


if __name__ == "__main__":
    main()
