"""Chi era? (formato 3) su HyperFrames, dallo stesso materiale del vecchio motore.

  python3 crea_hf_chiera.py <material/<slug>.json> <cartella del progetto HyperFrames>

Il vecchio motore (scripts/reel.py) resta la fonte dei tempi e dell'audio: legge voce, tempi delle parole e agganci,
calcola quando entra ogni scena, la domanda finale e la durata, e fa il mix (voce, musica livellata, effetti, −14 LUFS).
Qui si rifà solo l'immagine, in HTML, così `hyperframes check` controlla zona sicura e sovrapposizioni:
- etichetta «Chi era? · <Pagina>» in alto su fondo scuro (da 296 px);
- sottotitoli di due righe da 30 caratteri, con la parola detta in oro, che finiscono a 1236 px (prima erano a 1352);
- cartellini e crediti sopra i sottotitoli, cartellino del nome in alto al posto dell'etichetta;
- targa stradale, stampe e cartello finale (senza la riga dell'IA) disegnati dal vecchio motore come immagini.
Scrive anche assets/audio/mix.wav (il mix) e scaletta.json.
"""
import html
import json
import os
import re
import shutil
import subprocess
import sys

from PIL import Image

ROOT = "/home/claude/davicino"
os.environ.setdefault("CHIERA_MIN_SCENA", "1.2")      # con i tempi ricalcolati una scena può durare un soffio meno di 1,5 s
sys.path.insert(0, f"{ROOT}/scripts")
import reel as R  # noqa: E402

GSAP = os.environ.get("GSAP_JS", os.path.expanduser("~/.cache/davicino/gsap.min.js"))
# Formato 2027 (revisione delle rubriche del 22/12/2026, claude/revisione-rubriche-2027.md): sottotitoli dalla prima
# parola e invito a seguire durante il reel. Si accende con "formato_2027": true nel materiale o con CHIERA_2027=1.
HANDLE = {"prati": "@pratidavicino", "triestesalario": "@triestesalariodavicino", "montesacro": "@montesacrodavicino",
          "pietralata": "@pietralatadavicino", "centocelle": "@centocelledavicino", "torreangela": "@torreangeladavicino",
          "cinecitta": "@cinecittadavicino", "garbatella": "@garbatelladavicino", "torrino": "@torrinodavicino",
          "ostia": "@ostiadavicino", "marconi": "@marconidavicino", "monteverde": "@monteverde.davicino",
          "aurelio": "@aureliodavicino", "primavalle": "@primavalledavicino", "cassia": "@cassiadavicino"}
SEGUI_DUR = 4.6
CREAM, INK, GOLD = "#FBF6EC", "#1D2530", "#F2C14E"
CX, MAXW = 508, 736
XF = R.XF


def esc(s):
    return html.escape(str(s or ""), quote=True)


def r(x):
    return round(float(x), 3)


