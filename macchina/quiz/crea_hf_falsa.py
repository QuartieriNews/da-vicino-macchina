"""Una è falsa in HyperFrames: dalla scheda del reel al progetto HyperFrames.

  python3 -I crea_hf_falsa.py <scheda-pronta.json> <cartella progetto>

Dalla prova del 2/12 (claude/hyperframes-prova-una-e-falsa.md), portato nella macchina il 18/12. Come crea_hf.py (Il Quizzone):
scaletta dai tempi delle voci, materiali in assets/, una composizione per scena, missaggio fatto da HyperFrames con gli
attributi dei tag <audio>. Formato: testi solo nella zona sicura (288-1248 px), terzo basso pieno con il «tavolo»
(le tre carte a ventaglio che si girano una alla volta, timbri, fiches), tabella finale che non resta ferma,
uscita con le foto al posto di un cartello di solo testo, coda corta, nessuna riga «realizzato con l'IA».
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
W = {k.rsplit("-", 1)[-1]: v for k, v in json.load(open(spec["parole"])).items()}   # b1 ... b9
# Formato 2027 (revisione delle rubriche, approvata da Riccardo il 23/12): dopo la bugia svelata compare l'invito a
# seguire la pagina. I sottotitoli non servono: ogni frase detta è già scritta a schermo (carte, lista, verdetti).
NUOVO = bool(spec.get("formato_2027")) or os.environ.get("QUIZ_2027") == "1"
HANDLE = {"prati": "@pratidavicino", "triestesalario": "@triestesalariodavicino", "montesacro": "@montesacrodavicino",
          "pietralata": "@pietralatadavicino", "centocelle": "@centocelledavicino", "torreangela": "@torreangeladavicino",
          "cinecitta": "@cinecittadavicino", "garbatella": "@garbatelladavicino", "torrino": "@torrinodavicino",
          "ostia": "@ostiadavicino", "marconi": "@marconidavicino", "monteverde": "@monteverde.davicino",
          "aurelio": "@aureliodavicino", "primavalle": "@primavalledavicino", "cassia": "@cassiadavicino"}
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


def mixc(a, b, t):
    a, b = [int(a[i:i + 2], 16) for i in (1, 3, 5)], [int(b[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(x + (y - x) * t):02x}" for x, y in zip(a, b))


def r(x):
    return f"{x:.3f}"


rnd = lambda n: (lambda x: x - math.floor(x))(math.sin(n * 12.9898 + 78.233) * 43758.5453)
C = spec["color"]; CL = mixc(C, "#ffffff", 0.16); CD = mixc(C, "#000000", 0.18); CDD = mixc(C, "#000000", 0.55)

# ------------------------------------------------------------------ materiali
for f in ("BebasNeue-Regular.ttf", "InstrumentSerif-Regular.ttf", "InstrumentSerif-Italic.ttf"):
    shutil.copy(f"{FONTS}/{f}", f"{A}/fonts/{f}")
shutil.copy(GSAP, f"{A}/gsap.min.js")
for i, c in enumerate(spec["cards"]):
    shutil.copy(src(c["img"]), f"{A}/img/carta{i + 1}.jpg")
    c["src"] = f"assets/img/carta{i + 1}.jpg"
V = {}
for s, f in spec["voci"].items():
    shutil.copy(src(f), f"{A}/audio/voce-{s}.mp3")
    V[s] = dur(f"{A}/audio/voce-{s}.mp3")
SFX = {"carta": "quiz-carta-01.mp3", "pop": "vip-pop-02.mp3", "tick": "vip-tick-02.mp3", "bip": "quiz-bip-finale-01.mp3",
       "timbro": "quiz-timbro-01.mp3", "thud": "vip-thud-02.mp3", "ding": "vip-ding-01.mp3", "whoosh": "vip-whoosh-02.mp3"}
for k, f in SFX.items():
    shutil.copy(f"{MAG}/effetti/{f}", f"{A}/audio/{f}")
shutil.copy(src(spec["music"]), f"{A}/audio/musica.mp3")

# ------------------------------------------------------------------ scaletta
S, AUD = {}, []


def voice(s, t):
    AUD.append(("voce", s, round(t, 3)))


def sfx(k, t, g):
    AUD.append(("sfx", k, round(t, 3), g))


t0 = 0.0
b1 = 0.55
S["apertura"] = (t0, b1 + V["b1"] + 0.25)
for k, d in enumerate((0.08, 0.23, 0.38)):
    sfx("carta", d, -10 - (k % 2))
voice("b1", b1)
c_t2 = b1 + at(*spec["ancore"]["t2"]) - 0.05
for i, seg in enumerate(("b2", "b3", "b4"), 1):
    t0 = sum(S[list(S)[-1]])
    S[f"carta{i}"] = (t0, 0.35 + V[seg] + 0.35)
    sfx("carta", t0, -9); voice(seg, t0 + 0.35)
t0 = sum(S["carta3"])
b5 = 0.3
cs = b5 + V["b5"] + 0.1
S["scegli"] = (t0, cs + 4.0)
for d in (0.05, 0.2, 0.35):
    sfx("pop", t0 + d, -12)
voice("b5", t0 + b5)
for k in range(4):
    sfx("tick", t0 + cs + k, -5)
sfx("bip", t0 + cs + 3.85, -15)
t0 = sum(S["scegli"])
lie = spec["lie"]
segs = ["b6", "b7", "b8"]
cues, t = {}, 0.3
for i, seg in enumerate(segs):
    if i == lie:
        st = t + at(seg, spec["ancore"]["falso"][1])
        cues[f"s{i}"] = st; cues["titolo"] = st + 0.1; cues["fix"] = t + at(seg, spec["ancore"]["fix"][1])
        voice(seg, t0 + t); sfx("timbro", t0 + st, -4); sfx("thud", t0 + st + 0.02, -10)
        t += V[seg] + 0.3
    else:
        cues[f"s{i}"] = t
        sfx("timbro", t0 + t, -6); voice(seg, t0 + t + 0.05)
        t += 0.05 + V[seg] + 0.3
S["rivelazione"] = (t0, t + 0.5)
t0 = sum(S["rivelazione"])
b9 = 0.3
c_u2 = b9 + at(*spec["ancore"]["u2"]) - 0.2
S["uscita"] = (t0, b9 + V["b9"] + 0.45)
voice("b9", t0 + b9); sfx("ding", t0 + c_u2, -14)
t0 = sum(S["uscita"])
S["fine"] = (t0, 2.0)
sfx("whoosh", t0, -14)
TOTAL = round(sum(S["fine"]), 3)
S = {k: (round(a, 3), round(b, 3)) for k, (a, b) in S.items()}

# ------------------------------------------------------------------ livelli (come mix.py)
cat = f"{A}/audio/voci-tutte.wav"
run(["ffmpeg", "-v", "error", "-y"] + sum([["-i", f"{A}/audio/voce-{s}.mp3"] for s in sorted(V)], []) +
    ["-filter_complex", "".join(f"[{i}:a]" for i in range(len(V))) + f"concat=n={len(V)}:v=0:a=1", cat])
vg = min(3.98, db(-16 - lufs(cat)))
os.remove(cat)
SFXV = {k: min(3.98, db(-3 - peak(f"{A}/audio/{f}"))) for k, f in SFX.items()}
mus0 = 0.0
mbase = min(3.98, db(-16 - lufs(f"{A}/audio/musica.mp3")))
step = 0.05
n = int(TOTAL / step) + 1
act = [0] * n
for e in AUD:
    if e[0] == "voce":
        for i in range(max(0, int((e[2] - 0.175) / step)), min(n, int((e[2] + V[e[1]] + 0.175) / step) + 1)):
            act[i] = 1
sc_ = S["scegli"]
env = []
for i in range(n):
    t = i * step
    g = -16.0 if act[i] else -8.0
    if sc_[0] + cs <= t < sc_[0] + sc_[1]:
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
#root{{position:absolute;inset:0;overflow:hidden;font-family:Inter,sans-serif;color:#FBF6EC;--c:{C};--cd:{CD}}}
#root .ctr{{position:absolute;left:90px;right:150px;text-align:center}}
{css}
  </style>
  <div id="root" data-composition-id="{cid}" data-width="1080" data-height="1920" data-duration="{d}">
{body}
  </div>
  <script>
    (function () {{
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      const qa = (s) => Array.prototype.slice.call(document.querySelectorAll(s));
      const rnd = (n) => {{ const x = Math.sin(n * 12.9898 + 78.233) * 43758.5453; return x - Math.floor(x); }};
{js}
      window.__timelines["{cid}"] = tl;
    }})();
  </script>
</template>
"""


