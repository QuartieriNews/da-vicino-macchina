"""Piano dal 15/12/2026 al 10/1/2027 per le 6 pagine online (istruzione della regia del 13/12, approvata da Riccardo).
Settimana tipo (regia, sezione 6): lun quiz (Una è falsa e Il Quizzone a settimane alterne), mar La schedina,
mer Chi era?, gio Il weekend, ven Tutti al campo, sab I VIP del quartiere, dom Dipinto qui / Scritto qui alterni.
- martedì e venerdì al calcio (chat del calcio), tranne 25/12, 29/12, 1/1 e 5/1, che vanno alla scorta;
- sabato 19/12 è già nel pacco; mercoledì 16, 23 e 30/12 «Perché…?» (scelta di Riccardo del 10/12);
- prima la scorta approvata (confermato, mai uscita, storia mai usata) sul giorno della sua rubrica,
  poi quella che avanza sui giorni rimasti, in ordine di data (riserva), mai la stessa rubrica del giorno prima;
- dove non c'è niente: slot vuoto con «manca».
Scrive coda/lancio.json (aggiunge i giorni, non tocca quelli prima del 15/12) e lavoro/piano3.json."""
import json, sys, datetime as dt, collections
sys.path.insert(0, "codice")
import registro as reg

PAGINE = ["prati", "ostia", "monteverde", "garbatella", "centocelle", "montesacro"]
GG = ["lun", "mar", "mer", "gio", "ven", "sab", "dom"]
NOMI = {"chi-era": "Chi era?", "dipinto-qui": "Dipinto qui", "scritto-qui": "Scritto qui", "vip-del-quartiere": "I VIP del quartiere",
        "il-quizzone": "Il Quizzone", "una-e-falsa": "Una è falsa", "il-weekend": "Il weekend", "perche": "Perché…?"}
SCORTA = {"2026-12-25", "2026-12-29", "2027-01-01", "2027-01-05"}
PERCHE = {  # 16/12 le puntate senza errori; 23 e 30/12 le altre, dopo le correzioni della revisione del 7/12
    "2026-12-16": {"prati": 1, "ostia": 1, "monteverde": 2, "garbatella": 3, "centocelle": 3, "montesacro": 1},
    "2026-12-23": {"prati": 2, "ostia": 2, "monteverde": 3, "garbatella": 2, "centocelle": 1, "montesacro": 3},
    "2026-12-30": {"prati": 3, "ostia": 3, "monteverde": 1, "garbatella": 1, "centocelle": 2, "montesacro": 2},
}
DA_CORREGGERE = {("prati", 2): "«conosco» al posto di «conoscono»", ("prati", 3): "data sbagliata del tram 19 (voce, timbro, didascalia)",
                 ("ostia", 3): "«la più antica d'Occidente» e il I secolo sono discussi; l'iscrizione viene da una necropoli",
                 ("monteverde", 1): "la voce dice 1940, la scritta 1945", ("garbatella", 1): "la scritta d'apertura dice «è fermo»",
                 ("centocelle", 1): "testata vecchia, fonti e didascalia mancanti", ("centocelle", 2): "«l'aerto», «coprire» e il 1923 contro il 1909"}
TITOLI_PERCHE = json.load(open("lavoro/perche-titoli.json"))
# stesso tema in rubriche diverse: almeno 10 giorni fra l'uno e l'altro (date già fissate comprese)
TEMI = {"chi-era-garbatella-3": "adautto", "quiz-una-e-falsa-garbatella-3": "adautto",
        "quiz-quizzone-centocelle-3": "gordiani", "dipinto-qui-centocelle-villa-gordiani": "gordiani",
        "chi-era-centocelle-5": "aeroporto", "perche-centocelle-01": "aeroporto", "perche-centocelle-02": "aeroporto",
        "dipinto-qui-monteverde-san-pancrazio": "pancrazio"}
DATE_TEMI = {"adautto": ["2026-12-14"], "aeroporto": ["2026-12-23", "2026-12-30"], "pancrazio": ["2026-12-04", "2026-12-08"], "gordiani": []}
def tema_ok(i, iso):
    t = TEMI.get(i)
    return not t or all(abs((dt.date.fromisoformat(iso) - dt.date.fromisoformat(x)).days) >= 10 for x in DATE_TEMI[t])

