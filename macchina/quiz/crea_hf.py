"""Il Quizzone in HyperFrames: dalla scheda del reel al progetto HyperFrames (index.html + una composizione per scena).

  python3 -I crea_hf.py <scheda-pronta.json> <cartella progetto>

Dalla prova del 2/12 (claude/hyperframes-prova-quizzone.md), portato nella macchina il 18/12: domanda in scena entro 12 s,
terzo basso pieno con lo studio del telequiz (solo decorazione, nessun testo da leggere sotto i 1248 px), coda di 2 s,
nessuna riga «realizzato con l'IA». La scheda pronta la scrive voci.py (voci tagliate e tempi delle parole).
Calcola la scaletta dai tempi delle voci, prepara i materiali in assets/ e scrive le composizioni. Il missaggio lo fa
HyperFrames: volumi e abbassamento della musica sotto la voce sono attributi dei tag <audio>.
"""
import json, math, os, re, shutil, subprocess, sys

QUIZ = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, QUIZ)
from testo import tok  # noqa: E402

MAG = os.environ.get("MAGAZZINO", "/home/claude/da-vicino-materiali")
FONTS = os.path.join(QUIZ, "fonts")
GSAP = os.environ.get("GSAP_JS", os.path.expanduser("~/.cache/davicino/gsap.min.js"))
spec = json.load(open(sys.argv[1]))
HF = sys.argv[2]
# Formato 2027 (revisione delle rubriche del 22/12/2026, claude/revisione-rubriche-2027.md): la domanda è in scena dal
# primo fotogramma (via sigla, ruota e «Tema di oggi»: la voce dice solo il quartiere e l'anno, poi la domanda), e dopo
# la risposta c'è l'invito a seguire. Si accende con "formato_2027": true nella scheda o con QUIZ_2027=1.
NUOVO = bool(spec.get("formato_2027")) or os.environ.get("QUIZ_2027") == "1"
HANDLE = {"prati": "@pratidavicino", "triestesalario": "@triestesalariodavicino", "montesacro": "@montesacrodavicino",
          "pietralata": "@pietralatadavicino", "centocelle": "@centocelledavicino", "torreangela": "@torreangeladavicino",
          "cinecitta": "@cinecittadavicino", "garbatella": "@garbatelladavicino", "torrino": "@torrinodavicino",
          "ostia": "@ostiadavicino", "marconi": "@marconidavicino", "monteverde": "@monteverde.davicino",
          "aurelio": "@aureliodavicino", "primavalle": "@primavalledavicino", "cassia": "@cassiadavicino"}
W = {k.rsplit("-", 1)[-1]: v for k, v in json.load(open(spec["parole"])).items()}   # a1 ... a7
A = f"{HF}/assets"
for d in ("img", "audio", "fonts"):
    os.makedirs(f"{A}/{d}", exist_ok=True)
os.makedirs(f"{HF}/compositions", exist_ok=True)


def src(f):
    return f if os.path.isabs(f) else os.path.join(MAG, f)


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


def dur(p):
    return float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]).stdout)


def lufs(p):
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", run(["ffmpeg", "-hide_banner", "-nostats", "-i", p, "-af", "ebur128", "-f", "null", "-"]).stderr)[-1])


def peak(p):
    return float(re.findall(r"max_volume: (-?[\d.]+) dB", run(["ffmpeg", "-hide_banner", "-i", p, "-af", "volumedetect", "-f", "null", "-"]).stderr)[-1])


def at(seg, word, nth=0):
    key = tok(word)[0]
    hits = [w[1] for w in W[seg] if w[0].startswith(key)]
    if len(hits) <= nth:
        raise SystemExit(f"ancora non trovata: «{word}» (n. {nth + 1}) nella scena {seg}; parole: {' '.join(w[0] for w in W[seg])}")
    return hits[nth]


def db(g):
    return 10 ** (g / 20)


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


# ------------------------------------------------------------------ materiali
for f in ("BebasNeue-Regular.ttf", "InstrumentSerif-Regular.ttf", "InstrumentSerif-Italic.ttf"):
    shutil.copy(f"{FONTS}/{f}", f"{A}/fonts/{f}")
shutil.copy(GSAP, f"{A}/gsap.min.js")
IMG = {}
for k in ("hook", "reveal", "rad"):
    s = src(spec[k]["img"])
    shutil.copy(s, f"{A}/img/{k}.jpg")
    # versione d'epoca: bianco e nero con un po' di contrasto (fatta una volta qui, non a ogni fotogramma)
    run(["ffmpeg", "-v", "error", "-y", "-i", s, "-vf", "hue=s=0,eq=contrast=1.18", "-q:v", "2", f"{A}/img/{k}-bn.jpg"])
    IMG[k] = (f"assets/img/{k}.jpg", f"assets/img/{k}-bn.jpg")
V = {}
for s_, f in spec["voci"].items():
    shutil.copy(src(f), f"{A}/audio/voce-{s_}.mp3")
    V[s_] = dur(f"{A}/audio/voce-{s_}.mp3")
SFX = {"tv": "quiz-tv-accensione-01.mp3", "fanfara": "quiz-fanfara-stacco-01.mp3", "bip": "quiz-bip-finale-01.mp3",
       "tick1": "vip-tick-01.mp3", "tick2": "vip-tick-02.mp3", "ding1": "vip-ding-01.mp3", "ding2": "vip-ding-02.mp3",
       "thud": "vip-thud-01.mp3", "whoosh": "vip-whoosh-01.mp3", "applausi": "chi-era-applausi-all-opera-01.mp3",
       "rullo": "chi-era-rullo-di-tamburo-01.mp3"}
for k, f in SFX.items():
    shutil.copy(f"{MAG}/effetti/{f}", f"{A}/audio/{f}")
shutil.copy(src(spec["music"]), f"{A}/audio/musica.mp3")

# ------------------------------------------------------------------ scaletta
# Domanda in scena entro 12 s: sigla e ruota sono una scena sola, la ruota gira in 2,2 s,
# e «Tema di oggi» si dice mentre il tabellone è già in scena.
S, AUD = {}, []


def voice(s, t):
    AUD.append(("voce", s, round(t, 3)))


def sfx(k, t, g):
    AUD.append(("sfx", k, round(t, 3), g))


VD = dict(V)   # durata con cui suona ogni voce (nel formato 2027 la a1 si ferma prima di «Una domanda…»)
if NUOVO:
    a1 = 0.3
    VD["a1"] = round(at(*spec["ancore"]["riga"]) - 0.12, 3)
    a5 = a1 + VD["a1"] + 0.3
    cs = a5 + V["a5"] + 0.05
    S["domanda"] = (0.0, cs + 5.0)
    sfx("tv", 0.0, -8); voice("a1", a1); voice("a5", a5)
    for k in range(5):
        sfx("tick2", cs + k, -4)
    sfx("bip", cs + 4.85, -14)
    seg, word = spec["ancore"]["opzioni"]
    c_opts = [a5 + at(seg, word, n) - 0.1 for n in range(3)]
    c_year, c_line = a1 + at(*spec["ancore"]["anno"]), 1.0
    # segnaposto per le scene del formato vecchio (costruite ma non montate)
    S["hook"], S["sigla"] = (0.0, 1.0), (0.0, 3.0)
    a2, shrink, a3, spin0, spin = 0.15, 0.5, 0.8, 1.0, 2.2
    rfin = -(spec["theme"] * 45 + 22.5); r0 = rfin - 1260
