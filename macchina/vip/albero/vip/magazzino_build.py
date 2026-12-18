"""Prepara i materiali dei «VIP del quartiere» per il magazzino comune QuartieriNews/da-vicino-materiali.

  python3 magazzino_build.py            ricrea /home/claude/vip/magazzino/{musica,effetti,immagini,voci} + cataloghi
I nomi sono stabili tra un'esecuzione e l'altra (registro in magazzino/nomi.json), così i ricaricamenti non
creano doppioni. Esclusi: reel finiti, file temporanei, chiavi; immagini senza autore o licenza noti; foto di persone.
"""
import csv
import datetime
import glob
import json
import os
import re
import shutil
import subprocess
import sys
import unicodedata

ROOT = "/home/claude/vip"
V2 = f"{ROOT}/v2"
OUT = f"{ROOT}/magazzino"
NAMES = f"{OUT}/nomi.json"
LIC = re.compile(r"^(public domain|pd.*|cc0.*|cc[- ]by(-sa)?[- ]?\d(\.\d)?.*|cc[- ]by(-sa)?$|attribution.*|"
                 r"pubblico dominio.*|pd-italia.*)$", re.I)

INSTR = [("harpsichord", "clavicembalo"), ("bandoneon", "bandoneon"), ("accordion", "fisarmonica"), ("mandolin", "mandolino"),
         ("rubab", "rubab"), ("taiko", "taiko"), ("vibraphone", "vibrafono"), ("celesta", "celesta"), ("marimba", "marimba"),
         ("harp", "arpa"), ("cello", "violoncello"), ("trumpet", "tromba"), ("clarinet", "clarinetto"), ("flute", "flauto"),
         ("hammond", "organo"), ("farfisa", "organo"), ("organ", "organo"), ("rhodes", "piano-elettrico"),
         ("electric piano", "piano-elettrico"), ("piano", "pianoforte"), ("guitar", "chitarra"), ("brass", "ottoni"),
         ("strings", "archi"), ("synth", "synth"), ("drum", "batteria"), ("percussion", "percussioni"), ("bass", "basso")]
GENRE = [("bossa", "bossa-nova"), ("tango", "tango"), ("blues", "blues"), ("funk", "funk"), ("jazz", "jazz"), ("swing", "swing"),
         ("hip-hop", "hip-hop"), ("pop", "pop"), ("folk", "folk"), ("noir", "noir"), ("baroque", "barocco")]
MOOD = [("melanchol", "malinconico"), ("nostalg", "nostalgico"), ("playful", "giocoso"), ("cheeky", "scherzoso"),
        ("gritty", "grintoso"), ("tense", "teso"), ("suspense", "suspense"), ("mysterious", "misterioso"),
        ("hopeful", "speranzoso"), ("uplifting", "incoraggiante"), ("triumphant", "trionfale"), ("energetic", "energico"),
        ("driving", "incalzante"), ("calm", "calmo"), ("gentle", "delicato"), ("delicate", "delicato"), ("elegant", "elegante"),
        ("solemn", "solenne"), ("dignified", "solenne"), ("sober", "sobrio"), ("neutral", "neutro"), ("intimate", "intimo"),
        ("contemplative", "contemplativo"), ("adventurous", "avventuroso"), ("emotional", "emozionante"), ("cinematic", "cinematografico"),
        ("joyful", "gioioso"), ("cool", "cool"), ("groovy", "groove"), ("swinging", "swing"), ("heroic", "eroico"),
        ("curious", "curioso"), ("poetic", "poetico"), ("warm", "caldo"), ("modern", "moderno"), ("retro", "retro")]


def slugify(s, maxw=6):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    parts = [p for p in s.split("-") if p][:maxw]
    return "-".join(parts) or "senza-nome"


def dur(f):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True)
    try:
        return round(float(r.stdout.strip()), 1)
    except ValueError:
        return ""


def mdate(f):
    return datetime.date.fromtimestamp(os.path.getmtime(f)).isoformat()


