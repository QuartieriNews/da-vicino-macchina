"""Porta i reel di «Il weekend» nella macchina: controlli gratuiti, i due revisori, anteprima e scheda nella coda,
riga nel registro. Uso: python3 innesto/weekend_in_coda.py <eventi.yaml> <sigla-uscita> <sabato> [acc...]
  es. python3 innesto/weekend_in_coda.py weekend/B.yaml 2026-12-10 2026-12-12"""
import json, os, sys, time, importlib.util
os.chdir("/home/claude/macchina")
sys.path.insert(0, "/home/claude/macchina/codice"); sys.path.insert(0, "/home/claude/macchina/caroselli"); sys.path.insert(0, "/home/claude/macchina/innesto")
os.environ.setdefault("WHISPER_MODELLO", "base")
import yaml, revisori, regole
import misura as MIS
import prepara_coda as PC
from fai_weekend import PREP

PC.NOMI["il-weekend"] = "Il weekend"
ACC = yaml.safe_load(open("dati/account.yaml"))
FONTI = {"060608": "060608 Turismo Roma (turismoroma.it)", "RomaToday": "RomaToday (romatoday.it/eventi)",
         "Facebook": "Facebook, pagina dell'evento dell'organizzatore"}


def uno(acc, ev, wk, sigla, sabato):
    rid = f"il-weekend-{acc}-{sabato}-reel"
    d = f"caroselli/out/il-weekend-reel-{sigla}/{acc}"
    r = {"id": rid, "rubrica": "il-weekend", "account": acc, "file": os.path.abspath(f"{d}/reel.mp4")}
    fm = f"innesto/misure/{rid}.json"
    if not os.path.exists(fm):
        m = MIS.misura(r); m["id"] = rid
        json.dump(m, open(fm, "w"), ensure_ascii=False, indent=1)
    m = json.load(open(fm))
    rub = revisori.carica_rubrica("il-weekend")
    a = ACC[acc]
    titolo = f"Il weekend {PREP[acc]}: {wk['giorni']} {wk['mese']}"
    sotto = " · ".join(e["titolo"].replace("«", "").replace("»", "") for e in ev)
    copione = " ".join(json.load(open(f"{d}/copione.json")))
    didascalia = open(f"{d}/didascalia.txt").read()
    fonti = sorted({f"{FONTI[e['fonte']]}{(' ' + e['link']) if e.get('link') else ''}: {e['titolo']}, {e['giorno']} {e['ora']}, {e['luogo']}, {e['indirizzo']}" for e in ev})
    rc = revisori.rivedi_contenuto(rub, a["nome"], titolo, sotto, copione, didascalia, fonti, a.get("zone"))
    rr = revisori.rivedi_reel(rub, a["nome"], r["file"], m, apertura=a["apertura"] if a.get("con_quartiere") else None)
    blocchi = [] if m["regola_nomi"]["ok"] is not False else [m["regola_nomi"]["perche"]]
    blocchi += regole.blocchi_dai_fatti(rc)
    esito, motivi = regole.esito(rc["voto"], rr["voto"], 0, blocchi)
    out = {"id": rid, "rubrica": "il-weekend", "account": acc, "file": r["file"], "titolo": titolo, "contenuto": rc, "reel": rr,
           "blocchi": blocchi, "esito": esito, "motivi": motivi, "avvisi_codice": m["avvisi"], "quando": time.strftime("%Y-%m-%d %H:%M")}
    json.dump(out, open(f"innesto/revisioni/{rid}.json", "w"), ensure_ascii=False, indent=1)
    return out


if __name__ == "__main__":
    file, sigla, sabato, *solo = sys.argv[1:]
    D = yaml.safe_load(open(file))
    for acc, ev in D["account"].items():
        if solo and acc not in solo:
            continue
        o = uno(acc, ev, D["weekend"], sigla, sabato)
        print(f"{o['id']}: contenuto {o['contenuto']['voto']} reel {o['reel']['voto']} → {o['esito']}"
              f"{' | blocchi: ' + '; '.join(o['blocchi']) if o['blocchi'] else ''}", flush=True)
        for k in ("contenuto", "reel"):
            for x in o[k].get("modifiche", [])[:3]:
                print(f"   {k}: {x.get('cosa', x)}"[:260], flush=True)