else:
    t0 = 0.0
    a1 = 0.2
    S["hook"] = (t0, a1 + V["a1"] + 0.07)
    sfx("tv", 0.0, -8); voice("a1", a1)
    c_year, c_line = a1 + at(*spec["ancore"]["anno"]), a1 + at(*spec["ancore"]["riga"])

    t0 = sum(S["hook"])
    a2 = 0.15
    shrink = a2 + V["a2"] - 0.2
    a3 = shrink + 0.3
    spin0, spin = a3 + 0.2, 2.2
    S["sigla"] = (t0, spin0 + spin + 0.15)
    sfx("fanfara", t0, -9); voice("a2", t0 + a2); voice("a3", t0 + a3); sfx("ding1", t0 + spin0 + spin, -6)
    rfin = -(spec["theme"] * 45 + 22.5); r0 = rfin - 1260
    last = math.floor(r0 / 45)
    for i in range(1, 900):
        x = i / 900
        k = math.floor((r0 + 1260 * (1 - (1 - x) ** 4)) / 45)      # stessa curva della ruota: power4.out
        if k != last:
            sfx("tick1" if len(AUD) % 2 else "tick2", t0 + spin0 + x * spin, -10)
        last = k

    t0 = sum(S["sigla"])
    a4 = 0.1
    a5 = a4 + V["a4"] + 0.1
    cs = a5 + V["a5"] + 0.05
    S["domanda"] = (t0, cs + 5.0)
    voice("a4", t0 + a4); voice("a5", t0 + a5)
    for k in range(5):
        sfx("tick2", t0 + cs + k, -4)
    sfx("bip", t0 + cs + 4.85, -14)
    seg, word = spec["ancore"]["opzioni"]
    c_opts = [a5 + at(seg, word, n) - 0.1 for n in range(3)]
t0 = sum(S["domanda"])
a6 = 0.5
S["rivelazione"] = (t0, a6 + V["a6"] + 0.45)
sfx("ding2", t0, -4); sfx("applausi", t0 + 0.12, -15); voice("a6", t0 + a6)
c_photo = a6 + at(*spec["ancore"]["foto"]) - 0.1
c_chip = a6 + at(*spec["ancore"]["chip"]) - 0.2

t0 = sum(S["rivelazione"])
a7 = 0.4
S["raddoppio"] = (t0, a7 + V["a7"] + 0.55)
sfx("rullo", t0, -16); sfx("thud", t0 + 0.05, -6); voice("a7", t0 + a7)
c_rq = a7 + at(*spec["ancore"]["rad_q"]) - 0.05
c_cta = a7 + at(*spec["ancore"]["rad_cta"]) - 0.1

t0 = sum(S["raddoppio"])
S["fine"] = (t0, 2.0)
sfx("whoosh", t0, -14)
TOTAL = round(sum(S["fine"]), 3)
S = {k: (round(a, 3), round(b, 3)) for k, (a, b) in S.items()}

# ------------------------------------------------------------------ livelli (quelli del missaggio di prima)
cat = f"{A}/audio/voci-tutte.wav"
run(["ffmpeg", "-v", "error", "-y"] + sum([["-i", f"{A}/audio/voce-{s}.mp3"] for s in sorted(V)], []) +
    ["-filter_complex", "".join(f"[{i}:a]" for i in range(len(V))) + f"concat=n={len(V)}:v=0:a=1", cat])
vg = min(3.98, db(-16 - lufs(cat)))
os.remove(cat)
SFXV = {k: min(3.98, db(-3 - peak(f"{A}/audio/{f}"))) for k, f in SFX.items()}
mus0 = 0.25
mbase = min(3.98, db(-16 - lufs(f"{A}/audio/musica.mp3")))
# inviluppo della musica: -16 dB sotto la voce, -8 nelle pause, -23 nel conto alla rovescia, -6 sul cartello finale
step = 0.05
n = int(TOTAL / step) + 1
act = [0] * n
for e in AUD:
    if e[0] == "voce":
        a, b = e[2], e[2] + VD[e[1]]
        for i in range(max(0, int((a - 0.175) / step)), min(n, int((b + 0.175) / step) + 1)):
            act[i] = 1
dom = S["domanda"]
env = []
for i in range(n):
    t = i * step
    g = -16.0 if act[i] else -8.0
    if dom[0] + cs <= t < dom[0] + dom[1]:
        g = -23.0
    if t >= S["fine"][0]:
        g = -6.0
    env.append(g)
pts, prev = [], None
for i, g in enumerate(env):
    if g != prev:
        t = i * step - mus0
        if prev is not None and t > 0.25:
            pts.append({"t": round(t - 0.25, 3), "v": round(db(prev), 4)})
        pts.append({"t": round(max(0, t), 3), "v": round(db(g), 4)})
        prev = g
music_lane = json.dumps({"version": 1, "lanes": [{"target": "volume", "points": pts}]})

# ------------------------------------------------------------------ html
FF = """@font-face{font-family:"Bebas Neue";src:url("assets/fonts/BebasNeue-Regular.ttf")}
@font-face{font-family:"Instrument Serif";src:url("assets/fonts/InstrumentSerif-Regular.ttf")}
@font-face{font-family:"Instrument Serif";font-style:italic;src:url("assets/fonts/InstrumentSerif-Italic.ttf")}"""


def scene(cid, d, css, body, js):
    return f"""<template>
  <style>
{FF}
#root{{position:absolute;inset:0;overflow:hidden;font-family:Inter,sans-serif;color:#FBF6EC}}
#root .ctr{{position:absolute;left:0;right:0;text-align:center}}
#root .credit{{position:absolute;right:150px;top:246px;font:500 24px/1.2 Inter;color:#FBF6ECd9;text-align:right;text-shadow:0 1px 8px #000c;max-width:640px}}
#root .studio{{position:absolute;inset:0;background:radial-gradient(120% 75% at 50% 32%,#5a5a5a,#111 70%,#000)}}
{css}
  </style>
  <div id="root" data-composition-id="{cid}" data-width="1080" data-height="1920" data-duration="{d}">
{body}
  </div>
  <script>
    (function () {{
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      const q = (s) => document.querySelector(s);
      const qa = (s) => Array.prototype.slice.call(document.querySelectorAll(s));
      const rnd = (n) => {{ const x = Math.sin(n * 12.9898 + 78.233) * 43758.5453; return x - Math.floor(x); }};
{js}
      window.__timelines["{cid}"] = tl;
    }})();
  </script>
</template>
"""


def r(x):
    return f"{x:.3f}"


comps = {}
# 1 · apertura: quartiere, anno che rulla come una slot machine, foto che passa dal colore al bianco e nero
digits = ""
for k, ch in enumerate(str(spec["year"])):
    stops = 10 + int(ch)
    cells = "".join(f"<span>{i % 10}</span>" for i in range(stops + 1))
    digits += f'<span class="hk-dg"><span class="hk-strip" id="hk-s{k}" data-stops="{stops}" data-layout-ignore>{cells}</span></span>'
