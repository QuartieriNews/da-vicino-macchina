"""I VIP del quartiere in HyperFrames: dalla scheda pronta (formato v2, vedi da_v2.py) al progetto HyperFrames.

  python3 crea_hf_vip.py <scheda-pronta.json> <cartella progetto>

Scritto dalla regia il 18/12 (Riccardo: «controllerei che tutto quello che stiamo facendo sia già ottimizzato con
HyperFrames»). Stesse scene del vecchio motore (storia.py): photo, kinetic, quote, counter, icon, checklist, print, duo,
map, route (clip diventa una foto o un cartello). Differenze volute:
- sottotitoli parola per parola **dentro la zona sicura** (fino a 1236 px; nel vecchio motore erano a 1470 px);
- testi solo tra 288 e 1248 px e a sinistra della colonna dei pulsanti (centro a 510 px);
- cartello finale con le fonti e senza la riga «realizzati con l'IA» (decisione del 26/11);
- missaggio con gli attributi audio di HyperFrames (musica sotto la voce, −14 LUFS dopo correzioni.py).
Le mappe arrivano già disegnate da mappe.py (campo "map_img" delle scene), lo sfondo del tema da storia.make_ground.
"""
import json
import math
import os
import re
import shutil
import subprocess
import sys

HF_DIR = os.path.dirname(os.path.abspath(__file__))
MACCHINA = os.path.dirname(os.path.dirname(HF_DIR))
sys.path.insert(0, os.path.join(MACCHINA, "quiz"))
from testo import align, tok  # noqa: E402

MAG = os.environ.get("MAGAZZINO", "/home/claude/da-vicino-materiali")
VIP_FONTS = "/home/claude/vip/v2/fonts/ttf"
QUIZ_FONTS = os.path.join(MACCHINA, "quiz", "fonts")
ICONS = "/home/claude/vip/v2/icons/package/icons/outline"
GSAP = os.environ.get("GSAP_JS", os.path.expanduser("~/.cache/davicino/gsap.min.js"))
CREAM, GOLD, INK = "#FBF6EC", "#F2C14E", "#1D2530"
TEMI = {  # dal vecchio motore (storia.py, THEMES): colore del fondo, inchiostro, accento, caratteri
    "spettacolo": dict(base=(96, 18, 28), ink=CREAM, accent="#F4C658", display="anton", quote="pf_i"),
    "calcio": dict(base=(30, 92, 50), ink=CREAM, accent="#F6C43C", display="anton", quote="pf_i"),
    "sport": dict(base=(176, 84, 48), ink=CREAM, accent="#E4EE52", display="anton", quote="pf_i"),
    "storia": dict(base=(234, 223, 199), ink="#28211C", accent="#982420", display="pf_black", quote="elite"),
    "scienza": dict(base=(20, 46, 80), ink=CREAM, accent="#7ED6E8", display="anton", quote="courier"),
    "musica": dict(base=(20, 19, 24), ink=CREAM, accent="#F0804C", display="anton", quote="pf_i"),
    "arte": dict(base=(233, 223, 204), ink="#2A231E", accent="#A83E30", display="pf_black", quote="pf_i"),
    "impresa": dict(base=(32, 39, 48), ink=CREAM, accent=GOLD, display="anton", quote="courier"),
}
FAM = {"anton": ("Anton", 400, "normal", 0.47), "pf_black": ("Playfair Display", 900, "normal", 0.70),
       "pf_bi": ("Playfair Display", 700, "italic", 0.55), "pf_i": ("Playfair Display", 400, "italic", 0.50),
       "elite": ("Special Elite", 400, "normal", 0.58), "courier": ("Courier Prime", 700, "normal", 0.60),
       "caveat": ("Caveat", 700, "normal", 0.42)}
CX, MAXW = 508, 736          # centro dei testi e larghezza massima (zona sicura 120-888 px, con margine)

spec = json.load(open(sys.argv[1]))
HF = sys.argv[2]
A = f"{HF}/assets"
for d in ("img", "audio", "fonts", "icons"):
    os.makedirs(f"{A}/{d}", exist_ok=True)
os.makedirs(f"{HF}/compositions", exist_ok=True)
TH = TEMI.get(spec.get("theme"), TEMI["storia"])
ACC = TH["accent"]
CHIARO = isinstance(TH["ink"], str) and TH["ink"] != CREAM          # fondo chiaro (carta, tela): inchiostro scuro


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


def dur(p):
    return float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]).stdout)


def lufs(p):
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", run(["ffmpeg", "-hide_banner", "-nostats", "-i", p, "-af", "ebur128", "-f", "null", "-"]).stderr)[-1])


def peak(p):
    return float(re.findall(r"max_volume: (-?[\d.]+) dB", run(["ffmpeg", "-hide_banner", "-i", p, "-af", "volumedetect", "-f", "null", "-"]).stderr)[-1])


def db(g):
    return 10 ** (g / 20)


def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def r(x):
    return f"{x:.3f}"


def fit(text, size, fam, maxw=MAXW):
    """Grandezza che fa stare la riga nella larghezza utile (stima dalla larghezza media dei caratteri)."""
    k = FAM[fam][3]
    return int(min(size, maxw / max(1, len(text) * k)))


def fontcss(fam):
    f, w, s, _ = FAM[fam]
    return f"font-family:'{f}';font-weight:{w};font-style:{s}"


# ------------------------------------------------------------------ parole e tempi
voce_testo = spec["voice"]
parole_voce = spec["parole"]                       # [[token, inizio, fine], ...] dalla voce
sw = voce_testo.split()                            # parole del copione, come vanno scritte nei sottotitoli
toks, chi = [], []
for i, w in enumerate(sw):
    for t in tok(w):
        toks.append(t)
        chi.append(i)
m, _ = align(toks, [(p[0], p[1], p[2]) for p in parole_voce])
w_t = [None] * len(sw)
w_e = [None] * len(sw)
for j, i in enumerate(chi):
    if m[j] is not None:
        if w_t[i] is None:
            w_t[i] = parole_voce[m[j]][1]
        w_e[i] = parole_voce[m[j]][2]
for i in range(len(sw)):                           # parole non sentite: tra la precedente e la successiva
    if w_t[i] is None:
        prev = next((w_e[k] for k in range(i - 1, -1, -1) if w_e[k] is not None), 0.0)
        nxt = next((w_t[k] for k in range(i + 1, len(sw)) if w_t[k] is not None), prev + 0.3)
        w_t[i], w_e[i] = prev, max(prev + 0.05, min(nxt, prev + 0.4))
VOFF = 0.15                                        # la voce parte un attimo dopo il primo fotogramma
W_T = [t + VOFF for t in w_t]
W_E = [t + VOFF for t in w_e]
FINE_VOCE = max(W_E)


