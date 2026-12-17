#!/usr/bin/env python3
"""Materiali delle seconde puntate di «Chi era?» nel magazzino comune (repository QuartieriNews/da-vicino-materiali).

  python3 ep2/package_ep2.py [cartella del repository]

Aggiunge a effetti/, voci/ e immagini/ i file nuovi della seconda puntata, con le righe del catalogo-chi-era.csv di ogni cartella.
Le musiche sono riusate (già nel magazzino). Le immagini prese dal magazzino non si ricaricano.
Si ferma se un nome esiste già con un contenuto diverso. Non copia reel finiti, file temporanei o chiavi.
"""
import csv, glob, hashlib, importlib.util, json, os, re, shutil, subprocess, sys, unicodedata

ROOT = "/home/claude/davicino"
DEST = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/da-vicino-materiali"
DATE = "2026-11-10"
EL_SFX = "ElevenLabs Sound Effects (eleven_text_to_sound_v2)"
spec = importlib.util.spec_from_file_location("ep2e", f"{ROOT}/ep2/episodes.py")
EPI = importlib.util.module_from_spec(spec); spec.loader.exec_module(EPI)
sys.path.insert(0, f"{ROOT}/scripts")
import build_materials as bm      # registro delle puntate (prima e seconda)


def slug(s, n=60):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")[:n].rstrip("-")


def md5(path):
    return hashlib.md5(open(path, "rb").read()).hexdigest()


def dur(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path], capture_output=True, text=True).stdout
    return f"{float(out):.1f}"


def put(src, folder, name, convert=None):
    os.makedirs(f"{DEST}/{folder}", exist_ok=True)
    dst, tmp = f"{DEST}/{folder}/{name}", f"{DEST}/{folder}/{name}.tmp"
    if convert:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, *convert, "-f", "mp3", tmp], check=True)
    else:
        shutil.copyfile(src, tmp)
    if os.path.exists(dst) and md5(dst) != md5(tmp):
        os.remove(tmp)
        raise SystemExit(f"STOP: {folder}/{name} esiste già con un contenuto diverso")
    os.replace(tmp, dst)
    assert os.path.getsize(dst) < 50 * 1024 * 1024
    return dst


def add_rows(folder, header, rows):
    path = f"{DEST}/{folder}/catalogo-chi-era.csv"
    old = {}
    with open(path, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            old[r["file"]] = r
    for r in rows:
        old[r["file"]] = r
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=header)
        w.writeheader()
        for k in sorted(old):
            w.writerow({h: old[k].get(h, "") for h in header})
    return len(rows)


report = {"effetti": [], "voci": [], "immagini": [], "fuori": [], "già nel magazzino": []}

# ------------------------------------------------------------------ effetti (4 varianti per suono, tutte nel magazzino)
SFX = [  # (file scaricati in data/sfx/dl2, variante usata, nome, descrizione, puntata)
    ("caravan", 1, "chi-era-carovana-nel-deserto", "Carovana di cammelli che attraversa il deserto, con campanelli", "Prati 2"),
    ("inn", 4, "chi-era-locanda-di-notte", "Una vecchia locanda di notte", "Trieste-Salario 2"),
    ("pasture", 4, "chi-era-pascolo-d-arcadia", "Pascolo tranquillo in campagna, atmosfera pastorale", "Montesacro 2"),
    ("choir", 3, "chi-era-coro-lontano-in-cappella", "Coro maschile lontano in una cappella", "Pietralata 2"),
    ("ruinwind", 1, "chi-era-vento-tra-le-rovine", "Vento che soffia tra le rovine", "Centocelle 2"),
    ("mosaic", 1, "chi-era-tessere-di-mosaico", "Piccole tessere di vetro di un mosaico che tintinnano", "Torre Angela 2"),
    ("arena", 4, "chi-era-arena-di-gladiatori", "Arena romana antica: folla di un combattimento di gladiatori", "Cinecittà 2"),
    ("ship", 1, "chi-era-nave-a-vela-nel-mare-grosso", "Vecchia nave a vela di legno nel mare grosso", "Garbatella 2"),
    ("flood", 4, "chi-era-piena-del-fiume", "Un fiume in piena che scorre impetuoso", "Ostia 2"),
    ("harpsichord", 3, "chi-era-clavicembalo-e-pianoforte", "Una nota di clavicembalo, poi un pianoforte", "Pietralata 2 e Marconi 2"),
    ("cows", 4, "chi-era-mucche-nella-stalla", "Mucche che muggiscono in una stalla di campagna", "Monteverde 2"),
    ("horse", 1, "chi-era-cavallo-al-galoppo", "Un cavallo al galoppo", "Aurelio 2"),
    ("babel", 2, "chi-era-babele-di-lingue", "Mormorio di molte persone che parlano lingue diverse", "Primavalle 2"),
    ("battle", 1, "chi-era-battaglia-nella-nebbia", "Battaglia antica nella nebbia: armi, grida, tumulto", "Cinecittà 2 e Cassia 2"),
]
sfx_rows = []
for src, used, base, desc, ep in SFX:
    for i in range(1, 5):
        name = f"{base}-{i:02d}.mp3"
        p = put(f"{ROOT}/data/sfx/dl2/{src}_{i}.mp3", "effetti", name)
        note = f" (variante {i} di 4" + (f"; usata in Chi era? {ep})" if i == used else ")")
        sfx_rows.append({"file": name, "descrizione": desc + note, "durata_secondi": dur(p), "strumento": EL_SFX, "data": DATE})
