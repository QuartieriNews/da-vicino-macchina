"""Produzione dei reel v2 «I VIP del quartiere».

  python3 v2.py <slug> [--steps build,voice,music,render,deliver] [--preview 1.0 5.2 ...]

La scheda è specs/<slug>.json: testo, regia della voce, prompt della musica, scene (beats), didascalia e fonti.
  build    controlla le parole-guida, risolve foto e crediti, scrive material/<slug>.json
  voice    voce Gemini con regia + tempi parola per parola (Whisper), fino a 3 tentativi
  music    musica originale (Lyria) dal prompt della scheda
  render   video (storia.py) già alla dimensione di consegna
  deliver  copia leggera, copertina, didascalia nel catalogo v2
"""
import base64
import difflib
import json
import os
import re
import subprocess
import sys
import time
import unicodedata
import urllib.parse
import urllib.request

V2 = "/home/claude/vip/v2"
PROD = "/home/claude/vip/prod"
WORK = f"{V2}/work"
DELIV = f"{V2}/deliver"
for d in (WORK, DELIV, f"{V2}/material", f"{V2}/music", f"{V2}/logs"):
    os.makedirs(d, exist_ok=True)
def _key():
    """Chiave Gemini: variabile GEMINI_API_KEY, oppure il file indicato da GEMINI_KEY_FILE (predefinito ~/.config/davicino/gemini.key,
    permessi 600). Mai scritta nel codice, nei documenti o nei repository."""
    k = os.environ.get("GEMINI_API_KEY")
    if not k:
        k = open(os.environ.get("GEMINI_KEY_FILE", os.path.expanduser("~/.config/davicino/gemini.key"))).read().strip()
    return k



Q = {q["slug"]: q for q in json.load(open(f"{PROD}/queue.json"))}
CAT_THEME = {"Spettacolo": "spettacolo", "Sport": "sport", "Politica e istituzioni": "storia", "Scienza e medicina": "scienza",
             "Cultura e arte": "arte", "Impresa e management": "impresa", "Altro": "storia"}
TAGS = {"Prati": "#Prati #RionePrati #IVipDelQuartiere #Roma #MunicipioI",
        "Trieste-Salario": "#TriesteSalario #QuartiereTrieste #IVipDelQuartiere #Roma #MunicipioII",
        "Montesacro": "#Montesacro #IVipDelQuartiere #Roma #MunicipioIII",
        "Pietralata": "#Pietralata #Tiburtino #IVipDelQuartiere #Roma #MunicipioIV",
        "Centocelle": "#Centocelle #IVipDelQuartiere #Roma #MunicipioV",
        "Torre Angela": "#TorreAngela #IVipDelQuartiere #Roma #MunicipioVI",
        "Cinecittà": "#Cinecittà #Tuscolano #IVipDelQuartiere #Roma #MunicipioVII",
        "Garbatella": "#Garbatella #IVipDelQuartiere #Roma #MunicipioVIII",
        "Torrino": "#Torrino #Eur #IVipDelQuartiere #Roma #MunicipioIX",
        "Ostia": "#Ostia #LidoDiOstia #IVipDelQuartiere #Roma #MunicipioX",
        "Marconi": "#Marconi #Portuense #IVipDelQuartiere #Roma #MunicipioXI",
        "Monteverde": "#Monteverde #IVipDelQuartiere #Roma #MunicipioXII",
        "Aurelio": "#Aurelio #IVipDelQuartiere #Roma #MunicipioXIII",
        "Primavalle": "#Primavalle #IVipDelQuartiere #Roma #MunicipioXIV",
        "Cassia": "#Cassia #IVipDelQuartiere #Roma #MunicipioXV"}
SOURCES_LINE = "Fonti in didascalia · Foto Wikimedia Commons · Mappa © OpenStreetMap"
AI = "Voce sintetica, musica e montaggio realizzati con l'IA da fonti aperte."


def clean(w):
    return w.strip(".,:;!?«»\"'()").lower()


def api(model, body, timeout=300):
    req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
                                 data=json.dumps(body).encode(), headers={"x-goog-api-key": _key(), "Content-Type": "application/json"})
    for a in range(5):
        try:
            return json.load(urllib.request.urlopen(req, timeout=timeout))
        except urllib.error.HTTPError as e:
            full = e.read().decode()
            msg = full[:300]
            print(f"  HTTP {e.code} {msg}", flush=True)
            if e.code in (400, 403, 404) or (e.code == 429 and ("PerDay" in full or "per_day" in full)):
                raise
        except Exception as e:  # noqa: BLE001
            print("  retry", repr(e)[:160], flush=True)
        time.sleep(8 * (a + 1))
    raise RuntimeError("API failed")


