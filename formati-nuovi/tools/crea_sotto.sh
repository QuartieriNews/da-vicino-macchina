#!/bin/bash
# crea_sotto.sh <cartella> <QUARTIERE> <handle> <titolo>: pagina del reel con carta.js + sotto.js
cd /home/claude/lab; python3 tools/crea.py "$@"; cp kit/sotto.js $1/assets/; sed -i 's#<script src="assets/parole.js">#<script src="assets/sotto.js"></script><script src="assets/parole.js">#' $1/index.html
