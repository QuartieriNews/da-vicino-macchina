# I reel con il loro giorno: Il weekend e Tutti al campo (dal 27/12/2026)

Riccardo (27/12, 9:42): si producono **appena c'è il calendario**, anche se orari e campi possono cambiare; **prima di uscire si ricontrolla** e si corregge. La schedina e tutto ciò che dipende dai risultati non si fa prima.

Giorno e ora di ogni reel: `piano/datati.csv`. Schede: `weekend/schede/` e `calcio-campo/schede/`, nome `<uscita>-<quartiere>.json`. Un reel già consegnato entra nel pacco solo dopo il controllo: lo decide `tools/datati.py` (partite con stato «ufficiale»; weekend con `controllata` negli ultimi 4 giorni).

## A. Schede nuove del weekend (attività «Il weekend · eventi nuovi»: lunedì, giovedì e sabato)
**La varietà (Riccardo, 29/12, 18:21: «attingono sempre agli stessi tipi di eventi, teatro e mostre»).** Contati quel giorno: su 116 eventi, 33 teatro, 26 musica, 22 mostre e nessuno di cibo; gli stessi teatri tornavano ogni settimana. Da adesso, per ogni reel:
- **al massimo uno** tra teatro e mostra; **almeno uno è una cosa da fare**: mercatino, passeggiata, sport da provare, laboratorio, festa, sagra, visita con qualcuno che racconta, giornata di pulizia del parco, torneo, ballo, giochi;
- **mai lo stesso posto due volte in 30 giorni** sulla stessa pagina: `python3 weekend/varieta.py posti <pagina>` dice quelli già usati;
- se in zona non c'è davvero niente da fare, si va «a pochi minuti» prima di ripiegare sul secondo spettacolo; se non c'è neanche lì, il perché si scrive nella scheda, campo `_varieta`.