def norm(w):
    t = tok(w)
    return t[0] if t else ""


def cue_t(cue, dopo=0.0, lead=0.12):
    """Tempo di una parola-guida del copione: «parola» (la prima dopo «dopo») o [«parola», n] (la n-esima)."""
    if cue is None:
        return None
    word, n = (cue[0], cue[1]) if isinstance(cue, list) else (cue, None)
    k = norm(word)
    idx = [i for i, w in enumerate(sw) if norm(w) == k] or [i for i, w in enumerate(sw) if norm(w).startswith(k)]
    if not idx:
        raise SystemExit(f"parola-guida non trovata nel copione: {cue}")
    if n:
        i = idx[min(n, len(idx)) - 1]
    else:
        i = next((i for i in idx if W_T[i] >= dopo - 0.05), idx[0])
    return max(0.0, W_T[i] - lead)


# ------------------------------------------------------------------ materiali
for fam, f in (("Anton", "anton-latin-400-normal.woff2"), ("PFD900", "playfair-display-latin-900-normal.woff2"),
               ("PFD700i", "playfair-display-latin-700-italic.woff2"), ("PFD400i", "playfair-display-latin-400-italic.woff2"),
               ("Elite", "special-elite-latin-400-normal.woff2"), ("Courier", "courier-prime-latin-700-normal.woff2"),
               ("Caveat", "caveat-latin-700-normal.woff2")):
    shutil.copy(f"{VIP_FONTS}/{f}", f"{A}/fonts/{f}")
for f in ("BebasNeue-Regular.ttf", "InstrumentSerif-Regular.ttf", "InstrumentSerif-Italic.ttf"):
    shutil.copy(f"{QUIZ_FONTS}/{f}", f"{A}/fonts/{f}")
shutil.copy(GSAP, f"{A}/gsap.min.js")
FF = """@font-face{font-family:'Anton';src:url('assets/fonts/anton-latin-400-normal.woff2')}
@font-face{font-family:'Playfair Display';font-weight:900;src:url('assets/fonts/playfair-display-latin-900-normal.woff2')}
@font-face{font-family:'Playfair Display';font-weight:700;font-style:italic;src:url('assets/fonts/playfair-display-latin-700-italic.woff2')}
@font-face{font-family:'Playfair Display';font-weight:400;font-style:italic;src:url('assets/fonts/playfair-display-latin-400-italic.woff2')}
@font-face{font-family:'Special Elite';src:url('assets/fonts/special-elite-latin-400-normal.woff2')}
@font-face{font-family:'Courier Prime';font-weight:700;src:url('assets/fonts/courier-prime-latin-700-normal.woff2')}
@font-face{font-family:'Caveat';font-weight:700;src:url('assets/fonts/caveat-latin-700-normal.woff2')}
@font-face{font-family:'Bebas Neue';src:url('assets/fonts/BebasNeue-Regular.ttf')}
@font-face{font-family:'Instrument Serif';src:url('assets/fonts/InstrumentSerif-Regular.ttf')}
@font-face{font-family:'Instrument Serif';font-style:italic;src:url('assets/fonts/InstrumentSerif-Italic.ttf')}"""

# sfondo del tema (carta, tela, palco…) dal vecchio motore
sys.path.insert(0, "/home/claude/vip/v2")
try:
    import storia  # noqa: E402
    storia.make_ground(spec.get("theme", "storia"), 1080, 1920).save(f"{A}/img/fondo.jpg", quality=88)
except Exception as e:      # senza l'impianto dei VIP: tinta unita del tema
    print("fondo del tema non disponibile:", e)
    run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "color=c=0x%02x%02x%02x:s=1080x1920" % TH["base"], "-frames:v", "1", f"{A}/img/fondo.jpg"])
PICS = {}
for k, p in spec.get("pics", {}).items():
    base = re.sub(r"[^a-z0-9]+", "-", k.lower()).strip("-")
    src = p["file"] if os.path.isabs(p["file"]) else os.path.join(MAG, p["file"])
    shutil.copy(src, f"{A}/img/{base}.jpg")
    # versione scura e sfocata per i cartelli con foto (fatta una volta qui, non a ogni fotogramma)
    run(["ffmpeg", "-v", "error", "-y", "-i", src, "-vf", "scale=1200:-2,gblur=sigma=14,eq=brightness=-0.18:saturation=0.85",
         "-q:v", "3", f"{A}/img/{base}-scuro.jpg"])
    PICS[k] = {"src": f"assets/img/{base}.jpg", "scuro": f"assets/img/{base}-scuro.jpg", "credit": p.get("credit", "")}
shutil.copy(spec["voce_file"] if os.path.isabs(spec["voce_file"]) else os.path.join(MAG, spec["voce_file"]), f"{A}/audio/voce.mp3")
VDUR = dur(f"{A}/audio/voce.mp3")
if spec.get("music"):
    shutil.copy(spec["music"] if os.path.isabs(spec["music"]) else os.path.join(MAG, spec["music"]), f"{A}/audio/musica.mp3")
SFX = {"whoosh1": "vip-whoosh-01.mp3", "whoosh2": "vip-whoosh-02.mp3", "pop": "vip-pop-02.mp3", "tick": "vip-tick-01.mp3",
       "thud": "vip-thud-01.mp3", "ding": "vip-ding-01.mp3"}
for k, f in SFX.items():
    shutil.copy(f"{MAG}/effetti/{f}", f"{A}/audio/{f}")
AUD = []


def sfx(k, t, g):
    AUD.append((k, round(t, 3), g))


# ------------------------------------------------------------------ scaletta delle scene
beats = spec["beats"]
T0 = []
prev = 0.0
for i, b in enumerate(beats):
    t = 0.0 if i == 0 else cue_t(b.get("cue"), prev)
    if i and t < prev + 0.9:                       # mai due scene a meno di 0,9 s
        t = prev + 0.9
    T0.append(round(t, 3))
    prev = t
# la domanda finale non è letta dalla voce: arriva quando la voce ha finito, da sola sullo schermo, per 2,8 s
DOMANDA = 2.8 if spec.get("question") else 0.0
FINE = round(FINE_VOCE + 0.35 + DOMANDA, 3)        # coda corta dopo l'ultima parola (+ la domanda)
EC = 2.6 if FINE + 2.6 >= 50 else min(3.0, 50 - FINE)
TOTAL = round(FINE + EC, 3)
Q_T = round(FINE_VOCE + 0.3, 3) if spec.get("question") else None
T1 = T0[1:] + [round(Q_T + 0.5, 3) if Q_T else FINE]   # sotto la domanda l'ultima scena finisce: la copre il fondo della pagina
SOVRA = 0.4                                        # la scena dopo entra sopra questa


