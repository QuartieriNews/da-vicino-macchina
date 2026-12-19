"""Dipinto qui su HyperFrames: il quadro che nasce (video di quadro.py), poi il museo, il cartellino e il confronto con
la foto, con tutte le scritte in HTML perché `hyperframes check` ne controlli la zona sicura.

  python3 crea_hf_dipinto.py <scheda.json> <cartella di quadro.py> <cartella del progetto HyperFrames>

Tempi (24 s, come il vecchio dq.py): 0–14 s il quadro si compone; 14–15,2 s va al museo (cornice sulla parete);
15,2–19,8 s il cartellino «alla maniera di …» con luogo, notizia e crediti, alla destra del quadro; 19,7–20,2 s il
quadro va al centro e cresce; dal 20,2 s metà quadro diventa la foto vera, con la domanda. Prima (schede «v2») il nome del quartiere in grande e «Bello/Bella come un dipinto. Sì, ma di chi?»;
5–8,6 s «Indovina il posto. E il pittore.» (e l'indizio della scheda, se c'è).
Dove cambia rispetto al vecchio montaggio: tutto il testo sta tra 296 e 1240 px (prima il cartellino del pittore
partiva da 1277 px e i crediti da 1578, sotto la didascalia di Instagram). Per farci stare tutto, il quadro appeso è
più piccolo (380×676, a sinistra) con il cartellino accanto, come in un museo; per il confronto va al centro
(432×768 da 360 px) e la domanda gli si appoggia sopra, in basso.
Musica: musica/dipinto-qui-pianoforte-lento-01.mp3 del magazzino, 24 s con dissolvenze.
"""
import html
import json
import os
import shutil
import subprocess
import sys

MAG = os.environ.get("MAGAZZINO", "/home/claude/da-vicino-materiali")
HERE = os.path.dirname(os.path.abspath(__file__))
GSAP = os.environ.get("GSAP_JS", os.path.expanduser("~/.cache/davicino/gsap.min.js"))
W, H, DUR = 1080, 1920, 24.0
T_MUS, T_VS = 14.0, 20.2
CREAM, INK, RED, YEL = "#F7F2E7", "#1C1A18", "#C83426", "#F0C040"
DOTS = ["#D64030", "#EC8C30", "#F0C440", "#4078C8", "#40A068"]
PX, PY, PW, PH = 120, 462, 380, 676          # il quadro appeso, a sinistra; il cartellino alla sua destra
QX, QY, QW = 324, 360, 432                    # dal 19,7 s il quadro va al centro e cresce (432×768) per il confronto


def esc(s):
    return html.escape(str(s or ""), quote=True)


def r(x):
    return round(float(x), 3)


def dots():
    return '<span class="dots">' + "".join(f'<i style="background:{c}"></i>' for c in DOTS) + "</span>"


