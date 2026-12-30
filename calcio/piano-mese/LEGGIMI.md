# Piano del mese: tutte le partite in casa dei 15 quartieri

Fonte: l'archivio pubblico dei comunicati del Comitato Regionale Lazio (comunicatilazio.it). **Non serve gare.lnd.it**, che ci ha bloccati: non ci si torna.

- **Calendari di stagione** (usciti a settembre e ottobre): chi gioca contro chi, per ogni giornata fino a fine campionato.
- **Programmi gare**: escono il martedì prima di ogni weekend, con giorno, ora, campo e indirizzo definitivi; il giovedì e il venerdì escono le variazioni.
- Finché il programma non c'è, giorno, ora e campo sono quelli dell'ultima partita in casa di quella squadra. Prova sui weekend di dicembre e gennaio, categorie da adulti: tutto uguale 80-94 volte su 100.

## Uso (in una cartella di lavoro qualsiasi)
```bash
P=/home/claude/da-vicino-macchina/calcio/piano-mese; mkdir -p /home/claude/calendari; cd /home/claude/calendari; cp $P/*.py .
python3 scarica.py 2026-11-10      # comunicati, programmi e calendari (circa 10 minuti la prima volta)
python3 calcio.py                  # legge i programmi  -> programmi.json
python3 calendari.py               # legge i calendari  -> calendari.json, e li confronta con l'ultimo programma
python3 scelte.py                  # tutte le partite nei weekend scritti in W -> partite.json
python3 scegli.py                  # al massimo 3 per quartiere, regole di rubrica-calcio-lotto-quartieri.md -> scelte.json
python3 schede_campo.py            # schede in formati-nuovi/calcio-campo/schede/<venerdì>-<quartiere>.json, didascalia compresa
```
**Il martedì sera e il venerdì mattina:** `python3 scarica.py && python3 calcio.py && python3 controlla.py 2027-01-15 correggi` dice quali reel vanno rifatti e corregge le loro schede.

Per un altro mese: cambiare i weekend (`W` in `scelte.py`, `VEN` in `schede_campo.py`, quattro alla volta). `schede_campo.py` scrive solo le schede che mancano: quelle già fatte non le tocca. Se il programma di un weekend è già uscito, vale quello al posto del calendario. Fatto fino al 26 febbraio 2027 (30/12/2026). Squadre nuove: nome scritto e nome detto in `nomi_belli.py`. Il nome scritto di una squadra che è già in una scheda non si cambia: `controlla.py` confronta i nomi.
Regole: prima le società del municipio, su un campo del municipio (dal 30/12 i campi nella zona di un'altra pagina, `NOMI-E-ZONE.md`, vengono per ultimi); una partita per società; categorie dalla più alta; niente bambini (sotto l'Under 14).
