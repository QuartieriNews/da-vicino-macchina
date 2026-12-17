"""Caroselli di Chi era? rifatti il 29 novembre dopo le note di Riccardo nella coda: nuova striscia, scheda
(versione + 1, didascalia, nota in testa ai motivi), registro da modificare → da confermare.
Uso: python3 innesto/caroselli27.py"""
import json, os, sys
os.chdir("/home/claude/macchina")
sys.path.insert(0, "codice"); sys.path.insert(0, "innesto")
import registro as reg
from racconti_in_coda import striscia

NOTE = {
    "chi-era-torre-angela-3-carosello": "Rifatto il 29 novembre dopo la tua nota («pagina 7 e 8 sono spoglie senza immagini»): ora la 7 ha la mappa di via di Torrenova e la 8 la foto di Tor Bella Monaca nel 1988, come nel reel.",
}
C = json.load(open("coda/coda.json")); R = reg.Registro()
for cid, nota in NOTE.items():
    d = "caroselli/out/racconti/" + cid[: -len("-carosello")]
    n = striscia(d, cid)
    it = next(x for x in C if x["id"] == cid)
    it["versione"] = it.get("versione", 1) + 1
    it["didascalia"] = open(f"{d}/didascalia.txt").read()
    it["schede"] = n; it["sottotitolo"] = f"Carosello · {n} schede"
    it["motivi_contenuto"] = [nota] + [m for m in it.get("motivi_contenuto", []) if not m.startswith("Rifatto il 2")]
    if R.righe[cid]["stato"] == "da modificare":
        R.cambia(cid, "da valutare", "rifatto il 29 novembre dopo la nota di Riccardo")
        R.cambia(cid, "materiali", "carosello rifatto in codice"); R.cambia(cid, "da confermare", "in coda, versione nuova")
    print(cid, n, "schede, versione", it["versione"], R.righe[cid]["stato"])
R.salva()
json.dump(C, open("coda/coda.json", "w"), ensure_ascii=False, indent=1)
