"""Dati della pagina delle seconde puntate: out/gallery2.json (solo le puntate già montate, con il video leggero in out/web)."""
import sys, json, os
sys.path.insert(0, "/home/claude/davicino/scripts")
import reel
from build_materials import EP
caps = json.load(open("/home/claude/davicino/out/didascalie.json"))
PERSON = {"prati_2": ("Pietro Della Valle", "viaggiatore, 1586–1652"), "trieste_2": ("Johann Joachim Winckelmann", "archeologo, 1717–1768"),
 "montesacro_2": ("Jacopo Sannazaro", "poeta, 1457–1530"), "pietralata_2": ("Wolfgang Amadeus Mozart", "compositore, 1756–1791"),
 "centocelle_2": ("Domenico Panaroli", "medico e botanico, 1587–1657"), "torreangela_2": ("Jacopo Torriti", "pittore e mosaicista, XIII secolo"),
 "cinecitta_2": ("Spartaco", "gladiatore, morto nel 71 a.C."), "garbatella_2": ("Antonio Pigafetta", "navigatore e scrittore, 1492 circa – 1531 o dopo"),
 "torrino_2": ("Andrea Corsini", "santo, 1301–1374"), "ostia_2": ("Giuliano della Rovere", "papa Giulio II, 1443–1513"),
 "marconi_2": ("Bartolomeo Cristofori", "inventore del pianoforte, 1655–1732"), "monteverde_2": ("Edward Jenner", "medico, 1749–1823"),
 "aurelio_2": ("Maria Malibran", "cantante lirica, 1808–1836"), "primavalle_2": ("Giuseppe Mezzofanti", "cardinale e poliglotta, 1774–1849"),
 "cassia_2": ("Gaio Flaminio", "console romano, morto nel 217 a.C.")}
out = []
for slug, (who, role) in PERSON.items():
    if not os.path.exists(f"/home/claude/davicino/out/web/{slug}.mp4"):
        continue
    e = EP[slug]
    r = reel.Reel(f"/home/claude/davicino/material/{slug}.json")
    out.append({"slug": slug, "account": e["account"], "mun": e["mun"], "color": e["color"], "kind": e["street"]["kind"], "street": e["street"]["name"],
                "person": who, "role": role, "dur": round(r.dur, 1), "caption": caps[slug]["caption"]})
json.dump(out, open("/home/claude/davicino/out/gallery2.json", "w"), ensure_ascii=False, indent=1)
print("gallery2.json", len(out))