def scene(cid, d, css, body, js):
    return f"""<template>
  <style>
{FF}
#root{{position:absolute;inset:0;overflow:hidden;font-family:Inter,sans-serif;color:{CREAM}}}
#root .full{{position:absolute;inset:0}}
#root .full img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}}
#root .credit{{position:absolute;right:192px;bottom:822px;padding:4px 10px;border-radius:8px;background:#000000a0;font:500 28px/1.2 Inter;color:#FBF6EC;text-align:right;max-width:600px}}
#root .chip{{position:absolute;left:{CX}px;transform:translateX(-50%);padding:12px 22px;border-radius:999px;background:{CREAM};color:{INK};font:700 32px/1.15 Inter;white-space:nowrap;max-width:{MAXW}px;overflow:hidden;text-overflow:ellipsis;box-shadow:0 8px 24px #0006}}
#root .ctr{{position:absolute;left:{CX - MAXW // 2}px;width:{MAXW}px;text-align:center}}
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
{js}
      window.__timelines["{cid}"] = tl;
    }})();
  </script>
</template>
"""


def entrata(b, i):
    """Come entra la scena sopra la precedente: push (da destra), zoom, fade."""
    if i == 0:
        return ""
    k = b.get("in", "push")
    if k == "zoom":
        return 'tl.fromTo("#root", { opacity: 0, scale: 1.18 }, { opacity: 1, scale: 1, duration: 0.45, ease: "power3.out" }, 0);'
    if k == "fade":
        return 'tl.fromTo("#root", { opacity: 0 }, { opacity: 1, duration: 0.45, ease: "none" }, 0);'
    return 'tl.fromTo("#root", { x: 1080 }, { x: 0, duration: 0.42, ease: "power3.out" }, 0);'


def sfondo(b, scuro=True):
    """Fondo dei cartelli: la foto della scena, scura e sfocata, oppure il fondo del tema."""
    if b.get("pic") and str(b["pic"]) in PICS:
        p = PICS[str(b["pic"])]
        if b.get("sharp") or b.get("bg") == "sharp":
            return (f'<div class="full"><img src="{p["src"]}" alt="" style="filter:brightness(.55)"></div>'
                    f'<p class="credit">{esc(p["credit"])}</p>'), True
        return f'<div class="full"><img src="{p["scuro"]}" alt=""></div>', True
    return '<div class="full"><img src="assets/img/fondo.jpg" alt=""></div>', not CHIARO


def scuro_hex(h):
    h = h.lstrip("#")
    r_, g_, b_ = (int(h[n:n + 2], 16) / 255 for n in (0, 2, 4))
    return 0.2126 * r_ + 0.7152 * g_ + 0.0722 * b_ < 0.35


def colore(c, su_scuro):
    if c == "accent":
        return GOLD if su_scuro and scuro_hex(ACC) else ACC
    return CREAM if su_scuro else TH["ink"]


def pct(v):
    return f"{v * 100:.1f}%"


