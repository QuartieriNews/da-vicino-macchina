# I reel con il loro giorno: Il weekend e Tutti al campo (dal 27/12/2026)

Riccardo (27/12, 9:42): si producono **appena c'è il calendario**, anche se orari e campi possono cambiare; **prima di uscire si ricontrolla** e si corregge. La schedina e tutto ciò che dipende dai risultati non si fa prima.

Giorno e ora di ogni reel: `piano/datati.csv`. Schede: `weekend/schede/` e `calcio-campo/schede/`, nome `<uscita>-<quartiere>.json`. Un reel già consegnato entra nel pacco solo dopo il controllo: lo decide `tools/datati.py` (partite con stato «ufficiale»; weekend con `controllata` negli ultimi 4 giorni).

## A. Schede nuove del weekend (attività del lunedì)
1. Quale uscita: il primo giovedì, da almeno 8 giorni in poi, che non ha ancora schede. Weekend = sabato e domenica dopo.
2. Eventi: prima `weekend/eventi/<anno>-<mese>.json` (gennaio 2027 c'è già, letto il 23-24/12), poi le fonti di `weekend/LEGGIMI.md`: Turismo Roma, Cultura Roma, RomaToday, siti di teatri, biblioteche, musei, parchi. Gratis, senza aggirare blocchi. Tetto: 90 chiamate web per giro.
3. Per ogni pagina **che ha un asset_id o la voce `creata`** in `pagine.json` (ramo `uscite`): 2 eventi veri nel quartiere o a pochi minuti, con giorno, ora, posto, indirizzo e prezzo letti sulla pagina della fonte, più un terzo con `solo_didascalia` se c'è. Uno per le famiglie quando si può. Niente eventi cari, su invito, politici o religiosi di parte. Se una pagina non arriva a 2 eventi buoni, quella settimana la salta. **Nel quartiere** vuol dire nella zona della pagina (`NOMI-E-ZONE.md`, `ricerca.py dove "<quartiere>"`): prima si cercano lì; «a pochi minuti» solo se in zona non ce ne sono due. Il posto si dice con il suo quartiere («a Don Bosco, vicino a Cinecittà»).
4. La scheda: copiare una del 14/1 dello stesso quartiere e cambiare i dati (`weekend/LEGGIMI.md` spiega ogni voce). `apertura`: mai la stessa delle ultime 3 della pagina; nello stesso giovedì le pagine ne usano di diverse. Id `weekend-<quartiere>-<giovedì>`, `nome` `wk-<mm-gg>-<quartiere>`, `voce` `wk-<quartiere>-<aammgg>`.
5. Riga in `piano/datati.csv` (ora: quella degli altri weekend della pagina; Eur Torrino, Acilia e Roma Nord 14:10, 14:15, 14:20). Poi `kit_scheda.py controlla` e `kit_scheda.py pronta` per ogni scheda.

## B. Il video (turno di produzione, o chi fa le schede)
Dal lab: `turno.py prenota <quartiere> <il-weekend|tutti-al-campo> <id> "<titolo>"`, poi
- weekend senza voce: `python3 tools/kit_scheda.py lotto weekend <giovedì> <quartiere>` (una richiesta di voce, da contare con `turno.py voce`), riascolto, `kit_scheda.py carica <voce>`;
- `python3 tools/kit_scheda.py video <scheda>` (in primo piano, fino a 10 minuti), foglio guardato accanto a quello di prova;
- didascalia: `fai.py didascalia <scheda>` (weekend) o campo `didascalia` della scheda (partite); `consegna.py <nome> <quartiere> <id> didascalia.txt nuovo-boh|nuovo-buco attesa`; `turno.py fatto <id>`; `produzione/pacco.sh`.
In un turno se ne possono fare fino a 4, prima degli altri reel. La grafica non si tocca.

## C. Il controllo prima di uscire (attività del mercoledì e del venerdì)
**Mercoledì mattina** (escono giovedì il weekend, venerdì le partite):
1. Weekend: si riapre la pagina di ogni evento del giovedì. Tutto uguale: `controllata: "<aaaa-mm-gg>"` nella scheda. Cambiato o annullato: si corregge la scheda (l'evento annullato si sostituisce o si toglie), si rifanno voce e video (B), poi `controllata`.
2. Partite: `mkdir -p /home/claude/calendari; cd /home/claude/calendari; cp /home/claude/da-vicino-macchina/calcio/piano-mese/*.py .; python3 scarica.py; python3 calcio.py; python3 controlla.py <venerdì> correggi` (fonte: solo comunicatilazio.it, **mai gare.lnd.it**). Corregge le schede e dice quali reel rifare. Una partita «NON TROVATA» si toglie, o si cambia con un'altra della stessa pagina presa dal programma. Per i quartieri cambiati: `campo_voci.py partite <venerdì>` registra a gruppi di cinque, quindi si segna `pronta` solo per quelle da rifare (o si passa il numero del gruppo), poi `carica` e `video`. Le altre schede diventano «ufficiali» da sole e il loro reel va bene com'è.
3. Commit, push, `produzione/pacco.sh`: i reel controllati entrano nel pacco e il turno delle 13:47 li programma su Meta.
**Venerdì mattina:** `scarica.py`, `calcio.py`, `controlla.py <venerdì>` senza «correggi»: se una partita di oggi è cambiata e il reel è già programmato, si avvisa subito Riccardo (pagina, partita, che cosa cambia): i post su Meta li sposta solo la sua chat del laboratorio.
**Una volta al mese** (mercoledì, quando mancano le schede dei venerdì nelle 5 settimane dopo): si allunga il calendario delle partite con i passi di `calcio/piano-mese/LEGGIMI.md` (`W` in `scelte.py`, `VEN` in `schede_campo.py`), si aggiungono le righe a `piano/datati.csv` agli stessi orari di gennaio e si segnano `pronta` con `CALENDARIO=1`.

## Spese
Ogni richiesta di voce si conta con `turno.py voce <id> <token>` (l'id prenotato). **Non aprire `claude/spese-strumenti.md`: è lunghissimo**; il totale del giorno va in `claude/spese-turni.md`, lo scrive il turno delle 20. Vale anche se il messaggio dell'attività nomina ancora l'altro documento.
