# «Paparazzi» (I VIP del quartiere, Montesacro, Ennio Flaiano)

Nuova direzione di Riccardo (24/12, 10:54): si parte dal **fatto curioso**, si crea interesse, poi si svela e si chiude con
l'**orgoglio di quartiere**; **foto vere**, della persona e delle vie, non disegni. **Non è produzione.**

Struttura, uguale per ogni persona:
1. **Il fatto** (0-7 s): una cosa che tutti conoscono, e «c'entra Montesacro».
2. **La storia** (7-26 s): come è andata, con foto d'epoca in bianco e nero.
3. **La domanda** (26-29 s): «E chi era?», volto sfocato.
4. **L'invito** (29-32 s, idea di Riccardo del 24/12, 12:04): «Te lo dico. Ma prima, segui la pagina!»; il tasto «Segui» è lo scatto che
   comincia a mettere a fuoco il volto. La musica si ferma e riparte con le strade. Una freccia porta l'occhio verso il tasto vero, in basso a sinistra.
5. **La rivelazione** (32-44 s): le vie del quartiere a colori, la targa con il nome coperto, il lampo, il volto.
6. **L'orgoglio** (44-52 s): «è roba di Montesacro», «mandalo a un vicino che non lo sa».

Regola visiva: il mondo e ieri in bianco e nero, il quartiere di oggi a colori; ogni taglio è lo scatto di un flash
(mai più di tre lampi a schermo pieno al secondo); titoli giganti gialli, appunti a pennarello come su un provino fotografico.

- `prepara.py` ritaglia e uniforma le foto (contrasto e grana: i volti non si toccano); `foto.json` ha pagina, autore e licenza di ognuna.
  Le foto stanno nel magazzino privato, `immagini/esperimento-*.jpg`.
- `voci.py` calcola la scaletta dalla voce tagliata (Gemini 3.1, Umbriel); `scena.js` disegna tutto; `suoni10.py` fa scatto, carica, pagine, pellicola.
- Per una puntata nuova servono: un fatto verificato, 10-14 foto libere, 1-2 foto della persona con licenza, 3 vie del quartiere, la targa o la casa.

Fonti: G. Gissing, «By the Ionian Sea» (1901), cap. XII-XIII; E. Flaiano, «La solitudine del satiro» («Fogli di via Veneto», giugno 1958),
dove racconta la scelta del nome. Fellini ha dato anche altre spiegazioni: in didascalia si scrive «lo raccontò Flaiano».
