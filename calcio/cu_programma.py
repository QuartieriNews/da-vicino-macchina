"""Piano B senza gare.lnd.it: le partite del weekend dai «Programma gare» ufficiali del CR Lazio e delle delegazioni
(comunicati su comunicatilazio.it), nel formato letto da lnd.py.

I comunicati sono pubblici: si leggono dall'archivio https://comunicatilazio.it (elenco con filtri, una pagina al secondo).
Per ogni weekend il CR Lazio pubblica il martedì prima il programma completo (campo, data, ora, indirizzo) e poi,
di solito il giovedì o il venerdì, le variazioni. Questo script:
  1. cerca nell'archivio i comunicati «Programma gare» e «Variazioni» pubblicati nei giorni indicati;
  2. li scarica e legge le righe delle partite (colonne fisse del PDF);
  3. riconosce campionato e girone di ogni partita confrontando le due squadre con i gironi già noti (scarichi LND
     precedenti in --storico), e prende da lì anche gli stemmi;
  4. scrive config.LND/<AAAAMMGG-HHMM>-cu/*.json (niente classifiche: i comunicati non le hanno).

  python3 cu_programma.py --dal 2026-12-11 --al 2026-12-14 --pubblicati-dal 2026-11-30 --storico /home/claude/lnd

Le variazioni pubblicate dopo l'ultimo giro non ci sono: la didascalia dice già di controllare prima di andare.
"""
import argparse
import collections
import datetime as dt
import glob
import hashlib
import json
import os
import re
import subprocess
import time
import urllib.parse

import config
import lnd

ARCHIVIO = 'https://comunicatilazio.it'
# dipartimento, sottodipartimento dell'archivio: Regionali (Dilettanti, SGS, Calcio a 5) e Roma (Provinciali, SGS, Calcio a 5)
SEZIONI = [(1, 1), (1, 3), (1, 2), (2, 4), (2, 6), (2, 5)]
DATA = re.compile(r'(\d{1,2})/(\d{1,2})/(\d{2})')


def scarica(url, dest=None):
    r = subprocess.run(['curl', '-s', '--max-time', '120', '-A', config.UA] + (['-o', dest] if dest else []) + [url],
                       capture_output=True, text=not dest)
    time.sleep(1.2)
    return r.stdout


def elenco(pub_dal, pub_al, filtro=r'programma|variazion|recuper'):
    out = []
    for dep, sub in SEZIONI:
        for page in range(1, 10):
            q = dict(season=10, department=dep, sub_department=sub, date_from=pub_dal, date_to=pub_al, page=page)
            h = scarica(ARCHIVIO + '/?' + urllib.parse.urlencode(q))
            m = re.search(r'<script data-page="app" type="application/json">(.*?)</script>', h, re.S)
            if not m:
                break
            c = json.loads(m.group(1))['props']['communications']
            out += [x for x in c['data'] if re.search(filtro, x['summary'] or '', re.I)]
            if page >= c['meta']['last_page']:
                break
    return out


def testo(x, cartella):
    nome = f"{x['department']['name']}-{(x['sub_department'] or {}).get('name', '')}-{x['number']}".replace(' ', '_')
    pdf = os.path.join(cartella, nome + '.pdf')
    if not os.path.exists(pdf):
        scarica(ARCHIVIO + urllib.parse.quote(x['document_url']), pdf)
    txt = pdf[:-4] + '.txt'
    subprocess.run(['pdftotext', '-layout', pdf, txt], check=True)
    return open(txt).read(), nome


def iso(m):
    g, me, a = (int(v) for v in m.groups())
    return f'{2000 + a:04d}-{me:02d}-{g:02d}'


