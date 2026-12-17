"""Dati delle due rubriche del calcio per i 6 account «da vicino» online.

  venerdì  «Tutti al campo»: al massimo 3 partite in casa nel weekend che arriva (da venerdì a lunedì; le categorie più
           alte, una per società), con la classifica LND e un motivo per andarci;
  martedì  «La schedina del quartiere»: i risultati del weekend appena giocato (da venerdì a lunedì), una riga per
           società (la categoria più alta con risultato), poi altre categorie fino a 13 righe.

Fonti: i file scaricati da gare.lnd.it (lnd_scarica.py o lnd_importa.py, cartella config.LND), i campi geocodificati
(dati/geocache.json) e l'elenco delle società con il loro quartiere (dati/societa-quartieri.json).

  python3 quartieri_dati.py                      finestre calcolate da oggi
  python3 quartieri_dati.py --oggi 2026-12-10    come se fosse quel giorno (giovedì: weekend 11-14 dicembre)
  python3 quartieri_dati.py --venerdi 2026-12-11 --martedi 2026-12-11    venerdì di inizio di ciascuna finestra
-> $QN_CALCIO_LAVORO/dati/<slug>.json per account, più un riepilogo a schermo
"""
import argparse
import collections
import datetime as dt
import json
import os
import re
import subprocess

import config
import lnd
from nomi import bello as _bello, categoria, via, BASE

OUT = config.DATI
os.makedirs(OUT, exist_ok=True)

NOMI2 = {'ATL. Play Selva Candida': 'Atletico Play Selva Candida', 'Castel S.ELIA L.graziosi': "Castel Sant'Elia", 'Cinecitta Bettini': 'Cinecittà Bettini',
         "Citta'di Ostia": 'Città di Ostia', 'College Ardea FOOTB. Club': 'College Ardea Football Club', 'Cvn Casal Bernocchi': 'CVN Casal Bernocchi',
         'Fc Truppian': 'FC Truppian', 'G.S. VV.F. "F. Sorgini"': 'GS VVF Sorgini', 'Jem S Soccer Academy': "Jem's Soccer Academy",
         'La Pisana Calcioa 5': 'La Pisana Calcio a 5', 'La Sbofarda Fc': 'La Sbofarda FC', 'Magnitudo Fccg': 'Magnitudo FCCG', 'Mysp': 'MYSP',
         'O.I.R': 'OIR', 'Pol.atletico Diritti': 'Polisportiva Atletico Diritti', 'REAL100CELLE': 'Real100celle', 'Rome City Ssd a R. L': 'Rome City',
         'Spes Mundial F.C': 'Spes Mundial FC', 'Vis Bracciano F.C': 'Vis Bracciano FC', 'Virtus Santa Maria a': 'Virtus Santa Maria',
         'Fiumicino S.C. 1926': 'Fiumicino SC 1926', 'Ac Fregene': 'AC Fregene', 'Accademy Giovannicastello': 'Accademy Giovanni Castello', 'R. Morandi': 'R. Morandi'}


def bello(n):
    b = _bello(n)
    return NOMI2.get(b, b)

ACCOUNT = {  # quartiere: (slug, municipio, colore dell'account dal kit)
    'Prati': ('prati', 'I', '#8E3B46'), 'Montesacro': ('montesacro', 'III', '#4F6B3A'), 'Centocelle': ('centocelle', 'V', '#6A4C8C'),
    'Garbatella': ('garbatella', 'VIII', '#84406F'), 'Ostia': ('ostia', 'X', '#1F6E9C'), 'Monteverde': ('monteverde', 'XII', '#2F6B45')}

_TUTTE, STAND, AGGIORNATO = lnd.carica()
PM = [m for m in _TUTTE if not m.get('isRest')]
CN = lnd.campionati()
CAN = lnd.canonico(lnd.pulisci(lnd.squadra(m.get(l))[0]) for m in PM for l in ('home', 'away') if m.get(l))


def chiave(nome):
    k = lnd.pulisci(lnd.squadra(nome)[0])
    return CAN.get(k, k) if k else k


def champ(m):
    return m.get('champ') or CN.get(m.get('champ_code'), m.get('champ_code') or '')


def bambini(m):
    return any(b in champ(m).upper() for b in BASE)