def first(words, prompt):
    p = prompt.lower()
    hits = [(p.find(k), v) for k, v in words if k in p]
    hits.sort()
    out = []
    for _, v in hits:
        if v not in out:
            out.append(v)
    return out


names = json.load(open(NAMES)) if os.path.exists(NAMES) else {}
taken = set(names.values())


def name_for(key, base, ext):
    if key in names:
        return names[key]
    i = 1
    while f"{base}-{i:02d}{ext}" in taken:
        i += 1
    n = f"{base}-{i:02d}{ext}"
    names[key] = n
    taken.add(n)
    return n


Q = {q["slug"]: q for q in json.load(open(f"{ROOT}/prod/queue.json"))}
AREA = {s: q["area"] for s, q in Q.items()}
VIPNAMES = [re.sub(r"\(.*?\)|«.*?»", "", q["nome"]).strip() for q in Q.values()]
SURN = {}
for s, q in Q.items():
    nm = re.sub(r"\(.*?\)|«.*?»", "", q["nome"]).strip()
    SURN[s.split("-", 2)[2]] = nm.split()[-1] if nm.split() else ""

PEOPLE_LABELS = ("L'abito Gucci indossato", "Ursula Hirschmann", "Franco126", "La Lazio 1970", "La Lazio 1940", "Valentino Mazzola",
                 "Astor Piazzolla", "I presentatori del Festival", "Enzo Tortora", "Pier Paolo Pasolini", "Roma in azione",
                 "Tinto Brass", "Andrea Camilleri", "Wilbur Wright", "Bernardo Bertolucci", "Giorgio de Chirico", "Palmiro Togliatti",
                 "Sergio Bonelli", "Totò e Peppino", "Il primo governo De Gasperi", "L'Arsenal festeggia", "Paolo e Vittorio Taviani",
                 "Ermanno Olmi", "Vittorio Foa", "Franca Valeri")
KEEP = {"altiero-spinelli:6", "ennio-flaiano:2", "ennio-flaiano:4", "venanzo-crocetti:4", "venanzo-crocetti:5",
        "massimo-d-alema:3", "alessandro-bedini:2"}
for d in ("musica", "effetti", "immagini", "voci"):
    shutil.rmtree(f"{OUT}/{d}", ignore_errors=True)
    os.makedirs(f"{OUT}/{d}", exist_ok=True)
excluded = []

# ------------------------------------------------------------------ musica (Lyria, reel v2)
mats = {}
for f in glob.glob(f"{V2}/material/*.json"):
    try:
        mats[os.path.basename(f)[:-5]] = json.load(open(f))
    except Exception:  # noqa: BLE001
        pass
users = {}
prompts = {}
for slug, m in mats.items():
    mf = m.get("music_file")
    if mf:
        base = os.path.basename(mf).replace("_long.mp3", ".mp3")
        users.setdefault(base, set()).add(slug)
        if not m.get("music_reuse"):
            prompts[base] = m.get("music_prompt") or ""
rows = []
for f in sorted(glob.glob(f"{V2}/music/*.mp3")):
    b = os.path.basename(f)
    if b.endswith("_long.mp3"):
        continue
    owner = b.rsplit("_", 1)[0]
    pr = prompts.get(b) or (mats.get(owner, {}).get("music_prompt") or "")
    if not pr:
        try:
            pr = json.load(open(f"{V2}/specs/{owner}.json"))["music"]["prompt"]
        except Exception:  # noqa: BLE001
            pr = ""
    ins, gen, mood = first(INSTR, pr), first(GENRE, pr), first(MOOD, pr)
    label = "-".join((gen[:1] or ins[:1]) + mood[:1]) or "strumentale"
    n = name_for(f"musica:{b}", f"vip-{label}", ".mp3")
    shutil.copy2(f, f"{OUT}/musica/{n}")
    used_by = sorted(users.get(b, []))
    descr = ", ".join(ins[:3] + gen[:1]) + ("; " + ", ".join(mood[:3]) if mood else "")
    descr = f"{descr}. Prompt: {pr}" + (f" Usato nei reel: {', '.join(u[4:] for u in used_by)}." if used_by else "")
    rows.append([n, descr, dur(f), "Google Lyria 3 Pro (lyria-3-pro-preview, API Gemini)", mdate(f)])
