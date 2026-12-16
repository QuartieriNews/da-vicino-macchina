"""Istruzione della regia del 16/12, punti 2 e 3: i contenuti corretti e quelli verificati vanno in coda («da confermare»)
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

OGGI = "2026-12-16"
REV = json.load(open("lavoro/rivedi16.json"))
NOMI_RUB = {"il-quizzone": "Il Quizzone", "una-e-falsa": "Una è falsa", "chi-era": "Chi era?",
            "vip-del-quartiere": "I VIP del quartiere", "scritto-qui": "Scritto qui", "dipinto-qui": "Dipinto qui"}
COLORI = {i["account"]: i["colore"] for i in json.load(open("lavoro/coda-items.json"))}
NOME_ACC = {"prati": "Prati", "ostia": "Ostia", "monteverde": "Monteverde", "garbatella": "Garbatella",
            "centocelle": "Centocelle", "montesacro": "Montesacro"}

# (id, tipo, nota per Riccardo, giorno fisso)
NOTA_NOME = "Corretto il 16/12 per la regola dei nomi: «quartiere Prati» detto e scritto nei primi secondi."
LISTA = [
    ("scritto-qui-prati-03-amicissimi", "corretto",
     "Corretto il 16/12 sulla tua nota: ora apre con «Quartiere Prati, inizio Novecento», detto e scritto.", "mar 22/12"),
    ("chi-era-ostia-6", "verificato",
     "⚠ Sotto soglia (contenuto 5,5): il revisore dubitava del «260 a.C.», che è giusto (verificato). "
     "È l'unico pronto per Ostia il 22/12: se non ti convince, scartalo.", "mar 22/12"),
    ("vip-monteverde-frida-giannini", "verificato",
     "⚠ Sotto soglia (montaggio 6: niente domanda finale, molti cartelli di testo). Il fatto segnalato è giusto: "
     "il Bixio riapre a novembre 2025 (verificato). È l'unico pronto per Monteverde il 22/12.", "mar 22/12"),
    ("scritto-qui-garbatella-03-le-luci-nelle-case-degli-altri", "corretto",
     "Corretto il 16/12 sulla tua nota: dai 20 ai 32 secondi la facciata del condominio con le finestre che si accendono "
     "al posto delle foto di strada; nuova domanda finale, detta e scritta: «E tu, alla Montagnola, hai un vicino che è "
     "come di famiglia?», con «Taggalo nei commenti».", "mar 22/12"),
    ("scritto-qui-centocelle-03-dove-finisce-roma", "corretto",
     "⚠ Sotto soglia (contenuto 5,5: storia poco legata a un luogo preciso di Centocelle). Corretto il 16/12: apre con "
     "«Centocelle in guerra» e dice titolo e autrice giusti. È l'unico pronto per Centocelle il 22/12: se non ti "
     "convince, scartalo.", "mar 22/12"),
    ("scritto-qui-montesacro-01-primavera-di-bellezza", "corretto",
     "Corretto il 16/12 sulla tua nota: ora apre con «Montesacro, 1943», detto e scritto.", "mar 22/12"),
    ("scritto-qui-prati-05-roma-zola", "corretto", NOTA_NOME, None),
    ("scritto-qui-prati-04-distrazione", "corretto", NOTA_NOME, None),
    ("vip-prati-francesco-saverio-nitti", "corretto",
     "Corretto il 16/12 per la regola dei nomi: apre con «Quartiere Prati, 30 novembre 1923», detto e scritto.", None),
    ("vip-garbatella-maurizio-arena", "verificato",
     "Il revisore dubitava della data: il reel dice 1960 ed è giusto (verificato sul video e sulle fonti).", None),
    ("vip-garbatella-francesco-zizola", "verificato",
     "Il revisore dubitava di «10b Photography»: è il nome giusto dello spazio (verificato).", None),
    ("vip-garbatella-agostino-di-bartolomei", "verificato",
     "Il revisore dubitava delle date: capitano dal 1980, scudetto 1983, giuste (verificate).", None),
]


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
    for a, b in (("coda/coda.json", "lavoro/coda-prima-coda16.json"), ("registro/registro.json", "lavoro/registro-prima-coda16.json"),
                 ("coda/lancio.json", "lavoro/lancio-prima-coda16.json")):
        shutil.copy(a, b)
    R = reg.Registro(); L = json.load(open("coda/lancio.json")); C = json.load(open("coda/coda.json"))

    # il Parco archeologico è approvato e nel pacco il 10/1: esce dalla coda
    C = [x for x in C if x["id"] != "dipinto-qui-centocelle-parco-archeologico"]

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
        if tipo == "corretto":
            v = REV[i]
            vc, vr = v["contenuto"], v["reel"]
            motivi_c = [v.get("giudizio_contenuto") and f"Giudizio: {v['giudizio_contenuto']}"] + v.get("motivi", [])
            motivi_r = [v.get("giudizio_reel") and f"Giudizio: {v['giudizio_reel']}"]
            sugg = v.get("modifiche", [])
            R.cambia(i, "in produzione", "corretto il 16/12 (regia)"); R.cambia(i, "da valutare", "montaggio nuovo pronto")
        else:
            rv = json.load(open(f"innesto/revisioni/{i}.json"))
            vc, vr = rv["contenuto"]["voto"], rv["reel"]["voto"]
            motivi_c = rv["contenuto"].get("motivi", []); motivi_r = rv["reel"].get("motivi", [])
            sugg = [m["cosa"] for x in (rv["contenuto"], rv["reel"]) for m in x.get("modifiche", [])]
            R.cambia(i, "da valutare", "16/12: verificato il fatto segnalato dal revisore, era giusto")
        R.cambia(i, "materiali", "16/12: pronto per la coda"); R.cambia(i, "da confermare", "in coda (regia, 16/12)")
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
              "inserito": time.strftime("%Y-%m-%d %H:%M"), "origine": "regia 16/12: scorta per i giorni vuoti del Piano",
              "lancio": f"Copre {g['giorno']}",
              "lancio_ord": int(iso(g["giorno"]).strftime("%Y%m%d"))}
        nuovi.append(it)
        g["slot"] = {"id": i, "rubrica": r["rubrica"], "rubrica_nome": NOMI[r["rubrica"]], "titolo": r.get("titolo") or i,
                     "formato": "reel", "livello": "da confermare", "stato_reel": "da confermare",
                     "nota": "in coda per Riccardo (regia, 16/12)" + (" · sotto soglia" if nota.startswith("⚠") else "")}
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