UP = 'opacity: 0, y: 46 }, { opacity: 1, y: 0, duration: 0.55, ease: "power3.out"'
POP = 'opacity: 0, scale: 0.55 }, { opacity: 1, scale: 1, duration: 0.5, ease: "back.out(1.7)"'
comps = {}

# 1 · apertura: titolo nella zona sicura, le carte si distribuiscono sul tavolo (livello «tavolo»)
comps["apertura"] = scene("apertura", S["apertura"][1], """
#root .ap-logo{top:330px;font:italic 400 86px/1 "Instrument Serif";color:#F2C14E;text-shadow:0 4px 24px #0008}
#root .ap-rule{position:absolute;left:400px;right:460px;top:440px;height:3px;background:#FBF6EC80}
#root .ap-h1{top:490px;font:400 112px/1.02 "Instrument Serif";text-shadow:0 4px 24px #0008}
#root .ap-h2{top:760px;font:italic 400 92px/1.05 "Instrument Serif";color:#F2C14E;text-shadow:0 4px 24px #0008}
""", f"""
    <p class="ctr ap-logo" id="ap-logo">Una è falsa</p><i class="ap-rule" id="ap-rule"></i>
    <p class="ctr ap-h1" id="ap-h1">{esc(spec['h1'])}</p>
    <p class="ctr ap-h2" id="ap-h2">{esc(spec['h2'])}</p>
""", f"""
      tl.fromTo("#ap-logo", {{ {POP} }}, 0.1);
      tl.fromTo("#ap-rule", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.4, ease: "power2.out" }}, 0.3);
      tl.fromTo("#ap-h1", {{ {UP} }}, {r(b1)});
      tl.fromTo("#ap-h2", {{ {UP} }}, {r(c_t2)});
""")

