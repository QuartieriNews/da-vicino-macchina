#!/usr/bin/env python3
"""Didascalie dei post: python3 captions.py  ->  out/didascalie.md e out/didascalie.json"""
import json, sys
sys.path.insert(0, "/home/claude/davicino/scripts")
from build_materials import EP

ROOT = "/home/claude/davicino"

TEASER = {
    "prati": "Via Cola di Rienzo: il figlio di un oste che sognava la Roma antica, diventò tribuno nel 1347 e fu tradito da un paio di braccialetti. Cinque secoli dopo, Wagner gli dedicò un'opera.",
    "trieste": "Viale Regina Margherita: la prima regina d'Italia. Carducci le dedicò un'ode, Napoli una pizza, il Monte Rosa il rifugio più alto d'Europa.",
    "montesacro": "Piazza Menenio Agrippa: il console che, con un racconto su braccia e stomaco, fece scendere la plebe dal Monte Sacro. Da quella trattativa nacquero i tribuni della plebe.",
    "pietralata": "Via Galla Placidia: ostaggio dei Visigoti dopo il sacco di Roma del 410, poi loro regina, poi Augusta e al governo dell'Impero d'Occidente.",
    "centocelle": "Piazza San Felice da Cantalice: il frate che per quarant'anni girò Roma a piedi nudi rispondendo «Deo gratias». E che una moneta nel sacco proprio non la voleva.",
    "torreangela": "Via Amico Aspertini: il pittore che, secondo Vasari, dipingeva con due mani insieme. E riempiva taccuini di disegni dall'antico.",
    "cinecitta": "Viale San Giovanni Bosco: il ragazzo dei giochi di prestigio che a Valdocco, sotto una tettoia, diede vita ai Salesiani.",
    "garbatella": "Piazza Benedetto Brin: l'ingegnere delle corazzate che allarmarono la marina britannica. Qui, il 18 febbraio 1920, è nata la Garbatella.",
    "torrino": "Viale Beato Battista Spagnoli: il frate poeta che Lutero lesse da bambino, che Erasmo chiamava il Virgilio cristiano e che Shakespeare cita come «vecchio Mantovano».",
    "ostia": "Piazza Anco Marzio: secondo la tradizione, il quarto re di Roma. Il primo ponte sul Tevere, la prima prigione e, alla foce del fiume, Ostia.",
    "marconi": "Via Oderisi da Gubbio: un miniatore del Duecento così famoso che Dante lo incontra in Purgatorio, a parlare della gloria che passa in fretta.",
    "monteverde": "Via di Donna Olimpia: «la papessa» della Roma del Seicento. E se il 7 gennaio vedi una carrozza in fiamme correre verso ponte Sisto, la leggenda dice che è lei.",
    "aurelio": "Via Gregorio VII: il papa di Canossa. Un imperatore in attesa nella neve per tre giorni e tre notti, poi la vendetta, il sacco di Roma e l'esilio a Salerno. Da qui il nostro «andare a Canossa».",
    "primavalle": "Battistini non è solo il capolinea della metro A: era il re dei baritoni. Alza il volume per ascoltare la sua voce, incisa nel 1906.",
    "cassia": "Via Vibio Mariano: la «Tomba di Nerone» in realtà è la sua. E nel 1804 ci si schiantò contro il pallone dell'incoronazione di Napoleone.",
}
TEASER.update({   # seconde puntate
    "prati_2": "Via Pietro della Valle: il nobile romano che nel Seicento attraversò l'Oriente, copiò per primo il cuneiforme a Persepoli e portò a Roma, per cinque anni, il corpo della moglie amata. E i primi gatti d'Angora.",
    "trieste_2": "Piazza Winckelmann: il figlio di un calzolaio che si innamorò delle statue di Roma, inventò la storia dell'arte e ispirò Canova. Morì accoltellato in una locanda di Trieste.",
    "montesacro_2": "Via Jacopo Sannazzaro: il poeta dell'Arcadia, stampata a sua insaputa mentre era in esilio. Sulla sua tomba Apollo e Minerva diventarono Davide e Giuditta.",
    "pietralata_2": "Via Mozart: a quattordici anni ascoltò in Sistina il Miserere che il papa vietava di copiare, e lo trascrisse a memoria. Niente scomunica: qualche mese dopo, lo Speron d'oro.",
    "centocelle_2": "Via Domenico Panaroli: il medico romano che nel 1643 entrò nel Colosseo, allora covo di ladri pieno di vegetazione, e ne contò le piante.",
    "torreangela_2": "Via Jacopo Torriti: il mosaicista che a San Giovanni in Laterano si ritrasse vestito da frate e firmò l'opera, e a Santa Maria Maggiore stese il suo cielo d'oro.",
    "cinecitta_2": "Viale Spartaco: il gladiatore trace che fuggì da Capua con settanta compagni e coltelli da cucina, e batté i Romani almeno nove volte.",
    "garbatella_2": "Via Pigafetta: era sulla Victoria, l'unica nave tornata dal primo giro del mondo. Al ritorno, il suo diario rivelò il giorno perduto.",
    "torrino_2": "Via Sant'Andrea Corsini: da ragazzo scapestrato a vescovo di Fiesole, mandato dal papa a mettere pace tra le fazioni di Bologna.",
    "ostia_2": "Piazza Giuliano della Rovere: prima del papato e di Michelangelo, il futuro Giulio II costruì il castello di Ostia.",
    "marconi_2": "Via Bartolomeo Cristofori: per il principe Ferdinando de' Medici inventò il fortepiano, l'antenato del pianoforte. Uno dei suoi tre strumenti rimasti è a Roma.",
    "monteverde_2": "Via Edoardo Jenner: il medico di campagna che faceva volare le mongolfiere, studiava il cuculo e nel 1796 provò il primo vaccino.",
    "aurelio_2": "Via Maria Malibran: più di tre ottave di voce, ruoli da soprano, contralto e perfino tenore. Una leggenda dell'opera, morta a ventotto anni.",
    "primavalle_2": "Via Giuseppe Mezzofanti: il figlio di un falegname bolognese che parlava settantotto lingue senza essere mai uscito dall'Italia.",
    "cassia_2": "Via Flaminia: prende il nome da Gaio Flaminio, l'uomo del popolo che la costruì e che morì nella nebbia del Trasimeno contro Annibale.",
})
WIKI = {
    "prati": ["Cola di Rienzo"], "trieste": ["Margherita di Savoia", "Capanna Regina Margherita"], "montesacro": ["Agrippa Menenio Lanato", "Monte Sacro (Roma)", "Secessio plebis"],
    "pietralata": ["Galla Placidia", "Mausoleo di Galla Placidia"], "centocelle": ["Felice da Cantalice", "Chiesa di San Felice da Cantalice"],
    "torreangela": ["Amico Aspertini"], "cinecitta": ["Giovanni Bosco", "Basilica di San Giovanni Bosco"], "garbatella": ["Benedetto Brin", "Garbatella"],
    "torrino": ["Battista Spagnoli"], "ostia": ["Anco Marzio"], "marconi": ["Oderisi da Gubbio"],
    "monteverde": ["Olimpia Maidalchini"], "aurelio": ["Papa Gregorio VII", "Umiliazione di Canossa"], "primavalle": ["Mattia Battistini"], "cassia": ["Tomba di Nerone"],
}
WIKI.update({"prati_2": ["Pietro Della Valle"], "trieste_2": ["Johann Joachim Winckelmann"], "montesacro_2": ["Jacopo Sannazaro"],
             "pietralata_2": ["Wolfgang Amadeus Mozart", "Miserere (Allegri)"], "centocelle_2": ["Domenico Panaroli"], "torreangela_2": ["Jacopo Torriti"],
             "cinecitta_2": ["Spartaco"], "garbatella_2": ["Antonio Pigafetta"], "torrino_2": ["Andrea Corsini (santo)"],
             "ostia_2": ["Papa Giulio II", "Castello di Giulio II"], "marconi_2": ["Bartolomeo Cristofori"], "monteverde_2": ["Edward Jenner"],
             "aurelio_2": ["Maria Malibran"], "primavalle_2": ["Giuseppe Gasparo Mezzofanti"], "cassia_2": ["Gaio Flaminio Nepote", "Via Flaminia"]})


