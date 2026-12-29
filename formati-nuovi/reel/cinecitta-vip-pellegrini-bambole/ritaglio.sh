#!/bin/bash
# Le due foto di «Lorenzo Pellegrini e le teste delle bambole» (magazzino, cartella immagini), da mettere in lab/cine-pelle/assets/img prima di nuovo.py
G=${1:-/home/claude/da-vicino-materiali/immagini}; O=/home/claude/lab/cine-pelle/assets/img; mkdir -p $O
convert $G/vip-tirana-l-arena-kombetare-01.jpg -crop 1920x1180+0+60 +repage -resize 1300x -modulate 112,118 -quality 88 $O/tira.jpg
convert $G/vip-lo-stadio-olimpico-03.jpg -crop 1240x470+20+10 +repage -modulate 106,112 -quality 90 $O/oli.jpg
