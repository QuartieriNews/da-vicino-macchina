# Correggere una frase in un reel finito, senza rifarlo (30/12/2026)
Nato per «Prati è un rione»: cambia una riga di voce, le scritte che la riguardano e i soli secondi toccati; il resto del video resta identico.
1. `cfg.py`: una voce per reel. `n` cartella di lavoro nel lab, `reel` cartella salvata su main, `orig` mp4 finito, `frasi` {riga: (voce, riga nuova[, da parola, a parola])}, `scena` [(testo vecchio, testo nuovo)] in scena.js, `pezzi` [(da, a)] secondi da rifare. Facoltativi: `allunga` (riga, secondi in più: sposta tutto il resto), `sposta`, `margine`, `scrivi`, `tieni`, `ritagli`.
2. `python3 rio.py <id> [prova]` (dal lab): voce nuova al posto della vecchia, fotogrammi con `pezzo.mjs`, video in `lab/out/<n>.mp4`. `lotto.sh <id> …` per farne molti.
3. Controllo: `ascolta.py file…` (trascrizione, cerca la parola sbagliata) e un foglio di fotogrammi attorno al taglio.
4. Se il reel ha l'apertura forte: copiare il video corretto in `lab/orig/<id>.mp4` e rilanciare `aperture/riapri.py <id>`.
5. `porta.py <id>=<file> …`: nel pacco, sotto i 10,4 MB, con la nota `corretto`. Poi `tools/salva.py` per codice e voce.
6. Se era già su Meta: `meta/prepara_pubblica.py <fino-al> rifai=<id>`; se i testi vecchio e nuovo si distinguono si carica prima il nuovo e poi si mettono in bozze i due vecchi.
`leggeri.py`: porta i pezzi di `pubblica/sc` da 20 MB a meno di 10 (metà dei caricamenti).
