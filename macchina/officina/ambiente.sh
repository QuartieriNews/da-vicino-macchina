# Officina «da vicino»: preparazione dell'ambiente di un giro. Si usa con «source», dalla cartella del repository:
#   source macchina/officina/ambiente.sh
# Sistema quello che la prima prova del 18/12 ha trovato mancante (macchina/officina/DIARIO.md, «Da sistemare»):
#   1. la chiave Gemini dei revisori nella variabile GEMINI_API_KEY (letta dal file, mai scritta nel repository);
#   2. il tetto di spesa dei revisori (TETTO_EUR) come spesa già fatta + budget del giro, perché il contatore
#      di lavoro/spesa.json è cumulativo;
#   3. le cartelle della coda che il repository non ha (coda/v, coda/p);
#   4. le musiche di Chi era? con i nomi che le schede usano, come collegamenti ai brani del magazzino.
# Prima vanno messi a posto i segreti (~/.config/davicino/gemini.key, ~/.config/davicino/user-agent,
# ~/.wikimedia.env) e copiate le cartelle come dice OFFICINA.md, sezione 1.

REPO="${REPO:-/home/claude/da-vicino-macchina}"
MAGAZZINO="${MAGAZZINO:-/home/claude/da-vicino-materiali}"
MACCHINA="${MACCHINA:-/home/claude/macchina}"
DAVICINO="${DAVICINO:-/home/claude/davicino}"
BUDGET_GIRO_EUR="${BUDGET_GIRO_EUR:-0.50}"

# 1. chiave dei revisori
if [ -f "$HOME/.config/davicino/gemini.key" ]; then
  export GEMINI_API_KEY="$(tr -d '[:space:]' < "$HOME/.config/davicino/gemini.key")"
  echo "ambiente: GEMINI_API_KEY pronta"
else
  echo "ambiente: MANCA ~/.config/davicino/gemini.key (revisori e voci non partono)"
fi

# 2. tetto di spesa del giro
SPESA_FILE=""
for f in "$MACCHINA/lavoro/spesa.json" "$REPO/macchina/lavoro/spesa.json"; do
  [ -f "$f" ] && SPESA_FILE="$f" && break
done
if [ -n "$SPESA_FILE" ]; then
  export TETTO_EUR="$(python3 - "$SPESA_FILE" "$BUDGET_GIRO_EUR" <<'EOF'
import json, sys
d = json.load(open(sys.argv[1]))
def totale(x):
    if isinstance(x, (int, float)):
        return float(x)
    if isinstance(x, dict):
        for k in ("totale_eur", "totale", "eur", "spesa_eur"):
            if isinstance(x.get(k), (int, float)):
                return float(x[k])
        return sum(totale(v) for v in x.values() if isinstance(v, (int, float, dict, list)))
    if isinstance(x, list):
        return sum(totale(v) for v in x)
    return 0.0
print(round(totale(d) + float(sys.argv[2]), 2))
EOF
)"
  echo "ambiente: TETTO_EUR=$TETTO_EUR (spesa già fatta + $BUDGET_GIRO_EUR € per questo giro)"
else
  echo "ambiente: lavoro/spesa.json non trovato, TETTO_EUR lasciato com'è"
fi

# 2b. programmi che il giro dei quiz usa (giro di prova del 18/12: mancavano)
python3 -c "import faster_whisper, num2words" 2>/dev/null || pip install -q --break-system-packages faster-whisper num2words >/dev/null 2>&1
python3 -c "import faster_whisper, num2words" 2>/dev/null && echo "ambiente: faster-whisper e num2words pronti" || echo "ambiente: MANCANO faster-whisper o num2words"

# 3. cartelle della coda
mkdir -p "$MACCHINA/coda/v" "$MACCHINA/coda/p"

# 4. musiche di Chi era?
mkdir -p "$DAVICINO/music"
collega() {  # nome usato dalle schede -> brano del magazzino
  local src="$MAGAZZINO/musica/$2.mp3"
  if [ -f "$src" ]; then ln -sf "$src" "$DAVICINO/music/$1.mp3"; else echo "ambiente: manca $src"; fi
}
for n in 1 2 3 4; do
  collega "antica_$n" "chi-era-roma-antica-0$n"
  collega "rinasc_$n" "chi-era-rinascimento-seicento-0$n"
  collega "otto_$n" "chi-era-ottocento-0$n"
done
collega antica chi-era-roma-antica-01
collega rinasc chi-era-rinascimento-seicento-01
collega otto chi-era-ottocento-01
collega medievale_a chi-era-medioevo-canossa-02
collega medievale_b chi-era-medioevo-canossa-01
collega caffe_1 chi-era-racconto-caffe-romano-01
collega caffe_2 chi-era-racconto-caffe-romano-02
echo "ambiente: musiche collegate in $DAVICINO/music ($(ls "$DAVICINO/music" | wc -l) brani)"
