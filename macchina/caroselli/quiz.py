"""Caroselli dei quiz: «Una è falsa» (tavolo da gioco, tre carte, timbri VERO/FALSO) e «Il Quizzone» (insegna da telequiz,
domanda A/B/C, «Esatto!», raddoppio). Solo grafica disegnata dal codice: nessuna foto, nessun credito da gestire."""
import motore, yaml
from motore import esc

PAL_F = {"bg": "#0D4F35", "ink": "#FBF6EA", "acc": "#E3B04B", "line": "rgba(255,255,255,.22)", "card": "#FBF6EA", "red": "#C8352B", "green": "#1F7A4A"}
CSS_F = """
.s{background:radial-gradient(ellipse at 50% 40%,#16734D 0%,#0D4F35 55%,#083623 100%)}
.s:before{content:"";position:absolute;inset:0;opacity:.18;background-image:repeating-linear-gradient(45deg,rgba(0,0,0,.25) 0 2px,transparent 2px 6px)}
.c{background:var(--card);color:#1B1B1B;border-radius:34px;box-shadow:0 30px 60px rgba(0,0,0,.35);position:relative}
.c .k{position:absolute;font:400 70px/1 Anton;color:var(--red)}
.c .k.tl{left:34px;top:26px}.c .k.br{right:34px;bottom:26px;transform:rotate(180deg)}
.c .suit{position:absolute;font:400 60px/1 serif;color:var(--red)}
.back{background:repeating-linear-gradient(45deg,#7A1E19 0 14px,#9E2A22 14px 28px);border:14px solid var(--card)}
.cov{height:100%;display:flex;flex-direction:column;justify-content:flex-end;gap:26px;padding-bottom:20px}
.cov .fan{position:absolute;left:50%;top:40px;width:0;height:0}
.cov .fan .c{position:absolute;width:300px;height:420px;left:-150px;top:0}
.cov h1{font:400 150px/0.9 Anton;letter-spacing:.01em;color:var(--acc)}
.cov h2{font:800 58px/1.1 Inter}
.cov p{font:500 36px/1.35 Inter;opacity:.9}
.big{position:absolute;left:30px;right:30px;top:40px;bottom:30px;padding:120px 80px 90px;display:flex;flex-direction:column;justify-content:center;gap:30px}
.big .t{font:600 60px/1.22 Lora}
.big .q{font:700 30px Inter;letter-spacing:.16em;text-transform:uppercase;color:#7A6F60}
.three{display:flex;gap:30px;justify-content:center;margin:40px 0}
.three .c{width:270px;height:380px;display:flex;align-items:center;justify-content:center;font:400 190px/1 Anton;color:var(--red)}
.mid{height:100%;display:flex;flex-direction:column;justify-content:center;gap:24px;text-align:center}
.mid h2{font:400 130px/0.95 Anton;color:var(--acc)}
.mid p{font:600 42px/1.3 Inter}
.ans{position:absolute;left:30px;right:30px;top:40px;bottom:30px;padding:110px 70px 80px;display:flex;flex-direction:column;gap:28px}
.ans .lab{font:400 92px/1 Anton;color:var(--red)}
.ans .orig{font:500 italic 38px/1.3 Lora;color:#6F665A;text-decoration:line-through;text-decoration-thickness:3px}
.ans .ver{font:600 48px/1.25 Lora;max-width:700px}
.stamp{position:absolute;font:400 84px/1 Anton;letter-spacing:.06em;border:10px solid currentColor;border-radius:18px;padding:6px 28px 0;transform:rotate(-14deg);opacity:.88}
.stamp.f{color:var(--red);right:40px;bottom:190px}
.vv{display:flex;gap:22px;margin-top:auto}
.vv div{flex:1;border:4px solid var(--green);color:var(--green);border-radius:16px;padding:14px 18px;font:700 28px/1.3 Inter}
.src{height:100%;display:flex;flex-direction:column;justify-content:center;gap:36px}
.src h2{font:400 120px/0.95 Anton;color:var(--acc)}
.src p{font:600 42px/1.3 Inter}
.src small{font:500 28px/1.45 Inter;opacity:.75;border-top:2px solid var(--line);padding-top:24px}
"""

