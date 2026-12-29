# I risultati del calcio di quartiere: testi (dal 29/12/2026)

Riccardo, 29/12, 18:27: anche i risultati del quartiere vanno cercati e scritti da un'attività programmata.
**A che punto siamo:** «Zitti tutti!» è bocciata, la grafica nuova non c'è ancora. Finché non c'è, si scrivono **solo i testi**: nessuna voce, nessun video, niente nel pacco.

Attività: «Calcio di quartiere · risultati», giovedì sera. Fonte: **solo comunicatilazio.it** (comunicati ufficiali del CR Lazio e della Delegazione di Roma). gare.lnd.it ci ha bloccati: non ci si torna e non si aggira.

**Quando escono:** Eccellenza, Promozione e calcio a 5 il martedì e il mercoledì; Prima, Seconda, Under 19, 18, 17, 16, 15 e 14 il giovedì verso le 15 (nelle settimane di festa anche dopo). Prova del 29/12 sul weekend 18-21 dicembre: 511 partite con una squadra di Roma, da 3 (Prati) a 106 (Centocelle) per pagina.

## I passi
1. `python3 risultati.py leggi <venerdì del weekend appena giocato>`: scarica i comunicati, legge le partite e scrive una scheda per pagina in `schede/<venerdì>-<pagina>.json`. Con `prova` in fondo dice solo che cosa trova. Meno di 3 risultati: la pagina salta. Meno di 150 partite in tutto: o il campionato è fermo, o manca un comunicato: si guarda quale e lo si scrive nel messaggio.
2. Si scrivono `gancio`, `testo`, `domanda` e `didascalia` di ogni pagina che esce (elenco: `python3 ../notizie/notizie.py stato`), poi `stato` = «testo pronto».
3. `python3 risultati.py controlla <venerdì>`. Poi si rilegge ogni numero sulla scheda: un risultato sbagliato si vede subito, perché chi c'era lo sa.
4. Commit, `git pull --rebase`, push su main. Mai `--force`.

## Come si scrive
- **Il gancio è un fatto del weekend, non un titolo**: la vittoria più larga, il derby, una rimonta in classifica, il numero di vittorie di tutto il quartiere, un pareggio con dieci gol. «Un fine settimana, sessantaquattro partite, trentacinque vittorie: indovina dove» ferma. «Ecco i risultati del weekend» no.
- **70-140 parole.** A voce da 4 a 7 partite, non di più; le altre vanno nella grafica e nella didascalia. Prima le squadre maggiori, poi una giovanile o un femminile o un calcio a 5: non sempre le stesse società della settimana prima.
- Si dice il risultato con i gol **della nostra squadra per primi**, e contro chi. La categoria una volta sola.
- «ma prima segui la nostra pagina» va prima dell'ultima partita, quella più attesa.
- **Rispetto**: si scherza sulla partita, mai su chi ha perso, mai sui nomi delle squadre in modo offensivo. Le giovanili solo con il nome della squadra: **mai nomi di ragazzi**, e mai i provvedimenti del giudice sportivo.
- La società si dice con il suo quartiere preciso (`../NOMI-E-ZONE.md`): il municipio è più grande della zona della pagina. Prima le società della zona, poi le vicine («a Tor Sapienza, vicino a Centocelle»).
- `domanda`: una sola, su chi c'era: «Tu dov'eri domenica mattina?».
- `didascalia`: gancio, i risultati detti e quelli non detti (categoria, casa, ospite, gol), la domanda, «Scrivilo nei commenti.», «Fonti: comunicati ufficiali del CR Lazio LND n. …», le @ delle società quando ci sono in `instagram`, 3-5 hashtag.
