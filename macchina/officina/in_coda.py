"""Officina (dal codice di coda16.py del 16/12). Uso: python3 in_coda.py lista.json, dove lista.json è [[id, tipo, nota, giorno], …]
(tipo: nuovo, corretto o verificato; giorno come nel Piano, per esempio «dom 27/12»).

Istruzione della regia del 16/12, punti 2 e 3: i contenuti corretti e quelli verificati vanno in coda («da confermare»)
per Riccardo, ciascuno con il giorno vuoto del Piano che coprirebbe: prima martedì 22/12 per tutte e 6 le pagine,
poi Prati dal 24/12, poi le altre pagine in ordine di data. Rubriche mai uguali al giorno prima o dopo.
Il Dipinto qui del Parco archeologico di Centocelle (approvato, ora nel pacco il 10/1) esce dalla coda.
Uso: python3 codice/coda16.py   (dopo codice/rivedi16.py)"""
import json, os, sys, subprocess, datetime as dt, shutil, time
sys.path.insert(0, "codice")
os.chdir("/home/claude/macchina")
import registro as reg
from piano3 import NOMI

src = open("/home/claude/pubblica/pacco.py").read()
sys_argv = sys.argv; sys.argv = ["pacco"]
PK = {}; exec(src[:src.index("def reel(")], PK)
sys.argv = sys_argv

OGGI = time.strftime("%Y-%m-%d")  # 18/12: data del giro, non più fissa
REV = json.load(open("lavoro/rivedi16.json"))
NOMI_RUB = {"il-quizzone": "Il Quizzone", "una-e-falsa": "Una è falsa", "chi-era": "Chi era?",
            "vip-del-quartiere": "I VIP del quartiere", "scritto-qui": "Scritto qui", "dipinto-qui": "Dipinto qui"}
COLORI = {i["account"]: i["colore"] for i in json.load(open("lavoro/coda-items.json"))}
NOME_ACC = {"prati": "Prati", "ostia": "Ostia", "monteverde": "Monteverde", "garbatella": "Garbatella",
            "centocelle": "Centocelle", "montesacro": "Montesacro"}

# (id, tipo, nota per Riccardo, giorno fisso)
NOTA_NOME = "Corretto il 16/12 per la regola dei nomi: «quartiere Prati» detto e scritto nei primi secondi."
LISTA = [tuple(x) for x in json.load(open(sys.argv[1]))] if len(sys.argv) > 1 else []


def iso(gg):
    d_, m_ = (int(x) for x in gg.split()[1].split("/")); return dt.date(2026 if m_ in (11, 12) else 2027, m_, d_)


def durata(f):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f],
                                capture_output=True, text=True).stdout)


def anteprima(srcv, i):
    d = durata(srcv)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", srcv, "-vf", "scale=540:960", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "31", "-c:a", "aac", "-ar", "48000", "-b:a", "96k",
                    "-movflags", "+faststart", f"coda/v/{i}.mp4"], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(min(2.0, d / 3)), "-i", srcv, "-frames:v", "1",
                    "-vf", "scale=540:960", "-q:v", "4", f"coda/p/{i}.jpg"], check=True)
    return d


