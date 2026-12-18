# Macchina «da vicino» · codice, parte 7 (29 novembre 2026)

Si aggiunge a `claude/macchina-da-vicino-codice-6.md` (27 novembre). Nessuna credenziale è scritta qui: la chiave Gemini sta solo in `~/.config/davicino/gemini.key`.

## Che cosa c'è di nuovo

1. **Piano per data di apertura.** `dati/account.yaml` ha `attivo_dal: AAAA-MM-GG` per ogni account (Ostia, Prati, Monteverde, Garbatella, Centocelle 2026-11-30; Montesacro 12-02, Primavalle 12-03, Marconi 12-04, Pietralata 12-05, Cinecittà 12-06, Torre Angela 12-07, Aurelio 12-08, Trieste-Salario 12-09, Cassia 12-10, Torrino 12-11). In `coda/lancio.json` ogni account ha `online_dal`; i giorni prima sono `chiusa: true` (con `liberato`: l'id del contenuto tolto). La scheda «Piano» di `coda/index.html` salta i giorni chiusi nei conti e nel disegno e mostra «online dal».
2. **Chi era?**: `innesto/rifatti29.py` è una copia di `rifatti27.py` (codice 6) con Primavalle e Torre Angela in `CARTELLA` e `NOME`, `acc = {"torreangela": "torre-angela"}.get(acc, acc)` e le etichette del 29. `innesto/caroselli29.py` è una copia di `caroselli27.py` per `chi-era-torre-angela-3-carosello`. In `davicino/scripts/voice.py` la tabella `SAY` di `fix27/fix27.py` cambia solo ciò che si legge (per esempio «1317» detto «milletrecentodiciassette»), non il testo a schermo.
3. **Caroselli:** `caroselli/racconto.py` cerca il titolo anche nei cataloghi delle altre rubriche quando non è in quello di Chi era?. Nuove righe in `caroselli/dati/dipinto.yaml` (porta-furba, ponte-dell-industria), `quizzone.yaml` (montesacro-3), `una-e-falsa.yaml` (primavalle-2).
4. **Quiz corretti nella sola apertura** (regola dei nomi): `quizfix/apertura.py` (Una è falsa) e `quizfix/quizzone_apertura.py` (Il Quizzone), poi `innesto/quiz29.py` (misure, revisori, coda, registro, piano). Metodo: primo stacco di scena trovato da ffmpeg (soglia 0,08: con 0,18 lo stacco di Una è falsa a 5,9 s non si vede); Demucs (`python3 -m demucs --two-stems=vocals -n htdemucs`, torch CPU) separa la base dalla voce nei primi secondi; la frase nuova (Gemini, stessa voce e regia del motore dei quiz, una richiesta) va sulla base, allo stesso volume della voce vecchia; dallo stacco in poi audio e video sono gli originali (dissolvenza audio di 30-40 ms). Una è falsa: la scena d'apertura (tavolo nel colore dell'account, tre dorsi distribuiti a 0,08/0,23/0,38 s, due righe in Instrument Serif) è ridisegnata con Playwright e Chrome, fotogramma per fotogramma, per la stessa durata. Il Quizzone: il video resta, sopra il nome compare «QUARTIERE» (Bebas 74 px) dall'ingresso del nome fino allo stacco.
5. **Installazione di Demucs senza CUDA** (il disco è piccolo): `pip install --break-system-packages torch torchaudio --index-url https://download.pytorch.org/whl/cpu`, poi `pip install --break-system-packages --no-deps demucs` e le dipendenze piccole (`dora-search`, `julius`, `lameenc`, `openunmix`, `einops`, `treetable`). `faster-whisper` non apre i file con la versione di `av` installata: passargli l'audio come array (ffmpeg → float32 a 16 kHz).

Esiti del 29: Una è falsa Marconi 2 (6,5/6,5), Torrino 2 (7/7,5), Trieste-Salario 1 (7/8) e 3 (7,5/8), Il Quizzone Prati 2 (7/6,5): tutti in coda. Voci nel magazzino, commit `2b23889`.

## `caroselli/racconto.py`, il pezzo nuovo

```python
    per_titolo, per_file = catalogo("chi-era")
    # 29 novembre: le foto di Commons usate nei reel ma catalogate da un'altra rubrica (per esempio i VIP) si trovano lo stesso.
    for _r in ("vip", "scritto-qui", "dipinto-qui", "quiz", "il-weekend"):
        _t, _f = catalogo(_r)
        for k, x in _t.items():
            per_titolo.setdefault(k, x)

    def file_di(sp):
```

## `davicino/scripts/voice.py`, il pezzo nuovo

```python
    # Pronuncia (29 novembre): parole che la voce legge male si scrivono per esteso solo per la voce;
    # copione e sottotitoli restano come sono. Le sostituzioni stanno in fix27/fix27.py (SAY).
    try:
        import importlib.util as _u
        _s = _u.spec_from_file_location("fix27", f"{ROOT}/fix27/fix27.py"); _f = _u.module_from_spec(_s); _s.loader.exec_module(_f)
        for a, b in getattr(_f, "SAY", {}).get(slug, []):
            assert a in text, (slug, a)
            text = text.replace(a, b)
    except FileNotFoundError:
```