comps["hook"] = scene("hook", S["hook"][1], """
#root .hk-kb{position:absolute;inset:0;overflow:hidden}
#root .hk-kb img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
#root .hk-shade{position:absolute;inset:0;background:linear-gradient(#000000b0,#00000040 30%,#00000080 50%,#00000030 75%,#00000070)}
#root .hk-sopra{top:300px;font:700 46px/1 Inter;letter-spacing:.32em;text-transform:uppercase;text-shadow:0 3px 18px #000}
#root .hk-zone{top:352px;font:400 170px/1 "Bebas Neue";letter-spacing:.06em;text-shadow:0 6px 30px #000;white-space:nowrap}
#root .hk-year{top:522px;font:400 380px/1 "Instrument Serif";text-shadow:0 8px 40px #000;display:flex;justify-content:center}
#root .hk-dg{display:inline-block;height:1em;overflow:hidden}
#root .hk-strip{display:grid}
#root .hk-strip span{height:1em;line-height:1em}
#root .hk-line{position:absolute;left:120px;right:150px;top:950px;padding:26px 30px;border-radius:28px;background:#0b0b0bd0;box-shadow:inset 0 0 0 4px #fff;font:700 52px/1.22 Inter;text-align:center}
#root .hk-ep{top:1185px;left:120px;right:150px;font:700 30px/1 Inter;letter-spacing:.14em;text-transform:uppercase;text-shadow:0 2px 12px #000;white-space:nowrap}
#root .hk-ep i{display:inline-block;width:22px;height:22px;margin-right:16px;border-radius:5px;background:#F2C14E;vertical-align:-1px}
#root .hk-off{position:absolute;inset:0;background:#000}
#root .hk-on{position:absolute;inset:0;background:#fff;opacity:0}
""", f"""
    <div class="hk-kb"><img id="hk-col" src="{IMG['hook'][0]}" alt="" style="object-position:{spec['hook']['pos']}"><img id="hk-bn" src="{IMG['hook'][1]}" alt="" style="object-position:{spec['hook']['pos']};opacity:0"></div>
    <div class="hk-shade"></div>
    <p class="credit" id="hk-cr">{esc(spec['hook']['credit'])}</p>
    <p class="ctr hk-sopra" id="hk-sopra">{esc(spec['apertura_sopra'])}</p>
    <p class="ctr hk-zone" id="hk-zone">{esc(spec['q'])}</p>
    <p class="ctr hk-year" id="hk-year">{digits}</p>
    <p class="hk-line" id="hk-line">{esc(spec['line'])}</p>
    <p class="ctr hk-ep" id="hk-ep"><i></i>Il Quizzone · {esc(spec['pagina'])} da vicino</p>
    <div class="hk-off" id="hk-off"></div><div class="hk-on" id="hk-on"></div>
""", f"""
      tl.fromTo("#hk-off", {{ opacity: 1 }}, {{ opacity: 0, duration: 0.2, ease: "none" }}, 0.3);
      tl.fromTo("#hk-on", {{ opacity: 0, scaleX: 0.3, scaleY: 0.004 }}, {{ opacity: 1, duration: 0.05 }}, 0.05);
      tl.to("#hk-on", {{ scaleX: 1, duration: 0.2, ease: "power2.out" }}, 0.1);
      tl.to("#hk-on", {{ scaleY: 1, opacity: 0, duration: 0.3, ease: "power2.out" }}, 0.3);
      tl.fromTo(".hk-kb img", {{ scale: 1 }}, {{ scale: 1.1, duration: {r(S['hook'][1])}, ease: "none" }}, 0);
      tl.fromTo("#hk-sopra", {{ opacity: 0, y: 40 }}, {{ opacity: 1, y: 0, duration: 0.5, ease: "power3.out" }}, 0.35);
      tl.fromTo("#hk-zone", {{ opacity: 0, y: 46 }}, {{ opacity: 1, y: 0, duration: 0.55, ease: "power3.out" }}, 0.45);
      tl.fromTo("#hk-cr", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.5 }}, 0.7);
      qa(".hk-strip").forEach(function (s, k) {{
        tl.fromTo(s, {{ y: 0 }}, {{ y: -380 * Number(s.dataset.stops), duration: 1.9 - k * 0.08, ease: "power3.out" }}, {r(c_year)} + k * 0.08);
      }});
      tl.fromTo("#hk-year", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2 }}, {r(c_year - 0.1)});
      tl.fromTo("#hk-bn", {{ opacity: 0 }}, {{ opacity: 1, duration: 1.9, ease: "power2.inOut" }}, {r(c_year)});
      tl.fromTo("#hk-line", {{ opacity: 0, y: 46 }}, {{ opacity: 1, y: 0, duration: 0.55, ease: "power3.out" }}, {r(c_line)});
      tl.fromTo("#hk-ep", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.5 }}, {r(c_line + 0.4)});
""")

# 2 · sigla e ruota insieme
bulbs = ""
Wm, Hm, rr = 920, 560, 60
pts_b = [(x, 0) for x in range(rr, Wm - rr + 1, 52)] + [(x, Hm) for x in range(rr, Wm - rr + 1, 52)] + \
        [(0, y) for y in range(rr, Hm - rr + 1, 52)] + [(Wm, y) for y in range(rr, Hm - rr + 1, 52)]
for i, (x, y) in enumerate(pts_b):
    bulbs += f'<i class="sg-bulb {"sg-odd" if i % 2 else "sg-even"}" style="left:{x}px;top:{y}px"></i>'
labels = "".join(f'<b style="--i:{k}">{esc(t)}</b>' for k, t in enumerate(spec["themes"]))
sg = S["sigla"][1]
comps["sigla"] = scene("sigla", sg, """
#root .sg-beams{position:absolute;inset:0;overflow:hidden}
#root .sg-beam{position:absolute;left:330px;bottom:-120px;width:420px;height:2300px;transform-origin:50% 100%;background:linear-gradient(to top,#ffffff55,#fff0 80%);clip-path:polygon(44% 100%,56% 100%,100% 0,0 0)}
#root .sg-mq{position:absolute;left:80px;top:470px;width:920px;height:560px;border-radius:60px;background:#0d0d0de6;box-shadow:0 0 120px #ffffff40,inset 0 0 0 6px #fff;text-align:center;transform-origin:50% 50%}
#root .sg-bulb{position:absolute;width:26px;height:26px;margin:-13px 0 0 -13px;border-radius:50%;background:#fff;box-shadow:0 0 18px 6px #ffffffcc}
#root .sg-top{margin-top:58px;font:italic 400 84px/1 "Instrument Serif";color:#ddd}
#root .sg-main{margin-top:10px;font:italic 400 220px/.95 "Instrument Serif";color:#fff;text-shadow:0 0 40px #ffffff80}
#root .sg-sub{margin-top:14px;font:italic 400 92px/1 "Instrument Serif";color:#e9e9e9;white-space:nowrap}
#root .sg-ep{top:1070px;left:120px;right:150px;font:700 34px/1 Inter;letter-spacing:.16em;text-transform:uppercase;color:#ddd}
#root .sg-ww{position:absolute;left:170px;top:400px;width:700px;height:700px}
#root .sg-wheel{position:absolute;inset:0;border-radius:50%;background:conic-gradient(#ececec 0 45deg,#3d3d3d 0 90deg,#b4b4b4 0 135deg,#1f1f1f 0 180deg,#ececec 0 225deg,#3d3d3d 0 270deg,#b4b4b4 0 315deg,#1f1f1f 0);box-shadow:0 0 0 20px #fff,0 0 0 28px #1a1a1a,0 30px 90px #000c}
#root .sg-wheel::before{content:"";position:absolute;inset:0;border-radius:50%;background:repeating-conic-gradient(#0000 0 44.4deg,#000 44.4deg 45deg)}
#root .sg-wheel b{position:absolute;left:50%;top:50%;transform-origin:0 0;transform:rotate(calc(var(--i)*45deg + 22.5deg)) translate(-50%,-292px);font:400 54px/1 "Bebas Neue";letter-spacing:.05em;white-space:nowrap;color:#fff;-webkit-text-stroke:3px #000;paint-order:stroke fill}
#root .sg-hub{position:absolute;left:285px;top:285px;width:130px;height:130px;border-radius:50%;background:radial-gradient(circle at 40% 35%,#fff,#9a9a9a);box-shadow:0 0 0 12px #111,0 6px 20px #000}
#root .sg-ptr{position:absolute;left:304px;top:-56px;width:0;height:0;border-left:46px solid transparent;border-right:46px solid transparent;border-top:84px solid #fff;filter:drop-shadow(0 6px 6px #000c)}
#root .sg-res{top:1128px;left:100px;right:150px;font:italic 400 108px/1 "Instrument Serif";text-shadow:0 0 40px #ffffff60;white-space:nowrap}
""", f"""
    <div class="studio"></div>
    <div class="sg-beams"><i class="sg-beam" id="sg-b1"></i><i class="sg-beam" id="sg-b2"></i></div>
    <div class="sg-mq" id="sg-mq">
     <p class="sg-top">Il</p><p class="sg-main">Quizzone</p><p class="sg-sub">di {esc(spec['q'])}</p>
     {bulbs}
    </div>
    <p class="ctr sg-ep" id="sg-ep">{esc(spec['puntata'])}</p>
    <div class="sg-ww" id="sg-ww"><div class="sg-wheel" id="sg-wheel">{labels}</div><i class="sg-hub"></i><i class="sg-ptr"></i></div>
    <p class="ctr sg-res" id="sg-res">Tema: {esc(spec['themes'][spec['theme']].lower())}</p>
""", f"""
      tl.fromTo("#sg-b1", {{ rotation: -26 }}, {{ rotation: -6, duration: 2.6, ease: "sine.inOut", yoyo: true, repeat: {math.ceil(sg / 2.6)} }}, 0);
      tl.fromTo("#sg-b2", {{ rotation: 24 }}, {{ rotation: 6, duration: 3.1, ease: "sine.inOut", yoyo: true, repeat: {math.ceil(sg / 3.1)} }}, 0);
      tl.fromTo("#sg-mq", {{ opacity: 0, scale: 0.55 }}, {{ opacity: 1, scale: 1, duration: 0.6, ease: "back.out(1.6)" }}, 0.08);
      for (let k = 0, t = 0; t < {r(sg)}; k++, t += 0.25) {{
        tl.set(".sg-odd", {{ opacity: k % 2 ? 0.18 : 1 }}, t);
        tl.set(".sg-even", {{ opacity: k % 2 ? 1 : 0.18 }}, t);
      }}
      tl.fromTo("#sg-ep", {{ opacity: 0, y: 40 }}, {{ opacity: 1, y: 0, duration: 0.5, ease: "power3.out" }}, {r(a2 + 1.0)});
      tl.to("#sg-ep", {{ opacity: 0, duration: 0.25 }}, {r(shrink)});
      tl.to("#sg-mq", {{ scale: 0.42, y: -545, duration: 0.55, ease: "power3.inOut" }}, {r(shrink)});
      tl.fromTo("#sg-ww", {{ y: 1250, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.6, ease: "power3.out" }}, {r(shrink + 0.05)});
      tl.fromTo("#sg-wheel", {{ rotation: {r0} }}, {{ rotation: {rfin}, duration: {spin}, ease: "power4.out" }}, {r(spin0)});
      tl.fromTo("#sg-res", {{ opacity: 0, scale: 0.55 }}, {{ opacity: 1, scale: 1, duration: 0.45, ease: "back.out(1.6)" }}, {r(spin0 + spin + 0.02)});
""")