1. Che cosa: `python3 weekend/varieta.py prossime 5` dice **cinque pagine per giro**, con il giovedì di uscita e il motivo (manca la scheda, oppure è da variare). Weekend = sabato e domenica dopo. I reel già fatti non si rifanno.
2. Eventi. **Prima le cose da fare**, poi il resto. Dove: biblioteche di Roma, RomaNatura e i parchi, mercati (contadini, dell'usato, rionali), associazioni e comitati, centri sportivi e podistiche, parrocchie (feste e mercatini, non funzioni), casali e orti urbani, scuole di ballo aperte, librerie, centri anziani, ciclofficine; le pagine degli eventi di Facebook **solo se escono da WebSearch e si aprono senza accesso**. Poi `weekend/eventi/<anno>-<mese>.json` e le fonti di `weekend/LEGGIMI.md` e `weekend/eventi/LEGGIMI.md`. Si cerca «<quartiere> <tipo di evento> <giorno e mese>», almeno 5 tipi diversi per pagina. Gratis, senza aggirare blocchi. Tetto: 90 chiamate web per giro.
3. Per ogni pagina: 2 eventi veri nel quartiere o a pochi minuti, con giorno, ora, posto, indirizzo e prezzo letti sulla pagina della fonte, più un terzo con `solo_didascalia` se c'è. Uno per le famiglie quando si può. Niente eventi cari, su invito, politici o religiosi di parte. Se una pagina non arriva a 2 eventi buoni, quella settimana la salta. **Nel quartiere** vuol dire nella zona della pagina (`NOMI-E-ZONE.md`, `ricerca.py dove "<quartiere>"`): prima si cercano lì; «a pochi minuti» solo se in zona non ce ne sono due. Il posto si dice con il suo quartiere («a Don Bosco, vicino a Cinecittà»).
4. La scheda: copiare una del 14/1 dello stesso quartiere e cambiare i dati (`weekend/LEGGIMI.md` spiega ogni voce). `apertura`: mai la stessa delle ultime 3 della pagina; nello stesso giovedì le pagine ne usano di diverse. Id `weekend-<quartiere>-<giovedì>`, `nome` `wk-<mm-gg>-<quartiere>`, `voce` `wk-<quartiere>-<aammgg>`.
5. Riga in `piano/datati.csv` (ora: quella degli altri weekend della pagina; Eur Torrino, Acilia e Roma Nord 14:10, 14:15, 14:20). Poi `kit_scheda.py controlla`, `python3 weekend/varieta.py` (la pagina non deve più comparire per quel giovedì) e `kit_scheda.py pronta` per ogni scheda.

## B. Il video (turno di produzione, o chi fa le schede)
Dal lab: `turno.py prenota <quartiere> <il-weekend|tutti-al-campo> <id> "<titolo>"`, poi
- weekend senza voce: `python3 tools/kit_scheda.py lotto weekend <giovedì> <quartiere>` (una richiesta di voce, da contare con `turno.py voce`), riascolto, `kit_scheda.py carica <voce>`;
- `python3 tools/kit_scheda.py video <scheda>` (in primo piano, fino a 10 minuti), foglio guardato accanto a quello di prova;
- didascalia: `fai.py didascalia <scheda>` (weekend) o campo `didascalia` della scheda (partite); `consegna.py <nome> <quartiere> <id> didascalia.txt nuovo-boh|nuovo-buco attesa`; `turno.py fatto <id>`; `produzione/pacco.sh`.
In un turno se ne possono fare fino a 4, prima degli altri reel. La grafica non si tocca.

## C. Il controllo prima di uscire (attività «Weekend e partite · controllo», mercoledì e venerdì)
**Mercoledì mattina** (escono giovedì il weekend, venerdì le partite):
1. Weekend: si riapre la pagina di ogni evento del giovedì. Tutto uguale: `controllata: "<aaaa-mm-gg>"` nella scheda. Cambiato o annullato: si corregge la scheda (l'evento annullato si sostituisce o si toglie), si rifanno voce e video (B), poi `controllata`.
2. Partite: `mkdir -p /home/claude/calendari; cd /home/claude/calendari; cp /home/claude/da-vicino-macchina/calcio/piano-mese/*.py .; python3 scarica.py; python3 calcio.py; python3 controlla.py <venerdì> correggi` (fonte: solo comunicatilazio.it, **mai gare.lnd.it**). Corregge le schede e dice quali reel rifare. Una partita «NON TROVATA» si toglie, o si cambia con un'altra della stessa pagina presa dal programma. Per i quartieri cambiati: `campo_voci.py partite <venerdì>` registra a gruppi di cinque, quindi si segna `pronta` solo per quelle da rifare (o si passa il numero del gruppo), poi `carica` e `video`. Le altre schede diventano «ufficiali» da sole e il loro reel va bene com'è.
3. Commit, push, `produzione/pacco.sh`: i reel controllati entrano nel pacco e il turno delle 13:47 li programma su Meta.
**Venerdì mattina:** `scarica.py`, `calcio.py`, `controlla.py <venerdì>` senza «correggi»: se una partita di oggi è cambiata e il reel è già programmato, si avvisa subito Riccardo (pagina, partita, che cosa cambia): i post su Meta li sposta solo la sua chat del laboratorio.
**Una volta al mese** (mercoledì, quando mancano le schede dei venerdì nelle 5 settimane dopo): si allunga il calendario delle partite con i passi di `calcio/piano-mese/LEGGIMI.md` (`W` in `scelte.py`, `VEN` in `schede_campo.py`), si aggiungono le righe a `piano/datati.csv` agli stessi orari di gennaio e si segnano `pronta` con `CALENDARIO=1`.

## D. Partite e risultati: chi fa che cosa
- **Le partite che arrivano** (Tutti al campo): schede dal calendario di stagione, controllo e correzione il mercoledì sul programma ufficiale del martedì, variazioni il venerdì (parte C). Il mercoledì si guarda anche se nelle 5 settimane dopo mancano schede: se mancano, si allunga il calendario **quel giorno stesso**.
- **I risultati**: attività «Calcio di quartiere · risultati», giovedì sera, `risultati/LEGGIMI.md`. Per ora solo testi.
- **Le notizie**: attività «Notizie di quartiere · testi», `notizie/LEGGIMI.md`. Per ora solo testi.

## Prati (30/12, Riccardo: «Prati è un rione e non un quartiere»; se si parla di quartieri vicini, si dice)
- **Weekend:** la voce dice «a Prati e dintorni», la didascalia «nel rione Prati e nei quartieri vicini»; ogni evento fuori dal rione ha il campo `zona` («quartiere Della Vittoria», «rione Borgo»), che esce tra parentesi. Il campo `zona` si può usare per tutte le pagine.
- **Partite:** nel rione non si gioca. Si prendono i campi dei quartieri accanto: Gelsomino (via Santa Maria Mediatrice 24, Aurelio: SVS Roma, Football Jus, Academy SVS Roma; la Petriana la usa già la pagina Aurelio) e Balduina Sporting Club (via Nicola Campanile 21: Lazio C5 Nord Academy). Mai Trastevere o Esquilino. La voce dice anche il quartiere («Via Nicola Campanile, alla Balduina»), `categoria` è «vicino a Prati». Modello: `calcio-campo/schede/2027-01-08-prati.json`. **Le quattro schede di febbraio sono da rifare così** (tolto `pronta`).

## Spese
Ogni richiesta di voce si conta con `turno.py voce <id> <token>` (l'id prenotato). **Non aprire `claude/spese-strumenti.md`: è lunghissimo**; il totale del giorno va in `claude/spese-turni.md`, lo scrive il turno delle 20. Vale anche se il messaggio dell'attività nomina ancora l'altro documento.
