# Gli eventi del weekend: da dove vengono e come si scelgono

- `2027-01.json`: tutti gli eventi di Roma di gennaio 2027 letti il 23 e 24/12 (Facebook, Turismo Roma, Comune e Roma Capodarte, RomaToday, siti dei teatri). `v` è il voto di rilevanza da 0 a 100, `q` il quartiere, `u` la pagina. Per cercarne uno in zona: `python3 -c "import json;[print(e['v'],e['t'],e['dal'],e['al'],e['ora'],e['l'],e['u']) for e in json.load(open('2027-01.json')) if e['q']=='marconi']"`.
- `scelti.py`: i 114 eventi scelti per i 45 reel (weekend 1-3, 9-10 e 16-17 gennaio). Lanciato, riscrive `../schede/<uscita>-<quartiere>.json`. `_nota` dice che cosa manca, `_fonte` è la pagina da rileggere.
- `controlla_schede.py`: controlla le schede (parole che fanno comparire titolo e luogo, numeri senza pronuncia, frasi troppo lunghe).
- `unifica.py`, `scarica_fb.py`, `capodarte.py`, `geocodifica.py`, `foglio.py`: raccolta, doppioni, quartiere, voto e foglio per Riccardo. Lavorano in `/home/claude/calendari` del laboratorio.
- `datati.py`: riscrive `../../piano/datati.csv`, cioè giorno e ora di ogni reel del weekend e delle partite.
- `foto.json` e `foto.py`: la foto del luogo di ogni reel. `foto.py` va rilanciato dopo `scelti.py`, che riscrive le schede senza foto.

Una chat che cambia un evento cambia **solo la sua scheda**, non questi file.
- `leggi.py`: legge le pagine degli eventi dalla shell (firma del progetto, conto delle chiamate, tetto 90). `python3 leggi.py -g "gennaio|€" -c 2 <pagina>`.

## Fonti provate il 28/12/2026 (weekend 23-24 gennaio)
- **Danno giorno, ora e indirizzo:** `turismoroma.it/it/eventi/…` (sezione «Orari»), `teatriincomune.roma.it/events/…` (provati Lido e Tor Bella Monaca, con il programma completo), `teatrodiroma.net` (India, Torlonia: anche i prezzi), i siti dei Musei Civici (`arapacis.it`, `museivillatorlonia.it`, `museodellemuraroma.it`: anche i prezzi), `teatroverde.it`, `teatromarconi.it`, `teatroninomanfredi.it`, `teatrodegliaudaci.it`, `teatro7off.it`, `centraleprenesteteatro.it`, `monkroma.it/programma/`, `concertiiuc.it`, `santacecilia.it`, `casadeljazz.com/eventi/`, `teatropalladium.uniroma3.it`, `eventiromanatura.it` (passeggiate gratis con i Guardiaparco, fino a marzo), `dice.fm` (prezzo).
- **Non si aprono, non insistere:** `teatroghione.it` e `teatrolemaschere.it` (controllo anti-robot), `teatrovascello.it`, `zero.eu`, `iltaccodibacco.it` (403), `oazis.app` (429).
- **Poveri di eventi in zona:** Garbatella, Aurelio, Cassia. Per loro cercare prima RomaNatura, Musei Civici sull'Appia, Teatro Ciak, Auditorium Conciliazione.

## Fonti provate il 31/12/2026 (cose da fare, weekend 23-24 gennaio)
- **Mercati e mercatini:** `turismoroma.it/it/tipo-luogo/mercati-e-mercatini` (3 pagine, uno per zona) dice dove e «ogni quarta domenica», quasi mai l'ora, e a volte è vecchio: il mercato biologico di Ostia lo dà ancora a piazza Tor San Michele, chiuso dal 2022. L'ora e le date si prendono da `vintagery.it/mercatini/…` (anche le prossime date) e, per Ostia, da `prolocoostia.it/territorio/mercatini-a-ostia/` (aprile 2026, giorni e orari di tutti).
- **Passeggiate e visite:** `ottavocolle.com/appuntamenti/` (periferie a piedi, 20 € la prima volta e poi 15; il ritrovo arriva via mail), `lipu.it` (Oasi di Ostia: aperta sabato e domenica, 10-13), Casa Museo Wunderkammer a Montesacro (su RomaToday).
- **Altro:** `boogieclub.it` (musica dal vivo, 7 €), `casaledeicedrati.it/calendario-eventi/` (Villa Pamphilj: il programma di gennaio non c'era ancora; laboratori a 35-40 €), `romaperbambini.it/eventi` (tutta Roma), `podisticasolidarieta.it` (calendario delle corse).
- **Non danno niente, non insistere:** `bibliotechediroma.it` (pagina vuota senza browser), `garepodistichelazio.it` (controllo anti-robot), `corrierenerd.it` (403), `cultura.gov.it` (non risponde), `meetoo.it` (solo i prossimi giorni).
- **«bambini» si usa per laboratori, letture e giochi.** Uno spettacolo per bambini è `teatro`: se no `varieta.py` lo conta come cosa da fare e la pagina sembra varia quando ha due teatri (corretti il 31/12: Garbatella e Marconi del 21/1).
