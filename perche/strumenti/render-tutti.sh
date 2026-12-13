#!/bin/bash
# re-render di tutte le puntate dopo la revisione; riprende da dove si era fermato
export HYPERFRAMES_NO_TELEMETRY=1
CLI=/home/claude/hf-src/skills/hyperframes/scripts/plugin-cli.mjs
LOG=/home/claude/Perche/revisione/render.log
for ep in "$@"; do
  d=/home/claude/Perche/puntate/$ep
  [ -f "$d/.render-ok-rev" ] && { echo "$ep gia fatto" >> $LOG; continue; }
  mkdir -p "$d/scartate"
  [ -f "$d/video.mp4" ] && [ ! -f "$d/scartate/video-pre-revisione.mp4" ] && cp "$d/video.mp4" "$d/scartate/video-pre-revisione.mp4"
  cd "$d"
  s=$(date +%s)
  if node $CLI render --quality high -o /tmp/render-$ep.mp4 > /tmp/render-$ep.log 2>&1; then
    mv /tmp/render-$ep.mp4 "$d/video.mp4" && touch "$d/.render-ok-rev"
    echo "$ep OK $(( $(date +%s) - s ))s" >> $LOG
  else
    echo "$ep ERRORE (vedi /tmp/render-$ep.log)" >> $LOG
  fi
done
echo FINE >> $LOG