# ------------------------------------------------------------------ pictures
def lic_text(lic):
    lic = lic.strip()
    if re.match(r"(?i)public domain|pd\b|pd-|pubblico dominio", lic):
        return "pubblico dominio"
    return lic.replace("CC0 1.0", "CC0")


def who(p):
    a = re.split(r"(?i)\s*the original uploader|\s*caricat[ao] da|\s*uploaded by", (p.get("artist") or "").strip())[0].strip(" .,;")
    if re.match(r"(?i)public domain|pd\b|pd-|pubblico dominio", p.get("license", "")) and (re.search(r"\d", a) or " " not in a.strip()) \
            and not a.isupper():
        return ""          # an uploader's nickname, not the author of an old public-domain photo
    if not a or a.startswith("No machine-readable") or re.match(r"(?i)(unknown|anonymous|ignoto|autore su|sconosciuto|the original uploader)", a):
        return ""
    if re.search(r"(?i)screenshot|fotogramma", a):
        return ""
    return re.sub(r"(?i)\s*\((?:director|regista)\)", "", a)


def pic(key):
    """'peppino:27' -> v2/pics/peppino.json id 27; 'Trieste-Salario:17' -> prod/photos/Trieste-Salario.json id 17."""
    pool, i = key.rsplit(":", 1)
    f = f"{V2}/pics/{pool}.json" if os.path.exists(f"{V2}/pics/{pool}.json") else f"{PROD}/photos/{pool}.json"
    p = next(x for x in json.load(open(f)) if x["id"] == int(i))
    assert p.get("ok"), f"foto {key} non approvata"
    return p


def credit(p):
    a = who(p)
    return f"{p['ok']} · " + (f"foto {a}, " if a else "foto ") + lic_text(p["license"])


def src_name(u):
    p = urllib.parse.urlparse(u)
    if "wikipedia.org" in p.netloc:
        qs = urllib.parse.parse_qs(p.query)
        t = qs["title"][0] if "title" in qs else p.path.split("/wiki/", 1)[-1]
        return f"Wikipedia, voce «{urllib.parse.unquote(t).replace('_', ' ')}»"
    if "treccani.it" in p.netloc:
        return "Enciclopedia Treccani"
    return p.netloc.replace("www.", "")


# ------------------------------------------------------------------ build
def cues_of(spec):
    out = [spec["namecard"]["cue"]]
    if spec.get("curious"):
        out.append(spec["curious"]["cue"])
    for i, b in enumerate(spec["beats"]):
        if i > 0:
            out.append(b["cue"])
        for ln in b.get("lines", []):
            if ln.get("cue"):
                out.append(ln["cue"])
        for it in b.get("items", []) + b.get("pics", [])[1:]:
            if it.get("cue"):
                out.append(it["cue"])
        for s in b.get("stops", [])[1:]:
            out.append(s["cue"])
    return out


def check_cues(spec):
    toks = [clean(w) for w in spec["voice"].split()]
    bad = []
    last = -1
    for c in cues_of(spec):
        w, n = (c if isinstance(c, list) else [c, 1])
        idx = [i for i, t in enumerate(toks) if t == clean(w)]
        if len(idx) < n:
            bad.append(c)
    def pos(c):
        w, n = (c if isinstance(c, list) else [c, 1])
        idx = [k for k, t in enumerate(toks) if t == clean(w)]
        return idx[n - 1] if len(idx) >= n else None
    # beats must follow the order of the voice, and the cues inside a beat must fall within it
    starts = [0] + [pos(b["cue"]) for b in spec["beats"][1:]]
    for i, b in enumerate(spec["beats"]):
        if i > 0 and starts[i] is not None and starts[i] <= last:
            bad.append(f"ordine: {b['cue']}")
        last = starts[i] if starts[i] is not None else last
        end = starts[i + 1] if i + 1 < len(starts) and starts[i + 1] is not None else len(toks)
        inner = [ln.get("cue") for ln in b.get("lines", []) if ln.get("cue")] + [ln["strike_cue"] for ln in b.get("lines", []) if ln.get("strike_cue")]
        inner += [it["cue"] for it in b.get("items", []) if it.get("cue")] + [it["cue"] for it in b.get("pics", [])[1:] if it.get("cue")]
        inner += [s_["cue"] for s_ in b.get("stops", [])[1:]]
        for c in inner:
            k = pos(c)
            if k is not None and not ((starts[i] or 0) <= k < end):
                bad.append(f"fuori dalla scena {i}: {c}")
    return bad