comps = {}
for i, b in enumerate(beats):
    t0, d = T0[i], round(T1[i] - T0[i] + (SOVRA if i < len(beats) - 1 else 0), 3)
    rel = lambda c, dopo=t0: max(0.05, cue_t(c, dopo) - t0) if c is not None else 0.15
    k = b["kind"]
    if k == "clip":
        k = "photo" if b.get("pic") else "kinetic"
        if k == "kinetic":
            b = dict(b, lines=[{"text": (b.get("tag") or "").upper(), "size": 90, "color": "ink"}])
    css, body, js = "", "", entrata(b, i)
    if i:
        sfx("whoosh1" if i % 2 else "whoosh2", t0, -16)
    if k == "photo":
        p = PICS[str(b["pic"])]
        z = b.get("zoom", [1.0, 1.1])
        fr, to = b.get("from", [0.5, 0.5]), b.get("to", b.get("from", [0.5, 0.5]))
        ty = min(940, max(560, b.get("tag_y", 560)))
        body = (f'<div class="full"><img id="ph" src="{p["src"]}" alt="" style="object-position:{pct(fr[0])} {pct(fr[1])}"></div>'
                f'<div class="full" style="background:linear-gradient(#0000 55%,#00000066)"></div>'
                f'<p class="credit">{esc(p["credit"])}</p>' + (f'<p class="chip" id="tag" style="top:{ty}px">{esc(b["tag"])}</p>' if b.get("tag") else ""))
        js += (f'\ntl.fromTo("#ph", {{ scale: {z[0]}, objectPosition: "{pct(fr[0])} {pct(fr[1])}" }}, '
               f'{{ scale: {z[1]}, objectPosition: "{pct(to[0])} {pct(to[1])}", duration: {r(d)}, ease: "none" }}, 0);')
        if b.get("tag"):
            js += '\ntl.fromTo("#tag", { opacity: 0, y: 24 }, { opacity: 1, y: 0, duration: 0.4, ease: "power3.out" }, 0.45);'
    elif k == "kinetic":
        bg, su_scuro = sfondo(b)
        lines = b.get("lines", [])
        sizes = [fit(ln["text"], ln.get("size", 100), TH["display"]) for ln in lines]
        tot = sum(s * 1.08 for s in sizes) + 22 * (len(lines) - 1)
        y = 768 - tot / 2
        body = bg
        for n, (ln, s) in enumerate(zip(lines, sizes)):
            body += (f'<p class="ctr kn" id="l{n}" style="top:{y:.0f}px;{fontcss(TH["display"])};font-size:{s}px;line-height:1.08;'
                     f'color:{colore(ln.get("color", "ink"), su_scuro)}">{esc(ln["text"])}</p>')
            y += s * 1.08 + 22
            tt = 0.2 if n == 0 else rel(ln.get("cue"))
            js += f'\ntl.fromTo("#l{n}", {{ opacity: 0, y: 46 }}, {{ opacity: 1, y: 0, duration: 0.45, ease: "power3.out" }}, {r(tt)});'
        css = "#root .kn{text-shadow:0 4px 24px #0005;text-wrap:balance}"
    elif k == "quote":
        bg, su_scuro = sfondo(b)
        words = b["text"].split()
        s = min(b.get("size", 90), 96)
        if len(b["text"]) > 60:
            s = min(s, 78)
        fam = TH["quote"]
        # citazione e autore in una colonna: l'autore segue il testo e resta sopra i sottotitoli
        body = bg + f'<div class="ctr" style="top:470px"><p class="qt" id="qt" style="margin:0;{fontcss(fam)};font-size:{s}px;line-height:1.18;color:{colore("ink", su_scuro)}">'
        body += " ".join(f'<span id="w{n}">{esc(w)}</span>' for n, w in enumerate(words)) + "</p>"
        if b.get("who"):
            body += f'<p id="who" style="margin:34px 0 0;{fontcss("pf_bi")};font-size:40px;color:{colore("accent", su_scuro)}">{esc(b["who"])}</p>'
        body += "</div>"
        css = "#root .qt{text-wrap:balance;text-shadow:0 4px 24px #0006}"
        if b.get("sync"):
            start = cue_t(b.get("cue"), t0, lead=0) if b.get("cue") is not None else t0
            i0 = min(range(len(W_T)), key=lambda q: abs(W_T[q] - start))
            for n in range(len(words)):
                tt = (W_T[i0 + n] if i0 + n < len(W_T) else W_T[-1]) - t0
                js += f'\ntl.fromTo("#w{n}", {{ opacity: 0.12 }}, {{ opacity: 1, duration: 0.18 }}, {r(max(0.05, tt))});'
        else:
            js += '\ntl.fromTo("#qt", { opacity: 0, y: 40 }, { opacity: 1, y: 0, duration: 0.5, ease: "power3.out" }, 0.2);'
        if b.get("who"):
            js += '\ntl.fromTo("#who", { opacity: 0 }, { opacity: 1, duration: 0.5 }, 0.6);'
    elif k == "counter":
        bg, su_scuro = sfondo(b)
        a_, z_ = b.get("from", 0), b.get("to", 10)
        fmt = b.get("fmt", "{n}")
        dc, tc = b.get("count", 1.3), b.get("delay", 0.3)
        big = fit(fmt.replace("{n}", str(z_)), 300, "anton")
        body = bg
        if b.get("above"):
            body += f'<p class="ctr" id="ab" style="top:{430}px;{fontcss("pf_black")};font-size:{fit(b["above"], 70, "pf_black")}px;color:{colore("ink", su_scuro)}">{esc(b["above"])}</p>'
        body += f'<p class="ctr" id="nn" style="top:540px;{fontcss("anton")};font-size:{big}px;line-height:1;color:{ACC}">{esc(fmt.replace("{n}", str(a_)))}</p>'
        if b.get("below"):
            body += f'<p class="ctr" id="be" style="top:{560 + big * 1.05:.0f}px;{fontcss("pf_black")};font-size:{fit(b["below"], 64, "pf_black")}px;color:{colore("ink", su_scuro)}">{esc(b["below"])}</p>'
        js += (f'\nconst cn = {{ v: {a_} }}; const el = document.querySelector("#nn"); const F = {json.dumps(fmt)};'
               f'\ntl.to(cn, {{ v: {z_}, duration: {dc}, ease: "power3.out", onUpdate: () => {{ el.textContent = F.replace("{{n}}", Math.round(cn.v).toLocaleString("it-IT")); }} }}, {tc});'
               f'\ntl.fromTo("#nn", {{ scale: 0.6, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.35, ease: "back.out(1.7)" }}, 0.1);')
        for q in ("ab", "be"):
            js += f'\nif (document.querySelector("#{q}")) tl.fromTo("#{q}", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.45 }}, 0.3);'
        n_t = max(1, int(dc / 0.08))
        for q in range(n_t):
            sfx("tick", t0 + tc + q * 0.08, -16)
        sfx("thud", t0 + tc + dc, -8)
    elif k == "icon":
        bg, su_scuro = sfondo(b)
        svg = ""
        fi = f"{ICONS}/{b.get('icon', 'star')}.svg"
        if os.path.exists(fi):
            svg = open(fi).read()
            svg = re.sub(r'width="\d+"', 'width="200"', re.sub(r'height="\d+"', 'height="200"', svg, count=1), count=1).replace('stroke-width="2"', 'stroke-width="1.6"')
        tf = fit(b.get("text", ""), 92, TH["display"])
        body = bg + (f'<div id="ic" style="position:absolute;left:{CX - 170}px;top:330px;width:340px;height:340px;border-radius:50%;'
                     f'background:{ACC};color:{CREAM};display:grid;place-items:center;box-shadow:0 20px 60px #0005">{svg}</div>'
                     f'<p class="ctr" id="it" style="top:730px;{fontcss(TH["display"])};font-size:{tf}px;line-height:1.08;color:{colore("ink", su_scuro)}">{esc(b.get("text", ""))}</p>')
        if b.get("small"):
            body += f'<p class="ctr" id="is" style="top:{760 + tf * 1.1 * (1 + (len(b.get("text", "")) * FAM[TH["display"]][3] * tf > MAXW)):.0f}px;{fontcss("pf_i")};font-size:44px;line-height:1.2;color:{colore("ink", su_scuro)}">{esc(b["small"])}</p>'
        js += ('\ntl.fromTo("#ic", { scale: 0.3, opacity: 0, rotation: -12 }, { scale: 1, opacity: 1, rotation: 0, duration: 0.5, ease: "back.out(1.8)" }, 0.12);'
               '\ntl.fromTo("#it", { opacity: 0, y: 40 }, { opacity: 1, y: 0, duration: 0.45, ease: "power3.out" }, 0.35);'
               '\nif (document.querySelector("#is")) tl.fromTo("#is", { opacity: 0 }, { opacity: 1, duration: 0.5 }, 0.7);')
        sfx("pop", t0 + 0.15, -12)
    elif k == "checklist":
        bg, su_scuro = sfondo(b)
        hs = fit(b.get("head", ""), b.get("head_size", 110), TH["display"])
        body = bg + f'<p class="ctr" id="hd" style="top:360px;{fontcss(TH["display"])};font-size:{hs}px;line-height:1.05;color:{ACC}">{esc(b.get("head", ""))}</p>'
        y = 380 + hs * 1.3
        for n, it in enumerate(b.get("items", [])):
            body += (f'<div id="ck{n}" style="position:absolute;left:{CX - MAXW // 2}px;width:{MAXW}px;top:{y:.0f}px;display:flex;gap:26px;align-items:center">'
                     f'<i style="flex:none;width:66px;height:66px;border-radius:14px;background:{ACC};color:{CREAM};display:grid;place-items:center;font:900 46px/1 Inter">✓</i>'
                     f'<span style="{fontcss(TH["display"])};font-size:{fit(it["text"], 64, TH["display"], MAXW - 100)}px;color:{colore("ink", su_scuro)}">{esc(it["text"])}</span></div>')
            y += 112
            tt = 0.3 if n == 0 and it.get("cue") is None else rel(it.get("cue"))
            js += f'\ntl.fromTo("#ck{n}", {{ opacity: 0, x: -60 }}, {{ opacity: 1, x: 0, duration: 0.4, ease: "power3.out" }}, {r(tt)});'
            sfx("pop", t0 + tt, -14)
        js += '\ntl.fromTo("#hd", { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.45 }, 0.1);'
    elif k in ("print", "duo"):
        body = '<div class="full"><img src="assets/img/fondo.jpg" alt=""></div>'
        items = [{"pic": b["pic"], "name": b.get("caption")}] if k == "print" else b.get("pics", [])
        n_it = len(items)
        wpx = min(b.get("w", 520), 520) if n_it == 1 else 360   # la stampa finisce sopra i 1000 px: credito e sottotitoli restano liberi
        for n, it in enumerate(items):
            p = PICS[str(it["pic"])]
            x = CX - wpx / 2 if n_it == 1 else CX - wpx - 20 + n * (wpx + 40)
            ang = b.get("angle", -2) if n_it == 1 else (-3 if n == 0 else 3)
            body += (f'<figure id="pr{n}" style="position:absolute;left:{x:.0f}px;top:{330 if n_it == 1 else 470}px;width:{wpx:.0f}px;margin:0;padding:16px 16px 0;background:#F7F1E8;'
                     f'box-shadow:0 24px 60px #0007;transform:rotate({ang}deg)"><img src="{p["src"]}" alt="" style="width:100%;height:{wpx * (0.95 if n_it == 1 else 1.18):.0f}px;object-fit:cover;display:block">'
                     f'<figcaption style="{fontcss("caveat")};font-size:44px;line-height:1.1;color:{INK};text-align:center;padding:10px 4px 14px">{esc(it.get("name") or "")}</figcaption></figure>'
                     f'<p class="credit" style="bottom:{822 + 44 * n}px">{esc(p["credit"])}</p>')
            tt = 0.15 if n == 0 or it.get("cue") is None else rel(it.get("cue"))
            js += f'\ntl.fromTo("#pr{n}", {{ opacity: 0, y: 120, rotation: {ang * 3} }}, {{ opacity: 1, y: 0, rotation: {ang}, duration: 0.55, ease: "power3.out" }}, {r(tt)});'
    elif k == "map":
        mi = b["map_img"]
        Wm, Hm = mi["w"], mi["h"]
        px, py = mi["pin"]
        k0 = max(1.45 * 1080 / Wm, 1920 / Hm * 1.02)
        k1 = max(k0 * 1.25, 2.4 * 1080 / Wm)
        body = (f'<div id="mw" style="position:absolute;left:{540 - px:.0f}px;top:{940 - py:.0f}px;width:{Wm}px;height:{Hm}px;transform-origin:{px}px {py}px">'
                f'<img src="{mi["file"]}" alt="" style="width:100%;height:100%;display:block"></div>'
                f'<p class="credit">Mappa © OpenStreetMap</p>')
        if b.get("pin", True) is False:
            body += f'<p class="chip" id="mc" style="top:740px">{esc(b.get("label", ""))}</p>'
        else:
            body += (f'<i id="pin" style="position:absolute;left:520px;top:920px;width:40px;height:40px;border-radius:50%;background:{GOLD};border:5px solid {INK}"></i>'
                     f'<i id="rip" style="position:absolute;left:490px;top:890px;width:100px;height:100px;border-radius:50%;border:6px solid {GOLD}"></i>'
                     f'<p class="chip" id="mc" style="top:800px">{esc(b.get("label", ""))}</p>')
            js += ('\ntl.fromTo("#pin", { y: -260, opacity: 0 }, { y: 0, opacity: 1, duration: 0.45, ease: "bounce.out" }, 0.35);'
                   f'\ntl.fromTo("#rip", {{ scale: 0.3, opacity: 0.9 }}, {{ scale: 1.6, opacity: 0, duration: 1.4, repeat: {max(0, int(d / 1.4))}, ease: "power1.out" }}, 0.8);')
        js += (f'\ntl.fromTo("#mw", {{ scale: {k0:.3f} }}, {{ scale: {k1:.3f}, duration: {r(min(d, 1.8))}, ease: "power2.inOut" }}, 0);'
               f'\ntl.to("#mw", {{ scale: {k1 * 1.04:.3f}, duration: {r(max(0.1, d - 1.8))}, ease: "none" }}, {r(min(d, 1.8))});'
               '\ntl.fromTo("#mc", { opacity: 0, y: 24 }, { opacity: 1, y: 0, duration: 0.4, ease: "power3.out" }, 0.7);')
        sfx("pop", t0 + 0.6, -10)
    elif k == "route":
        mi = b["map_img"]
        Wm, Hm = mi["w"], mi["h"]
        xs, ys = [p[0] for p in mi["stops"]], [p[1] for p in mi["stops"]]
        # le tappe stanno tra 430 e 1000 px in verticale e tra 200 e 860 in orizzontale: sopra i sottotitoli e il credito
        serve = max((max(xs) - min(xs)) * 1080 / 620, (max(ys) - min(ys)) * 1080 / 540, Wm * 0.25)
        cx_, cy_ = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
        pannello = serve > min(Wm, Hm * 1080 / 1920)      # viaggio troppo lungo per la mappa a tutto schermo: mappa più piccola, su fondo
        cw = serve if pannello else min(serve, Wm, Hm * 1080 / 1920)
        kk = 1080 / cw
        if not pannello:
            cx_ = min(max(cx_, cw / 2), Wm - cw / 2)
            cy_ = min(max(cy_, 715 / kk), Hm - 1205 / kk)
        sx = lambda x: 540 + (x - cx_) * kk
        sy = lambda y: 715 + (y - cy_) * kk
        paths = ""
        for n, pth in enumerate(mi["paths"]):
            pts = " ".join(f"{sx(x):.1f},{sy(y):.1f}" for x, y in pth)
            paths += f'<polyline id="pa{n}" points="{pts}" fill="none" stroke="{GOLD}" stroke-width="10" stroke-linecap="round" stroke-dasharray="4000" stroke-dashoffset="4000"/>'
        body = (('<div class="full"><img src="assets/img/fondo.jpg" alt=""></div>' if pannello else '') +
                f'<div style="position:absolute;left:{540 - cx_ * kk:.0f}px;top:{715 - cy_ * kk:.0f}px;width:{Wm * kk:.0f}px;height:{Hm * kk:.0f}px'
                + (';border-radius:18px;overflow:hidden;box-shadow:0 20px 60px #0008' if pannello else '') + '">'
                f'<img src="{mi["file"]}" alt="" style="width:100%;height:100%;display:block"></div>'
                f'<svg width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;inset:0">{paths}</svg>'
                f'<p class="credit">Mappa: Natural Earth</p>')
        arr = [0.3] + [rel(s_.get("cue")) for s_ in b["stops"][1:]]
        messi = []                                        # cartellini già messi: uno vicino all'altro va sotto il punto
        for n, (s_, (x, y)) in enumerate(zip(b["stops"], mi["stops"])):
            X, Y = min(860, max(200, sx(x))), min(1000, max(430, sy(y)))
            ty_ = Y - 84
            if any(abs(ty_ - t_) < 52 and abs(X - x_) < 380 for x_, t_ in messi):
                ty_ = Y + 30
            messi.append((X, ty_))
            body += (f'<i id="sd{n}" style="position:absolute;left:{X - 16:.0f}px;top:{Y - 16:.0f}px;width:32px;height:32px;border-radius:50%;background:{GOLD};border:5px solid {INK}"></i>'
                     f'<p class="chip" id="sc{n}" style="top:{ty_:.0f}px;left:{X:.0f}px;font-size:30px">{esc(s_["label"])}</p>')
            js += (f'\ntl.fromTo("#sd{n}", {{ scale: 0 }}, {{ scale: 1, duration: 0.3, ease: "back.out(2)" }}, {r(arr[n])});'
                   f'\ntl.fromTo("#sc{n}", {{ opacity: 0, y: 16 }}, {{ opacity: 1, y: 0, duration: 0.3 }}, {r(arr[n] + 0.1)});')
            sfx("pop", t0 + arr[n], -10)
            if n:
                js += f'\ntl.to("#pa{n - 1}", {{ attr: {{ "stroke-dashoffset": 0 }}, duration: {r(max(0.4, arr[n] - arr[n - 1]))}, ease: "power1.inOut" }}, {r(arr[n - 1] + 0.1)});'
    else:
        raise SystemExit(f"scena non gestita: {k}")
    comps[f"s{i:02d}"] = scene(f"s{i:02d}", d, css, body, js)

