"""Piano sempre avanti: allunga il Piano (coda/lancio.json della pagina-coda) fino a una data e aggiunge la seconda uscita
dei giorni del calcio. Scritto dalla regia il 18/12: il Piano finiva il 10/1, ma l'officina lavora su 28 giorni.

  python3 strumenti/piano_avanti.py --piano lancio.json [--fino AAAA-MM-GG] [--regole stato/regole.json] [--prova]

- Giorni nuovi dalla settimana tipo di stato/regole.json (lun quiz alterni dal 14/12, mar La schedina, mer Chi era?,
  gio Il weekend, ven Tutti al campo, sab VIP, dom Dipinto qui / Scritto qui alterni); calcio «chiuso» (lo prepara la chat
  del calcio) tranne i giorni in calcio.senza_calcio, che vanno alla scorta.
- Dalla data calcio.doppia_uscita_dal (8/1), nei giorni del calcio una seconda casella (decisione di Riccardo del 17/12):
  il venerdì Chi era? alle 13:00 (una pagina ogni 5 minuti), il martedì l'altro quiz rispetto al lunedì, all'ora solita.
  La seconda casella ha "seconda": true e "ora" (l'ora della pagina): pacco.py e in_coda.py la leggono.
- Non tocca i giorni che ci sono già. Si può rilanciare: aggiunge solo quello che manca.
Pagine: le 6 online (quelle con "online_dal" e con giorni già nel Piano). Default di --fino: oggi + 42 giorni.
"""
import argparse
import datetime as dt
import json
import os

PAGINE = ["prati", "ostia", "monteverde", "garbatella", "centocelle", "montesacro"]
GG = ["lun", "mar", "mer", "gio", "ven", "sab", "dom"]
MANCA = "manca: nessun contenuto approvato e mai uscito per questa pagina"
MANCA_WEEKEND = "manca: Il weekend non è in produzione e la scorta approvata è finita"
CALCIO = "lo prepara la chat del calcio"
BASE = dt.date(2026, 12, 14)          # settimana 0: lunedì Una è falsa, domenica Dipinto qui (regia, sezione 6)
ALTERNI = {0: ("Una è falsa", "Il Quizzone"), 6: ("Dipinto qui", "Scritto qui")}
FISSI = {1: "La schedina del quartiere", 2: "Chi era?", 3: "Il weekend", 4: "Tutti al campo", 5: "I VIP del quartiere"}


def iso(giorno):
    d, m = (int(x) for x in giorno.split()[1].split("/"))
    return dt.date(2026 if m in (11, 12) else 2027, m, d)


def nome(d):
    return f"{GG[d.weekday()]} {d.day}/{d.month}"


def rubrica(d):
    w = d.weekday()
    if w in ALTERNI:
        return ALTERNI[w][((d - BASE).days // 7) % 2]
    return FISSI[w]


def ora(acc, base_h, base_m=0):
    i = PAGINE.index(acc)
    t = base_h * 60 + base_m + 5 * i
    return f"{t // 60:02d}:{t % 60:02d}"


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--piano", required=True)
    a.add_argument("--regole", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "stato", "regole.json"))
    a.add_argument("--fino", default=(dt.date.today() + dt.timedelta(days=42)).isoformat())
    a.add_argument("--prova", action="store_true", help="non scrive: dice solo che cosa aggiungerebbe")
    x = a.parse_args()
    L = json.load(open(x.piano))
    R = json.load(open(x.regole))
    fino = dt.date.fromisoformat(x.fino)
    senza = {dt.date.fromisoformat(s) for s in R["calcio"]["senza_calcio"]}
    doppia = dt.date.fromisoformat(R["calcio"]["doppia_uscita_dal"])
    nuovi, seconde = 0, 0
    for acc in PAGINE:
        giorni = L[acc]["giorni"]
        ultimo = max(iso(g["giorno"]) for g in giorni)
        d = ultimo + dt.timedelta(days=1)
        while d <= fino:
            rub = rubrica(d)
            g = {"giorno": nome(d), "formato": "reel", "rubrica_giorno": rub, "slot": None, "manca": MANCA}
            if rub in ("La schedina del quartiere", "Tutti al campo"):
                if d in senza:
                    g["rubrica_giorno"] = "scorta (niente calcio)"
                else:
                    g["manca"], g["chiusa"] = CALCIO, True
            elif rub == "Il weekend":
                g["manca"] = MANCA_WEEKEND
            giorni.append(g)
            nuovi += 1
            d += dt.timedelta(days=1)
        # seconda uscita nei giorni del calcio (dall'8/1)
        out = []
        for g in giorni:
            out.append(g)
            d = iso(g["giorno"])
            if not (g.get("chiusa") and g["rubrica_giorno"] in ("La schedina del quartiere", "Tutti al campo") and d >= doppia):
                continue
            if any(h.get("seconda") and iso(h["giorno"]) == d for h in giorni):
                continue
            if d.weekday() == 4:
                s = {"giorno": g["giorno"], "formato": "reel", "rubrica_giorno": "Chi era?", "slot": None, "manca": MANCA,
                     "seconda": True, "ora": ora(acc, 13), "nota": "seconda uscita del venerdì del calcio, alle 13:00 (regole: chi_era)"}
            elif d.weekday() == 1:
                lun = rubrica(d - dt.timedelta(days=1))
                altro = "Il Quizzone" if lun == "Una è falsa" else "Una è falsa"
                s = {"giorno": g["giorno"], "formato": "reel", "rubrica_giorno": altro, "slot": None, "manca": MANCA,
                     "seconda": True, "ora": ora(acc, 18, 30), "nota": "seconda uscita del martedì del calcio: l'altro quiz (regole: calcio.riserva)"}
            else:
                continue
            out.append(s)
            seconde += 1
        L[acc]["giorni"] = out
    print(f"{nuovi} giorni nuovi, {seconde} seconde uscite, fino al {fino.isoformat()}")
    if not x.prova:
        json.dump(L, open(x.piano, "w"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
