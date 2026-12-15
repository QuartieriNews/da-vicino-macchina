# Calcio di quartiere · «Tutti al campo» e «La schedina del quartiere»

Codice delle due rubriche del calcio per i 6 account «… da vicino» online (Prati, Montesacro, Centocelle, Garbatella,
Ostia, Monteverde). Un modello HyperFrames per rubrica, i quartieri come variabili, un solo render per rubrica.

- **Tutti al campo** · esce il venerdì (dall'11/12/2026), 18:30-18:55: fino a 3 partite in casa del weekend che arriva
  (da venerdì a lunedì), una per società, le categorie più alte, con classifica e un motivo per andarci.
- **La schedina del quartiere** · esce il martedì (dal 15/12/2026), 15:00-15:25: i risultati del weekend appena
  giocato, fino a 13 righe, la squadra del quartiere evidenziata.

Regole complete, scelte e limiti: documenti di progetto claude.ai «QN - Other», `claude/rubrica-calcio-lotto-quartieri.md`
e `claude/rubrica-calcio-video-hyperframes.md`; pacco uscite in `claude/regia-da-vicino.md`, sezione 4.

**Questo repository è pubblico:** niente chiavi, password o dati personali; niente musica, effetti o stemmi.
Musiche ed effetti stanno solo nel repository privato `QuartieriNews/da-vicino-materiali` (cartelle `musica` ed
`effetti`, catalogo `catalogo-calcio.csv`); gli stemmi delle società si scaricano da play.lnd.it a ogni giro.

## Cosa serve

- Python 3 con `numpy` e `fonttools`, `ffmpeg`, ImageMagick (`convert`), `curl`, Node con `npx` (HyperFrames 0.10.8).
- Un clone di `QuartieriNews/da-vicino-materiali` (privato).
- Una volta: `bash prepara_comuni.sh` (font @fontsource e gsap.min.js da npm).

Cartelle (variabili d'ambiente, vedi `config.py`):

```bash
export QN_CALCIO_LAVORO=~/calcio-lavoro          # dati scaricati, stemmi, progetti, video
export QN_MATERIALI=~/da-vicino-materiali        # clone del repository privato dei materiali
```

## La settimana

**Giovedì · Tutti al campo** (video e didascalie a Riccardo entro le 15)

```bash
python3 lnd_scarica.py --rubrica venerdi     # gironi di dati/gironi-quartieri.json, ~5 minuti
python3 quartieri_dati.py                    # finestre calcolate da oggi; --oggi AAAA-MM-GG per un altro giorno
#   se in fondo elenca «campi a Roma senza municipio»: python3 geocodifica.py, poi di nuovo quartieri_dati.py
python3 lotto_calcio.py --solo venerdi
bash render_lotto.sh venerdi                 # 6 video in consegna/venerdi/, ~10 minuti
```

Poi guardare un fotogramma per video (per esempio `ffmpeg -ss 14 -i <video> -frames:v 1 f.png`) e mandare i 6 video
con `lotto/didascalie-venerdi.md`. Ogni didascalia finisce con le @ Instagram delle società (casa e ospiti, al massimo
20); niente inviti a collaborare.

**Dopo il sì di Riccardo · pacco uscite** (ramo `uscite`, regole nella sezione 4 della regia)

```bash
git clone -q --depth 1 --branch uscite --filter=blob:none --sparse https://github.com/QuartieriNews/da-vicino-macchina ~/uscite-repo
git -C ~/uscite-repo sparse-checkout set --no-cone /uscite.json /programmazioni.json
python3 pacco_calcio.py --rubrica venerdi --data 2026-12-11 --approvato 2026-12-10 --clone ~/uscite-repo
cd ~/uscite-repo && git add -A && git commit -m "Pacco uscite: Tutti al campo 11/12" && git -c push.negotiate=true push origin uscite
```

Se l'invio è rifiutato perché il ramo è cambiato: `git pull --rebase origin uscite` e di nuovo l'invio. **Mai `--force`.**
Venerdì 18:30 Prati, 18:35 Ostia, 18:40 Monteverde, 18:45 Garbatella, 18:50 Centocelle, 18:55 Montesacro;
martedì stesso ordine dalle 15:00. Il turno di programmazione prende i post dal pacco alle 13:47 e alle 21:47.

**Lunedì sera · controllo**: `python3 lnd_scarica.py --rubrica martedi && python3 quartieri_dati.py` per vedere quanti
risultati ci sono già.

**Martedì · La schedina** (a Riccardo entro le 11; nel pacco entro le 13:30)

```bash
python3 lnd_scarica.py --rubrica martedi
python3 quartieri_dati.py
python3 lotto_calcio.py --solo martedi
bash render_lotto.sh martedi
python3 pacco_calcio.py --rubrica martedi --data 2026-12-15 --approvato 2026-12-15 --clone ~/uscite-repo   # dopo il sì
```

I risultati LND passano per tre livelli (campo `resultState`): 1 dirigente, 2 referto dell'arbitro, 4 giudice
sportivo (3 = in attesa). La schedina usa 2 e 4; quelli da referto hanno l'asterisco. Se il martedì mattina mancano
molti risultati, dirlo a Riccardo entro le 11.

## Quando gare.lnd.it non risponde

`lnd_scarica.py` si ferma dopo 5 pagine di fila con «Il servizio PlayLND è momentaneamente non raggiungibile» (guasto
loro, capitato il 2 e il 4 dicembre 2026): riprovare più tardi con `--riprendi <cartella>`. Non cambiare la firma
(`config.UA`) e non aggirare blocchi. Piano B, con il permesso di Riccardo, dal suo Chrome:

1. `python3 lnd_importa.py --lista > lista.json`;
2. in una scheda su `https://gare.lnd.it/competizione/lazio`, con lo strumento JavaScript del browser: incollare
   `lnd_browser.js`, poi `lndScarica(<lista>, 'AAAA-MM-GG', 'AAAA-MM-GG')` (una pagina ogni 2,2 secondi);
3. leggere `lndParte(0)`, `lndParte(1)`… fino a una stringa vuota, unire i pezzi in un file e lanciare
   `python3 lnd_importa.py <file>`; poi `quartieri_dati.py` come sempre.

## Piano B senza gare.lnd.it: i comunicati ufficiali

Dal 7/12/2026 gare.lnd.it non risponde alle nostre connessioni (server e PC di Riccardo); non si aggira. Per «Tutti
al campo» basta il programma ufficiale del weekend, che CR Lazio e Delegazione di Roma pubblicano il martedì prima
(campo, data, ora, indirizzo), più le variazioni del giovedì o venerdì, tutto su https://comunicatilazio.it:

```bash
python3 cu_programma.py --dal 2026-12-11 --al 2026-12-14 --storico <cartella degli scarichi LND vecchi>
python3 quartieri_dati.py --venerdi 2026-12-11
python3 lotto_calcio.py --solo venerdi && bash render_lotto.sh venerdi
```

Il campionato e il girone di ogni partita si riconoscono dalle due squadre (scarichi LND vecchi, che danno anche
gli stemmi). I comunicati non hanno classifiche: senza scarichi LND recenti le schede escono senza posizione
(«IN CASA») e il motivo viene dalle regole senza classifica. Per «La schedina» i risultati ufficiali escono nei
comunicati del giovedì (Prima, Seconda, giovanili regionali; Eccellenza e Promozione il martedì o mercoledì).
`cu_risultati.py` li legge (tabelle «RISULTATI UFFICIALI GARE DEL …» a due colonne e quelle del calcio a 5) e li scrive
come partite giocate (resultState 4); provato sul weekend 27-30/11: 802 risultati su 805 uguali a quelli LND.

```bash
python3 cu_risultati.py --dal 2026-12-11 --al 2026-12-14 --storico <cartella degli scarichi LND vecchi>
python3 quartieri_dati.py --martedi 2026-12-11
python3 lotto_calcio.py --solo martedi && bash render_lotto.sh martedi
```

## Ogni tanto

- **Elenco dei gironi** (inizio mese, seconde fasi, coppe): `python3 lnd_scarica.py --tutti --dal … --al …` (lento),
  poi `python3 gironi.py` e salvare `dati/gironi-quartieri.json` in questo repository.
- **Pause e ripresa dei campionati:** `python3 calendario_giornate.py --taglio 2026-12-24` legge il calendario delle
  giornate salvato con ogni scarico.
- **Società e quartieri:** `dati/societa-quartieri.json` (colonna «Quartiere online»; «Instagram» per le @ in fondo
  alle didascalie). Nomi leggibili in `nomi.py` e `quartieri_dati.py` (`NOMI2`); campi corretti a mano in `lnd.py`
  (`MANUALI`).

## File

| File | Cosa fa |
| --- | --- |
| `config.py` | cartelle, firma delle richieste, finestre venerdì-lunedì |
| `lnd_scarica.py` | scarico da gare.lnd.it (giornate nella finestra, classifiche, calendario) |
| `lnd_browser.js`, `lnd_importa.py` | scarico dal Chrome di Riccardo (solo se la LND lo permette) |
| `cu_programma.py` | piano B: partite del weekend dai programmi gare ufficiali (comunicati) |
| `cu_risultati.py` | piano B: risultati ufficiali dai comunicati |
| `lnd.py` | lettura degli scarichi, nomi LND, municipio del campo |
| `nomi.py` | nomi leggibili, etichette delle categorie |
| `geocodifica.py` | campi nuovi in `dati/geocache.json` (OpenStreetMap, ODbL) |
| `gironi.py` | rifà `dati/gironi-quartieri.json` |
| `quartieri_dati.py` | sceglie partite e risultati per ogni account → `dati/<slug>.json` |
| `lotto_calcio.py` | i due modelli HyperFrames (HTML nel codice), tracce audio, righe del render, didascalie |
| `musica_calcio.py` | le due sigle montate sul battito (file nel repository privato) |
| `tv_sfx.py` | i due effetti TV sintetizzati (già nel repository privato) |
| `render_lotto.sh` | render dei lotti |
| `pacco_calcio.py` | ricodifica e righe di `uscite.json` |
| `calendario_giornate.py` | date delle giornate per campionato |
| `prepara_comuni.sh` | font e gsap da npm |
| `modelli/` | file di progetto HyperFrames e copia di riferimento dei due `index.html` (la fonte è `lotto_calcio.py`) |
| `dati/` | società e quartieri, alias, campi geocodificati, campionati, gironi da scaricare |
