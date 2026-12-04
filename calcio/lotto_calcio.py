"""Le due rubriche del calcio per tutti gli account «da vicino» con HyperFrames: un modello per rubrica,
i quartieri come variabili, un solo `render --batch` per rubrica.

  venerdì  «Tutti al campo»             modello lotto/tutti-al-campo  (Stadium, 31,65 s)
  martedì  «La schedina del quartiere»  modello lotto/schedina        (Pancho, 35,94 s)

Per ogni quartiere (dati/<slug>.json, da quartieri_dati.py) questo script:
  - calcola la scaletta sul battito e le misure dei testi (fontTools), che il modello legge dalla variabile «dati»;
  - mescola musica ed effetti in una traccia sola per quartiere (gli effetti seguono la scaletta), a -14 LUFS;
  - scrive le righe del lotto (batch-venerdi.json, batch-martedi.json) e le didascalie (didascalie-<rubrica>.md).
Il modello costruisce schede, righe e timeline da window.__hyperframes.getVariables(); il default è Montesacro.

  python3 lotto_calcio.py --solo venerdi     (oppure --solo martedi; senza --solo fa entrambe)
  bash render_lotto.sh venerdi
"""
import argparse, datetime as dt, html, json, math, os, re, shutil, subprocess, sys
import numpy as np
from fontTools.ttLib import TTFont

import config
import musica_calcio

C = config.COMUNI
LOTTO = config.LOTTO
EFF = config.EFFETTI
QUARTIERI = ['prati', 'montesacro', 'centocelle', 'garbatella', 'ostia', 'monteverde']
DEFAULT = 'montesacro'
FONTS = ['anton-latin-400-normal', 'bebas-neue-latin-400-normal', 'instrument-serif-latin-400-italic', 'roboto-condensed-latin-400-normal',
         'roboto-condensed-latin-700-normal', 'caveat-latin-700-normal', 'barlow-condensed-latin-500-normal', 'barlow-condensed-latin-600-italic',
         'barlow-condensed-latin-700-italic', 'barlow-condensed-latin-800-italic', 'barlow-condensed-latin-900-italic']
GIORNI = config.GIORNI
MESI = config.MESI

_fc = {}


def tw(font, text, size):
    if font not in _fc:
        f = TTFont(f'{C}/fonts/{font}.woff2')
        _fc[font] = (f.getBestCmap(), f['hmtx'], f['head'].unitsPerEm)
    cmap, hm, upm = _fc[font]
    return sum(hm[cmap.get(ord(c), cmap[ord(' ')])][0] for c in text) / upm * size


def fit(font, text, width, base, low=28):
    s = base
    while s > low and tw(font, text, s) > width:
        s -= 1
    return s


ANTON, BEBAS, ISER, CB = 'anton-latin-400-normal', 'bebas-neue-latin-400-normal', 'instrument-serif-latin-400-italic', 'roboto-condensed-latin-700-normal'
B9, B8, B7, CAV = 'barlow-condensed-latin-900-italic', 'barlow-condensed-latin-800-italic', 'barlow-condensed-latin-700-italic', 'caveat-latin-700-normal'
d_ = lambda s: dt.date.fromisoformat(s)
giorno = lambda s: f'{GIORNI[d_(s).weekday()]} {d_(s).day} {MESI[d_(s).month - 1]}'


def intervallo(a, b):
    a, b = d_(a), d_(b)
    if a == b:
        return f'{a.day} {MESI[a.month - 1]}'
    return f'{a.day}-{b.day} {MESI[b.month - 1]}' if a.month == b.month else f'{a.day} {MESI[a.month - 1]} - {b.day} {MESI[b.month - 1]}'


def weekend(finestra):
    """Sabato e domenica della finestra venerdì-lunedì: l'etichetta del weekend li comprende sempre."""
    v = d_(finestra[0])
    return (v + dt.timedelta(1)).isoformat(), (v + dt.timedelta(2)).isoformat()


def badge(q):
    """Larghezza del marchio «QUARTIERE da vicino» (Bebas 52 + Instrument Serif 48, margini 24)."""
    return round(48 + tw(BEBAS, q.upper(), 52) + 12 + tw(ISER, 'da vicino', 48) + 4)


# ------------------------------------------------------------------ audio: musica + effetti in una traccia
SR = 48000


def pcm(path, start=0.0, dur=None):
    cmd = ['ffmpeg', '-v', 'error', '-ss', str(start), '-i', path] + (['-t', str(dur)] if dur else []) + ['-f', 'f32le', '-ac', '2', '-ar', str(SR), '-']
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, dtype=np.float32).reshape(-1, 2).copy()


_peak = {}


def lev(path):
    if path not in _peak:
        x = pcm(path)
        _peak[path] = 10 ** ((-3 - 20 * math.log10(max(1e-6, float(np.abs(x).max())))) / 20)
    return _peak[path]


def mix(musica, eventi, total, out):
    """eventi: (file, tempo, dB, durata o None, inizio nel file, dissolvenza finale)"""
    y = np.zeros((int(total * SR) + SR, 2), np.float32)
    m = pcm(musica)
    y[:len(m)] += m[:len(y)]
    for f, t, g, d, ms, fo in eventi:
        x = pcm(f, ms, d) * lev(f) * 10 ** (g / 20)
        if fo:
            n = min(len(x), int(fo * SR)); x[-n:] *= np.linspace(1, 0, n)[:, None]
        i = int(t * SR); j = min(len(y), i + len(x))
        y[i:j] += x[:j - i]
    y = y[:int(total * SR)]
    tmp = out + '.raw.wav'
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-i', '-', tmp], input=y.tobytes(), check=True)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', tmp, '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', str(SR), '-c:a', 'pcm_s16le', out], check=True)
    os.remove(tmp)


def sfx(nome):
    f = os.path.join(EFF, nome)
    if not os.path.exists(f):
        raise SystemExit(f'Manca {f}: clonare QuartieriNews/da-vicino-materiali e impostare QN_MATERIALI')
    return f


# ------------------------------------------------------------------ dati dei quartieri
DATI = {s: json.load(open(os.path.join(config.DATI, f'{s}.json'))) for s in QUARTIERI}


def prepara_progetto(nome):
    p = f'{LOTTO}/{nome}'
    for d in ('assets/img', 'assets/audio', 'assets/fonts'):
        os.makedirs(f'{p}/{d}', exist_ok=True)
    for f in ('hyperframes.json', 'package.json'):
        shutil.copy(os.path.join(config.MODELLI, 'progetto', f), f'{p}/{f}')
    json.dump({'name': nome}, open(f'{p}/meta.json', 'w'))
    for f in FONTS:
        shutil.copy(f'{C}/fonts/{f}.woff2', f'{p}/assets/fonts/{f}.woff2')
    shutil.copy(f'{C}/gsap.min.js', f'{p}/assets/gsap.min.js')
    return p


def var_attr(variabili):
    return html.escape(json.dumps(variabili, ensure_ascii=False), quote=True)


FONTFACE = '''
@font-face{font-family:Anton;src:url(assets/fonts/anton-latin-400-normal.woff2)}
@font-face{font-family:Bebas;src:url(assets/fonts/bebas-neue-latin-400-normal.woff2)}
@font-face{font-family:ISerif;font-style:italic;src:url(assets/fonts/instrument-serif-latin-400-italic.woff2)}
@font-face{font-family:Cond;font-weight:400;src:url(assets/fonts/roboto-condensed-latin-400-normal.woff2)}
@font-face{font-family:Cond;font-weight:700;src:url(assets/fonts/roboto-condensed-latin-700-normal.woff2)}
@font-face{font-family:Pen;font-weight:700;src:url(assets/fonts/caveat-latin-700-normal.woff2)}
@font-face{font-family:Bar;font-style:normal;font-weight:500;src:url(assets/fonts/barlow-condensed-latin-500-normal.woff2)}
@font-face{font-family:Bar;font-style:italic;font-weight:600;src:url(assets/fonts/barlow-condensed-latin-600-italic.woff2)}
@font-face{font-family:Bar;font-style:italic;font-weight:700;src:url(assets/fonts/barlow-condensed-latin-700-italic.woff2)}
@font-face{font-family:Bar;font-style:italic;font-weight:800;src:url(assets/fonts/barlow-condensed-latin-800-italic.woff2)}
@font-face{font-family:Bar;font-style:italic;font-weight:900;src:url(assets/fonts/barlow-condensed-latin-900-italic.woff2)}
'''

# cartello finale del marchio (uguale nelle due rubriche): fondo puntinato nel colore dell'account
FIN_CSS = '''
#fin{background:var(--acc)}
#fin .dots{position:absolute;inset:0;width:1080px;height:1920px}
#f1{position:absolute;left:120px;width:768px;top:330px;text-align:center;font-family:Bebas;line-height:1;color:var(--crema);letter-spacing:.01em;white-space:nowrap}
#f2{position:absolute;left:120px;width:768px;text-align:center;font-family:ISerif;font-style:italic;line-height:1;color:var(--oro);white-space:nowrap}
#f3{position:absolute;left:390px;width:300px;height:3px;background:#fbf6ec80}
#f4{position:absolute;left:120px;width:768px;text-align:center;font:italic 600 54px/1.14 Bar;color:var(--crema)}
#f5{position:absolute;left:120px;width:768px;text-align:center;font-family:Pen;font-weight:700;line-height:1;color:var(--oro);transform:rotate(-2deg)}
#f6{position:absolute;left:120px;width:768px;text-align:center}
#f6 b{display:block;font-family:Bebas;font-weight:400;line-height:1;color:var(--crema);letter-spacing:.02em}
#f6 i{display:block;margin-top:-6px;font:italic 400 84px/1 ISerif;color:var(--oro)}
#f7{position:absolute;left:120px;width:768px;text-align:center;font:500 34px/1.25 Bar;color:#fbf6ecd9}
'''