def main():
    mpath, HF = sys.argv[1], os.path.abspath(sys.argv[2])
    A = f"{HF}/assets"
    for d in ("img", "audio", "fonts"):
        os.makedirs(f"{A}/{d}", exist_ok=True)
    shutil.copy(GSAP, f"{A}/gsap.min.js")
    for f in ("BebasNeue-Regular.ttf", "InstrumentSerif-Italic.ttf"):
        shutil.copy(f"{ROOT}/fonts/{f}", f"{A}/fonts/{f}")
    rl = R.Reel(mpath)
    m = rl.m
    if not rl.f3:
        raise SystemExit("solo il formato 3 di Chi era? (le puntate dell'officina)")
    acc = m["color"]
    pagina = m["account"]
    os.makedirs(f"{ROOT}/work/{rl.slug}", exist_ok=True)
    mix = R.mix_audio(rl)
    shutil.copy(mix, f"{A}/audio/mix.wav")
    rl.ground.save(f"{A}/img/fondo.jpg", quality=90)
    pl, ppad, pw, ph = rl.plaque
    pl.save(f"{A}/img/targa.png")

    imgs = {}

    def img(path):
        """Copia (ridotta) di una foto nel progetto."""
        if path not in imgs:
            n = len(imgs)
            im = Image.open(path).convert("RGB")
            if max(im.size) > 2600:
                im.thumbnail((2600, 2600))
            im.save(f"{A}/img/f{n:02d}.jpg", quality=90)
            imgs[path] = f"assets/img/f{n:02d}.jpg"
        return imgs[path]

    def kb(path, spec, dur, dark=0.0, zdef=(1.0, 1.09)):
        """Foto a tutto schermo con zoom e spostamento lenti (come KenBurns del vecchio motore)."""
        z = spec.get("zoom", zdef)
        f0 = spec.get("from", (0.5, 0.5))
        f1 = spec.get("to", f0)
        pos = lambda f: f"{f[0] * 100:.1f}% {f[1] * 100:.1f}%"
        body = (f'<div class="full"><img id="kb" src="{img(path)}" alt="" style="object-position:{pos(f0)}"></div>'
                f'<div class="full" style="background:linear-gradient(#000000{int(90):02x} 0%,#0000 24%,#0000 52%,#000000{int(120):02x} 100%)"></div>')
        if dark:
            body += f'<div class="full" style="background:#000;opacity:{min(0.8, dark):.2f}"></div>'
        js = (f'\ntl.fromTo("#kb", {{ scale: {z[0]}, objectPosition: "{pos(f0)}" }}, '
              f'{{ scale: {z[1]}, objectPosition: "{pos(f1)}", duration: {r(dur)}, ease: "sine.inOut" }}, 0);')
        return body, js

    def chip_html(spec, t0, i):
        if not spec.get("chip"):
            return "", ""
        c = spec["chip"]
        tc = rl.tl.at(c["cue"]) if c.get("cue") else t0 + 0.5
        return (f'<p class="chip" id="ch{i}" style="top:960px">{esc(c["text"])}</p>',
                f'\ntl.fromTo("#ch{i}", {{ opacity: 0, y: 16 }}, {{ opacity: 1, y: 0, duration: 0.35, ease: "power2.out" }}, {r(max(0.05, tc - (t0 - XF)))});')

    def credit_html(text):
        return f'<p class="credit">{esc(text)}</p>' if text else ""

    FF = """@font-face{font-family:'Bebas Neue';src:url('assets/fonts/BebasNeue-Regular.ttf')}
@font-face{font-family:'Instrument Serif';font-style:italic;src:url('assets/fonts/InstrumentSerif-Italic.ttf')}"""

    def scene(cid, d, css, body, js):
        return f"""<template>
  <style>
{FF}
#root{{position:absolute;inset:0;overflow:hidden;font-family:Inter,sans-serif;color:{CREAM}}}
#root .full{{position:absolute;inset:0}}
#root .full img{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}}
#root .credit{{position:absolute;right:192px;bottom:822px;padding:4px 10px;border-radius:8px;background:#000000a0;font:500 28px/1.2 Inter;color:{CREAM};text-align:right;max-width:600px}}
#root .chip{{position:absolute;left:{CX}px;transform:translateX(-50%);padding:12px 24px;border-radius:999px;background:#F4F0E6;color:#202126;font:600 32px/1.15 Inter;white-space:nowrap;max-width:{MAXW}px;overflow:hidden;text-overflow:ellipsis;box-shadow:inset 8px 0 0 {acc},0 8px 24px #0006}}
#root .ctr{{position:absolute;left:{CX - MAXW // 2}px;width:{MAXW}px;text-align:center}}
#root .ombra{{text-shadow:0 3px 18px #000a,0 1px 3px #0008}}
#root .ctr p,#root p.ctr{{white-space:nowrap}}
{css}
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

    comps, clips, nomi = {}, [], []
    seq = [rl.opening] + rl.scenes + [rl.closing]

    # ------------------------------------------------------------------ apertura (aggancio, formato 3)
    h = m["hook3"]
    d0 = rl.opening.t1 + 0.0
    body, js = kb(h["file"], h, d0, h.get("dark", 0.25), (1.0, 1.07))
    zone = h["zone"].upper()
    zs = R.fit_size(zone, "bebas", h.get("zone_size", 150), MAXW - 60)
    lines = h["text"]
    ls_ = min(R.fit_size(l, "serif_i", h.get("size", 116), MAXW - 20) for l in lines)
    body += (f'<p class="ctr ombra" style="top:380px;font:400 {zs}px/1 \'Bebas Neue\';letter-spacing:.02em">{esc(zone)}</p>'
             f'<i style="position:absolute;left:{CX - 75}px;top:{380 + int(zs * 0.92) + 26}px;width:150px;height:7px;background:{GOLD}"></i>'
             f'<div class="ctr ombra" style="top:{380 + int(zs * 0.92) + 70}px;font:italic 400 {ls_}px/1.04 \'Instrument Serif\'">'
             + "".join(f"<p>{esc(l)}</p>" for l in lines) + "</div>" + credit_html(h.get("credit")))
    comps["s00"] = scene("s00", d0, "", body, js)
    clips.append(("s00", 0.0, d0))

    # ------------------------------------------------------------------ scene
    for i, s in enumerate(rl.scenes, start=1):
        sp, t0, t1 = s.spec, s.t0, s.t1
        a0, d = t0 - XF, (t1 - t0) + XF
        k = sp["type"]
        css = ""
        if k == "photo":
            body, js = kb(sp["file"], sp, d, sp.get("dark", 0.0))
            if sp.get("quote"):
                q = sp["quote"]
                tq = rl.tl.at(q["cue"])
                qs = min(R.fit_size(l, "serif_i", q.get("size", 112), MAXW - 20) for l in q["lines"])
                body += (f'<div class="ctr ombra" id="qt" style="top:{max(470, q.get("top", 597))}px;font:italic 400 {qs}px/1.05 \'Instrument Serif\'">'
                         + "".join(f"<p>{esc(l)}</p>" for l in q["lines"]) + "</div>")
                js += f'\ntl.fromTo("#qt", {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.4 }}, {r(max(0.05, tq - a0))});'
        elif k == "plaque":
            body, js = kb(sp["file"], sp, d, sp.get("dark", 0.0), (1.12, 1.17))
            top = max(372, sp.get("top", 318))
            pw_html = 920 * (840 / 920)                    # 840 px: dentro i margini della zona sicura
            sc = pw_html / 920
            body += (f'<img id="tg" src="assets/img/targa.png" alt="" style="position:absolute;left:{CX - (pw + 2 * ppad) * sc / 2:.0f}px;'
                     f'top:{top - ppad * sc:.0f}px;width:{(pw + 2 * ppad) * sc:.0f}px">'
                     f'<p class="chip" id="zn" style="top:{top + ph * sc + 26:.0f}px">{esc(sp["zone"])}</p>')
            js += (f'\ntl.fromTo("#tg", {{ opacity: 0, y: 26 }}, {{ opacity: 1, y: 0, duration: 0.45, ease: "power3.out" }}, {r(XF - 0.25)});'
                   f'\ntl.fromTo("#zn", {{ opacity: 0, y: 16 }}, {{ opacity: 1, y: 0, duration: 0.35 }}, {r(XF + 0.15)});')
        elif k == "date":
            body = '<div class="full"><img src="assets/img/fondo.jpg" alt=""></div>'
            size = R.fit_size(sp["big"], "bebas", sp.get("size", 300), MAXW - 40)
            top = min(sp.get("top", 560), 700)
            body += (f'<p class="ctr ombra" id="big" style="top:{top}px;font:400 {size}px/0.9 \'Bebas Neue\'">{esc(sp["big"])}</p>'
                     f'<div class="ctr ombra" id="sm" style="top:{top + int(size * 0.8) + 40}px;font:600 44px/1.3 Inter">'
                     + "".join(f"<p>{esc(l)}</p>" for l in sp.get("small", [])) + "</div>")
            js = (f'\ntl.fromTo("#big", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "power3.out" }}, {r(XF - 0.1)});'
                  f'\ntl.fromTo("#sm", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.4 }}, {r(XF + 0.15)});')
        elif k == "print":
            body = '<div class="full"><img src="assets/img/fondo.jpg" alt=""></div>'
            lay, pad, w, hh = R.framed(sp["file"], min(sp.get("maxw", 790), 760), min(sp.get("maxh", 800), 600), crop=sp.get("crop"))
            nome = f"stampa-{i:02d}.png"
            lay.save(f"{A}/img/{nome}")
            top = max(372, min(sp.get("top", 356), 372))
            z = sp.get("zoom", (1.0, 1.04))
            z = (1.0, min(1.08, z[1] / z[0]))              # il vecchio motore ingrandiva la stampa fino a 1,45: qui resta nel suo spazio
            body += (f'<img id="pr" src="assets/img/{nome}" alt="" style="position:absolute;left:{540 - lay.width / 2:.0f}px;'
                     f'top:{top - pad:.0f}px;width:{lay.width}px;transform-origin:50% 50%">')
            js = f'\ntl.fromTo("#pr", {{ scale: {z[0]} }}, {{ scale: {z[1]}, duration: {r(d)}, ease: "sine.inOut" }}, 0);'
        else:
            raise SystemExit(f"scena non ancora su HyperFrames: {k} (usare il vecchio motore)")
        ch, cj = chip_html(sp, t0, i)
        body += ch + credit_html(s.credit)
        js += cj
        if sp.get("namecard"):
            nomi.append((sp["namecard"], rl.tl.at(sp["namecard"]["cue"]), t1))
        cid = f"s{i:02d}"
        js = f'\ntl.fromTo("#root", {{ opacity: 0 }}, {{ opacity: 1, duration: {XF}, ease: "none" }}, 0);' + js
        comps[cid] = scene(cid, d, css, body, js)
        clips.append((cid, a0, d))

    # ------------------------------------------------------------------ chiusura: luogo, targa piccola, domanda scritta
    c = m["closing"]
    cl = rl.closing
    a0, d = cl.t0 - XF, rl.t_end - cl.t0 + XF
    body, js = kb(c["file"], c, d, c.get("dark", 0.30), (1.10, 1.0))
    sc = 0.46
    body += f'<img src="assets/img/targa.png" alt="" style="position:absolute;left:{540 - (pw + 2 * ppad) * sc / 2:.0f}px;top:{372 - ppad * sc:.0f}px;width:{(pw + 2 * ppad) * sc:.0f}px">'
    if c.get("chip"):
        body += f'<p class="chip" id="cc" style="top:{372 + ph * sc + 22:.0f}px">{esc(c["chip"])}</p>'
        js += f'\ntl.fromTo("#cc", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.35 }}, {r(XF)});'
    qs = min(R.fit_size(l, "serif_i", c.get("size", 100), MAXW - 20) for l in c["question"])
    qtop = max(700, c.get("q_top", 820))
    # fascia scura dietro la domanda: sulla mappa le scritte delle vie non devono confondersi con la domanda
    body += (f'<div id="qf" style="position:absolute;left:0;right:0;top:{qtop - 90}px;height:{int(qs * 1.08 * len(c["question"])) + 180}px;'
             f'background:linear-gradient(#0000,#000000a8 28%,#000000a8 72%,#0000);opacity:0"></div>')
    body += (f'<div class="ctr ombra" id="qq" style="top:{qtop}px;font:italic 400 {qs}px/1.08 \'Instrument Serif\'">'
             + "".join(f"<p>{esc(l)}</p>" for l in c["question"]) + "</div>" + credit_html(cl.credit))
    js += (f'\ntl.fromTo("#qf", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.4 }}, {r(cl.t_q - 0.2 - a0)});'
           f'\ntl.fromTo("#qq", {{ opacity: 0, y: 18 }}, {{ opacity: 1, y: 0, duration: 0.4 }}, {r(cl.t_q - 0.1 - a0)});')
    js = f'\ntl.fromTo("#root", {{ opacity: 0 }}, {{ opacity: 1, duration: {XF}, ease: "none" }}, 0);' + js
    comps["chiusura"] = scene("chiusura", d, "", body, js)
    clips.append(("chiusura", a0, d))

    # ------------------------------------------------------------------ cartello finale (senza la riga dell'IA)
    ec0, ecd = rl.t_end - XF, rl.dur - (rl.t_end - XF)
    name = pagina.upper()
    ns = R.fit_size(name, "bebas", 190, MAXW - 40)
    fonti = "Fonti: " + m.get("sources_short", "Wikipedia, Wikidata, Wikimedia Commons")
    cred = m.get("image_credits", "")
    body = (f'<div class="full"><img src="assets/img/fondo.jpg" alt=""></div>'
            f'<p class="ctr ombra" style="top:470px;font:400 {ns}px/1 \'Bebas Neue\'">{esc(name)}</p>'
            f'<p class="ctr" style="top:{470 + int(ns * 0.9) + 10}px;font:italic 400 118px/1 \'Instrument Serif\';color:{GOLD}">da vicino</p>'
            f'<i style="position:absolute;left:{CX - 120}px;top:{470 + int(ns * 0.9) + 160}px;width:240px;height:3px;background:#FBF6EC80"></i>'
            f'<p class="ctr" style="top:{470 + int(ns * 0.9) + 190}px;font:600 40px/1.2 Inter">Due volte a settimana · Chi era?</p>'
            f'<p class="ctr" style="top:{470 + int(ns * 0.9) + 262}px;font:500 28px/1.35 Inter;color:#FBF6ECd9">{esc(fonti)}</p>'
            f'<p class="ctr" style="top:{470 + int(ns * 0.9) + 316}px;font:500 28px/1.38 Inter;color:#FBF6ECc2;max-height:232px;overflow:hidden;white-space:normal">{esc(cred)}</p>')
    js = f'\ntl.fromTo("#root", {{ opacity: 0 }}, {{ opacity: 1, duration: {XF}, ease: "none" }}, 0);'
    comps["fine"] = scene("fine", ecd, "", body, js)

    # ------------------------------------------------------------------ sottotitoli
    disp = {}
    for prev, word, shown in m.get("display", []):
        disp[(R.norm(prev), word)] = shown
    words = rl.words
    nuovo = bool(m.get("formato_2027")) or os.environ.get("CHIERA_2027") == "1"
    if nuovo:   # sottotitoli dalla prima parola detta, già nella prima schermata
        s_from = words[0]["start"] - 0.06
    else:
        s_from = rl.tl.at(m["subs_from"], lead=0.0) - 0.06 + 0.05
    s_to = cl.t_q - 0.1
    hide = [(a, b) for a, b in rl.subs.hide]
    sw = []
    for q, w in enumerate(words):
        if s_from <= w["start"] < s_to and not any(a <= w["start"] < b for a, b in hide):
            t = w["text"]
            if q and (R.norm(words[q - 1]["text"]), t) in disp:
                t = disp[(R.norm(words[q - 1]["text"]), t)]
            sw.append((t, w["start"], w["end"], q))
    righe, riga, lun = [], [], 0
    for n, (t, a, b, q) in enumerate(sw):
        if riga and (lun + len(t) + 1 > 30 or a - sw[riga[-1]][2] > 0.6 or q != sw[riga[-1]][3] + 1):
            righe.append(riga)
            riga, lun = [], 0
            if q != sw[n - 1][3] + 1:
                righe.append(None)
        riga.append(n)
        lun += len(t) + 1
        if re.search(r"[.?!:;»]$", t):
            righe.append(riga)
            righe.append(None)
            riga, lun = [], 0
    if riga:
        righe.append(riga)
    gruppi, cur = [], []
    for rg in righe:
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
    sb, sj = "", ""
    for g, gr in enumerate(gruppi):
        ws = [n for rg in gr for n in rg]
        sb += f'<div class="sb" id="g{g}">' + "".join('<span class="rg">' + " ".join(f'<b id="w{n}">{esc(sw[n][0])}</b>' for n in rg) + "</span>" for rg in gr) + "</div>"
        a_ = sw[ws[0]][1] - 0.08
        z_ = sw[gruppi[g + 1][0][0]][1] - 0.08 if g + 1 < len(gruppi) else sw[ws[-1]][2] + 0.4
        z_ = min(z_, sw[ws[-1]][2] + 0.9, s_to)
        sj += f'\ntl.set("#g{g}", {{ opacity: 1 }}, {r(a_)}); tl.set("#g{g}", {{ opacity: 0 }}, {r(z_)});'
        for n in ws:
            sj += f'\ntl.set("#w{n}", {{ color: "{GOLD}" }}, {r(sw[n][1])}); tl.set("#w{n}", {{ color: "{CREAM}" }}, {r(sw[n][2] + 0.05)});'
    comps["sottotitoli"] = scene("sottotitoli", rl.t_end, f"""
