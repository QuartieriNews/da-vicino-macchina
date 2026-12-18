#!/bin/bash
# Scarica ogni zip, estrae solo gli mp4 (ed eventuali elenchi csv / didascalie) e cancella lo zip.
cd /home/claude/macchina/innesto
python3 -c "import json; [print(k, v) for k, v in json.load(open('zip-drive.json')).items()]" | while read nome id; do
  dest="estratti/${nome%.zip}"
  [ -f "$dest/.fatto" ] && continue
  mkdir -p "$dest"
  curl -s -L --retry 3 -o "zip/$nome" "https://drive.usercontent.google.com/download?id=$id&export=download&confirm=t" || { echo "$nome ERRORE download"; continue; }
  unzip -q -o "zip/$nome" '*.mp4' '*.csv' '*.txt' '*.jpg' -d "$dest" 2>/dev/null
  n=$(find "$dest" -name '*.mp4' | wc -l)
  rm -f "zip/$nome"; touch "$dest/.fatto"
  echo "$(date +%T) $nome $n mp4"
done
echo FINE