# 3 · domanda
o = spec["options"]
# Nel 2027 nessuno scrive la risposta del raddoppio nei commenti (Riccardo, 23/12): la risposta va in fondo alla didascalia.
RIGA_RAD = "La risposta è in fondo alla didascalia" if NUOVO else "La risposta domani, nel primo commento"
if NUOVO:   # regola dei nomi: per Prati «quartiere Prati» già nella prima scritta
    testata = "Il Quizzone di " + (("quartiere " + spec["q"]) if spec["q"].lower() == "prati" else spec["q"])
else:
    testata = "Tema: " + spec["themes"][spec["theme"]]
comps["domanda"] = scene("domanda", S["domanda"][1], """
#root .dm-head{position:absolute;left:100px;right:150px;top:296px;display:flex;align-items:center;gap:22px}
#root .dm-tema{padding:12px 22px 4px;border-radius:14px;background:#fff;color:#000;font:400 54px/1 "Bebas Neue";letter-spacing:.06em;white-space:nowrap}
#root .dm-label{font:400 40px/1 "Bebas Neue";letter-spacing:.08em;color:#fff;white-space:nowrap}
#root .dm-board{position:absolute;left:90px;right:150px;top:378px;padding:40px 40px 44px;border-radius:34px;background:#0b0b0bf0;box-shadow:inset 0 0 0 5px #fff,inset 0 0 0 14px #0b0b0b,inset 0 0 0 17px #ffffff70,0 0 100px #ffffff30}
#root .dm-q{font:700 58px/1.2 Inter;color:#fff}
#root .dm-opts{margin-top:34px;display:grid;gap:20px}
#root .dm-opt{display:flex;align-items:center;gap:28px;height:108px;padding:0 26px;border-radius:24px;background:#ffffff14;box-shadow:inset 0 0 0 3px #ffffff80;font:700 56px/1 Inter;color:#fff;white-space:nowrap}
#root .dm-opt b{flex:none;display:grid;place-items:center;width:80px;height:80px;border-radius:50%;background:#fff;color:#000;font:400 58px/1 "Bebas Neue";padding-top:6px}
#root .dm-clock{position:absolute;left:120px;right:150px;top:1100px;height:130px}
#root .dm-bar{position:absolute;left:150px;right:0;top:48px;height:30px;border-radius:15px;background:#ffffff38;overflow:hidden}
#root .dm-fill{position:absolute;inset:0;background:#F2C14E;transform-origin:0 50%}
#root .dm-n{position:absolute;left:0;top:0;width:120px;text-align:center;font:400 156px/.8 "Bebas Neue";color:#fff;opacity:0}
""", f"""
    <div class="studio"></div>
    <div class="dm-head" id="dm-head"><span class="dm-tema" id="dm-tema">{esc(testata)}</span><span class="dm-label">{esc(spec['label'])}</span></div>
    <div class="dm-board" id="dm-board">
     <p class="dm-q">{esc(spec['question'])}</p>
     <div class="dm-opts">
      <div class="dm-opt" id="dm-o0"><b>A</b>{esc(o[0])}</div>
      <div class="dm-opt" id="dm-o1"><b>B</b>{esc(o[1])}</div>
      <div class="dm-opt" id="dm-o2"><b>C</b>{esc(o[2])}</div>
     </div>
    </div>
    <div class="dm-clock" id="dm-clock"><div class="dm-bar"><i class="dm-fill" id="dm-fill"></i></div>
     <span class="dm-n" id="dm-n5">5</span><span class="dm-n" id="dm-n4">4</span><span class="dm-n" id="dm-n3">3</span><span class="dm-n" id="dm-n2">2</span><span class="dm-n" id="dm-n1">1</span></div>
""", f"""
      tl.fromTo("#dm-tema", {{ opacity: 0, scale: 0.5 }}, {{ opacity: 1, scale: 1, duration: 0.45, ease: "back.out(1.7)" }}, 0.02);
      tl.fromTo("#dm-head .dm-label", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.5 }}, 0.25);
      tl.fromTo("#dm-board", {{ opacity: 0, y: 60 }}, {{ opacity: 1, y: 0, duration: 0.55, ease: "power3.out" }}, 0.05);
      tl.fromTo("#dm-o0", {{ opacity: 0, x: -90 }}, {{ opacity: 1, x: 0, duration: 0.45, ease: "power3.out" }}, {r(c_opts[0])});
      tl.fromTo("#dm-o1", {{ opacity: 0, x: -90 }}, {{ opacity: 1, x: 0, duration: 0.45, ease: "power3.out" }}, {r(c_opts[1])});
      tl.fromTo("#dm-o2", {{ opacity: 0, x: -90 }}, {{ opacity: 1, x: 0, duration: 0.45, ease: "power3.out" }}, {r(c_opts[2])});
      tl.fromTo("#dm-clock", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.4 }}, {r(cs - 0.3)});
      tl.fromTo("#dm-fill", {{ scaleX: 1 }}, {{ scaleX: 0, duration: 5, ease: "none" }}, {r(cs)});
      [5, 4, 3, 2, 1].forEach(function (n, k) {{
        tl.set("#dm-n" + n, {{ opacity: 1 }}, {r(cs)} + k);
        tl.set("#dm-n" + n, {{ opacity: 0 }}, {r(cs)} + k + 1);
        tl.fromTo("#dm-n" + n, {{ scale: 1.25 }}, {{ scale: 1, duration: 0.3, ease: "power2.out" }}, {r(cs)} + k);
      }});
""")