report["effetti"] = [r["file"] for r in sfx_rows]

# ------------------------------------------------------------------ voci (Gemini TTS)
PERSON = {"prati_2": "pietro-della-valle", "trieste_2": "winckelmann", "montesacro_2": "jacopo-sannazaro", "pietralata_2": "mozart",
          "centocelle_2": "domenico-panaroli", "torreangela_2": "jacopo-torriti", "cinecitta_2": "spartaco", "garbatella_2": "antonio-pigafetta",
          "torrino_2": "andrea-corsini", "ostia_2": "giuliano-della-rovere", "marconi_2": "bartolomeo-cristofori", "monteverde_2": "edward-jenner",
          "aurelio_2": "maria-malibran", "primavalle_2": "giuseppe-mezzofanti", "cassia_2": "gaio-flaminio"}
voc_rows = []
for s, who in PERSON.items():
    wav = f"{ROOT}/work/{s}/voice.wav"
    if not os.path.exists(wav):
        report["fuori"].append(f"voce {s}: non ancora generata")
        continue
    e = bm.EP[s]
    meta = json.load(open(f"{ROOT}/work/{s}/voice_meta.json"))
    name = f"chi-era-{s[:-2]}-{who}.mp3"
    put(wav, "voci", name, convert=["-ac", "1", "-b:a", "128k"])
    voc_rows.append({"file": name, "rubrica": "Chi era?", "puntata": f"{e['account']} · {e['street']['kind']} {e['street']['name']} (puntata 2)",
                     "voce": meta.get("voice", "Umbriel"), "modello": meta.get("model", "gemini-3.1-flash-tts-preview"), "data": DATE})
report["voci"] = [r["file"] for r in voc_rows]

# ------------------------------------------------------------------ immagini usate nelle seconde puntate
db = json.load(open(f"{ROOT}/data/img/credits.json"))
tracked = subprocess.run(["git", "-C", DEST, "ls-files", "immagini"], capture_output=True, text=True, check=True).stdout.split()
repo_md5 = {md5(f"{DEST}/{f}"): os.path.basename(f) for f in tracked if not f.endswith(".csv")}   # solo i file già nel magazzino (inviati)
EXCLUDE = {  # autore non indicato: il campo di Commons riporta il titolo, il soggetto o «non identificato»
    "File:Pietro della Valle Reißbeschreibung.jpg", "File:Ferdinand Magellanus, PA04551.jpg", "File:Bartolomeo Cristofori.jpg",
    "File:Italy in the nineteenth century and the making of Austria-Hungary and Germany (1898) (14759664596).jpg"}