## `davicino/fix27/fix27.py`, righe del 29

```python
NARR["primavalle_4"] = [("E tu, che cosa ci faresti, in una villa sulla collina?", "E tu, qual è il tuo angolo preferito della Pineta Sacchetti?")]
CLOSE["primavalle_4"] = ["Qual è il tuo angolo preferito", "della Pineta Sacchetti?"]
NARR["torreangela_3"] = [("Un certo Pietro Monaca: un uomo, non una suora.", "Un certo Pietro Monaca: un uomo, e non una suora.")]  # la voce del 29/11 lo leggeva «Un uomo? No, una suora»
SAY = {"torreangela_3": [("nel 1317.", "nel milletrecentodiciassette.")]}
```

## `coda/index.html`, cambi della scheda Piano

```diff
344a345
>       if (g.chiusa) continue;
351c352
<       el("div", { class: "small", text: "Le prime due settimane, dal 30 novembre al 13 dicembre: 14 post per account. " +
---
>       el("div", { class: "small", text: "Dal 30 novembre al 13 dicembre, un post al giorno da quando ogni pagina è online (Ostia, Prati, Monteverde, Garbatella e Centocelle dal 30/11, le altre una al giorno dal 2/12). " +
354c355,356
<       const ok = L[a].giorni.filter((g) => statoSlot(g.slot).pronto).length;
---
>       const aperti = L[a].giorni.filter((g) => !g.chiusa);
>       const ok = aperti.filter((g) => statoSlot(g.slot).pronto).length;
358,359c360,361
<       box.append(el("summary", { style: "list-style:none;padding:0" }, el("h2", null, el("span", { text: L[a].nome + " da vicino" }), el("span", { class: "small", text: ok + "/" + L[a].giorni.length + " pronti" }))));
<       for (const g of L[a].giorni) {
---
>       box.append(el("summary", { style: "list-style:none;padding:0" }, el("h2", null, el("span", { text: L[a].nome + " da vicino" }), el("span", { class: "small", text: ok + "/" + aperti.length + " pronti" + (L[a].online_dal ? " · online dal " + L[a].online_dal : "") }))));
>       for (const g of aperti) {
```

## `quizfix/apertura.py`