def rubrica_tipo(d):
    """Rubrica della settimana tipo; 0 = settimana del 14/12."""
    giro = (d - dt.date(2026, 12, 14)).days // 7
    w = d.weekday()
    return [("Una è falsa", "Il Quizzone")[giro % 2], "La schedina del quartiere", "Chi era?", "Il weekend", "Tutti al campo",
            "I VIP del quartiere", ("Dipinto qui", "Scritto qui")[giro % 2]][w]

RUB_ID = {"Una è falsa": "una-e-falsa", "Il Quizzone": "il-quizzone", "Chi era?": "chi-era", "Dipinto qui": "dipinto-qui",
          "Scritto qui": "scritto-qui", "I VIP del quartiere": "vip-del-quartiere"}

def main():
    R = json.load(open("registro/registro.json"))
    L = json.load(open("coda/lancio.json"))
    U = json.load(open("/home/claude/uscite-repo/uscite.json"))
    usciti = json.load(open("/home/claude/pacco/usciti.json"))
    usate = {reg.storia_di(i) for i in usciti} | {reg.storia_di(u["id"]) for u in U if u["data"] <= "2026-12-14" or u["data"] == "2026-12-19"}
    def iso(gg):
        d_, m_ = (int(x) for x in gg.split()[1].split("/")); return f"{2026 if m_ in (11, 12) else 2027}-{m_:02d}-{d_:02d}"
    for acc in PAGINE:  # usciti o in uscita dal Piano: 1-14/12, tranne l'11/12 (passato al 19/12); il 30/11 non è uscito niente
        for g in L[acc]["giorni"]:
            if (g.get("slot") or {}).get("id") and "2026-12-01" <= iso(g["giorno"]) <= "2026-12-14" and iso(g["giorno"]) != "2026-12-11":
                usate.add(reg.storia_di(g["slot"]["id"]))
    def punti(r):
        v = r.get("voti") or {}
        return (r["formato"] == "reel", v.get("contenuto", 0) + v.get("reel", 0), v.get("contenuto", 0))
    piano, rapporto = {}, {}
    for acc in PAGINE:
        scorta = sorted([r for i, r in R.items() if r.get("account") == acc and r["stato"] == "confermato"
                         and reg.storia_di(i) not in usate], key=punti, reverse=True)
        visti, s2 = set(), []
        for r in scorta:  # una sola voce per storia: il reel prima del carosello
            if reg.storia_di(r["id"]) in visti: continue
            visti.add(reg.storia_di(r["id"])); s2.append(r)
        scorta = s2
        giorni = []
        d = dt.date(2026, 12, 15)
        while d <= dt.date(2027, 1, 10):
            iso = d.isoformat(); etichetta = f"{GG[d.weekday()]} {d.day}/{d.month}"
            rub = rubrica_tipo(d)
            g = {"giorno": etichetta, "data": iso, "formato": "reel", "rubrica_giorno": rub, "slot": None, "manca": None}
            if iso == "2026-12-19":
                g.update(chiusa=True, manca="già nel pacco (i post dell'11/12)")
            elif rub in ("La schedina del quartiere", "Tutti al campo") and iso not in SCORTA:
                g.update(chiusa=True, manca="lo prepara la chat del calcio")
            elif iso in PERCHE:
                n = PERCHE[iso][acc]; pid = f"perche-{acc}-{n:02d}"
                nota = "file da caricare (zip della chat di «Perché…?»)"
                if (acc, n) in DA_CORREGGERE: nota += "; prima da correggere: " + DA_CORREGGERE[(acc, n)]
                g.update(rubrica_giorno="Perché…?", slot={"id": pid, "rubrica": "perche", "rubrica_nome": "Perché…?",
                         "titolo": TITOLI_PERCHE.get(pid, pid), "formato": "reel", "livello": "da approvare", "stato_reel": "da approvare", "nota": nota})
            elif iso in SCORTA:
                g["rubrica_giorno"] = "scorta (niente calcio)"
            giorni.append(g)
            d += dt.timedelta(days=1)
        # in ordine di data, per coprire i giorni di fila: prima la scorta della rubrica del giorno (per il lunedì
        # anche l'altro quiz); se non c'è, la rubrica con più scorta, mai la stessa del giorno prima o dopo (riserva)
        def rub_di(x): return ((x or {}).get("slot") or {}).get("rubrica") or ("calcio" if (x or {}).get("chiusa") else None)
        def metti(g, r, nota):
            scorta.remove(r)
            if TEMI.get(r["id"]): DATE_TEMI[TEMI[r["id"]]].append(g["data"])
            g["slot"] = {"id": r["id"], "rubrica": r["rubrica"], "rubrica_nome": NOMI[r["rubrica"]], "titolo": r.get("titolo") or r["id"],
                         "formato": r["formato"], "livello": "confermato", "stato_reel": "confermato", "nota": nota}
        for k, g in enumerate(giorni):
            if g.get("chiusa") or g["slot"] or not scorta: continue
            want = RUB_ID.get(g["rubrica_giorno"])
            alt = {"una-e-falsa": "il-quizzone", "il-quizzone": "una-e-falsa"}.get(want)
            c = [r for r in scorta if r["rubrica"] in (want, alt) and r["formato"] == "reel" and tema_ok(r["id"], g["data"])]
            c.sort(key=lambda r: r["rubrica"] != want)
            if c:
                metti(g, c[0], "scorta approvata"); continue
            vicini = {rub_di(giorni[k - 1]) if k else None, rub_di(giorni[k + 1]) if k + 1 < len(giorni) else None}
            quante = collections.Counter(r["rubrica"] for r in scorta)
            def prossimo(rub):  # fra quanti giorni c'è il giorno di quella rubrica ancora libero (lontano = meglio usarla ora)
                for j in range(k + 1, len(giorni)):
                    x = giorni[j]
                    if x.get("chiusa") or x["slot"]: continue
                    w = RUB_ID.get(x["rubrica_giorno"])
                    if rub == w or {rub, w} == {"una-e-falsa", "il-quizzone"}: return j - k
                return 99
            c = [r for r in scorta if r["rubrica"] not in vicini and tema_ok(r["id"], g["data"])]
            if c:
                c.sort(key=lambda r: (-prossimo(r["rubrica"]), -quante[r["rubrica"]], -punti(r)[1]))
                metti(g, c[0], "riserva al posto di " + g["rubrica_giorno"] + " (scorta approvata)")
        for g in giorni:
            if not g.get("chiusa") and not g["slot"]:
                g["manca"] = ("manca: Il weekend non è in produzione e la scorta approvata è finita" if g["rubrica_giorno"] == "Il weekend"
                              else "manca: nessun contenuto approvato e mai uscito per questa pagina")
        piano[acc] = giorni
        rapporto[acc] = {"avanzo": [r["id"] for r in scorta]}
    # nel lancio.json: via i giorni dal 15/12 in poi (se ci sono), poi i nuovi
    for acc in PAGINE:
        vecchi = [g for g in L[acc]["giorni"] if not any(g["giorno"] == x["giorno"] for x in piano[acc])]
        L[acc]["giorni"] = vecchi + [{k: v for k, v in g.items() if k != "data"} for g in piano[acc]]
    json.dump(L, open("coda/lancio.json", "w"), ensure_ascii=False, indent=1)
    json.dump({"piano": piano, "rapporto": rapporto}, open("lavoro/piano3.json", "w"), ensure_ascii=False, indent=1)
    for acc in PAGINE:
        print("=====", acc, "avanzo:", rapporto[acc]["avanzo"])
        for g in piano[acc]:
            s = g["slot"] or {}
            print(f"  {g['giorno']:9s} {g['rubrica_giorno'][:22]:22s} | {'CHIUSA ' + (g['manca'] or '') if g.get('chiusa') else (s.get('id') or g['manca'])}")

if __name__ == "__main__":
    main()
