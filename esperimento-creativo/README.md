# Esperimento creativo, 23 dicembre 2026

Otto reel rifatti in forma libera (sette già usciti, più La schedina, mai uscita), solo per confronto. **Non è produzione**: niente di questa cartella
entra nel pacco, nell'officina o nei modelli 2027. Vive solo sul ramo `esperimento-creativo-dic26`.

| Cartella | Rubrica | Idea | Ripetibile? |
|---|---|---|---|
| `quizzone-strappo` | Il Quizzone | manifesto a strappi, 100 punti che scendono | sì, vedi `quizzone-strappo-modello` |
| `quizzone-strappo-modello` | Il Quizzone | lo stesso reel, guidato da una scheda dati | sì, provato su 4 quartieri |
| `vip-paparazzi` | I VIP | dal fatto curioso all'orgoglio di quartiere, con foto vere | sì, se ci sono fatto e foto |
| `vip-celo-manca` | I VIP | l'album di figurine del quartiere (sostituisce il marziano) | sì, da portare a scheda dati |
| `falsa-bocca` | Una è falsa | la Bocca della Verità morde chi mente | sì, da portare a scheda dati |
| `campo-ve-la-buco` | Tutti al campo | la pallonata nel vetro della nonna, tre foglietti con le partite | sì, con più aperture |
| `schedina-zitti-tutti` | La schedina del quartiere | il pranzo della domenica, il nonno scrive i risultati sulla tovaglia | sì, se arrivano i risultati |
| `weekend-pila-dei-boh` | Il weekend | la chat che non decide mai, con la fisica dei fumetti | sì, già guidata da `dati.json` |
| `vip-marziano` | I VIP del quartiere | il marziano di Flaiano sopra il quartiere in 3D | sì, con un kit di scene |
| `perche-sotto` | Perché…? | si scende tra le radici dei platani | no, pezzo speciale |
| `chi-era-teatrino` | Chi era? | burattini di carta da stampe antiche | no, pezzo speciale |

## Come si rimonta

Ogni cartella è un progetto HyperFrames 0.10.15 (1080×1920, 30 fotogrammi al secondo): `index.html` + `scena.js`,
che disegna su canvas in funzione del tempo. I programmi in `strumenti/` cercano tutto in `/home/claude/lab`.

1. Voci, effetti e ritagli sono nel magazzino privato `da-vicino-materiali`, con il prefisso `esperimento-`
   (cataloghi `catalogo-esperimento.csv`). Qui non ci sono audio, video, immagini o chiavi.
2. `assets/` di ogni reel vuole anche: `gsap.min.js`, `lab.js` (in `kit/`), una grana di carta `grana.png` e i caratteri
   gratuiti di Fontsource citati nei `@font-face` di `index.html`.
3. File generati: `node gen_roots.js` (radici), `python3 taglia.py` e `strati.py` (ritagli), `python3 citta.py`
   (edifici da un estratto OpenStreetMap, licenza ODbL: il credito è nel video), `node sim.cjs` (caduta dei fumetti).
4. `strumenti/mix2.py <cartella>` (voce davanti; `mix.py` è la versione vecchia) monta l'audio e scrive i tempi delle parole; `strumenti/scatti.mjs` fa i fogli di prova;
   `strumenti/render.sh <cartella> <nome>` fa il render (da 3 a 7 minuti a reel).