SQ = json.load(open(os.path.join(config.DATI_FISSI, 'societa-quartieri.json')))
CLUB = collections.defaultdict(set)
SOCIAL = {}
for r in SQ:
    if r['Quartiere online']:
        CLUB[r['Quartiere online']].add(r['Società'])
    SOCIAL[r['Società']] = r.get('Instagram') or ''

# ------------------------------------------------------------------ classifiche LND (le più recenti scaricate, in STAND)
_n = lambda x: re.sub(r'[^A-Z0-9]', '', (x or '').upper())


def posizione(m, lato):
    st = STAND.get((m.get('champ_code'), m.get('girone')))
    if not st:
        return None, None, None
    t = _n(m[lato])
    for r in st:
        if _n(r['team']) == t or (len(t) >= 18 and _n(r['team']).startswith(t[:18])):
            return r['position'], r['points'], len(st)
    return None, None, len(st)


# ------------------------------------------------------------------ testi
PICC = {'di', 'de', 'del', 'della', 'dei', 'delle', 'degli', 'a', 'e', 'in', 'al', 'alla'}


def campo(nome):
    if re.search(r'S\.?MARIA', nome or '', re.I) and 'VIRTUS' in (nome or '').upper():
        return 'Campo Virtus Santa Maria'
    nome = re.sub(r'\s*"[A-Za-z]"', '', nome or '')
    s = re.sub(r'\((SINTEX|SIN|SINT|ERBA ART\.?|NATURALE|ERBA)\)?|\(.*?\)', '', nome or '').strip(' .-')
    s = re.sub(r'\s*(SINTEX|SINT)$', '', s).strip()
    s = re.sub(r'^(C\.?S\.?|CAMPO|STADIO|CENTRO SPORTIVO|C\.?\s?SPORTIVO)\s+', '', s, flags=re.I).strip()
    w = []
    for i, p in enumerate(s.split()):
        lp = p.lower()
        w.append(lp if (i and lp in ('di', 'de', 'del', 'della', 'dei', 'e')) else (p if re.fullmatch(r'[A-Z]\.?[A-Z]?\.?', p) and len(p) <= 3 else p.capitalize()))
    s = ' '.join(w)
    return ('Campo ' + s) if s and not re.match(r'(Stadio|Centro|Campo|Parrocchia|Oratorio|Polisportiva|Sporting|Salaria|Blu|Village)', s) and not re.search(r'Village|Center|Stadium|Arena', s) else s


def indirizzo(a):
    s = (a or '').split(',')[0].strip()
    w = s.split()
    if not w:
        return ''
    out = [w[0].lower()]
    for p in w[1:]:
        lp = p.lower()
        if re.fullmatch(r"\d+\w*(/\d+\w*)?", p):
            out.append(p.lower())
        elif lp in PICC:
            out.append(lp)
        elif "'" in p:
            a1, b1 = p.split("'", 1)
            out.append((a1.lower() if a1.lower() in ('dell', 'dall', 'sull', 'nell', 'all', 'd') else a1.capitalize()) + "'" + b1.capitalize())
        else:
            out.append(p.capitalize())
    return ' '.join(out).replace('Snc', 'snc').replace('Km.', 'km').replace('Km', 'km').replace('via Lungotevere', 'lungotevere')


GIORNI = ['lunedì', 'martedì', 'mercoledì', 'giovedì', 'venerdì', 'sabato', 'domenica']

# ------------------------------------------------------------------ logo delle società (play.lnd.it), ingrandito
IMG = config.IMG
os.makedirs(IMG, exist_ok=True)
NO_LOGO = {'FUTBOL MONTESACRO'}          # lo stemma PlayLND porta la scritta di un'altra società: iniziali


def logo(url, chiave_club, file_nome):
    if not url or chiave_club in NO_LOGO or 'generico' in url:      # stemma generico LND: meglio le iniziali
        return None
    dst = f'{IMG}/{file_nome}-hd.png'
    if os.path.exists(dst):
        return os.path.basename(dst)
    tmp = f'{IMG}/.scarico-{file_nome}'
    r = subprocess.run(['curl', '-s', '-m', '20', '-f', '-A', config.UA, '-o', tmp, url], capture_output=True)
    if r.returncode or not os.path.exists(tmp) or os.path.getsize(tmp) < 300:
        return None
    r = subprocess.run(['convert', tmp, '-resize', '400%', '-unsharp', '0x1', dst], capture_output=True)
    os.remove(tmp)
    return os.path.basename(dst) if r.returncode == 0 and os.path.exists(dst) else None