#root .sb{{position:absolute;left:{CX - MAXW // 2}px;width:{MAXW}px;bottom:{1920 - 1236}px;display:flex;flex-direction:column;align-items:center;gap:8px;opacity:0}}
#root .rg{{display:inline-block;padding:6px 16px 8px;border-radius:14px;background:#0A0E16B0;font:600 44px/1.18 Inter;color:{CREAM};white-space:nowrap}}
#root .rg b{{font-weight:600}}
""", sb, sj)

    # ------------------------------------------------------------------ sopra: etichetta e cartellini del nome
    sb = (f'<p id="et" style="position:absolute;left:120px;top:296px;margin:0;display:flex;align-items:center;gap:14px;padding:10px 18px;'
          f'border-radius:14px;background:#0A0E16B8;font:700 26px/1 Inter;letter-spacing:.12em;text-transform:uppercase;color:{CREAM};white-space:nowrap">'
          f'<i style="width:20px;height:20px;border-radius:5px;background:{GOLD}"></i>Chi era?'
          f'<span style="font-weight:600;letter-spacing:.08em;opacity:.85">· {esc(pagina)} da vicino</span></p>')
    sj = ""
    for n, (nc, tn, tfine) in enumerate(nomi):
        title = nc["title"].upper()
        ts = R.fit_size(title, "bebas", 104, 600)
        sb += (f'<div id="nc{n}" style="position:absolute;left:120px;top:300px;display:flex;opacity:0;box-shadow:0 14px 40px #0007;border-radius:16px">'
               f'<i style="width:18px;border-radius:16px 0 0 16px;background:{acc}"></i>'
               f'<div style="background:#F7F1E8;color:{INK};padding:22px 34px 24px 26px;border-radius:0 16px 16px 0">'
               f'<p style="margin:0;font:400 {ts}px/1 \'Bebas Neue\'">{esc(title)}</p>'
               f'<p style="margin:10px 0 0;font:600 34px/1.2 Inter;color:#5B5A61">{esc(nc["sub"])}</p></div></div>')
        sj += (f'\ntl.to("#et", {{ opacity: 0, duration: 0.2 }}, {r(tn)}); tl.fromTo("#nc{n}", {{ opacity: 0, x: -30 }}, {{ opacity: 1, x: 0, duration: 0.35, ease: "power3.out" }}, {r(tn)});'
               f'\ntl.to("#nc{n}", {{ opacity: 0, duration: 0.3 }}, {r(tfine - 0.3)}); tl.to("#et", {{ opacity: 1, duration: 0.3 }}, {r(tfine)});')
    if nuovo:   # invito a seguire tra 8 e 13 s: al posto dell'etichetta, o sotto il cartellino del nome se c'è
        occupati = [(tn - 0.3, tf + 0.3) for _, tn, tf in nomi]
        libero = lambda t: all(t + SEGUI_DUR <= a or t >= b for a, b in occupati)
        prove = [8.0 + 0.5 * k for k in range(11)]
        t_sg = next((t for t in prove if libero(t)), 8.5)
        sotto = not libero(t_sg)            # c'è un cartellino del nome: la fascia va sotto, non sopra
        top_sg = 500 if sotto else 282
        handle = m.get("handle") or HANDLE.get(re.sub(r"_\d+\w*$", "", rl.slug), "@quartierinews")
        if t_sg + SEGUI_DUR >= cl.t0 - 3:
            t_sg = None
        if t_sg is not None:
            sb += (f'<div id="sg" style="position:absolute;left:120px;top:{top_sg}px;display:flex;align-items:center;gap:20px;opacity:0;'
                   f'padding:16px 34px 18px 18px;border-radius:999px;background:#0A0E16E8;box-shadow:0 14px 40px #0007">'
                   f'<i style="width:76px;height:76px;border-radius:50%;background:{acc};box-shadow:inset 0 0 0 5px #FBF6EC55;display:flex;'
                   f'align-items:center;justify-content:center;font:700 56px/1 Inter;color:{CREAM};font-style:normal">+</i>'
                   f'<div><p style="margin:0;font:800 40px/1.1 Inter;color:{CREAM};white-space:nowrap">Segui {esc(handle)}</p>'
                   f'<p style="margin:6px 0 0;font:italic 400 34px/1.1 \'Instrument Serif\';color:{GOLD};white-space:nowrap">le storie delle tue vie, due volte a settimana</p></div></div>')
            sj += ('' if sotto else f'\ntl.to("#et", {{ opacity: 0, duration: 0.2 }}, {r(t_sg)});') + (f' tl.fromTo("#sg", {{ opacity: 0, x: -40 }}, {{ opacity: 1, x: 0, duration: 0.4, ease: "power3.out" }}, {r(t_sg)});'
                   f'\ntl.to("#sg", {{ opacity: 0, duration: 0.3 }}, {r(t_sg + SEGUI_DUR - 0.3)});' + ('' if sotto else f' tl.to("#et", {{ opacity: 1, duration: 0.3 }}, {r(t_sg + SEGUI_DUR)});'))
        print(f"invito a seguire: {t_sg} s" if t_sg is not None else "invito a seguire: nessun posto libero", file=sys.stderr)
    comps["sopra"] = scene("sopra", rl.t_end, "", sb, sj)

    # ------------------------------------------------------------------ index.html
    hosts = ""
    for z, (cid, a, d) in enumerate(clips):
        hosts += (f'      <div id="{cid}" class="clip" data-composition-id="{cid}" data-composition-src="compositions/{cid}.html" '
                  f'data-start="{r(a)}" data-duration="{r(d)}" data-track-index="{1 + z % 2}" data-track-kind="graphics" style="z-index:{1 + z}"></div>\n')
    for cid, a, d, tr, zi in (("sottotitoli", 0, rl.t_end, 3, 60), ("sopra", 0, rl.t_end, 4, 70), ("fine", ec0, ecd, 5, 80)):
        hosts += (f'      <div id="{cid}" class="clip" data-composition-id="{cid}" data-composition-src="compositions/{cid}.html" '
                  f'data-start="{r(a)}" data-duration="{r(d)}" data-track-index="{tr}" data-track-kind="graphics" style="z-index:{zi}"></div>\n')
    audio = f'      <audio id="mix" class="clip" src="assets/audio/mix.wav" data-start="0" data-duration="{r(rl.dur)}" data-track-index="10" data-volume="1"></audio>\n'
    os.makedirs(f"{HF}/compositions", exist_ok=True)
    for k, v in comps.items():
        open(f"{HF}/compositions/{k}.html", "w").write(v)
    open(f"{HF}/index.html", "w").write(f"""<!doctype html>
<html lang="it" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <title>Chi era? · {esc(rl.slug)}</title>
    <script src="assets/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #000; }}
      #root {{ position: relative; width: 1080px; height: 1920px; overflow: hidden; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{r(rl.dur)}" data-width="1080" data-height="1920" data-fps="30">
{hosts}{audio}    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
""")
    scal = {"durata": r(rl.dur), "fine_voce": r(rl.t_voice_end), "domanda": r(cl.t_q),
            "scene": {cid: [r(a), r(a + d)] for cid, a, d in clips}}
    json.dump(scal, open(f"{HF}/scaletta.json", "w"), ensure_ascii=False, indent=1)
    print(json.dumps(scal, ensure_ascii=False))


if __name__ == "__main__":
    main()
