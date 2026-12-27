#!/bin/bash
# ambiente.sh : prepara /home/claude/lab in un ambiente nuovo. Prima vanno clonati (add_repo) /home/claude/da-vicino-macchina (main)
# e /home/claude/da-vicino-materiali (basta un clone leggero: --filter=blob:none --sparse). Si puo' rilanciare: non cancella niente.
set -e; R=/home/claude/da-vicino-macchina/formati-nuovi; M=/home/claude/da-vicino-materiali; L=/home/claude/lab
mkdir -p $L/voci $L/out /tmp/k; cp -r $R/kit $R/tools $L/; chmod +x $L/tools/*.sh
# repository gia' clonati per intero dall'ambiente: senza queste righe pull e fetch scaricano anche i rami con i video (salva.py oltre 200 s, turno.py scegli 3 minuti e mezzo; 27/12)
for d in /home/claude/da-vicino-macchina $M; do git -C $d config --replace-all remote.origin.fetch '+refs/heads/main:refs/remotes/origin/main'; git -C $d config remote.origin.promisor true; git -C $d config remote.origin.partialclonefilter blob:none; done
for p in ffmpeg montage google-chrome node; do command -v $p >/dev/null || echo "MANCA $p"; done
python3 -c "import faster_whisper,soundfile,scipy,google.genai" 2>/dev/null || pip install -q --break-system-packages faster-whisper soundfile scipy numpy google-genai
cd $L/tools; [ -d node_modules/puppeteer-core -a -d node_modules/matter-js ] || npm install --silent --no-audit --no-fund
mkdir -p $L/kit/font $L/kit/assets; for f in abril-fatface-latin-400-normal alfa-slab-one-latin-400-normal bowlby-one-latin-400-normal bricolage-grotesque-latin-600-normal bricolage-grotesque-latin-800-normal im-fell-double-pica-latin-400-italic im-fell-double-pica-latin-400-normal instrument-serif-latin-400-italic oswald-latin-700-normal bangers-latin-400-normal permanent-marker-latin-400-normal caveat-brush-latin-400-normal passion-one-latin-900-normal ultra-latin-400-normal cinzel-latin-900-normal rubik-mono-one-latin-400-normal space-mono-latin-700-normal special-elite-latin-400-normal limelight-latin-400-normal shrikhand-latin-400-normal; do
  cp "$(ls node_modules/@fontsource/*/files/$f.woff2 | head -1)" $L/kit/font/; done; ln -sfn ../font $L/kit/assets/font
[ -f $L/kit/sfx/tonfo-01.wav ] || python3 $L/tools/suoni.py >/dev/null
for x in tonfo-01 blob-01 blob-04 nota-04 strappo-04 vento-01; do [ -f $L/kit/sfx/$x.wav ] || echo "MANCA il suono $x: rilanciare python3 $L/tools/suoni.py"; done
git -C $M sparse-checkout list >/dev/null 2>&1 && git -C $M sparse-checkout add --skip-checks musica 2>/dev/null || true
HYPERFRAMES_NO_TELEMETRY=1 npx -y hyperframes@0.10.15 --version >/dev/null 2>&1 || echo "MANCA hyperframes"
echo "PRONTO: kit $(ls $L/kit | wc -l), font $(ls $L/kit/font | wc -l), suoni $(ls $L/kit/sfx | wc -l), musiche $(ls $M/musica/*.mp3 2>/dev/null | wc -l)"
