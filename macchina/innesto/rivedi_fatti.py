"""Ripassa dal solo revisore del contenuto (con la nota sulla trascrizione automatica) i reel già rivisti
che avevano un blocco «fatto da verificare», e ricalcola l'esito."""
import json, glob, os, sys, time
sys.path.insert(0, "/home/claude/macchina/codice"); os.chdir("/home/claude/macchina")
import importlib.util
spec = importlib.util.spec_from_file_location("rt", "innesto/rivedi_tutti.py"); rt = importlib.util.module_from_spec(spec); spec.loader.exec_module(rt)
import revisori, regole
for f in sorted(glob.glob("innesto/revisioni/*.json")):
    o = json.load(open(f))
    if o.get("contenuto_v1") or not any(b.startswith("fatto da verificare") for b in o["blocchi"]):
        continue
    r = [x for x in rt.INV if x["id"] == o["id"]][0]
    m = json.load(open(f"innesto/misure/{o['id']}.json"))
    tit, sub, bugia = rt.titoli(r)
    voce = " ".join(s["t"] for s in m["voce"]["segmenti"]).strip()
    acc = rt.ACC[r["account"]]
    rc = revisori.rivedi_contenuto(revisori.carica_rubrica(r["rubrica"]), acc["nome"], tit, sub, voce, "", None,
                                   acc.get("zone"), bugia=bugia, trascrizione=True)
    blocchi = [b for b in o["blocchi"] if not b.startswith("fatto da verificare")] + regole.blocchi_dai_fatti(rc)
    esito, motivi = regole.esito(rc["voto"], o["reel"]["voto"], 0, blocchi)
    print(o["id"], o["esito"], "→", esito, "| fatti:", len(rc.get("fatti_dubbi", [])), flush=True)
    o.update(contenuto_v1=o["contenuto"], contenuto=rc, blocchi=blocchi, esito=esito, motivi=motivi)
    json.dump(o, open(f, "w"), ensure_ascii=False, indent=1)
print("FINE")