# puntini del kit, generati nel modello (stessa formula per tutti i colori: tonalità vicine al colore dell'account)
DOTS_JS = r'''
function puntini(hex, el) {
  const h2r = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16));
  const [r0, g0, b0] = h2r(hex);
  const sh = (c, k) => Math.max(0, Math.min(255, Math.round(c * k)));
  const tones = [[1.17, 1.15, 1.22], [0.88, 0.9, 0.95], [1.35, 1.29, 1.4], [0.8, 0.82, 0.86], [1.55, 1.43, 1.65], [2.15, 1.82, 2.4]]
    .map(([a, b, c]) => `rgb(${sh(r0, a)},${sh(g0, b)},${sh(b0, c)})`);
  const rr = k => { const x = Math.sin(k * 12.9898 + 11 * 78.233) * 43758.5453; return x - Math.floor(x); };
  let s = '';
  for (let k = 0; k < 650; k++) {
    const x = rr(k) * 1080, y = rr(k + 999) * 1920, d = 8 + rr(k + 77) * 9;
    const c = rr(k + 31) > 0.93 ? tones[5] : tones[Math.floor(rr(k + 13) * 5)];
    s += `<circle cx="${x.toFixed(0)}" cy="${y.toFixed(0)}" r="${(d / 2).toFixed(1)}" fill="${c}" fill-opacity="${(0.35 + rr(k + 5) * 0.4).toFixed(2)}"/>`;
  }
  el.innerHTML = s;
}
'''

VARS_JS = r'''
const HF = window.__hyperframes;
const HV = (HF && typeof HF.getVariables === 'function') ? (HF.getVariables() || {}) : {};
const V = Object.assign({}, DEF, HV);
const D = typeof V.dati === 'string' ? JSON.parse(V.dati) : V.dati;
const $ = s => document.querySelector(s);
const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
document.getElementById('root').style.setProperty('--acc', D.colore);
'''


def fin_layout(f1, f2, f5, brand):
    """Posizioni del cartello finale (come in «Tutti al campo»)."""
    y = 330
    return dict(f1=f1, f2=f2, f5=f5, brand=brand, y2=y + f1 + 4, y3=y + f1 + f2 + 40, y4=y + f1 + f2 + 70,
                y5=y + f1 + f2 + 210, y6=y + f1 + f2 + 320, y7=y + f1 + f2 + 530)


FIN_HTML = '''
        <svg class="dots" id="dots" viewBox="0 0 1080 1920" data-layout-ignore></svg>
        <p id="f1"></p><p id="f2"></p><i id="f3"></i><p id="f4"></p><p id="f5"></p>
        <div id="f6"><b></b><i>da vicino</i></div><p id="f7"></p>'''

FIN_JS = r'''
puntini(D.colore, $('#dots'));
const F = D.fin;
$('#f1').textContent = F.t1; $('#f1').style.fontSize = F.f1 + 'px';
$('#f2').textContent = F.t2; $('#f2').style.fontSize = F.f2 + 'px'; $('#f2').style.top = F.y2 + 'px';
$('#f3').style.top = F.y3 + 'px';
$('#f4').innerHTML = F.t4; $('#f4').style.top = F.y4 + 'px';
$('#f5').textContent = F.t5; $('#f5').style.fontSize = F.f5 + 'px'; $('#f5').style.top = F.y5 + 'px';
$('#f6 b').textContent = D.Q; $('#f6 b').style.fontSize = F.brand + 'px'; $('#f6').style.top = F.y6 + 'px';
$('#f7').innerHTML = F.t7; $('#f7').style.top = F.y7 + 'px';
'''

WHO_JS = r'''
const who = $('#who');
who.querySelector('b').textContent = D.Q;
who.style.width = D.who_w + 'px'; who.style.left = (540 - D.who_w / 2) + 'px';
'''


# ================================================================== VENERDÌ · «Tutti al campo»
P1 = 0.4587
B = lambda n: round(n * P1, 3)


def dati_venerdi(q):
    d = DATI[q]
    Q = d['quartiere'].upper()
    ps = d['venerdi']
    n = len(ps)
    seg = 42 // n
    T_M = [B(8 + seg * i) for i in range(n)]
    T_C, T_OFF = B(50), B(55)
    T_FIN = round(T_OFF + 0.45, 3)
    T_ROW = [B(2), B(3), B(4)][:n]
    date = [p['data'] for p in ps]
    sab, dom = weekend(d['finestra_venerdi'])
    wk = intervallo(min(date + [sab]), max(date + [dom]))
    what = f'Le partite in casa del weekend · {wk}'
    tsz = min(min(fit(B8, p['casa'].upper(), 452, 54), fit(B8, '– ' + p['ospite'].upper(), 452, 54)) for p in ps)
    partite = []
    for i, p in enumerate(ps):
        nsz = min(fit(B9, p['casa'].upper(), 600, 78), fit(B9, p['ospite'].upper(), 600, 78))
        partite.append(dict(
            casa=p['casa'].upper(), ospite=p['ospite'].upper(), cat=p['cat'].upper(), sig=GIORNI[d_(p['data']).weekday()][:3].upper(),
            ora=p['ora'], giorno=giorno(p['data']).upper(), tsz=tsz, nsz=nsz, csz=fit(B8, p['campo'].upper(), 548, 50),
            campo=p['campo'].upper(), via=p['via'], perche=p['perche'].upper(), pc=(p['pc'].upper() + ' · IN CASA') if p['pc'] else 'IN CASA',
            po=p['po'].upper(), lc=p['lc'], lo=p['lo'], sc=p['sc'], so=p['so'], catsz=fit(B9, p['cat'].upper(), 600, 54, 34),
            whysz=fit(B8, p['perche'].upper(), 680, 42, 30)))
    fin = fin_layout(fit(BEBAS, 'IL CALCIO VERO', 740, 170), fit(ISER, 'si gioca nei quartieri.', 768, 112),
                     fit(CAV, 'Tagga chi viene con te!', 740, 70), fit(BEBAS, Q, 768, 112))
    fin.update(t1='Il calcio vero', t2='si gioca nei quartieri.', t4='Questo weekend vai al campo<br>e tifa la squadra del tuo quartiere.',
               t5='Tagga chi viene con te!', t7='Tutti al campo · ogni venerdì<br>Dati ufficiali LND')
    plan = dict(T_M=T_M, T_C=T_C, T_OFF=T_OFF, T_FIN=T_FIN, T_ROW=T_ROW, B1=B(1), B2=B(2), B3=B(3), B4=B(4), B6=B(6))
    dati = dict(Q=Q, colore=d['colore'], rubrica='Tutti al campo', what=what, what_size=fit(B8, what.upper(), 700, 44),
                who_w=badge(d['quartiere']), partite=partite, plan=plan, fin=fin)
    eventi = [(sfx('vip-pop-02.mp3'), t, -18, None, 0, 0) for t in T_ROW]
    for t in T_M:
        eventi += [(sfx('calcio-tv-zapping-01.mp3'), round(t - 0.04, 3), -15, None, 0, 0), (sfx('quiz-timbro-01.mp3'), round(t + B(3), 3), -12, None, 0, 0)]
    eventi += [(sfx('calcio-tv-zapping-01.mp3'), round(T_C - 0.04, 3), -15, None, 0, 0), (sfx('calcio-tv-spegnimento-01.mp3'), T_OFF, -7, None, 0, 0),
               (sfx('vip-whoosh-01.mp3'), round(T_FIN + 0.05, 3), -16, None, 0, 0), (sfx('vip-ding-01.mp3'), round(T_FIN + 1.9, 3), -18, None, 0, 0)]
    imgs = [x for p in ps for x in (p['lc'], p['lo']) if x]
    return dati, eventi, imgs, wk


