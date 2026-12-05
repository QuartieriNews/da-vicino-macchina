# Perché…? · rubrica video di Quartieri News (HyperFrames)

La rubrica si chiama **PERCHÉ**: la parola in grassetto è il marchio fisso, il seguito cambia con il tipo di storia, sempre con il punto di domanda rosso. Per esempio **PERCHÉ** *qui?* per luoghi e storia, **PERCHÉ** *adesso?* per l'attualità spiegata, **PERCHÉ** *si chiama così?* per nomi di strade e quartieri. Ogni puntata parte da una domanda, racconta la storia in circa 75 secondi e chiude con la risposta. È costruito con **HyperFrames**, il framework video open source di HeyGen. Ogni puntata è un progetto HyperFrames: si apre in **Studio** per vedere l'anteprima, la timeline e le variabili, e si esporta in MP4 verticale (1080 × 1920, 30 fps).

La puntata n.1, **PERCHÉ** *qui?* su Centocelle, è già pronta in `puntate/centocelle-01`. Riproduce il video consegnato, `PercheQui_Centocelle_01.mp4`.

---

## Cosa c'è dentro

```
Perche/
├── LEGGIMI.md            ← questo file
├── CLAUDE.md             ← istruzioni per Claude Code (fare puntate in automatico)
├── kit/                  ← L'IDENTITÀ DEL FORMAT: uguale in ogni puntata
│   ├── qn-kit.js         palette, caratteri, cornice, cartolina, timbri, etichette, chiusura
│   ├── modelli/          stampi delle composizioni HyperFrames (radice, scene, didascalie…)
│   ├── font/             Oswald · Instrument Serif corsivo · Inter Tight
│   ├── sfx/              effetti sonori del format (timbro, whoosh, pop, zoccoli, proiettore)
│   └── grana.png         grana di carta sopra tutto il video
├── strumenti/
│   ├── nuova_puntata.py  crea la cartella di una puntata nuova
│   ├── allinea.py        voce + copione → tempi parola per parola (parole.json)
│   ├── costruisci.py     puntata.json → progetto HyperFrames pronto
│   └── suoni.py          rigenera la libreria di effetti (non serve rilanciarlo)
└── puntate/
    └── centocelle-01/    ← UNA PUNTATA = un progetto HyperFrames
        ├── puntata.json          ancore (parole chiave), ordine delle scene, effetti
        ├── testo.txt             il copione letto dalla voce
        ├── parole.json           tempi di ogni parola (generato da allinea.py)
        ├── assets/audio/         voce.mp3 · musica.mp3
        ├── assets/episodio/scene.js   ← le illustrazioni di questa puntata
        └── index.html, compositions/  ← generati da costruisci.py (non toccarli a mano)
```

**Cosa è fisso** (il kit): la carta color avorio e la grana, il badge “QUARTIERE da vicino”, il marchio PERCHÉ in grassetto con il seguito in corsivo e il punto di domanda rosso, l'etichetta del periodo (1909 / OGGI), la barra di avanzamento tratteggiata, la cartolina con l'ombra, i timbri postali con la data, le etichette inclinate, le didascalie parola per parola nel colore del quartiere, la chiusura (“Ogni posto ha un perché.”, l'invito a commentare, l'account, il numero della puntata), gli effetti sonori e il modo in cui la musica si abbassa sotto la voce.

**Cosa cambia** in ogni puntata: il copione, la voce, la musica, i disegni dentro la cartolina (`scene.js`) e i tempi (`puntata.json`).

---

## Cosa serve sul computer

- **Node.js 22** o più recente e **FFmpeg**. HyperFrames si scarica da solo con `npx`, alla versione bloccata 0.10.15.
- **Python 3** con `numpy`. Per `allinea.py` serve anche `faster-whisper`: `pip install numpy faster-whisper`.
- La prima volta, se il video non parte: `npx hyperframes@0.10.15 doctor` dice cosa manca.

---

## Fare una nuova puntata, passo per passo

1. **Crea la cartella**
   `python3 strumenti/nuova_puntata.py 1 Garbatella` crea `puntate/garbatella-01/` con dei file di partenza che funzionano già. Il seguito predefinito è *qui*; per un'altra variante aggiungi `--seguito adesso` (oppure `--seguito "si chiama così"`). Si può cambiare anche dopo, in `puntata.json` → `"seguito"` o in Studio.
