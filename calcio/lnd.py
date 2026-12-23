"""Le partite scaricate da gare.lnd.it: lettura, nomi delle squadre, municipio del campo.

Legge tutti i file .json sotto config.LND (anche nelle sottocartelle). Formati accettati:
  - quello di lnd_scarica.py e lnd_importa.py: {"champ": codice, "champ_name", "girone", "scaricato", "matches", "standings", ...};
  - i formati dei primi scarichi di dicembre 2026: {"champ": {...}, "group": {...}, "matches"} e una lista di partite.
Se la stessa partita compare in più file vince il file scaricato per ultimo (risultati e orari si aggiornano).
"""
import datetime as dt
import glob
import json
import os
import re

import config

_G = None


def _geo():
    global _G
    if _G is None:
        f = os.path.join(config.DATI_FISSI, 'geocache.json')
        _G = json.load(open(f)) if os.path.exists(f) else {}
    return _G


def _quando(d, f):
    if isinstance(d, dict) and d.get('scaricato'):
        return d['scaricato']
    return dt.datetime.fromtimestamp(os.path.getmtime(f)).isoformat(timespec='seconds')


def carica(cartella=None):
    """(partite, classifiche, aggiornato): partite come dizionari LND con champ_code, champ, girone;
    classifiche[(campionato, girone)] = righe LND (position, team, points...); aggiornato = ultimo scarico (ISO)."""
    cartella = cartella or config.LND
    voci = []
    for f in glob.glob(os.path.join(cartella, '**', '*.json'), recursive=True):
        try:
            d = json.load(open(f))
        except (ValueError, OSError):
            continue
        if isinstance(d, dict) and (d.get('error') or not isinstance(d.get('matches'), list)):
            continue
        if isinstance(d, list):
            d = [r for r in d if isinstance(r, dict) and 'id' in r and 'home' in r]
            if not d:
                continue
        voci.append((_quando(d, f), d))
    voci.sort(key=lambda x: x[0])
    nomi = campionati()
    partite, classifiche, aggiornato = {}, {}, None
    for quando, d in voci:
        aggiornato = quando
        if isinstance(d, list):
            for r in d:
                partite[r['id']] = dict(r)
            continue
        c = d['champ']
        if isinstance(c, dict):
            code, name, g = c['code'], c['name'], d['group']['code']
        else:
            code, name, g = c, d.get('champ_name') or nomi.get(c, c), d['girone']
        nomi.setdefault(code, name)
        for m in d['matches']:
            m = dict(m)
            m.update(champ_code=code, champ=name, girone=g)
            partite[m['id']] = m
        if d.get('standings'):
            classifiche[(code, g)] = d['standings']
    return list(partite.values()), classifiche, aggiornato


def campionati():
    f = os.path.join(config.DATI_FISSI, 'campionati.json')
    return {c['code']: c['name'] for c in json.load(open(f))} if os.path.exists(f) else {}


# ------------------------------------------------------------------ nomi delle squadre
SQ = re.compile(r'\s*SQ\s*\.?\s*([A-Z])\s*$', re.I)
LEG = re.compile(r'\b(S\.?R\.?L\.?|S\.?S\.?D\.?|SSDARL|SSDSRL|SSD|A\.?R\.?L\.?|A\.?S\.?D\.?|ASD|S\.?P\.?A\.?|POL\.?D\.?|A\.?P\.?D\.?|SSDA|A R\.?L\.?|AR\.?L\.?|A\.?S\.?|S\.?S\.?)$', re.I)


def squadra(nome):
    """('chiave società', 'lettera della squadra' o '') da un nome LND come «FIDENE A.S.D. SQ.B»."""
    n = (nome or '').upper().strip()
    m = SQ.search(n)
    sq = ''
    if m:
        sq = m.group(1).upper()
        n = n[:m.start()]
    n = re.sub(r'\s+', ' ', n).strip(' .-')
    for _ in range(3):
        n2 = LEG.sub('', n).strip(' .-')
        if n2 == n:
            break
        n = n2
    return n, sq


def pulisci(k):
    return re.sub(r'\s+(SSDAR|SSDARL|SSDRL|S\.?S\.?D\.?R\.?L|A\s?R\.?|S\.?R)$', '', k or '').strip(' .-')


def canonico(chiavi):
    """I nomi LND arrivano a volte tagliati (circa 21 caratteri): unisce un nome tagliato al nome intero che lo prolunga."""
    ks = sorted(set(chiavi), key=len, reverse=True)
    can = {}
    for k in ks:
        if k in can:
            continue
        lunghi = {can[x] for x in ks if len(x) > len(k) and x.startswith(k)} if len(k) >= 18 else set()
        can[k] = lunghi.pop() if len(lunghi) == 1 else k
    return can


# ------------------------------------------------------------------ municipio del campo
# indirizzi che il geocoder non mette in un municipio (o mette fuori Roma): correzioni a mano
MANUALI = {
    'VIA TENUTA DI TORRENOVA 90, ROMA (RM)': ('VI', 'Torrenova'),
    'VIA DI SANTA CORNELIA 238, ROMA (RM)': ('XV', 'Prima Porta'),
    "VIA SANT'ALESSANDRO 354, ROMA (RM)": ('IV', 'Settecamini'),
    'VIA ZAGARISE 26, ROMA (RM)': ('VII', 'Casal Morena'),
    'VIA DEI ROMAGNOLI 652, ROMA (RM)': ('X', 'Ostia Antica'),
    'VIA DEI ROMAGNOLI 656, ROMA (RM)': ('X', 'Ostia Antica'),
    'VIA APPIA NUOVA 254, ROMA (RM)': ('VII', 'Appio-Latino'),
}


def mun(addr):
    """Numero romano del municipio; 'FUORI' per un altro comune; None se ignoto
    (segnaposto, o indirizzo romano non ancora geocodificato: lanciare geocodifica.py)."""
    if addr in MANUALI:
        return MANUALI[addr][0]
    if not addr or 'XXXX' in addr:
        return None
    g = _geo().get(addr)
    if not g:
        return None if addr.endswith(', ROMA (RM)') else 'FUORI'
    m = re.search(r'Municipio Roma ([IVX]+)', (g.get('suburb') or '') + ' ' + (g.get('display') or ''))
    return m.group(1) if m else 'FUORI'