# 4 · rivelazione
conf = ""
cols = ["#fff", "#cfcfcf", "#8a8a8a", "#ececec"]
rnd = lambda n: (lambda x: x - math.floor(x))(math.sin(n * 12.9898 + 78.233) * 43758.5453)
for k in range(26):
    conf += f'<i class="rv-cf" style="left:{rnd(k + 1) * 1040:.0f}px;background:{cols[k % 4]}" data-d="{rnd(k + 50) * 0.7:.3f}" data-l="{2.1 + rnd(k + 90):.3f}"></i>'
L = "ABC"
comps["rivelazione"] = scene("rivelazione", S["rivelazione"][1], """
#root .rv-ok{top:300px;left:90px;right:150px;font:italic 400 160px/1 "Instrument Serif";text-shadow:0 0 50px #ffffff70}
#root .rv-ans{position:absolute;left:90px;right:150px;top:480px;text-align:center}
#root .rv-ans span{display:inline-block;padding:20px 44px 10px;border-radius:24px;background:#fff;color:#000;font:400 104px/1 "Bebas Neue";letter-spacing:.04em;box-shadow:0 0 80px #ffffff90;white-space:nowrap}
#root .rv-photo{position:absolute;left:90px;right:150px;top:650px;height:370px;padding:14px;background:#f2f2f2;box-shadow:0 20px 60px #000c}
#root .rv-photo img{width:100%;height:100%;object-fit:cover;display:block}
#root .rv-cr{position:absolute;right:24px;bottom:22px;padding:6px 10px;border-radius:6px;background:#000000b0;font:500 20px/1.2 Inter;color:#FBF6ECe0}
#root .rv-cap{top:1042px;left:100px;right:150px;font:600 36px/1.3 Inter;white-space:nowrap}
#root .rv-cap em{font:italic 400 48px/1 "Instrument Serif"}
#root .rv-chip{position:absolute;left:120px;right:150px;top:1112px;padding:20px 24px;border-radius:24px;background:#ffffff1f;box-shadow:inset 0 0 0 3px #ffffff80;font:600 33px/1.3 Inter;text-align:center}
#root .rv-cf{position:absolute;top:0;width:22px;height:38px}
#root .rv-flash{position:absolute;inset:0;background:#fff}
""", f"""
    <div class="studio"></div>
    <p class="ctr rv-ok" id="rv-ok">Esatto!</p>
    <p class="rv-ans" id="rv-ans"><span>{L[spec['correct']]} · {esc(o[spec['correct']])}</span></p>
    <div class="rv-photo" id="rv-photo"><img src="{IMG['reveal'][1]}" alt="" style="object-position:{spec['reveal']['pos']}"><span class="rv-cr" id="rv-cr">{esc(spec['reveal']['credit'])}</span></div>
    <p class="ctr rv-cap" id="rv-cap">{spec['reveal_cap']}</p>
    <p class="rv-chip" id="rv-chip">{esc(spec['chip'])}</p>
    <div id="rv-conf">{conf}</div>
    <div class="rv-flash" id="rv-flash"></div>
""", f"""
      tl.fromTo("#rv-flash", {{ opacity: 0.95 }}, {{ opacity: 0, duration: 0.6, ease: "power2.out" }}, 0);
      tl.fromTo("#rv-ok", {{ opacity: 0, scale: 0.55 }}, {{ opacity: 1, scale: 1, duration: 0.5, ease: "back.out(1.7)" }}, 0);
      tl.fromTo("#rv-ans span", {{ opacity: 0, scale: 0.5 }}, {{ opacity: 1, scale: 1, duration: 0.5, ease: "back.out(1.7)" }}, 0.25);
      tl.fromTo("#rv-photo", {{ opacity: 0, y: 60, rotation: -1.5 }}, {{ opacity: 1, y: 0, rotation: -1.5, duration: 0.55, ease: "power3.out" }}, {r(c_photo)});
      tl.fromTo("#rv-photo img", {{ scale: 1 }}, {{ scale: 1.08, duration: {r(S['rivelazione'][1] - c_photo)}, ease: "none" }}, {r(c_photo)});
      tl.fromTo("#rv-cr", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.5 }}, {r(c_photo)});
      tl.fromTo("#rv-cap", {{ opacity: 0, y: 40 }}, {{ opacity: 1, y: 0, duration: 0.5, ease: "power3.out" }}, {r(c_photo + 0.25)});
      tl.fromTo("#rv-chip", {{ opacity: 0, y: 46 }}, {{ opacity: 1, y: 0, duration: 0.55, ease: "power3.out" }}, {r(c_chip)});
      qa(".rv-cf").forEach(function (c) {{
        tl.fromTo(c, {{ y: -80, rotation: 0 }}, {{ y: 2000, rotation: 720, duration: Number(c.dataset.l), ease: "power1.inOut" }}, Number(c.dataset.d));
      }});
""")

# 5 · raddoppio
comps["raddoppio"] = scene("raddoppio", S["raddoppio"][1], """
#root .rd-kb{position:absolute;inset:0;overflow:hidden}
#root .rd-kb img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
#root .rd-shade{position:absolute;inset:0;background:#000000b8}
#root .rd-big{top:296px;left:90px;right:150px;font:italic 400 210px/1 "Instrument Serif";text-shadow:0 0 60px #ffffff80}
#root .rd-q{top:540px;left:120px;right:150px;font:700 62px/1.2 Inter;text-shadow:0 4px 20px #000}
#root .rd-year{top:715px;left:90px;right:150px;font:400 290px/1 "Bebas Neue";letter-spacing:.04em;text-shadow:0 0 50px #ffffff60}
#root .rd-cta{position:absolute;left:130px;right:170px;top:1040px;padding:28px 26px 30px;border-radius:30px;background:#fff;color:#000;text-align:center}
#root .rd-cr{top:1226px;right:170px;font-size:22px}
#root .rd-cta b{display:block;font:800 54px/1.15 Inter}
#root .rd-cta span{display:block;margin-top:10px;font:500 38px/1.25 Inter;color:#333}
""", f"""
    <div class="rd-kb"><img id="rd-img" src="{IMG['rad'][1]}" alt="" style="object-position:{spec['rad']['pos']}"></div>
    <div class="rd-shade"></div>
    <p class="credit rd-cr">{esc(spec['rad']['credit'])}</p>
    <p class="ctr rd-big" id="rd-big">Raddoppi?</p>
    <p class="ctr rd-q" id="rd-q">{esc(spec['rad_q'])}</p>
    <p class="ctr rd-year" id="rd-year">{spec['rad_hint']}</p>
    <div class="rd-cta" id="rd-cta"><b>Scrivilo nei commenti</b><span>{RIGA_RAD}</span></div>
""", f"""
      tl.fromTo("#rd-img", {{ scale: 1 }}, {{ scale: 1.12, duration: {r(S['raddoppio'][1])}, ease: "none" }}, 0);
      tl.fromTo("#rd-big", {{ opacity: 0, scale: 0.55 }}, {{ opacity: 1, scale: 1, duration: 0.5, ease: "back.out(1.7)" }}, 0);
      tl.fromTo("#rd-q", {{ opacity: 0, y: 46 }}, {{ opacity: 1, y: 0, duration: 0.55, ease: "power3.out" }}, {r(c_rq)});
      tl.fromTo("#rd-year", {{ opacity: 0, scale: 0.55 }}, {{ opacity: 1, scale: 1, duration: 0.5, ease: "back.out(1.7)" }}, {r(c_rq + 0.4)});
      for (let k = 0, t = {r(c_rq + 0.4)}; t < {r(S['raddoppio'][1])}; k++, t += 0.35) tl.set("#rd-qm", {{ opacity: k % 2 ? 0.25 : 1 }}, t);
      tl.fromTo("#rd-cta", {{ opacity: 0, y: 46 }}, {{ opacity: 1, y: 0, duration: 0.55, ease: "power3.out" }}, {r(c_cta)});
""")

