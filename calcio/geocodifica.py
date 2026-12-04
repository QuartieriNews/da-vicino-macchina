"""Mette in dati/geocache.json i campi a Roma che mancano, per sapere in che municipio si gioca.

Servono solo i campi di casa delle società dei 6 quartieri (quartieri_dati.py li elenca in fondo come «campi a Roma
senza municipio»). Nominatim di OpenStreetMap, una richiesta ogni 1,2 secondi con la firma di config.UA; se non trova
nulla prova Photon (komoot). Dati © OpenStreetMap contributors, licenza ODbL.

  python3 geocodifica.py            poi rilanciare quartieri_dati.py e salvare dati/geocache.json nel repository
"""
import json
import os
import re
import time
import urllib.parse
import urllib.request

import config
import quartieri_dati as qd

CACHE = os.path.join(config.DATI_FISSI, 'geocache.json')


def prendi(url):
    for t in range(3):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': config.UA})
            return json.loads(urllib.request.urlopen(req, timeout=30).read())
        except Exception as e:  # rete o servizio: si aspetta e si riprova poche volte
            print('  errore', e, flush=True)
            time.sleep(5 * (t + 1))
    return None


def nominatim(q):
    r = prendi('https://nominatim.openstreetmap.org/search?' + urllib.parse.urlencode(
        {'q': q, 'format': 'jsonv2', 'addressdetails': 1, 'limit': 1, 'countrycodes': 'it', 'viewbox': '12.20,42.12,12.87,41.64', 'bounded': 1}))
    time.sleep(1.2)
    return r[0] if r else None


def inverso(lat, lon):
    r = prendi('https://nominatim.openstreetmap.org/reverse?' + urllib.parse.urlencode({'lat': lat, 'lon': lon, 'format': 'jsonv2', 'addressdetails': 1, 'zoom': 17}))
    time.sleep(1.2)
    return r or {}


def photon(q):
    r = prendi('https://photon.komoot.io/api/?' + urllib.parse.urlencode({'q': q, 'limit': 1, 'lat': 41.9, 'lon': 12.5}))
    time.sleep(1.0)
    f = (r or {}).get('features') or []
    return f[0] if f else None


def pulito(a):
    t = a.replace('(RM)', '').replace('LGT.RE', 'LUNGOTEVERE').replace('PZZA', 'PIAZZA').replace(' SNC', '')
    t = re.sub(r'([A-Z])(\d)', r'\1 \2', t)
    return re.sub(r'\s+', ' ', t).strip()


def main():
    cache = json.load(open(CACHE))
    clubs = set().union(*qd.CLUB.values())
    mancano = sorted({m['fieldAddress'] for m in qd.PM if m.get('fieldAddress', '') and m['fieldAddress'].endswith(', ROMA (RM)')
                      and m['fieldAddress'] not in cache and qd.chiave(m.get('home')) in clubs})
    print(len(mancano), 'indirizzi da cercare', flush=True)
    for a in mancano:
        t = pulito(a)
        r = None
        for q in (t, re.sub(r'\s+\d+\w*(/\d+)?\s*,', ',', t)):
            r = nominatim(q)
            if r:
                break
        if r:
            cache[a] = dict(lat=r['lat'], lon=r['lon'], quarter=r['address'].get('quarter'), suburb=r['address'].get('suburb'),
                            road=r['address'].get('road'), display=r['display_name'], via='nominatim')
        else:
            f = photon(re.sub(r'\s+\d+\w*(/\d+)?\s*,', ',', t))
            if f:
                lon, lat = f['geometry']['coordinates']
                rv = inverso(lat, lon)
                ad = rv.get('address') or {}
                cache[a] = dict(lat=lat, lon=lon, quarter=ad.get('quarter'), suburb=ad.get('suburb'),
                                road=f['properties'].get('street') or f['properties'].get('name'), display=rv.get('display_name', ''), via='photon')
            else:
                cache[a] = None
        print(a, '->', (cache[a] or {}).get('display', 'NON TROVATO')[:110], flush=True)
        json.dump(cache, open(CACHE, 'w'), ensure_ascii=False, indent=0)


if __name__ == '__main__':
    main()
