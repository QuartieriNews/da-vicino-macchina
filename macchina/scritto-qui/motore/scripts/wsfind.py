"""Search Italian Wikisource for Roman place names in 20th-century authors (API only, project signature).
  python3 -I wsfind.py   -> ricerca/ws/hits.tsv"""
import json, sys, urllib.parse
sys.path.insert(0, "/home/claude/scritto-qui/scripts")
import wm
PLACES = ["Monte Sacro", "Montesacro", "Nomentana", "Salaria", "Ostia", "Monteverde", "Ponte Milvio", "Prati di Castello",
          "Pietralata", "Tiburtina", "Casilina", "Centocelle", "Aurelia", "Trionfale", "Monte Mario", "Cassia", "Flaminia",
          "Portuense", "Magliana", "Gianicolo", "Pamphili", "Garbatella", "San Paolo fuori", "Tor di Quinto", "Villa Borghese",
          "Acqua Acetosa", "Ponte Molle", "Tre Fontane", "Quadraro", "Tuscolana", "Prenestina", "Valle dell'Inferno", "Primavalle"]
AUTH = ["Pirandello", "Tozzi", "D'Annunzio", "Deledda", "Trilussa", "Panzini", "Serao", "Aleramo", "Gozzano", "Moretti"]
out = open("/home/claude/scritto-qui/ricerca/ws/hits.tsv", "w")
for pl in PLACES:
    p = {"action": "query", "list": "search", "srsearch": f'"{pl}"', "srnamespace": 0, "srlimit": 50, "format": "json"}
    d = wm.get("https://it.wikisource.org/w/api.php?" + urllib.parse.urlencode(p))
    for h in d.get("query", {}).get("search", []):
        t = h["title"]
        snip = h.get("snippet", "").replace("\n", " ")
        out.write(f"{pl}\t{t}\t{snip}\n")
    out.flush()
    print(pl, d.get("query", {}).get("searchinfo", {}).get("totalhits"), flush=True)
