#!/bin/bash
# coda.sh <nome> <secondo copertina>: un render alla volta
exec 9>/tmp/render.lock; flock 9; while pgrep -f "tools/render.sh" >/dev/null; do sleep 2; done
cd /home/claude/lab; tools/render.sh $1 $1 && tools/finisci.sh $1 $2 && tools/foglio.sh out/$1.mp4 out/$1-foglio.jpg 8 3; echo "PRONTO $1"
