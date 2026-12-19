"""Write docs/scritto-qui-copioni.md (all reel texts, as read by the voice) from episodes.py."""
import sys
import time

sys.path.insert(0, "/home/claude/scritto-qui/scripts")
import episodes  # noqa: E402

DONE = {"2", "3", "5", "6"}  # consegnati il 10; gli altri si aggiornano con DONE_NOW
import json as _j, os as _o
DONE |= {k for k, e in episodes.EP.items() if e["slug"].replace("scritto-qui-", "") in _j.load(open("/home/claude/scritto-qui/web/assets.json"))}
NOTE = {
    "1": "Corretto l'11 novembre dopo il controllo del dossier: Irene non era seduta sul muretto (era in piedi con un'amica, lui appoggiato al muretto), l'incontro non è in piazza Giovanni da Triora, e l'appuntamento è di pomeriggio. Da rifare voce e video.",
    "4": "Corretto l'11 novembre: nel racconto è un attizzatoio di ferro, non una sbarra. Da rifare voce e video.",
    "10": "Corretto l'11 novembre: la rondine viene salvata sotto Ponte Sisto, non a Donna Olimpia; il Riccetto si tuffa dalla barca.",
    "19": "Nuovo (Montesacro), dal dossier ChatGPT verificato: scuola di piazza Monte Baldo, Johnny, zaini e armi agli attaccapanni (2 fonti); la paglia ha 1 fonte.",
    "20": "Nuovo (Ostia), dal dossier: favola «Sulla spiaggia di Ostia» in Favole al telefono; lo stabilimento non è indicato nel racconto.",
    "21": "Nuovo (Cinecittà 2), dal dossier: certezza media, alcuni dettagli (Ines orfana, Bambina che non parla) hanno una sola fonte. Scelto al posto di Il bar di Cinecittà di Walter Veltroni (autore politico e troppo simile a Cinecittà 1).",
    "22": "Nuovo (Marconi 2), dal dossier: racconto di Antonio Manzini nel volume collettivo Storie dalla città eterna (Sellerio, 2015).",
    "23": "Nuovo (Trieste-Salario 2), dal dossier: novella «Mondo di carta» (1909); Pirandello è di pubblico dominio.",
    "24": "Nuovo (Centocelle 2), dal dossier: il lago è identificato con l'ex Snia; il nome attuale è un'inferenza geografica (1 fonte).",
    "25": "Nuovo (Torre Angela 2), dal dossier: via delle Allodole 31 a Torre Maura, la bidella e i temi del professor Romoli (2 fonti).",
    "7": "Testo corretto il 10 novembre sera e l'11 mattina (la caduta di Zerocalcare resta un mistero, non un'aggressione accertata): le fonti confermano Zerocalcare colpito alla testa e in coma, il «pullman della salvezza», i 36 sopravvissuti e le dodici ore; non confermavano il bullo, i tre mesi e l'aggressione mentre gli amici cercano provviste.",
    "8": "Testo corretto: sotto Villa Ada vivono gli atleti russi fuggiti dalle Olimpiadi del 1960, che temono l'arrivo dell'Unione Sovietica (non «qualcuno che ha fame»).",
    "9": "Testo corretto: Gin inganna Step per portargli via la benzina e lui la «sequestra» per una cena con gli amici; il dettaglio del serbatoio svuotato non era confermato.",
    "12": "Testo corretto: aggiunti Fabio e Domenico e il colpo alla mafia cinese, che è il cuore della trama; prima edizione 2016 (BookMe), qui si cita la riedizione DeA Planeta 2019.",
    "13": "Testo corretto: il primo caso è un anziano trovato morto in casa, e pochi giorni dopo un secondo uomo che conosceva il primo. L'11 novembre tolta la parola «suicidio» dal reel (filtro sui temi delicati).",
    "14": "Testo corretto: il contratto da stagista non viene rinnovato, poi il colloquio andato male a Prati e la bottega della sarta che fa vestiti per bambini; il produttore affascinante.",
    "15": "Testo corretto l'11 novembre con il dossier: Giovanni è un volto noto del telegiornale, muore all'improvviso dopo un'ultima diretta; anni dopo il collega e amico torna sulle sue carte in un ufficio di Saxa Rubra; le lettere ad Angela. Presentato come romanzo, non come caso reale.",
    "16": "Nuovo (Marconi). Fonti: doppiozero, sololibri, newitalianbooks, scheda dell'Istituto Massimo con l'inizio del libro. Il libro nacque con i bambini della scuola Collodi del Trullo: da mettere nella didascalia del post. Le due esclamazioni «Li marziani!» e «Er disco volante!» sono le uniche parole prese dal libro (cinque parole in tutto).",
    "17": "Nuovo (Aurelio). Fonti: filodiritto (riassunto completo), vediromainbici (il filobus 75 di Monteverde Vecchio, in servizio dal 1951 al 1970).",
    "26": "Nuovo (Montesacro 2), 11 novembre. Fonti: doppiozero (Totetaco è Monte Sacro nella lingua del bambino), saggio di Edizioni Ca' Foscari su Aracoeli (i primi quattro anni quasi solo con la madre, primi anni Trenta, il trasferimento nei «Quartieri Alti» dopo il matrimonio), saggio di Nieddu per il Progetto Blio (le «1400 giornate a Totetaco», le canzoncine da culla in spagnolo).",
    "28": "Nuovo (Torrino 1), 11 novembre. Riserva del dossier ChatGPT (luogo con una sola fonte), confermata con l'estratto ufficiale dell'editore pubblicato da Il Libraio: laghetto dell'EUR, mercoledì 17 gennaio, la fuga dell'uomo in tuta, le due ragazzine spinte in acqua, il tuffo di Ansaldi che non sa nuotare. È l'inizio del romanzo: nessun finale svelato.",
    "27": "Nuovo (Aurelio 2), 11 novembre. Fonti: Il Foglio (Valle Aurelia, il bar Porcacci sullo Stradone, il narratore in pensione, le pagine su Lenin, il Monte d'Argilla e i mattoni) e doppiozero (le scale mobili della metro non riparate per sette mesi, la ciminiera della fornace, la borgata di Valle dell'Inferno, la leggenda di Lenin nel 1908).",
}
out = ["# Scritto qui · testi dei reel (copioni)", "",
       "Testi letti dalla voce, così come sono in `episodes.py`. Tutti raccontati con parole nostre, senza citazioni dai libri. "
       f"Aggiornato il {time.strftime('%d/%m/%Y alle %H:%M')}. Voci generate l'11 novembre dalle 9 con gemini-3.1-flash-tts-preview.", "",
       "Se un testo non va, si corregge qui e si rifà la voce: ogni lettura rifatta costa circa 2 centesimi e consuma una delle 100 richieste del giorno.", ""]
for k in sorted(episodes.EP, key=int):
    e = episodes.EP[k]
    b = e["book"]
    txt = " ".join(c.replace("|", " ") for c in e["chunks"])
    out += [f"## {k}. {e['place']} · {b['title']}", "",
            f"- Libro: {b['title']}, {b['author']} ({b['publisher']}, {b['year']}), {b['genre'].lower()}",
            f"- Gancio: «{e['hook']}» · {e['sub']} · {e['small']}",
            f"- Voce: {e.get('voice_name') or 'Umbriel o Vindemiatrix'} · stato: {'nella pagina dei reel' if k in DONE else 'in montaggio'} · {len(txt.split())} parole"]
    if k in NOTE:
        out.append(f"- Nota: {NOTE[k]}")
    out += ["", f"> {txt}", ""]
open("/home/claude/scritto-qui/docs/scritto-qui-copioni.md", "w").write("\n".join(out))
print("ok", len(episodes.EP))
