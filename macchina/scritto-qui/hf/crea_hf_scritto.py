"""Scritto qui su HyperFrames: sopra lo sfondo del vecchio motore (sfondo.py: foto, disegni, effetti, audio) tutte le
scritte in HTML, così `hyperframes check` ne controlla la zona sicura.

  python3 crea_hf_scritto.py <cartella di sfondo.py> <cartella del progetto HyperFrames>

Stesso racconto e stessi tempi del vecchio montaggio (render.py); cambia dove stanno le scritte:
- etichetta «SCRITTO QUI · <luogo>» a 296 px (prima 232), su una pillola scura; il luogo solo sulle foto di quel luogo;
- cartoncino d'apertura a 360 px;
- sottotitoli grandi al centro (1040 px) come prima, ma dentro i margini 120–888 px (vanno a capo da soli);
- chiusura in colonna da 352 px: scheda del libro, «Cercalo in libreria…», domanda, crediti, tutto entro 1240 px
  (prima i crediti stavano sotto i 1500 px). Dai crediti è tolta la riga «Voce sintetica (IA) · musica ElevenLabs»
  (decisione del 26/11: nessuna scritta che dica che il video è fatto con l'IA).
"""
import html
import json
import os
import re
import shutil
import sys

ROOT = os.environ.get("SCRITTO_QUI", "/home/claude/scritto-qui")
GSAP = os.environ.get("GSAP_JS", os.path.expanduser("~/.cache/davicino/gsap.min.js"))
CREAM, INK, RED, GOLD, GREY = "#F7F1E3", "#1C1916", "#C43428", "#FFCD3C", "#6E665C"


def esc(s):
    return html.escape(str(s or ""), quote=True)


def r(x):
    return round(float(x), 3)