# 2-4 · le tre carte
for i, c in enumerate(spec["cards"], 1):
    d = S[f"carta{i}"][1]
    comps[f"carta{i}"] = scene(f"carta{i}", d, """
#root .cc-card{position:absolute;left:110px;width:790px;top:300px;height:940px;border-radius:32px;background:#F7F1E8;color:#1D2530;box-shadow:0 40px 90px #000a}
#root .cc-photo{position:absolute;left:22px;right:22px;top:22px;height:480px;border-radius:20px;overflow:hidden;background:#ccc}
#root .cc-photo img{width:100%;height:100%;object-fit:cover;display:block}
#root .cc-chip{position:absolute;left:22px;right:22px;top:442px;height:60px;padding:0 22px 0 150px;display:flex;align-items:center;border-radius:0 0 20px 20px;background:linear-gradient(#0000,#0b1210cc);color:#FBF6EC;font:600 27px/1 Inter;white-space:nowrap;overflow:hidden}
#root .cc-num{position:absolute;left:36px;top:438px;width:108px;height:108px;border-radius:50%;background:var(--c);color:#F7F1E8;display:grid;place-items:center;font:400 84px/1 "Bebas Neue";padding-top:7px;box-shadow:0 0 0 8px #F7F1E8,0 8px 20px #0005}
#root .cc-text{position:absolute;left:48px;right:60px;top:575px;font:400 70px/1.08 "Instrument Serif";text-wrap:balance}
#root .cc-foot{position:absolute;left:48px;right:44px;bottom:30px;display:flex;justify-content:space-between;align-items:baseline;gap:18px;font:700 26px/1 Inter;letter-spacing:.16em;text-transform:uppercase;color:#5b6370;white-space:nowrap}
#root .cc-foot small{white-space:normal;max-width:330px;font:500 19px/1.25 Inter;letter-spacing:0;text-transform:none;color:#7a808a;text-align:right}
""", f"""
    <div class="cc-card" id="c{i}-card">
     <div class="cc-photo"><img id="c{i}-img" src="{c['src']}" alt="" style="object-position:{c['pos']}"></div>
     <div class="cc-chip">{esc(c['chip'])}</div>
     <div class="cc-num">{i}</div>
     <p class="cc-text">{esc(c['text'])}</p>
     <p class="cc-foot">Vera o inventata?<small>{esc(c['credit'])}</small></p>
    </div>
""", f"""
      tl.fromTo("#c{i}-card", {{ opacity: 0.3, rotationY: 90, scale: 0.9, transformPerspective: 2200 }}, {{ opacity: 1, rotationY: 0, scale: 1, transformPerspective: 2200, duration: 0.6, ease: "power3.out" }}, 0);
      tl.fromTo("#c{i}-img", {{ scale: 1 }}, {{ scale: 1.12, duration: {r(d)}, ease: "none" }}, 0);
""")

