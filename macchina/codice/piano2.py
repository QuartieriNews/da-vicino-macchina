"""Piano delle prime due settimane (30/11-13/12): per ogni account 14 post secondo il calendario.
Livelli dei candidati (più basso = meglio):
 reel: 0 confermato, 1 da confermare, 2 correzione d'ufficio (approvato, manca l'apertura), 3 fermo solo per la regola dei nomi
 carosello: 0 storia con contenuto valido e carosello già fatto il 16/11 (zip), 1 storia valida da produrre
Carosello valido = contenuto ≥ 6,5, nessun fatto da verificare, nessuna nota di Riccardo sul contenuto.
Il weekend: sempre da produrre (eventi del fine settimana)."""
import datetime as dt, json, sys, collections
sys.path.insert(0, "codice")
import registro as reg, calendario as cal

ACCOUNT = ["prati", "trieste-salario", "montesacro", "pietralata", "centocelle", "torre-angela", "cinecitta", "garbatella",
           "torrino", "ostia", "marconi", "monteverde", "aurelio", "primavalle", "cassia"]
ZIP_NO = {"chi-era-torre-angela-4", "quiz-quizzone-cinecitta-1", "quiz-una-e-falsa-monteverde-1",
          "vip-cassia-alberto-burri", "vip-cassia-roberta-serdoz", "vip-cassia-amedeo-velitti"}
EVITA = {"dipinto-qui-prati-ponte-regina-margherita"}
PRODUCO = {"il-quizzone", "una-e-falsa", "dipinto-qui"}
# Il weekend del 12-13 dicembre: account con almeno due eventi trovati il 23 novembre (reel del 10 dicembre)
WEEKEND_B = {"prati", "trieste-salario", "centocelle", "garbatella", "torrino", "monteverde", "aurelio", "cassia"}   # caroselli che so fare da qui

def fatti(r): return any("fatto da verificare" in i.get("cosa", "") for i in r.get("istruzioni", []))
def nota_ric(r): return any(i.get("da") == "Riccardo" and "quartiere" not in i.get("cosa", "").lower() for i in r.get("istruzioni", []))
def solo_nomi(r):
    m = r["storico"][-1].get("motivo", "") if r.get("storico") else ""
    return r["stato"] == "da modificare" and "nome senza «quartiere»" in m and "fatto" not in m and "sotto" not in m
def v(r, k): return (r.get("voti") or {}).get(k, 0)

def livello_reel(r):
    if r["id"] in EVITA: return None
    if r["stato"] == "confermato": return 0
    if r["stato"] == "da confermare": return 1
    if r["stato"] == "da modificare" and r.get("riapprovazione") is False: return 2
    if solo_nomi(r) and v(r, "reel") >= 6.5 and v(r, "contenuto") >= 6.5: return 3
    return None

def zip_carosello(r):
    i, rub = r["id"], r["rubrica"]
    if i in ZIP_NO: return False
    if rub == "chi-era": return i.rsplit("-", 1)[1] in ("3", "4")
    if rub in ("il-quizzone", "una-e-falsa"): return i.endswith("-1")
    return rub in ("vip-del-quartiere", "scritto-qui")

def livello_car(r):
    if r.get("formato") == "carosello":   # carosello già prodotto (in coda o confermato)
        return -1 if r["stato"] in ("confermato", "da confermare") else None
    if r["id"] in EVITA or r["stato"] == "cestino" and v(r, "contenuto") < 6.5: return None
    if v(r, "contenuto") < 6.5 or fatti(r) or nota_ric(r): return None
    return 0 if zip_carosello(r) else 1

def piano(R, dal=dt.date(2026, 11, 30), giorni=14):
    imp = cal.impostazioni()
    date = [dal + dt.timedelta(d) for d in range(giorni)]
    out = {}
    for a in ACCOUNT:
        righe = [r for r in R.righe.values() if r["account"] == a]
        usate, slot = set(), {}
        giorni_info = [(d, *cal.formato(d, imp)) for d in date]
        def cand(rub, fmt):
            res = []
            for r in righe:
                if r["rubrica"] != rub or reg.storia_di(r["id"]) in usate: continue
                l = livello_reel(r) if fmt == "reel" else livello_car(r)
                if l is not None: res.append((l, -(v(r, "contenuto") + v(r, "reel")), r["id"], r))
            return sorted(res)
        # ordine: prima i caroselli (scarsi), poi i reel; dentro, in ordine di data
        ordine = sorted(range(giorni), key=lambda i: (giorni_info[i][2] != "carosello", i))
        for i in ordine:
            d, rub, fmt = giorni_info[i]
            if rub == "il-weekend":
                sab = (d + dt.timedelta(2)).isoformat()
                cid = f"il-weekend-{a}-{sab}-" + ("carosello" if fmt == "carosello" else "reel")
                if cid in R.righe or (fmt == "reel" and a in WEEKEND_B):
                    slot[i] = {"rubrica": rub, "formato": fmt, "id": cid, "livello": "prodotto" if cid in R.righe else "da produrre (eventi)"}
                    continue
                rub = None   # nessun evento sufficiente: riserva
            c = cand(rub, fmt) if rub else []
            riserva = None
            if not c:
                vicine = {giorni_info[j][1] for j in (i - 1, i + 1) if 0 <= j < giorni}
                for rr in ["il-quizzone", "una-e-falsa", "dipinto-qui", "scritto-qui", "chi-era", "vip-del-quartiere"]:
                    if rr in vicine or rr == rub or rr == giorni_info[i][1]: continue
                    c = cand(rr, fmt)
                    if c: riserva = rr; break
            if c:
                l, _, id_, r = c[0]
                usate.add(reg.storia_di(id_))
                if fmt == "reel":
                    lab = ["confermato", "da confermare", "correzione d'ufficio", "da correggere (apertura)"][l]
                elif l == -1:
                    lab = "prodotto"
                else:
                    lab = ("zip del 16/11" if l == 0 else ("da produrre" if r["rubrica"] in PRODUCO else "da produrre (rubrica senza motore)"))
                slot[i] = {"rubrica": r["rubrica"], "formato": fmt, "id": id_, "livello": lab, "riserva_di": rub if riserva else None}
            else:
                slot[i] = None
        out[a] = [dict(data=giorni_info[i][0].isoformat(), rubrica_giorno=giorni_info[i][1], formato=giorni_info[i][2], slot=slot[i]) for i in range(giorni)]
    return out

if __name__ == "__main__":
    P = piano(reg.Registro())
    json.dump(P, open("lavoro/piano-2-settimane.json", "w"), ensure_ascii=False, indent=1)
    c = collections.Counter()
    for a, gg in P.items():
        for g in gg:
            s = g["slot"]
            c[(g["formato"], s["rubrica"] if s else "-", s["livello"] if s else "MANCA")] += 1
    for k in sorted(c): print(k, c[k])
    print()
    for a, gg in P.items():
        print(a.ljust(16), " ".join(("·" if not g["slot"] else {"confermato":"C","da confermare":"q","correzione d'ufficio":"U","da correggere (apertura)":"A","zip del 16/11":"Z","da produrre":"P","da produrre (eventi)":"W","da produrre (rubrica senza motore)":"X","prodotto":"p"}[g["slot"]["livello"]]) for g in gg))
