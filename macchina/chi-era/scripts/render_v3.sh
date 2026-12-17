#!/bin/bash
# rende in fila le puntate indicate: materiale, video, controllo del volume
cd /home/claude/davicino
for s in "$@"; do
  python3 scripts/build_materials.py $s > work/build_$s.log 2>&1 || { echo "ERRORE materiale $s"; tail -3 work/build_$s.log; continue; }
  python3 scripts/reel.py render material/$s.json 2>&1 | grep -E "^ok|durata|Error|error|Traceback|SystemExit|ordine" | tail -3
  ffmpeg -hide_banner -nostats -i out/$s.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I:|Peak:)" | tr -s ' ' | tr '\n' ' '; echo " <- $s"
done
echo FINE_RENDER
