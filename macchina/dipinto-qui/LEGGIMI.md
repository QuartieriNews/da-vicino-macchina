# Dipinto qui su HyperFrames (dal 19/12/2026)

Rubrica della domenica: un posto del quartiere diventa un quadro «alla maniera di» uno dei 7 pittori (Van Gogh, Munch,
Hokusai, Klimt, Leonardo, Matisse, Seurat); poi il quadro va al museo, si scopre il pittore e si confronta con la foto.
Nessuna voce: nessuna spesa.

## Come è fatto

- `motore/`: i motori dei pittori, copiati dal documento di progetto `claude/dipinto-qui-codice-pittori.md`
  (`base.py`, `pittori.py`, `motori.py` per i 5 pittori del 14 novembre, `styles.py` per Matisse e Seurat) e i font
  (Instrument Serif, Italianno). Stessa scheda e stesso seme danno lo stesso quadro del vecchio `dq.py`.
- `quadro.py <scheda> <cartella>`: la parte disegnata in Python, senza scritte: `quadro.mp4` (0–14 s, il quadro che
  nasce, con il lento avvicinamento), `finale.png`, `foto.jpg` (la foto tagliata 9:16), `parete.jpg`.
- `hf/crea_hf_dipinto.py <scheda> <cartella del quadro> <progetto>`: il progetto HyperFrames con tutte le scritte in HTML
  (quartiere in grande, «Bella/Bello come un dipinto», «Indovina il posto. E il pittore.», il cartellino del museo
  accanto al quadro, le etichette DIPINTA/DAL VERO, la domanda). Tutto il testo sta tra 296 e 1240 px; il vecchio
  montaggio aveva cartellino e crediti sotto i 1248 px.
- `hf/produci_dipinto.py <slug> <cartella di lavoro>`: tutto il giro (quadro → progetto → `hyperframes check` con zero
  errori → render → −14 LUFS → foglio dei fotogrammi → zona sicura → `didascalia.txt` dalla galleria
  `pubblica/dipinto90.html`). Circa 3 minuti a reel.

Schede: `copioni/dipinto-qui/schede.json` nel magazzino (foto in `immagini/`, musica
`musica/dipinto-qui-pianoforte-lento-01.mp3`). Il 19/12 ci sono le 10 schede dei reel confermati e non ancora nel pacco;
le altre schede della serie da 90 sono nei documenti di progetto `claude/dipinto-qui-ripartenza.md` e
`claude/dipinto-qui-90-reel.md` e si aggiungono allo stesso file quando servono.

Avvisi di `hyperframes check` che restano: «TikTok (right edge)» su qualche riga lunga del cartellino. Le pagine
escono solo su Instagram e Facebook, dove il margine destro (888 px) è rispettato.