with open(f"{OUT}/musica/catalogo-vip.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["file", "descrizione", "durata_secondi", "strumento", "data"])
    w.writerows(rows)
n_mus = len(rows)

# ------------------------------------------------------------------ effetti (sintetizzati dal codice dei reel)
sys.path.insert(0, V2)
rows = []
try:
    import numpy as np  # noqa: F401
    import storia  # noqa: E402
    KINDS = re.findall(r'kind == "([a-z]+)"', open(f"{V2}/storia.py").read())
    KINDS = list(dict.fromkeys(KINDS))
    kinds = KINDS
    descr = {"whoosh": "fruscio d'aria breve, per l'entrata di una scritta o di un'immagine",
             "tick": "ticchettio breve e secco, per i contatori di numeri", "pop": "piccolo pop morbido, per comparse",
             "type": "tasto di macchina da scrivere", "shutter": "scatto di otturatore fotografico", "ding": "campanello limpido",
             "thud": "colpo sordo e grave", "swish": "fruscio rapido", "chime": "rintocco leggero"}
    for k in kinds:
        for v in (1, 2):
            try:
                a = storia.sfx(k, np.random.default_rng(v * 7 + len(k)))
            except Exception:  # noqa: BLE001
                break
            import numpy as np
            a = np.asarray(a, dtype=float)
            if a.ndim > 1:
                a = a.mean(axis=1)
            a = a / (np.abs(a).max() or 1) * 0.9
            sr = getattr(storia, "SR", 48000)
            wav = f"/tmp/sfx_{k}_{v}.wav"
            import wave
            with wave.open(wav, "wb") as wf:
                wf.setnchannels(1)
                wf.setsampwidth(2)
                wf.setframerate(sr)
                wf.writeframes((a * 32767).astype("<i2").tobytes())
            n = name_for(f"effetti:{k}:{v}", f"vip-{k}", ".mp3")
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", wav, "-ar", "48000", "-c:a", "libmp3lame", "-b:a", "192k",
                            f"{OUT}/effetti/{n}"], check=True)
            rows.append([n, descr.get(k, k), dur(f"{OUT}/effetti/{n}"), "sintetizzato dal codice dei reel (storia.py), gratuito",
                         datetime.date.today().isoformat()])
except Exception as e:  # noqa: BLE001
    excluded.append(("effetti", "sintesi non riuscita", str(e)[:120]))
