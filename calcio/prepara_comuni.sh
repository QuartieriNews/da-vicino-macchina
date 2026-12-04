#!/bin/bash
# Scarica da npm i font (licenze SIL OFL / Apache, @fontsource) e gsap.min.js nella cartella comune dei modelli.
#   bash prepara_comuni.sh            -> $QN_CALCIO_COMUNI (default ~/calcio-lavoro/comuni)
set -euo pipefail
DEST=${QN_CALCIO_COMUNI:-${QN_CALCIO_LAVORO:-$HOME/calcio-lavoro}/comuni}
mkdir -p "$DEST/fonts"
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT
cd "$TMP"
for pkg in @fontsource/anton@5 @fontsource/bebas-neue@5 @fontsource/instrument-serif@5 @fontsource/roboto-condensed@5 \
           @fontsource/caveat@5 @fontsource/barlow-condensed@5 gsap@3.15.0; do
  npm pack --silent "$pkg" > /dev/null
done
for t in *.tgz; do mkdir -p "x/${t%.tgz}"; tar -xzf "$t" -C "x/${t%.tgz}"; done
for f in anton-latin-400-normal bebas-neue-latin-400-normal instrument-serif-latin-400-italic instrument-serif-latin-400-normal \
         roboto-condensed-latin-400-normal roboto-condensed-latin-700-normal caveat-latin-700-normal \
         barlow-condensed-latin-500-normal barlow-condensed-latin-600-italic barlow-condensed-latin-700-italic \
         barlow-condensed-latin-800-italic barlow-condensed-latin-900-italic; do
  cp "$(find x -path "*/files/$f.woff2" | head -1)" "$DEST/fonts/$f.woff2"
done
for l in x/fontsource-*/package/LICENSE; do cp "$l" "$DEST/fonts/$(basename "$(dirname "$(dirname "$l")")").LICENSE.txt"; done
cp x/gsap-*/package/dist/gsap.min.js "$DEST/gsap.min.js"
echo "Pronto: $DEST"; ls "$DEST" "$DEST/fonts"