ANON = ("unknown author", "unknown authorunknown author", "anonymous", "anonymousunknown author", "unknown", "anonimo", "incisore sconosciuto", "")
AUTHOR = {  # autore leggibile quando il campo di Commons contiene altro (titolo, caricatore, istituzione o artista dell'oggetto)
    "File:Copper engraving of Persepolis.jpg": "Philips Angel (disegno del 1652), incisione pubblicata nel 1724",
    "File:Laocoon Pio-Clementino Inv1059-1064-1067.jpg": "Marie-Lan Nguyen (foto); scultura di Agesandro, Atanodoro e Polidoro",
    "File:Giovanni Domenico Porta – Ritratto di papa Clemente XIV (c. 1770).jpg": "Giovanni Domenico Porta",
    "File:Chiesa di Sant'Ivo alla Sapienza, before 1976 - Archivio Accademia delle Scienze Torino, Millon 49 18 228.jpg": "Henry A. Millon (foto), Archivio dell'Accademia delle Scienze di Torino",
    "File:Colosseopiranesi.jpg": "Giovanni Battista Piranesi",
    "File:Basilica di Santa Maria Maggiore abside a Roma.jpg": "Wolfgang Moroder",
    "File:Grand Piano MET DP300906.jpg": "Metropolitan Museum of Art (foto); strumento di Bartolomeo Cristofori",
    "File:Edward Jenner. Pastel by John Raphael Smith. Wellcome L0026138.jpg": "John Raphael Smith (Wellcome Collection)",
    "File:Complutensian Polyglot Bible, open face.jpg": "Arnao Guillén de Brocar (stampatore), Antonio de Nebrija e altri curatori",
    "File:Miserere a 5.e voci - del secondo tuono - Della Capella Pontificia - Di D. Gregorio Allegri Romano - Il Choro risponda Salmegiando vocalmente nella corda di Gesolreut - btv1b108761243 (01 of 12).jpg": "Gregorio Allegri (musica), copia manoscritta del Settecento, Bibliothèque nationale de France",
    "File:Miserere a 5.e voci - del secondo tuono - Della Capella Pontificia - Di D. Gregorio Allegri Romano - Il Choro risponda Salmegiando vocalmente nella corda di Gesolreut - btv1b108761243 (02 of 12).jpg": "Gregorio Allegri (musica), copia manoscritta del Settecento, Bibliothèque nationale de France",
    "File:Avignon, Palais des Papes MET DP137988.jpg": "Édouard Baldus",
    "File:Roma. Biblioteca Vaticana - Anderson. LCCN91783868.jpg": "Studio Anderson, Roma (foto, 1855 circa), Library of Congress",
}


def resolve(title):
    if title in db:
        return title, db[title]
    stem = title.rsplit(".", 1)[0][:60]
    hits = [k for k in db if k.startswith(stem)]
    return (hits[0], db[hits[0]]) if len(hits) == 1 else (title, None)


used = {}
for s, e in EPI.E.items():
    for x in [e["opening"], e["closing"]] + e["scenes"]:
        if x.get("img"):
            title, rec = resolve(x["img"])
            u = used.setdefault(title, {"rec": rec, "q": set(), "chip": None})
            u["q"].add(s)
            u["chip"] = u["chip"] or (x.get("chip") or {}).get("text") or (x.get("namecard") or {}).get("title")
img_rows = []
for title, u in sorted(used.items()):
    rec = u["rec"]
    if rec is None or not os.path.exists(rec["path"]):
        report["fuori"].append(f"{title}: non nell'archivio locale"); continue
    h = md5(rec["path"])
    if rec.get("magazzino") or h in repo_md5:
        report["già nel magazzino"].append(f"{title} -> {rec.get('magazzino') or repo_md5[h]}"); continue
    lic = rec.get("license", "").strip()
    art = AUTHOR.get(title) or rec.get("artist", "").strip()
    if not lic or art.lower() in ANON or title in EXCLUDE:
        report["fuori"].append(f"{title}: autore «{art or '—'}», licenza «{lic or '—'}»"); continue
    first = sorted(u["q"])[0][:-2]
    subj = re.sub(r"\.(jpe?g|png|tiff?|gif)$", "", title[5:], flags=re.I)
    base = f"chi-era-{first}-{slug(subj, 70)}"
    m_page = re.search(r"\((\d+) of \d+\)", subj)          # pagine dello stesso manoscritto: il numero di pagina distingue i nomi
    if m_page:
        base = f"chi-era-{first}-{slug(subj, 60)}-pagina-{int(m_page.group(1)):02d}"
    name = base + os.path.splitext(rec['path'])[1].lower()
    put(rec["path"], "immagini", name)
    img_rows.append({"file": name, "quartiere": ", ".join(sorted(bm.EP[q]["account"] for q in u["q"])),
                     "soggetto": subj + (f" — {u['chip']}" if u.get("chip") else "") + " (Chi era?, puntata 2)",
                     "fonte": rec.get("page") or "https://commons.wikimedia.org/wiki/" + title.replace(" ", "_"), "autore": art, "licenza": lic})
report["immagini"] = [r["file"] for r in img_rows]

add_rows("effetti", ["file", "descrizione", "durata_secondi", "strumento", "data"], sfx_rows)
add_rows("voci", ["file", "rubrica", "puntata", "voce", "modello", "data"], voc_rows)
add_rows("immagini", ["file", "quartiere", "soggetto", "fonte", "autore", "licenza"], img_rows)
json.dump(report, open(f"{ROOT}/out/magazzino_ep2_report.json", "w"), ensure_ascii=False, indent=1)
for k, v in report.items():
    print(f"{k}: {len(v)}")
for x in report["fuori"]:
    print("  fuori:", x)
