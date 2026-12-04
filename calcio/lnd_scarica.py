"""Scarica da gare.lnd.it partite e classifiche dei gironi in cui giocano le società dei 6 quartieri.

  python3 lnd_scarica.py --rubrica venerdi          giovedì: le giornate del weekend che arriva (venerdì-lunedì)
  python3 lnd_scarica.py --rubrica martedi          lunedì/martedì: le giornate del weekend appena giocato
  python3 lnd_scarica.py --dal 2026-12-11 --al 2026-12-14
  python3 lnd_scarica.py --tutti --dal ... --al ... tutti i gironi di tutti i campionati di Roma e regionali (lento:
                                                    serve solo per rifare dati/gironi-quartieri.json con gironi.py)
  python3 lnd_scarica.py --riprendi <cartella>      continua uno scarico interrotto

Per ogni girone salva la pagina della giornata corrente (classifica e calendario delle giornate) e, se diverse, le
giornate che cadono nella finestra. Una pagina al secondo, con la firma DaVicinoBot di config.UA.
Se LND risponde «servizio non raggiungibile» per 5 pagine di fila, si ferma: è un guasto del loro servizio
(capitato il 2 e il 4 dicembre 2026). Si riprova più tardi, oppure si usa lnd_browser.js dal Chrome di Riccardo.
Non si cambia firma e non si aggira nessun blocco.

Scrive config.LND/<AAAAMMGG-HHMM>/<codice esadecimale di campionato_girone>.json (formato letto da lnd.py).
"""
import argparse
import datetime as dt
import html
import json
import os
import re
import subprocess
import sys
import time
import urllib.parse

import config

BASE = 'https://gare.lnd.it/competizione/lazio'
PAUSA = 1.0
BAMBINI = ('PULCINI', 'PRIMI CALCI', 'ESORDIENTI', 'PICCOLI')


class Guasto(Exception):
    pass


_errori = 0


def pagina(params):
    """props della pagina Inertia; None se il girone non ha la vista «dashboard»; Guasto dopo 5 errori di fila."""
    global _errori
    url = BASE + ('?' + urllib.parse.urlencode(params) if params else '')
    for prova in range(3):
        time.sleep(PAUSA * (1 + 2 * prova))
        r = subprocess.run(['curl', '-s', '--max-time', '40', '-A', config.UA, url], capture_output=True, text=True)
        m = re.search(r'<script[^>]*data-page="app"[^>]*>(.*?)</script>', r.stdout, re.S) or \
            re.search(r'data-page="([^"]*)"', r.stdout)
        if not m:
            continue
        txt = m.group(1)
        p = json.loads(html.unescape(txt) if txt.startswith('{&') else txt)['props']
        step = p.get('step')
        if step in ('dashboard', None) or 'championships' in p:
            _errori = 0
            return p
        if step == 'error':
            _errori += 1
            if _errori >= 5:
                raise Guasto(p.get('message') or 'errore LND')
            continue
        return None
    _errori += 1
    if _errori >= 5:
        raise Guasto('nessuna risposta utile')
    return None


def nome_file(c, g):
    return (c + '_' + g).encode().hex() + '.json'


def scarica_girone(c, nome, g, dal, al, cartella):
    fn = os.path.join(cartella, nome_file(c, g))
    if os.path.exists(fn):
        return 'già'
    p = pagina({'campionato': c, 'girone': g})
    if p is None:
        json.dump({'champ': c, 'champ_name': nome, 'girone': g, 'error': True}, open(fn, 'w'))
        return 'vuoto'
    giornate = p.get('matchdays') or []
    cur = p.get('currentMatchday') or {}
    partite = {m['id']: m for m in p.get('matches') or []}
    for md in giornate:
        a, b = md.get('startDate'), md.get('endDate') or md.get('startDate')
        if not a or a > al or b < dal:
            continue
        if cur.get('number') == md['number'] and cur.get('leg') == md['leg']:
            continue
        q = pagina({'campionato': c, 'girone': g, 'giornata': md['number'], 'leg': md['leg']})
        for m in (q or {}).get('matches') or []:
            partite[m['id']] = m
    json.dump({'champ': c, 'champ_name': nome, 'girone': g, 'scaricato': dt.datetime.now().isoformat(timespec='seconds'),
               'finestra': [dal, al], 'giornata_corrente': cur, 'matchdays': giornate, 'standings': p.get('standings'),
               'matches': list(partite.values())}, open(fn, 'w'), ensure_ascii=False)
    return len(partite)


def elenco(tutti):
    if not tutti:
        return [(g['campionato'], g['nome'], g['girone']) for g in json.load(open(os.path.join(config.DATI_FISSI, 'gironi-quartieri.json')))]
    p = pagina({})
    out = []
    for c in p.get('championships') or []:
        if c.get('delegationLabel') not in ('Regionale', 'ROMA') or any(b in c['name'].upper() for b in BAMBINI):
            continue
        out += [(c['code'], c['name'], g['code']) for g in c.get('groups') or []]
    json.dump([dict(code=c['code'], name=c['name'], delegazione=c.get('delegationLabel'), gironi=[g['code'] for g in c.get('groups') or []])
               for c in p.get('championships') or []], open(os.path.join(config.DATI_FISSI, 'campionati.json'), 'w'), ensure_ascii=False, indent=1)
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--rubrica', choices=['venerdi', 'martedi', 'entrambe'], default='entrambe')
    ap.add_argument('--oggi')
    ap.add_argument('--dal')
    ap.add_argument('--al')
    ap.add_argument('--tutti', action='store_true')
    ap.add_argument('--riprendi', help='cartella di uno scarico interrotto')
    a = ap.parse_args()
    v = config.finestra_venerdi(a.oggi)
    m = config.finestra_martedi(a.oggi)
    dal = a.dal or {'venerdi': v[0], 'martedi': m[0], 'entrambe': m[0]}[a.rubrica].isoformat()
    al = a.al or {'venerdi': v[1], 'martedi': m[1], 'entrambe': v[1]}[a.rubrica].isoformat()
    cartella = a.riprendi or os.path.join(config.LND, dt.datetime.now().strftime('%Y%m%d-%H%M'))
    os.makedirs(cartella, exist_ok=True)
    gironi = elenco(a.tutti)
    print(f'{len(gironi)} gironi, giornate dal {dal} al {al} -> {cartella}', flush=True)
    t0 = time.time()
    try:
        for i, (c, nome, g) in enumerate(gironi, 1):
            esito = scarica_girone(c, nome, g, dal, al, cartella)
            if i % 20 == 0 or i == len(gironi):
                print(f'  {i}/{len(gironi)} · {nome} {g}: {esito} · {int(time.time() - t0)} s', flush=True)
    except Guasto as e:
        print(f'\nFERMO: LND risponde «{e}». Fatti {i - 1} gironi su {len(gironi)}.\n'
              f'Riprovare più tardi con: python3 lnd_scarica.py --riprendi {cartella} --dal {dal} --al {al}\n'
              'oppure usare lnd_browser.js dal Chrome di Riccardo (vedi README).', flush=True)
        sys.exit(2)
    print('Fatto.', flush=True)


if __name__ == '__main__':
    main()