2. **Scrivi il copione** in `testo.txt`. Segui la struttura del format (vedi sotto) e scrivilo esattamente come lo leggerà la voce.
3. **Voce e musica**: metti `voce.mp3` e `musica.mp3` in `assets/audio/`. La n.1 usa la voce ElevenLabs “Roberto – Deep Italian Male Narrator” e una base strumentale Eleven Music. Va bene qualunque voce, anche Gemini TTS.
4. **Tempi delle parole**
   `python3 strumenti/allinea.py puntate/garbatella-01` scrive `parole.json` e suggerisce la durata, cioè la voce più 2,6 secondi di coda.
5. **Ancore e scene** in `puntata.json`:
   - un'**ancora** è un nome dato al momento in cui la voce dice una parola. Per esempio `"passato": "torniamo"`, oppure `{"parola": "prato", "dopo": "passato", "sposta": -0.2}`;
   - le **scene** dicono quale disegno parte su quale ancora. Ogni scena dura fino all'inizio della successiva; l'ultima arriva fino alla chiusura;
   - gli **effetti** dicono quale suono del kit parte su quale ancora;
   - sono obbligatorie due ancore: `chiusura`, la parola “Ogni” della frase finale, e `cta`, la parola “Quale”.
6. **Disegna le scene** in `assets/episodio/scene.js`. Ogni scena è una funzione che restituisce un disegno SVG della cartolina (980 × 900 px). Usa gli strumenti del kit: `QN.tag`, `QN.timbroSbatte`, `QN.sfondoEpoca`, `QN.popG` e gli altri. Si possono copiare idee dalla puntata di Centocelle. È il passo creativo, e quello in cui Claude Code aiuta di più.
7. **Costruisci e guarda**
   ```
   python3 strumenti/costruisci.py puntate/garbatella-01
   cd puntate/garbatella-01
   npx hyperframes@0.10.15 preview                         # Studio nel browser: anteprima, timeline, variabili
   npx hyperframes@0.10.15 render --quality high -o video.mp4   # il video finale
   ```

Dopo ogni modifica a `puntata.json`, `scene.js`, all'audio o al kit, rilancia `costruisci.py`: rigenera `index.html` e `compositions/`.

---

## Variabili, da cambiare anche in Studio senza codice

| Variabile | Cosa cambia | Centocelle |
|---|---|---|
| `seguito` | la parte variabile del marchio: PERCHÉ *qui*?, PERCHÉ *adesso*?… (vuoto = solo PERCHÉ?) | qui |
| `quartiere` | badge, timbri, etichetta sulla mappa | CENTOCELLE |
| `handle` | account nella chiusura | @centocelledavicino |
| `numero` | “Perché qui? · n.1” nella chiusura | 1 |
| `colore`, `colore_scuro`, `colore_chiaro` | colore del quartiere: badge, didascalie, accenti | #705C88 · #4B3D60 · #D8CFE5 |
| `cta` | invito finale | Quale vuoi scoprire? Scrivilo nei commenti |

`costruisci.py` compila queste variabili da solo a partire dal nome del quartiere. Per i sei quartieri già sui social, colori e account sono in `strumenti/costruisci.py → QUARTIERI`. Il viola di Centocelle è quello della n.1; gli altri cinque colori sono una **proposta** (Garbatella amaranto, Monteverde verde, Montesacro ocra, Ostia verde mare, Prati blu). Si cambiano lì, oppure con `"colore": "#…"` in `puntata.json`.

---

## Le regole del format

### Il taglio: curiosità anche per chi conosce la storia
È la regola che viene prima di tutte le altre. Chi guarda abita nel quartiere e spesso la storia la conosce già: il video deve incuriosire anche lui.