if NUOVO:   # nel 2027 sotto il riquadro ci sono i sottotitoli: riquadro e credito salgono
    comps["raddoppio"] = (comps["raddoppio"].replace("top:1040px;padding:28px 26px 30px", "top:948px;padding:28px 26px 30px", 1)
                          .replace("#root .rd-cr{top:1226px", "#root .rd-cr{top:1130px", 1))
    # testata più lunga («Il Quizzone di quartiere Prati») più anno e luogo: la riga si allarga a tutta la larghezza
    # e, se ancora non ci sta, i due testi si rimpiccioliscono insieme (Bebas: circa 22 px a lettera a 54 px, 15,4 a 40 px)
    largo = 24.0 * len(testata) + 17.0 * len(spec["label"]) + 24     # misurato su Monteverde 5 (23/12)
    f_ = min(1.0, 930 / largo)
    comps["domanda"] = (comps["domanda"]
                        .replace("#root .dm-head{position:absolute;left:100px;right:150px;", "#root .dm-head{position:absolute;left:66px;right:40px;", 1)
                        .replace('font:400 54px/1 "Bebas Neue";letter-spacing:.06em;white-space:nowrap}', f'font:400 {54 * f_:.1f}px/1 "Bebas Neue";letter-spacing:.06em;white-space:nowrap}}', 1)
                        .replace('#root .dm-label{font:400 40px/1 "Bebas Neue"', f'#root .dm-label{{font:400 {40 * f_:.1f}px/1 "Bebas Neue"', 1))

# 6 · fine, a colori
comps["fine"] = scene("fine", S["fine"][1], f"""
#root .fn-bg{{position:absolute;inset:0;background:{spec['color']}}}
#root .fn-bg::before{{content:"";position:absolute;inset:0;background:radial-gradient(circle,#ffffff1c 0 6px,#0000 7px) 0 0/44px 44px,radial-gradient(circle,#00000022 0 9px,#0000 10px) 22px 22px/44px 44px}}
#root .fn-zone{{top:470px;left:90px;right:150px;font:400 172px/1 "Bebas Neue";letter-spacing:.04em;white-space:nowrap}}
#root .fn-dv{{top:650px;left:90px;right:150px;font:italic 400 116px/1 "Instrument Serif";color:#F2C14E}}
#root .fn-rule{{position:absolute;left:330px;right:390px;top:805px;height:3px;background:#FBF6EC80}}
#root .fn-rub{{top:845px;left:90px;right:150px;font:600 44px/1 Inter;letter-spacing:.06em}}
#root .fn-src{{top:960px;left:130px;right:170px;font:500 27px/1.45 Inter;color:#FBF6ECcc}}
""", f"""
    <div class="fn-bg"></div>
    <p class="ctr fn-zone" id="fn-zone">{esc(spec['pagina'])}</p>
    <p class="ctr fn-dv" id="fn-dv">da vicino</p>
    <i class="fn-rule" id="fn-rule"></i>
    <p class="ctr fn-rub" id="fn-rub">Il Quizzone</p>
    <p class="ctr fn-src" id="fn-src">{spec['sources']}</p>
""", """
      tl.fromTo("#fn-zone", { opacity: 0, y: 46 }, { opacity: 1, y: 0, duration: 0.55, ease: "power3.out" }, 0);
      tl.fromTo("#fn-dv", { opacity: 0, y: 46 }, { opacity: 1, y: 0, duration: 0.55, ease: "power3.out" }, 0.12);
      tl.fromTo("#fn-rule", { opacity: 0, scaleX: 0 }, { opacity: 1, scaleX: 1, duration: 0.5, ease: "power2.out" }, 0.3);
      tl.fromTo("#fn-rub", { opacity: 0 }, { opacity: 1, duration: 0.5 }, 0.35);
      tl.fromTo("#fn-src", { opacity: 0 }, { opacity: 1, duration: 0.5 }, 0.5);
""")

# cornice: lo studio del telequiz nel terzo basso (bancone con le luci, scritta, pubblico).
# Solo decorazione: sotto i 1248 px Instagram, TikTok e Shorts coprono con didascalia e pulsanti, quindi niente testo da leggere.
c0 = 0.0 if NUOVO else S["sigla"][0]
cd = round(S["fine"][0] - c0, 3)
heads = ""
for k in range(9):
    x = 10 + k * 112 + (rnd(k + 7) - 0.5) * 20
    s = 0.95 + rnd(k + 17) * 0.35
    heads += (f'<g class="cn-head" id="cn-h{k}"><ellipse cx="{x + 60:.0f}" cy="{1800 - 70 * s:.0f}" rx="{50 * s:.0f}" ry="{58 * s:.0f}"/>'
              f'<path d="M{x - 14:.0f} 1920 Q{x - 6:.0f} {1812 - 10 * s:.0f} {x + 60:.0f} {1800 - 4 * s:.0f} Q{x + 126:.0f} {1812 - 10 * s:.0f} {x + 134:.0f} 1920Z"/></g>')
lamps = "".join(f'<i class="cn-lamp cn-l{k % 3}" style="left:{80 + k * 44}px"></i>' for k in range(21))
comps["cornice"] = scene("cornice", cd, """
#root .cn-desk{position:absolute;left:30px;right:30px;top:1290px;height:420px;background:linear-gradient(#3a3a3a,#141414 40%,#070707);clip-path:polygon(6% 0,94% 0,100% 100%,0 100%)}
#root .cn-edge{position:absolute;left:84px;right:84px;top:1290px;height:10px;background:#fff;box-shadow:0 0 30px #ffffffaa}
#root .cn-lamp{position:absolute;top:1316px;width:24px;height:24px;margin-left:-12px;border-radius:50%;background:#fff;box-shadow:0 0 16px 5px #ffffffcc;opacity:.2}
#root .cn-word{position:absolute;left:0;right:0;top:1370px;text-align:center;font:400 250px/1 "Bebas Neue";letter-spacing:.06em;color:#ffffff10;-webkit-text-stroke:3px #ffffff45;white-space:nowrap}
#root .cn-pub{position:absolute;left:0;top:0;width:1080px;height:1920px}
#root .cn-head{fill:#0a0a0a;stroke:#ffffff30;stroke-width:3}
#root .cn-tag{position:absolute;left:66px;top:236px;display:flex;align-items:center;gap:16px;font:700 28px/1 Inter;letter-spacing:.18em;text-transform:uppercase;color:#FBF6EC;text-shadow:0 2px 10px #0009;white-space:nowrap}
#root .cn-tag i{width:22px;height:22px;border-radius:5px;background:#F2C14E}
#root .cn-tag span{font-weight:600;letter-spacing:.1em;opacity:.78}
""", f"""
    <div class="cn-desk" id="cn-desk"></div><i class="cn-edge" id="cn-edge"></i>
    <div id="cn-lamps">{lamps}</div>
    <p class="cn-word" id="cn-word" data-layout-ignore>Quizzone</p>
    <svg class="cn-pub" viewBox="0 0 1080 1920" id="cn-pub" data-layout-ignore>{heads}</svg>
    <p class="cn-tag" id="cn-tag" data-layout-ignore><i></i>Il Quizzone<span>· {esc(spec['pagina'])} da vicino</span></p>
""", f"""
      tl.fromTo("#cn-desk", {{ y: 420 }}, {{ y: 0, duration: 0.5, ease: "power3.out" }}, 0.1);
      tl.fromTo("#cn-edge", {{ opacity: 0, scaleX: 0 }}, {{ opacity: 1, scaleX: 1, duration: 0.5, ease: "power2.out" }}, 0.4);
      tl.fromTo("#cn-word", {{ opacity: 0, y: 60 }}, {{ opacity: 1, y: 0, duration: 0.5, ease: "power3.out" }}, 0.5);
      tl.fromTo("#cn-pub", {{ opacity: 0, y: 120 }}, {{ opacity: 1, y: 0, duration: 0.6, ease: "power3.out" }}, 0.15);
      tl.fromTo("#cn-tag", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.4 }}, {r(S["domanda"][0] - c0)});
      for (let k = 0, t = 0.6; t < {cd}; k++, t += 0.18) {{
        tl.set(".cn-l" + (k % 3), {{ opacity: 1 }}, t);
        tl.set(".cn-l" + ((k + 2) % 3), {{ opacity: 0.2 }}, t);
      }}
      qa(".cn-head").forEach(function (h, k) {{
        const p = 0.5 + rnd(k + 3) * 0.4;
        tl.fromTo(h, {{ y: 0 }}, {{ y: -6 - rnd(k + 9) * 8, duration: p, ease: "sine.inOut", yoyo: true, repeat: Math.ceil({cd} / p) }}, rnd(k + 5) * 0.4);
      }});
""")