# ------------------------------------------------------------------ livelli sopra le scene
# sottotitoli: righe di al massimo 30 caratteri, due righe per volta, la parola detta in oro; niente sotto le citazioni lette
muti = set()
for i, b in enumerate(beats):
    if b["kind"] == "quote" and b.get("sync"):
        for q in range(len(sw)):
            if T0[i] <= W_T[q] < T1[i]:
                muti.add(q)
if spec.get("hook"):
    muti |= {q for q in range(len(sw)) if W_T[q] < 2.8}
righe_all, riga, lun = [], [], 0          # righe di al massimo 30 caratteri; si va a capo anche a fine frase e nelle pause
for q, w in enumerate(sw):
    if q in muti:
        if riga:
            righe_all.append(riga)
        riga, lun = [], 0
        righe_all.append(None)               # niente sottotitoli sotto la citazione
        continue
    if riga and (lun + len(w) + 1 > 30 or W_T[q] - W_E[riga[-1]] > 0.6):
        righe_all.append(riga)
        riga, lun = [], 0
    riga.append(q)
    lun += len(w) + 1
    if re.search(r"[.?!:;»]$", w):
        righe_all.append(riga)
        righe_all.append(None)               # dopo un punto si ricomincia da un gruppo nuovo
        riga, lun = [], 0