def build(slug):
    spec = json.load(open(f"{V2}/specs/{slug}.json"))
    bad = check_cues(spec)
    assert not bad, f"parole-guida non trovate o fuori ordine: {bad}"
    e = Q[slug]
    mf = f"{V2}/material/{slug}.json"
    old = json.load(open(mf)) if os.path.exists(mf) else {}
    pics, used = {}, []
    for b in spec["beats"]:
        keys = [b["pic"]] if b.get("pic") else []
        keys += [b["portrait"]] if b.get("portrait") else []
        keys += [it["pic"] for it in b.get("pics", [])]
        for k in keys:
            p = pic(k)
            pics[k] = dict(file=p["file"], credit=credit(p))
            used.append(k)
    clips = {}
    for b in spec["beats"]:
        if b.get("clip"):
            meta = json.load(open(f"{V2}/yt/{b['clip']}.json"))
            clips[b["clip"]] = dict(credit=meta.get("credit") or f"Video: {meta['channel']} / YouTube", title=meta["title"], channel=meta["channel"])
    m = dict(slug=slug, area=e["area"], theme=spec.get("theme") or CAT_THEME[e["categoria"]], beats=spec["beats"], pics=pics, clips=clips,
             namecard=dict(title=spec["name"], sub=spec["sub"], cue=spec["namecard"]["cue"]), curious=spec.get("curious"),
             sources_line=SOURCES_LINE, voice=spec["voice"], music_db=spec.get("music_db", -14.0), used=used,
             hook=spec.get("hook"), question=spec.get("question"))
    if old.get("voice") == spec["voice"] and old.get("voice_dir") == spec.get("direction"):
        for k in ("voice_file", "words_file", "voice_check", "voice_dir"):
            if k in old:
                m[k] = old[k]
    if old.get("music_prompt") == spec["music"]["prompt"] and old.get("music_reuse") == spec["music"].get("reuse"):
        for k in ("music_file", "music_prompt", "music_reuse"):
            if k in old:
                m[k] = old[k]
    json.dump(m, open(mf, "w"), ensure_ascii=False, indent=1)
    return m


# ------------------------------------------------------------------ voice
NOTES = ("Read the transcript exactly as written: do not add, drop or change any word. Numbers and years are read in Italian as written. "
         "Accent: native Italian from Rome, light and natural, never exaggerated.")
NUMW = re.compile(r"^(?:un|uno|una|due|tre|quattro|cinque|sei|sette|otto|nove|dieci|undici|dodici|tredici|quattordici|quindici|"
                  r"sedici|diciassette|diciotto|diciannove|venti|vent|trenta|trent|quaranta|quarant|cinquanta|cinquant|sessanta|"
                  r"sessant|settanta|settant|ottanta|ottant|novanta|novant|cento|mille|mila|e)+$")


def norm(t):
    t = unicodedata.normalize("NFD", t.lower())
    t = re.sub(r"[^\w ]", " ", "".join(c for c in t if unicodedata.category(c) != "Mn"))
    return " ".join(w for w in t.split() if not re.search(r"\d", w) and not (NUMW.match(w) and w not in ("e", "un", "una", "uno", "sei", "tre", "due")))