# 5 · scegli e 6 · rivelazione: la lista delle tre carte
LIST_CSS = """
#root .ls-t{top:300px;font:400 108px/1 "Instrument Serif";text-shadow:0 4px 24px #0008;white-space:nowrap}
#root .ls{position:absolute;left:110px;width:790px;top:430px;display:grid;gap:24px}
#root .mini{position:relative;height:180px;border-radius:26px;background:#F7F1E8;color:#1D2530;display:flex;align-items:center;gap:24px;padding:0 20px;box-shadow:0 18px 40px #0007}
#root .mini img{flex:none;width:200px;height:140px;border-radius:14px;object-fit:cover}
#root .mini .n{position:absolute;left:6px;top:6px;width:62px;height:62px;border-radius:50%;background:var(--c);color:#F7F1E8;display:grid;place-items:center;font:400 48px/1 "Bebas Neue";padding-top:4px;box-shadow:0 0 0 5px #F7F1E8}
#root .mini .tx{display:grid;gap:8px;min-width:0}
#root .mini .tx b{font:700 38px/1.12 Inter}
#root .mini .fix{font:600 28px/1.2 Inter}
#root .ok .fix{color:#1b7f53}
#root .ko .fix{color:#b3261e}
#root .stamp{position:absolute;right:18px;top:50%;margin-top:-44px;padding:10px 18px 2px;border:7px solid currentColor;border-radius:16px;font:400 64px/1 "Bebas Neue";letter-spacing:.08em;background:#F7F1E8e6}
#root .stamp.v{color:#1b7f53}
#root .stamp.f{color:#c62828}
#root .has-stamp .tx{padding-right:190px}
"""


def minis(prefix, reveal):
    out = ""
    for k, c in enumerate(spec["cards"]):
        ko = reveal and k == lie
        cls = "mini" + ((" ko" if ko else " ok") + " has-stamp" if reveal else "")
        if reveal:
            extra = (f'<span class="fix" id="{prefix}-fx{k}">{esc(c["note"])}</span></div>'
                     f'<em class="stamp {"f" if ko else "v"}" id="{prefix}-st{k}">{"Falso" if ko else "Vero"}</em>')
        else:
            extra = "</div>"
        out += (f'<div class="{cls}" id="{prefix}-m{k}"><img src="{c["src"]}" alt="" style="object-position:{c["pos"]}">'
                f'<i class="n">{k + 1}</i><div class="tx"><b>{esc(c["short"])}</b>{extra}</div>')
    return out


comps["scegli"] = scene("scegli", S["scegli"][1], LIST_CSS + """
#root .sc-cd{position:absolute;left:120px;width:770px;top:1080px;height:120px}
#root .sc-bar{position:absolute;left:140px;right:0;top:44px;height:30px;border-radius:15px;background:#ffffff38;overflow:hidden}
#root .sc-fill{position:absolute;inset:0;background:#F2C14E;transform-origin:0 50%}
#root .sc-n{position:absolute;left:0;top:0;width:110px;text-align:center;font:400 150px/.8 "Bebas Neue";color:#F2C14E;opacity:0}
""", f"""
    <p class="ctr ls-t" id="sc-t">Quale è falsa?</p>
    <div class="ls">{minis("sc", False)}</div>
    <div class="sc-cd" id="sc-cd"><div class="sc-bar"><i class="sc-fill" id="sc-fill"></i></div>
     <span class="sc-n" id="sc-n4">4</span><span class="sc-n" id="sc-n3">3</span><span class="sc-n" id="sc-n2">2</span><span class="sc-n" id="sc-n1">1</span></div>
""", f"""
      tl.fromTo("#sc-t", {{ {UP} }}, 0);
      [0, 1, 2].forEach(function (k) {{ tl.fromTo("#sc-m" + k, {{ opacity: 0, scale: 0.6 }}, {{ opacity: 1, scale: 1, duration: 0.45, ease: "back.out(1.6)" }}, 0.05 + 0.15 * k); }});
      tl.fromTo("#sc-cd", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.4 }}, {r(cs - 0.3)});
      tl.fromTo("#sc-fill", {{ scaleX: 1 }}, {{ scaleX: 0, duration: 4, ease: "none" }}, {r(cs)});
      [4, 3, 2, 1].forEach(function (n, k) {{
        tl.set("#sc-n" + n, {{ opacity: 1 }}, {r(cs)} + k);
        tl.set("#sc-n" + n, {{ opacity: 0 }}, {r(cs)} + k + 1);
        tl.fromTo("#sc-n" + n, {{ scale: 1.3 }}, {{ scale: 1, duration: 0.3, ease: "power2.out" }}, {r(cs)} + k);
        tl.fromTo("#sc-m" + (k % 3), {{ x: 0 }}, {{ x: 10, duration: 0.12, yoyo: true, repeat: 1, ease: "sine.inOut" }}, {r(cs)} + k);
      }});
""")

