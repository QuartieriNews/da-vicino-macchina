#!/bin/bash
# costruisci.sh: unisce i pezzi della scena e scrive la pagina con la durata giusta
cd /home/claude/lab; { cat r8-src/aiuti.js r8-src/tavola.js r8-src/scena.js; cat <<'J'
function avvia(){for(var k in IM)if(!IM[k].complete||!IM[k].naturalWidth)return setTimeout(avvia,30);FON=tovaglia();PAP=foglioCarta();HOT=cuociPasta();ICE=gelaPasta();NEV=nevica();GR=new Image();GR.onload=function(){pronto=true;paint(s.t)};GR.src='assets/grana.png'}
Promise.all(['40px Ban','40px Cav','700 40px Osw','800 40px Bri'].map(function(f){return document.fonts.load(f,'Aè1?’')})).then(avvia,avvia);
})();
J
} > r8/scena.js
D=$(python3 -c "import json;print(json.loads(open('r8/assets/tempi.js').read()[10:-1])['dur'])")
sed -e 's#<title>[^<]*</title>#<title>Zitti tutti! · La schedina del quartiere, Montesacro</title>#' -e "s/data-duration=\"[0-9.]*\"/data-duration=\"$D\"/g" -e 's#<div id="imgs">.*</div>#<div id="imgs"><img data-n="nonna" src="assets/img/nonna.webp"><img data-n="nonno" src="assets/img/nonno.webp"></div>#' -e 's#CENTOCELLE<em>#MONTESACRO<em>#' -e 's#Segui @centocelledavicino#Segui @montesacrodavicino#' -e 's#le partite di casa, ogni venerdì#i risultati, ogni martedì#' r7/index.html > r8/index.html