if riga:
    righe_all.append(riga)
gruppi, cur = [], []
for rg in righe_all:
    if rg is None:
        if cur:
            gruppi.append(cur)
        cur = []
        continue
    cur.append(rg)
    if len(cur) == 2:
        gruppi.append(cur)
        cur = []
if cur:
    gruppi.append(cur)
sub_body, sub_js = "", ""
for g, righe in enumerate(gruppi):
    ws = [q for rg in righe for q in rg]
    html = "".join('<span class="rg">' + " ".join(f'<b id="sw{q}">{esc(sw[q])}</b>' for q in rg) + "</span>" for rg in righe)
    a_, z_ = W_T[ws[0]] - 0.05, (W_T[gruppi[g + 1][0][0]] - 0.05 if g + 1 < len(gruppi) else W_E[ws[-1]] + 0.4)
    z_ = min(z_, W_E[ws[-1]] + 0.9, FINE - DOMANDA if DOMANDA else FINE)
    sub_body += f'<div class="sb" id="g{g}">{html}</div>'
    sub_js += f'\ntl.set("#g{g}", {{ opacity: 1 }}, {r(a_)}); tl.set("#g{g}", {{ opacity: 0 }}, {r(z_)});'
    for q in ws:
        sub_js += f'\ntl.set("#sw{q}", {{ color: "{GOLD}" }}, {r(W_T[q])}); tl.set("#sw{q}", {{ color: "{CREAM}" }}, {r(W_E[q] + 0.05)});'
comps["sottotitoli"] = scene("sottotitoli", FINE, f"""
#root .sb{{position:absolute;left:{CX - MAXW // 2}px;width:{MAXW}px;bottom:{1920 - 1236}px;display:flex;flex-direction:column;align-items:center;gap:8px;opacity:0}}
#root .rg{{display:inline-block;padding:6px 16px 8px;border-radius:14px;background:#0A0E16B0;font:600 44px/1.18 Inter;color:{CREAM};white-space:nowrap}}
#root .rg b{{font-weight:600}}
""", sub_body, sub_js)

# etichetta della rubrica, cartellino del nome, aggancio, domanda finale
nc_t = cue_t(spec.get("namecard", {}).get("cue")) if spec.get("namecard", {}).get("cue") else None
hook = spec.get("hook")
qst = spec.get("question")
q_t = Q_T
sopra_body = (f'<p id="tg" style="position:absolute;left:120px;top:296px;margin:0;display:flex;align-items:center;gap:14px;padding:10px 18px;'
              f'border-radius:14px;background:#0A0E16B8;font:700 26px/1 Inter;letter-spacing:.12em;text-transform:uppercase;color:{CREAM};'
              f'white-space:nowrap" data-layout-ignore>'
              f'<i style="width:20px;height:20px;border-radius:5px;background:{GOLD}"></i>I VIP del quartiere'
              f'<span style="font-weight:600;letter-spacing:.08em;opacity:.85">· {esc(spec["pagina"])}</span></p>')
sopra_js = '\ntl.fromTo("#tg", { opacity: 0 }, { opacity: 1, duration: 0.4 }, 0.2);'
if nc_t is not None:
    nm = spec.get("display_name") or spec.get("name", "")
    sopra_body += (f'<div id="nc" style="position:absolute;left:{CX - 380}px;width:760px;top:300px;padding:22px 28px 24px;border-radius:22px;background:{CREAM};'
                   f'color:{INK};box-shadow:0 20px 60px #0007;text-align:center">'
                   f'<p style="margin:0;font:400 {fit(nm.upper(), 92, "anton", 700)}px/1.02 Anton;letter-spacing:.02em">{esc(nm.upper())}</p>'
                   f'<p style="margin:8px 0 0;font:600 30px/1.25 Inter;color:#4A515C">{esc(spec.get("sub", ""))}</p></div>')
    sopra_js += (f'\ntl.fromTo("#nc", {{ opacity: 0, scale: 0.8 }}, {{ opacity: 1, scale: 1, duration: 0.45, ease: "back.out(1.6)" }}, {r(nc_t + 0.1)});'
                 f'\ntl.to("#nc", {{ opacity: 0, y: -30, duration: 0.4 }}, {r(nc_t + 3.4)});'
                 f'\ntl.to("#tg", {{ opacity: 0, duration: 0.2 }}, {r(nc_t)}); tl.to("#tg", {{ opacity: 1, duration: 0.3 }}, {r(nc_t + 3.6)});')