```python
"""Correzione dell'apertura dei reel quiz già montati (regola dei nomi del 21 novembre: «quartiere X» nella prima frase
della voce e nella prima scritta), senza rimontare il reel intero.

Una è falsa: si rifà solo la scena d'apertura (tavolo, tre dorsi, due righe di testo) con il motore dei quiz;
Il Quizzone: si tiene il video dell'apertura e si aggiunge la scritta «Quartiere» sopra il nome.
In tutti e due i casi la voce nuova della prima frase (una richiesta Gemini) va sopra la base dell'apertura originale
senza la voce vecchia (separazione con Demucs, gratuita); dal primo stacco di scena in poi il reel resta quello di prima.

  python3 apertura.py <id> <file originale> <uscita.mp4>   (le correzioni sono nel dizionario LAVORI)
"""
import base64, json, os, re, subprocess, sys, time, urllib.request, urllib.error
import numpy as np

W = "/home/claude/quizfix"
KEY = open(os.path.expanduser("~/.config/davicino/gemini.key")).read().strip()
MODEL = "gemini-3.1-flash-tts-preview"
SR = 48000
PROMPTS = {
    "quizzone": ("# AUDIO PROFILE: The host of a vintage Italian TV quiz show, live in the studio.\n"
                 "## THE SCENE: A black-and-white TV studio in Rome, 1960s style. The audience is excited and the host loves this game.\n"
                 "## DIRECTOR'S NOTES\n"
                 "Style: warm, charismatic, playful game-show host with a smile in the voice. Natural and human, never shouty, never cartoonish, not a commercial. "
                 "Build a little suspense on questions, celebrate the right answer with real joy. Read the transcript exactly as written: do not add, drop or change any word.\n"
                 "Accent: native Italian from Rome, light and natural.\n"
                 "Pace: lively, with clear diction.\n"
                 "## TRANSCRIPT\n"),
    "falsa": ("# AUDIO PROFILE: A sly, witty Roman woman challenging her friends to spot the lie.\n"
              "## THE SCENE: An evening chat at a café table in Rome. She has just dealt three cards on the table and she is enjoying the game.\n"
              "## DIRECTOR'S NOTES\n"
              "Style: playful, teasing and conspiratorial, warm, completely natural and conversational, like a real person talking, not an announcer, not a commercial. "
              "Deliver each statement with the same confidence, so the lie does not stand out. On the reveal, enjoy it. Read the transcript exactly as written: do not add, drop or change any word.\n"
              "Accent: native Italian from Rome, light and natural.\n"
              "Pace: relaxed but lively.\n"
              "## TRANSCRIPT\n"),
}
COL = {"Prati": "#8E3B46", "Trieste-Salario": "#2F5D8A", "Montesacro": "#4F6B3A", "Pietralata": "#A1462F", "Centocelle": "#6A4C8C",
       "Torre Angela": "#A85A22", "Cinecittà": "#23434F", "Garbatella": "#B04E37", "Torrino": "#3E7A6C", "Ostia": "#1F6E9C",
       "Marconi": "#7E5A2E", "Monteverde": "#2F6B45", "Aurelio": "#7F6219", "Primavalle": "#9C3F5E", "Cassia": "#4B4F7A"}

# id -> correzione. falsa: h1/h2 sono le due righe dell'apertura; voce: la frase letta.
LAVORI = {
    "quiz-una-e-falsa-marconi-2": dict(tipo="falsa", q="Marconi", h1="Tre cose sul quartiere Marconi:", h2="Due sono vere, una è una bugia.",
                                       voce="Tre cose sul quartiere Marconi: due sono vere, una è una bugia."),
    "quiz-una-e-falsa-torrino-2": dict(tipo="falsa", q="Torrino", h1="Tre cose sul quartiere Torrino.", h2="Una me la sono inventata.",
                                       voce="Tre cose sul quartiere Torrino. Una me la sono inventata."),
    "quiz-una-e-falsa-trieste-salario-1": dict(tipo="falsa", q="Trieste-Salario", h1="Tre cose sui quartieri Trieste e Salario.",
                                               h2="Una è falsa.",
                                               voce="Tre cose sui quartieri Trieste e Salario. Una è falsa."),
    "quiz-una-e-falsa-trieste-salario-3": dict(tipo="falsa", q="Trieste-Salario", h1="Tre cose sui quartieri Trieste e Salario.",
                                               h2="Una è falsa.",
                                               voce="Tre cose sui quartieri Trieste e Salario. Una è falsa."),
}


def sh(*a, **k):
    return subprocess.run(list(a), capture_output=True, text=True, **k)


def dur(p):
    return float(sh("ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p).stdout)


def load(path, t0=None, t1=None, ch=2):
    a = ["ffmpeg", "-v", "error"]
    if t0 is not None:
        a += ["-ss", str(t0)]
    if t1 is not None:
        a += ["-to", str(t1)]
    a += ["-i", path, "-ac", str(ch), "-ar", str(SR), "-f", "f32le", "-"]
    raw = subprocess.run(a, capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, ch).copy()


def save(path, x):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", str(x.shape[1]), "-i", "-", "-c:a", "pcm_s16le", path],
                   input=x.astype(np.float32).tobytes(), check=True)


def primo_stacco(video, dopo=2.0):
    """Tempo (al fotogramma) del primo cambio di scena dopo `dopo` secondi."""
    err = sh("ffmpeg", "-hide_banner", "-nostats", "-i", video, "-t", "20", "-vf", "select='gt(scene,0.08)',showinfo", "-f", "null", "-").stderr
    ts = [float(x) for x in re.findall(r"pts_time:([\d.]+)", err)]
    ts = [t for t in ts if t > dopo]
    return ts[0]


def tts(testo, voce, prompt, out):
    body = {"contents": [{"parts": [{"text": prompt + testo}]}],
            "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voce}}}}}
    for a in range(4):
        req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent",
                                     data=json.dumps(body).encode(), headers={"x-goog-api-key": KEY, "Content-Type": "application/json"})
        try:
            r = json.load(urllib.request.urlopen(req, timeout=180))
            cand = (r.get("candidates") or [{}])[0]
            if "content" in cand:
                break
            print("  nessun audio:", cand.get("finishReason"), flush=True)
        except urllib.error.HTTPError as e:
            print("  HTTP", e.code, e.read()[:200].decode(errors="replace").replace(KEY, "***"), flush=True)
            if e.code in (400, 401, 402, 403):
                raise SystemExit(2)
        time.sleep(10 * (a + 1))
    else:
        raise SystemExit("TTS non riuscito")
    part = cand["content"]["parts"][0]["inlineData"]
    rate = int(re.search(r"rate=(\d+)", part["mimeType"]).group(1)) if "rate=" in part["mimeType"] else 24000
    pcm = out + ".pcm"
    open(pcm, "wb").write(base64.b64decode(part["data"]))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", str(rate), "-ac", "1", "-i", pcm, "-ar", str(SR), out], check=True)
    os.remove(pcm)
    u = r.get("usageMetadata", {})
    open(f"{W}/registro-voci.jsonl", "a").write(json.dumps({"t": time.strftime("%Y-%m-%d %H:%M:%S"), "testo": testo, "voce": voce, "usage": u}) + "\n")
    return u


def tratti_voce(x, soglia_db=-38, minimo=0.12):
    """Inizio e fine del parlato in una traccia di sola voce (energia a finestre di 20 ms)."""
    m = x.mean(1) if x.ndim == 2 else x
    n = int(0.02 * SR)
    e = np.array([np.sqrt((m[i:i + n] ** 2).mean() + 1e-12) for i in range(0, len(m) - n, n)])
    db = 20 * np.log10(e + 1e-9)
    on = np.where(db > soglia_db)[0]
    return on[0] * 0.02, (on[-1] + 1) * 0.02


def pausa_lunga(x):
    """Centro della pausa più lunga dentro la frase (per far comparire la seconda riga)."""
    m = x.mean(1) if x.ndim == 2 else x
    n = int(0.02 * SR)
    db = np.array([20 * np.log10(np.sqrt((m[i:i + n] ** 2).mean() + 1e-12)) for i in range(0, len(m) - n, n)])
    s, e = tratti_voce(x)
    a, b = int(s / 0.02) + 5, int(e / 0.02) - 5
    best, cur, start = (0, 0), 0, None
    for i in range(a, b):
        if db[i] < -40:
            start = i if start is None else start
            cur = i - start + 1
            if cur > best[0]:
                best = (cur, start)
        else:
            start, cur = None, 0
    return (best[1] + best[0]) * 0.02  # fine della pausa: lì parte la seconda frase


FALSA_HTML = """<!DOCTYPE html><html lang="it"><head><meta charset="utf-8"><style>
@font-face{font-family:"Instrument Serif";src:url("fonts/InstrumentSerif-Regular.ttf")}
@font-face{font-family:"Instrument Serif";font-style:italic;src:url("fonts/InstrumentSerif-Italic.ttf")}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1920px;overflow:hidden;background:#000}
.screen{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:Inter,sans-serif;color:#FBF6EC;--c:$c;--cl:$cl;--cd:$cd;--cdd:$cdd}
.scene{position:absolute;inset:0;overflow:hidden}
.ctr{position:absolute;left:0;right:0;text-align:center}
.tag{position:absolute;left:66px;top:250px;z-index:30;display:flex;align-items:center;gap:16px;font:700 28px/1 Inter;letter-spacing:.18em;text-transform:uppercase;color:#FBF6EC;text-shadow:0 2px 10px #0009}
.tag i{width:22px;height:22px;border-radius:5px;background:#F2C14E;box-shadow:0 2px 8px #0006}
.tag span{font-weight:600;letter-spacing:.1em;opacity:.78}
.in-up{animation:inUp .55s cubic-bezier(.2,.8,.2,1) 0s both}
@keyframes inUp{from{opacity:0;transform:translateY(46px)}}
.felt{position:absolute;inset:0;background:radial-gradient(110% 80% at 50% 40%,var(--cl),var(--c) 45%,var(--cdd) 100%)}
.felt::before{content:"";position:absolute;inset:0;opacity:.28;mix-blend-mode:overlay;background-image:url("data:image/svg+xml;utf8,%3Csvg xmlns='http://www.w3.org/2000/svg' width='260' height='260'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='1.2' numOctaves='3' stitchTiles='stitch'/%3E%3CfeColorMatrix values='0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 0 0 0 .8 0'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E")}
.felt::after{content:"";position:absolute;inset:0;background:radial-gradient(120% 90% at 50% 45%,#0000 55%,#000000a0)}
.back{position:absolute;width:280px;height:400px;border-radius:24px;background:#F7F1E8;padding:14px;box-shadow:0 26px 50px #0008}
.back::before{content:"";position:absolute;inset:14px;border-radius:14px;background:repeating-linear-gradient(45deg,var(--c) 0 18px,var(--cd) 18px 36px);box-shadow:inset 0 0 0 4px #F2C14E,inset 0 0 0 9px var(--cd)}
.back::after{content:"?";position:absolute;left:50%;top:50%;width:130px;height:130px;margin:-65px;border-radius:50%;background:#F7F1E8;color:var(--c);font:italic 400 120px/138px "Instrument Serif";text-align:center;box-shadow:0 0 0 6px #F2C14E}
.deal{animation:deal .55s cubic-bezier(.2,.9,.3,1) 0s both}
@keyframes deal{from{opacity:0;transform:translate(0,-900px) rotate(40deg)}to{transform:translate(0,0) rotate(var(--r))}}
.o-box{position:absolute;left:60px;right:60px;top:900px;text-align:center}
.o-h{font:400 104px/1.05 "Instrument Serif";text-shadow:0 4px 24px #0008}
.o-s{margin-top:24px;font:italic 400 90px/1.05 "Instrument Serif";color:#F2C14E;text-shadow:0 4px 24px #0008}
</style></head><body>
<div class="screen" id="screen"><div class="felt"></div>
<section class="scene">
 <i class="back deal" style="left:110px;top:400px;--r:-9deg;animation-delay:.08s"></i>
 <i class="back deal" style="left:400px;top:380px;--r:0deg;animation-delay:.23s"></i>
 <i class="back deal" style="left:690px;top:400px;--r:9deg;animation-delay:.38s"></i>
 <div class="o-box"><p class="o-h in-up" id="t1" data-fith="230">$h1</p><p class="o-s in-up" id="t2" data-fith="200">$h2</p></div>
</section>
<div class="tag"><i></i>Una è falsa<span>· $q da vicino</span></div></div>
<script>
document.getElementById("t1").style.animationDelay = "$t1s"; document.getElementById("t2").style.animationDelay = "$t2s";
window.prep = function () {
  [].slice.call(document.querySelectorAll('[data-fith]')).forEach(function (el) {
    var h = parseFloat(el.dataset.fith), fs = parseFloat(getComputedStyle(el).fontSize), n = 0;
    while (n++ < 80 && el.offsetHeight > h) { fs -= 2; el.style.fontSize = fs + 'px'; }
  });
  return true;
};
window.render = function (t) {
  document.getAnimations().forEach(function (a) { a.pause(); a.currentTime = Math.max(0, t * 1000); });
  return true;
};
</script></body></html>"""


def mixc(a, b, t):
    hx = lambda c: [int(c.lstrip("#")[i:i + 2], 16) for i in (0, 2, 4)]
    a, b = hx(a), hx(b)
    return "#" + "".join(f"{round(x + (y - x) * t):02x}" for x, y in zip(a, b))


def render_falsa(L, t1, t2, T, out):
    from string import Template
    from playwright.sync_api import sync_playwright
    c = COL[L["q"]]
    html = Template(FALSA_HTML).substitute(c=c, cl=mixc(c, "#ffffff", 0.16), cd=mixc(c, "#000000", 0.18), cdd=mixc(c, "#000000", 0.55),
                                           h1=L["h1"], h2=L["h2"], q=L["q"], t1s=f"{t1:.3f}s", t2s=f"{t2:.3f}s")
    page = f"{W}/apertura.html"
    open(page, "w").write(html)
    n = int(round(T * 30))
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--disable-gpu", "--hide-scrollbars", "--font-render-hinting=none"])
        pg = b.new_page(viewport={"width": 1080, "height": 1920}, device_scale_factor=1)
        pg.goto(f"file://{page}")
        pg.evaluate("document.fonts.ready.then(()=>true)")
        pg.evaluate("window.prep()")
        pg.wait_for_timeout(300)
        ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "image2pipe", "-framerate", "30", "-c:v", "mjpeg", "-i", "-",
                               "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", "-r", "30", out], stdin=subprocess.PIPE)
        for i in range(n):
            pg.evaluate(f"render({i / 30})")
            ff.stdin.write(pg.screenshot(type="jpeg", quality=95))
        ff.stdin.close(); ff.wait()
        b.close()
    return n


def lavora(rid, orig, out):
    L = LAVORI[rid]
    d = f"{W}/{rid}"; os.makedirs(d, exist_ok=True)
    T = primo_stacco(orig)
    k = int(round(T * 30)); T = k / 30
    print(rid, "primo stacco a", T, "s (fotogramma", k, ")", flush=True)
    # 1. base dell'apertura senza voce
    save(f"{d}/apertura.wav", load(orig, 0, T + 1.5))
    sh("python3", "-m", "demucs", "--two-stems=vocals", "-n", "htdemucs", "-o", f"{d}/sep", f"{d}/apertura.wav")
    base = load(f"{d}/sep/htdemucs/apertura/no_vocals.wav")
    vecchia = load(f"{d}/sep/htdemucs/apertura/vocals.wav")
    v0, v1 = tratti_voce(vecchia[: int(T * SR)])
    print(f"  voce vecchia da {v0:.2f} a {v1:.2f} s", flush=True)
    # 2. voce nuova
    raw = f"{d}/voce-nuova-grezza.wav"
    if not os.path.exists(raw):
        u = tts(L["voce"], "Vindemiatrix" if L["tipo"] == "falsa" else "Umbriel", PROMPTS[L["tipo"]], raw)
        print("  voce nuova:", u.get("candidatesTokenCount"), "token", flush=True)
    tempo = 1.08 if L["tipo"] == "falsa" else 1.07
    proc = f"{d}/voce-nuova.wav"
    af = ("silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.02,areverse,"
          "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.06,areverse,"
          f"silenceremove=stop_periods=-1:stop_duration=0.3:stop_threshold=-38dB:stop_silence=0.24,atempo={tempo}")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-af", af, "-ar", str(SR), proc], check=True)
    dn = dur(proc)
    fine_max = T - 0.30                 # la voce finisce prima dello stacco
    inizio = min(v0, 0.65)
    spazio = fine_max - inizio
    if dn > spazio:
        f = dn / spazio
        if f > 1.12:
            inizio = max(0.05, fine_max - dn / 1.12); spazio = fine_max - inizio; f = dn / spazio
            if f > 1.16:
                raise SystemExit(f"voce nuova troppo lunga per l'apertura ({dn:.2f} s in {spazio:.2f} s)")
        if f > 1.0:
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", proc, "-af", f"atempo={f:.4f}", "-ar", str(SR), proc + ".tmp.wav"], check=True)
            os.replace(proc + ".tmp.wav", proc); dn = dur(proc)
            print(f"  voce accelerata ancora di {f:.3f}", flush=True)
    nuova = load(proc)
    # volume: come la voce vecchia
    def rms(x):
        m = x.mean(1); return np.sqrt((m[np.abs(m) > 0.01] ** 2).mean())
    g = rms(vecchia[int(v0 * SR): int(v1 * SR)]) / (rms(nuova) + 1e-9)
    nuova = nuova * g
    t2 = inizio + pausa_lunga(nuova)
    print(f"  voce nuova {dn:.2f} s da {inizio:.2f}; seconda riga a {t2:.2f} s; guadagno {20*np.log10(g):+.1f} dB", flush=True)
    # 3. audio: base senza voce + voce nuova fino allo stacco, poi l'originale
    full = load(orig)
    N = int(T * SR)
    ap = base[:N].copy()
    s = int(inizio * SR); n = min(len(nuova), N - s)
    ap[s:s + n] += nuova[:n]
    fx = int(0.03 * SR)
    out_a = full.copy()
    out_a[:N - fx] = ap[:N - fx]
    w = np.linspace(1, 0, fx)[:, None]
    out_a[N - fx:N] = ap[N - fx:N] * w + full[N - fx:N] * (1 - w)
    save(f"{d}/audio.wav", out_a)
    # 4. video: apertura nuova + resto originale
    if L["tipo"] == "falsa":
        render_falsa(L, inizio, t2 - 0.05, T, f"{d}/apertura.mp4")
        sh("ffmpeg", "-v", "error", "-y", "-i", orig, "-ss", f"{T:.4f}", "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", "-r", "30", f"{d}/resto.mp4")
        open(f"{d}/lista.txt", "w").write(f"file '{d}/apertura.mp4'\nfile '{d}/resto.mp4'\n")
        sh("ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{d}/lista.txt", "-c", "copy", f"{d}/video.mp4")
    else:
        raise SystemExit("Quizzone: vedi apertura_quizzone")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{d}/video.mp4", "-i", f"{d}/audio.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", out], check=True)
    print("  ok", out, round(dur(out), 2), "s (originale", round(dur(orig), 2), "s)", flush=True)


if __name__ == "__main__":
    lavora(sys.argv[1], sys.argv[2], sys.argv[3])
```