rv = S["rivelazione"][1]
js_rv = f"""
      tl.fromTo("#rv-t", {{ {POP} }}, {r(cues['titolo'])});
      tl.set("#rv-t0", {{ opacity: 1 }}, 0); tl.set("#rv-t0", {{ opacity: 0 }}, {r(cues['titolo'])});
"""
for k in range(3):
    s = cues[f"s{k}"]
    js_rv += f"""      tl.fromTo("#rv-st{k}", {{ opacity: 0, scale: 3, rotation: -28 }}, {{ opacity: 1, scale: 1, rotation: -11, duration: 0.34, ease: "back.out(1.6)" }}, {r(s)});
      tl.fromTo("#rv-fx{k}", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.4 }}, {r(cues['fix'] if k == lie else s)});
"""
js_rv += f"""      tl.to("#rv-m{lie}", {{ keyframes: [{{ x: -14 }}, {{ x: 12 }}, {{ x: -8 }}, {{ x: 5 }}, {{ x: 0 }}], duration: 0.45 }}, {r(cues[f's{lie}'])});
      tl.to("#rv-m{lie}", {{ backgroundColor: "#fbe2dd", duration: 0.4 }}, {r(cues[f's{lie}'])});
      tl.fromTo("#rv-m{lie}", {{ scale: 1 }}, {{ scale: 1.04, duration: {r(max(0.5, rv - cues[f's{lie}'] - 0.5))}, ease: "sine.inOut" }}, {r(cues[f's{lie}'] + 0.5)});
"""
comps["rivelazione"] = scene("rivelazione", rv, LIST_CSS, f"""
    <p class="ctr ls-t" id="rv-t0">Quale è falsa?</p>
    <p class="ctr ls-t" id="rv-t">La bugia era la {lie + 1}</p>
    <div class="ls">{minis("rv", True)}</div>
""", js_rv)

# 7 · uscita: le tre foto numerate al posto di un cartello di solo testo
tiles = "".join(f'<div class="us-tile" id="us-k{k}"><img src="{c["src"]}" alt="" style="object-position:{c["pos"]}"><b>{k + 1}</b></div>'
                for k, c in enumerate(spec["cards"]))
comps["uscita"] = scene("uscita", S["uscita"][1], """
#root .us-h{top:310px;font:400 132px/1 "Instrument Serif";text-shadow:0 4px 24px #0008;white-space:nowrap}
#root .us-row{position:absolute;left:110px;width:790px;top:500px;display:flex;justify-content:center;gap:30px}
#root .us-tile{position:relative;width:230px;height:250px;border-radius:30px;overflow:hidden;background:#F7F1E8;box-shadow:0 18px 40px #0007;border:8px solid #F7F1E8}
#root .us-tile img{width:100%;height:100%;object-fit:cover;display:block;border-radius:22px}
#root .us-tile b{position:absolute;left:0;right:0;bottom:8px;text-align:center;font:400 150px/1 "Bebas Neue";color:#F2C14E;-webkit-text-stroke:4px #1D2530;paint-order:stroke fill}
#root .us-l{top:810px;font:600 50px/1.25 Inter;text-shadow:0 3px 18px #0008}
""", f"""
    <p class="ctr us-h" id="us-h">{esc(spec['u1'])}</p>
    <div class="us-row">{tiles}</div>
    <p class="ctr us-l" id="us-l">{esc(spec['u2'])}</p>
""", f"""
      tl.fromTo("#us-h", {{ {UP} }}, {r(b9)});
      [0, 1, 2].forEach(function (k) {{
        tl.fromTo("#us-k" + k, {{ opacity: 0, scale: 0.5, rotation: (k - 1) * 8 }}, {{ opacity: 1, scale: 1, rotation: (k - 1) * 4, duration: 0.45, ease: "back.out(1.7)" }}, {r(c_u2)} + 0.15 * k);
        tl.fromTo("#us-k" + k + " img", {{ scale: 1 }}, {{ scale: 1.15, duration: 3, ease: "none" }}, {r(c_u2)} + 0.15 * k);
      }});
      tl.fromTo("#us-l", {{ {UP} }}, {r(c_u2 + 0.5)});
""")

