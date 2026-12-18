# Quiz del quartiere nella macchina: Il Quizzone e Una è falsa

Portati qui il 18/12 dalla regia (approvato da Riccardo: «ok approvato. Procediamo»), dal formato corretto della prova HyperFrames del 2/12 (`claude/hyperframes-prova-quizzone.md`, `claude/hyperframes-prova-una-e-falsa.md`) e dalle voci della produzione in serie del 14/11 (`claude/quiz-del-quartiere-codice-serie.md`). Il codice vecchio delle pagine con `engine.js` resta solo nei documenti: non serve più.

## File

| File | Che cosa fa |
|---|---|
| `produci.py` | Tutto il reel: voci, progetto HyperFrames, controllo, render, volume, foglio dei fotogrammi. |
| `voci.py` | Una sola lettura Gemini per reel (Umbriel per il Quizzone, Vindemiatrix per Una è falsa), taglio nelle pause tra una frase e l'altra, tempi delle parole con whisper. `--rifai <scena> "<testo>"` rifà una frase sola; `--solo-tempi` usa voci già fatte (nessuna spesa). |
| `testo.py` | Riduce il copione alle parole dette (numeri in lettere) per confrontarlo con quello che whisper sente. |
| `crea_hf.py`, `crea_hf_falsa.py` | Dalla scheda al progetto HyperFrames: scaletta dai tempi delle voci, una composizione per scena, missaggio con gli attributi audio. |
| `fonts/` | Bebas Neue e Instrument Serif (licenza OFL, `OFL.txt`). Inter è già nel sistema. |
| `esempi/` | Le schede dei due reel della prova del 2/12 (Cinecittà e Monteverde, puntata 1): servono da modello e da prova senza spesa. |

Programmi: `node` e `npx` (HyperFrames 0.10.8, versione fissata), `ffmpeg`, `pip install --break-system-packages faster-whisper num2words`. Il `chrome-headless-shell` di Playwright (`/opt/pw-browsers/chromium_headless_shell-1243/…`) rende il render circa 3 volte più veloce: `produci.py` lo usa se c'è. La libreria gsap 3.15.0 si scarica una volta dal registro npm in `~/.cache/davicino/` (il CDN non serve).

Prova senza spesa: `MAGAZZINO=<magazzino> python3 quiz/produci.py quiz/esempi/prova-falsa-monteverde.json /tmp/prova --solo-tempi`.

## La scheda

Campi comuni: `tipo` (`quizzone` o `falsa`), `id`, `pagina` (nome della pagina «… da vicino»: va nell'etichetta in alto e nel cartello finale), `q` (il quartiere di cui si parla), `color` (colore dell'account), `music`, `sources` (fonti e crediti delle foto, una riga `<br>` tra le due), `voce` (le frasi da leggere, in ordine), `ancore` (le parole del copione su cui partono le animazioni: `[scena, parola]`, la parola com'è detta, anche un numero in cifre). Le immagini e le musiche sono percorsi nel magazzino (`immagini/…`, `musica/…`) o assoluti.

**Il Quizzone** (`a1`…`a7`): `apertura_sopra` («Quartiere»), `year` (anno della domanda, rulla nell'apertura), `puntata` («Puntata 2 · tema a sorpresa»), `hook`/`reveal`/`rad` (`img`, `credit`, `pos` = punto della foto da tenere al centro), `line` (la frase sotto l'anno), `themes` (8 temi sulla ruota) e `theme` (indice di quello che esce), `label` (anno e luogo sopra la domanda), `question`, `options` (3), `correct` (0, 1 o 2), `reveal_cap` (riga sotto la foto della risposta, si può usare `<em>`), `chip` (il fatto in più), `rad_q` (la domanda del raddoppio), `rad_hint` (l'indizio, per esempio `19<span id="rd-qm">??</span>`). Ancore: `anno` e `riga` in `a1`, `opzioni` in `a5` (la parola che apre ognuna delle tre risposte, per esempio «via»), `foto` e `chip` in `a6`, `rad_q` e `rad_cta` («rispondi») in `a7`.

**Una è falsa** (`b1`…`b9`): `h1`, `h2` (titolo dell'apertura), `lie` (0, 1 o 2: la carta falsa), `cards` (3: `text` com'è detto, `short` per la lista, `chip` didascalia della foto, `img`, `pos`, `credit`, `note` = verdetto breve, per esempio «Vero: giugno 1849» o la correzione), `u1` («Ci sei cascato?»), `u2` (l'invito). Ancore: `t2` in `b1` (prima parola di «Una me la sono inventata»), `falso` e `fix` nella frase del verdetto falso (la parola «falso» e la prima parola della correzione), `u2` in `b9` (la parola da cui parte l'invito, per esempio «uno»).

## Che cosa esce

In `<cartella di lavoro>`: `voci/` (frasi tagliate, da caricare nel magazzino), `parole.json`, `scheda-pronta.json`, `hf/` (progetto), `check.json` (controllo di HyperFrames: zero errori, gli avvisi sui crediti a destra sono noti), `grezzo.mp4`, `<id>.mp4` (finale, −14 LUFS), `foglio.jpg` (12 fotogrammi), `esito.json`.

## Limiti conosciuti

- Il render di un solo tratto (`render --start … --end …`) si è bloccato il 2/12: si rende sempre il video intero (con una ripresa automatica).
- Il Quizzone d'epoca ha la grana di pellicola: il file grezzo è pesante, la ricodifica finale lo porta sotto i 50 MB.
- Gemini a volte legge un nome isolato in modo strano: se `voci.py` segnala una «scena debole», si rilegge quella frase con `--rifai`.