## `quizfix/quizzone_apertura.py`

```python
"""Il Quizzone già montato: «quartiere X» in apertura senza rimontare il reel.
Il video resta quello di prima; sopra il nome del quartiere compare la scritta «QUARTIERE» (stesso carattere Bebas,
entra con il nome e resta fino allo stacco della scena d'apertura). La prima frase della voce («X, anno.») è rifatta
con la stessa voce (Umbriel) e va sulla base senza voce (Demucs); dalla frase dopo in poi l'audio è l'originale.

  python3 quizzone_apertura.py <id> <file originale> <uscita.mp4>
"""
import os, subprocess, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from apertura import W, SR, PROMPTS, sh, dur, load, save, tts, tratti_voce

# parola: la scritta da aggiungere; sopra_y: dove finisce (in basso) la scritta nuova, in pixel;
# entra/fino: quando compare e lo stacco della scena; frase_fine: fine della vecchia frase da sostituire;
# riprende: da qui in poi audio originale (silenzio tra le due frasi).
LAVORI = {
    "quiz-quizzone-prati-2": dict(parola="QUARTIERE", sopra_y=412, entra=0.50, fino=6.30, riprende=3.36,
                                  voce="Quartiere Prati, millenovecentosessantuno."),
}

HTML = """<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@font-face{font-family:Bebas;src:url("fonts/BebasNeue-Regular.ttf")}
html,body{margin:0;width:1080px;height:1920px;background:transparent}
p{position:absolute;left:0;right:0;margin:0;text-align:center;font:400 74px/1 Bebas;letter-spacing:.32em;padding-left:.32em;
  color:#FBF6EC;text-shadow:0 3px 18px #0009}
</style></head><body><p id="t" style="top:$TOPpx">$PAROLA</p></body></html>"""


def scritta(L, out):
    from playwright.sync_api import sync_playwright
    page = f"{W}/scritta.html"
    # Bebas: le maiuscole occupano circa 0,70 dell'altezza del carattere, con 0,14 sopra
    top = L["sopra_y"] - int(74 * 0.86)
    open(page, "w").write(HTML.replace("$TOP", str(top)).replace("$PAROLA", L["parola"]))
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--disable-gpu", "--hide-scrollbars"])
        pg = b.new_page(viewport={"width": 1080, "height": 1920})
        pg.goto(f"file://{page}")
        pg.evaluate("document.fonts.ready.then(()=>true)")
        pg.wait_for_timeout(300)
        pg.screenshot(path=out, omit_background=True)
        b.close()


def lavora(rid, orig, out):
    L = LAVORI[rid]
    d = f"{W}/{rid}"; os.makedirs(d, exist_ok=True)
    R = L["riprende"]
    save(f"{d}/apertura.wav", load(orig, 0, R + 1.5))
    sh("python3", "-m", "demucs", "--two-stems=vocals", "-n", "htdemucs", "-o", f"{d}/sep", f"{d}/apertura.wav")
    base = load(f"{d}/sep/htdemucs/apertura/no_vocals.wav")
    vecchia = load(f"{d}/sep/htdemucs/apertura/vocals.wav")
    v0, v1 = tratti_voce(vecchia[: int(R * SR)])
    print(f"{rid}: vecchia prima frase da {v0:.2f} a {v1:.2f} s", flush=True)
    raw = f"{d}/voce-nuova-grezza.wav"
    if not os.path.exists(raw):
        u = tts(L["voce"], "Umbriel", PROMPTS["quizzone"], raw)
        print("  voce nuova:", u.get("candidatesTokenCount"), "token", flush=True)
    proc = f"{d}/voce-nuova.wav"
    af = ("silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.02,areverse,"
          "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.06,areverse,atempo=1.07")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-af", af, "-ar", str(SR), proc], check=True)
    dn = dur(proc)
    inizio = min(v0, 0.10)
    spazio = R - 0.12 - inizio
    if dn > spazio:
        f = dn / spazio
        if f > 1.12:
            raise SystemExit(f"voce nuova troppo lunga ({dn:.2f} s in {spazio:.2f} s)")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", proc, "-af", f"atempo={f:.4f}", "-ar", str(SR), proc + ".tmp.wav"], check=True)
        os.replace(proc + ".tmp.wav", proc); dn = dur(proc)
        print(f"  voce accelerata ancora di {f:.3f}", flush=True)
    nuova = load(proc)
    def rms(x):
        m = x.mean(1); return np.sqrt((m[np.abs(m) > 0.01] ** 2).mean())
    g = rms(vecchia[int(v0 * SR): int(v1 * SR)]) / (rms(nuova) + 1e-9)
    nuova = nuova * g
    print(f"  voce nuova {dn:.2f} s da {inizio:.2f} (fine {inizio + dn:.2f}); guadagno {20 * np.log10(g):+.1f} dB", flush=True)
    full = load(orig)
    N = int(R * SR)
    ap = base[:N].copy()
    s = int(inizio * SR); n = min(len(nuova), N - s)
    ap[s:s + n] += nuova[:n]
    fx = int(0.04 * SR)
    out_a = full.copy()
    out_a[:N - fx] = ap[:N - fx]
    w = np.linspace(1, 0, fx)[:, None]
    out_a[N - fx:N] = ap[N - fx:N] * w + full[N - fx:N] * (1 - w)
    save(f"{d}/audio.wav", out_a)
    png = f"{d}/scritta.png"
    scritta(L, png)
    e, fino = L["entra"], L["fino"]
    fc = (f"[1:v]format=rgba,fade=in:st={e}:d=0.3:alpha=1[s];"
          f"[0:v][s]overlay=x=0:y='if(lt(t,{e + 0.35}),18*({e + 0.35}-t)/0.35,0)':enable='between(t,{e},{fino - 0.001})'[v]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", orig, "-loop", "1", "-framerate", "30", "-t", str(fino + 0.2), "-i", png,
                    "-i", f"{d}/audio.wav", "-filter_complex", fc, "-map", "[v]", "-map", "2:a",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", "-r", "30",
                    "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], check=True)
    print("  ok", out, round(dur(out), 2), "s (originale", round(dur(orig), 2), "s)", flush=True)


if __name__ == "__main__":
    lavora(sys.argv[1], sys.argv[2], sys.argv[3])
```

