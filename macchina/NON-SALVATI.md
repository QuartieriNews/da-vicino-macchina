# Che cosa non è nel repository (18/12/2026)

Elenco dei file dell'ambiente della chat della macchina che non sono stati salvati qui, con il motivo. I file salvati il 18/12 sono in `salvati-18dic.tsv` (percorso e peso).

## File di testo esclusi

| File (nell'ambiente) | Peso | Motivo |
|---|---|---|
| `macchina/lavoro/.n8n.env` | 0,3 KB | contiene la chiave di n8n |
| `macchina/weekend/rt-dettagli.json`, `tr-dettagli.json` | 347 KB, 915 KB | email e telefoni degli organizzatori degli eventi (dati di terzi) |
| `macchina/weekend/rt.html` | 878 KB | immagini incorporate e contatti di terzi |
| `macchina/caroselli/out/**/pagina.html` (14 sotto 1 MB, 53 sopra) | da 0,2 a 4,8 MB l'uno | pagine dei caroselli con le immagini incorporate |
| `macchina/coda/index.html` | 29 KB | copia vecchia: la pagina-coda pubblicata è più recente |
| `macchina/storie/vip/pics.json` | 2,9 MB | sopra 1 MB (elenco delle foto Commons dei VIP, si rifà con `getimg`/Commons) |
| `macchina/weekend/candidati.json` | 1,5 MB | sopra 1 MB (candidati eventi della settimana del 3/12) |
| `davicino/data/osm_geo/prati_7.json`, `torreangela_3_torrenova.json` | 2,0 MB, 1,3 MB | sopra 1 MB (copie di OpenStreetMap, si riscaricano) |

Firma Wikimedia: nei file salvati la stringa con nome e contatto è sostituita dalla lettura di `DAVICINO_UA` o di `~/.config/davicino/user-agent` (`weekend/*_geo.py`, `weekend/tr_*.py`, `weekend/immagini_eventi.py`, `storie/chi-era-codice.md`).

## Video, immagini, voci e musiche (non si salvano qui)

- `macchina/innesto/estratti/` (12 GB): i reel finiti estratti dagli zip di Drive «Da vicino · post pronti». Gli originali restano su Drive (`innesto/zip-drive.json`, `innesto/indice-zip.json`). Per rubrica: Chi era? 3,0 GB (19 zip), Scritto qui 3,1 GB (10), Il Quizzone e Una è falsa 2,1 GB (8), VIP 1,7 GB (5), Dipinto qui 1,5 GB (5).
- `macchina/innesto/rifatti/` (984 MB): i reel rifatti o corretti dalla macchina; quelli approvati sono nel ramo `uscite`, i materiali nuovi nel magazzino.
  **Aggiornamento del 18/12, 12:50:** i 18 reel in coda per l'approvazione di Riccardo al 18/12 (non nel pacco) sono salvati nel ramo `uscite`, cartella `attesa/`, come `attesa/<id>.mp4`, con `attesa/indice.json` (account, rubrica, titolo, didascalia, durata, peso, sha256, stato nel registro, giorno proposto). Sono i 6 Chi era? nuovi del 17/12 (Prati 7 e 8, Garbatella 7, Centocelle 7, Ostia 7, Montesacro 7) e i 12 della coda del 16/12: 13 da `innesto/rifatti/`, 5 non modificati dagli zip di Drive (Chi era? Ostia 6, a 720×1280 come nell'originale, e i VIP Frida Giannini, Maurizio Arena, Francesco Zizola, Agostino Di Bartolomei). 558,5 MB in tutto; ricodificato solo Scritto qui Garbatella 3 (da 63,3 a 49,8 MB, CRF 18). Commit `598e7db`, `427ecaa`, `cf7c595`. `uscite.json` e `programmazioni.json` non sono cambiati: non sono approvati. Restano non salvati gli altri file di `rifatti/` (versioni intermedie e reel già nel pacco).
- `macchina/caroselli/out/` (433 MB), `macchina/coda/` (783 MB, file della pagina-coda), `macchina/video*` (226 MB), `pubblica/` (720 MB, video pronti per Business Suite), `davicino/` (1,1 GB, video e audio di Chi era?), `quizfix/` (387 MB, audio e video delle aperture dei quiz corrette; il codice è in `quizfix/`).

## Cartelle di produzione delle altre rubriche

Nell'ambiente della macchina **non ci sono** i progetti di produzione di VIP, Il Quizzone, Una è falsa, Scritto qui e Dipinto qui (modelli HyperFrames, motore dei pittori): ci sono solo i reel finiti degli zip di Drive (sopra) e, per i VIP, i dati delle schede in `storie/vip/` (salvati). Quei progetti erano nelle chat delle rubriche.
