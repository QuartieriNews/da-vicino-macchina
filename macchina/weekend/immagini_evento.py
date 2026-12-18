"""Immagine e credito di un evento di Il weekend (img/eventi.yaml + img/immagini.json)."""
import json, os, yaml
D = os.path.dirname(os.path.abspath(__file__))
_M = json.load(open(f"{D}/img/immagini.json"))
_E = yaml.safe_load(open(f"{D}/img/eventi.yaml")) or {}

def immagine(sigla, acc, titolo):
    n = _E.get(f"{sigla}|{acc}|{titolo}")
    if not n or n not in _M:
        return None
    m = dict(_M[n]); m["path"] = f"{D}/{m['file']}"; m["nome"] = n
    m["ritratto"] = m["h"] / m["w"] > 0.8   # locandine verticali: intere, su sfondo sfocato
    return m
