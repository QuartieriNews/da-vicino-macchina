import os,json
R='/home/claude/lab/r6'; T=json.loads(open(f'{R}/assets/tempi.js').read()[10:-1]); im=''.join(f'<img data-n="{f[:-5]}" src="assets/img/{f}">' for f in sorted(os.listdir(f'{R}/assets/img')))
open(f'{R}/index.html','w').write(open(f'/home/claude/lab/r6-pietra/pagina.modello.html').read().replace('DURATA',str(T['dur'])).replace('IMMAGINI',im))
