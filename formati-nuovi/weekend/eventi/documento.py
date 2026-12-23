import json,csv,glob,re,scelti
F='/home/claude/da-vicino-macchina/formati-nuovi'
NQ=dict(prati='Prati',ostia='Ostia',montesacro='Montesacro',monteverde='Monteverde',garbatella='Garbatella',centocelle='Centocelle',primavalle='Primavalle',aurelio='Aurelio',marconi='Marconi',pietralata='Pietralata',cinecitta='Cinecittà',torrino='Torrino',cassia='Cassia'); NQ['torre-angela']='Torre Angela'; NQ['trieste-salario']='Trieste-Salario'
ORD=['prati','ostia','monteverde','garbatella','centocelle','montesacro','pietralata','torre-angela','trieste-salario','marconi','primavalle','cinecitta','aurelio','cassia','torrino']
D={r['id']:r for r in csv.DictReader(open(F+'/piano/datati.csv'))}
o=[]; w=o.append
w('''# Il weekend e le partite di gennaio 2027: documento di partenza per le chat

Richiesta di Riccardo (23/12, 22:48 e 23:26): un documento unico con tutti gli eventi scelti per ogni quartiere e per ogni uscita, e una sola istruzione per far partire ogni chat in autonomia. Scritto dal laboratorio il 24/12/2026.

- **Il weekend** («La pila dei boh»): 3 uscite, 45 schede, 114 eventi. **Tutti al campo** («Ve la buco!»): 4 uscite, 60 schede.
- **Tutti gli eventi trovati** (1.182, con voto di rilevanza, più 134 scartati): foglio «Eventi di Roma, gennaio 2027», https://claude.ai/artifact/4M4hYHMUJHqrHLrFketopQ. Copia per le chat: `formati-nuovi/weekend/eventi/2027-01.json`.
- **Le schede sono già scritte**, testo della voce compreso, in `QuartieriNews/da-vicino-macchina` (ramo `main`): `formati-nuovi/weekend/schede/` e `formati-nuovi/calcio-campo/schede/`. Questo documento serve per leggere e controllare; il video si fa dalla scheda.

## 1. Il messaggio da incollare in ogni chat di quartiere

Da mandare **dopo il sì di Riccardo ai primi due reel di ogni formato** (li fa il laboratorio).

> Leggi nel progetto `claude/weekend-e-partite-gennaio-2027.md` e aggiorna il repository `da-vicino-macchina`. Fai per il tuo quartiere tutti i reel di «Il weekend» e di «Tutti al campo» elencati lì, uno dopo l'altro, in ordine di data di uscita, senza aspettarmi. Le schede sono già pronte: rileggi le fonti, risolvi quello che è segnato «da ricontrollare», registra la voce, monta, controlla e consegna. Alla fine scrivimi solo l'elenco dei reel consegnati e degli eventi che hai cambiato.

## 2. Come lavora la chat

1. **Prima il controllo delle fonti.** Apri la pagina di ogni evento della tua scheda (`_fonte`). Se giorno, ora, posto o prezzo sono cambiati, correggi la scheda. Se c'è un «da ricontrollare», cercalo sul sito ufficiale. **Se manca l'orario e non si trova, l'evento si toglie**: bastano due eventi buoni.
2. **Eventi di riserva.** Dove c'è scritto DI RISERVA l'evento è fuori quartiere o ripetuto: cerca prima qualcosa in zona (nel file degli eventi, poi siti di teatri, biblioteche, parrocchie, parchi) e sostituiscilo.
3. **Voce, montaggio, controlli:** i passi sono in `formati-nuovi/weekend/LEGGIMI.md` e `formati-nuovi/calcio-campo/LEGGIMI.md`. Le voci degli amici e del ragazzino sono nel magazzino: si riusano, non si registrano di nuovo. Una lettura Gemini per ogni weekend; due o tre letture Live per le partite.
4. **Durata:** meglio sotto i 45 secondi, mai oltre 50. Se viene più lungo, si toglie il terzo evento.
5. **Consegna** con l'id di questo documento: `tools/consegna.py <nome> <quartiere> <id> didascalia.txt nuovo-boh si` (weekend) o `nuovo-buco si` (partite). Giorno e ora sono già in `formati-nuovi/piano/datati.csv`: non li decide la chat.
6. **Spese:** ogni voce si annota in `claude/spese-strumenti.md`. Se Gemini risponde 429, ci si ferma fino alle 9 del giorno dopo.

**Entro quando consegnare:** weekend del 31/12 entro il 29/12 sera; tutto il resto entro il 5/1.

**Chi parte e chi aspetta:** partono le dieci pagine che esistono. Primavalle, Cinecittà, Aurelio, Cassia e Torrino hanno le schede pronte ma **aspettano la pagina**: questi reel scadono, e fatti prima andrebbero buttati.

## 3. Quando escono

Non si sposta niente di quello che è già programmato: sono reel in più. **Il weekend** esce il giovedì a pranzo. **Le partite** escono il venerdì: sulle sei pagine di prima la sera, agli orari decisi da Riccardo il 4/12, tranne dove il posto è occupato; sulle pagine nuove a pranzo, perché la sera hanno già il loro reel.

| Pagina | Giovedì, il weekend | Venerdì 8/1 | 15/1 | 22/1 | 29/1 |
|---|---|---|---|---|---|''')
for q in ORD:
    a=[D[f'tutti-al-campo-{q}-2027-01-{g}']['ora'] for g in('08','15','22','29')]; w(f"| {NQ[q]} | {D[f'weekend-{q}-2026-12-31']['ora']} | "+' | '.join(a)+' |')
