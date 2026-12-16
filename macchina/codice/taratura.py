"""Taratura dei due revisori sui quiz che hanno già i voti del foglio voti.

Uso: python3 -I codice/taratura.py <giro> [risoluzione]
Scrive lavoro/taratura/<giro>/<id>.json e stampa il confronto con i voti esistenti.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import revisori as R  # noqa: E402

NOMI = {"prati": "Prati", "trieste-salario": "Trieste-Salario", "montesacro": "Montesacro", "pietralata": "Pietralata",
        "centocelle": "Centocelle", "torre-angela": "Torre Angela", "cinecitta": "Cinecittà", "garbatella": "Garbatella",
        "torrino": "Torrino", "ostia": "Ostia", "marconi": "Marconi", "monteverde": "Monteverde", "aurelio": "Aurelio",
        "primavalle": "Primavalle", "cassia": "Cassia", "trieste": "Trieste-Salario", "torreangela": "Torre Angela"}


def main():
    giro = sys.argv[1]
    ris = sys.argv[2] if len(sys.argv) > 2 else None
    solo = os.environ.get("SOLO")  # contenuto | reel | vuoto = entrambi
    out = f"lavoro/taratura/{giro}"
    os.makedirs(out, exist_ok=True)
    reels = {x["id"]: x for x in json.load(open("dati/quiz-data.json"))["reels"]}
    ids = json.load(open("dati/taratura-ids.json"))
    rub = {"Il Quizzone": R.carica_rubrica("il-quizzone"), "Una è falsa": R.carica_rubrica("una-e-falsa")}
    for i in ids:
        x = reels[i]
        f = os.path.join(out, i + ".json")
        prev = json.load(open(f)) if os.path.exists(f) else {}
        nome_file = os.path.basename(x["video"])[:-4]
        dir_m = os.environ.get("MISURE", "lavoro/controlli")
        dir_v = os.environ.get("VIDEO", "video")
        m = json.load(open(f"{dir_m}/{nome_file}.json"))
        r = rub["Il Quizzone" if x["ep"].startswith("Il Quizzone") else "Una è falsa"]
        q = NOMI.get(x["q"], x["q"])
        try:
            if solo in (None, "", "contenuto") and "contenuto" not in prev:
                slug_acc = {"trieste": "trieste-salario", "torreangela": "torre-angela"}.get(x["q"], x["q"])
                zone = R.account(slug_acc)["zone"] if os.environ.get("ZONE") else None
                prev["contenuto"] = R.rivedi_contenuto(r, q, x["title"], x["sub"], m["voce"]["testo"], zone=zone)
            if solo in (None, "", "reel") and "reel" not in prev:
                prev["reel"] = R.rivedi_reel(r, q, f"{dir_v}/{nome_file}.mp4", m, risoluzione=ris)
        except R.TettoSuperato as e:
            print("FERMO:", e)
            break
        prev["fable"] = x["fable"]
        prev["id"] = i
        prev["avvisi_codice"] = m["avvisi"]
        json.dump(prev, open(f, "w"), ensure_ascii=False, indent=1)
        print(i, "C", prev.get("contenuto", {}).get("voto"), "/", x["fable"]["c"],
              "R", prev.get("reel", {}).get("voto"), "/", x["fable"]["r"], flush=True)
    confronta(out)


def confronta(out):
    rows = [json.load(open(os.path.join(out, f))) for f in sorted(os.listdir(out)) if f.endswith(".json")]
    for chiave, fk in (("contenuto", "c"), ("reel", "r")):
        pares = [(r[chiave]["voto"], r["fable"][fk]) for r in rows if chiave in r]
        if not pares:
            continue
        n = len(pares)
        mae = sum(abs(a - b) for a, b in pares) / n
        media_g = sum(a for a, _ in pares) / n
        media_f = sum(b for _, b in pares) / n
        mg, mf = media_g, media_f
        cov = sum((a - mg) * (b - mf) for a, b in pares)
        va = sum((a - mg) ** 2 for a, _ in pares) ** 0.5
        vb = sum((b - mf) ** 2 for _, b in pares) ** 0.5
        corr = cov / (va * vb) if va and vb else float("nan")
        acc = sum((a >= 6.5) == (b >= 6.5) for a, b in pares) / n
        print(f"{chiave}: n={n} media gemini {mg:.2f} / foglio {mf:.2f}, scarto medio {mae:.2f}, "
              f"correlazione {corr:.2f}, accordo su soglia 6,5 {acc:.0%}")


if __name__ == "__main__":
    main()
