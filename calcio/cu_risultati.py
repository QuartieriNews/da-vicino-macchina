"""Piano B per «La schedina del quartiere»: i risultati ufficiali dai comunicati del CR Lazio e della Delegazione di Roma.

I risultati del weekend escono nei comunicati: Eccellenza e Promozione di solito il martedì o mercoledì, Prima,
Seconda, Juniores, Under 18 e femminile il giovedì verso le 15, giovanili e calcio a 5 nei comunicati delle loro
sezioni. Lo script cerca nell'archivio https://comunicatilazio.it i comunicati con «risultati» pubblicati nei giorni
indicati, legge le tabelle «RISULTATI UFFICIALI GARE DEL …» (due colonne per pagina) e scrive le partite giocate nel
formato di lnd.py (resultState 4 = risultato ufficiale), riconoscendo campionato e girone dalle squadre.

  python3 cu_risultati.py --dal 2026-12-11 --al 2026-12-14 --storico /home/claude/lnd
  (default: comunicati pubblicati dal giorno dopo --al a oggi)
"""
import argparse
import collections
import datetime as dt
import hashlib
import json
import os
import re

import config
from cu_programma import contesto, elenco, testo

RIS = r'(\d{1,2}\s?[-–]\s?\d{1,2}|N\.D\.I\.C\.|PR\.RIC\.|V\.D\.G\.S\.|N\.P\.|RINV\.?|SOSP\.?|-\s{2,}U\b)'   # «-   U»: gara sospesa, risultato da definire
DATA = re.compile(r'GARE DEL\s+(\d{1,2})/(\d{1,2})/(\d{4})')


def dividi(lato):
    """«CASA  - OSPITE  2-1»: la lineetta che separa le squadre è quella preceduta da più spazi."""
    m = re.match(r'^\s*(.+?)\s+' + RIS + r'\s*$', lato)
    if not m:
        return None
    corpo, ris = m.group(1), m.group(2)
    trattini = [(len(x.group(1)), x.start(), x.end()) for x in re.finditer(r'(\s*)-\s', corpo)]
    if not trattini:
        return None
    _, i, j = max(trattini, key=lambda t: (t[0], t[1]))
    casa, ospite = re.sub(r'^\(\d+\)\s*', '', corpo[:i].strip()), corpo[j:].strip()   # «(1)» = nota a piè di pagina
    casa, ospite = casa.lstrip('*').strip(), ospite.lstrip('*').strip()                 # «*SQUADRA»: nota del comunicato
    return (casa, ospite, ris) if casa and ospite else None


C5 = re.compile(r'^\s*(?:(\d{1,2})/(\d{1,2})/(\d{2})\s+\d+/[AR]\s+)?(\S.*?)\s{2,}(\S.*?)\s{2,}'
                r'(\d{1,2}\s*-\s*\d{1,2}|N\.D\.I\.C\.|PR\.RIC\.|N\.P\.|RINV\.?|SOSP\.?)\s*$')