V_CSS = '''
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#061638}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;--blu:#0B2C6E;--gia:#FFD200;--ros:#D7262E;--ros2:#A81C24;--bia:#FFFFFF;--cel:#9ED8FF;--crema:#FBF6EC;--oro:#F2C14E;--acc:#4F6B3A}
.scene{position:absolute;inset:0}
.rgb{text-shadow:-3px 0 #ff304a66,3px 0 #33e0ff66,6px 6px 0 #02081cb0}
#tv{background:radial-gradient(120% 70% at 50% 30%,#1b4fae 0%,#0d3380 40%,#071d4f 75%,#04112f 100%)}
#tv .rays{position:absolute;inset:0;background:repeating-conic-gradient(from 0deg at 50% 18%,#ffffff07 0 6deg,#0000 6deg 14deg)}
#tv .lamp{position:absolute;top:60px;width:420px;height:300px;background:radial-gradient(closest-side,#fff8d8c0,#ffe9a040 45%,#0000)}
#pitch{position:absolute;left:0;top:1200px;width:1080px;height:720px;filter:blur(1.2px) saturate(.9)}
#tv .fade{position:absolute;left:0;right:0;top:1100px;height:380px;background:linear-gradient(#071d4f00 0%,#071d4fe6 32%,#071d4f99 55%,#071d4f00 100%)}
#rub{position:absolute;left:120px;top:300px;width:768px;height:100px;text-align:center;font:italic 900 100px/100px Bar;color:var(--gia);text-transform:uppercase;transform-origin:0 0;white-space:nowrap}
#who{position:absolute;top:414px;height:64px;background:var(--acc);display:flex;align-items:baseline;justify-content:center;gap:12px;padding-top:6px;transform-origin:100% 0;box-shadow:5px 5px 0 #02081cb0;border-radius:6px}
#who b{font:400 52px/52px Bebas;color:var(--crema);letter-spacing:.02em}
#who i{font:italic 400 48px/52px ISerif;color:var(--oro)}
#what{position:absolute;left:120px;top:504px;width:768px;height:66px;background:var(--bia);clip-path:polygon(2.2% 0,100% 0,97.8% 100%,0 100%);display:flex;align-items:center;justify-content:center;font-style:italic;font-weight:800;font-family:Bar;line-height:1;color:var(--blu);text-transform:uppercase;white-space:nowrap}
.row{position:absolute;left:120px;width:768px;height:176px;display:flex;gap:12px}
.r-ora{flex:none;width:170px;height:176px;background:var(--gia);color:var(--blu);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:4px;font:italic 900 72px/1 Bar;box-shadow:6px 6px 0 #02081cb0;clip-path:polygon(6% 0,100% 0,94% 100%,0 100%)}
.r-ora small{font:italic 800 36px/1 Bar;color:var(--ros2);letter-spacing:.06em}
.r-box{flex:1;height:176px;padding:20px 20px 0 18px;background:linear-gradient(90deg,#03123ad9,#03123a99);border-left:6px solid var(--gia)}
.r-t{font-style:italic;font-weight:800;font-family:Bar;line-height:1.02;color:var(--bia);white-space:nowrap}
.r-t i{color:var(--cel);font-style:italic}
.r-s{margin-top:10px;font:italic 700 30px/1 Bar;color:var(--gia);white-space:nowrap;letter-spacing:.02em}
.cat{position:absolute;left:120px;top:388px;width:768px;height:74px;display:flex;gap:12px}
.cat-t{flex:1;background:var(--ros);color:var(--bia);font-style:italic;font-weight:900;font-family:Bar;line-height:76px;padding-left:28px;clip-path:polygon(2.5% 0,100% 0,97.5% 100%,0 100%);white-space:nowrap}
.cat-n{flex:none;width:112px;background:var(--bia);color:var(--blu);font:italic 900 50px/76px Bar;text-align:center;clip-path:polygon(10% 0,100% 0,90% 100%,0 100%)}
.why{position:absolute;left:150px;top:474px;height:62px;padding:0 26px;background:var(--gia);color:var(--blu);font-style:italic;font-weight:800;font-family:Bar;line-height:64px;white-space:nowrap;transform:rotate(-1.5deg);box-shadow:6px 6px 0 #02081cb0}
.team{position:absolute;left:120px;width:768px;height:134px;display:flex;align-items:center;gap:22px}
.cr{flex:none;width:124px;height:124px;border-radius:50%;background:#f7f5ee;box-shadow:inset 0 0 0 6px var(--gia),inset 0 0 0 12px #f7f5ee,inset 0 0 0 15px var(--blu),5px 5px 0 #02081cb0;display:grid;place-items:center;overflow:hidden}
.cr img{width:88px;height:88px;object-fit:contain}
.cr-sig b{font:italic 900 60px/1 Bar;color:var(--blu)}
.t-n{font-family:Bar;font-style:italic;font-weight:900;line-height:1;color:var(--bia);white-space:nowrap}
.t-p{margin-top:6px;font:italic 700 30px/1 Bar;color:var(--cel);letter-spacing:.03em;white-space:nowrap}
.vs{position:absolute;left:112px;width:140px;top:697px;text-align:center;font:italic 800 34px/1 Bar;color:var(--gia);letter-spacing:.06em;text-transform:uppercase}
.info{position:absolute;left:120px;top:890px;width:768px;height:350px;background:#f7f5ee;box-shadow:8px 8px 0 #02081cb0;text-align:center;color:var(--blu);overflow:hidden}
.i-day{height:66px;background:var(--blu);color:var(--bia);font:italic 900 48px/68px Bar;letter-spacing:.03em;border-bottom:6px solid var(--gia)}
.i-ora{display:inline-block;margin-top:8px;height:150px;font:italic 900 158px/150px Bar;color:var(--blu);white-space:nowrap}
.i-ora small{font-size:58px;margin-right:16px;color:#A81C24;vertical-align:62px}
.i-campo{margin-top:0;font-family:Bar;font-style:italic;font-weight:800;line-height:1.05;white-space:nowrap}
.i-via{margin-top:6px;font:500 38px/1 Bar;color:#3a3f4d}
.cp{position:absolute;left:120px;width:768px;text-align:center;font-family:Bar;font-style:italic;font-weight:900;text-transform:uppercase;white-space:nowrap}
#cp1{top:400px;font-size:118px;line-height:1;color:var(--bia)}
#cp2{top:528px;font-size:184px;line-height:1;color:var(--gia)}
#cp3{top:716px;font-size:112px;line-height:1;color:var(--bia)}
#scan{position:absolute;inset:0;background:repeating-linear-gradient(0deg,#0000 0 3px,#00000030 3px 5px)}
#vign{position:absolute;inset:0;background:radial-gradient(130% 95% at 50% 45%,#0000 58%,#000a 100%)}
#glass{position:absolute;inset:0;background:linear-gradient(160deg,#ffffff12 0%,#ffffff00 32%)}
#static{position:absolute;inset:0;background:url("data:image/svg+xml;utf8,%3Csvg xmlns='http://www.w3.org/2000/svg' width='360' height='360'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.95' numOctaves='2' stitchTiles='stitch'/%3E%3CfeColorMatrix type='saturate' values='0'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E");background-size:360px 360px;opacity:0;mix-blend-mode:screen}
#roll{position:absolute;left:0;right:0;top:-200px;height:160px;background:linear-gradient(#fff0,#ffffff30,#fff0);opacity:0}
#crt-a,#crt-b{position:absolute;left:0;right:0;height:0;background:#000}
#crt-a{top:0}
#crt-b{bottom:0}
#crt-l{position:absolute;left:0;top:957px;width:1080px;height:6px;background:#fff;box-shadow:0 0 18px 6px #cfe8ff,0 0 60px 12px #6fa8ff80;opacity:0}
'''


def campo_svg():
    Hh, top_l, top_r, bot_l, bot_r = 720, 250, 830, -260, 1340
    X = lambda t, side: (top_l + (bot_l - top_l) * t) if side == 0 else (top_r + (bot_r - top_r) * t)
    ys = [Hh * (k / 9) ** 1.55 for k in range(10)]
    bands = ''
    for k in range(9):
        t0, t1 = ys[k] / Hh, ys[k + 1] / Hh
        col = '#2e7a3c' if k % 2 else '#37894a'
        bands += f'<polygon points="{X(t0,0):.0f},{ys[k]:.0f} {X(t0,1):.0f},{ys[k]:.0f} {X(t1,1):.0f},{ys[k+1]:.0f} {X(t1,0):.0f},{ys[k+1]:.0f}" fill="{col}"/>'
    m = 0.035
    lx = lambda t, side: X(t, side) + (1 if side == 0 else -1) * (bot_r - bot_l) * m * (0.45 + t)
    yl = lambda t: Hh * t
    lines = (f'<polyline points="{lx(0,0):.0f},0 {lx(1,0):.0f},{Hh} " />'
             f'<polyline points="{lx(0,1):.0f},0 {lx(1,1):.0f},{Hh}" />'
             f'<line x1="{lx(.06,0):.0f}" y1="{yl(.06):.0f}" x2="{lx(.06,1):.0f}" y2="{yl(.06):.0f}"/>'
             f'<ellipse cx="540" cy="{yl(.06):.0f}" rx="120" ry="16"/>'
             f'<polyline points="300,{Hh} 380,{yl(.62):.0f} 700,{yl(.62):.0f} 780,{Hh}"/>'
             f'<polyline points="430,{Hh} 455,{yl(.84):.0f} 625,{yl(.84):.0f} 650,{Hh}"/>')
    return (f'<svg id="pitch" viewBox="0 0 1080 {Hh}" preserveAspectRatio="none" data-layout-ignore>{bands}'
            f'<g fill="none" stroke="#f4f1e6" stroke-opacity=".75" stroke-width="5">{lines}</g></svg>')


