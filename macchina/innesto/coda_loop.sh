#!/bin/bash
cd /home/claude/macchina
while true; do
  python3 innesto/prepara_coda.py >> innesto/coda.log 2>&1
  if ! pgrep -f rivedi_tutti.py >/dev/null; then python3 innesto/prepara_coda.py >> innesto/coda.log 2>&1; echo FINE >> innesto/coda.log; break; fi
  sleep 120
done
