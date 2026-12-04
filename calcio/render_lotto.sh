#!/bin/bash
# Render dei lotti HyperFrames preparati da lotto_calcio.py: un `render --batch` per rubrica, sei video ciascuno.
#   bash render_lotto.sh venerdi | martedi | entrambe        (default: entrambe)
# Video in $QN_CALCIO_LAVORO/consegna/<rubrica>/, registri in $QN_CALCIO_LAVORO/lotto/render-<rubrica>.log
set -uo pipefail
QUI=$(cd "$(dirname "$0")" && pwd)
LAV=${QN_CALCIO_LAVORO:-$HOME/calcio-lavoro}
L=$LAV/lotto
export HYPERFRAMES_NO_TELEMETRY=1
# Chromium senza finestra: se l'ambiente ne ha uno già installato, usalo (altrimenti HyperFrames scarica il suo)
if [ -z "${PRODUCER_HEADLESS_SHELL_PATH:-}" ]; then
  P=$(ls -d /opt/pw-browsers/chromium_headless_shell-*/chrome-headless-shell-linux64/chrome-headless-shell 2>/dev/null | tail -1)
  [ -n "$P" ] && export PRODUCER_HEADLESS_SHELL_PATH=$P
fi
QUALI=${1:-entrambe}
rendi() {  # $1 rubrica (venerdi|martedi)  $2 cartella del modello
  local O=$LAV/consegna/$1
  mkdir -p "$O"
  ( cd "$L/$2" && npx --yes hyperframes@0.10.8 render --batch "../batch-$1.json" -o "$O/{file}.mp4" \
      --strict-variables --crf 20 --max-bitrate 7M --buffer-size 14M -w 2 ) > "$L/render-$1.log" 2>&1
  local e=$?
  echo "$1 exit $e $(date -Iseconds)" | tee -a "$L/render.done"
  return $e
}
[ "$QUALI" = venerdi ] || [ "$QUALI" = entrambe ] && rendi venerdi tutti-al-campo
[ "$QUALI" = martedi ] || [ "$QUALI" = entrambe ] && rendi martedi schedina
exit 0