V_JS = r'''
const P = D.plan, N = D.partite.length;
$('#rub').textContent = D.rubrica;
$('#what').textContent = D.what; $('#what').style.fontSize = D.what_size + 'px';
const crest = (img, sig) => img ? `<span class="cr"><img src="assets/img/${img}" alt=""></span>` : `<span class="cr cr-sig"><b>${esc(sig)}</b></span>`;
let rows = '', scenes = '';
D.partite.forEach((p, i) => {
  rows += `<div class="row" id="r${i}" style="top:${600 + i * 200}px"><div class="r-ora" id="r${i}-o"><small>${p.sig}</small>${p.ora}</div>
    <div class="r-box"><p class="r-t" style="font-size:${p.tsz}px">${esc(p.casa)}</p><p class="r-t" style="font-size:${p.tsz}px"><i>–</i> ${esc(p.ospite)}</p>
    <p class="r-s">${esc(p.cat)}</p></div></div>`;
  scenes += `<div class="scene" id="m${i}" style="z-index:${10 + i};visibility:hidden">
    <div class="cat" id="m${i}-cat"><span class="cat-t" style="font-size:${p.catsz}px">${esc(p.cat)}</span><span class="cat-n">${i + 1}/${N}</span></div>
    <div class="team" id="m${i}-c" style="top:560px">${crest(p.lc, p.sc)}<div><p class="t-n" style="font-size:${p.nsz}px">${esc(p.casa)}</p><p class="t-p">${esc(p.pc)}</p></div></div>
    <p class="vs" id="m${i}-vs">contro</p>
    <div class="team" id="m${i}-o" style="top:736px">${crest(p.lo, p.so)}<div><p class="t-n" style="font-size:${p.nsz}px">${esc(p.ospite)}</p><p class="t-p">${esc(p.po)}</p></div></div>
    <div class="info" id="m${i}-i"><p class="i-day">${esc(p.giorno)}</p><p class="i-ora" id="m${i}-h"><small>ORE</small>${p.ora}</p>
      <p class="i-campo" style="font-size:${p.csz}px">${esc(p.campo)}</p><p class="i-via">${esc(p.via)}</p></div>
    <p class="why" id="m${i}-w" style="font-size:${p.whysz}px">${esc(p.perche)}</p></div>`;
});
$('#rows').innerHTML = rows;
$('#scenes').innerHTML = scenes;

const r = x => +x.toFixed(3);
const tl = gsap.timeline({ paused: true });
tl.fromTo('#tv .rays', { rotation: -3 }, { rotation: 3, duration: P.T_OFF, ease: 'none', transformOrigin: '50% 18%' }, 0);
tl.fromTo('#pitch', { scale: 1.08 }, { scale: 1, duration: P.T_OFF, ease: 'none', transformOrigin: '50% 0' }, 0);
tl.fromTo('.lamp', { opacity: 0.75 }, { opacity: 1, duration: P.B2, ease: 'sine.inOut', yoyo: true, repeat: Math.floor(P.T_OFF / P.B2) }, 0);
tl.fromTo('#rub', { scale: 1.06, opacity: 1 }, { scale: 1, duration: 0.25, ease: 'power3.out', transformOrigin: '50% 50%' }, 0);
tl.set('#rub', { transformOrigin: '0 0' }, 0.3);
tl.fromTo('#who', { opacity: 0, x: -60 }, { opacity: 1, x: 0, duration: 0.28, ease: 'power3.out' }, 0.3);
tl.fromTo('#what', { opacity: 0, scaleX: 0.2 }, { opacity: 1, scaleX: 1, duration: 0.25, ease: 'power3.out' }, 0.6);
P.T_ROW.forEach((t, i) => {
  tl.fromTo('#r' + i, { opacity: 0, x: 140 }, { opacity: 1, x: 0, duration: 0.26, ease: 'power3.out' }, t);
  tl.fromTo('#r' + i + '-o', { scaleY: 0 }, { scaleY: 1, duration: 0.2, ease: 'back.out(2)' }, r(t + 0.08));
});
tl.fromTo('.r-ora', { scale: 1 }, { scale: 1.05, duration: P.B1, ease: 'sine.inOut', yoyo: true, repeat: 1, stagger: 0.05 }, P.B6);
const T0 = P.T_M[0];
const shift = 888 - (540 + D.who_w / 2);
tl.to('#rub', { scale: 0.46, duration: 0.4, ease: 'power3.inOut' }, r(T0 - 0.1));
tl.to('#who', { x: shift, y: -114, scale: 0.72, duration: 0.4, ease: 'power3.inOut' }, r(T0 - 0.1));
tl.to(['#what', '.row'], { opacity: 0, duration: 0.12 }, r(T0 - 0.02));
tl.set('#pal', { visibility: 'hidden' }, r(T0 + 0.15));
function zap(t, primo) {
  const ir = primo ? {} : { immediateRender: false };
  tl.fromTo('#static', { opacity: 0 }, Object.assign({ opacity: 0.8, duration: 0.06, ease: 'none' }, ir), r(t - 0.06));
  tl.fromTo('#static', { backgroundPosition: '0px 0px' }, Object.assign({ backgroundPosition: '731px 419px', duration: 0.3, ease: 'steps(9)' }, ir), r(t - 0.06));
  tl.to('#static', { opacity: 0, duration: 0.22, ease: 'power1.in' }, r(t + 0.02));
  tl.fromTo('#roll', { opacity: 1, y: 0 }, Object.assign({ opacity: 0, y: 2300, duration: 0.32, ease: 'none' }, ir), r(t - 0.06));
}
const seg = (i) => (i < N - 1 ? P.T_M[i + 1] : P.T_C);
P.T_M.forEach((t, i) => {
  zap(t, i === 0);
  tl.set('#m' + i, { visibility: 'visible' }, t);
  tl.set('#m' + i, { visibility: 'hidden' }, r(seg(i) + 0.15));
  tl.fromTo('#m' + i + '-cat', { opacity: 0, x: -160 }, { opacity: 1, x: 0, duration: 0.3, ease: 'power3.out' }, r(t + 0.04));
  tl.fromTo(['#m' + i + '-c', '#m' + i + '-vs', '#m' + i + '-o'], { opacity: 0, x: 120 }, { opacity: 1, x: 0, duration: 0.3, stagger: 0.14, ease: 'power3.out' }, r(t + 0.16));
  tl.fromTo('#m' + i + '-i', { opacity: 0, y: 90 }, { opacity: 1, y: 0, duration: 0.34, ease: 'power3.out' }, r(t + 0.5));
  const reps = Math.max(1, Math.floor((seg(i) - t - P.B4) / P.B1) - 1);
  tl.fromTo('#m' + i + '-h', { scale: 1 }, { scale: 1.05, duration: P.B1, ease: 'sine.inOut', yoyo: true, repeat: reps | 1, transformOrigin: '50% 60%' }, r(t + P.B4));
  tl.fromTo('#m' + i + '-w', { opacity: 0, scale: 1.7, rotation: 8 }, { opacity: 1, scale: 1, rotation: -1.5, duration: 0.2, ease: 'back.out(2.2)' }, r(t + P.B3));
});
zap(P.T_C, false);
tl.set('#cap', { visibility: 'visible' }, P.T_C);
tl.fromTo('#cp1', { opacity: 0, x: -120 }, { opacity: 1, x: 0, duration: 0.25, ease: 'power3.out' }, r(P.T_C + 0.04));
tl.fromTo('#cp2', { opacity: 0, scale: 1.5 }, { opacity: 1, scale: 1, duration: 0.22, ease: 'back.out(2)' }, r(P.T_C + P.B1));
tl.fromTo('#cp3', { opacity: 0, x: 120 }, { opacity: 1, x: 0, duration: 0.25, ease: 'power3.out' }, r(P.T_C + P.B2));
tl.to('#crt-a', { height: 957, duration: 0.14, ease: 'power2.in' }, P.T_OFF);
tl.to('#crt-b', { height: 957, duration: 0.14, ease: 'power2.in' }, P.T_OFF);
tl.fromTo('#crt-l', { opacity: 0 }, { opacity: 1, duration: 0.08 }, r(P.T_OFF + 0.08));
tl.fromTo('#crt-l', { scaleX: 1 }, { scaleX: 0.006, duration: 0.18, ease: 'power3.in' }, r(P.T_OFF + 0.15));
tl.to('#crt-l', { opacity: 0, duration: 0.14 }, r(P.T_OFF + 0.33));
const TF = P.T_FIN;
tl.fromTo('#fin', { opacity: 0 }, { opacity: 1, duration: 0.3, ease: 'power1.out' }, TF);
tl.fromTo('#f1', { opacity: 0, y: 40 }, { opacity: 1, y: 0, duration: 0.4, ease: 'power3.out' }, r(TF + 0.1));
tl.fromTo('#f2', { opacity: 0, y: 40 }, { opacity: 1, y: 0, duration: 0.4, ease: 'power3.out' }, r(TF + 0.4));
tl.fromTo('#f3', { scaleX: 0 }, { scaleX: 1, duration: 0.4, ease: 'power2.out' }, r(TF + 0.7));
tl.fromTo('#f4', { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.35, ease: 'power3.out' }, r(TF + 0.9));
tl.fromTo('#f5', { opacity: 0, clipPath: 'inset(0 100% 0 0)' }, { opacity: 1, clipPath: 'inset(0 0% 0 0)', duration: 0.55, ease: 'none' }, r(TF + 1.4));
tl.fromTo('#f6', { opacity: 0, scale: 0.9 }, { opacity: 1, scale: 1, duration: 0.4, ease: 'back.out(1.6)' }, r(TF + 1.9));
tl.fromTo('#f7', { opacity: 0 }, { opacity: 1, duration: 0.35 }, r(TF + 2.1));
window.__timelines = window.__timelines || {};
window.__timelines['main'] = tl;
'''


