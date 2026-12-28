# da-vicino-macchina

Stato e codice della macchina dei post «… da vicino» di Quartieri News.

Le regole stanno nel progetto claude.ai «QN - Other», documento `claude/regia-da-vicino.md`.

**Nomi delle pagine, zone e come la voce chiama il posto:** `formati-nuovi/NOMI-E-ZONE.md` (Riccardo, 28/12/2026). Vale per tutta la produzione.

## Pacco uscite

La release `uscite` contiene i post approvati pronti per Meta Business Suite:

- `uscite.json`: elenco dei post (lo scrive solo chi produce e approva);
- `programmazioni.json`: esito della programmazione (lo scrive solo il turno di programmazione);
- `AAAA-MM-GG--<account>--<id>.mp4` per i reel, `.zip` con le schede `01.jpg`, `02.jpg`… per i caroselli.

Niente chiavi, password o dati personali in questo repository.

## Calcio di quartiere

La cartella `calcio/` contiene il codice delle rubriche «Tutti al campo» (venerdì) e «La schedina del quartiere»
(martedì): scarico dei dati LND, scelta delle partite, modelli HyperFrames, render e pacco uscite. Istruzioni in
`calcio/README.md`.
