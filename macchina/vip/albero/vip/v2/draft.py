"""Salva una scheda v2 dopo il controllo delle parole-guida; la mette in coda se non c'è già.

Uso nei file drafts/<slug>.py:   from draft import save; save({...})
"""
import json
import os
import sys

sys.argv = sys.argv[:1]
sys.path.insert(0, "/home/claude/vip/v2")
import v2  # noqa: E402

V2 = "/home/claude/vip/v2"


def save(spec, queue=True):
    bad = v2.check_cues(spec)
    for i, b in enumerate(spec["beats"]):          # the engine needs a cue on every kinetic line after the first
        for k, ln in enumerate(b.get("lines", [])):
            if k > 0 and ln.get("cue") is None:
                bad.append(f"scena {i}: riga {k} senza cue")
    words = len(spec["voice"].split())
    if bad:
        print("NON SALVATA:", bad, words, "parole")
        return False
    for b in spec["beats"]:
        for k in [b.get("pic"), b.get("portrait")] + [p["pic"] for p in b.get("pics", [])]:
            if k:
                v2.pic(k)          # raises if the photo is missing or not approved
    f = f"{V2}/specs/{spec['slug']}.json"
    json.dump(spec, open(f, "w"), ensure_ascii=False, indent=1)
    order = [ln.strip() for ln in open(f"{V2}/order.txt") if ln.strip()]
    if queue and spec["slug"] not in order:
        open(f"{V2}/order.txt", "a").write(spec["slug"] + "\n")
    print("salvata", spec["slug"], words, "parole")
    return True