## `innesto/quiz29.py`

```python
"""29 novembre 2026: i reel quiz fermi per la regola dei nomi, corretti solo nell'apertura (quizfix/apertura.py e
quizfix/quizzone_apertura.py): misure, due revisori, poi in coda «da confermare» al posto della versione ferma.
  GEMINI_API_KEY=... TETTO_EUR=... python3 innesto/quiz29.py <id>:<file corretto> ..."""
import json, os, shutil, sys, time
sys.path.insert(0, "/home/claude/macchina/codice"); sys.path.insert(0, "/home/claude/macchina/innesto")
os.chdir("/home/claude/macchina")
import yaml, revisori, regole
import misura as MIS
import prepara_coda as PC
from registro import Registro
from rivedi_tutti import titoli

ACC = yaml.safe_load(open("dati/account.yaml"))
NOTA = "29 novembre: rifatta solo l'apertura, con «quartiere» nella prima frase della voce e nella prima scritta"


def uno(rid, src, R):
    r0 = R.righe[rid]
    d = f"innesto/rifatti/{rid}"; os.makedirs(d, exist_ok=True)
    dst = os.path.abspath(f"{d}/{rid}.mp4"); shutil.copy(src, dst)
    if r0.get("didascalia"):
        open(f"{d}/didascalia.txt", "w").write(r0["didascalia"])
    r = {"id": rid, "rubrica": r0["rubrica"], "account": r0["account"], "file": dst}
    for f in (f"innesto/misure/{rid}.json", f"innesto/revisioni/{rid}.json"):
        if os.path.exists(f) and not os.path.exists(f + ".prima29"):
            shutil.copy(f, f + ".prima29")
    m = MIS.misura(r); m["id"] = rid
    json.dump(m, open(f"innesto/misure/{rid}.json", "w"), ensure_ascii=False, indent=1)
    rub = revisori.carica_rubrica(r["rubrica"])
    acc = ACC[r["account"]]
    tit, sub, bugia = titoli(r)
    voce = " ".join(s["t"] for s in m["voce"]["segmenti"]).strip()
    rc = revisori.rivedi_contenuto(rub, acc["nome"], tit, sub, voce or "(reel senza voce)", "", None, acc.get("zone"),
                                   bugia=bugia, trascrizione=True)
    rr = revisori.rivedi_reel(rub, acc["nome"], dst, m, apertura=acc["apertura"] if acc.get("con_quartiere") else None)
    blocchi = [m["regola_nomi"]["perche"]] if m["regola_nomi"]["ok"] is False else []
    blocchi += regole.blocchi_dai_fatti(rc)
    esito, motivi = regole.esito(rc["voto"], rr["voto"], 0, blocchi)
    out = {"id": rid, "rubrica": r["rubrica"], "account": r["account"], "file": dst, "titolo": tit, "contenuto": rc, "reel": rr,
           "blocchi": blocchi, "esito": esito, "motivi": motivi, "avvisi_codice": m["avvisi"], "quando": time.strftime("%Y-%m-%d %H:%M"),
           "rifatto": NOTA}
    json.dump(out, open(f"innesto/revisioni/{rid}.json", "w"), ensure_ascii=False, indent=1)
    return out, m


if __name__ == "__main__":
    R = Registro()
    lista = json.load(open("coda/coda.json"))
    L = json.load(open("coda/lancio.json"))
    for arg in sys.argv[1:]:
        rid, src = arg.split(":", 1)
        o, m = uno(rid, src, R)
        print(f"{rid}: contenuto {o['contenuto']['voto']} reel {o['reel']['voto']} → {o['esito']}"
              f"{' | blocchi: ' + '; '.join(o['blocchi']) if o['blocchi'] else ''} | nomi: {m['regola_nomi']}", flush=True)
        for k in ("contenuto", "reel"):
            for x in o[k].get("modifiche", [])[:2]:
                print(f"   {k}: {x.get('cosa', x)}"[:220], flush=True)
        if R.righe[rid]["stato"] == "da modificare":
            R.cambia(rid, "in produzione", "apertura rifatta il 29 novembre")
            R.cambia(rid, "da valutare", "montaggio nuovo pronto")
        if o["esito"] == "coda":
            durata, corr = PC.anteprima(o["file"], m, f"coda/v/{rid}.mp4", f"coda/p/{rid}.jpg")
            it = PC.scheda(o, m, durata, corr)
            vecchio = next((x for x in lista if x["id"] == rid), None)
            it["versione"] = max((vecchio or {}).get("versione", 1), R.righe[rid].get("versione") or 1) + 1
            it["origine"] = "rifatto il 29 novembre: " + NOTA.split(": ", 1)[1]
            it["motivi_contenuto"] = [NOTA[0].upper() + NOTA[1:] + "; il resto del reel è quello di prima."] + it["motivi_contenuto"]
            lista = [x for x in lista if x["id"] != rid] + [it]
            R.cambia(rid, "materiali", "revisori: in coda"); R.cambia(rid, "da confermare", "in coda")
            for a, v in L.items():
                for g in v["giorni"]:
                    s = g.get("slot") or {}
                    if s.get("id") == rid:
                        s.update(livello="da confermare", stato_reel="da confermare", nota="apertura rifatta il 29 novembre")
                        it["lancio"] = f"Esce {g['giorno']}"
                        it["lancio_ord"] = int("2026" + "".join(f"{int(x):02d}" for x in reversed(g["giorno"].split()[1].split("/"))))
        else:
            R.cambia(rid, "da modificare", "revisori dopo l'apertura rifatta il 29 novembre: " + "; ".join(o["motivi"])[:200])
        R.salva()
        json.dump(lista, open("coda/coda.json", "w"), ensure_ascii=False, indent=1)
        json.dump(L, open("coda/lancio.json", "w"), ensure_ascii=False, indent=1)
    print("in coda:", len(lista))
```

