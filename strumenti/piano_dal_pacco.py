"""Allinea il Piano (coda/lancio.json) al pacco (uscite.json del ramo uscite).

Ogni riga del pacco occupa la sua casella del Piano: stessa pagina e stesso giorno; per i giorni con due caselle,
quella con la stessa ora (la seconda uscita) oppure la principale. Così l'officina non vede «manca» dove il pacco
ha già un post e non prepara un doppione.
Le caselle con un altro contenuto proposto o chiuse (calcio) non si toccano: si segnalano. Fa eccezione un contenuto
che il pacco ha spostato in un altro giorno: la casella prende quello del pacco.

  python3 strumenti/piano_dal_pacco.py --piano <macchina>/coda/lancio.json --uscite <clone uscite>/uscite.json [--prova]
"""
import argparse
import datetime as dt
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from piano_avanti import nome  # noqa: E402

SLUG = {"Dipinto qui": "dipinto-qui", "Scritto qui": "scritto-qui", "Chi era?": "chi-era", "Una è falsa": "una-e-falsa",
        "Il Quizzone": "il-quizzone", "I VIP del quartiere": "vip-del-quartiere", "Perché…?": "perche",
        "Il weekend": "il-weekend", "Tutti al campo": "tutti-al-campo"}


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--piano", required=True)
    a.add_argument("--uscite", required=True)
    a.add_argument("--dal", default=dt.date.today().isoformat())
    a.add_argument("--prova", action="store_true")
    o = a.parse_args()
    L = json.load(open(o.piano))
    U = json.load(open(o.uscite))
    messi, gia, avvisi = 0, 0, []
    dove = {x["id"]: (x["data"], x["account"]) for x in U}
    for u in sorted(U, key=lambda x: (x["data"], x["account"])):
        if u["data"] < o.dal or u["account"] not in L:
            continue
        g_nome = nome(dt.date.fromisoformat(u["data"]))
        caselle = [g for g in L[u["account"]]["giorni"] if g["giorno"] == g_nome]
        if not caselle:
            continue   # giorno non ancora nel Piano: lo allunga piano_avanti.py
        stessa_ora = [g for g in caselle if g.get("seconda") and g.get("ora") == u.get("ora")]
        g = (stessa_ora or [g for g in caselle if not g.get("seconda")] or caselle)[0]
        s = g.get("slot") or {}
        if s.get("id") == u["id"]:
            gia += 1
            continue
        spostato = s.get("id") in dove and dove[s["id"]] != (u["data"], u["account"])   # il pacco lo ha messo altrove
        if (s.get("id") and not spostato) or g.get("chiusa"):
            avvisi.append(f"{u['data']} {u['account']}: nel pacco {u['id']}, nel Piano {s.get('id') or g['rubrica_giorno'] + ' (chiusa)'}")
            continue
        g["slot"] = {"id": u["id"], "rubrica": SLUG.get(u["rubrica"], u["rubrica"]), "rubrica_nome": u["rubrica"],
                     "titolo": u["id"].replace("-", " "), "formato": u["formato"], "livello": "in calendario",
                     "stato_reel": "in calendario", "nota": f"nel pacco il {u['data']} (piano_dal_pacco.py)"}
        g["manca"] = None
        messi += 1
    for x in avvisi:
        print("ATTENZIONE", x)
    print(f"{messi} caselle riempite dal pacco, {gia} già allineate, {len(avvisi)} da guardare")
    if not o.prova and messi:
        with open(o.piano, "w") as f:
            json.dump(L, f, ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