def voice(slug):
    spec = json.load(open(f"{V2}/specs/{slug}.json"))
    mf = f"{V2}/material/{slug}.json"
    m = json.load(open(mf))
    d = spec["direction"]
    prompt = ("# AUDIO PROFILE: A warm, expressive Roman storyteller for a neighbourhood social page.\n"
              f"## THE SCENE: {d['scene']}\n## DIRECTOR'S NOTES\nStyle: {d['style']} {NOTES}\nPace: {d.get('pace', 'lively but clear')}.\n"
              "## TRANSCRIPT\n")
    model = spec.get("tts_model", "gemini-3.1-flash-tts-preview")   # decisione di Riccardo: il 3.8 «perde troppa qualità»
    vname = spec.get("voice_name", "Umbriel")
    best = None
    for attempt in range(3):
        body = {"contents": [{"parts": [{"text": prompt + spec["voice"]}]}],
                "generationConfig": {"responseModalities": ["AUDIO"],
                                     "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": vname}}}}}
        try:
            r = api(model, body)
        except urllib.error.HTTPError:
            model = "gemini-3.1-flash-tts-preview"
            print("  modello di voce non disponibile, uso", model, flush=True)
            r = api(model, body)
        try:
            part = r["candidates"][0]["content"]["parts"][0]["inlineData"]
        except (KeyError, IndexError):
            print(f"  voce {attempt + 1}: risposta senza audio", flush=True)
            if best is not None:
                break
            continue
        raw = base64.b64decode(part["data"])
        rate = (re.search(r"rate=(\d+)", part["mimeType"]) or re.search(r"(24000)", "24000")).group(1)
        open(f"{WORK}/{slug}.pcm", "wb").write(raw)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", rate, "-ac", "1", "-i", f"{WORK}/{slug}.pcm",
                        "-af", "silenceremove=start_periods=1:start_threshold=-50dB", f"{WORK}/{slug}.wav"], check=True)
        open(f"{WORK}/{slug}.txt", "w").write(spec["voice"])
        out = subprocess.run(["/home/claude/davicino/stt-venv/bin/python", "-I", "/home/claude/davicino/align_words.py",
                              f"{WORK}/{slug}.wav", f"{WORK}/{slug}.txt", f"{WORK}/{slug}_words_try.json"],
                             capture_output=True, text=True, timeout=1200).stdout
        heard = out.split("whisper:", 1)[1].split("\n", 1)[0].strip() if "whisper:" in out else ""
        heard = re.sub(r"(?i)sottotitoli.*$", "", heard)
        a, bb = norm(spec["voice"]).split(), norm(heard).split()
        sm = difflib.SequenceMatcher(None, a, bb)
        sim = sm.ratio()
        dele = [w for op, i1, i2, j1, j2 in sm.get_opcodes() if op == "delete" for w in a[i1:i2] if len(w) >= 4]
        ww = [x for x in json.load(open(f"{WORK}/{slug}_words_try.json"))["words"] if x.get("type", "word") == "word"]
        short = {norm(x["text"]) for x in ww if x["end"] - x["start"] < 0.12}
        missing = [w for w in dele if w in short]
        dur = ww[-1]["end"]
        print(f"{slug} voce {attempt + 1}: sim {sim:.2f} mancanti {missing} durata {dur:.1f}s\n  sentito: {heard}", flush=True)
        if best is None or (len(missing), -sim) < (len(best[2]), -best[0]):
            best = (sim, heard, missing, dur)
            subprocess.run(["cp", f"{WORK}/{slug}.wav", f"{WORK}/{slug}_best.wav"])
            subprocess.run(["cp", f"{WORK}/{slug}_words_try.json", f"{WORK}/{slug}_words.json"])
        if sim >= 0.9 and not missing:
            break
    if best is None:
        raise RuntimeError("nessuna voce generata")
    vmax = spec.get("voice_max", 54.0)
    if best[3] > vmax:
        f = round(min(1.12, best[3] / vmax), 3)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{WORK}/{slug}_best.wav", "-af", f"atempo={f}",
                        f"{WORK}/{slug}_best_fast.wav"], check=True)
        subprocess.run(["mv", f"{WORK}/{slug}_best_fast.wav", f"{WORK}/{slug}_best.wav"], check=True)
        wj = json.load(open(f"{WORK}/{slug}_words.json"))
        for x in wj["words"]:
            for k in ("start", "end"):
                if k in x:
                    x[k] = round(x[k] / f, 3)
        json.dump(wj, open(f"{WORK}/{slug}_words.json", "w"), ensure_ascii=False)
        print(f"  voce accelerata x{f}: {best[3]:.1f}s -> {best[3] / f:.1f}s", flush=True)
        best = (best[0], best[1], best[2], best[3] / f)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{WORK}/{slug}_best.wav", "-ar", "48000", "-c:a", "libmp3lame", "-b:a", "192k",
                    f"{WORK}/{slug}_voice.mp3"], check=True)
    m = json.load(open(mf))
    m.update(voice_file=f"{WORK}/{slug}_voice.mp3", words_file=f"{WORK}/{slug}_words.json", voice_dir=spec.get("direction"),
             voice_check=dict(similarity=round(best[0], 3), missing=best[2], heard=best[1], seconds=round(best[3], 1), model=model, voice=vname))
    json.dump(m, open(mf, "w"), ensure_ascii=False, indent=1)


