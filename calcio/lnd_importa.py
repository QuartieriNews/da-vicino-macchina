"""Trasforma il risultato di lnd_browser.js (scarico dal Chrome di Riccardo) nel formato di lnd_scarica.py.

  python3 lnd_importa.py --lista                 stampa la LISTA da passare a lndScarica() (da dati/gironi-quartieri.json)
  python3 lnd_importa.py risultato.json          scrive config.LND/<AAAAMMGG-HHMM>-browser/*.json

La classifica arriva ridotta (solo le squadre delle partite tenute): qui si rimettono le righe mancanti come segnaposto,
così il numero di squadre del girone resta giusto per le regole di quartieri_dati.py.
"""
import datetime as dt
import json
import os
import sys

import config
from lnd_scarica import nome_file

LOGO = 'https://play.lnd.it/lndimg/'
K = ['id', 'date', 'time', 'home', 'away', 'homeGoals', 'awayGoals', 'isPlayed', 'resultState', 'field', 'fieldAddress', 'homeLogo', 'awayLogo']


def lista():
    G = json.load(open(os.path.join(config.DATI_FISSI, 'gironi-quartieri.json')))
    print(json.dumps([[g['campionato'], g['girone'], g['squadre']] for g in G], ensure_ascii=False, separators=(',', ':')))


def importa(f):
    R = json.load(open(f))
    nomi = {g['campionato']: g['nome'] for g in json.load(open(os.path.join(config.DATI_FISSI, 'gironi-quartieri.json')))}
    cartella = os.path.join(config.LND, dt.datetime.now().strftime('%Y%m%d-%H%M') + '-browser')
    os.makedirs(cartella, exist_ok=True)
    n = 0
    for x in R['gironi']:
        if x.get('vuoto'):
            continue
        ms = []
        for r in x['m']:
            m = dict(zip(K, r))
            m['isPlayed'] = bool(m['isPlayed'])
            m['isRest'] = False
            for k in ('homeLogo', 'awayLogo'):
                m[k] = LOGO + m[k] if m[k] else None
            ms.append(m)
        pos = {p: (t, pt) for p, t, pt in x['st']}
        st = [dict(position=p, team=pos.get(p, ('', None))[0], points=pos.get(p, ('', None))[1]) for p in range(1, x['n'] + 1)]
        json.dump({'champ': x['c'], 'champ_name': nomi.get(x['c'], x['c']), 'girone': x['g'], 'scaricato': R['scaricato'],
                   'finestra': [R['dal'], R['al']], 'fonte': 'Chrome di Riccardo (lnd_browser.js)',
                   'matchdays': [dict(number=a, leg=b, startDate=c, endDate=d) for a, b, c, d in x.get('gd') or []],
                   'standings': st if x['n'] else None, 'matches': ms},
                  open(os.path.join(cartella, nome_file(x['c'], x['g'])), 'w'), ensure_ascii=False)
        n += len(ms)
    print(f'{len(R["gironi"])} gironi, {n} partite -> {cartella}')


if __name__ == '__main__':
    if sys.argv[1:] == ['--lista']:
        lista()
    elif len(sys.argv) == 2:
        importa(sys.argv[1])
    else:
        print(__doc__)
