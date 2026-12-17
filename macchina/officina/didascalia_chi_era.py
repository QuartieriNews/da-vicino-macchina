"""Officina: didascalia di una puntata nuova di Chi era?, nello stile delle puntate uscite.

  python3 didascalia_chi_era.py <slug> "<prima riga>" "<domanda>" "<fonti brevi>" > didascalia.txt
Crediti delle immagini dal materiale (image_credits); hashtag dalla pagina e dal municipio.
"""
import json, sys
ROOT = "/home/claude/davicino"
slug, testa, domanda, fonti = sys.argv[1:5]
m = json.load(open(f"{ROOT}/material/{slug}.json"))
cred = m["image_credits"].replace("Immagini: ", "").replace("; mappa © OpenStreetMap.", "").rstrip(".")
pag = m["account"].replace(" ", "")
print(f"{testa}\n\n{domanda} Scrivilo nei commenti.\n\nFonti: {fonti}\nMappa: © OpenStreetMap contributors, https://www.openstreetmap.org/copyright\n"
      f"Immagini da Wikimedia Commons: {cred}.\n\n#ChiEra #{pag} #Roma #Municipio{m['mun']} #StoriadiRoma")
