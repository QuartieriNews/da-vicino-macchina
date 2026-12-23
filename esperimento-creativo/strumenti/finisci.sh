#!/bin/bash
# finisci.sh <nome> <secondo copertina> [mix.wav] : versione da mandare (1080p) e versione per la pagina (720p).
# Con il terzo argomento l'audio arriva dal mix originale e non dal render: HyperFrames lo ripassa con un suo limitatore
# (circa -1 LUFS) e la seconda compressione AAC fa salire i picchi sopra lo zero.
cd /home/claude/lab/out; A=(-map 0:v -map 0:a); I=(); F="-af aresample=192000,alimiter=limit=0.74:level=false:attack=3:release=60,aresample=48000"; [ -n "$3" ] && { I=(-i "$3"); A=(-map 0:v -map 1:a -shortest); }
ffmpeg -v error -y -i $1-grezzo.mp4 "${I[@]}" "${A[@]}" -c:v libx264 -preset medium -crf 21 -maxrate 5M -bufsize 10M -pix_fmt yuv420p $F -c:a aac -aac_pns 0 -aac_tns 0 -b:a 256k -movflags +faststart $1.mp4 "${A[@]}" -vf scale=720:-2 -c:v libx264 -preset medium -crf 24 -maxrate 1300k -bufsize 2600k -pix_fmt yuv420p $F -c:a aac -aac_pns 0 -aac_tns 0 -b:a 128k -movflags +faststart $1-p.mp4
ffmpeg -v error -y -ss $2 -i $1-grezzo.mp4 -frames:v 1 -vf scale=720:-2 -q:v 3 $1.jpg
ls -la $1*.mp4 $1.jpg; ffmpeg -hide_banner -nostats -i $1.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2