def html_venerdi(defaults, total, P):
    T_OFF, T_FIN = P['T_OFF'], P['T_FIN']
    variabili = [dict(id='dati', type='string', label='Dati del quartiere (JSON)', default=defaults['dati']),
                 dict(id='audio', type='string', label='Traccia audio', default=defaults['audio']),
                 dict(id='file', type='string', label='Nome del file', default=defaults['file'])]
    lamp = '<i class="lamp" style="left:-120px" data-layout-ignore></i><i class="lamp" style="left:780px" data-layout-ignore></i>'
    return f'''<!doctype html>
<html lang="it" data-resolution="portrait" data-composition-variables="{var_attr(variabili)}">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <title>Tutti al campo · modello per i quartieri</title>
    <script src="assets/gsap.min.js"></script>
    <style>{FONTFACE}{V_CSS}{FIN_CSS}</style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{total}" data-width="1080" data-height="1920" data-fps="30">
      <div id="tv" class="clip scene" data-start="0" data-duration="{round(T_OFF + 0.3, 3)}" data-track-index="0" style="z-index:0">
        <div class="rays"></div>{lamp}
        {campo_svg()}
        <div class="fade"></div>
      </div>
      <div id="show" class="clip scene" data-start="0" data-duration="{round(T_OFF + 0.1, 3)}" data-track-index="1" style="z-index:8">
        <div id="pal" class="scene"><div id="what"></div><div id="rows"></div></div>
        <div id="scenes"></div>
        <div id="cap" class="scene" style="z-index:14;visibility:hidden">
          <p class="cp rgb" id="cp1">Queste partite</p><p class="cp rgb" id="cp2">in TV</p><p class="cp rgb" id="cp3">non le vedrai.</p>
        </div>
      </div>
      <div id="brand" class="clip scene" data-start="0" data-duration="{round(T_OFF + 0.05, 3)}" data-track-index="2" style="z-index:20">
        <p id="rub" class="rgb"></p>
        <div id="who"><b></b><i>da vicino</i></div>
      </div>
      <div id="fx" class="clip scene" data-start="0" data-duration="{round(T_OFF + 0.3, 3)}" data-track-index="3" style="z-index:30">
        <div id="static" data-layout-ignore></div><div id="roll" data-layout-ignore></div><div id="scan" data-layout-ignore></div><div id="vign" data-layout-ignore></div><div id="glass" data-layout-ignore></div>
      </div>
      <div id="crt" class="clip scene" data-start="{T_OFF}" data-duration="{round(T_FIN - T_OFF + 0.4, 3)}" data-track-index="4" style="z-index:40">
        <div id="crt-a"></div><div id="crt-b"></div><div id="crt-l"></div>
      </div>
      <div id="fin" class="clip scene" data-start="{T_FIN}" data-duration="{round(total - T_FIN, 3)}" data-track-index="5" style="z-index:50">{FIN_HTML}
      </div>
      <audio id="traccia" class="clip" src="{defaults['audio']}" data-var-src="audio" data-start="0" data-duration="{total}" data-track-index="20" data-volume="1"></audio>
    </div>
    <script>
const DEF = {json.dumps({k: defaults[k] for k in ('dati', 'audio', 'file')}, ensure_ascii=False)};
{VARS_JS}{DOTS_JS}{WHO_JS}{FIN_JS}{V_JS}
    </script>
  </body>
</html>
'''


# ================================================================== MARTEDÌ · «La schedina del quartiere»
P2, BB0 = musica_calcio.PANCHO['periodo'], musica_calcio.PANCHO['fase']
bt = lambda n: round(BB0 + n * P2, 3)
SX, SW, HEAD, ROWH, Y_ACT, Y_PRE = 100, 840, 280, 150, 750, 600
OFF = [0.2, 0.6, 1.0, 1.4, 1.8, 3.4, 3.8, 4.2]
segno = lambda gh, ga: '1' if gh > ga else ('2' if ga > gh else 'X')


