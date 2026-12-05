# Istruzioni per Claude Code · rubrica “Perché…?” (Quartieri News)

Rispondi in italiano. Il proprietario, Riccardo, non è tecnico: spiega i risultati in parole semplici e consegna il video finito.

## Cosa c'è qui
La rubrica video “Perché…?” (marchio PERCHÉ fisso in grassetto + seguito variabile: qui, adesso, si chiama così…) costruita con HyperFrames (CLI `npx hyperframes@0.10.15`, sempre questa versione). La guida completa per le persone è `LEGGIMI.md`: leggila, perché contiene struttura, regole del format e passi da seguire.

- `kit/` è l'identità del format: **non modificarla** per una singola puntata. Le modifiche al kit valgono per tutte le puntate e vanno chieste esplicitamente.
- `puntate/quartiere-NN/` contiene una puntata. A mano si modificano solo `testo.txt`, `puntata.json`, `assets/episodio/scene.js` e `assets/audio/*`.
- `index.html`, `compositions/*`, `assets/kit/*` e `assets/episodio/dati.js` sono **generati** da `strumenti/costruisci.py`: non modificarli a mano.

## Fare una puntata
1. `python3 strumenti/nuova_puntata.py <numero> <Quartiere> [--seguito "<seguito>"]` (seguito predefinito: qui)
2. Scegli la storia rispettando **il taglio** descritto in `LEGGIMI.md` → "Le regole del format":
   - niente temi arcinoti;
   - la domanda parte da un dettaglio poco conosciuto;
   - almeno un dettaglio verificato e sorprendente;
   - nessun doppione: cerca nei documenti del progetto Quartieri News se la storia è già uscita in un'altra rubrica.

   Proponi a Riccardo storia e angolo in una frase, con il motivo per cui incuriosisce anche chi la conosce. Poi ricerca il fatto con fonti verificabili e scrivi `testo.txt` seguendo la struttura (60–80 s, domanda nei primi 4 s, chiusura fissa). Fai approvare il copione prima di spendere crediti per la voce.
3. Voce e musica in `assets/audio/voce.mp3` e `assets/audio/musica.mp3`. Se usi ElevenLabs, fai una sola generazione per richiesta: non rilanciarla per riprovare, perché costa di nuovo.
4. `python3 strumenti/allinea.py puntate/quartiere-NN`, poi imposta `"durata"` in `puntata.json` col valore suggerito.
5. Definisci ancore, scene ed effetti in `puntata.json` e disegna le scene in `scene.js`:
   - una scena per blocco del copione;
   - riusa gli strumenti di `QN` (`kit/qn-kit.js`) e lo stile della puntata 01;
   - tutto deterministico: niente `Math.random`, niente timer.
6. `python3 strumenti/costruisci.py puntate/quartiere-NN`
7. Dalla cartella della puntata:
   - `npx hyperframes@0.10.15 lint`
   - `npx hyperframes@0.10.15 snapshot --at <tempi dei momenti più pieni>`: guarda i fotogrammi e correggi testi tagliati o sovrapposti;
   - `npx hyperframes@0.10.15 render --quality high -o video.mp4`.
8. Misura l'audio del video, puntando a circa −16/−14 LUFS con picco sotto −1 dBTP: `ffmpeg -i video.mp4 -af ebur128=peak=true -f null -`. Di' a Riccardo che l'audio è stato misurato, non ascoltato.

## Regole
- Nessuna telemetria senza il consenso di Riccardo: esporta `HYPERFRAMES_NO_TELEMETRY=1` prima dei comandi `hyperframes`. Non usare i comandi `feedback` ed `events`.
- Coordinate delle scene: cartolina 980 × 900 px. Il tempo `t` è in secondi del video; usa `A.<ancora>` per agganciare ogni elemento alla parola che lo nomina.
- I testi nelle scene devono restare leggibili su telefono: almeno 34 px, massimo 2 o 3 elementi di testo alla volta.