def carta(n, testo=None, extra=""):
    return f'<div class="c" {extra}><span class="k tl">{n}</span><span class="k br">{n}</span>{testo or ""}</div>'

def una_e_falsa(acc, d, cartella):
    ap = acc["apertura"]
    fan = "".join(f'<div class="c back" style="transform:translateX({x}px) rotate({r}deg);top:{t}px"></div>'
                  for x, r, t in [(-230, -14, 40), (0, 0, 0), (230, 14, 40)])
    s = [f'<div class="cov"><div class="fan">{fan}</div><h1>Una è falsa</h1><h2>Tre cose sul {esc(ap)}.</h2>'
         f'<p>Due sono vere. Una me la sono inventata.<br>Scorri e scegli.</p></div>'
         if not ap.startswith("quartieri") else
         f'<div class="cov"><div class="fan">{fan}</div><h1>Una è falsa</h1><h2>Tre cose sui {esc(ap)}.</h2>'
         f'<p>Due sono vere. Una me la sono inventata.<br>Scorri e scegli.</p></div>']
    if not ap.startswith("quartiere") and not ap.startswith("quartieri"):
        s[0] = s[0].replace(f"Tre cose sul {esc(ap)}.", f"Tre cose su {esc(ap)}.")
    for i, t in enumerate(d["carte"], 1):
        s.append(f'<div class="c big"><span class="k tl">{i}</span><span class="k br">{i}</span>'
                 f'<div class="q">Carta {i} · vera o falsa?</div><div class="t">{esc(t)}</div></div>')
    s.append(f'<div class="mid"><h2>Quale è falsa?</h2><div class="three">{"".join(carta(i, str(i)).replace("</div>", "", 0) for i in (1, 2, 3))}</div>'
             f'<p>Scrivi 1, 2 o 3 nei commenti.<br>Poi scorri.</p></div>')
    f = d["falsa"]; vere = [i for i in (1, 2, 3) if i != f]
    s.append(f'<div class="c ans"><span class="stamp f">FALSO</span><div class="lab">La falsa è la {f}</div>'
             f'<div class="orig">{esc(d["carte"][f-1])}</div><div class="ver">{esc(d["verita"])}</div>'
             f'<div class="vv">{"".join(f"<div>Carta {i}: VERO</div>" for i in vere)}</div></div>')
    s.append(f'<div class="src"><h2>Ci sei cascato?</h2><p>Dimmi nei commenti quale avevi scelto.</p>'
             f'<small>Fonti: {esc(d["fonti"])}.</small></div>')
    return motore.rendi(s, CSS_F, cartella, "Una è falsa", acc["nome"], PAL_F)

