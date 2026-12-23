#!/bin/bash
# foglio.sh <video> <uscita> <colonne> <righe> [da] [durata]
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $1); a=${5:-0}; d=${6:-$D}; n=$(( $3*$4 ))
ffmpeg -v error -y -ss $a -t $d -i $1 -vf "fps=$n/$d,scale=250:-1,tile=$3x$4:padding=4" -frames:v 1 $2
