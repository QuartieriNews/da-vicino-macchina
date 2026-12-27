#!/bin/bash
# pacco.sh : mette nel pacco (ramo uscite) i reel nuovi consegnati e quelli con il loro giorno. Non tocca i video gia' nel pacco.
set -e; R=/home/claude/da-vicino-macchina; T=$R/formati-nuovi/tools; U=${PACCO:-/home/claude/uscite-turno}
URL=$(git -C $R remote get-url origin)
[ -d $U/.git ] || { git clone -q --depth 1 --branch uscite --filter=blob:none --sparse "$URL" $U; git -C $U sparse-checkout set --no-cone /uscite.json /programmazioni.json /pagine.json; }
cd $U; for k in user.name user.email; do v=$(git -C $R config $k || true); [ -n "$v" ] && git config $k "$v"; done
for i in 1 2 3 4; do
  git fetch -q --depth 1 origin uscite; git reset -q --hard origin/uscite
  python3 $T/calendario_pagine.py > /tmp/pacco.txt; python3 $T/datati.py >> /tmp/pacco.txt; grep "^nel pacco" /tmp/pacco.txt || true
  if git diff --cached --quiet; then echo "pacco gia' a posto"; exit 0; fi
  git commit -q -m "Pacco: $(grep -c '^nel pacco' /tmp/pacco.txt) reel nuovi"; git push -q origin HEAD:uscite && { echo "PACCO AGGIORNATO"; exit 0; } || sleep $((i*5))
done
echo "push del pacco non riuscito"; exit 1