# 8 · fine
comps["fine"] = scene("fine", S["fine"][1], f"""
#root .fn-bg{{position:absolute;inset:0;background:{C}}}
#root .fn-bg::before{{content:"";position:absolute;inset:0;background:radial-gradient(circle,#ffffff1c 0 6px,#0000 7px) 0 0/44px 44px,radial-gradient(circle,#00000022 0 9px,#0000 10px) 22px 22px/44px 44px}}
#root .fn-zone{{top:470px;font:400 172px/1 "Bebas Neue";letter-spacing:.04em;white-space:nowrap}}
#root .fn-dv{{top:650px;font:italic 400 116px/1 "Instrument Serif";color:#F2C14E}}
#root .fn-rule{{position:absolute;left:330px;right:390px;top:805px;height:3px;background:#FBF6EC80}}
#root .fn-rub{{top:845px;font:600 44px/1 Inter;letter-spacing:.06em}}
#root .fn-src{{top:960px;left:130px;right:170px;font:500 27px/1.45 Inter;color:#FBF6ECcc}}
""", f"""
    <div class="fn-bg"></div>
    <p class="ctr fn-zone" id="fn-zone">{esc(spec['pagina'])}</p>
    <p class="ctr fn-dv" id="fn-dv">da vicino</p>
    <i class="fn-rule" id="fn-rule"></i>
    <p class="ctr fn-rub" id="fn-rub">Una è falsa</p>
    <p class="ctr fn-src" id="fn-src">{spec['sources']}</p>
""", f"""
      tl.fromTo("#fn-zone", {{ {UP} }}, 0);
      tl.fromTo("#fn-dv", {{ {UP} }}, 0.12);
      tl.fromTo("#fn-rule", {{ opacity: 0, scaleX: 0 }}, {{ opacity: 1, scaleX: 1, duration: 0.5, ease: "power2.out" }}, 0.3);
      tl.fromTo("#fn-rub", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.5 }}, 0.35);
      tl.fromTo("#fn-src", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.5 }}, 0.5);
""")

# tavolo: panno colorato, e nel terzo basso le tre carte a ventaglio che si girano una alla volta (solo decorazione:
# sotto i 1248 px le piattaforme coprono con didascalia e pulsanti), fiches, timbri al momento della rivelazione.
TD = S["fine"][0]
fan = ""
for k, c in enumerate(spec["cards"]):
    fan += (f'<div class="tv-card" id="tv-c{k}" style="left:{205 + k * 220}px">'
            f'<div class="tv-back" id="tv-b{k}"></div>'
            f'<div class="tv-front" id="tv-f{k}"><img src="{c["src"]}" alt="" style="object-position:{c["pos"]}"><i>{k + 1}</i></div>'
            f'<em class="tv-st {"tv-falso" if k == lie else "tv-vero"}" id="tv-s{k}">{"Falso" if k == lie else "Vero"}</em></div>')
chips = ""
for k in range(7):
    x = (40 + rnd(k + 3) * 110) if k < 4 else (900 + rnd(k + 3) * 110)
    y = 1430 + (k % 4) * 26 if k < 4 else 1470 + (k % 3) * 26
    col = ["#c62828", "#F7F1E8", "#1D2530", "#F2C14E"][k % 4]
    chips += f'<i class="tv-chip" style="left:{x:.0f}px;top:{y}px;background:{col}"></i>'