def righe_risultati(t):
    sezione, data, gironi, data_c5, girone_c5, codice_c5 = '', None, ['', ''], None, '', None
    for l in t.split('\n'):
        s = l.strip()
        cc = re.match(r'^\s*CAMPIONATO:\s*(\S+)\s+(.*\S)', l)      # calcio a 5: «CAMPIONATO: E5 C5 MASC SERIE "C1"»
        if cc:
            codice_c5, sezione = cc.group(1), cc.group(2)
            continue
        gc = re.match(r'^\s*GIRONE:\s*(\S+)', l)
        if gc:
            girone_c5 = gc.group(1)
            continue
        # calcio a 5 (CR Lazio e Delegazione di Roma): «27/11/26 9/A CASA   OSPITE   7 - 1», una colonna
        c = C5.match(l)
        if c and ' - ' not in c.group(4) + c.group(5) and not c.group(5).startswith('-'):
            if c.group(1):
                data_c5 = f'{2000 + int(c.group(3))}-{int(c.group(2)):02d}-{int(c.group(1)):02d}'
            if data_c5:
                yield dict(sezione=sezione, girone=girone_c5, data=data_c5, home=c.group(4).lstrip('*').strip(), away=c.group(5).lstrip('*').strip(),
                           ris=re.sub(r'\s+', '', c.group(6)), codice=codice_c5)
            continue
        d = DATA.search(l)
        if d:
            data = f'{d.group(3)}-{int(d.group(2)):02d}-{int(d.group(1)):02d}'
            continue
        g = re.findall(r'GIRONE\s+(\S+)\s+-\s+\d+\s+Giornata', l)
        if g:
            gironi = (g + [''])[:2]
            continue
        if s and not re.search(r'\d|-', s) and len(s) < 60 and s[0].isupper() and not s.isupper():
            sezione = s          # titolo del campionato («Prima categoria»), centrato
            continue
        if not data:
            continue
        # le due colonne: la sinistra finisce con il primo risultato dopo la colonna 50
        m = re.match(r'^(.{40,}?\s{2,}' + RIS + r')(\s{2,}.*)?$', l)
        lati = [m.group(1), m.group(3) or ''] if m else [l]
        for k, lato in enumerate(lati):
            r = dividi(lato) if lato.strip() else None
            if r:
                yield dict(sezione=sezione, girone=gironi[min(k, 1)], data=data, home=r[0], away=r[1], ris=r[2])


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--dal', required=True)
    ap.add_argument('--al', required=True)
    ap.add_argument('--pubblicati-dal')
    ap.add_argument('--storico', default=config.LND)
    a = ap.parse_args()
    pub_dal = a.pubblicati_dal or (config.data(a.al) + dt.timedelta(1)).isoformat()
    lavoro = os.path.join(config.LAVORO, 'comunicati')
    os.makedirs(lavoro, exist_ok=True)
    chiave, dove, stemma, nomi = contesto(a.storico)
    comunicati = sorted(elenco(pub_dal, dt.date.today().isoformat(), filtro=r'risultat|giustizia'), key=lambda x: (x['publication_date'], x['id']))
    partite, senza, fonti = {}, [], []
    for x in comunicati:
        t, nome = testo(x, lavoro)
        fonti.append(nome)
        for r in righe_risultati(t):
            if not (a.dal <= r['data'] <= a.al):
                continue
            g = dove(r)
            if not g:
                senza.append(f"{r['sezione']} {r['girone']}: {r['home']} - {r['away']} {r['ris']}")
                continue
            gol = re.match(r'(\d+)\s?[-–]\s?(\d+)$', r['ris'])
            k = (g, chiave(r['home']), chiave(r['away']))
            partite[k] = dict(id='cu-' + hashlib.md5(repr(k).encode()).hexdigest()[:12], date=r['data'], time=None,
                              home=r['home'], away=r['away'], homeGoals=int(gol.group(1)) if gol else None,
                              awayGoals=int(gol.group(2)) if gol else None, isPlayed=bool(gol), resultState=4 if gol else 0,
                              isRest=False, homeLogo=stemma.get(chiave(r['home'])), awayLogo=stemma.get(chiave(r['away'])),
                              note=None if gol else r['ris'], fonte=nome)
    cartella = os.path.join(config.LND, dt.datetime.now().strftime('%Y%m%d-%H%M') + '-cu-risultati')
    os.makedirs(cartella, exist_ok=True)
    per = collections.defaultdict(list)
    for (g, _, _), p in partite.items():
        per[g].append(p)
    for (c, g), ms in per.items():
        json.dump({'champ': c, 'champ_name': nomi[(c, g)], 'girone': g, 'scaricato': dt.datetime.now().isoformat(timespec='seconds'),
                   'fonte': 'risultati ufficiali dai comunicati CR Lazio e Delegazione di Roma', 'standings': None, 'matches': ms},
                  open(os.path.join(cartella, (c + '_' + g).encode().hex() + '.json'), 'w'), ensure_ascii=False)
    giocate = sum(1 for p in partite.values() if p['isPlayed'])
    print(f'{len(comunicati)} comunicati con risultati ({", ".join(fonti)})')
    print(f'{giocate} risultati ufficiali ({len(partite) - giocate} senza punteggio) in {len(per)} gironi -> {cartella}')
    if senza:
        print(f'{len(senza)} righe senza girone noto, per esempio:')
        for s in senza[:8]:
            print('  ', s)


if __name__ == '__main__':
    main()
