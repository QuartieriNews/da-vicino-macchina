"""Le date delle giornate per campionato, dal calendario salvato con ogni scarico (campo «matchdays»):
serve a sapere quando si ferma e quando riprende ogni categoria (pausa di Natale, Pasqua, fine stagione).

  python3 calendario_giornate.py --dal 2026-12-01 --al 2027-01-31
"""
import argparse
import collections
import glob
import json
import os

import config


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--dal', default='2026-12-01')
    ap.add_argument('--al', default='2027-01-31')
    ap.add_argument('--taglio', default='2026-12-24', help='inizio della pausa da cercare')
    a = ap.parse_args()
    date = collections.defaultdict(set)
    nomi = {}
    for f in glob.glob(os.path.join(config.LND, '**', '*.json'), recursive=True):
        try:
            d = json.load(open(f))
        except ValueError:
            continue
        if not isinstance(d, dict) or not d.get('matchdays') or isinstance(d.get('champ'), dict):
            continue
        nomi[d['champ']] = d.get('champ_name') or d['champ']
        for md in d['matchdays']:
            if md.get('startDate'):
                date[d['champ']].add(md['startDate'])
    for c in sorted(date, key=lambda c: nomi[c]):
        ds = sorted(date[c])
        prima = [x for x in ds if a.dal <= x < a.taglio]
        dopo = [x for x in ds if a.taglio <= x <= a.al]
        print(f'{nomi[c][:34]:34} ultime prima del taglio: {", ".join(prima[-2:]) or "-":24} dal taglio in poi: {", ".join(dopo[:3]) or "-"}')


if __name__ == '__main__':
    main()