w('''
## 4. Chi ricontrolla dopo la consegna (laboratorio)

- **Weekend:** il giorno prima di ogni uscita (30/12, 6/1, 13/1) si riaprono le pagine degli eventi. Un evento annullato si toglie e il reel si rifà.
- **Partite:** quelle dell'8/1 vengono dal programma ufficiale. Quelle del 15, 22 e 29/1 vengono dai calendari di stagione con giorno, ora e campo abituali: finora sono giusti in circa 8 casi su 10 per ogni partita. Il programma ufficiale esce il martedì: il 12, 19 e 26/1 sera e il venerdì mattina si lancia `controlla.py`, che dice quali reel rifare. **Li rifà il laboratorio**, non le chat.
- **Prati** ha solo due squadre da seguire (Roma Uno e Virtus Santa Maria), quindi una o due partite a settimana.

## 5. Il primo weekend parte dal venerdì

Il 1° gennaio c'è **Roma Capodarte**: oltre 120 appuntamenti, quasi tutti gratis, in tutti i municipi. Per questo ogni reel del 31/12 comincia da venerdì. Domenica 3 è anche la prima domenica del mese, con i musei gratis. Fonte: https://culture.roma.it/romacapodarte/ (programma aggiornato al 23/12, può cambiare).
''')
TIT={'2026-12-31':'6. Il weekend, esce giovedì 31 dicembre (1, 2 e 3 gennaio)','2027-01-07':'7. Il weekend, esce giovedì 7 gennaio (9 e 10 gennaio)','2027-01-14':'8. Il weekend, esce giovedì 14 gennaio (16 e 17 gennaio)'}
for S in ():
    pass
for u,d in scelti.X.items():
    w('## '+TIT[u]+'\n')
    AP={s['quartiere']:s for s in scelti.schede() if s['esce']==u}
    for q in ORD:
        s=AP[q]; w(f"### {NQ[q]} · `{s['id']}` · apertura `{s['apertura']}`\n")
        for i,e in enumerate(s['eventi'],1):
            t=e['titolo'] if not e.get('righe') else e['titolo']+' ('+' e '.join(r[2] for r in e['righe'])+')'
            lu=', '.join(x for x in(e['luogo'],e['indirizzo']) if x); r=f"{i}. **{t}**. {e['quando_didascalia'][0].upper()+e['quando_didascalia'][1:]} · {lu}."
            if e.get('prezzo'): r+=f" {e['prezzo']}."
            r+=f" [Fonte]({e['_fonte']})."
            if e['_nota']: r+=f" *Da ricontrollare: {e['_nota']}.*"
            w(r)
        w('')
n=9
for g in('08','15','22','29'):
    w(f"## {n}. Tutti al campo, esce venerdì {int(g)} gennaio\n"); n+=1
    w('Programma ufficiale.\n' if g=='08' else 'Da calendario di stagione: giorno, ora e campo abituali, da confermare il martedì.\n')
    for q in ORD:
        s=json.load(open(f'{F}/calcio-campo/schede/2027-01-{g}-{q}.json')); P=[]
        for p in s['partite']: k=p['_']; P.append(f"{p['casa']}-{p['ospite']}, {p['giorno']}, ore {p['ore']}, {p['via']} ({k['categoria']}, {k['zona']})")
        w(f"- **{NQ[q]}** · `{s['id']}` · scenetta `{s['apertura']}`: "+'; '.join(P)+'.')
    w('')
open('weekend-e-partite-gennaio-2027.md','w').write('\n'.join(o)); print(len('\n'.join(o)))