def main():
    for a, b in (("coda/coda.json", "lavoro/coda-prima-officina.json"), ("registro/registro.json", "lavoro/registro-prima-officina.json"),
                 ("coda/lancio.json", "lavoro/lancio-prima-officina.json")):
        shutil.copy(a, b)
    R = reg.Registro(); L = json.load(open("coda/lancio.json")); C = json.load(open("coda/coda.json"))

    # il Parco archeologico è approvato e nel pacco il 10/1: esce dalla coda
    # 18/12: tolta la riga che toglieva dalla coda il Parco archeologico (valeva solo per il 16/12: non si toccano le altre voci)

    def rub(g):
        if g is None: return None
        if g.get("chiusa"): return "calcio" if "calcio" in (g.get("manca") or "") else "pacco"
        return (g.get("slot") or {}).get("rubrica")

    def giorno(acc, d):
        return next((g for g in L[acc]["giorni"] if iso(g["giorno"]) == d), None)

    def va_bene(acc, g, rubrica):
        d = iso(g["giorno"])
        vicini = [giorno(acc, d + dt.timedelta(days=k)) for k in (-1, 1)]
        return all(rub(v) != rubrica for v in vicini)

    posti = {}
    # 1) martedì 22/12, giorni fissati
    for i, tipo, nota, gg in LISTA:
        if gg:
            acc = R.righe[i]["account"]; g = giorno(acc, iso(gg))
            assert g and not (g.get("slot") or {}).get("id"), (i, gg)
            posti[i] = g
            g["slot"] = {"id": i, "rubrica": R.righe[i]["rubrica"]}
    # 2) poi Prati dal 24/12, poi le altre pagine, in ordine di data
    resto = [x for x in LISTA if not x[3]]
    ordine = ["prati", "ostia", "monteverde", "garbatella", "centocelle", "montesacro"]
    for acc in ordine:
        cand = [x for x in resto if R.righe[x[0]]["account"] == acc]
        for g in L[acc]["giorni"]:
            d = iso(g["giorno"])
            if not (dt.date(2026, 12, 22) <= d <= dt.date(2027, 1, 10)) or g.get("chiusa") or (g.get("slot") or {}).get("id"):
                continue
            c = next((x for x in cand if va_bene(acc, g, R.righe[x[0]]["rubrica"])), None)
            if not c: continue
            cand.remove(c); posti[c[0]] = g
            g["slot"] = {"id": c[0], "rubrica": R.righe[c[0]]["rubrica"]}
        for x in cand: print("senza giorno", x[0])

    nuovi = []
    for i, tipo, nota, gg in LISTA:
        if i not in posti: continue
        r = R.righe[i]; g = posti[i]; acc = r["account"]
        if tipo in ("corretto", "nuovo"):
            v = REV[i]
            vc, vr = v["contenuto"], v["reel"]
            motivi_c = [v.get("giudizio_contenuto") and f"Giudizio: {v['giudizio_contenuto']}"] + v.get("motivi", [])
            motivi_r = [v.get("giudizio_reel") and f"Giudizio: {v['giudizio_reel']}"]
            sugg = v.get("modifiche", [])
            if R.righe[i]["stato"] == "da modificare":
                R.cambia(i, "in produzione", "corretto (officina)"); R.cambia(i, "da valutare", "montaggio nuovo pronto")
        else:
            rv = json.load(open(f"innesto/revisioni/{i}.json"))
            vc, vr = rv["contenuto"]["voto"], rv["reel"]["voto"]
            motivi_c = rv["contenuto"].get("motivi", []); motivi_r = rv["reel"].get("motivi", [])
            sugg = [m["cosa"] for x in (rv["contenuto"], rv["reel"]) for m in x.get("modifiche", [])]
            R.cambia(i, "da valutare", "16/12: verificato il fatto segnalato dal revisore, era giusto")
        R.cambia(i, "materiali", f"{OGGI}: pronto per la coda"); R.cambia(i, "da confermare", "in coda (officina)")
        srcv = PK["sorgente_reel"](i)
        dur = anteprima(srcv, i)
        try:
            cap = PK["pulisci"](PK["didascalia"](i, acc))
        except Exception as e:
            cap = ""; print("didascalia mancante", i, e)
        vecchio = next((x for x in C if x["id"] == i), None)
        it = {"id": i, "rubrica": NOMI_RUB[r["rubrica"]], "quartiere": NOME_ACC[acc], "account": acc,
              "colore": COLORI.get(acc, "#2F3A4A"), "titolo": r.get("titolo") or i,
              "sottotitolo": f"Copre {g['giorno']} · {nota}", "durata_s": round(dur, 1),
              "video": f"v/{i}.mp4", "copertina": f"p/{i}.jpg", "voto_contenuto": vc, "voto_reel": vr,
              "motivi_contenuto": [m for m in motivi_c if m], "suggerimenti_contenuto": sugg,
              "motivi_reel": [m for m in motivi_r if m], "suggerimenti_reel": [],
              "correzioni_codice": ["volume portato a -14 LUFS, picco sotto -1,5 dBTP"], "didascalia": cap,
              "didascalia_nota": "" if cap else "La didascalia arriva con i materiali del post.",
              "carosello": None, "stato": "da_confermare", "versione": ((vecchio or {}).get("versione") or 1) + (1 if vecchio else 0),
              "inserito": time.strftime("%Y-%m-%d %H:%M"), "origine": "officina: giorni vuoti del Piano", "nota": nota,
              "lancio": f"Copre {g['giorno']}",
              "lancio_ord": int(iso(g["giorno"]).strftime("%Y%m%d"))}
        nuovi.append(it)
        g["slot"] = {"id": i, "rubrica": r["rubrica"], "rubrica_nome": NOMI[r["rubrica"]], "titolo": r.get("titolo") or i,
                     "formato": "reel", "livello": "da confermare", "stato_reel": "da confermare",
                     "nota": "in coda per Riccardo (officina)" + (" · sotto soglia" if nota.startswith("⚠") else "")}
        g["manca"] = None
        print(g["giorno"], acc, i, vc, vr, flush=True)
    # in cima alla coda: prima il 22/12 (Prati per primo), poi Prati, poi le altre pagine per data
    pos = {a: k for k, a in enumerate(ordine)}
    nuovi.sort(key=lambda x: (x["lancio_ord"] != 20261222, x["account"] != "prati", x["lancio_ord"], pos[x["account"]]))
    ids = {x["id"] for x in nuovi}
    C = nuovi + [x for x in C if x["id"] not in ids]
    R.salva()
    json.dump(C, open("coda/coda.json", "w"), ensure_ascii=False, indent=1)
    json.dump(L, open("coda/lancio.json", "w"), ensure_ascii=False, indent=1)
    print("in coda:", len(C), "nuovi:", len(nuovi))


if __name__ == "__main__":
    main()
