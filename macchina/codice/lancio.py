"""Piano di lancio: per ogni account i primi 4 giorni del calendario (2 reel e 2 caroselli).
lun 30/11 reel Il Quizzone · mar 1/12 carosello Chi era? · mer 2/12 reel Dipinto qui · gio 3/12 carosello Il weekend (non c'è: riserva).
Regole: quelle del calendario (riserva: prima i quiz; mai la stessa rubrica due giorni di fila; reel e carosello della
stessa storia a non meno di 35 giorni, quindi nel lancio mai la stessa storia due volte).
Caroselli: esistono solo quelli consegnati il 16 novembre (claude/caroselli-ripartenza.md) e valgono solo se il reel
di origine passa oggi (confermato o da confermare)."""
import json, sys
sys.path.insert(0, "codice")
import registro as reg

ACCOUNT = ["prati", "trieste-salario", "montesacro", "pietralata", "centocelle", "torre-angela", "cinecitta", "garbatella",
           "torrino", "ostia", "marconi", "monteverde", "aurelio", "primavalle", "cassia"]
ESCLUSI_CAROSELLO = {"chi-era-torre-angela-4", "quiz-quizzone-cinecitta-1", "quiz-una-e-falsa-monteverde-1",
                     "vip-cassia-alberto-burri", "vip-cassia-roberta-serdoz", "vip-cassia-amedeo-velitti"}
EVITA_NEL_LANCIO = {"dipinto-qui-prati-ponte-regina-margherita": "bocciato il 16 novembre per la foto sbagliata",
                    "dipinto-qui-centocelle-chiesa-dio-padre-misericordioso": "da riascoltare con l'audio rifatto"}
PASSA = ("confermato", "da confermare")

def d_ufficio(r):
    """Approvato da Riccardo, manca solo la correzione dell'apertura (la faccio io con il codice dei quiz)."""
    return r["stato"] == "da modificare" and r.get("riapprovazione") is False

def carosello(r):
    """Esiste un carosello consegnato per questo reel? 'sì', 'probabile' o None."""
    i, rub = r["id"], r["rubrica"]
    if i in ESCLUSI_CAROSELLO: return None
    if rub == "chi-era" and i.rsplit("-", 1)[1] in ("3", "4"): return "sì"
    if rub in ("il-quizzone", "una-e-falsa") and i.endswith("-1"): return "sì"
    if rub in ("vip-del-quartiere", "scritto-qui"): return "probabile"   # 110 su 129 VIP, 60 su 77 Scritto qui
    return None

def punti(r):
    v = r.get("voti") or {}
    return (r["stato"] == "confermato", v.get("contenuto", 0) + v.get("reel", 0), v.get("contenuto", 0))
# a parità, il Dipinto del lunedì deve lasciare il migliore al mercoledì: si sceglie il mercoledì prima del lunedì

def migliore(righe, usate, vietate_rub=()):
    c = [r for r in righe if reg.storia_di(r["id"]) not in usate and r["rubrica"] not in vietate_rub
         and r["id"] not in EVITA_NEL_LANCIO]
    return max(c, key=punti) if c else None

def piano(R):
    out = {}
    for a in ACCOUNT:
        righe = [r for r in R.righe.values() if r["account"] == a and r["stato"] in PASSA and r.get("formato", "reel") == "reel"]
        uff = [r for r in R.righe.values() if r["account"] == a and d_ufficio(r)]
        car = [r for r in righe if carosello(r)]
        usate, slot = set(), {}
        def prendi(nome, scelta, formato, nota=""):
            if scelta:
                usate.add(reg.storia_di(scelta["id"]))
                slot[nome] = {"id": scelta["id"], "rubrica": scelta["rubrica"], "titolo": scelta.get("titolo"), "formato": formato,
                              "stato_reel": "correzione d'ufficio" if d_ufficio(scelta) else scelta["stato"], "voti": scelta.get("voti"),
                              "carosello": carosello(scelta) if formato == "carosello" else None, "nota": nota}
            else:
                slot[nome] = None
        # caroselli prima (sono pochi)
        ce = [r for r in car if r["rubrica"] == "chi-era" and carosello(r) == "sì"]
        s = migliore(ce, usate)
        prendi("mar", s, "carosello", "" if s else "")
        if not slot["mar"]:
            quiz = [r for r in car if r["rubrica"] in ("il-quizzone", "una-e-falsa")]
            s = migliore(quiz, usate) or migliore([r for r in car if r["rubrica"] == "scritto-qui"], usate) \
                or migliore([r for r in car if r["rubrica"] == "vip-del-quartiere"], usate)
            prendi("mar", s, "carosello", "riserva: Chi era? senza carosello valido")
        vietate = {slot["mar"]["rubrica"]} if slot["mar"] else set()
        quiz = [r for r in car if r["rubrica"] in ("il-quizzone", "una-e-falsa")]
        s = migliore(quiz, usate) or migliore([r for r in car if r["rubrica"] == "scritto-qui"], usate) \
            or migliore([r for r in car if r["rubrica"] == "chi-era" and carosello(r) == "sì"], usate)
        prendi("gio", s, "carosello", "riserva: Il weekend non c'è ancora")
        # reel: prima il mercoledì (Dipinto qui), poi il lunedì
        prendi("mer", migliore([r for r in righe if r["rubrica"] == "dipinto-qui"], usate), "reel")
        s = migliore([r for r in righe if r["rubrica"] == "il-quizzone"], usate) \
            or migliore([r for r in uff if r["rubrica"] == "il-quizzone"], usate)
        nota = ""
        if not s:
            vietate = {"chi-era"} | ({slot["mar"]["rubrica"]} if slot["mar"] else set())
            s = migliore([r for r in righe if r["rubrica"] == "una-e-falsa"], usate, vietate) \
                or migliore([r for r in uff if r["rubrica"] == "una-e-falsa"], usate, vietate) \
                or migliore([r for r in righe if r["rubrica"] in ("scritto-qui", "vip-del-quartiere")], usate, vietate) \
                or migliore([r for r in righe if r["rubrica"] == "dipinto-qui"], usate, vietate)
            nota = "riserva: nessun Quizzone pronto"
        prendi("lun", s, "reel", nota)
        # riserve: due reel in più, per i giorni dopo (ven VIP, sab Una è falsa, dom Scritto qui)
        extra = sorted([r for r in righe if reg.storia_di(r["id"]) not in usate and r["id"] not in EVITA_NEL_LANCIO],
                       key=punti, reverse=True)
        out[a] = {"slot": slot, "riserve": [{"id": r["id"], "rubrica": r["rubrica"], "stato": r["stato"]} for r in extra[:3]]}
    return out

if __name__ == "__main__":
    P = piano(reg.Registro())
    json.dump(P, open("lavoro/lancio.json", "w"), ensure_ascii=False, indent=1)
    sig = {"confermato": "✓", "da confermare": "?", "correzione d'ufficio": "U"}
    for a, p in P.items():
        riga = []
        for g in ("lun", "mar", "mer", "gio"):
            s = p["slot"][g]
            riga.append(f"{g}: " + (f"{sig[s['stato_reel']]}{s['id']}" + (f" [car {s['carosello']}]" if s['carosello'] else "") if s else "MANCA"))
        print(a.ljust(16), " | ".join(riga))