def main():
    src, HF = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
    T = json.load(open(f"{src}/tempi.json"))
    DUR = T["dur"]
    A = f"{HF}/assets"
    for d in ("audio", "fonts", "video"):
        os.makedirs(f"{A}/{d}", exist_ok=True)
    shutil.copy(GSAP, f"{A}/gsap.min.js")
    shutil.copy(f"{ROOT}/dl/DMSerifDisplay-Regular.ttf", f"{A}/fonts/")
    shutil.copy(f"{ROOT}/dl/Newsreader-Italic.ttf", f"{A}/fonts/")
    shutil.copy(f"{src}/sfondo.mp4", f"{A}/video/sfondo.mp4")
    shutil.copy(f"{src}/audio.wav", f"{A}/audio/audio.wav")
    times = T["times"]
    body, js = [], []

    def fade(sel, a, b, fi=0.3, fo=0.3, dy=0):
        s = (f'tl.fromTo("{sel}", {{ opacity: 0, y: {dy} }}, {{ opacity: 1, y: 0, duration: {fi}, ease: "sine.out" }}, {r(max(0, a))});')
        if b < DUR:
            s += f'\ntl.to("{sel}", {{ opacity: 0, duration: {fo}, ease: "sine.in" }}, {r(b)});'
        js.append(s)

    # ---- etichetta della serie, una per luogo, cambia con l'immagine (dissolvenza 0,4 s)
    et = T["etichette"]
    luoghi = list(dict.fromkeys(t for t, _ in et))
    for i, lg in enumerate(luoghi):
        txt = '<b>SCRITTO QUI</b>' + (f'<span class="lg">· {esc(lg.upper())}</span>' if lg else "")
        body.append(f'<p class="et" id="et{i}"><i class="q"></i>{txt}</p>')
    prev = None
    for j, (lg, t0) in enumerate(et):
        t1 = et[j + 1][1] if j + 1 < len(et) else DUR + 1
        if lg == prev:
            continue
        nxt = next((et[m][1] for m in range(j + 1, len(et)) if et[m][0] != lg), DUR + 1)
        i = luoghi.index(lg)
        js.append(f'tl.fromTo("#et{i}", {{ opacity: 0 }}, {{ opacity: 1, duration: {0.0 if t0 == 0 else 0.4} }}, {r(t0)});'
                  + (f'\ntl.to("#et{i}", {{ opacity: 0, duration: 0.4 }}, {r(nxt)});' if nxt < DUR else ""))
        prev = lg
    # ---- cartoncino d'apertura
    body.append(f'<div class="card" id="hook"><p class="hk">{esc(T["hook"])}</p><p class="hs">{esc(T["sub"])}</p>'
                f'<p class="hm">{esc(T["small"])}</p></div>')
    js.append(f'tl.set("#hook", {{ opacity: 1 }}, 0);\ntl.to("#hook", {{ opacity: 0, y: -30, duration: 0.35, ease: "sine.in" }}, {r(T["t_story"] + 0.15)});')
    # ---- sottotitoli parola per parola (la parola detta in oro, le prossime più chiare)
    caps = ['<div id="caps">']
    fine_prec = 0.0
    for g, it in enumerate(T["gruppi"]):
        wi = it["i0"]
        righe = []
        for riga in it["righe"]:
            ws = []
            for w in riga.split():
                ws.append(f'<span class="w" id="w{wi}">{esc(w)}</span>')
                wi += 1
            righe.append(" ".join(ws))
        caps.append(f'<p class="cap" id="g{g}">' + "<br>".join(righe) + "</p>")
        # come render.py: si vede un gruppo alla volta; il nuovo entra quando il vecchio esce
        a = max(it["t0"] - 0.12, fine_prec)
        b = min(it["t_out"] - 0.02, T["t_close"] + 0.25)
        fine_prec = b
        if b <= a:
            continue
        js.append(f'tl.set("#g{g}", {{ opacity: 1 }}, {r(a)});')
        if b < DUR:
            js.append(f'tl.set("#g{g}", {{ opacity: 0 }}, {r(b)});')
        for k in range(it["i0"], it["i1"]):
            js.append(f'tl.set("#w{k}", {{ color: "{GOLD}" }}, {r(max(a, times[k][0] - 0.03))});')
            fine = times[k + 1][0] - 0.03 if k + 1 < it["i1"] else times[k][1] + 0.12
            js.append(f'tl.set("#w{k}", {{ color: "#FFFFFF" }}, {r(max(a + 0.01, fine))});')
    caps.append("</div>")
    body += caps
    pause = []                                     # durante gli effetti con la scritta grande, niente sottotitoli
    for a, b in sorted(T["pause_sottotitoli"]):    # (intervalli che si toccano uniti in uno)
        if pause and a <= pause[-1][1]:
            pause[-1][1] = max(pause[-1][1], b)
        else:
            pause.append([a, b])
    for a, b in pause:
        js.append(f'tl.set("#caps", {{ opacity: 0 }}, {r(a)});\ntl.set("#caps", {{ opacity: 1 }}, {r(b)});')
    js.append(f'tl.to("#caps", {{ opacity: 0, duration: 0.25 }}, {r(T["t_close"])});')
    # ---- chiusura: libro, dove trovarlo, domanda, crediti
    b = T["book"]
    tit = b["title"]
    ts = 66 if len(tit) <= 18 else 58 if len(tit) <= 30 else 50
    cred = [c for c in T["credits"] if not re.search(r"\bIA\b|intelligenza artificiale", c, re.I)]
    body.append(f'<div id="fine">'
                f'<div class="card" id="libro"><i class="dorso"></i><p class="lq">QUESTA STORIA È IN UN LIBRO</p>'
                f'<div id="lt"><p class="lt" style="font-size:{ts}px">{esc(tit)}</p><p class="la">di {esc(b["author"])}</p>'
                f'<p class="le"><span>{esc(b["publisher"])} · {esc(b["year"])}</span><span class="gen">{esc(b["genre"].upper())}</span></p></div></div>'
                f'<p id="dove"><i class="lib"></i>Cercalo in libreria o nelle Biblioteche di Roma</p>'
                f'<div class="card" id="dom"><p class="dq">{esc(T["question"])}</p><p class="cta">Scrivilo nei commenti ↓</p></div>'
                f'<div id="cred">' + "".join(f"<p>{esc(c)}</p>" for c in cred) + '</div></div>')
    tr = T["t_rev"]
    js.append(f'tl.fromTo("#libro", {{ opacity: 0, y: 70, scaleX: 0.04 }}, {{ opacity: 1, y: 0, scaleX: 1, duration: 0.6, ease: "back.out(1.3)" }}, {r(tr)});')
    js.append(f'tl.fromTo("#lt", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.45 }}, {r(T["t_title"])});')
    js.append(f'tl.fromTo("#dove", {{ opacity: 0, y: 24 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "sine.out" }}, {r(T["t_where"])});')
    js.append(f'tl.fromTo("#dom", {{ opacity: 0, y: 40 }}, {{ opacity: 1, y: 0, duration: 0.45, ease: "sine.out" }}, {r(T["t_q"])});')
    js.append(f'tl.fromTo("#cred", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.5 }}, {r(T["t_where"] + 0.2)});')

    css = f"""@font-face{{font-family:'DM Serif Display';src:url('assets/fonts/DMSerifDisplay-Regular.ttf')}}
@font-face{{font-family:'Newsreader';font-style:italic;src:url('assets/fonts/Newsreader-Italic.ttf')}}
#root{{position:absolute;inset:0;overflow:hidden;font-family:Inter,sans-serif;color:{INK}}}
#root .et{{position:absolute;left:120px;top:296px;margin:0;display:flex;align-items:center;gap:12px;padding:10px 18px;border-radius:14px;
  background:#0A0E16B8;color:#fff;font:800 28px/1 Inter;letter-spacing:.14em;white-space:nowrap;opacity:0}}
#root .et .q{{width:20px;height:20px;border-radius:5px;background:{RED}}}
#root .et .lg{{font-weight:700;letter-spacing:.12em;opacity:.85}}
#root .card{{position:absolute;left:120px;width:768px;box-sizing:border-box;border-radius:28px;background:{CREAM};box-shadow:0 10px 30px #0000006b}}
#root #hook{{top:360px;padding:30px 40px 30px;opacity:0}}
#root .hk{{margin:0;font:400 84px/1.05 'DM Serif Display';color:{INK}}}
#root .hs{{margin:16px 0 0;font:700 38px/1.25 Inter;color:{INK}}}
#root .hm{{margin:12px 0 0;font:500 28px/1.2 Inter;color:{GREY}}}
#root #caps{{position:absolute;left:120px;width:768px;top:1040px;height:0}}
#root .cap{{position:absolute;left:0;right:0;top:0;transform:translateY(-50%);margin:0;text-align:center;
  font:800 74px/1.2 Inter;color:#ffffff78;paint-order:stroke fill;-webkit-text-stroke:14px #000000d9;opacity:0}}
#root #fine{{position:absolute;left:120px;width:768px;top:352px;display:flex;flex-direction:column;gap:16px}}
#root #fine .card{{position:relative;left:auto;width:100%}}
#root #libro{{padding:26px 36px 26px 60px;transform-origin:50% 50%;opacity:0;overflow:hidden}}
#root .dorso{{position:absolute;left:0;top:0;bottom:0;width:26px;background:{RED}}}
#root .lq{{margin:0;padding-bottom:14px;border-bottom:3px solid #CDC0AA;font:800 26px/1 Inter;letter-spacing:.1em;color:{RED}}}
#root .lt{{margin:14px 0 0;font-family:'DM Serif Display';line-height:1.06;color:{INK}}}
#root .la{{margin:6px 0 0;font:italic 400 40px/1.15 'Newsreader';color:#3C342C}}
#root .le{{margin:16px 0 0;padding-top:14px;border-top:3px solid #CDC0AA;display:flex;justify-content:space-between;align-items:center;
  font:600 28px/1 Inter;color:{GREY}}}
#root .gen{{padding:7px 16px;border:3px solid {RED};border-radius:26px;font:800 24px/1 Inter;letter-spacing:.1em;color:{RED}}}
#root #dove{{margin:0;align-self:center;display:flex;align-items:center;gap:14px;padding:10px 24px;border-radius:40px;
  background:#141210d9;border:2px solid #ffffff5a;color:#fff;font:700 28px/1.2 Inter;opacity:0}}
#root .lib{{width:22px;height:30px;border:4px solid {GOLD};border-radius:4px;box-sizing:border-box}}
#root #dom{{padding:24px 36px 26px;opacity:0}}
#root .dq{{margin:0;font:400 50px/1.12 'DM Serif Display';color:{INK}}}
#root .cta{{display:inline-block;margin:14px 0 0;padding:8px 18px;border-radius:14px;background:{GOLD};font:700 30px/1.2 Inter;color:{INK}}}
#root #cred{{opacity:0}}
#root #cred p{{margin:0;text-align:center;font:500 22px/1.3 Inter;color:#ffffffd9;text-shadow:0 1px 3px #000}}
"""
    os.makedirs(f"{HF}/compositions", exist_ok=True)
    open(f"{HF}/compositions/sopra.html", "w").write(f"""<template>
  <style>
{css}
  </style>
  <div id="root" data-composition-id="sopra" data-width="1080" data-height="1920" data-duration="{DUR}">
{chr(10).join(body)}
  </div>
  <script>
    (function () {{
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
{chr(10).join(js)}
      window.__timelines["sopra"] = tl;
    }})();
  </script>
</template>
""")
    open(f"{HF}/index.html", "w").write(f"""<!doctype html>
<html lang="it" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <title>Scritto qui · {esc(T["slug"])}</title>
    <script src="assets/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #000; }}
      #root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920" data-fps="30">
      <video id="sfondo" class="clip" src="assets/video/sfondo.mp4" data-start="0" data-duration="{DUR}" data-track-index="1" muted playsinline style="position:absolute;inset:0;width:1080px;height:1920px;z-index:1"></video>
      <div id="sopra" class="clip" data-composition-id="sopra" data-composition-src="compositions/sopra.html" data-start="0" data-duration="{DUR}" data-track-index="3" data-track-kind="graphics" style="z-index:10"></div>
      <audio id="audio" class="clip" src="assets/audio/audio.wav" data-start="0" data-duration="{DUR}" data-track-index="10" data-volume="1"></audio>
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
""")
    print(json.dumps({"slug": T["slug"], "durata": DUR, "crediti": cred}, ensure_ascii=False))


if __name__ == "__main__":
    main()
