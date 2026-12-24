#!/bin/bash
# costruisci.sh: scrive la pagina di «Paparazzi» con la durata giusta
cd /home/claude/lab; cp r10-src/scena.js r10/scena.js
D=$(python3 -c "import json;print(json.loads(open('r10/assets/tempi.js').read()[10:-1])['dur'])")
I=$(for f in r10/assets/img/*.webp; do n=$(basename $f .webp); echo -n "<img data-n=\"$n\" src=\"assets/img/$n.webp\">"; done)
cat > r10/index.html <<H
<!doctype html>
<html lang="it"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920"><title>Paparazzi · I VIP del quartiere, Montesacro</title>
<script src="assets/gsap.min.js"></script><script src="assets/lab.js"></script><script src="assets/parole.js"></script><script src="assets/tempi.js"></script>
<style>
@font-face{font-family:Ant;src:url(assets/font/anton-latin-400-normal.woff2)}
@font-face{font-family:Mar;src:url(assets/font/permanent-marker-latin-400-normal.woff2)}
@font-face{font-family:Old;src:url(assets/font/old-standard-tt-latin-400-normal.woff2)}
@font-face{font-family:Old;src:url(assets/font/old-standard-tt-latin-700-normal.woff2);font-weight:700}
@font-face{font-family:Old;src:url(assets/font/old-standard-tt-latin-400-italic.woff2);font-style:italic}
@font-face{font-family:Jp;src:url(assets/font/noto-sans-jp-japanese-900-normal.woff2);unicode-range:U+3000-30FF}
@font-face{font-family:Jp;src:url(assets/font/noto-sans-jp-cyrillic-900-normal.woff2);unicode-range:U+0400-04FF}
@font-face{font-family:Bri;src:url(assets/font/bricolage-grotesque-latin-800-normal.woff2);font-weight:800}
@font-face{font-family:Osw;src:url(assets/font/oswald-latin-700-normal.woff2);font-weight:700}
@font-face{font-family:Ser;src:url(assets/font/instrument-serif-latin-400-italic.woff2);font-style:italic}
*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1920px;overflow:hidden;background:#0b0b0d}
#root{position:relative;width:1080px;height:1920px;overflow:hidden}#c{position:absolute;inset:0}.ab{position:absolute}
#imgs img{position:absolute;left:0;top:0;width:2px;height:2px;opacity:.01}
#brand{left:50%;top:150px;transform:translateX(-50%);font:700 34px/1 Osw;letter-spacing:3px;color:#111;white-space:nowrap;background:#ffd21f;padding:12px 22px}
#brand em{font:italic 400 38px/1 Ser;letter-spacing:0;margin-left:8px}
#cap{left:50%;top:1140px;width:1010px;text-align:center;font:800 72px/1.12 Bri;letter-spacing:-2px;color:#fff;transform-origin:50% 50%;text-shadow:0 4px 0 #000,0 0 22px #000c,0 0 6px #000}
#cap .w{display:inline-block;margin:0 2px}#cap .w.cur{color:#ffd21f}
#invito{left:50%;top:140px;opacity:0;white-space:nowrap;text-align:center;background:#ffd21f;color:#111;padding:14px 38px 18px;box-shadow:0 10px 0 #0005;transform:translateX(-50%)}#invito b{display:block;font:800 48px/1.1 Bri;letter-spacing:-1.5px}#invito span{display:block;font:800 33px/1.2 Bri}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="$D" data-width="1080" data-height="1920">
<div id="imgs">$I<img data-n="grana" src="assets/grana.png"></div>
<canvas id="c" width="1080" height="1920"></canvas>
<div id="brand" class="ab">MONTESACRO<em>da vicino</em></div>
<div id="invito" class="ab"><b>Segui @montesacrodavicino</b><span>storie vere del tuo quartiere</span></div>
<div id="cap" class="ab"></div>
<audio id="mix" src="assets/mix.wav" data-start="0" data-duration="$D" data-track-index="1" data-volume="1"></audio>
</div>
<script src="scena.js"></script>
</body></html>
H
