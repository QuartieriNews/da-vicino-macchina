#!/bin/bash
# render.sh <cartella> <nome uscita> : render HyperFrames, poi volume e faststart
timeout 60 node /home/claude/lab/tools/clic.mjs $1 || echo "clic: suono non messo"
export HYPERFRAMES_NO_TELEMETRY=1; cd /home/claude/lab/$1; t0=$(date +%s)
npx hyperframes@0.10.15 render --crf 17 --fps 30 -w ${3:-2} -o /home/claude/lab/out/$2-grezzo.mp4 > /home/claude/lab/out/$2.log 2>&1 || { echo ERRORE; tail -20 /home/claude/lab/out/$2.log; exit 1; }
echo "render $(( $(date +%s)-t0 )) s"; ffprobe -v error -show_entries format=duration,size -of csv=p=0 /home/claude/lab/out/$2-grezzo.mp4