TEASER3 = {   # formato 3 (12 novembre): il gancio del reel, poi la domanda
    "prati": "Lo tradirono i suoi braccialetti d'oro. Il figlio di un oste che sognava la Roma antica, tribuno nel 1347, ucciso nel 1354 mentre fuggiva travestito. Dal 1911 è la strada principale di Prati.",
    "prati_2": "Per cinque anni viaggiò con il corpo della moglie. Pietro Della Valle, nobile romano: Persepoli, il primo cuneiforme copiato da un europeo, Sitti Maani sepolta all'Aracoeli. E i primi gatti d'Angora.",
    "montesacro_2": "Sulla sua tomba Apollo è diventato Davide. Jacopo Sannazaro, il poeta dell'Arcadia, stampata a sua insaputa mentre era in esilio.",
    "pietralata": "Rapita dai Goti, ne diventò la regina. Poi Augusta, e al governo dell'Impero d'Occidente. La sua via è a Casal Bruciato.",
    "pietralata_2": "A quattordici anni copiò a memoria la musica segreta del papa, dopo averla sentita due volte. Via Mozart, al Tiburtino III.",
    "centocelle_2": "Contò le piante del Colosseo. Domenico Panaroli, medico romano: nel 1643 l'anfiteatro era un covo di ladri pieno di vegetazione.",
    "torreangela": "Dipingeva con due mani insieme, il chiaro con una e lo scuro con l'altra. Amico Aspertini, pittore bolognese del Rinascimento. La sua via è a Torre Gaia.",
    "torreangela_2": "Si è firmato dentro un mosaico, con il suo ritratto. Jacopo Torriti, mosaicista del Duecento: San Giovanni in Laterano e Santa Maria Maggiore.",
    "cinecitta_2": "Lo schiavo che fece tremare Roma. Spartaco e i suoi furono crocifissi lungo la via Appia, che oggi passa a meno di tre chilometri dal suo viale.",
    "garbatella": "La Garbatella è nata il 18 febbraio 1920, con una prima pietra posata dal re in piazza Benedetto Brin. Ecco chi era l'ingegnere delle corazzate.",
    "garbatella_2": "Fece il giro del mondo e perse un giorno. Antonio Pigafetta era sulla Victoria, l'unica nave tornata dal primo giro del mondo.",
    "torrino": "Citato da Shakespeare, ma molti pensarono a Virgilio. Battista Spagnoli, il «vecchio Mantovano» di Pene d'amor perdute.",
    "torrino_2": "Un ragazzaccio fiorentino diventato santo: vescovo controvoglia, poi paciere tra le fazioni di Bologna.",
    "ostia_2": "Da cardinale costruì il castello di Ostia, da papa chiamò Michelangelo e Raffaello. Giuliano della Rovere, Giulio II.",
    "marconi": "Dante lo incontrò in Purgatorio. E in via Oderisi da Gubbio, al numero 18, ha vissuto per oltre trent'anni Mario Brega: dal 2023 c'è una targa.",
    "marconi_2": "Inventò l'antenato del pianoforte. Bartolomeo Cristofori e la meccanica a martelletti: uno dei suoi tre fortepiani rimasti è a Roma.",
    "primavalle_2": "Parlava settantotto lingue, senza mai uscire dall'Italia. Giuseppe Mezzofanti, figlio di un falegname bolognese, cardinale.",
    "monteverde_2": "Trovò nelle mucche l'arma contro il vaiolo. Edward Jenner e la prova del 1796 su James Phipps, nove anni.",
    "aurelio_2": "Cantava perfino i ruoli da tenore. Maria Malibran: più di tre ottave, la gondola alla Fenice, la caduta da cavallo a ventotto anni.",
    "cassia_2": "La Flaminia porta il nome di un console morto nella nebbia del Trasimeno, contro Annibale. E passa ancora da Ponte Milvio.",
}
WIKI3 = {"prati": ["Cola di Rienzo", "Prati (rione di Roma)"], "pietralata": ["Galla Placidia"], "marconi": ["Oderisi da Gubbio", "Mario Brega"], "garbatella": ["Benedetto Brin", "Garbatella"],
         "ostia_2": ["Papa Giulio II", "Castello di Giulio II"]}


