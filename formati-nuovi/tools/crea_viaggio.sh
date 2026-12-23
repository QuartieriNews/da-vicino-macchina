#!/bin/bash
# crea_viaggio.sh <cartella> <QUARTIERE> <handle> <titolo>: pagina di un viaggio «Sotto» (carta + attrezzi + sotto + viaggio.js)
cd /home/claude/lab; tools/crea_carta.sh "$@"; cat kit/viaggio.js >> $1/assets/sotto.js
