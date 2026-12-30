#!/bin/bash
# prendi.sh <mp3 magazzino> <nome voce> <vel> <pausa> <frasi> : voce dal magazzino, riallineata al copione /tmp/pr/sc/<nome>.txt, tagliata in righe
cd /home/claude/lab; bash tools/voce.sh "$1" $2 > /tmp/pr/sc/$2.log 2>&1; cp /tmp/pr/sc/$2.txt voci/$2.txt; bash tools/copione.sh $2; python3 tools/righe.py $2 $3 $4 "$5" | tail -1