reveal = S["rivelazione"][0]
flip_js = ""
for k in range(3):
    t = S[f"carta{k + 1}"][0]
    flip_js += f"""      tl.to("#tv-b{k}", {{ scaleX: 0, duration: 0.15, ease: "power1.in" }}, {r(t)});
      tl.fromTo("#tv-f{k}", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.18, ease: "power1.out" }}, {r(t + 0.15)});
      tl.to("#tv-c{k}", {{ y: -46, scale: 1.08, duration: 0.35, ease: "power2.out" }}, {r(t)});
      tl.to("#tv-c{k}", {{ y: 0, scale: 1, duration: 0.35, ease: "power2.inOut" }}, {r(S[f'carta{k + 1}'][0] + S[f'carta{k + 1}'][1])});
      tl.fromTo("#tv-s{k}", {{ opacity: 0, scale: 3 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(1.6)" }}, {r(reveal + cues[f's{k}'])});
      tl.to("#tv-c{k}", {{ y: -40, duration: 0.25, yoyo: true, repeat: 1, ease: "power2.out" }}, {r(S['uscita'][0] + c_u2 + 0.15 * k)});
"""
comps["tavolo"] = scene("tavolo", TD, f"""
#root .tv-felt{{position:absolute;inset:0;background:radial-gradient(110% 80% at 50% 40%,{CL},{C} 45%,{CDD} 100%)}}
#root .tv-felt::before{{content:"";position:absolute;inset:0;opacity:.28;mix-blend-mode:overlay;background-image:url("data:image/svg+xml;utf8,%3Csvg xmlns='http://www.w3.org/2000/svg' width='260' height='260'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='1.2' numOctaves='3' stitchTiles='stitch'/%3E%3CfeColorMatrix values='0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 0 0 0 .8 0'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E")}}
#root .tv-felt::after{{content:"";position:absolute;inset:0;background:radial-gradient(120% 90% at 50% 45%,#0000 55%,#000000a0)}}
#root .tv-light{{position:absolute;left:-300px;top:200px;width:1100px;height:1100px;border-radius:50%;background:radial-gradient(circle,#ffffff1a,#fff0 65%)}}
#root .tv-card{{position:absolute;top:1335px;width:230px;height:320px}}
#root .tv-back,#root .tv-front{{position:absolute;inset:0;border-radius:20px;background:#F7F1E8;box-shadow:0 22px 44px #0008}}
#root .tv-back::before{{content:"";position:absolute;inset:11px;border-radius:12px;background:repeating-linear-gradient(45deg,{C} 0 16px,{CD} 16px 32px);box-shadow:inset 0 0 0 4px #F2C14E,inset 0 0 0 8px {CD}}}
#root .tv-back::after{{content:"?";position:absolute;left:55px;top:100px;width:120px;height:120px;border-radius:50%;background:#F7F1E8;color:{C};font:italic 400 108px/124px "Instrument Serif";text-align:center;box-shadow:0 0 0 6px #F2C14E}}
#root .tv-front img{{position:absolute;left:11px;top:11px;width:208px;height:298px;border-radius:12px;object-fit:cover}}
#root .tv-front i{{position:absolute;left:-12px;top:-12px;width:66px;height:66px;border-radius:50%;background:{C};color:#F7F1E8;display:grid;place-items:center;font:400 50px/1 "Bebas Neue";padding-top:4px;box-shadow:0 0 0 5px #F7F1E8}}
#root .tv-st{{position:absolute;left:18px;right:18px;top:120px;padding:8px 0 0;border:7px solid currentColor;border-radius:14px;font:400 60px/1 "Bebas Neue";letter-spacing:.08em;text-align:center;background:#F7F1E8e0;opacity:0}}
#root .tv-vero{{color:#1b7f53}}
#root .tv-falso{{color:#c62828}}
#root .tv-chip{{position:absolute;width:96px;height:30px;border-radius:50%;box-shadow:inset 0 0 0 6px #ffffff70,0 6px 10px #0006}}
#root .tv-tag{{position:absolute;left:66px;top:236px;display:flex;align-items:center;gap:16px;font:700 28px/1 Inter;letter-spacing:.18em;text-transform:uppercase;color:#FBF6EC;text-shadow:0 2px 10px #0009;white-space:nowrap}}
#root .tv-tag i{{width:22px;height:22px;border-radius:5px;background:#F2C14E}}
#root .tv-tag span{{font-weight:600;letter-spacing:.1em;opacity:.78}}
""", f"""
    <div class="tv-felt"></div>
    <div id="tv-chips" data-layout-ignore>{chips}</div>
    <div id="tv-fan" data-layout-ignore>{fan}</div>
    <p class="tv-tag" id="tv-tag" data-layout-ignore><i></i>Una è falsa<span>· {esc(spec['pagina'])} da vicino</span></p>
""", f"""

      tl.fromTo("#tv-tag", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.4 }}, 0.2);
      tl.fromTo("#tv-chips", {{ opacity: 0, y: 80 }}, {{ opacity: 1, y: 0, duration: 0.5, ease: "power3.out" }}, 0.5);
      [0, 1, 2].forEach(function (k) {{
        tl.fromTo("#tv-c" + k, {{ opacity: 0, y: -1500, rotation: 40 }}, {{ opacity: 1, y: 0, rotation: (k - 1) * 10, duration: 0.55, ease: "power3.out" }}, 0.08 + 0.15 * k);
      }});
      tl.set(".tv-front", {{ scaleX: 0 }}, 0);
{flip_js}""")

