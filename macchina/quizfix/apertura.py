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