if hook:
    # in basso, al posto dei sottotitoli (muti per 2,8 s): così non copre il testo della prima scena
    sopra_body += (f'<p class="ctr" id="hk" style="top:auto;bottom:{1920 - 1236}px;padding:22px 26px;border-radius:24px;background:#0B0B0BD0;box-shadow:inset 0 0 0 4px {CREAM};'
                   f'font:800 52px/1.2 Inter;color:{CREAM}">{esc(hook["text"])}</p>')
    sopra_js += ('\ntl.fromTo("#hk", { opacity: 0, y: 40 }, { opacity: 1, y: 0, duration: 0.45, ease: "power3.out" }, 0.25);'
                 '\ntl.to("#hk", { opacity: 0, duration: 0.35 }, 2.8);')
if qst:
    sopra_body += (f'<div id="qs" style="position:absolute;inset:0;opacity:0;background:radial-gradient(circle,#ffffff1c 0 6px,#0000 7px) 0 0/44px 44px,'
                   f'radial-gradient(circle,#00000022 0 9px,#0000 10px) 22px 22px/44px 44px,{spec["color"]}"></div>'
                   f'<div id="qq" style="position:absolute;left:{CX - 380}px;width:760px;top:560px;padding:30px 32px 32px;'
                   f'border-radius:26px;background:{CREAM};color:{INK};box-shadow:0 20px 60px #0007;text-align:center">'
                   f'<p style="margin:0;font:700 60px/1.15 \'Playfair Display\';font-weight:900;text-wrap:balance">{esc(qst["text"])}</p>'
                   f'<p style="display:inline-block;margin:22px 0 0;padding:8px 18px;border-radius:12px;background:{GOLD};font:700 34px/1.2 Inter">'
                   f'Scrivilo nei commenti <span id="qa" style="display:inline-block">↓</span></p></div>')
    giri = max(1, int((DOMANDA - 1.0) / 0.45))
    sopra_js += (f'\ntl.to("#tg", {{ opacity: 0, duration: 0.25 }}, {r(q_t)});'
                 f'\ntl.to("#qs", {{ opacity: 1, duration: 0.35 }}, {r(q_t)});'
                 f'\ntl.fromTo("#qq", {{ opacity: 0, y: 50, scale: 0.94 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.5, ease: "back.out(1.4)" }}, {r(q_t + 0.1)});'
                 f'\ntl.to("#qa", {{ y: 10, duration: 0.45, ease: "sine.inOut", yoyo: true, repeat: {giri} }}, {r(q_t + 0.6)});')
    sfx("ding", q_t + 0.2, -14)
comps["sopra"] = scene("sopra", FINE, "", sopra_body, sopra_js)

# cartello finale (senza la riga dell'IA)
comps["fine"] = scene("fine", EC, f"""
#root .fn-bg{{position:absolute;inset:0;background:{spec['color']}}}
#root .fn-bg::before{{content:"";position:absolute;inset:0;background:radial-gradient(circle,#ffffff1c 0 6px,#0000 7px) 0 0/44px 44px,radial-gradient(circle,#00000022 0 9px,#0000 10px) 22px 22px/44px 44px}}
#root .fn-zone{{top:470px;font:400 {fit(spec['pagina'].upper(), 172, 'anton', 760)}px/1 'Bebas Neue';letter-spacing:.04em;white-space:nowrap}}
#root .fn-dv{{top:650px;font:italic 400 116px/1 'Instrument Serif';color:{GOLD}}}
#root .fn-rule{{position:absolute;left:{CX - 120}px;width:240px;top:805px;height:3px;background:#FBF6EC80}}
#root .fn-rub{{top:845px;font:600 44px/1 Inter;letter-spacing:.06em}}
#root .fn-src{{top:960px;font:500 28px/1.45 Inter;color:#FBF6ECcc}}
""", f"""
    <div class="fn-bg"></div>
    <p class="ctr fn-zone" id="fz">{esc(spec['pagina'].upper())}</p>
    <p class="ctr fn-dv" id="fd">da vicino</p>
    <i class="fn-rule" id="fr"></i>
    <p class="ctr fn-rub" id="fb">I VIP del quartiere</p>
    <p class="ctr fn-src" id="fs">{esc(spec.get('sources_line', 'Fonti in didascalia'))}</p>
""", """
tl.fromTo("#root", { opacity: 0 }, { opacity: 1, duration: 0.35 }, 0);
tl.fromTo("#fz", { opacity: 0, y: 40 }, { opacity: 1, y: 0, duration: 0.4, ease: "power3.out" }, 0.05);
tl.fromTo("#fd", { opacity: 0, y: 40 }, { opacity: 1, y: 0, duration: 0.4, ease: "power3.out" }, 0.1);
tl.fromTo("#fr", { opacity: 0, scaleX: 0 }, { opacity: 1, scaleX: 1, duration: 0.35 }, 0.15);
tl.fromTo("#fb", { opacity: 0 }, { opacity: 1, duration: 0.35 }, 0.15);
tl.fromTo("#fs", { opacity: 0 }, { opacity: 1, duration: 0.35 }, 0.2);
""")
sfx("whoosh2", FINE, -14)

