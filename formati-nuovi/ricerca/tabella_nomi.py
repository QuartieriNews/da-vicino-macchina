"""tabella_nomi.py : scrive ../NOMI-E-ZONE.md con i dati di pagine.json (si lancia con «ricerca.py tabella»). Le regole stanno qui, i nomi in pagine.json."""
import os
F=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R="""# Nomi, zone e voce delle pagine «da vicino» (Riccardo, 28/12/2026)

**Da qui in poi tutta la produzione segue queste regole**, in tutte le rubriche: ricerca, testi, voce, prime scritte, didascalie, eventi, partite. Se un altro documento dice una zona o un nome diverso, vale questo. Il registro di Riccardo: https://claude.ai/artifact/Vu4Ym5kvZfNfPEAChNrmqJ. Il file si rigenera da `ricerca/pagine.json` con `python3 ricerca/ricerca.py tabella`: si corregge quello, non questo.

## Le zone
1. **Una storia vale per una pagina solo se è in un quartiere della sua zona.** Stesso municipio o «lì vicino» non basta. `python3 ricerca/ricerca.py dove "<quartiere>"` dice di chi è.
2. Un posto che non è nell'elenco (una via, una villa, una borgata) prende la pagina del quartiere in cui cade sulla mappa. I luoghi già controllati sono nelle tabelle.
3. **Si produce solo per le pagine della prima tabella.** Dal 28/12 alle 14:19 ci sono tutte e 37, anche quelle ancora da creare (decisione di Riccardo): le 24 da creare le fa il turno delle pagine nuove (`nuove/PIANO.md`). Le zone senza pagina servono a sapere di chi è un quartiere: le loro storie non si fanno.
4. I reel già consegnati o programmati non cambiano pagina.

## La voce
1. **All'inizio del reel la voce e la prima scritta usano la formula della colonna «All'inizio».** Dopo bastano le forme brevi. I nomi doppi si leggono sempre con la «e»: Primavalle Torrevecchia diventa «nei quartieri Primavalle e Torrevecchia».
2. **Se la storia è in un quartiere preciso della zona, si nomina quello e si dice che è vicino al quartiere della pagina:** «A Don Bosco, vicino a Cinecittà». Nelle pagine con due nomi si cita il più vicino dei due. Se la frase diventa troppo lunga, basta il quartiere, senza nominare la pagina: «A Don Bosco».
3. Cassia, Roma Nord e Roma Centro non sono quartieri, quindi al posto di «vicino a» si dice: «A La Storta, lungo la Cassia», «A Labaro, a Roma Nord», «A Monti, nel centro di Roma».
4. Il gancio dei primi 5 secondi resta la prima cosa: il nome sta dentro la frase, non al suo posto.
5. **Un rione non è un quartiere** (Riccardo, 30/12/2026: «Prati è un rione e non un quartiere»). A voce, sullo schermo e nelle didascalie si dice «nel rione Prati», «rione Monti», mai «quartiere Prati». I rioni di Roma sono 22: Monti, Trevi, Colonna, Campo Marzio, Ponte, Parione, Regola, Sant'Eustachio, Pigna, Campitelli, Sant'Angelo, Ripa, Trastevere, Borgo, Esquilino, Ludovisi, Sallustiano, Castro Pretorio, Celio, Testaccio, San Saba, Prati. Le nostre pagine sui rioni: Prati, Roma Centro, Trastevere Testaccio. `tools/consegna.py` ferma un reel che sbaglia (`ricerca/rioni.py`).
6. **La storia è fuori dal rione o dal quartiere che dà il nome alla pagina** (Riccardo, 30/12, 21:49): si chiama il quartiere vero («Nel quartiere Della Vittoria, vicino al rione Prati»); se i posti sono più di uno, «nei quartieri vicini al rione Prati». Mai «nel rione Prati» per una cosa successa a Della Vittoria, al Trionfale o a Borgo. Vale per tutte le pagine, anche per eventi e partite: nella didascalia ogni posto ha il suo quartiere.
7. **Il quartiere di un posto si guarda sulla mappa, non si va a memoria:** `python3 nuove/nuove.py dove <lat> <lon>`. L'errore da non rifare (28/12): via dell'Acqua Bullicante detta «al Pigneto», mentre è a Tor Pignattara; il lago dell'ex Snia è nel Prenestino Labicano, vicino al Pigneto.
8. **Una pagina che unisce due quartieri non è un quartiere (Riccardo, 31/12/2026).** Voce, scritte e didascalie li nominano tutti e due: «nei quartieri Trieste e Salario», «nei quartieri Eur e Torrino», «nei quartieri Primavalle e Torrevecchia»; mai «quartiere Trieste-Salario» né «a Trieste-Salario». Se il fatto è in uno solo si dice quello («al quartiere Trieste»); se è fuori, «vicino ai quartieri Trieste e Salario». «Trieste-Salario» resta solo nel nome della pagina («Trieste-Salario da vicino»).
"""
def scrivi(P):
    M=lambda s:s[0].upper()+s[1:]
    def tab(V,ident):
        o=["| Pagina | Municipio | All'inizio | Dopo | Quartiere preciso | Quartieri della zona |","|---|---|---|---|---|---|"]
        for p in V:
            n=f"**{p['nome']}**"+(f" (`{p['id']}`)" if ident else "")+(f"; diventerà **{p['nome_futuro']}** {p['quando']}" if p.get("nome_futuro") else "")
            av=M(p["a_voce"])+(f"; con il nome nuovo, {M(p['a_voce_futura'])}" if p.get("a_voce_futura") else "")
            z=", ".join(p["zone"])+("" if not p.get("luoghi") else ". Luoghi: "+", ".join(p["luoghi"]))
            o.append(f"| {n} | {p['municipio']} | {av} | {p['dopo']} | {p['vicino']} | {z} |")
        return "\n".join(o)
    es=[p for p in P["pagine"] if p["stato"]=="esiste"]; pr=[p for p in P["pagine"] if p["stato"]!="esiste"]
    T=[R,"## Pagine che si producono",f"### Già aperte ({len(es)})",tab(es,1),f"### Da creare, ma già in produzione ({len(pr)})",tab(pr,1),
       *([f"## Pagine da creare: per ora non si produce ({len(P['pagine_da_creare'])})",tab(P["pagine_da_creare"],1)] if P["pagine_da_creare"] else []),
       f"## Zone senza pagina in questa fase ({len(P['zone_senza_pagina'])})","Le storie di questi quartieri non si producono per nessuna pagina.",
       "| Zona | Municipio | Quartieri |\n|---|---|---|\n"+"\n".join(f"| {p['nome']} | {p['municipio']} | {', '.join(p['zone'])+('' if not p.get('luoghi') else '. Luoghi: '+', '.join(p['luoghi']))} |" for p in P["zone_senza_pagina"]),
       "## Idee aperte\n"+"\n".join(f"- {p['nome']}: {p['idea']}." for p in P["pagine"] if p.get("idea")),
       "## Fatto\n- 31/12/2026: Il weekend e Tutti al campo dicono «nei quartieri Trieste e Salario», «nei quartieri Eur e Torrino», «nei quartieri Primavalle e Torrevecchia» (voci `kit-wkt-*` e `kit-cm-nonna-stadio`)."]
    f=f"{F}/NOMI-E-ZONE.md"; open(f,"w",encoding="utf8").write("\n\n".join(T)+"\n"); print("scritto",f)