def sigla(nome):
    p = [w for w in re.split(r'[\s\-]+', nome) if w and w[0].isalpha() and w.lower() not in PICC]
    return (''.join(w[0] for w in p[:2]) or nome[:2]).upper()


def slugify(s):
    return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')


# ------------------------------------------------------------------ venerdì: partite in casa del weekend
def perche(m, ph, pa, nh, na, derby, top_q, lab):
    if derby:
        return 'Derby di quartiere'
    if ph == 1:
        return 'La capolista gioca in casa'
    if pa == 1:
        return 'Arriva la capolista'
    if ph and pa and ph <= 4 and pa <= 4:
        return "Sfida d'alta classifica"
    if ph and ph <= 3:
        return 'In casa una delle prime'
    if pa and pa <= 3:
        return 'Arriva una delle prime'
    if ph and pa and abs(ph - pa) <= 2:
        return 'Scontro diretto in classifica'
    if top_q:
        return 'La categoria più alta del quartiere'
    if ph and nh and ph >= nh - 2:
        return 'In casa per risalire'
    if 'femminile' in lab:
        return 'Il calcio femminile del quartiere'
    if lab.startswith('Under'):
        return 'I giovani del quartiere'
    if lab.startswith('Calcio a 5'):
        return 'Calcio a 5 sotto casa'
    return 'Si gioca sotto casa'


def venerdi(q, dal, al):
    slug, mun, col = ACCOUNT[q]
    clubs = CLUB[q]
    cand = []
    for m in PM:
        if not (dal <= (m.get('date') or '')[:10] <= al):
            continue
        k = chiave(m['home'])
        if k not in clubs or bambini(m):
            continue
        mm = lnd.mun(m.get('fieldAddress'))
        if mm is None and m.get('fieldAddress'):
            SENZA_MUN.add(m['fieldAddress'])
        if mm != mun:
            continue
        lab, rank = categoria(champ(m))
        cand.append((rank, m, k, lab))
    cand.sort(key=lambda x: (x[0], x[1]['date'], x[1].get('time') or ''))
    scelte, usati = [], set()
    for rank, m, k, lab in cand:
        if k in usati:
            continue
        scelte.append((rank, m, k, lab)); usati.add(k)
        if len(scelte) == 3:
            break
    out = []
    top_rank = scelte[0][0] if scelte else None
    for rank, m, k, lab in scelte:
        ph, pth, nh = posizione(m, 'home'); pa, pta, na = posizione(m, 'away')
        ka = chiave(m['away'])
        _, sqh = lnd.squadra(m['home'])
        casa, ospite = bello(m['home']), bello(m['away'])
        out.append(dict(
            data=m['date'][:10], ora=(m.get('time') or '')[:5].replace(':', '.'), cat=lab + (f' · squadra {sqh}' if sqh else ''),
            rank=rank, casa=casa, ospite=ospite,
            lc=logo(m.get('homeLogo'), k, slugify(casa)), lo=logo(m.get('awayLogo'), ka, slugify(ospite)),
            sc=sigla(casa), so=sigla(ospite),
            pc=f'{ph}ª in classifica' if ph else '', po=f'{pa}ª in classifica' if pa else '',
            punti=[pth, pta], campo=campo(m.get('field')), via=indirizzo(m.get('fieldAddress')),
            perche=perche(m, ph, pa, nh, na, ka in clubs, (rank == top_rank and not out), lab), ig=[SOCIAL.get(k, ''), SOCIAL.get(ka, '')],
            id=m['id']))
    out.sort(key=lambda x: (x['data'], x['ora']))
    return out, len(cand)