with open(f"{OUT}/effetti/catalogo-vip.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["file", "descrizione", "durata_secondi", "strumento", "data"])
    w.writerows(rows)
n_sfx = len(rows)

# ------------------------------------------------------------------ voci
rows = []
for slug, m in sorted(mats.items()):
    vf = m.get("voice_file")
    if not vf or not os.path.exists(vf):
        continue
    n = name_for(f"voci:{slug}", slug if slug.startswith("vip-") else f"vip-{slug}", ".mp3")
    n = n if n.endswith(".mp3") else n + ".mp3"
    shutil.copy2(vf, f"{OUT}/voci/{n}")
    vc = m.get("voice_check", {}) or {}
    q = Q.get(slug, {})
    puntata = f"{q.get('nome', slug)} ({AREA.get(slug, '')})"
    rows.append([n, "I VIP del quartiere", puntata, vc.get("voice", "Umbriel"), vc.get("model", "gemini-3.8-flash-tts"), mdate(vf)])
for vf in sorted(glob.glob(f"{ROOT}/reels/work/vip-*.mp3")):
    b = os.path.basename(vf)
    if b.endswith("_music.mp3"):
        continue
    slug = b[:-4]
    n = name_for(f"voci-v1:{slug}", f"vip-prima-versione-{slug[4:]}", ".mp3")
    shutil.copy2(vf, f"{OUT}/voci/{n}")
    q = Q.get(slug, {})
    puntata = f"{q.get('nome', slug[4:])} ({AREA.get(slug, '')}), prima versione"
    rows.append([n, "I VIP del quartiere", puntata, "Umbriel", "gemini-3.1-flash-tts-preview", mdate(vf)])
with open(f"{OUT}/voci/catalogo-vip.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["file", "rubrica", "puntata", "voce", "modello", "data"])
    w.writerows(rows)
n_voc = len(rows)

# ------------------------------------------------------------------ immagini usate nei reel v2
used = {}
for f in glob.glob(f"{V2}/specs/*.json"):
    s = json.load(open(f))
    slug = os.path.basename(f)[:-5]
    for b in s.get("beats", []):
        if b.get("pic"):
            used.setdefault(b["pic"], set()).add(slug)
pools = {}
rows = []
for ref, slugs in sorted(used.items()):
    pool, k = ref.rsplit(":", 1)
    if pool not in pools:
        try:
            d = json.load(open(f"{V2}/pics/{pool}.json"))
            pools[pool] = {it["id"]: it for it in (d if isinstance(d, list) else d.get("items", []))}
        except Exception:  # noqa: BLE001
            pools[pool] = {}
    it = pools[pool].get(int(k))
    if not it or not it.get("file") or not os.path.exists(it["file"]) or it.get("title") == "[rimossa]":
        excluded.append(("immagini", ref, "file non trovato"))
        continue
    lic = (it.get("license") or "").strip()
    artist = (it.get("artist") or "").strip()
    page = it.get("page") or ""
    label = str(it.get("ok") or "").split(" · ")[0].strip() or (it.get("title") or "")[5:].rsplit(".", 1)[0]
    text = f"{label} {it.get('title', '')}"
    person = False
    for nm in VIPNAMES:
        if len(nm.split()) >= 2 and nm.lower() in text.lower():
            person = True
    sur = SURN.get(pool, "")
    if sur and len(sur) >= 4 and re.search(rf"\b{re.escape(sur)}\b", text, re.I):
        person = True
    if ref in KEEP:
        person = False
    if any(label.startswith(x) for x in PEOPLE_LABELS):
        person = True
    if person:
        excluded.append(("immagini", ref, f"foto di persona: {label[:80]}"))
        continue
    if not lic or not LIC.match(lic) or not artist or artist.lower() in ("none", "unknown", "sconosciuto"):
        if not (lic and re.match(r"(public domain|pd|cc0)", lic, re.I)):
            excluded.append(("immagini", ref, f"autore o licenza non noti: «{label[:60]}», licenza «{lic}», autore «{artist[:40]}», {page}"))
            continue
    ext = os.path.splitext(it["file"])[1].lower() or ".jpg"
    ext = ".jpg" if ext in (".jpg", ".jpeg") else ext
    n = name_for(f"immagini:{ref}", f"vip-{slugify(label)}", ext)
    shutil.copy2(it["file"], f"{OUT}/immagini/{n}")
    quart = ", ".join(sorted({AREA.get(s, "") for s in slugs if AREA.get(s)}))
    rows.append([n, quart, label, page, artist or "autore sconosciuto (pubblico dominio)", lic])
with open(f"{OUT}/immagini/catalogo-vip.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["file", "quartiere", "soggetto", "fonte", "autore", "licenza"])
    w.writerows(rows)
n_img = len(rows)

json.dump(names, open(NAMES, "w"), ensure_ascii=False, indent=1)
with open(f"{OUT}/esclusi.txt", "w", encoding="utf-8") as fh:
    for e in excluded:
        fh.write(" | ".join(e) + "\n")
big = [f for f in glob.glob(f"{OUT}/*/*") if os.path.getsize(f) > 50 * 1024 * 1024]
print(f"musica {n_mus} · effetti {n_sfx} · voci {n_voc} · immagini {n_img} · esclusi {len(excluded)} · oltre 50 MB {len(big)}")