TEASER3.update({   # puntate 3 e 4 (12 novembre)
    "trieste_3": "Sotto questa via, una delle Madonne dipinte più antiche del mondo. Priscilla, le catacombe sulla Salaria: tredici chilometri di gallerie e una Madonna del terzo secolo con il profeta che indica la stella.",
    "trieste_4": "Una principessa diventata santa per una leggenda. Costantina, figlia di Costantino: il suo mausoleo rotondo sulla Nomentana è diventato la chiesa di Santa Costanza.",
    "prati_3": "Si fece padrone di Roma e finì assediato a Castel Sant'Angelo. Crescenzio, capo dei nobili romani, contro l'imperatore Ottone III, nel 998.",
    "prati_4": "Volle Roma capitale, ma non fece in tempo a vederla. Camillo Benso, conte di Cavour: «libera Chiesa in libero Stato», e una statua davanti al Palazzaccio.",
    "montesacro_3": "Qui hanno trovato una donna vissuta molto prima di Roma. Sacco Pastore, lungo l'Aniene: due crani di Neanderthal, tra ossa di elefanti, ippopotami e rinoceronti.",
    "montesacro_4": "La piazza di un uomo che non ha mai visto il quartiere. Pier Carlo Talenti, fratello dell'ingegnere che costruì Talenti sulle terre di famiglia.",
    "pietralata_3": "Da lui discendono quasi tutti i vescovi del mondo, papa compreso. Il cardinale Scipione Rebiba e il nome di Rebibbia.",
    "pietralata_4": "Il nome di una famiglia che Firenze provò a cancellare. I Pazzi, la congiura del 1478 contro i Medici, e il casale che a Roma porta ancora il loro nome.",
    "centocelle_3": "Imperatore a ottant'anni, regnò venti giorni. I Gordiani e la loro villa sulla Prenestina, oggi il parco di Villa Gordiani.",
    "centocelle_4": "Un quartiere che prende il nome dalle pentole. San Marcellino, le catacombe sulla Labicana e le pignatte nella cupola del mausoleo di Elena.",
    "torreangela_3": "A Tor Bella Monaca la monaca non è mai esistita. La torre del 1317, Pietro Monaca, e un nome storpiato per secoli fino alla leggenda.",
    "torreangela_4": "Invece di decorare palazzi, aprì scuole per i contadini. Duilio Cambellotti, autodidatta, artista della spiga di grano e dell'Agro romano.",
    "cinecitta_3": "Cieco, con un solo discorso fece respingere la pace con il re Pirro. Appio Claudio, il censore della via Appia e del primo acquedotto di Roma.",
    "cinecitta_4": "Una torre di trenta metri con il nome di un mestiere. Tor Fiscale, tra gli acquedotti Claudio e Marcio, e la Scuola 725 di don Roberto Sardelli.",
    "garbatella_3": "Un santo di cui nessuno conosce il nome. Adautto, «l'aggiunto», sepolto nelle catacombe di Commodilla, dove c'è la più antica scritta in volgare che conosciamo.",
    "garbatella_4": "Un milione di dischi, ma niente disco d'oro. Alvaro Amici, cresciuto alla Garbatella, e i suoi Stornelli romani del 1962.",
    "torrino_3": "Da Roma accese il Cristo di Rio. Guglielmo Marconi, il segnale del 12 ottobre 1931 e l'obelisco di Arturo Dazzi all'EUR, inaugurato solo nel 1959.",
    "torrino_4": "Scelse come simbolo un cane a sei zampe. Enrico Mattei, l'ENI e il Palazzo di vetro all'EUR: per cinquant'anni il più alto di Roma dopo San Pietro.",
    "ostia_3": "Volle fare di Roma una città di mare. Paolo Orlando, il Comitato Pro Roma Marittima, la nuova Ostia e la ferrovia che la collega alla città.",
    "ostia_4": "Il figlio la lasciò a terra con un trucco. Santa Monica, madre di Agostino: lo seguì fino a Milano, e morì a Ostia aspettando la nave.",
    "aurelio_3": "Seppe della vittoria due giorni prima. Pio V, la Lega Santa e Lepanto, 7 ottobre 1571. E no, non fu il primo papa vestito di bianco.",
    "marconi_3": "Nel 1894 scriveva già della televisione. Quirino Majorana, fisico, pioniere della telefonia senza fili e zio di Ettore Majorana.",
    "marconi_4": "La chiesa di una santa che non è mai esistita. Da Sancti Abbacyri a Santa Passera: come la lingua ha inventato una santa sul Tevere.",
    "monteverde_3": "Giocatore d'azzardo, cacciato da un ospedale, poi patrono dei malati. Camillo de Lellis e il San Camillo di Monteverde.",
    "monteverde_4": "Un ragazzo di Varese morto a due passi da qui. Francesco Daverio, guida di Garibaldi, caduto sul Gianicolo il 3 giugno 1849.",
    "aurelio_4": "Un papa che scalò il Monte Rosa da una parete mai salita prima. Achille Ratti, Pio XI, alpinista e primo sovrano della Città del Vaticano.",
    "primavalle_3": "Un cardinale che scriveva lettere d'amore a Lucrezia Borgia. Pietro Bembo e le Prose della volgar lingua.",
    "primavalle_4": "Una villa che cambiò l'architettura, poi lasciata cadere. I Sacchetti, Pietro da Cortona e il nome della Pineta Sacchetti.",
    "cassia_3": "Una villa nata da una gallina bianca caduta dal cielo. La villa di Livia a Prima Porta, l'alloro dei trionfi e l'Augusto ritrovato nel 1863.",
    "cassia_4": "Il marito contro il fratello, proprio qui. Fausta, Costantino, Massenzio e le due storie del nome Labaro.",
})
WIKI3.update({
    "trieste_3": ["Catacombe di Priscilla", "Trieste (Roma)"], "trieste_4": ["Costantina", "Mausoleo di Santa Costanza"],
    "prati_3": ["Crescenzio Nomentano"], "prati_4": ["Camillo Benso, conte di Cavour", "Piazza Cavour (Roma)"],
    "montesacro_3": ["Uomo di Saccopastore"], "montesacro_4": ["Talenti (Roma)"],
    "pietralata_3": ["Scipione Rebiba", "Rebibbia"], "pietralata_4": ["Casal de' Pazzi", "Congiura dei Pazzi"],
    "centocelle_3": ["Gordiano I", "Villa Gordiani"], "centocelle_4": ["Marcellino e Pietro", "Mausoleo di Elena", "Torpignattara"],
    "torreangela_3": ["Tor Bella Monaca", "Torre Angela"], "torreangela_4": ["Duilio Cambellotti", "Torre Angela"],
    "cinecitta_3": ["Appio Claudio Cieco", "Appio Claudio (Roma)"], "cinecitta_4": ["Tor Fiscale"],
    "garbatella_3": ["Catacombe di Commodilla", "Garbatella"], "garbatella_4": ["Alvaro Amici"],
    "torrino_3": ["Guglielmo Marconi", "Obelisco di Marconi"], "torrino_4": ["Enrico Mattei", "Palazzo ENI"],
    "ostia_3": ["Paolo Orlando"], "ostia_4": ["Santa Monica"],
    "aurelio_3": ["Papa Pio V", "Aurelio (Roma)"], "marconi_3": ["Quirino Majorana", "Marconi (zona di Roma)"], "marconi_4": ["Chiesa di Santa Passera"], "monteverde_3": ["Camillo de Lellis", "Azienda ospedaliera San Camillo-Forlanini"], "monteverde_4": ["Francesco Daverio"], "aurelio_4": ["Papa Pio XI", "Aurelio (Roma)"], "primavalle_3": ["Pietro Bembo", "Primavalle"], "primavalle_4": ["Villa del Pigneto"], "cassia_3": ["Villa di Livia", "Prima Porta"], "cassia_4": ["Fausta", "Labaro (Roma)"],
})