# ------------------------------------------------------------------ martedì: risultati del weekend appena giocato
def martedi(q, dal, al, n=13):
    clubs = CLUB[q]
    per_club = collections.defaultdict(list)
    for m in PM:
        if not (dal <= (m.get('date') or '')[:10] <= al) or bambini(m):
            continue
        if not (m.get('isPlayed') and m.get('resultState') in (2, 4)) or m['homeGoals'] is None:
            continue
        kh, ka = chiave(m['home']), chiave(m['away'])
        for k, lato in ((kh, 'h'), (ka, 'a')):
            if k in clubs:
                lab, rank = categoria(champ(m))
                _, sq = lnd.squadra(m['home' if lato == 'h' else 'away'])
                per_club[k].append((rank + (0.01 * ord(sq) if sq else 0), m, lato, lab))
    for k in per_club:
        per_club[k].sort(key=lambda x: x[0])
    righe, presi = [], set()
    giro = 0
    while len(righe) < n:
        nuovi = []
        for k, lst in per_club.items():
            if giro < len(lst):
                nuovi.append((lst[giro], k))
        if not nuovi:
            break
        nuovi.sort(key=lambda x: x[0][0])
        for (rank, m, lato, lab), k in nuovi:
            if m['id'] in presi:
                continue
            presi.add(m['id'])
            kh, ka = chiave(m['home']), chiave(m['away'])
            mont = ('h' if kh in clubs else '') + ('a' if ka in clubs else '')
            righe.append(dict(cat=lab, casa=bello(m['home']), ospite=bello(m['away']), gh=m['homeGoals'], ga=m['awayGoals'],
                              ms=mont, derby=len(mont) == 2, stato='ufficiale' if m['resultState'] == 4 else 'referto',
                              rank=rank, data=m['date'][:10], ig=[SOCIAL.get(kh, ''), SOCIAL.get(ka, '')],
                              id=m['id']))
            if len(righe) == n:
                break
        giro += 1
    righe.sort(key=lambda x: (x['rank'], x['data'], x['casa']))
    return righe, len(per_club)


SENZA_MUN = set()


def principale():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--oggi', help='giorno da cui calcolare le due finestre (AAAA-MM-GG; di solito oggi)')
    ap.add_argument('--venerdi', help='venerdì di inizio del weekend delle partite in casa (AAAA-MM-GG)')
    ap.add_argument('--martedi', help='venerdì di inizio del weekend dei risultati (AAAA-MM-GG)')
    a = ap.parse_args()
    v0, v1 = (config.data(a.venerdi), config.data(a.venerdi) + dt.timedelta(3)) if a.venerdi else config.finestra_venerdi(a.oggi)
    m0, m1 = (config.data(a.martedi), config.data(a.martedi) + dt.timedelta(3)) if a.martedi else config.finestra_martedi(a.oggi)
    print(f'Partite in casa {v0}..{v1} · risultati {m0}..{m1} · dati LND scaricati il {AGGIORNATO}')
    for q in ACCOUNT:
        v, nc = venerdi(q, v0.isoformat(), v1.isoformat())
        r, ncl = martedi(q, m0.isoformat(), m1.isoformat())
        slug = ACCOUNT[q][0]
        json.dump(dict(quartiere=q, slug=slug, municipio=ACCOUNT[q][1], colore=ACCOUNT[q][2],
                       finestra_venerdi=[v0.isoformat(), v1.isoformat()], finestra_martedi=[m0.isoformat(), m1.isoformat()],
                       aggiornato=(AGGIORNATO or '')[:10], venerdi=v, martedi=r),
                  open(f'{OUT}/{slug}.json', 'w'), ensure_ascii=False, indent=1)
        print(f'\n### {q} · venerdì: {len(v)} partite (candidate {nc}) · martedì: {len(r)} righe da {ncl} società')
        for x in v:
            print('  V', x['data'], x['ora'], x['cat'], '|', x['casa'], '-', x['ospite'], '|', x['pc'], '/', x['po'], '|', x['campo'], '·', x['via'], '|', x['perche'], '| logo', bool(x['lc']), bool(x['lo']))
        for x in r:
            print('  M', x['cat'][:26].ljust(26), x['casa'][:24].ljust(24), x['gh'], '-', x['ga'], x['ospite'][:24].ljust(24), x['ms'], 'DERBY' if x['derby'] else '', x['stato'])
    if SENZA_MUN:
        print('\nATTENZIONE: campi a Roma senza municipio (lanciare geocodifica.py e rifare):')
        for x in sorted(SENZA_MUN):
            print('  ', x)


if __name__ == '__main__':
    principale()