def dati_martedi(q):
    d = DATI[q]
    Q = d['quartiere'].upper()
    rs = d['martedi']
    n = len(rs)
    k = max(3, 39 // n)
    T_ROW = [bt(5 + k * i) for i in range(n)]
    T_REC, T_FIN = bt(44), bt(49)
    PH = HEAD + ROWH * n + 80
    S_REC = round(min(0.372, 860 / PH), 4)
    date = [x['data'] for x in rs]
    sab, dom = weekend(d['finestra_martedi'])
    wk = intervallo(min(date + [sab]), max(date + [dom]))
    what = f'I risultati del weekend · {wk}'
    righe = []
    for x in rs:
        fs = min(fit(CB, x['casa'], 330, 44), fit(CB, x['ospite'], 330, 44))
        righe.append(dict(cat=x['cat'], casa=x['casa'], ospite=x['ospite'], gh=x['gh'], ga=x['ga'], ms=x['ms'], derby=x['derby'],
                          ast=x['stato'] == 'referto', s=segno(x['gh'], x['ga']), fs=fs))
    band = f'Le squadre di {d["quartiere"]}'
    fin = fin_layout(fit(BEBAS, "LA TUA SQUADRA C'È?", 740, 150), fit(ISER, 'taggala nei commenti.', 768, 108),
                     fit(CAV, 'Il calcio vero si gioca nei quartieri!', 740, 66), fit(BEBAS, Q, 768, 112))
    fin.update(t1="La tua squadra c'è?", t2='taggala nei commenti.', t4='Questo weekend vai al campo<br>a sostenerla.',
               t5='Il calcio vero si gioca nei quartieri!', t7='La schedina del quartiere · ogni martedì<br>Risultati LND')
    plan = dict(T_ROW=T_ROW, T_REC=T_REC, T_FIN=T_FIN, PH=PH, S_REC=S_REC, X_REC=124, Y_REC=380, k=k)
    dati = dict(Q=Q, colore=d['colore'], rubrica='La schedina del quartiere', what=what, what_size=fit(B8, what.upper(), 700, 44),
                rub_size=fit(B9, 'LA SCHEDINA DEL QUARTIERE', 760, 100), who_w=badge(d['quartiere']), band=band,
                band_size=fit(ANTON, band.upper(), 760, 58), leg=f'evidenziata la squadra di {d["quartiere"]}',
                leg_size=fit(CB, f'evidenziata la squadra di {d["quartiere"]}', 680, 32), aggiornato=config.giorno_mese(d['aggiornato']), righe=righe, plan=plan, fin=fin)
    eventi = [(sfx('quiz-carta-01.mp3'), 0.85, -11, None, 0, 0)]
    for i, t in enumerate(T_ROW):
        eventi += [(sfx('vip-pop-02.mp3'), round(t + 0.1, 3), -21, None, 0, 0),
                   (sfx('chi-era-penna-d-oca-01.mp3'), round(t + 0.62, 3), -17, 0.36, OFF[i % 8], 0.15),
                   (sfx('chi-era-penna-d-oca-01.mp3'), round(t + 0.95, 3), -19, 0.4, OFF[(i + 4) % 8], 0.15)]
        if rs[i]['derby']:
            eventi.append((sfx('quiz-timbro-01.mp3'), round(t + 1.35, 3), -9, None, 0, 0))
    eventi += [(sfx('vip-whoosh-01.mp3'), T_REC, -15, None, 0, 0), (sfx('vip-ding-01.mp3'), round(T_REC + 1.2, 3), -15, None, 0, 0),
               (sfx('vip-whoosh-01.mp3'), T_FIN, -15, None, 0, 0), (sfx('vip-ding-01.mp3'), round(T_FIN + 1.5, 3), -18, None, 0, 0)]
    return dati, eventi, wk


NOISE = ("url(\"data:image/svg+xml;utf8,%3Csvg xmlns='http://www.w3.org/2000/svg' width='400' height='400'%3E%3Cfilter id='n'%3E"
         "%3CfeTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='3' stitchTiles='stitch'/%3E%3CfeColorMatrix values='0 0 0 0 .3 0 0 0 0 .2 0 0 0 0 .2 0 0 0 .35 0'/%3E"
         "%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E\")")
GRAIN = ("url(\"data:image/svg+xml;utf8,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='1200'%3E%3Cfilter id='n'%3E"
         "%3CfeTurbulence type='fractalNoise' baseFrequency='.012 .35' numOctaves='3' seed='4'/%3E%3CfeColorMatrix values='0 0 0 0 .18 0 0 0 0 .09 0 0 0 0 .03 0 0 0 .7 0'/%3E"
         "%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E\")")

M_CSS = f'''
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:#5a3a22}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;--red:#D8343F;--red2:#B3202C;--pink:#F8D9DB;--blue:#1C7FC9;--ink:#171717;--pen:#1d3fb0;--paper:#FCF6F2;
  --gia:#FFD200;--blu:#0B2C6E;--crema:#FBF6EC;--oro:#F2C14E;--acc:#4F6B3A}}
.scene{{position:absolute;inset:0}}
.rgb{{text-shadow:-3px 0 #ff304a55,3px 0 #33e0ff55}}
#table{{position:absolute;inset:0;background:{GRAIN},linear-gradient(100deg,#6b4326,#7c5130 40%,#5e3a20);background-size:300px 1200px,100% 100%}}
#table::after{{content:"";position:absolute;inset:0;background:radial-gradient(90% 60% at 50% 35%,#0000,#00000070)}}
#shadeb{{position:absolute;left:0;right:0;top:1250px;bottom:0;background:linear-gradient(#0000,#000000a0 260px,#000000c0)}}
#props{{position:absolute;inset:0;filter:blur(2.5px)}}
.paper{{position:absolute;left:-70px;top:1500px;width:520px;height:560px;background:{NOISE},#e9e6de;background-size:400px 400px,100% 100%;transform:rotate(9deg);box-shadow:0 14px 30px #0008}}
.paper i{{position:absolute;left:40px;height:12px;background:#0000002e}}
.saucer{{position:absolute;left:640px;top:1430px;width:380px;height:380px;border-radius:50%;background:radial-gradient(circle,#fff 0 50%,#ecebe6 51% 66%,#fafaf6 67% 92%,#cfcdc6 93%);box-shadow:0 18px 30px #0009}}
.cup{{position:absolute;left:715px;top:1505px;width:230px;height:230px;border-radius:50%;background:radial-gradient(circle,#3b2213 0 52%,#6b4423 53% 58%,#fff 59% 85%,#d8d6d0 86%);box-shadow:0 10px 18px #0007}}
.handle{{position:absolute;left:930px;top:1585px;width:90px;height:56px;border-radius:28px;background:#f4f3ef;box-shadow:0 8px 14px #0006}}
.lying{{position:absolute;left:330px;top:1700px;width:60px;height:420px;transform:rotate(-64deg);transform-origin:30px 0}}
#dim{{position:absolute;inset:0;background:#000;opacity:0}}
#slip{{position:absolute;left:{SX}px;top:0;width:{SW}px;background:{NOISE},var(--paper);background-size:400px 400px,100% 100%;box-shadow:0 24px 50px #000a,0 0 0 1px #0002;transform-origin:0 0}}
#slip .side{{position:absolute;right:0;top:0;bottom:0;width:40px;background:repeating-linear-gradient(#f3d6d9 0 {ROWH}px,#f9e8ea {ROWH}px {2 * ROWH}px);border-left:3px solid var(--red)}}
#slip .perf{{position:absolute;right:44px;top:0;bottom:0;border-left:4px dotted #c9b9b5}}
.band{{position:absolute;left:0;right:40px;top:22px;height:84px;background:var(--blue);color:#fff;text-align:center;font-family:Anton;line-height:86px;letter-spacing:.03em;text-transform:uppercase;white-space:nowrap}}
.leg{{position:absolute;left:24px;right:60px;top:120px;font-family:Cond;font-weight:700;line-height:1;color:var(--ink);white-space:nowrap}}
.leg i{{display:inline-block;width:56px;height:30px;margin-right:12px;vertical-align:-5px;background:var(--acc);border-radius:6px}}
.leg2{{position:absolute;left:24px;right:60px;top:166px;font:400 30px/1 Cond;color:#3b3b3b;white-space:nowrap}}
.leg2 b{{font:700 44px/0 Pen;color:var(--pen);margin-right:6px;vertical-align:-8px}}
.cols{{position:absolute;left:18px;right:56px;top:224px;height:44px;display:flex;align-items:center;font:400 28px/1 Bebas;letter-spacing:.08em;color:var(--red);border-bottom:3px solid var(--red)}}
.cols span:nth-child(1){{width:62px}}.cols span:nth-child(2){{width:352px}}.cols span:nth-child(3){{width:224px;text-align:center}}.cols span:nth-child(4){{flex:1;text-align:center}}
.row{{position:absolute;left:0;right:40px;height:{ROWH}px;border-bottom:2px dashed #d9b8bb}}
.row .notch{{position:absolute;left:-1px;top:57px;width:14px;height:36px;background:var(--ink)}}
.num{{position:absolute;left:18px;top:46px;width:52px;text-align:center;font:400 54px/1 Anton;color:var(--red)}}
.rcat{{position:absolute;left:80px;top:12px;font:400 30px/1 Bebas;letter-spacing:.06em;color:var(--red);text-transform:uppercase;white-space:nowrap}}
.tm{{position:absolute;left:80px;width:345px;white-space:nowrap;line-height:1}}
.tm-h{{top:48px}}.tm-a{{top:98px}}
.nm{{font-family:Cond;font-weight:700;color:var(--ink);padding:2px 8px 1px;margin-left:-8px;border-radius:6px;background:linear-gradient(var(--acc),var(--acc)) no-repeat 0 0/0% 100%}}
.ccs{{position:absolute;left:432px;top:46px;display:flex;gap:12px}}
.cc{{position:relative;width:62px;height:62px;border-radius:50%;background:var(--pink);box-shadow:inset 0 0 0 3px var(--red);display:grid;place-items:center}}
.cc b{{font:400 38px/1 Anton;color:var(--red2)}}
.mark{{position:absolute;inset:4px;border-radius:50%;background:repeating-linear-gradient(-32deg,#2d2d2d 0 5px,#555 5px 8px,#333 8px 12px);opacity:.92;clip-path:circle(0% at 25% 35%)}}
.sc{{position:absolute;left:652px;top:34px;width:140px;text-align:center;font:700 66px/1.3 Pen;color:var(--pen);white-space:nowrap;clip-path:inset(0 100% 0 0)}}
.sc small{{font-size:44px;vertical-align:22px;margin-left:2px}}
.derby{{position:absolute;left:560px;top:2px;padding:4px 10px 0;border:4px solid #c2202c;border-radius:8px;font:400 34px/1 Anton;color:#c2202c;text-transform:uppercase;letter-spacing:.06em;opacity:0;mix-blend-mode:multiply}}
.foot{{position:absolute;left:24px;right:60px;bottom:26px;display:flex;justify-content:space-between;font:400 28px/1 Bebas;letter-spacing:.08em;color:var(--red)}}
.pencil{{position:absolute;left:0;top:0;width:60px;height:420px;transform-origin:30px 0;filter:drop-shadow(14px 20px 8px #0007)}}
#topbar{{position:absolute;left:0;right:0;top:0;height:374px;background:linear-gradient(#1d1008,#2c190c 80%,#3a2213);border-bottom:4px solid var(--gia);box-shadow:0 14px 26px #000b;opacity:0}}
#rub{{position:absolute;left:120px;top:300px;width:768px;height:100px;text-align:center;background:var(--blu);clip-path:polygon(2% 0,100% 0,98% 100%,0 100%);font-style:italic;font-weight:900;font-family:Bar;line-height:100px;color:var(--gia);text-transform:uppercase;transform-origin:0 0;white-space:nowrap}}
#who{{position:absolute;top:414px;height:64px;background:var(--acc);display:flex;align-items:baseline;justify-content:center;gap:12px;padding-top:6px;transform-origin:100% 0;box-shadow:5px 5px 0 #1a0e05b0;border-radius:6px}}
#who b{{font:400 52px/52px Bebas;color:var(--crema);letter-spacing:.02em}}
#who i{{font:italic 400 48px/52px ISerif;color:var(--oro)}}
#what{{position:absolute;left:120px;top:504px;width:768px;height:66px;background:#fff;clip-path:polygon(2.2% 0,100% 0,97.8% 100%,0 100%);display:flex;align-items:center;justify-content:center;font-style:italic;font-weight:800;font-family:Bar;line-height:1;color:var(--blu);text-transform:uppercase;white-space:nowrap}}
#coltitle{{position:absolute;left:470px;width:418px;top:384px;text-align:center;font:400 46px/1.1 Anton;color:#fff;text-transform:uppercase;letter-spacing:.02em;text-shadow:0 3px 10px #000}}
.cv{{position:absolute;left:478px;width:300px;height:52px;display:flex;align-items:center;gap:16px;opacity:0}}
.cv b{{width:44px;text-align:right;font:400 32px/1 Bebas;color:#fff;text-shadow:0 2px 6px #000}}
.cv span{{flex:none;width:52px;height:52px;border-radius:50%;background:var(--gia);color:var(--ink);display:grid;place-items:center;font:400 36px/1 Anton;box-shadow:0 4px 10px #0008}}
.cv em{{font:700 34px/1 Cond;font-style:normal;color:#fff;text-shadow:0 2px 6px #000}}
'''

PENCIL = '''<svg class="pencil" id="pencil" viewBox="0 0 60 420" data-layout-ignore><polygon points="30,0 18,52 42,52" fill="#e8c9a0"/><polygon points="30,0 26,18 34,18" fill="#333"/>
<rect x="18" y="52" width="24" height="300" fill="#f2c230"/><rect x="18" y="52" width="8" height="300" fill="#d9a91c"/><rect x="34" y="52" width="8" height="300" fill="#f7d65e"/>
<rect x="16" y="352" width="28" height="26" fill="#b9b9b9"/><rect x="16" y="358" width="28" height="4" fill="#8d8d8d"/><rect x="16" y="368" width="28" height="4" fill="#8d8d8d"/><rect x="17" y="378" width="26" height="36" rx="6" fill="#e27a8c"/></svg>'''

M_JS = r'''
const P = D.plan, N = D.righe.length;
const HEAD = 280, ROWH = 150, Y_ACT = 750, Y_PRE = 600, SX = 100;
$('#rub').textContent = D.rubrica; $('#rub').style.fontSize = D.rub_size + 'px';
$('#what').textContent = D.what; $('#what').style.fontSize = D.what_size + 'px';
$('#slip').style.height = P.PH + 'px';
$('#band').textContent = D.band; $('#band').style.fontSize = D.band_size + 'px';
$('#leg').innerHTML = '<i></i>' + esc(D.leg); $('#leg').style.fontSize = D.leg_size + 'px';
$('#aggiornato').textContent = 'Risultati LND al ' + D.aggiornato;
$('#firma').textContent = D.Q + ' da vicino';
const ha = D.righe.some(x => x.ast);
$('#leg2').style.visibility = ha ? 'visible' : 'hidden';
let rows = '', col = '';
D.righe.forEach((x, i) => {
  const circ = ['1', 'X', '2'].map(s => `<span class="cc"><b>${s}</b>${s === x.s ? `<i class="mark" id="m${i}"></i>` : ''}</span>`).join('');
  rows += `<div class="row" id="r${i}" style="top:${HEAD + ROWH * i}px" data-layout-ignore><i class="notch"></i><b class="num">${i + 1}</b>
    <p class="rcat">${esc(x.cat)}</p>
    <p class="tm tm-h"><span class="nm" id="nh${i}" style="font-size:${x.fs}px">${esc(x.casa)}</span></p>
    <p class="tm tm-a"><span class="nm" id="na${i}" style="font-size:${x.fs}px">${esc(x.ospite)}</span></p>
    <div class="ccs">${circ}</div><p class="sc" id="s${i}">${x.gh}-${x.ga}${x.ast ? '<small>*</small>' : ''}</p>
    ${x.derby ? `<p class="derby" id="d${i}">derby</p>` : ''}</div>`;
  const yc = P.Y_REC + (HEAD + ROWH * i + ROWH / 2) * P.S_REC;
  col += `<p class="cv" style="top:${(yc - 26).toFixed(0)}px"><b>${i + 1}</b><span>${x.s}</span><em>${x.gh}-${x.ga}${x.ast ? '*' : ''}</em></p>`;
});
$('#rows').innerHTML = rows;
$('#colonna-righe').innerHTML = col;

const r = x => +x.toFixed(3);
const yRow = i => Y_ACT - (HEAD + ROWH * i + ROWH / 2);
const CX = { '1': 432 + 31, 'X': 432 + 31 + 74, '2': 432 + 31 + 148 };
const tl = gsap.timeline({ paused: true });
tl.set('#pencil', { x: 760, y: P.PH + 400, rotation: 28 }, 0);
tl.fromTo('#rub', { scale: 1.06, opacity: 1 }, { scale: 1, duration: 0.25, ease: 'power3.out', transformOrigin: '50% 50%' }, 0);
tl.set('#rub', { transformOrigin: '0 0' }, 0.3);
tl.fromTo('#who', { opacity: 0, x: -60 }, { opacity: 1, x: 0, duration: 0.28, ease: 'power3.out' }, 0.25);
tl.fromTo('#what', { opacity: 0, scaleX: 0.2 }, { opacity: 1, scaleX: 1, duration: 0.25, ease: 'power3.out' }, 0.5);
tl.fromTo('#slip', { y: 1950, rotation: 3 }, { y: Y_PRE, rotation: 0, duration: 0.5, ease: 'power3.out' }, 0.85);
const T0 = P.T_ROW[0];
const shift = 888 - (540 + D.who_w / 2);
tl.to('#rub', { scale: 0.46, duration: 0.4, ease: 'power3.inOut' }, r(T0 - 0.25));
tl.to('#who', { x: shift, y: -114, scale: 0.72, duration: 0.4, ease: 'power3.inOut' }, r(T0 - 0.25));
tl.to('#what', { opacity: 0, duration: 0.15 }, r(T0 - 0.25));
tl.to('#topbar', { opacity: 1, duration: 0.3 }, r(T0 - 0.2));
P.T_ROW.forEach((t, i) => {
  const x = D.righe[i], rowy = HEAD + ROWH * i;
  tl.to('#slip', { y: yRow(i), duration: i === 0 ? 0.5 : 0.42, ease: 'power2.inOut' }, r(t - (i === 0 ? 0.25 : 0.05)));
  for (const side of x.ms) tl.to('#n' + side + i, { backgroundSize: '100% 100%', color: '#FBF6EC', duration: 0.28, ease: 'power1.out' }, r(t + 0.12));
  tl.to('#pencil', { x: CX[x.s] - 26, y: rowy + 76, duration: 0.36, ease: 'power2.out' }, r(t + 0.25));
  tl.fromTo('#pencil', { rotation: 28 }, { rotation: 22, duration: 0.06, yoyo: true, repeat: 5, ease: 'sine.inOut', immediateRender: false }, r(t + 0.62));
  tl.fromTo('#m' + i, { clipPath: 'circle(0% at 25% 35%)' }, { clipPath: 'circle(75% at 50% 50%)', duration: 0.32, ease: 'none' }, r(t + 0.62));
  tl.to('#pencil', { x: 820, y: rowy + 150, duration: 0.3, ease: 'power2.inOut' }, r(t + 0.96));
  tl.fromTo('#s' + i, { clipPath: 'inset(0 100% 0 0)' }, { clipPath: 'inset(0 0% 0 0)', duration: 0.4, ease: 'none' }, r(t + 0.95));
  if (x.derby) tl.fromTo('#d' + i, { opacity: 0, scale: 1.8, rotation: -20 }, { opacity: 0.9, scale: 1, rotation: -6, duration: 0.18, ease: 'back.out(2)' }, r(t + 1.35));
});
tl.to('#pencil', { x: 1100, y: P.PH + 400, duration: 0.5, ease: 'power2.in' }, P.T_REC);
tl.to('#slip', { x: P.X_REC - SX, y: P.Y_REC, scale: P.S_REC, duration: 0.6, ease: 'power3.inOut' }, P.T_REC);
tl.to('#dim', { opacity: 0.4, duration: 0.6 }, P.T_REC);
tl.fromTo('#coltitle', { opacity: 0, y: -20 }, { opacity: 1, y: 0, duration: 0.35, ease: 'power3.out' }, r(P.T_REC + 0.45));
tl.fromTo('.cv', { opacity: 0, x: 40 }, { opacity: 1, x: 0, duration: 0.25, stagger: 0.06, ease: 'power3.out' }, r(P.T_REC + 0.55));
const TF = P.T_FIN;
tl.fromTo('#fin', { opacity: 0, y: 120 }, { opacity: 1, y: 0, duration: 0.35, ease: 'power3.out' }, TF);
tl.fromTo('#f1', { opacity: 0, y: 40 }, { opacity: 1, y: 0, duration: 0.35, ease: 'power3.out' }, r(TF + 0.1));
tl.fromTo('#f2', { opacity: 0, y: 40 }, { opacity: 1, y: 0, duration: 0.35, ease: 'power3.out' }, r(TF + 0.35));
tl.fromTo('#f3', { scaleX: 0 }, { scaleX: 1, duration: 0.35, ease: 'power2.out' }, r(TF + 0.6));
tl.fromTo('#f4', { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.35, ease: 'power3.out' }, r(TF + 0.75));
tl.fromTo('#f5', { opacity: 0, clipPath: 'inset(0 100% 0 0)' }, { opacity: 1, clipPath: 'inset(0 0% 0 0)', duration: 0.5, ease: 'none' }, r(TF + 1.15));
tl.fromTo('#f6', { opacity: 0, scale: 0.9 }, { opacity: 1, scale: 1, duration: 0.4, ease: 'back.out(1.6)' }, r(TF + 1.5));
tl.fromTo('#f7', { opacity: 0 }, { opacity: 1, duration: 0.3 }, r(TF + 1.7));
window.__timelines = window.__timelines || {};
window.__timelines['main'] = tl;
'''


def html_martedi(defaults, total, P):
    T_REC, T_FIN = P['T_REC'], P['T_FIN']
    variabili = [dict(id='dati', type='string', label='Dati del quartiere (JSON)', default=defaults['dati']),
                 dict(id='audio', type='string', label='Traccia audio', default=defaults['audio']),
                 dict(id='file', type='string', label='Nome del file', default=defaults['file'])]
    lines = ''.join(f'<i style="top:{60 + k * 34}px;width:{260 + (k * 37) % 170}px"></i>' for k in range(14))
    return f'''<!doctype html>
<html lang="it" data-resolution="portrait" data-composition-variables="{var_attr(variabili)}">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <title>La schedina del quartiere · modello per i quartieri</title>
    <script src="assets/gsap.min.js"></script>
    <style>{FONTFACE}{M_CSS}{FIN_CSS}</style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{total}" data-width="1080" data-height="1920" data-fps="30">
      <div id="tavolo" class="clip scene" data-start="0" data-duration="{round(T_FIN + 0.5, 3)}" data-track-index="0" style="z-index:0">
        <div id="table"></div>
        <div id="slip">
          <i class="side"></i><i class="perf"></i>
          <p class="band" id="band" data-layout-ignore></p>
          <p class="leg" id="leg" data-layout-ignore></p>
          <p class="leg2" id="leg2" data-layout-ignore><b>*</b>dal referto dell'arbitro, non ancora ufficiale</p>
          <div class="cols" data-layout-ignore><span>N.</span><span>Partita</span><span>1 · X · 2</span><span>Ris.</span></div>
          <div id="rows"></div>
          <div class="foot" data-layout-ignore><span id="aggiornato"></span><span id="firma"></span></div>
          {PENCIL}
        </div>
        <div id="shadeb"></div>
        <div id="props" data-layout-ignore>
          <div class="paper">{lines}</div>
          <div class="saucer"></div><div class="cup"></div><div class="handle"></div>
          <div class="lying">{PENCIL.replace('class="pencil" id="pencil"', 'class="pencil"')}</div>
        </div>
        <div id="dim"></div>
      </div>
      <div id="colonna" class="clip scene" data-start="{T_REC}" data-duration="{round(T_FIN - T_REC + 0.3, 3)}" data-track-index="2" style="z-index:15">
        <p id="coltitle">La colonna vincente</p>
        <div id="colonna-righe"></div>
      </div>
      <div id="brand" class="clip scene" data-start="0" data-duration="{round(T_FIN + 0.3, 3)}" data-track-index="1" style="z-index:20">
        <div id="topbar" data-layout-ignore></div>
        <p id="rub" class="rgb"></p>
        <div id="who"><b></b><i>da vicino</i></div>
        <div id="what"></div>
      </div>
      <div id="fin" class="clip scene" data-start="{T_FIN}" data-duration="{round(total - T_FIN, 3)}" data-track-index="3" style="z-index:50">{FIN_HTML}
      </div>
      <audio id="traccia" class="clip" src="{defaults['audio']}" data-var-src="audio" data-start="0" data-duration="{total}" data-track-index="20" data-volume="1"></audio>
    </div>
    <script>
const DEF = {json.dumps({k: defaults[k] for k in ('dati', 'audio', 'file')}, ensure_ascii=False)};
{VARS_JS}{DOTS_JS}{WHO_JS}{FIN_JS}{M_JS}
    </script>
  </body>
</html>
'''


# ================================================================== didascalie
def handles(lst, maxn):
    out = []
    for h in lst:
        h = (h or '').strip()
        m = re.search(r'@[\w.]+', h)
        if m and m.group(0) not in out:
            out.append(m.group(0))
    return out[:maxn]


def firma_societa(d, lista):
    """Le @ Instagram delle società (casa e ospiti, in ordine di partita), al massimo 20, in fondo alla didascalia."""
    return ' '.join(handles([h for x in d[lista] for h in x['ig']], 20))


def didascalia_venerdi(q, wk):
    d = DATI[q]
    righe = [f"{p['ora']} · {giorno(p['data']).capitalize()} · {p['casa']}–{p['ospite']} ({p['cat']}) · {p['campo']}, {p['via']}" for p in d['venerdi']]
    testo = (f'Tutti al campo · le partite in casa a {d["quartiere"]} questo weekend, {wk}.\n' + '\n'.join(righe) +
             '\nQueste partite in TV non le vedrai: il calcio vero si gioca nei quartieri. Questo weekend vai al campo e tifa la squadra del tuo quartiere. Tagga chi viene con te!'
             '\nOrari e campi possono cambiare: controlla prima di andare. Dati ufficiali LND.')
    tag = firma_societa(d, 'venerdi')
    return testo + (f'\n\n{tag}' if tag else '')


def didascalia_martedi(q, wk):
    d = DATI[q]
    col = ' '.join(segno(x['gh'], x['ga']) for x in d['martedi'])
    der = [f"{x['casa']}–{x['ospite']} {x['gh']}-{x['ga']}" for x in d['martedi'] if x['derby']]
    testo = (f'La schedina del quartiere · i risultati delle squadre di {d["quartiere"]}, weekend {wk}. La colonna vincente: {col}.'
             + (f"\n{'Il derby' if len(der) == 1 else 'I derby'}: {', '.join(der)}." if der else '')
             + '\nLa tua squadra c\'è? Taggala nei commenti e questo weekend vai al campo a sostenerla.'
             + ('\nRisultati LND; con l\'asterisco quelli dal referto dell\'arbitro, non ancora omologati dal giudice sportivo.'
                if any(x['stato'] == 'referto' for x in d['martedi']) else '\nRisultati ufficiali LND.'))
    tag = firma_societa(d, 'martedi')
    return testo + (f'\n\n{tag}' if tag else '')


# ================================================================== costruzione
def scrivi_didascalie(nome, titolo, did):
    md = f'# Didascalie pronte · {titolo} ({config.giorno_mese(dt.date.today())} {dt.date.today().year})\n'
    md += '\nLa didascalia è tutto il testo citato, @ delle società comprese (in fondo).\n'
    for quart, f, t in did:
        md += f'\n## {quart}\n\nFile: `{f}.mp4`\n\n' + '\n'.join('> ' + x if x else '>' for x in t.split('\n')) + '\n'
    open(f'{LOTTO}/didascalie-{nome}.md', 'w').write(md)
    json.dump({q: t for q, (_, _, t) in zip(QUARTIERI, did)}, open(f'{LOTTO}/didascalie-{nome}.json', 'w'), ensure_ascii=False, indent=1)


def lotto_venerdi():
    pv = prepara_progetto('tutti-al-campo')
    tot_v = B(69)
    musica_calcio.stadium(tot_v, f'{pv}/assets/audio/musica.wav')
    rows_v, did = [], []
    for q in QUARTIERI:
        dati, ev, imgs, wk = dati_venerdi(q)
        for im in imgs:
            shutil.copy(os.path.join(config.IMG, im), f'{pv}/assets/img/{im}')
        mix(f'{pv}/assets/audio/musica.wav', ev, tot_v, f'{pv}/assets/audio/traccia-{q}.wav')
        slug_wk = re.sub(r'[^a-z0-9]+', '-', wk.lower()).strip('-')
        rows_v.append(dict(dati=json.dumps(dati, ensure_ascii=False), audio=f'assets/audio/traccia-{q}.wav', file=f'tutti-al-campo-{q}-{slug_wk}'))
        did.append((DATI[q]['quartiere'], rows_v[-1]['file'], didascalia_venerdi(q, wk)))
    dv = next(r for r, q in zip(rows_v, QUARTIERI) if q == DEFAULT)
    open(f'{pv}/index.html', 'w').write(html_venerdi(dv, tot_v, json.loads(dv['dati'])['plan']))
    json.dump(rows_v, open(f'{LOTTO}/batch-venerdi.json', 'w'), ensure_ascii=False)
    scrivi_didascalie('venerdi', 'Tutti al campo', did)
    return [r['file'] for r in rows_v], tot_v


def lotto_martedi():
    pm = prepara_progetto('schedina')
    tot_m = round(musica_calcio.pancho(2, f'{pm}/assets/audio/musica.wav'), 3)
    rows_m, did = [], []
    for q in QUARTIERI:
        dati, ev, wk = dati_martedi(q)
        mix(f'{pm}/assets/audio/musica.wav', ev, tot_m, f'{pm}/assets/audio/traccia-{q}.wav')
        slug_wk = re.sub(r'[^a-z0-9]+', '-', wk.lower()).strip('-')
        rows_m.append(dict(dati=json.dumps(dati, ensure_ascii=False), audio=f'assets/audio/traccia-{q}.wav', file=f'la-schedina-del-quartiere-{q}-{slug_wk}'))
        did.append((DATI[q]['quartiere'], rows_m[-1]['file'], didascalia_martedi(q, wk)))
    dm = next(r for r, q in zip(rows_m, QUARTIERI) if q == DEFAULT)
    open(f'{pm}/index.html', 'w').write(html_martedi(dm, tot_m, json.loads(dm['dati'])['plan']))
    json.dump(rows_m, open(f'{LOTTO}/batch-martedi.json', 'w'), ensure_ascii=False)
    scrivi_didascalie('martedi', 'La schedina del quartiere', did)
    return [r['file'] for r in rows_m], tot_m


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--solo', choices=['venerdi', 'martedi'], help='prepara una sola rubrica')
    a = ap.parse_args()
    os.makedirs(LOTTO, exist_ok=True)
    out = {}
    if a.solo in (None, 'venerdi'):
        out['venerdi'] = lotto_venerdi()
    if a.solo in (None, 'martedi'):
        out['martedi'] = lotto_martedi()
    print(json.dumps(out, indent=1, ensure_ascii=False))


if __name__ == '__main__':
    main()