def wlink(t):
    return "https://it.wikipedia.org/wiki/" + t.replace(" ", "_")


def caption(slug):
    e = EP[slug]
    if e.get("format") == 3:
        by_sa = "BY-SA" in e["credits_short"]
        tag = e["account"].replace(" ", "").replace("-", "").replace("à", "a")
        ask = " ".join(e["closing"]["question"])
        lines = [TEASER3[slug], "", ask + " Scrivilo nei commenti.", "",
                 "Fonti: " + "; ".join(f"Wikipedia, «{t}» {wlink(t)}" for t in (WIKI3[slug] if slug in WIKI3 else WIKI[slug]))
                 + ("; Wikisource, Purgatorio XI" if slug == "marconi" else "") + "; Wikidata.",
                 "Mappa: © OpenStreetMap contributors, https://www.openstreetmap.org/copyright",
                 "Immagini da Wikimedia Commons: " + e["credits_short"].replace("mappa © OpenStreetMap; ", "").replace("; mappa © OpenStreetMap", ""),
                 "Voce, musica e video realizzati con l'IA da fonti aperte." + (" Video con licenza CC BY-SA 4.0." if by_sa else ""),
                 "", f"#ChiEra #{tag} #Roma #Municipio{e['mun']} #StoriadiRoma"]
        return "\n".join(lines)
    return caption_old(slug)


