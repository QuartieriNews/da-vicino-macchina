"""Rifà dati/gironi-quartieri.json: i gironi (campionato, girone) in cui gioca almeno una società dei 6 quartieri,
con i nomi LND delle loro squadre (servono a lnd_browser.js per tenere solo le partite che ci interessano).

Si lancia dopo uno scarico completo (lnd_scarica.py --tutti), per esempio a inizio mese o quando partono
seconde fasi e coppe: un girone nuovo non scaricato vuol dire partite che mancano nei video.

  python3 gironi.py
"""
import collections
import json
import os

import config
import quartieri_dati as qd


def main():
    G = collections.defaultdict(lambda: dict(quartieri=set(), societa=set(), squadre=set()))
    for m in qd.PM:
        if qd.bambini(m):
            continue
        for lato in ('home', 'away'):
            k = qd.chiave(m.get(lato))
            for q, cl in qd.CLUB.items():
                if k in cl:
                    g = G[(m.get('champ_code'), m.get('girone'))]
                    g['quartieri'].add(q)
                    g['societa'].add(k)
                    g['squadre'].add(m[lato])
    out = [dict(campionato=c, girone=g, nome=qd.champ({'champ_code': c}), quartieri=sorted(v['quartieri']),
                societa=sorted(v['societa']), squadre=sorted(v['squadre']))
           for (c, g), v in sorted(G.items(), key=lambda x: (str(x[0][0]), str(x[0][1])))]
    f = os.path.join(config.DATI_FISSI, 'gironi-quartieri.json')
    json.dump(out, open(f, 'w'), ensure_ascii=False, indent=1)
    print(len(out), 'gironi ->', f)


if __name__ == '__main__':
    main()
