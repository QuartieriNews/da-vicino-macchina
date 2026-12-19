# Scritto qui su HyperFrames (dal 19/12/2026)

Rubrica dei libri: una storia ambientata nel quartiere, raccontata da una voce (Gemini TTS, già nel magazzino) su foto,
disegni ed effetti, poi la scheda del libro e la domanda. Rimontare un reel non costa nulla.

## Come è fatto

- `motore/`: il vecchio motore della rubrica, ricostruito dai documenti di progetto `claude/scritto-qui-codice.md`
  (e aggiunte): `scripts/render.py` (il montaggio), `fx.py` (gli effetti: schede, nastri, lente, scritte grandi…),
  `graphics.py` (le scene disegnate), `episodes.py` + `episodes2.py` (puntate 1-52), `episodes5.py` (per ora le
  puntate 72 e 74 del 17 novembre), `galign2.py` (tempi delle parole con faster-whisper), `dal_magazzino.py` (le
  immagini dal magazzino, per pagina Commons), `dl/chosen.json` (fonte, autore e licenza di ogni immagine) e i font.
  Mancano ancora le puntate 53-61 (`episodes3.py`), le correzioni del 14 novembre (`episodes4.py`, `graphics2.py`) e
  le altre puntate del 17 novembre: si aggiungono dai documenti `claude/scritto-qui-codice-14-novembre.md`,
  `claude/scritto-qui-codice-revisione-14-novembre.md` e `claude/scritto-qui-puntate-62-78.md` quando servono.
- `hf/sfondo.py <puntata> <cartella>`: dal vecchio motore solo lo sfondo (foto con i movimenti, disegni, effetti, grana)
  senza scritte, l'audio (voce + musica «racconto») e i tempi (`tempi.json`).
- `hf/crea_hf_scritto.py <cartella di sfondo> <progetto>`: le scritte in HTML. Etichetta a 296 px (prima 232),
  cartoncino a 360, sottotitoli grandi al centro dentro i margini 120–888 px, chiusura in colonna (scheda del libro,
  «Cercalo in libreria…», domanda, crediti) entro 1240 px (prima i crediti stavano oltre i 1500 px). Tolta dai crediti
  la riga «Voce sintetica (IA) · musica ElevenLabs» (decisione del 26/11).
- `hf/produci_scritto.py <id del registro> <cartella di lavoro>`: tutto il giro, circa 10 minuti a reel: impianto del
  motore in /home/claude/scritto-qui, voce dal magazzino (`voci/<id>-<voce>.mp3`), allineamento delle parole,
  immagini dal magazzino, sfondo, HTML, `hyperframes check` con zero errori, render, −14 LUFS, foglio dei fotogrammi,
  zona sicura, didascalia dalla galleria (`storie/scritto/galleria.html`).

Le scritte grandi degli effetti (per esempio «lo uccidono.») restano disegnate nello sfondo, come prima: le controlla
`zona_sicura.py`, non `hyperframes check`. Avvisi che restano: «TikTok (right edge)» sulle righe lunghe e testo sotto i
28 px nei crediti.