def righe_programma(t):
    """Righe «N) CASA  OSPITE  codice CAMPO  CITTÀ  gg/mm/aa hh:mm» seguite dall'indirizzo (colonne fisse)."""
    L = t.split('\n')
    sezione, girone = '', ''
    for i, l in enumerate(L):
        s = l.strip()
        if re.match(r'^(CAMPIONATO|UNDER|ALLIEVI|GIOVANISSIMI|JUNIORES)\b', s) and not DATA.search(s):
            sezione = s
        g = re.match(r'^GIRONE\s+(\S+)\s+GIORNATA', s)
        if g:
            girone = g.group(1)
        if not re.match(r'^\s?\d{1,2}\)\s', l):
            continue
        d = DATA.search(l, 100)
        if not d or 'Riposa' in l:
            continue
        ora = re.match(r'\s*(\d{1,2}):(\d{2})', l[d.end():])
        # casa e ospite: colonne 4-38 e 38-70, ma alcune righe sono spostate di un carattere: si separano sugli spazi
        m = re.match(r'^\s?\d{1,2}\)\s(.+?)\s{2,}(.+?)\s{2,}\d+\s', l)
        home, away = (m.group(1).strip(), m.group(2).strip()) if m and 30 <= l.find(m.group(2)) <= 42 else (l[4:38].strip(), l[38:70].strip())
        # campo e città: la città è l'ultimo blocco prima della data (separato da almeno due spazi)
        coda = re.sub(r'^\s*\d+\s+', '', l[l.find(away) + len(away):d.start()]).strip()
        pezzi = re.split(r'\s{2,}', coda)
        campo, citta = (' '.join(pezzi[:-1]), pezzi[-1]) if len(pezzi) > 1 else (l[70:110].strip(), l[110:d.start()].strip())
        campo = re.sub(r'^\d+\s+', '', campo).strip()
        ind = L[i + 1].strip() if i + 1 < len(L) else ''
        yield dict(sezione=sezione, girone=girone, home=home, away=away, campo=campo,
                   citta=citta, data=iso(d), ora=f'{int(ora.group(1)):02d}:{ora.group(2)}:00' if ora else None,
                   indirizzo=ind if not DATA.search(ind) and not re.match(r'^\d{1,2}\)', ind) else '')


def righe_variazioni(t):
    """Righe delle variazioni: «CASA OSPITE CAMPO gg/mm/aa hh:mm NNA CITTÀ INDIRIZZO» (colonne meno regolari)."""
    for l in t.split('\n'):
        d = re.search(r'\s(\d{1,2}/\d{1,2}/\d{2})\s+(\d{1,2}):(\d{2})\s+\d+[AR]\s+(.*)$', l)
        if not d or re.match(r'^\s?\d{1,2}\)', l):
            continue
        dd = DATA.search(d.group(1))
        coda = re.split(r'\s{2,}', d.group(4).strip(), maxsplit=1)
        yield dict(testa=l[:d.start()], data=iso(dd), ora=f'{int(d.group(2)):02d}:{d.group(3)}:00',
                   citta=coda[0], indirizzo=coda[1] if len(coda) > 1 else '')


def indirizzo_lnd(ind, citta):
    """Stesso stile degli indirizzi LND: «VIA X 1, ROMA (RM)»; per Roma prova la forma già geocodificata."""
    base = re.sub(r'\s*\(.*$', '', citta).strip()
    if base == 'ROMA':
        cand = f'{ind}, ROMA (RM)'
        if cand in lnd._geo():
            return cand
        n = lambda s: re.sub(r'[^A-Z0-9]', '', s.upper())
        simili = [k for k in lnd._geo() if k.endswith(', ROMA (RM)') and n(k[:-11]) == n(ind)]
        return simili[0] if simili else cand
    return f'{ind}, {base}'


