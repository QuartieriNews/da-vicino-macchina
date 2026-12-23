#!/bin/bash
# crea_carta.sh <cartella> <QUARTIERE> <handle> <titolo>: pagina del reel con carta.js + libro.js + attrezzi.js e sotto.js (tutto quello che serve a Teatrino, Libro e Sotto)
cd /home/claude/lab; tools/crea_sotto.sh "$@"; cat kit/libro.js kit/attrezzi.js >> $1/assets/carta.js