## `innesto/caroselli29.py`

```python
"""Caroselli di Chi era? rifatti il 29 novembre dopo le note di Riccardo nella coda: nuova striscia, scheda
(versione + 1, didascalia, nota in testa ai motivi), registro da modificare → da confermare.
Uso: python3 innesto/caroselli27.py"""
import json, os, sys
os.chdir("/home/claude/macchina")
sys.path.insert(0, "codice"); sys.path.insert(0, "innesto")
import registro as reg
from racconti_in_coda import striscia

NOTE = {
    "chi-era-torre-angela-3-carosello": "Rifatto il 29 novembre dopo la tua nota («pagina 7 e 8 sono spoglie senza immagini»): ora la 7 ha la mappa di via di Torrenova e la 8 la foto di Tor Bella Monaca nel 1988, come nel reel.",
}
C = json.load(open("coda/coda.json")); R = reg.Registro()
for cid, nota in NOTE.items():
    d = "caroselli/out/racconti/" + cid[: -len("-carosello")]
    n = striscia(d, cid)
    it = next(x for x in C if x["id"] == cid)
    it["versione"] = it.get("versione", 1) + 1
    it["didascalia"] = open(f"{d}/didascalia.txt").read()
    it["schede"] = n; it["sottotitolo"] = f"Carosello · {n} schede"
    it["motivi_contenuto"] = [nota] + [m for m in it.get("motivi_contenuto", []) if not m.startswith("Rifatto il 2")]
    if R.righe[cid]["stato"] == "da modificare":
        R.cambia(cid, "da valutare", "rifatto il 29 novembre dopo la nota di Riccardo")
        R.cambia(cid, "materiali", "carosello rifatto in codice"); R.cambia(cid, "da confermare", "in coda, versione nuova")
    print(cid, n, "schede, versione", it["versione"], R.righe[cid]["stato"])
R.salva()
json.dump(C, open("coda/coda.json", "w"), ensure_ascii=False, indent=1)
```

