#!/bin/bash
# Copie leggere 720 × 1280 dei reel per la pagina unica (circa 5 MB al minuto): gallery_all/reels/<slug>.mp4 e la copertina in gallery_all/poster/
cd /home/claude/davicino
for s in "$@"; do
  [ -f out/$s.mp4 ] || { echo "MANCA out/$s.mp4"; continue; }
  ffmpeg -v error -y -i out/$s.mp4 -vf "scale=720:1280:flags=lanczos" -c:v libx264 -preset medium -crf 28 -maxrate 650k -bufsize 1300k \
    -pix_fmt yuv420p -profile:v high -movflags +faststart -c:a aac -b:a 96k -ac 2 gallery_all/reels/$s.mp4
  ffmpeg -v error -y -ss 2.0 -i gallery_all/reels/$s.mp4 -frames:v 1 -vf "scale=540:-2" -q:v 4 gallery_all/poster/$s.jpg
  echo "$s $(du -k gallery_all/reels/$s.mp4 | cut -f1) KB"
done
echo FINE_720