def main():
    spec = json.load(open(sys.argv[1]))
    qdir, HF = os.path.abspath(sys.argv[2]), os.path.abspath(sys.argv[3])
    q = json.load(open(f"{qdir}/quadro.json"))
    painter = q["pittore"]
    A = f"{HF}/assets"
    for d in ("img", "audio", "fonts", "video"):
        os.makedirs(f"{A}/{d}", exist_ok=True)
    shutil.copy(GSAP, f"{A}/gsap.min.js")
    shutil.copy(f"{HERE}/../motore/fonts/InstrumentSerif-Regular.ttf", f"{A}/fonts/")
    shutil.copy(f"{qdir}/quadro.mp4", f"{A}/video/quadro.mp4")
    for f in ("finale.png", "foto.jpg", "parete.jpg"):
        shutil.copy(f"{qdir}/{f}", f"{A}/img/{f}")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{MAG}/musica/dipinto-qui-pianoforte-lento-01.mp3",
                    "-af", f"apad,atrim=0:{DUR},afade=t=in:d=0.15,afade=t=out:st={DUR - 1.6}:d=1.6", "-ar", "48000", "-ac", "2",
                    f"{A}/audio/musica.wav"], check=True)
    fem = spec.get("gender", "f") == "f"
    v2 = bool(spec.get("v2"))
    FF = "@font-face{font-family:'Instrument Serif';src:url('assets/fonts/InstrumentSerif-Regular.ttf')}"
    CSS = f"""{FF}
#root{{position:absolute;inset:0;overflow:hidden;font-family:Inter,sans-serif;color:{INK}}}
#root .full{{position:absolute;inset:0}}
#root .full img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}}
#root .dots{{display:flex;gap:6px}}
#root .dots i{{width:14px;height:14px;border-radius:50%}}
#root .card{{position:absolute;left:120px;width:768px;padding:26px 40px 30px;border-radius:30px;background:{CREAM}f6;box-shadow:0 12px 36px #0000005c;opacity:0}}
#root .card .t{{margin:16px 0 0;font:400 74px/1.06 'Instrument Serif';color:{INK}}}
#root .card .b{{margin:16px 0 0;font:600 42px/1.3 Inter;color:{INK}}}
#root .card .c{{display:inline-block;margin:18px 0 0;padding:4px 12px;background:{YEL};font:700 38px/1.3 Inter;color:{INK}}}
#root .tag{{position:absolute;transform:translateX(-50%);padding:10px 20px;border-radius:25px;background:{CREAM}fa;font:700 28px/1.15 Inter;letter-spacing:.16em;color:{INK};box-shadow:0 4px 12px #0005;opacity:0;white-space:nowrap}}
"""

    def comp(cid, d, body, js, css=""):
        return f"""<template>
  <style>
{CSS}{css}
  </style>
  <div id="root" data-composition-id="{cid}" data-width="1080" data-height="1920" data-duration="{r(d)}">
{body}
  </div>
  <script>
    (function () {{
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
{js}
      window.__timelines["{cid}"] = tl;
    }})();
  </script>
</template>
"""

    def appare(sel, a, b, dy=26):
        return (f'\ntl.fromTo("{sel}", {{ opacity: 0, y: {dy} }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "sine.inOut" }}, {r(a)});'
                f'\ntl.to("{sel}", {{ opacity: 0, duration: 0.2 }}, {r(b - 0.2)});')

    # ------------------------------------------------------------------ museo: la parete, il quadro in cornice, la foto vera
    # Il quadro sta già al suo posto sulla parete (PX, PY, PW×PH, cornice di 16 px) e parte ingrandito (solo transform:
    # x, y, scale) finché la sua tela copre lo schermo come nell'ultimo fotogramma di quadro.mp4 (zoom 1,03).
    z = 1.03
    x0, y0 = (1 - z) * W / 2, (1 - z) * H * 0.55
    s0 = W * z / PW
    fx, fy = PX - 16, PY - 16
    tx, ty = x0 - fx - 16 * s0, y0 - fy - 16 * s0
    mb = (f'<div id="sc" class="full" style="transform-origin:{PX + PW / 2}px {PY + PH / 2}px">'
          f'<div class="full"><img src="assets/img/parete.jpg" alt=""></div>'
          f'<div id="pw" style="position:absolute;left:{fx}px;top:{fy}px;width:{PW + 32}px;height:{PH + 32}px;background:#3A2C22;'
          f'transform-origin:0 0;box-shadow:10px 18px 44px #00000061">'
          f'<i style="position:absolute;inset:12px;border:2px solid #785C3E"></i>'
          f'<div style="position:absolute;left:16px;top:16px;width:{PW}px;height:{PH}px;overflow:hidden">'
          f'<img src="assets/img/finale.png" alt="" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover">'
          f'<img id="fv" src="assets/img/foto.jpg" alt="" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;clip-path:inset(0 0 0 100%)">'
          f'<i id="ln" style="position:absolute;top:0;bottom:0;left:{PW - 4}px;width:8px;background:#fff;opacity:0"></i></div></div></div>')
    s1 = QW / PW
    tx1, ty1 = QX - 16 * s1 - fx, QY - 16 * s1 - fy
    TS = T_VS - T_MUS - 0.5                      # il quadro va al centro mentre il cartellino esce
    mj = (f'\ntl.fromTo("#pw", {{ x: {tx:.2f}, y: {ty:.2f}, scale: {s0:.4f} }}, {{ x: 0, y: 0, scale: 1, duration: 1.2, ease: "sine.inOut" }}, 0);'
          f'\ntl.fromTo("#sc", {{ scale: 1 }}, {{ scale: 1.025, duration: {r(TS - 1.2)}, ease: "none" }}, 1.2);'
          f'\ntl.to("#sc", {{ scale: 1, duration: 0.5, ease: "sine.inOut" }}, {r(TS)});'
          f'\ntl.to("#pw", {{ x: {tx1:.2f}, y: {ty1:.2f}, scale: {s1:.4f}, duration: 0.5, ease: "sine.inOut" }}, {r(TS)});'
          f'\ntl.to("#fv", {{ clipPath: "inset(0 0 0 50%)", duration: 0.9, ease: "sine.inOut" }}, {r(T_VS - T_MUS)});'
          f'\ntl.fromTo("#ln", {{ x: 0, opacity: 1 }}, {{ x: {-PW / 2}, opacity: 1, duration: 0.9, ease: "sine.inOut", immediateRender: false }}, {r(T_VS - T_MUS)});')
    comps = {"museo": comp("museo", DUR - T_MUS, mb, mj)}

    # ------------------------------------------------------------------ sopra: etichetta, cartelli, cartellino, domanda
    area = spec["area"]
    sb = (f'<p id="et" style="position:absolute;left:120px;top:296px;margin:0;display:flex;align-items:center;gap:14px;padding:10px 18px;'
          f'border-radius:14px;background:#0A0E16B8;font:700 28px/1 Inter;letter-spacing:.14em;text-transform:uppercase;color:#FBF6EC;white-space:nowrap;opacity:0">'
          f'{dots()}Dipinto qui<span style="font-weight:500;opacity:.85">· {esc(area)}</span></p>')
    sj = f'\ntl.fromTo("#et", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, {4.4 if v2 else 0.0});'
    if v2:                                   # il nome del quartiere in grande nei primi 4,6 s
        sb += (f'<p id="ar" style="position:absolute;left:{W // 2}px;top:330px;transform:translateX(-50%);margin:0;padding:6px 44px 14px;'
               f'border-radius:30px;background:{CREAM}f8;font:400 112px/1.15 \'Instrument Serif\';color:{INK};white-space:nowrap;'
               f'box-shadow:0 12px 36px #0000005c">{esc(area)}</p>')
        sj += f'\ntl.to("#ar", {{ opacity: 0, duration: 0.2 }}, 4.4);'
    sb += (f'<div class="card" id="c1" style="top:{520 if v2 else 380}px">{dots()}<p class="t">{"Bella" if fem else "Bello"} come un dipinto.</p>'
           f'<p class="c">Sì, ma di chi?</p></div>')
    sj += appare("#c1", 0.25, 3.8)
    sb += f'<div class="card" id="c2" style="top:380px">{dots()}<p class="b">Indovina il posto. E il pittore.</p></div>'
    sj += appare("#c2", 5.0, 8.6)
    if spec.get("hint"):
        sb += f'<div class="card" id="c3" style="top:600px">{dots()}<p class="b">{esc(spec["hint"])}</p></div>'
        sj += appare("#c3", 5.6, 9.4)
    # il cartellino del museo, alla destra del quadro (colonna 524–888 px, centrato in altezza tra 360 e 1240 px)
    sb += (f'<div style="position:absolute;left:{PX + PW + 24}px;width:{888 - PX - PW - 24}px;top:360px;bottom:{H - 1240}px;display:flex;align-items:center">'
           f'<div class="card" id="rv" style="position:relative;left:auto;width:100%;box-sizing:border-box;padding:24px 26px 28px">{dots()}'
           f'<p style="margin:16px 0 0;font:700 28px/1.1 Inter;letter-spacing:.05em;color:#68625A">ALLA MANIERA DI</p>'
           f'<p style="margin:4px 0 0 -3px;font:400 92px/1 \'Instrument Serif\';color:{RED};white-space:nowrap">{esc(painter)}</p>'
           f'<p style="margin:12px 0 0;font:600 34px/1.2 Inter;color:{INK}">{esc(spec["place"])}</p>'
           f'<p style="margin:10px 0 0;font:500 29px/1.3 Inter;color:#58544E">{esc(spec["meta"])}</p>'
           f'<p style="margin:12px 0 0;font:500 28px/1.3 Inter;color:#6A655E">{esc(spec["credit"]).replace("BY-SA", "BY\u2011SA")}</p></div></div>')
    sj += appare("#rv", T_MUS + 1.2, T_VS - 0.4)
    # dal vero: le due etichette sopra il quadro e la domanda
    sb += (f'<p class="tag" id="t1" style="left:{QX + QW // 4}px;top:{QY + 22}px">{"DIPINTA" if fem else "DIPINTO"}</p>'
           f'<p class="tag" id="t2" style="left:{QX + 3 * QW // 4}px;top:{QY + 22}px">DAL VERO</p>')
    sj += appare("#t1", T_VS + 0.9, DUR + 1, 10) + appare("#t2", T_VS + 0.9, DUR + 1, 10)
    dom = spec.get("domanda") or (("Più bella dipinta" if fem else "Più bello dipinto") + " o dal vero?")
    sb += (f'<div class="card" id="dq" style="top:auto;bottom:{H - 1240}px">{dots()}<p class="t" style="font-size:54px;line-height:1.1">{esc(dom)}</p>'
           f'<p class="c" style="font-size:34px">Scrivilo nei commenti ↓</p></div>')
    sj += appare("#dq", T_VS + 0.3, DUR + 1)
    comps["sopra"] = comp("sopra", DUR, sb, sj)

    # ------------------------------------------------------------------ index.html
    os.makedirs(f"{HF}/compositions", exist_ok=True)
    for k, v in comps.items():
        open(f"{HF}/compositions/{k}.html", "w").write(v)
    open(f"{HF}/index.html", "w").write(f"""<!doctype html>
<html lang="it" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <title>Dipinto qui · {esc(spec["slug"])}</title>
    <script src="assets/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #000; }}
      #root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920" data-fps="30">
      <video id="quadro" class="clip" src="assets/video/quadro.mp4" data-start="0" data-duration="{T_MUS}" data-track-index="1" muted playsinline style="position:absolute;inset:0;width:1080px;height:1920px;z-index:1"></video>
      <div id="museo" class="clip" data-composition-id="museo" data-composition-src="compositions/museo.html" data-start="{T_MUS}" data-duration="{DUR - T_MUS}" data-track-index="2" data-track-kind="graphics" style="z-index:2"></div>
      <div id="sopra" class="clip" data-composition-id="sopra" data-composition-src="compositions/sopra.html" data-start="0" data-duration="{DUR}" data-track-index="3" data-track-kind="graphics" style="z-index:10"></div>
      <audio id="musica" class="clip" src="assets/audio/musica.wav" data-start="0" data-duration="{DUR}" data-track-index="10" data-volume="1"></audio>
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
""")
    print(json.dumps({"pittore": painter, "durata": DUR, "domanda": dom}, ensure_ascii=False))


if __name__ == "__main__":
    main()