# ------------------------------------------------------------------ music
def music(slug):
    spec = json.load(open(f"{V2}/specs/{slug}.json"))
    mf = f"{V2}/material/{slug}.json"
    m = json.load(open(mf))
    words = json.load(open(m["words_file"]))["words"]
    need = 0.7 + words[-1]["end"] + 1.1 + 3.4 + 1.0
    prompt = spec["music"]["prompt"] + (f" Instrumental only, no vocals, no singing. Around {int(need) + 4} seconds long, with a clear gentle "
                                        "ending. It is a background bed under a spoken narration, so keep it steady and not too busy.")
    tail = (f" Instrumental only, no vocals, no singing. Around {int(need) + 4} seconds long, with a clear gentle "
            "ending. It is a background bed under a spoken narration, so keep it steady and not too busy.")
    L, f = 0.0, None
    reuse = spec["music"].get("reuse")
    if reuse:
        # musica già pagata e riusata (regola spese del progetto): nessuna nuova generazione
        f = reuse if reuse.startswith("/") else f"{V2}/music/{reuse}"
        L = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f],
                                 capture_output=True, text=True).stdout)
        print(f"{slug} musica riusata {os.path.basename(f)}: {L:.1f}s (servono {need:.1f}s)", flush=True)
    elif os.path.exists(f"{V2}/NO_PAID_MUSIC"):
        raise RuntimeError("musica a pagamento sospesa: indicare music.reuse nella scheda")
    for attempt in range(0 if reuse else 5):
        ptxt = prompt if attempt < 2 else ("Warm, steady, uplifting instrumental with piano, soft strings and light percussion." + tail)
        r = api(spec["music"].get("model", "lyria-3-pro-preview"), {"contents": [{"parts": [{"text": ptxt}]}]}, timeout=600)
        cand = (r.get("candidates") or [{}])[0]
        parts = (cand.get("content") or {}).get("parts") or []
        aud = next((p for p in parts if "inlineData" in p), None)
        if aud is None:
            print(f"{slug} musica {attempt + 1}: nessun audio ({cand.get('finishReason')}, {str(r)[:200]})", flush=True)
            continue
        f = f"{V2}/music/{slug}_{attempt + 1}.mp3"
        open(f, "wb").write(base64.b64decode(aud["inlineData"]["data"]))
        L = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f],
                                 capture_output=True, text=True).stdout)
        print(f"{slug} musica {attempt + 1}: {L:.1f}s (servono {need:.1f}s)", flush=True)
        if L >= need:
            break
    if L < need:
        # loop the track with a crossfade to reach the length
        f2 = f[:-4] + "_long.mp3"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f, "-i", f, "-filter_complex", "[0:a][1:a]acrossfade=d=4:c1=tri:c2=tri[a]",
                        "-map", "[a]", "-c:a", "libmp3lame", "-b:a", "192k", f2], check=True)
        f = f2
    m = json.load(open(mf))
    m.update(music_file=f, music_prompt=spec["music"]["prompt"], music_reuse=spec["music"].get("reuse"))
    json.dump(m, open(mf, "w"), ensure_ascii=False, indent=1)


# ------------------------------------------------------------------ render + deliver
def render(slug, preview=None):
    m = json.load(open(f"{V2}/material/{slug}.json"))
    words = json.load(open(m["words_file"]))["words"]
    dur = 0.7 + words[-1]["end"] + 1.1 + 3.4
    vbr = int(min(2.6e6, (14.0e6 * 8 / dur) - 170e3))
    env = dict(os.environ, RK_X264_ARGS=f"-crf 20 -maxrate {vbr} -bufsize {vbr * 2}")
    cmd = ["python3", f"{V2}/storia.py", slug] + ([str(x) for x in preview] if preview else [])
    with open(f"{V2}/logs/{slug}.render.log", "a") as lg:
        r = subprocess.run(cmd, cwd=V2, env=env, stdout=lg, stderr=subprocess.STDOUT)
    assert r.returncode == 0, f"render fallito, vedi logs/{slug}.render.log"


