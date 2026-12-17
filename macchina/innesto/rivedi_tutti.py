"""I due revisori su tutti i reel dell'inventario che hanno già le misure (prima i quiz).
Salta i 19 quiz già nel registro (decisi da Riccardo nella coda). Riprende da dove si è fermato.
Spesa: si ferma da solo al tetto TETTO_EUR (revisori.py), contato su lavoro/spesa.json."""
import json, os, re, sys, time
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, "/home/claude/macchina/codice")
os.chdir("/home/claude/macchina")
import revisori, regole, yaml

INV = json.load(open("innesto/inventario.json"))
MIS = "innesto/misure"
OUT = "innesto/revisioni"
os.makedirs(OUT, exist_ok=True)
ACC = yaml.safe_load(open("dati/account.yaml"))
GIA = set(json.load(open("registro/registro.json")))
QD = {r["id"]: r for r in json.load(open("dati/quiz-data.json"))["reels"]}
ORDINE = {"il-quizzone": 0, "una-e-falsa": 0, "chi-era": 1, "vip-del-quartiere": 2, "scritto-qui": 3, "dipinto-qui": 4}


def titoli(r):
    if r["id"] in QD:
        q = QD[r["id"]]
        bugia = None
        m = re.search(r"la bugia è la (\d)", q.get("sub", ""))
        if m:
            parti = q["title"].split(" · ")
            n = int(m.group(1))
            bugia = parti[n - 1] if 0 < n <= len(parti) else None
        return q["title"], q.get("sub", ""), bugia
    nome = os.path.splitext(os.path.basename(r["file"]))[0]
    nome = re.sub(r"^chi era - ", "", nome, flags=re.I).replace("-1080p", "")
    bugia = "la frase che il reel stesso rivela come bugia alla fine" if r["rubrica"] == "una-e-falsa" else None
    return nome.replace("-", " ") if "-" in nome and " " not in nome else nome, "", bugia


def uno(r):
    dst = f"{OUT}/{r['id']}.json"
    m = json.load(open(f"{MIS}/{r['id']}.json"))
    rub = revisori.carica_rubrica(r["rubrica"])
    acc = ACC[r["account"]]
    tit, sub, bugia = titoli(r)
    voce = " ".join(s["t"] for s in m["voce"]["segmenti"]).strip()
    with ThreadPoolExecutor(2) as ex:
        fc = ex.submit(revisori.rivedi_contenuto, rub, acc["nome"], tit, sub, voce or "(reel senza voce)", "",
                       None, acc.get("zone"), bugia=bugia, trascrizione=True)
        fr = ex.submit(revisori.rivedi_reel, rub, acc["nome"], r["file"], m,
                       apertura=acc["apertura"] if acc.get("con_quartiere") else None)
        rc, rr = fc.result(), fr.result()
    blocchi = []
    if m["regola_nomi"]["ok"] is False:
        blocchi.append(m["regola_nomi"]["perche"])
    blocchi += regole.blocchi_dai_fatti(rc)
    esito, motivi = regole.esito(rc["voto"], rr["voto"], 0, blocchi)
    out = {"id": r["id"], "rubrica": r["rubrica"], "account": r["account"], "file": r["file"], "titolo": tit,
           "contenuto": rc, "reel": rr, "blocchi": blocchi, "esito": esito, "motivi": motivi,
           "avvisi_codice": m["avvisi"], "quando": time.strftime("%Y-%m-%d %H:%M")}
    json.dump(out, open(dst, "w"), ensure_ascii=False, indent=1)
    return out


if __name__ == "__main__":
    todo = sorted([r for r in INV if r["id"] not in GIA], key=lambda r: (ORDINE[r["rubrica"]], r["id"]))
    while True:
        pronti = [r for r in todo if os.path.exists(f"{MIS}/{r['id']}.json") and not os.path.exists(f"{OUT}/{r['id']}.json")]
        resto = [r for r in todo if not os.path.exists(f"{OUT}/{r['id']}.json")]
        if not resto:
            break
        if not pronti:
            time.sleep(20); continue
        for r in pronti[:6]:
            try:
                o = uno(r)
                print(f"{time.strftime('%H:%M:%S')} {r['id']} contenuto {o['contenuto']['voto']} reel {o['reel']['voto']}"
                      f" → {o['esito']}{' (blocco)' if o['blocchi'] else ''}", flush=True)
            except revisori.TettoSuperato as e:
                print("TETTO", e, flush=True); sys.exit(0)
            except Exception as e:
                print(f"{time.strftime('%H:%M:%S')} {r['id']} ERRORE {str(e)[:200]}", flush=True)
                time.sleep(5)
    print("FINE", flush=True)