# pellicola: grana, vignetta, tremolio della luce, graffi e polvere da cinegiornale (calcolati dal tempo, senza filtri CSS)
g0, g1, fin = c_year, c_year + 1.9, S["fine"][0]
comps["pellicola"] = scene("pellicola", TOTAL, """
#root .pl-grain{position:absolute;left:-150px;top:-150px;width:1380px;height:2220px;background-image:url("data:image/svg+xml;utf8,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='300'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='2' stitchTiles='stitch'/%3E%3CfeColorMatrix values='0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 0 0 0 .7 0'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E");mix-blend-mode:overlay;opacity:0}
#root .pl-vig{position:absolute;inset:0;background:radial-gradient(120% 85% at 50% 46%,#0000 52%,#000000b8);opacity:0}
#root .pl-dark{position:absolute;inset:0;background:#000;opacity:0}
#root .pl-light{position:absolute;inset:0;background:#fff;opacity:0}
#root .pl-sc{position:absolute;top:0;width:2px;height:1920px;background:#ffffffaa;opacity:0}
#root .pl-du{position:absolute;left:0;top:0;width:6px;height:6px;border-radius:50%;background:#fff;opacity:0}
""", """
    <div class="pl-grain" id="pl-grain" data-layout-ignore></div><div class="pl-vig" id="pl-vig" data-layout-ignore></div>
    <div class="pl-dark" id="pl-dark" data-layout-ignore></div><div class="pl-light" id="pl-light" data-layout-ignore></div>
    <i class="pl-sc" id="pl-s1" data-layout-ignore></i><i class="pl-sc" id="pl-s2" data-layout-ignore></i><i class="pl-du" id="pl-d1" data-layout-ignore></i><i class="pl-du" id="pl-d2" data-layout-ignore></i>
""", f"""
      const G0 = {r(g0)}, G1 = {r(g1)}, FIN = {r(fin)};
      const cl = (x) => Math.max(0, Math.min(1, x));
      const el = {{ g: q("#pl-grain"), v: q("#pl-vig"), d: q("#pl-dark"), l: q("#pl-light"), s1: q("#pl-s1"), s2: q("#pl-s2"), d1: q("#pl-d1"), d2: q("#pl-d2") }};
      function draw() {{
        const t = tl.time(), f = Math.floor(t * 30);
        const g = t < FIN ? cl((t - G0) / (G1 - G0)) : 1 - cl((t - FIN) / 0.5);
        const fl = (rnd(f) - 0.5) * 0.07 * g;
        el.g.style.opacity = 0.42 * g;
        el.g.style.transform = "translate(" + Math.floor(rnd(f + 3) * 300 - 150) + "px," + Math.floor(rnd(f + 5) * 300 - 150) + "px)";
        el.v.style.opacity = g;
        el.d.style.opacity = fl < 0 ? -fl : 0;
        el.l.style.opacity = fl > 0 ? fl * 0.6 : 0;
        el.s1.style.opacity = g > 0.6 && rnd(f + 21) > 0.55 ? 0.55 : 0; el.s1.style.left = rnd(f + 22) * 1080 + "px";
        el.s2.style.opacity = g > 0.6 && rnd(f + 31) > 0.8 ? 0.4 : 0; el.s2.style.left = rnd(f + 32) * 1080 + "px";
        el.d1.style.opacity = g > 0.6 && rnd(f + 41) > 0.7 ? 0.8 : 0; el.d1.style.transform = "translate(" + rnd(f + 42) * 1080 + "px," + rnd(f + 43) * 1920 + "px)";
        el.d2.style.opacity = g > 0.6 && rnd(f + 51) > 0.75 ? 0.7 : 0; el.d2.style.transform = "translate(" + rnd(f + 52) * 1080 + "px," + rnd(f + 53) * 1920 + "px)";
      }}
      tl.to({{ x: 0 }}, {{ x: 1, duration: {r(TOTAL)}, ease: "none" }}, 0);
      tl.eventCallback("onUpdate", draw);
      draw();
""")

# sottotitoli parola per parola (formato 2027; Riccardo, 23/12: «Sì, mettiamoli!»): una riga sopra la scrivania,
# tra il tabellone e i 1248 px oltre i quali ci sono i pulsanti di Instagram; la parola detta in oro.
SUB = False
if NUOVO and spec.get("voce"):
    from num2words import num2words
    NUM = {num2words(n_, lang="it"): str(n_) for n_ in range(10, 2101)}
    inizio = {e[1]: e[2] for e in AUD if e[0] == "voce"}
    righe_sub = []
    for seg in sorted(inizio, key=inizio.get):
        testo, ps, k, fuori = spec["voce"][seg], W[seg], 0, []
        for td in testo.split():
            n_sub = len(tok(td))
            if n_sub == 0:
                if fuori:
                    fuori[-1] = (fuori[-1][0] + td, fuori[-1][1], fuori[-1][2])
                continue
            if k + n_sub > len(ps) or ps[k][1] >= VD[seg]:
                break
            t0_, t1_ = ps[k][1], ps[k + n_sub - 1][2]
            k += n_sub
            m_ = re.match(r"^(\W*)(\w+)(\W*)$", td)
            if m_ and m_.group(2).lower() in NUM:
                td = m_.group(1) + NUM[m_.group(2).lower()] + m_.group(3)
            fuori.append((td, inizio[seg] + t0_, inizio[seg] + t1_))
        cur = []
        for w_ in fuori:
            if cur and len(" ".join(x[0] for x in cur + [w_])) > 26:
                righe_sub.append(cur)
                cur = []
            cur.append(w_)
            if w_[0][-1] in ".?!":
                righe_sub.append(cur)
                cur = []
        if cur:
            righe_sub.append(cur)
    # mentre c'è il cartellino della risposta (rv-chip, stessa fascia) i sottotitoli tacciono: il cartellino dice già la frase
    # (c_chip è relativo alla scena della rivelazione: qui serve il tempo assoluto)
    chip_abs = S["rivelazione"][0] + c_chip
    fine_riv = sum(S["rivelazione"])
    righe_sub = [rg for rg in righe_sub if not (chip_abs - 0.1 <= rg[0][1] < fine_riv)]
    corpo, js_ = [], []
    b_prima = -1.0
    for i, rg in enumerate(righe_sub):
        a_ = max(rg[0][1] - 0.05, b_prima + 0.02)
        b_ = min(rg[-1][2] + 0.6, righe_sub[i + 1][0][1] - 0.07) if i + 1 < len(righe_sub) else rg[-1][2] + 0.6
        b_ = max(b_, rg[-1][2], a_ + 0.25)      # una riga resta almeno fino alla fine della sua ultima parola
        if a_ < chip_abs - 0.1 < b_:
            b_ = max(a_ + 0.25, chip_abs - 0.1)
        b_prima = b_
        corpo.append(f'<p class="sl" id="sl{i}"><b>' + " ".join(f'<span id="sw{i}_{j}">{esc(w_[0])}</span>' for j, w_ in enumerate(rg)) + "</b></p>")
        js_.append(f'tl.set("#sl{i}", {{ opacity: 1 }}, {r(max(0, a_))}); tl.set("#sl{i}", {{ opacity: 0 }}, {r(b_)});')
        for j, w_ in enumerate(rg):
            js_.append(f'tl.set("#sw{i}_{j}", {{ color: "#F2C14E" }}, {r(w_[1])}); tl.set("#sw{i}_{j}", {{ color: "#FBF6EC" }}, {r(w_[2])});')
    comps["sottotitoli"] = scene("sottotitoli", TOTAL, """
#root .sl{position:absolute;left:40px;right:130px;top:1172px;margin:0;text-align:center;opacity:0}
#root .sl b{display:inline-block;padding:6px 18px 8px;border-radius:14px;background:#0A0E16D9;font:800 46px/1.2 Inter;color:#FBF6EC;white-space:nowrap}
""", "\n".join("    " + c for c in corpo), "\n".join("      " + j for j in js_))
    SUB = True