def caption(slug):
    spec = json.load(open(f"{V2}/specs/{slug}.json"))
    m = json.load(open(f"{V2}/material/{slug}.json"))
    e = Q[slug]
    photos = []
    for k in dict.fromkeys(m["used"]):
        p = pic(k)
        a = who(p)
        site = urllib.parse.urlparse(p.get("page") or "").netloc.replace("www.", "")
        where = "Wikimedia Commons" if ("wikimedia.org" in site or not site) else ("Wikipedia" if "wikipedia.org" in site else site)
        photos.append(f"{p['ok']}" + (f" di {a}" if a else "") + f" ({lic_text(p['license'])}, {where})")
    sa = any("sa" in pic(k)["license"].lower().replace("usage", "") for k in m["used"])
    fonti = "; ".join(dict.fromkeys(src_name(u) for u in spec["fonti"]))
    name = spec.get("display_name") or spec["name"].title()
    maps_ = any(b["kind"] == "map" for b in spec["beats"])
    world = any(b["kind"] == "route" for b in spec["beats"])
    lines = [f"I VIP del quartiere · {name}", "", spec["caption"].strip(), "", f"Fonti: {fonti}.",
             ("Foto: " + "; ".join(photos) + ". " if photos else "")
             + ("".join(f"Video: «{c['title']}» ({c['channel']}, YouTube). " for c in m.get("clips", {}).values()))
             + ("Mappa © OpenStreetMap. " if maps_ else "") + ("Mappa del mondo: Natural Earth. " if world else ""),
             AI + ((" Le foto con licenza CC BY-SA sono ridistribuite con la stessa licenza; gli spezzoni video restano dei rispettivi titolari."
                    if m.get("clips") else " Il video contiene foto con licenza CC BY-SA ed è distribuito con la stessa licenza.") if sa else
                   (" Gli spezzoni video restano dei rispettivi titolari." if m.get("clips") else "")),
             "", " ".join([spec.get("area_tags") or TAGS[e["area"]]] + spec.get("tags", []))]
    return "\n".join(lines)


def deliver(slug):
    import shutil
    src = f"{V2}/out/{slug}.mp4"
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src],
                               capture_output=True, text=True).stdout)
    out, tmp = f"{DELIV}/{slug}.mp4", f"{DELIV}/{slug}.part.mp4"
    if os.path.getsize(src) <= 14.8e6:
        shutil.copy(src, tmp)
    else:
        vbr = min(2.4e6, (14.2e6 * 8 / dur) - 140e3)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-maxrate",
                        str(int(vbr)), "-bufsize", str(int(vbr * 2)), "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", tmp],
                       check=True)
    os.replace(tmp, out)
    spec = json.load(open(f"{V2}/specs/{slug}.json"))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(spec.get("poster_t", 3.0)), "-i", src, "-frames:v", "1", "-vf", "scale=540:960",
                    "-q:v", "4", f"{DELIV}/{slug}.jpg"], check=True)
    import fcntl
    lock = open(f"{V2}/.catalog.lock", "w")
    fcntl.flock(lock, fcntl.LOCK_EX)
    f = f"{V2}/catalog.json"
    cat = json.load(open(f)) if os.path.exists(f) else []
    e = Q[slug]
    cat = [c for c in cat if c["slug"] != slug]
    cat.append(dict(slug=slug, area=e["area"], nome=e["nome"], name=spec.get("display_name") or spec["name"].title(), sub=spec["sub"],
                    categoria=e["categoria"], durata=round(dur, 1), mb=round(os.path.getsize(out) / 1e6, 1), caption=caption(slug),
                    fonti=spec["fonti"], video=out, poster=f"{DELIV}/{slug}.jpg", uploaded=False))
    json.dump(cat, open(f + ".tmp", "w"), ensure_ascii=False, indent=1)
    os.replace(f + ".tmp", f)
    fcntl.flock(lock, fcntl.LOCK_UN)
    print(f"OK {slug}  {dur:.1f}s  {os.path.getsize(out) / 1e6:.1f} MB", flush=True)


def main():
    a = sys.argv[1:]
    steps = ["build", "voice", "music", "render", "deliver"]
    preview = None
    if "--steps" in a:
        k = a.index("--steps")
        steps = a[k + 1].split(",")
        a = a[:k] + a[k + 2:]
    if "--preview" in a:
        k = a.index("--preview")
        preview = [float(x) for x in a[k + 1:]]
        a = a[:k]
    for slug in a:
        if "build" in steps:
            m = build(slug)
        else:
            m = json.load(open(f"{V2}/material/{slug}.json"))
        if "voice" in steps and not m.get("voice_file"):
            voice(slug)
        m = json.load(open(f"{V2}/material/{slug}.json"))
        if "music" in steps and not m.get("music_file"):
            music(slug)
        if "render" in steps or preview:
            render(slug, preview)
        if "deliver" in steps and not preview:
            deliver(slug)


if __name__ == "__main__":
    main()
