# Mettere i reel nuovi su Facebook e Instagram (solo il laboratorio)

Business Suite, Edge del PC PERSONALE, con Claude in Chrome. Circa 45 secondi a reel. Mai «Boost», «Publish now», «Share».
Permesso di Riccardo (23/12, 15:48): ogni reel con esito «si» si carica senza chiedere, a gruppi, ogni tanto.

1. Dentro il ramo `uscite`: `git pull --rebase`, poi `python3 prepara_pubblica.py [fino-al] [id da lasciare fuori…]`. Fa i pezzi da 3,5 MB in `/home/claude/pubblica/sc/<MM-GG_HHMM_pagina>/` con `cap.json`.
2. Aprire una scheda propria sul compositore: `latest/reels_composer/?asset_id=<pagina>&business_id=1502604111970311`, aspettare 7 s, valutare `compositore.js` (la prima volta incollandolo; poi tenerlo in `sessionStorage`, che dura finché la scheda è aperta) e `motore.js`.
3. `file_upload` di `cap.json` + `part_00`, poi degli altri pezzi, sul campo «qn chunk» (massimo 3,8 MB a chiamata).
4. `await __carica()`, `await __data()`, `await __programma()`: ognuna si ferma da sola («STOP», «DIVERSO», «NON PROGRAMMATO») se pagina, pezzi, didascalia, data o ora non tornano.
5. Lista: `latest/posts/scheduled_posts?asset_id=…`, valutare `lista.js`: `await __elenco()`, `__riassunto()`, `__vecchi()`, `await __inBozze(post)`. I post vecchi si spostano in bozze solo dopo che il nuovo è programmato.
6. `python3 segna_nuovi.py <data> id:pagina:HH:MM …` dentro `uscite`, poi commit e push: così il turno automatico non carica doppioni.

Pagine (asset_id): Prati 1537526532766844, Ostia 1513398131854110, Monteverde 1566182336569266, Garbatella 1455531090982668, Centocelle 2416500298392574, Montesacro 186985518337675.

## Lezioni
- **Didascalia**: dopo averla incollata serve `blur()`, se no si vede ma non viene salvata (28 reel il 23/12, tutti riparati). Alla fine `__riassunto()` deve dire «senza didascalia: 0».
- **Correggere la didascalia di un reel già programmato su Facebook** («Edit Post»): togliere indirizzi e domini, se no nasce l'anteprima di un link.
- **«Leave site?»**: il compositore ha dati non salvati; premere «Cancel» e «Discard changes».
- I post spostati in bozze restano in lista come «Failed to publish»: è normale.
- `file_upload` legge solo file sotto `/home/claude`.
- Gruppi di azioni nel browser sotto i 2 minuti e mezzo.
- Lavorare in una scheda propria: Riccardo può usare le altre.
- `__inBozze` provata il 23/12 alle 19:25. La lista non si aggiorna da sola: dopo gli spostamenti ricaricare la pagina.
- **Versione corretta di un reel già programmato** (stesso testo): prima i due post vecchi in bozze con `__inBozze(post, true)`, poi si carica la versione nuova; al contrario non si distinguono più.
- **Versione nuova di un reel già su Meta**: `prepara_pubblica.py <fino-al> rifai=<id>` prepara solo quello, anche se è già segnato come programmato.
- **Valutare il codice in una chiamata a parte**: `(0,eval)(sessionStorage.getItem('qnMot'))` funziona solo prima di un `await`; dopo, la pagina lo blocca. Quindi una chiamata salva il testo di `motore.js` in `sessionStorage`, la successiva lo valuta.
- **31/12**: `prepara_pubblica.py` prende anche i reel di oggi, se escono fra almeno 40 minuti. Nome della pagina in `cap.json`: «Cinecittà» con l'accento, «Angela», «Salario» (l'ultima parola del nome), se no il caricamento si ferma con «STOP pagina».
- **Se il testo nuovo è diverso dal vecchio** (es. «rione» al posto di «quartiere»): prima si programma il nuovo, poi si mettono in bozze i due vecchi trovandoli per testo. Così non resta mai un buco.
- `find` «qn chunk» dopo ogni pagina nuova: il riferimento del campo è sempre lo stesso (`ref_170` il 31/12). Tre caricamenti e un gruppo di azioni per reel, circa 40 secondi con i video sotto i 10 MB (`correzioni/leggeri.py`).

## Didascalie di post gia' usciti da mettere a posto (sì di Riccardo, 1/1/2027)
Testi in `didascalie-da-correggere.json` (14). Per ognuna: aprire il post, guardare su Facebook se il testo c'e' gia', incollare `testo`, salvare, ricontrollare, poi segnare `fatto_instagram` e `fatto_facebook` e fare push. Il video non si tocca.
