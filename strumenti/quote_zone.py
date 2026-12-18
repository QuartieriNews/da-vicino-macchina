"""Quota delle zone secondarie per Chi era?, pagina per pagina (decisioni di Riccardo del 18/12/2026).

Regole:
- Chi era? esce 2 volte a settimana per pagina; ogni pagina deve avere storie per almeno 7 mesi.
- Le storie vengono dal centro della pagina; quelle delle zone secondarie (Borgo per Prati, Acilia per Ostia…)
  sono ammesse con una quota: di norma 1 puntata su 4, mai due di fila.
- Se con 1 su 4 la pagina non arriva a 7 mesi, la quota sale al minimo che basta: 1 su 3, poi 1 su 2
  (più di 1 su 2 non si può, perché due secondarie non vanno mai di fila). Quando la ricerca aggiunge storie del
  centro, la quota torna giù da sola.

Le storie contate sono quelle libere: `verifica` «confermato», `nel_quartiere` true, non ancora nel registro.

Uso: python3 strumenti/quote_zone.py --dati <cartella con <pagina>-chi-era.json> [--registro macchina/registro/registro.json]
Stampa una riga per pagina e, con --out, scrive il JSON {pagina: {quota, mesi, centro, secondarie}}.
"""
import argparse
import json
import os
import re
import unicodedata

PAGINE = ["prati", "ostia", "monteverde", "garbatella", "centocelle", "montesacro"]
A_SETTIMANA = 2
MESI_MINIMI = 7
QUOTE = [(1, 4), (1, 3), (1, 2)]
SETTIMANE_AL_MESE = 4.33


def liscio(s):
    s = unicodedata.normalize("NFKD", str(s or "").lower()).encode("ascii", "ignore").decode()
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9]+", " ", s)).strip()


def uscite(centro, secondarie, ogni):
    """Puntate possibili con 1 secondaria ogni `ogni` puntate (sempre l'ultima del blocco), finché c'è il centro."""
    n = 0
    while True:
        if n % ogni == ogni - 1 and secondarie > 0:
            secondarie -= 1
        elif centro > 0:
            centro -= 1
        else:
            return n
        n += 1


def mesi(n_uscite):
    return round(n_uscite / A_SETTIMANA / SETTIMANE_AL_MESE, 1)


def quota(centro, secondarie):
    """La quota più bassa che porta ad almeno MESI_MINIMI; se nessuna basta, la più alta (1 su 2)."""
    for num, den in QUOTE:
        m = mesi(uscite(centro, secondarie, den))
        if m >= MESI_MINIMI:
            return f"{num}/{den}", m
    return f"{QUOTE[-1][0]}/{QUOTE[-1][1]}", mesi(uscite(centro, secondarie, QUOTE[-1][1]))


def conta(file_schede, gia=""):
    centro = secondarie = 0
    for s in json.load(open(file_schede)):
        if not str(s.get("verifica", "")).startswith("confermato") or s.get("nel_quartiere") is not True:
            continue
        k = liscio(s.get("via"))
        if k and k in gia:
            continue
        if s.get("secondaria"):
            secondarie += 1
        else:
            centro += 1
    return centro, secondarie


def registro_per_pagina(percorso):
    if not percorso or not os.path.exists(percorso):
        return {}
    reg = json.load(open(percorso))
    reg = reg.get("voci", reg) if isinstance(reg, dict) else reg
    voci = reg.items() if isinstance(reg, dict) else [(v.get("id"), v) for v in reg]
    out = {}
    for i, v in voci:
        out.setdefault(v.get("account"), []).append(liscio((v.get("titolo") or "") + " " + str(i)))
    return {a: " | ".join(t) for a, t in out.items()}


def calcola(cartella, registro=None):
    gia = registro_per_pagina(registro)
    out = {}
    for p in PAGINE:
        f = os.path.join(cartella, f"{p}-chi-era.json")
        if not os.path.exists(f):
            continue
        c, s = conta(f, gia.get(p, ""))
        q, m = quota(c, s)
        out[p] = dict(quota=q, mesi=m, centro=c, secondarie=s)
    return out


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("--dati", required=True)
    a.add_argument("--registro", default=None)
    a.add_argument("--out", default=None)
    x = a.parse_args()
    r = calcola(x.dati, x.registro)
    for p, v in r.items():
        print(f"{p:11} quota zone secondarie {v['quota']:4}  storie per {v['mesi']:4} mesi  "
              f"(centro {v['centro']}, secondarie {v['secondarie']})")
    if x.out:
        json.dump(r, open(x.out, "w"), ensure_ascii=False, indent=1)
