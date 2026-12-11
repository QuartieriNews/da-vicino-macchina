"""Mette nel pacco uscite i sei video di una rubrica del calcio, dopo il sì di Riccardo.

Regole del pacco: documento di progetto claude/regia-da-vicino.md, sezione 4 (ramo «uscite» di questo repository).
Ricodifica come prepara.py della macchina (1080×1920, H.264 CRF 24, AAC 128k 48 kHz, -14 LUFS, faststart: 12-15 MB)
e aggiunge a uscite.json una riga per account, saltando quelle già presenti (stesso id, data e account).

  python3 pacco_calcio.py --rubrica venerdi --data 2026-12-11 --approvato 2026-12-10 --clone ~/uscite-repo
  python3 pacco_calcio.py --rubrica martedi --data 2026-12-15 --approvato 2026-12-15 --clone ~/uscite-repo

--clone è il clone leggero del ramo uscite (vedi README). Lo script non fa commit né invio: li stampa.
"""
import argparse
import json
import os
import subprocess

import config

ASSET = {'prati': '1537526532766844', 'ostia': '1513398131854110', 'monteverde': '1566182336569266',
         'garbatella': '1455531090982668', 'centocelle': '2416500298392574', 'montesacro': '186985518337675'}
ORDINE = ['prati', 'ostia', 'monteverde', 'garbatella', 'centocelle', 'montesacro']      # un account ogni 5 minuti
RUBRICHE = {
    'venerdi': dict(nome='Tutti al campo', prefisso='tutti-al-campo', inizio=(18, 30)),
    'martedi': dict(nome='La schedina del quartiere', prefisso='la-schedina', inizio=(15, 0)),
}


def ricodifica(src, dst):
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', src,
                    '-vf', 'scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2,setsar=1',
                    '-c:v', 'libx264', '-preset', 'medium', '-crf', '24', '-pix_fmt', 'yuv420p', '-r', '30',
                    '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-c:a', 'aac', '-b:a', '128k', '-ar', '48000',
                    '-movflags', '+faststart', dst], check=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--rubrica', choices=RUBRICHE, required=True)
    ap.add_argument('--data', required=True, help='giorno di uscita (AAAA-MM-GG)')
    ap.add_argument('--approvato', required=True, help='giorno del sì di Riccardo (AAAA-MM-GG)')
    ap.add_argument('--clone', required=True, help='clone del ramo uscite (con uscite.json)')
    ap.add_argument('--inizio', help='ora del primo post (HH:MM), se diversa da quella della rubrica')
    a = ap.parse_args()
    R = RUBRICHE[a.rubrica]
    clone = os.path.expanduser(a.clone)
    batch = json.load(open(os.path.join(config.LOTTO, f'batch-{a.rubrica}.json')))
    did = json.load(open(os.path.join(config.LOTTO, f'didascalie-{a.rubrica}.json')))
    file_di = {r['audio'].rsplit('traccia-', 1)[1][:-4]: r['file'] for r in batch}   # quartiere -> nome del video
    subprocess.run(['git', '-C', clone, 'sparse-checkout', 'add', f'/{a.data}/'], check=True)
    os.makedirs(os.path.join(clone, a.data), exist_ok=True)
    uscite_f = os.path.join(clone, 'uscite.json')
    uscite = json.load(open(uscite_f))
    gia = {(x['id'], x['data'], x['account']) for x in uscite}
    h0, m0 = (int(x) for x in a.inizio.split(':')) if a.inizio else R['inizio']
    nuove = []
    for i, acc in enumerate(ORDINE):
        pid = f"{R['prefisso']}-{acc}-{a.data}"
        rel = f'{a.data}/{acc}--{pid}.mp4'
        if (pid, a.data, acc) in gia:
            print('già nel pacco:', rel)
            continue
        src = os.path.join(config.CONSEGNA, a.rubrica, file_di[acc] + '.mp4')
        ricodifica(src, os.path.join(clone, rel))
        mm = m0 + 5 * i
        nuove.append(dict(data=a.data, account=acc, asset_id=ASSET[acc], ora=f'{h0 + mm // 60:02d}:{mm % 60:02d}', id=pid,
                          rubrica=R['nome'], formato='reel', file=rel, didascalia=did[acc], approvato_il=a.approvato))
        print(rel, os.path.getsize(os.path.join(clone, rel)) // 2 ** 20, 'MB', flush=True)
    uscite += nuove
    uscite.sort(key=lambda x: (x['data'], x['ora']))
    json.dump(uscite, open(uscite_f, 'w'), ensure_ascii=False, indent=1)
    print(f'{len(nuove)} righe aggiunte. Ora:\n  cd {clone} && git add -A && git commit -m "Pacco uscite: {R["nome"]} {a.data}" '
          f'&& git -c push.negotiate=true push origin uscite\n(se rifiutato: git pull --rebase origin uscite e di nuovo il push; mai --force)')


if __name__ == '__main__':
    main()