T_SEGUI = None
if NUOVO:
    del comps["hook"], comps["sigla"]
    del S["hook"], S["sigla"]
    handle = spec.get("handle") or HANDLE.get(re.sub(r"[^a-z]", "", spec["pagina"].lower()), "@quartierinews")
    T_SEGUI = round(S["rivelazione"][0] + 1.3, 3)
    comps["segui"] = scene("segui", 4.6, f"""
#root .sg2{{position:absolute;left:66px;top:104px;display:flex;align-items:center;gap:20px;padding:14px 34px 16px 16px;border-radius:999px;background:#0A0E16EE;box-shadow:inset 0 0 0 3px #ffffff60,0 14px 40px #0009}}
#root .sg2 i{{flex:none;width:84px;height:84px;border-radius:50%;background:{spec['color']};box-shadow:inset 0 0 0 5px #FBF6EC66;display:grid;place-items:center;font:700 58px/1 Inter;color:#FBF6EC;font-style:normal}}
#root .sg2 b{{display:block;font:800 40px/1.1 Inter;color:#FBF6EC;white-space:nowrap}}
#root .sg2 span{{display:block;margin-top:6px;font:italic 400 36px/1.1 "Instrument Serif";color:#F2C14E;white-space:nowrap}}
""", f"""
    <div class="sg2" id="sg2"><i>+</i><div><b>Segui {esc(handle)}</b><span>un quiz sul tuo quartiere ogni settimana</span></div></div>
""", """
      tl.fromTo("#sg2", { opacity: 0, x: -40 }, { opacity: 1, x: 0, duration: 0.4, ease: "power3.out" }, 0);
      tl.to("#sg2", { opacity: 0, duration: 0.3 }, 4.3);
""")
    sfx("ding1", T_SEGUI, -14)
for k, html in comps.items():
    open(f"{HF}/compositions/{k}.html", "w").write(html)

# ------------------------------------------------------------------ index.html: scene, audio, musica
hosts = ""
order = (["domanda", "rivelazione", "raddoppio", "fine"] if NUOVO else ["hook", "sigla", "domanda", "rivelazione", "raddoppio", "fine"])
for i, k in enumerate(order):
    a, d = S[k]
    hosts += (f'      <div id="{k}" class="clip" data-composition-id="{k}" data-composition-src="compositions/{k}.html" '
              f'data-start="{a}" data-duration="{d}" data-track-index="1" data-track-kind="graphics" style="z-index:1"></div>\n')
hosts += (f'      <div id="cornice" class="clip" data-composition-id="cornice" data-composition-src="compositions/cornice.html" '
          f'data-start="{c0}" data-duration="{cd}" data-track-index="2" data-track-kind="graphics" style="z-index:5"></div>\n')
if T_SEGUI is not None:
    hosts += (f'      <div id="segui" class="clip" data-composition-id="segui" data-composition-src="compositions/segui.html" '
              f'data-start="{T_SEGUI}" data-duration="4.6" data-track-index="30" data-track-kind="graphics" style="z-index:8"></div>\n')
if SUB:
    hosts += (f'      <div id="sottotitoli" class="clip" data-composition-id="sottotitoli" data-composition-src="compositions/sottotitoli.html" '
              f'data-start="0" data-duration="{TOTAL}" data-track-index="31" data-track-kind="graphics" style="z-index:12"></div>\n')
hosts += (f'      <div id="pellicola" class="clip" data-composition-id="pellicola" data-composition-src="compositions/pellicola.html" '
          f'data-start="0" data-duration="{TOTAL}" data-track-index="3" data-track-kind="graphics" style="z-index:10"></div>\n')
audio, nfx = "", 0
lanes_fx = []
for e in sorted(AUD, key=lambda e: e[2]):
    if e[0] == "voce":
        audio += f'      <audio id="voce-{e[1]}" class="clip" src="assets/audio/voce-{e[1]}.mp3" data-start="{e[2]}" data-duration="{VD[e[1]]:.3f}" data-track-index="4" data-volume="{vg:.3f}"></audio>\n'
    else:
        nfx += 1
        f = SFX[e[1]]
        d = min(dur(f"{A}/audio/{f}"), TOTAL - e[2])
        # due effetti sovrapposti vanno su corsie diverse (regola delle corsie di HyperFrames)
        lane = 5
        while any(l == lane and not (e[2] >= b or e[2] + d <= a) for l, a, b in lanes_fx):
            lane += 1
        lanes_fx.append((lane, e[2], e[2] + d))
        vol = min(3.98, SFXV[e[1]] * db(e[3]))
        audio += f'      <audio id="fx-{nfx:02d}" class="clip" src="assets/audio/{f}" data-start="{e[2]}" data-duration="{d:.3f}" data-track-index="{lane}" data-volume="{vol:.3f}"></audio>\n'
mdur = min(dur(f"{A}/audio/musica.mp3"), TOTAL - mus0)
audio += (f'      <audio id="musica" class="clip" src="assets/audio/musica.mp3" data-start="{mus0}" data-duration="{mdur:.3f}" data-track-index="20" '
          f'data-volume="{mbase:.3f}" data-fade-in="0.4" data-fade-out="1.6" data-automation=\'{music_lane}\'></audio>\n')

index = f"""<!doctype html>
<html lang="it" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <title>Il Quizzone di {esc(spec['q'])}</title>
    <script src="assets/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #000; }}
      #root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920" data-fps="30">
{hosts}{audio}    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
"""
open(f"{HF}/index.html", "w").write(index)
json.dump({"durata": TOTAL, "scene": S, "domanda_in_scena_s": round(S["domanda"][0] + 0.05, 2), "voce_gain": round(vg, 3),
           "musica_base": round(mbase, 3), "punti_musica": len(pts)}, open(f"{HF}/scaletta.json", "w"), indent=1)
print(json.dumps({"durata": TOTAL, "domanda_in_scena_s": round(S["domanda"][0] + 0.05, 2),
                  "scene": {k: [a, round(a + d, 2)] for k, (a, d) in S.items()}}, ensure_ascii=False))
