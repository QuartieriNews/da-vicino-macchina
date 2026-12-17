"""4 dicembre 2026 (copia di quiz29.py): i reel quiz fermi per la regola dei nomi, corretti solo nell'apertura (quizfix/apertura.py e
quizfix/quizzone_apertura.py): misure, due revisori, poi in coda «da confermare» al posto della versione ferma.
  GEMINI_API_KEY=... TETTO_EUR=... python3 innesto/quiz29.py <id>:<file corretto> ..."""
import json, os, shutil, sys, time
sys.path.insert(0, "/home/claude/macchina/codice"); sys.path.insert(0, "/home/claude/macchina/innesto")
os.chdir("/home/claude/macchina")
import yaml, revisori, regole
import misura as MIS
import prepara_coda as PC
from registro import Registro
from rivedi_tutti import titoli

ACC = yaml.safe_load(open("dati/account.yaml"))
NOTA = "4 dicembre: rifatta solo l'apertura, con «quartiere» nella prima frase della voce e nella prima scritta"


def uno(rid, src, R):
    r0 = R.righe[rid]
    d = f"innesto/rifatti/{rid}"; os.makedirs(d, exist_ok=True)
    dst = os.path.abspath(f"{d}/{rid}.mp4"); shutil.copy(src, dst)
    if r0.get("didascalia"):
        open(f"{d}/didascalia.txt", "w").write(r0["didascalia"])
    r = {"id": rid, "rubrica": r0["rubrica"], "account": r0["account"], "file": dst}
    for f in (f"innesto/misure/{rid}.json", f"innesto/revisioni/{rid}.json"):
        if os.path.exists(f) and not os.path.exists(f + ".prima4dic"):
            shutil.copy(f, f + ".prima4dic")
    m = MIS.misura(r); m["id"] = rid
    json.dump(m, open(f"innesto/misure/{rid}.json", "w"), ensure_ascii=False, indent=1)
    rub = revisori.carica_rubrica(r["rubrica"])
    acc = ACC[r["account"]]
    tit, sub, bugia = titoli(r)
    voce = " ".join(s["t"] for s in m["voce"]["segmenti"]).strip()
    rc = revisori.rivedi_contenuto(rub, acc["nome"], tit, sub, voce or "(reel senza voce)", "", None, acc.get("zone"),
                                   bugia=bugia, trascrizione=True)
    rr = revisori.rivedi_reel(rub, acc["nome"], dst, m, apertura=acc["apertura"] if acc.get("con_quartiere") else None)
    blocchi = [m["regola_nomi"]["perche"]] if m["regola_nomi"]["ok"] is False else []
    blocchi += regole.blocchi_dai_fatti(rc)
    esito, motivi = regole.esito(rc["voto"], rr["voto"], 0, blocchi)
    out = {"id": rid, "rubrica": r["rubrica"], "account": r["account"], "file": dst, "titolo": tit, "contenuto": rc, "reel": rr,
           "blocchi": blocchi, "esito": esito, "motivi": motivi, "avvisi_codice": m["avvisi"], "quando": time.strftime("%Y-%m-%d %H:%M"),
           "rifatto": NOTA}
    json.dump(out, open(f"innesto/revisioni/{rid}.json", "w"), ensure_ascii=False, indent=1)
    return out, m


if __name__ == "__main__":
    R = Registro()
    lista = json.load(open("coda/coda.json"))
    L = json.load(open("coda/lancio.json"))
    for arg in sys.argv[1:]:
        rid, src = arg.split(":", 1)
        o, m = uno(rid, src, R)
        print(f"{rid}: contenuto {o['contenuto']['voto']} reel {o['reel']['voto']} → {o['esito']}"
              f"{' | blocchi: ' + '; '.join(o['blocchi']) if o['blocchi'] else ''} | nomi: {m['regola_nomi']}", flush=True)
        for k in ("contenuto", "reel"):
            for x in o[k].get("modifiche", [])[:2]:
                print(f"   {k}: {x.get('cosa', x)}"[:220], flush=True)
        if R.righe[rid]["stato"] == "da modificare":
            R.cambia(rid, "in produzione", "apertura rifatta il 4 dicembre")
            R.cambia(rid, "da valutare", "montaggio nuovo pronto")
        if o["esito"] == "coda":
            durata, corr = PC.anteprima(o["file"], m, f"coda/v/{rid}.mp4", f"coda/p/{rid}.jpg")
            it = PC.scheda(o, m, durata, corr)
            vecchio = next((x for x in lista if x["id"] == rid), None)
            it["versione"] = max((vecchio or {}).get("versione", 1), R.righe[rid].get("versione") or 1) + 1
            it["origine"] = "rifatto il 4 dicembre: " + NOTA.split(": ", 1)[1]
            it["motivi_contenuto"] = [NOTA[0].upper() + NOTA[1:] + "; il resto del reel è quello di prima."] + it["motivi_contenuto"]
            lista = [x for x in lista if x["id"] != rid] + [it]
            R.cambia(rid, "materiali", "revisori: in coda"); R.cambia(rid, "da confermare", "in coda")
            for a, v in L.items():
                for g in v["giorni"]:
                    s = g.get("slot") or {}
                    if s.get("id") == rid:
                        s.update(livello="da confermare", stato_reel="da confermare", nota="apertura rifatta il 4 dicembre")
                        it["lancio"] = f"Esce {g['giorno']}"
                        it["lancio_ord"] = int("2026" + "".join(f"{int(x):02d}" for x in reversed(g["giorno"].split()[1].split("/"))))
        else:
            R.cambia(rid, "da modificare", "revisori dopo l'apertura rifatta il 4 dicembre: " + "; ".join(o["motivi"])[:200])
        R.salva()
        json.dump(lista, open("coda/coda.json", "w"), ensure_ascii=False, indent=1)
        json.dump(L, open("coda/lancio.json", "w"), ensure_ascii=False, indent=1)
    print("in coda:", len(lista))
