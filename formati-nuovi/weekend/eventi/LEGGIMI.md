# Gli eventi del weekend: da dove vengono e come si scelgono

- `2027-01.json`: tutti gli eventi di Roma di gennaio 2027 letti il 23 e 24/12 (Facebook, Turismo Roma, Comune e Roma Capodarte, RomaToday, siti dei teatri). `v` è il voto di rilevanza da 0 a 100, `q` il quartiere, `u` la pagina. Per cercarne uno in zona: `python3 -c "import json;[print(e['v'],e['t'],e['dal'],e['al'],e['ora'],e['l'],e['u']) for e in json.load(open('2027-01.json')) if e['q']=='marconi']"`.
- `scelti.py`: i 114 eventi scelti per i 45 reel (weekend 1-3, 9-10 e 16-17 gennaio). Lanciato, riscrive `../schede/<uscita>-<quartiere>.json`. `_nota` dice che cosa manca, `_fonte` è la pagina da rileggere.
- `controlla_schede.py`: controlla le schede (parole che fanno comparire titolo e luogo, numeri senza pronuncia, frasi troppo lunghe).
- `unifica.py`, `scarica_fb.py`, `capodarte.py`, `geocodifica.py`, `foglio.py`: raccolta, doppioni, quartiere, voto e foglio per Riccardo. Lavorano in `/home/claude/calendari` del laboratorio.
- `datati.py`: riscrive `../../piano/datati.csv`, cioè giorno e ora di ogni reel del weekend e delle partite.
- `foto.json` e `foto.py`: la foto del luogo di ogni reel. `foto.py` va rilanciato dopo `scelti.py`, che riscrive le schede senza foto.

Una chat che cambia un evento cambia **solo la sua scheda**, non questi file.