- **Niente temi arcinoti.** Per ogni storia candidata ci si chiede: un abitante, sentita la domanda, risponderebbe "lo so già"? Se sì, si cerca un altro angolo o un'altra storia. Per esempio, a Monte Sacro il nome dalla secessione della plebe lo sanno tutti; i crani di Neanderthal di Saccopastore quasi nessuno.
- **La domanda parte dal dettaglio, non dal fatto famoso.** Anche quando il tema è noto, il gancio è il particolare che pochi conoscono. Al Vascello non si racconta "la battaglia del 1849", ma che Giacomo Medici, che l'aveva difeso, nel 1877 ne comprò i resti.
- **La promessa va mantenuta.** Nei primi 4 secondi il video promette qualcosa che lo spettatore non sa, e lo deve dare: almeno un dettaglio verificato e sorprendente per puntata.
- **Niente doppioni.** Prima di scegliere, si controlla che la storia non sia già uscita in un'altra rubrica di Quartieri News (Chi era, Una è falsa, Il Quizzone, Dipinto qui, Scritto qui…). Se è già uscita, serve un angolo davvero nuovo, altrimenti si cambia storia.
- **Una leggenda va verificata.** La puntata diventa "leggenda o verità?" e dice con chiarezza cosa risulta dalle fonti.

### La struttura

- **Il nome**: PERCHÉ è fisso; il seguito resta breve, al massimo 15–16 caratteri, perché stia in testata senza rimpicciolirsi troppo.

- **0–4 s · la domanda.** Un fatto strano e concreto che si vede: “Perché a Centocelle si gioca a basket su una pista d'aereo?”. Compare riga per riga sopra il disegno del posto com'è oggi.
- **Dove siamo**: mappa o vista dall'alto, il nome del quartiere su un'etichetta, un numero che colpisce.
- **Torniamo al…**: il timbro con la data sbatte sulla cartolina. I colori passano alla carta antica (tinte `past`, retino) e l'etichetta in alto diventa l'anno.
- **I fatti**, in frasi brevi, ciascuna con il suo disegno. Massimo 2 o 3 elementi di testo per scena.
- **“C'è un dettaglio che conoscono in pochi”**: l'etichetta rossa IL DETTAGLIO.
- **Poi… / Fino a…**: gli anni passano e si torna a OGGI con un secondo timbro.
- **Perché qui, allora?** (o il seguito della puntata): la risposta in una frase, con il marchio grande al centro della cartolina.
- **Chiusura fissa**: “Ogni posto ha un perché. Quale vuoi scoprire? Scrivilo nei commenti. [Quartiere]… da vicino.”
- **Voce** calda, romana, un po' complice. **Musica** strumentale leggera, abbassata da sola sotto la voce. **Effetti** solo dove succede qualcosa sullo schermo: timbro sulle date, whoosh ai cambi di scena, pop sulle etichette.
- **Durata** tra 60 e 80 secondi.

---

## Usarlo con Claude Code

Apri la cartella `Perche` in Claude Code e chiedi, per esempio:

> Fai la puntata 2 della rubrica Perché, variante “qui?”, su Garbatella: perché ci sono i lotti con i cortili comuni. Copione, voce, musica, scene e video.

Claude Code legge `CLAUDE.md` e segue i passi qui sopra.

---

## Note tecniche

- **Audio.** Il livello è misurato a circa −15,7 LUFS integrati, con picco reale sotto −1 dB. La musica si abbassa sotto la voce con una curva di volume calcolata da `costruisci.py`, la stessa logica della n.1. Il controllo è stato fatto con gli strumenti di misura, non ascoltando.
- **HyperFrames** invia statistiche d'uso anonime. Per spegnerle: `npx hyperframes@0.10.15 telemetry disable`, oppure la variabile d'ambiente `HYPERFRAMES_NO_TELEMETRY=1`.
- **Il controllo automatico** (`npx hyperframes@0.10.15 check`) segnala alcune cose che sono volute:
  - il punto di domanda rosso e i timbri rossi sotto il contrasto WCAG;
  - testi “visti per 0,01 s”: i disegni vengono ridisegnati a ogni fotogramma;
  - scritte che si sovrappongono sotto un riquadro coprente.
- **Didascalie.** Stanno sotto la cartolina (y 1300–1450). Su Instagram e Facebook restano visibili, ma sono più in basso della zona sicura “prudente” di HyperFrames, che arriva a y 1248. Per alzarle, cambia `top: 1300px` in `kit/modelli/didascalie.html`.
