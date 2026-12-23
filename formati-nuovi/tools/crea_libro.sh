#!/bin/bash
# crea_libro.sh <cartella> <QUARTIERE> <handle> <titolo>: come crea.py, con il libro pop-up in coda a carta.js
cd /home/claude/lab; python3 tools/crea.py "$@"; cat kit/libro.js >> $1/assets/carta.js
