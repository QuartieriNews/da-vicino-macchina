#!/bin/bash
# riprendi_sotto.sh <cartella reel …-sotto> <nome lab> <QUARTIERE> <handle> "<titolo>": un reel gia' convertito in Sotto (scena.js, mix.json, voce.json, voce-magazzino.txt nel repository) torna pronto da montare: voce, materiali, audio, pagina
set -e; cd /home/claude/lab; S=/home/claude/da-vicino-macchina/formati-nuovi/reel/$1
python3 tools/riprendi_voce.py "$1" "$2" "$(cat $S/voce-magazzino.txt)" > /tmp/riprendi.log; head -1 /tmp/riprendi.log; python3 tools/materiali.py "$2"; python3 tools/mix.py "$2" | tail -1; tools/crea_viaggio.sh "$2" "$3" "$4" "$5"; echo "PRONTO DA MONTARE: tools/scatti.mjs e poi tools/coda.sh $2 1.0"