def caption_old(slug):
    e = EP[slug]
    by_sa = "BY-SA" in e["credits_short"]
    tag = e["account"].replace(" ", "").replace("-", "").replace("à", "a")
    lines = [TEASER[slug], "",
             "Fonti: Wikipedia (" + "; ".join(WIKI[slug]) + ")" + (", Wikisource (Purgatorio, canto XI)" if slug == "marconi" else "") + " e Wikidata.",
             "Immagini: " + e["credits_short"],
             "Voce, musica e video realizzati con l'IA da fonti aperte." + (" Video con licenza CC BY-SA 4.0." if by_sa else ""),
             "", f"#ChiEra #{tag} #Roma #Municipio{e['mun']} #StoriadiRoma"]
    return "\n".join(lines)


if __name__ == "__main__":
    out, md = {}, ["# Chi era? · didascalie dei reel: prime puntate (versione 2) e seconde puntate", ""]
    for slug, e in EP.items():
        c = caption(slug)
        out[slug] = {"account": e["account"], "street": f"{e['street']['kind']} {e['street']['name']}", "caption": c}
        md += [f"## {e['account']} · {e['street']['kind']} {e['street']['name']}", "", c, ""]
    json.dump(out, open(f"{ROOT}/out/didascalie.json", "w"), ensure_ascii=False, indent=1)
    open(f"{ROOT}/out/didascalie.md", "w").write("\n".join(md))
    print("\n".join(md[:12]))
