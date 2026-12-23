#!/bin/bash
# crea_quizzone.sh <cartella> <QUARTIERE> <handle> <titolo>: pagina del Quizzone sui manifesti strappati (carta + attrezzi + quizzone.js)
cd /home/claude/lab; [ -f $1/stile.css ] || cp kit/stile-strappo.css $1/stile.css; tools/crea_carta.sh "$@"; cat kit/quizzone.js >> $1/assets/sotto.js