def contesto(storico):
    """Gironi noti dagli scarichi LND precedenti: chiave(nome), dove(riga) -> (campionato, girone), stemmi, nomi."""
    vecchie, _, _ = lnd.carica(storico)
    can = lnd.canonico(lnd.pulisci(lnd.squadra(m.get(s))[0]) for m in vecchie for s in ('home', 'away') if m.get(s))
    chiave = lambda n: (lambda k: (can.get(k, k), lnd.squadra(n)[1]))(lnd.pulisci(lnd.squadra(n)[0]))
    gironi = collections.defaultdict(set)
    nomi = {}
    stemma = {}
    for m in vecchie:
        g = (m.get('champ_code'), m.get('girone'))
        nomi[g] = m.get('champ') or g[0]
        for s in ('home', 'away'):
            if m.get(s):
                gironi[g].add(chiave(m[s]))
                if m.get(s + 'Logo'):
                    stemma[chiave(m[s])] = m[s + 'Logo']

    def dove(r):
        h, w = chiave(r['home']), chiave(r['away'])
        cand = [g for g, sq in gironi.items() if h in sq and w in sq]
        if r.get('codice'):   # il comunicato dice il campionato (calcio a 5): niente scambi con un altro campionato
            cand = [g for g in cand if g[0] == r['codice']]
        if len(cand) > 1:
            cand = [g for g in cand if g[1] == r['girone']] or cand
        if len(cand) > 1:
            parole = set(re.findall(r'[A-Z0-9]{2,}', r['sezione'].upper())) - {'CAMPIONATO', 'REG', 'PROV', 'RM'}
            cand.sort(key=lambda g: -len(parole & set(re.findall(r'[A-Z0-9]{2,}', nomi[g].upper()))))
        return cand[0] if cand else None

    return chiave, dove, stemma, nomi


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--dal', required=True)
    ap.add_argument('--al', required=True)
    ap.add_argument('--pubblicati-dal', help='primo giorno di pubblicazione dei comunicati da guardare (default: 12 giorni prima)')
    ap.add_argument('--storico', default=config.LND, help='cartella degli scarichi LND precedenti (gironi e stemmi)')
    a = ap.parse_args()
    pub_dal = a.pubblicati_dal or (config.data(a.dal) - dt.timedelta(12)).isoformat()
    pub_al = dt.date.today().isoformat()
    lavoro = os.path.join(config.LAVORO, 'comunicati')
    os.makedirs(lavoro, exist_ok=True)

    chiave, dove, stemma, nomi = contesto(a.storico)

    comunicati = sorted(elenco(pub_dal, pub_al), key=lambda x: (x['publication_date'], x['id']))
    partite, senza, fonti = {}, [], []
    for x in comunicati:
        t, nome = testo(x, lavoro)
        fonti.append(nome)
        for r in righe_programma(t):
            if not (a.dal <= r['data'] <= a.al):
                continue
            g = dove(r)
            if not g:
                senza.append(f"{r['sezione']} {r['girone']}: {r['home']} - {r['away']}")
                continue
            k = (g, chiave(r['home']), chiave(r['away']))
            partite[k] = dict(id='cu-' + hashlib.md5(repr(k).encode()).hexdigest()[:12], date=r['data'], time=r['ora'],
                              home=r['home'], away=r['away'], field=r['campo'],
                              fieldAddress=indirizzo_lnd(r['indirizzo'], r['citta']) if r['indirizzo'] else None,
                              homeLogo=stemma.get(chiave(r['home'])), awayLogo=stemma.get(chiave(r['away'])),
                              isPlayed=False, isRest=False, resultState=0, homeGoals=None, awayGoals=None, fonte=nome)
        # variazioni: aggiornano data, ora, città e indirizzo di una partita già letta (stessa casa e ospite in testa)
        for v in righe_variazioni(t):
            # solo variazioni che restano vicino al weekend: le stesse squadre si incontrano anche in altre categorie e date
            vicino = (config.data(a.dal) - dt.timedelta(3)).isoformat() <= v['data'] <= (config.data(a.al) + dt.timedelta(3)).isoformat()
            if not vicino:
                continue
            testa = re.sub(r'\s+', ' ', v['testa']).upper()
            for k, p in partite.items():
                if testa.startswith(re.sub(r'\s+', ' ', p['home'][:18]).upper()) and re.sub(r'\s+', ' ', p['away'][:14]).upper() in testa:
                    p.update(date=v['data'], time=v['ora'], fonte=nome + ' (variazione)')
                    if v['indirizzo']:
                        p['fieldAddress'] = indirizzo_lnd(v['indirizzo'], v['citta'])
    cartella = os.path.join(config.LND, dt.datetime.now().strftime('%Y%m%d-%H%M') + '-cu')
    os.makedirs(cartella, exist_ok=True)
    per_girone = collections.defaultdict(list)
    for (g, _, _), p in partite.items():
        per_girone[g].append(p)
    for (c, g), ms in per_girone.items():
        json.dump({'champ': c, 'champ_name': nomi[(c, g)], 'girone': g, 'scaricato': dt.datetime.now().isoformat(timespec='seconds'),
                   'fonte': 'comunicati ufficiali CR Lazio e Delegazione di Roma', 'standings': None, 'matches': ms},
                  open(os.path.join(cartella, (c + '_' + g).encode().hex() + '.json'), 'w'), ensure_ascii=False)
    print(f'{len(comunicati)} comunicati letti ({", ".join(fonti)})')
    print(f'{len(partite)} partite in {len(per_girone)} gironi -> {cartella}')
    if senza:
        print(f'{len(senza)} partite senza girone noto (squadre mai viste negli scarichi LND), per esempio:')
        for s in senza[:10]:
            print('  ', s)


if __name__ == '__main__':
    main()
