"""Riempie le caselle «manca» del Piano (coda/lancio.json) con i contenuti approvati da Riccardo che non hanno ancora un giorno.
13/12 sera: le 35 approvazioni dei contenuti messi in cima alla coda. Non sposta i giorni già assegnati (molti sono già nel pacco).
Regole come piano3.py: in ordine di data; prima la rubrica del giorno (lunedì: l'uno o l'altro quiz), poi una riserva
mai uguale alla rubrica del giorno prima o dopo (e, se si può, non nei 2 giorni prima o dopo); temi uguali ad almeno 10 giorni.
Uso: python3 codice/piano4.py lavoro/decisioni-13dic-sera.json"""
import json, sys, datetime as dt, collections
sys.path.insert(0, "codice")
from piano3 import rubrica_tipo, RUB_ID, NOMI, PAGINE

TEMI = {  # tema → contenuti; le date già fissate si leggono dal Piano
    "felice": ["chi-era-centocelle-1", "quiz-quizzone-centocelle-2", "dipinto-qui-centocelle-san-felice-da-cantalice"],
    "aeroporto": ["dipinto-qui-centocelle-parco-archeologico", "perche-centocelle-01", "perche-centocelle-02", "chi-era-centocelle-5"],
    "ostia-antica": ["dipinto-qui-ostia-antica-decumano-massimo", "vip-ostia-guido-calza", "perche-ostia-03"],
    "anco-marzio": ["chi-era-ostia-1", "dipinto-qui-ostia-villini-anco-marzio", "quiz-una-e-falsa-ostia-1"],
    "lungomare": ["dipinto-qui-ostia-pontile", "perche-ostia-01", "quiz-quizzone-ostia-1"],
    "fusano": ["dipinto-qui-ostia-via-severiana", "perche-ostia-02", "quiz-quizzone-ostia-4"],
    "giulio": ["quiz-una-e-falsa-ostia-1", "chi-era-ostia-2", "dipinto-qui-ostia-castello-di-giulio-ii"],
    "sempione": ["chi-era-montesacro-6", "dipinto-qui-montesacro-piazza-sempione", "quiz-quizzone-montesacro-3"],
    "gianicolo": ["dipinto-qui-monteverde-monumento-a-garibaldi", "chi-era-monteverde-4", "quiz-quizzone-monteverde-2", "quiz-una-e-falsa-monteverde-4"],
    "villa-sciarra": ["dipinto-qui-monteverde-fontana-villa-sciarra", "perche-monteverde-02", "quiz-una-e-falsa-monteverde-3"],
    "pasolini": ["scritto-qui-monteverde-01-ragazzi-di-vita", "scritto-qui-monteverde-04-il-forlanini", "quiz-una-e-falsa-monteverde-4"],
}
GIA_USCITI = {"quiz-quizzone-ostia-1": "2026-12-07", "quiz-quizzone-ostia-4": "2026-12-10", "dipinto-qui-ostia-castello-di-giulio-ii": "2026-12-09",
              "quiz-quizzone-montesacro-3": "2026-12-07", "quiz-una-e-falsa-monteverde-3": "2026-12-05", "scritto-qui-monteverde-04-il-forlanini": "2026-12-13"}
TEMA_DI = collections.defaultdict(list)  # un contenuto può avere più temi
for t_, v in TEMI.items():
    for i in v: TEMA_DI[i].append(t_)

def iso(gg):
    d_, m_ = (int(x) for x in gg.split()[1].split("/")); return dt.date(2026 if m_ in (11, 12) else 2027, m_, d_)

def main():
    nuovi = list(json.load(open(sys.argv[1])))
    R = json.load(open("registro/registro.json")); L = json.load(open("coda/lancio.json"))
    date_temi = collections.defaultdict(list)
    for i, d in GIA_USCITI.items():
        for t_ in TEMA_DI[i]: date_temi[t_].append(dt.date.fromisoformat(d))
    for acc in PAGINE:
        for g in L[acc]["giorni"]:
            i = (g.get("slot") or {}).get("id")
            for t_ in TEMA_DI.get(i, []): date_temi[t_].append(iso(g["giorno"]))
    def tema_ok(i, d):
        return all(abs((d - x).days) >= 10 for t_ in TEMA_DI.get(i, []) for x in date_temi[t_])
    messi, restano = [], []
    for acc in PAGINE:
        giorni = [g for g in L[acc]["giorni"] if iso(g["giorno"]) >= dt.date(2026, 12, 14)]
        scorta = [R[i] for i in nuovi if R[i]["account"] == acc and R[i]["stato"] == "confermato"]
        def rub(x):
            if x is None: return None
            if x.get("chiusa"): return "calcio" if "calcio" in (x.get("manca") or "") else "pacco"
            return (x.get("slot") or {}).get("rubrica")
        for k, g in enumerate(giorni):
            if g.get("chiusa") or (g.get("slot") or {}).get("id") or not scorta: continue
            d = iso(g["giorno"])
            want = RUB_ID.get(rubrica_tipo(d)); alt = {"una-e-falsa": "il-quizzone", "il-quizzone": "una-e-falsa"}.get(want)
            vicini = {rub(giorni[k + j]) for j in (-1, 1) if 0 <= k + j < len(giorni)}
            if k == 0: vicini.add(rub(next((x for x in L[acc]["giorni"] if iso(x["giorno"]) == d - dt.timedelta(days=1)), None)))
            vicini2 = {rub(giorni[k + j]) for j in (-2, -1, 1, 2) if 0 <= k + j < len(giorni)}
            c = [r for r in scorta if r["rubrica"] in (want, alt) and r["rubrica"] not in vicini and tema_ok(r["id"], d)]
            c.sort(key=lambda r: r["rubrica"] != want)
            nota = "approvato da Riccardo il 13/12 sera"
            if not c:
                quante = collections.Counter(r["rubrica"] for r in scorta)
                c = [r for r in scorta if r["rubrica"] not in vicini and tema_ok(r["id"], d)]
                c.sort(key=lambda r: (r["rubrica"] in vicini2, -quante[r["rubrica"]]))
                nota += "; riserva al posto di " + rubrica_tipo(d)
            if not c: continue
            r = c[0]; scorta.remove(r)
            for t_ in TEMA_DI.get(r["id"], []): date_temi[t_].append(d)
            g["slot"] = {"id": r["id"], "rubrica": r["rubrica"], "rubrica_nome": NOMI[r["rubrica"]], "titolo": r.get("titolo") or r["id"],
                         "formato": r["formato"], "livello": "confermato", "stato_reel": "confermato", "nota": nota}
            g["manca"] = None
            messi.append((acc, g["giorno"], r["id"]))
        restano += [(acc, r["id"]) for r in scorta]
    json.dump(L, open("coda/lancio.json", "w"), ensure_ascii=False, indent=1)
    for m in messi: print("messo", *m)
    for m in restano: print("resta", *m)

if __name__ == "__main__":
    main()