# Formato 2027 (revisione delle rubriche, approvata da Riccardo il 23/12): invito a seguire la pagina tra 8 e 13 s,
# in alto sopra l'etichetta, mai insieme al cartellino del nome. Si accende con VIP_2027=1 o "formato_2027" nella scheda.
NUOVO = bool(spec.get("formato_2027")) or os.environ.get("VIP_2027") == "1"
T_SEGUI = None
if NUOVO:
    HANDLE = {"prati": "@pratidavicino", "triestesalario": "@triestesalariodavicino", "montesacro": "@montesacrodavicino",
              "pietralata": "@pietralatadavicino", "centocelle": "@centocelledavicino", "torreangela": "@torreangeladavicino",
              "cinecitta": "@cinecittadavicino", "garbatella": "@garbatelladavicino", "torrino": "@torrinodavicino",
              "ostia": "@ostiadavicino", "marconi": "@marconidavicino", "monteverde": "@monteverde.davicino",
              "aurelio": "@aureliodavicino", "primavalle": "@primavalledavicino", "cassia": "@cassiadavicino"}
    import unicodedata
    chiave = re.sub(r"[^a-z]", "", unicodedata.normalize("NFKD", spec["pagina"].lower()).encode("ascii", "ignore").decode())
    handle = spec.get("handle") or HANDLE.get(chiave, "@quartierinews")
    occupato = [(nc_t - 0.3, nc_t + 4.0)] if nc_t is not None else []
    T_SEGUI = next((t / 2 for t in range(16, 27) if all(not (a_ < t / 2 + 4.6 and t / 2 < b_) for a_, b_ in occupato)), 8.5)
    comps["segui"] = scene("segui", 4.6, f"""
#root .sg2{{position:absolute;left:66px;top:96px;display:flex;align-items:center;gap:20px;padding:14px 34px 16px 16px;border-radius:999px;background:#0A0E16EE;box-shadow:inset 0 0 0 3px #ffffff60,0 14px 40px #0009}}
#root .sg2 i{{flex:none;width:84px;height:84px;border-radius:50%;background:{spec['color']};box-shadow:inset 0 0 0 5px #FBF6EC66;display:grid;place-items:center;font:700 58px/1 Inter;color:#FBF6EC;font-style:normal}}
#root .sg2 b{{display:block;font:800 40px/1.1 Inter;color:#FBF6EC;white-space:nowrap}}
#root .sg2 span{{display:block;margin-top:6px;font:italic 400 36px/1.1 "Instrument Serif";color:#F2C14E;white-space:nowrap}}
""", f"""
    <div class="sg2" id="sg2"><i>+</i><div><b>Segui {esc(handle)}</b><span>le persone del tuo quartiere</span></div></div>
""", """
      tl.fromTo("#sg2", { opacity: 0, x: -40 }, { opacity: 1, x: 0, duration: 0.4, ease: "power3.out" }, 0);
      tl.to("#sg2", { opacity: 0, duration: 0.3 }, 4.3);
""")
    sfx("ding", T_SEGUI, -16)

for k, html in comps.items():
    open(f"{HF}/compositions/{k}.html", "w").write(html)

# ------------------------------------------------------------------ index.html: scene, livelli, audio
hosts = ""
for i in range(len(beats)):
    a, d = T0[i], round(T1[i] - T0[i] + (SOVRA if i < len(beats) - 1 else 0), 3)
    hosts += (f'      <div id="s{i:02d}" class="clip" data-composition-id="s{i:02d}" data-composition-src="compositions/s{i:02d}.html" '
              f'data-start="{a}" data-duration="{d}" data-track-index="{1 + i % 2}" data-track-kind="graphics" style="z-index:{1 + i}"></div>\n')
hosts += (f'      <div id="sottotitoli" class="clip" data-composition-id="sottotitoli" data-composition-src="compositions/sottotitoli.html" '
          f'data-start="0" data-duration="{FINE}" data-track-index="3" data-track-kind="graphics" style="z-index:60"></div>\n'
          f'      <div id="sopra" class="clip" data-composition-id="sopra" data-composition-src="compositions/sopra.html" '
          f'data-start="0" data-duration="{FINE}" data-track-index="4" data-track-kind="graphics" style="z-index:70"></div>\n'
          f'      <div id="fine" class="clip" data-composition-id="fine" data-composition-src="compositions/fine.html" '
          f'data-start="{FINE}" data-duration="{EC}" data-track-index="5" data-track-kind="graphics" style="z-index:80"></div>\n')
if T_SEGUI is not None:
    hosts += (f'      <div id="segui" class="clip" data-composition-id="segui" data-composition-src="compositions/segui.html" '
              f'data-start="{T_SEGUI}" data-duration="4.6" data-track-index="6" data-track-kind="graphics" style="z-index:75"></div>\n')
vg = min(3.98, db(-16 - lufs(f"{A}/audio/voce.mp3")))
audio = f'      <audio id="voce" class="clip" src="assets/audio/voce.mp3" data-start="{VOFF}" data-duration="{min(VDUR, TOTAL - VOFF):.3f}" data-track-index="10" data-volume="{vg:.3f}"></audio>\n'
SFXV = {k: min(3.98, db(-3 - peak(f"{A}/audio/{f}"))) for k, f in SFX.items()}
lanes = []
for n, (k, t, g) in enumerate(sorted(AUD, key=lambda e: e[1])):
    f = SFX[k]
    d = min(dur(f"{A}/audio/{f}"), TOTAL - t)
    if d <= 0.05:
        continue
    lane = 11
    while any(l == lane and not (t >= b_ or t + d <= a_) for l, a_, b_ in lanes):
        lane += 1
    lanes.append((lane, t, t + d))
    audio += (f'      <audio id="fx-{n:03d}" class="clip" src="assets/audio/{f}" data-start="{t}" data-duration="{d:.3f}" '
              f'data-track-index="{lane}" data-volume="{min(3.98, SFXV[k] * db(g)):.3f}"></audio>\n')
if spec.get("music"):
    mus0 = 0.0
    mbase = min(3.98, db(-16 - lufs(f"{A}/audio/musica.mp3")))
    step = 0.05
    nn = int(TOTAL / step) + 1
    act = [0] * nn
    for q in range(len(sw)):
        for x in range(max(0, int((W_T[q] - 0.2) / step)), min(nn, int((W_E[q] + 0.2) / step) + 1)):
            act[x] = 1
    env = [(-6.0 if x * step >= FINE else (-17.0 if act[x] else -9.0)) for x in range(nn)]
    pts, prev_g = [], None
    for x, g in enumerate(env):
        if g != prev_g:
            t = x * step - mus0
            if prev_g is not None and t > 0.25:
                pts.append({"t": round(t - 0.25, 3), "v": round(db(prev_g), 4)})
            pts.append({"t": round(max(0, t), 3), "v": round(db(g), 4)})
            prev_g = g
    lane_m = json.dumps({"version": 1, "lanes": [{"target": "volume", "points": pts}]})
    mdur = min(dur(f"{A}/audio/musica.mp3"), TOTAL - mus0)
    audio += (f'      <audio id="musica" class="clip" src="assets/audio/musica.mp3" data-start="{mus0}" data-duration="{mdur:.3f}" data-track-index="40" '
              f'data-volume="{mbase:.3f}" data-fade-in="0.6" data-fade-out="1.6" data-automation=\'{lane_m}\'></audio>\n')
open(f"{HF}/index.html", "w").write(f"""<!doctype html>
<html lang="it" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <title>I VIP del quartiere · {esc(spec.get('display_name', spec['id']))}</title>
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
scal = {"durata": TOTAL, "fine_voce": round(FINE_VOCE, 2), "scene": {f"s{i:02d} {b['kind']}": [T0[i], round(T1[i], 2)] for i, b in enumerate(beats)},
        "nome_in_scena": round(nc_t, 2) if nc_t is not None else None}
json.dump(scal, open(f"{HF}/scaletta.json", "w"), ensure_ascii=False, indent=1)
print(json.dumps(scal, ensure_ascii=False))