T_SEGUI = None
if NUOVO:
    handle = spec.get("handle") or HANDLE.get(re.sub(r"[^a-z]", "", spec["pagina"].lower()), "@quartierinews")
    T_SEGUI = round(S["rivelazione"][0] + cues["titolo"] + 1.4, 3)     # dopo «La bugia era la …»
    comps["segui"] = scene("segui", 4.6, f"""
#root .sg2{{position:absolute;left:66px;top:96px;display:flex;align-items:center;gap:20px;padding:14px 34px 16px 16px;border-radius:999px;background:#0A0E16EE;box-shadow:inset 0 0 0 3px #ffffff60,0 14px 40px #0009}}
#root .sg2 i{{flex:none;width:84px;height:84px;border-radius:50%;background:{C};box-shadow:inset 0 0 0 5px #FBF6EC66;display:grid;place-items:center;font:700 58px/1 Inter, sans-serif;color:#FBF6EC;font-style:normal}}
#root .sg2 b{{display:block;font:800 40px/1.1 Inter, sans-serif;color:#FBF6EC;white-space:nowrap}}
#root .sg2 span{{display:block;margin-top:6px;font:italic 400 36px/1.1 "Instrument Serif";color:#F2C14E;white-space:nowrap}}
""", f"""
    <div class="sg2" id="sg2"><i>+</i><div><b>Segui {esc(handle)}</b><span>il tuo quartiere, una storia al giorno</span></div></div>
""", """
      tl.fromTo("#sg2", { opacity: 0, x: -40 }, { opacity: 1, x: 0, duration: 0.4, ease: "power3.out" }, 0);
      tl.to("#sg2", { opacity: 0, duration: 0.3 }, 4.3);
""")
    sfx("ding", T_SEGUI, -14)
for k, html in comps.items():
    open(f"{HF}/compositions/{k}.html", "w").write(html)

# ------------------------------------------------------------------ index.html
hosts = (f'      <div id="tavolo" class="clip" data-composition-id="tavolo" data-composition-src="compositions/tavolo.html" '
         f'data-start="0" data-duration="{TD}" data-track-index="1" data-track-kind="graphics" style="z-index:1"></div>\n')
for k in ["apertura", "carta1", "carta2", "carta3", "scegli", "rivelazione", "uscita", "fine"]:
    a, d = S[k]
    hosts += (f'      <div id="{k}" class="clip" data-composition-id="{k}" data-composition-src="compositions/{k}.html" '
              f'data-start="{a}" data-duration="{d}" data-track-index="2" data-track-kind="graphics" style="z-index:2"></div>\n')
if T_SEGUI is not None:
    hosts += (f'      <div id="segui" class="clip" data-composition-id="segui" data-composition-src="compositions/segui.html" '
              f'data-start="{T_SEGUI}" data-duration="4.6" data-track-index="30" data-track-kind="graphics" style="z-index:8"></div>\n')
audio, nfx, lanes_fx = "", 0, []
for e in sorted(AUD, key=lambda e: e[2]):
    if e[0] == "voce":
        audio += f'      <audio id="voce-{e[1]}" class="clip" src="assets/audio/voce-{e[1]}.mp3" data-start="{e[2]}" data-duration="{V[e[1]]:.3f}" data-track-index="4" data-volume="{vg:.3f}"></audio>\n'
    else:
        nfx += 1
        f = SFX[e[1]]
        d = min(dur(f"{A}/audio/{f}"), TOTAL - e[2])
        lane = 5
        while any(l == lane and not (e[2] >= b or e[2] + d <= a) for l, a, b in lanes_fx):
            lane += 1
        lanes_fx.append((lane, e[2], e[2] + d))
        audio += (f'      <audio id="fx-{nfx:02d}" class="clip" src="assets/audio/{f}" data-start="{e[2]}" data-duration="{d:.3f}" '
                  f'data-track-index="{lane}" data-volume="{min(3.98, SFXV[e[1]] * db(e[3])):.3f}"></audio>\n')
mdur = min(dur(f"{A}/audio/musica.mp3"), TOTAL - mus0)
audio += (f'      <audio id="musica" class="clip" src="assets/audio/musica.mp3" data-start="{mus0}" data-duration="{mdur:.3f}" data-track-index="20" '
          f'data-volume="{mbase:.3f}" data-fade-in="0.4" data-fade-out="1.6" data-automation=\'{music_lane}\'></audio>\n')
open(f"{HF}/index.html", "w").write(f"""<!doctype html>
<html lang="it" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <title>Una è falsa · {esc(spec['q'])}</title>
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
""")
json.dump({"durata": TOTAL, "scene": S}, open(f"{HF}/scaletta.json", "w"), indent=1)
print(json.dumps({"durata": TOTAL, "scene": {k: [a, round(a + d, 2)] for k, (a, d) in S.items()}}, ensure_ascii=False))
