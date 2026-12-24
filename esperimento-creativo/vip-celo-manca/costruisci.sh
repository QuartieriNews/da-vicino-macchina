#!/bin/bash
# costruisci.sh: unisce i pezzi della scena e scrive la pagina con la durata giusta
cd /home/claude/lab; cat r9-src/texture.js r9-src/scena.js > r9/scena.js
D=$(python3 -c "import json;print(json.loads(open('r9/assets/tempi.js').read()[10:-1])['dur'])")
cat > r9/index.html <<H
<!doctype html>
<html lang="it"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920"><title>Celo, manca · I VIP del quartiere, Montesacro</title>
<script src="assets/gsap.min.js"></script><script src="assets/lab.js"></script><script src="assets/parole.js"></script><script src="assets/tempi.js"></script>
<style>
@font-face{font-family:Shr;src:url(assets/font/shrikhand-latin-400-normal.woff2)}
@font-face{font-family:Goc;src:url(assets/font/gochi-hand-latin-400-normal.woff2)}
@font-face{font-family:Bow;src:url(assets/font/bowlby-one-latin-400-normal.woff2)}
@font-face{font-family:Bar;src:url(assets/font/barlow-condensed-latin-700-normal.woff2);font-weight:700}
@font-face{font-family:Bar7;src:url(assets/font/barlow-condensed-latin-700-normal.woff2)}
@font-face{font-family:Cin;src:url(assets/font/cinzel-latin-600-normal.woff2);font-weight:600}
@font-face{font-family:Bri;src:url(assets/font/bricolage-grotesque-latin-800-normal.woff2);font-weight:800}
@font-face{font-family:Osw;src:url(assets/font/oswald-latin-700-normal.woff2);font-weight:700}
@font-face{font-family:Ser;src:url(assets/font/instrument-serif-latin-400-italic.woff2);font-style:italic}
*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1920px;overflow:hidden;background:#8fc3ac}
#root{position:relative;width:1080px;height:1920px;overflow:hidden}#c{position:absolute;inset:0}.ab{position:absolute}
#imgs img{position:absolute;left:0;top:0;width:2px;height:2px;opacity:.01}
#brand{left:50%;top:176px;transform:translateX(-50%);font:700 34px/1 Osw;letter-spacing:3px;color:#fff3dc;white-space:nowrap;background:#171d4e;padding:13px 24px 13px;border-radius:40px}
#brand em{font:italic 400 38px/1 Ser;letter-spacing:0;margin-left:8px}
#cap{left:50%;top:1300px;width:1000px;text-align:center;font:800 66px/1.16 Bri;letter-spacing:-2px;color:#fff3dc;transform-origin:50% 50%}
#cap .w{display:inline-block;background:#171d4e;padding:2px 12px 10px;margin:0 -7px 6px}#cap .w.cur{color:#ffb92e}
#invito{left:50%;top:128px;opacity:0;white-space:nowrap;text-align:center;background:#fffaf0;color:#171d4e;padding:14px 38px 18px;box-shadow:0 10px 0 #0004;transform:translateX(-50%)}#invito b{display:block;font:800 48px/1.1 Bri;letter-spacing:-1.5px}#invito span{display:block;font:800 33px/1.2 Bri;color:#ef5a29}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="$D" data-width="1080" data-height="1920">
<div id="imgs"><img data-n="flaiano" src="assets/img/flaiano.webp"><img data-n="pipa" src="assets/img/pipa.webp"><img data-n="peppino" src="assets/img/peppino.webp"><img data-n="bassani" src="assets/img/bassani.webp"><img data-n="targa" src="assets/img/targa.webp"><img data-n="grana" src="assets/grana.png"></div>
<canvas id="c" width="1080" height="1920"></canvas>
<div id="brand" class="ab">MONTESACRO<em>da vicino</em></div>
<div id="invito" class="ab"><b>Segui @montesacrodavicino</b><span>e completa l'album con noi</span></div>
<div id="cap" class="ab"></div>
<audio id="mix" src="assets/mix.wav" data-start="0" data-duration="$D" data-track-index="1" data-volume="1"></audio>
</div>
<script src="scena.js"></script>
</body></html>
H