PAL_Q = {"bg": "#16102E", "ink": "#FFF7E6", "acc": "#FFC83D", "line": "rgba(255,255,255,.2)", "card": "#231A4A", "mag": "#FF4F8B", "cy": "#47D7E8"}
CSS_Q = """
.s{background:radial-gradient(ellipse at 50% 0%,#3A2A7A 0%,#16102E 60%,#0C0820 100%)}
.s:after{content:"";position:absolute;left:-10%;right:-10%;bottom:-40px;height:380px;background:radial-gradient(ellipse at 50% 100%,rgba(255,79,139,.35),transparent 70%)}
.sign{border:10px solid var(--acc);border-radius:36px;padding:40px 30px 34px;text-align:center;position:relative;background:#1E1545;
  box-shadow:0 0 40px rgba(255,200,61,.55),inset 0 0 30px rgba(255,200,61,.25)}
.sign:before,.sign:after{content:"";position:absolute;left:18px;right:18px;height:14px;
  background:radial-gradient(circle,#FFF3C4 0 5px,transparent 6px) 0 0/40px 14px repeat-x}
.sign:before{top:-34px}.sign:after{bottom:-34px}
.sign h1{font:400 150px/0.9 Anton;color:var(--acc);text-shadow:0 0 24px rgba(255,200,61,.8)}
.cov{height:100%;display:flex;flex-direction:column;justify-content:center;gap:60px}
.cov .who{font:800 50px/1.15 Inter;text-align:center}
.cov .year{font:400 210px/0.9 Anton;text-align:center;color:var(--mag);text-shadow:0 0 30px rgba(255,79,139,.6)}
.cov .tema{align-self:center;font:700 32px Inter;letter-spacing:.14em;text-transform:uppercase;border:3px solid var(--cy);color:var(--cy);border-radius:999px;padding:12px 30px}
.qq{height:100%;display:flex;flex-direction:column;gap:30px;justify-content:center}
.qq .lab{font:700 30px Inter;letter-spacing:.18em;text-transform:uppercase;color:var(--cy)}
.qq h2{font:800 56px/1.2 Inter}
.opt{display:flex;align-items:center;gap:26px;background:var(--card);border:4px solid rgba(255,255,255,.25);border-radius:999px;padding:22px 34px;font:700 42px/1.2 Inter}
.opt b{flex:none;width:76px;height:76px;border-radius:50%;background:var(--acc);color:#16102E;display:flex;align-items:center;justify-content:center;font:400 52px Anton}
.opt.ok{border-color:#3EE08F;background:#174C38}.opt.ok b{background:#3EE08F}
.opt.no{opacity:.35}
.hint{font:600 34px Inter;color:var(--acc);text-align:center;margin-top:10px}
.esatto{font:400 170px/0.9 Anton;color:#3EE08F;text-shadow:0 0 30px rgba(62,224,143,.6)}
.spieg{font:500 40px/1.4 Inter}
.rad{font:400 150px/0.9 Anton;color:var(--mag);text-shadow:0 0 30px rgba(255,79,139,.6)}
.src{height:100%;display:flex;flex-direction:column;justify-content:center;gap:36px}
.src h2{font:400 120px/0.95 Anton;color:var(--acc)}
.src p{font:600 42px/1.3 Inter}
.src small{font:500 28px/1.45 Inter;opacity:.75;border-top:2px solid var(--line);padding-top:24px}
"""

def quizzone(acc, d, cartella):
    L = "ABC"
    s = [f'<div class="cov"><div class="sign"><h1>Il Quizzone</h1></div><div class="who">del {esc(acc["apertura"]) if acc["apertura"].startswith("quartiere") else "quartiere " + esc(acc["apertura"])}</div>'
         f'<div class="year">{esc(d["anno"])}</div><div class="tema">Tema di oggi: {esc(d["tema"])}</div></div>']
    opts = "".join(f'<div class="opt"><b>{L[i]}</b>{esc(o)}</div>' for i, o in enumerate(d["opzioni"]))
    s.append(f'<div class="qq"><div class="lab">{esc(d["anno"])} · {esc(d["luogo"])}</div><h2>{esc(d["domanda"])}</h2>{opts}'
             f'<div class="hint">Hai 5 secondi. Poi scorri.</div></div>')
    opts2 = "".join(f'<div class="opt {"ok" if i == d["giusta"] else "no"}"><b>{L[i]}</b>{esc(o)}</div>' for i, o in enumerate(d["opzioni"]))
    s.append(f'<div class="qq"><div class="esatto">Esatto!</div>{opts2}<div class="spieg">{esc(d["spiegazione"])}</div></div>')
    s.append(f'<div class="qq"><div class="rad">Raddoppio!</div><h2>{esc(d["raddoppio"])}</h2><div class="hint">Rispondi nei commenti.</div></div>')
    s.append(f'<div class="src"><h2>Ci hai preso?</h2><p>Scrivi nei commenti la tua risposta al raddoppio.</p><small>Fonti: {esc(d["fonti"])}.</small></div>')
    return motore.rendi(s, CSS_Q, cartella, "Il Quizzone", acc["nome"], PAL_Q)
