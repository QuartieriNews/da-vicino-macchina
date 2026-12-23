#!/bin/bash
# finisci.sh <nome> <secondo copertina> : versione da mandare (1080p) e versione per la pagina (720p)
cd /home/claude/lab/out; ffmpeg -v error -y -i $1-grezzo.mp4 -c:v libx264 -preset medium -crf 21 -maxrate 5M -bufsize 10M -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart $1.mp4 -vf scale=720:-2 -c:v libx264 -preset medium -crf 24 -maxrate 1300k -bufsize 2600k -pix_fmt yuv420p -c:a aac -b:a 112k -movflags +faststart $1-p.mp4
ffmpeg -v error -y -ss $2 -i $1-grezzo.mp4 -frames:v 1 -vf scale=720:-2 -q:v 3 $1.jpg
ls -la $1*.mp4 $1.jpg; ffmpeg -hide_banner -nostats -i $1.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2
