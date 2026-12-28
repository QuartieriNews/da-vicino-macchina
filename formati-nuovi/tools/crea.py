"""crea.py <cartella> <QUARTIERE> <handle, oppure «Nome da vicino» se lo username non c'e' ancora> <titolo> : pagina HyperFrames del reel di carta (la durata viene da mix.json)"""
import sys,json,os,shutil,glob
d,q,h,ti=sys.argv[1:5]; K='/home/claude/lab/kit'; os.makedirs(f'{d}/assets/font',exist_ok=True)
dur=json.load(open(f'{d}/mix.json'))['dur']
for f in glob.glob(f'{K}/font/*.woff2'): shutil.copy(f,f'{d}/assets/font/')
shutil.copy('/home/claude/da-vicino-macchina/perche/kit/gsap.min.js',f'{d}/assets/')
for f in ('lab.js','carta.js'): shutil.copy(f'{K}/{f}',f'{d}/assets/')
imgs=''.join(f'<img src="assets/img/{os.path.basename(p)}">' for p in sorted(glob.glob(f'{d}/assets/img/*')))
css=open(f'{K}/base.css').read()+(open(f'{d}/stile.css').read() if os.path.exists(f'{d}/stile.css') else '')
open(f'{d}/index.html','w').write(f'''<!doctype html>
<html lang="it"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920"><title>{ti}</title>
<script src="assets/gsap.min.js"></script><script src="assets/lab.js"></script><script src="assets/carta.js"></script><script src="assets/parole.js"></script>
<style>
{css}
#imgs img{{position:absolute;left:0;top:0;width:2px;height:2px;opacity:.01}}
#brand,#segui{{left:50%;top:292px;transform:translateX(-50%);color:#fff6dc;white-space:nowrap;background:#2a1a2c;border-radius:40px}}
#brand{{font:700 34px/1 Osw;letter-spacing:3px;padding:12px 24px 12px}}#brand em{{font:italic 400 38px/1 Ser;letter-spacing:0;margin-left:8px}}
#segui{{font:700 40px/1 Osw;letter-spacing:1px;padding:16px 32px 18px;background:#d42a1e;opacity:0;box-shadow:0 8px 0 #0004}}#segui em{{display:block;font:italic 400 36px/1 Ser;letter-spacing:0;margin-top:8px;text-align:center}}
#prima{{left:50%;top:296px;transform:translateX(-50%);opacity:0;white-space:nowrap;font:400 74px/1 Abr;color:#2a1a2c;background:#fff6e0;padding:12px 30px 18px;box-shadow:0 6px 0 #0003}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{dur}" data-width="1080" data-height="1920">
<div id="imgs">{imgs}</div>
<span class="font" style="font-family:Abr">a</span><span class="font" style="font-family:Fel">a<i>a</i></span>
<canvas id="c" width="1080" height="1920"></canvas>
<div id="brand" class="ab">{q}<em>da vicino</em></div>
<div id="segui" class="ab">Segui {h if ' ' in h else '@'+h}<em>le storie del quartiere, ogni giorno</em></div>
<div id="prima" class="ab">ma prima…</div>
<div id="cap" class="ab"></div>
<audio id="mix" src="assets/mix.wav" data-start="0" data-duration="{dur}" data-track-index="1" data-volume="1"></audio>
</div>
<script src="scena.js"></script>
</body></html>
''')
