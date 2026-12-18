"""Reel di «Il weekend» (9:16, circa 30 s): scena d'apertura, una scena per evento, scena finale.
Voce: una sola lettura Gemini TTS per reel (Vindemiatrix), tagliata per scena con faster-whisper allineato al copione.
Grafica: pagina HTML con animazioni CSS ferme, portate al tempo giusto da JavaScript e fotografate fotogramma per
fotogramma con Chromium (25 al secondo). Musica dalla libreria comune (brani VIP già pagati), effetti dal magazzino.

  GEMINI_TTS_KEY=... python3 weekend_reel.py voce B.yaml 2026-12-10 [acc...]   una richiesta per reel; salta le fatte
  python3 weekend_reel.py monta B.yaml 2026-12-10 [acc...]                     reel.mp4 + didascalia.txt
"""
import base64, difflib, json, os, re, subprocess, sys, time, unicodedata, urllib.error, urllib.request
import yaml
sys.path.insert(0, "/home/claude/macchina/caroselli")
from motore import esc
from weekend import PALETTE, ICONE
from fai_weekend import PREP
sys.path.insert(0, "/home/claude/macchina/weekend")
import immagini_evento as IE

MAT = "/home/claude/da-vicino-materiali"
A = yaml.safe_load(open("/home/claude/macchina/dati/account.yaml"))
MODEL, VOCE = "gemini-3.1-flash-tts-preview", "Vindemiatrix"
FPS, W, H = 25, 1080, 1920
LEAD0, LEAD, TAIL, CODA, TR = 0.25, 0.35, 0.4, 1.5, 0.4
BRANI = ["vip-pop-cool-01", "vip-swing-giocoso-01", "vip-pop-giocoso-01"]
SIGLA = ["B"]
NUMERI = {2: "due", 3: "tre", 4: "quattro"}
GIORNI_VOCE = {"12-13": "sabato dodici e domenica tredici dicembre", "5-6": "sabato cinque e domenica sei dicembre"}
NUMERI_GIORNO = {"5": "cinque", "6": "sei", "12": "dodici", "13": "tredici"}
PROMPT = ("## AUDIO PROFILE: una giovane voce romana, calda e sorridente, che consiglia agli amici cosa fare nel fine settimana "
          "nel loro quartiere.\n## SCENE: un reel di Instagram breve e allegro, una scena per riga.\n"
          "## DIRECTOR'S NOTES\nStyle: allegra, complice e naturale, mai da spot pubblicitario.\n"
          "Pace: vivace ma chiara.\nAccent: italiano standard con un lieve calore romano.\n"
          "Leave a short, clear pause between one line and the next.\n## TRANSCRIPT\n")


def cartella(sigla, acc):
    d = f"/home/claude/macchina/caroselli/out/il-weekend-reel-{sigla}/{acc}"
    os.makedirs(d, exist_ok=True)
    return d


def nome_voce(acc):
    return A[acc]["nome"].replace("-", " ")


def solo_un_giorno(wk, ev):
    """Se tutti gli eventi sono di sabato (o tutti di domenica): (parole per la voce, etichetta). Altrimenti None."""
    g = " ".join(e["giorno"] for e in ev)
    sab, dom = (NUMERI_GIORNO.get(x, x) for x in wk["giorni"].split("-"))
    if "Dom" not in g:
        return f"sabato {sab} {wk['mese']}", f"Sabato {wk['giorni'].split('-')[0]}"
    if "Sab" not in g:
        return f"domenica {dom} {wk['mese']}", f"Domenica {wk['giorni'].split('-')[1]}"
    return None


def copione(acc, wk, ev):
    n = NUMERI.get(len(ev), str(len(ev)))
    uno = solo_un_giorno(wk, ev)
    return ([f"Questo weekend {PREP[acc]}: {n} idee per {uno[0] if uno else GIORNI_VOCE[wk['giorni']]}."]
            + [e["voce"] for e in ev]
            + [f"Ci vai? Salva il reel e segui {nome_voce(acc)} da vicino. Orari e programmi possono cambiare: controlla prima di andare."])


# ---------------------------------------------------------------- voce
def tts(testo):
    key = os.environ["GEMINI_TTS_KEY"]
    body = {"contents": [{"parts": [{"text": PROMPT + testo}]}],
            "generationConfig": {"responseModalities": ["AUDIO"],
                                 "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": VOCE}}}}}
    for a in range(4):
        req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent",
                                     data=json.dumps(body).encode(), headers={"x-goog-api-key": key, "Content-Type": "application/json"})
        try:
            r = json.load(urllib.request.urlopen(req, timeout=300))
        except urllib.error.HTTPError as err:
            msg = err.read()[:400].decode(errors="replace").replace(key, "***")
            print("  HTTP", err.code, msg[:300], flush=True)
            if err.code in (400, 401, 402, 403) or "PerDay" in msg:
                raise
            time.sleep(int(err.headers.get("Retry-After") or 30))
            continue
        cand = (r.get("candidates") or [{}])[0]
        if "content" in cand:
            return cand["content"]["parts"][0]["inlineData"], r.get("usageMetadata")
        print("  risposta senza audio:", cand.get("finishReason"), flush=True)
        time.sleep(5)
    raise RuntimeError("TTS non riuscito")


def voce(file, sigla, solo=None):
    D = yaml.safe_load(open(file))
    log = []
    for acc, ev in D["account"].items():
        if solo and acc not in solo:
            continue
        d = cartella(sigla, acc)
        righe = copione(acc, D["weekend"], ev)
        json.dump(righe, open(f"{d}/copione.json", "w"), ensure_ascii=False, indent=1)
        if os.path.exists(f"{d}/voce.wav"):
            continue
        part, uso = tts("\n".join(righe))
        rate = re.search(r"rate=(\d+)", part["mimeType"]).group(1) if "rate=" in part["mimeType"] else "24000"
        open(f"{d}/voce.pcm", "wb").write(base64.b64decode(part["data"]))
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", rate, "-ac", "1", "-i", f"{d}/voce.pcm",
                        "-af", "silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.05,areverse,"
                               "silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.15,areverse",
                        "-ar", "48000", f"{d}/voce.wav"], check=True)
        os.remove(f"{d}/voce.pcm")
        sec = durata(f"{d}/voce.wav")
        meta = {"modello": MODEL, "voce": VOCE, "secondi": round(sec, 2), "uso": uso, "ora": time.strftime("%Y-%m-%d %H:%M")}
        json.dump(meta, open(f"{d}/voce_meta.json", "w"), indent=1)
        log.append((acc, sec, uso))
        print(f"{acc}: {sec:.1f} s di voce, {uso}", flush=True)
    return log


def durata(f):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f],
                                capture_output=True, text=True).stdout)


# ---------------------------------------------------------------- taglio per scena
def norm(w):
    w = unicodedata.normalize("NFKD", w.lower())
    return re.sub(r"[^a-z0-9]", "", "".join(c for c in w if not unicodedata.combining(c)))


_MODELLO = None


def parole(wav):
    global _MODELLO
    from faster_whisper import WhisperModel
    if _MODELLO is None:
        _MODELLO = WhisperModel("small", device="cpu", compute_type="int8")
    import numpy as np  # audio decodificato con ffmpeg: la versione di «av» installata non va d'accordo con faster-whisper
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", wav, "-f", "f32le", "-ac", "1", "-ar", "16000", "-"], capture_output=True, check=True).stdout
    segs, _ = _MODELLO.transcribe(np.frombuffer(pcm, np.float32), language="it", word_timestamps=True, beam_size=5)
    return [(w.word.strip(), w.start, w.end) for s in segs for w in s.words if norm(w.word)]


def taglia(d):
    """Divide voce.wav in una parte per riga del copione. Scrive seg-<k>.wav e taglio.json."""
    righe = json.load(open(f"{d}/copione.json"))
    sentite = parole(f"{d}/voce.wav")
    scr, idx = [], []
    for k, r in enumerate(righe):
        for w in r.split():
            if norm(w):
                scr.append(norm(w)); idx.append(k)
    hn = [norm(w) for w, _, _ in sentite]
    sm = difflib.SequenceMatcher(None, scr, hn, autojunk=False)
    mappa = {}
    for b in sm.get_matching_blocks():
        for j in range(b.size):
            mappa[b.a + j] = b.b + j
    tot = durata(f"{d}/voce.wav")
    pezzi, controllo = [], []
    for k in range(len(righe)):
        ii = [i for i in range(len(scr)) if idx[i] == k]
        hh = [mappa[i] for i in ii if i in mappa]
        controllo.append({"riga": k, "parole": len(ii), "riconosciute": len(hh)})
        pezzi.append((min(hh), max(hh)) if hh else None)
    # confini: a metà della pausa tra l'ultima parola di una riga e la prima della successiva
    conf = [0.0]
    for k in range(1, len(righe)):
        a, b = pezzi[k - 1], pezzi[k]
        conf.append((sentite[a[1]][2] + sentite[b[0]][1]) / 2 if a and b else tot * k / len(righe))
    conf.append(tot)
    info = []
    for k in range(len(righe)):
        s = max(conf[k], (sentite[pezzi[k][0]][1] - 0.08) if pezzi[k] else conf[k])
        e = min(conf[k + 1], (sentite[pezzi[k][1]][2] + 0.18) if pezzi[k] else conf[k + 1])
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{d}/voce.wav", "-ss", f"{s:.3f}", "-to", f"{e:.3f}",
                        "-af", "afade=t=in:d=0.02,areverse,afade=t=in:d=0.04,areverse", f"{d}/seg-{k}.wav"], check=True)
        info.append({"da": round(s, 3), "a": round(e, 3), "durata": round(e - s, 3)})
    sentito = " ".join(w for w, _, _ in sentite)
    json.dump({"pezzi": info, "controllo": controllo, "sentito": sentito}, open(f"{d}/taglio.json", "w"), ensure_ascii=False, indent=1)
    return info, controllo, sentito


# ---------------------------------------------------------------- grafica
CSS = """
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1920px;overflow:hidden;background:var(--bg)}
body{font-family:Inter,sans-serif;color:var(--ink)}
.paper{position:absolute;inset:0;background:radial-gradient(circle at 15% 8%,rgba(255,255,255,.6),transparent 50%),
 radial-gradient(circle at 92% 88%,rgba(217,72,43,.07),transparent 45%)}
.hdr{position:absolute;left:80px;right:80px;top:150px;display:flex;justify-content:space-between;align-items:center;
 font:700 30px/1 Inter;letter-spacing:.14em;text-transform:uppercase;z-index:10}
.hdr .rub{display:flex;gap:16px;align-items:center}
.dot{display:inline-block;width:20px;height:20px;border-radius:50%;background:var(--acc)}
.hdr .acc{opacity:.75}
.prog{position:absolute;left:80px;right:80px;top:212px;display:flex;gap:10px;z-index:10}
.prog i{flex:1;height:8px;border-radius:4px;background:var(--line);overflow:hidden;position:relative}
.prog i b{position:absolute;left:0;top:0;bottom:0;width:0;background:var(--acc);border-radius:4px}
.sc{position:absolute;left:0;top:0;width:1080px;height:1920px;visibility:hidden}
.in{position:absolute;left:80px;right:80px;top:300px;bottom:330px;transform-origin:50% 40%}
.band{position:absolute;left:0;right:0;top:1660px;height:110px;background:var(--acc);overflow:hidden;z-index:9;transform:rotate(-2deg);transform-origin:50% 50%;width:1200px;margin-left:-60px}
.band .run{position:absolute;top:0;left:0;white-space:nowrap;font:400 64px/110px Anton;color:var(--bg);text-transform:uppercase;letter-spacing:.04em}
.band .run span{padding:0 26px}.band .run i{font-style:normal;opacity:.55}
.a{animation-fill-mode:both;animation-timing-function:cubic-bezier(.2,.8,.2,1)}
@keyframes up{from{opacity:0;transform:translateY(70px)}to{opacity:1;transform:none}}
@keyframes left{from{opacity:0;transform:translateX(-140px)}to{opacity:1;transform:none}}
@keyframes pop{0%{opacity:0;transform:scale(.3) rotate(-14deg)}65%{opacity:1;transform:scale(1.1) rotate(4deg)}100%{opacity:1;transform:none}}
@keyframes grow{from{opacity:0;transform:scale(1.35)}to{opacity:1;transform:none}}
@keyframes drop{0%{opacity:0;transform:translateY(-200px) rotate(-45deg)}55%{opacity:1;transform:translateY(12px) rotate(-45deg)}
 75%{transform:translateY(-8px) rotate(-45deg)}100%{opacity:1;transform:rotate(-45deg)}}
@keyframes swing{from{opacity:0;transform:translateX(420px) rotate(50deg)}to{opacity:1;transform:rotate(12deg)}}
@keyframes swing2{from{opacity:0;transform:translateX(-420px) rotate(-50deg)}to{opacity:1;transform:rotate(-9deg)}}
@keyframes draw{from{stroke-dashoffset:100}to{stroke-dashoffset:0}}
.ticket{position:absolute;width:380px;height:210px;background:var(--acc);border-radius:26px}
.ticket:before,.ticket:after{content:"";position:absolute;top:72px;width:64px;height:64px;border-radius:50%;background:var(--bg)}
.ticket:before{left:-32px}.ticket:after{right:-32px}
.ticket.o{background:transparent;border:5px dashed var(--acc)}
/* apertura */
.cov{display:flex;flex-direction:column;justify-content:center;gap:36px}
.kick{font:700 34px Inter;letter-spacing:.2em;text-transform:uppercase;color:var(--acc)}
.date{font:400 400px/.84 Anton;letter-spacing:-.01em}
.month{font:400 170px/.9 Anton;color:var(--acc);text-transform:uppercase;margin-top:-10px}
.cov h1{font:800 76px/1.08 Inter;letter-spacing:-.01em}
.chips{display:flex;gap:16px;flex-wrap:wrap}
.chip{display:inline-block;border:4px solid var(--ink);border-radius:999px;padding:12px 28px;font:700 34px Inter}
.chip.r{background:var(--acc);border-color:var(--acc);color:#fff}
/* evento */
.num{position:absolute;right:-30px;top:560px;font:400 760px/1 Anton;color:transparent;-webkit-text-stroke:5px var(--line);z-index:0}
.ev{height:100%;display:flex;flex-direction:column;position:relative;z-index:2}
.when{align-self:flex-start;border:5px solid var(--ink);border-radius:24px;overflow:hidden;background:var(--card);max-width:920px}
.when .d{background:var(--ink);color:var(--bg);padding:16px 30px 14px;font:400 70px/1 Anton;text-transform:uppercase;letter-spacing:.02em;white-space:nowrap}
.when .h{padding:16px 30px;font:800 42px/1.1 Inter;white-space:nowrap}
.cat{margin-top:40px;font:700 32px Inter;letter-spacing:.18em;text-transform:uppercase;color:var(--acc)}
.ev h2{margin-top:18px;font:800 92px/1.04 Inter;letter-spacing:-.015em;max-height:290px}
.ev h2 .w{display:inline-block}
.ev p{margin-top:34px;font:500 48px/1.32 Inter;color:#3B332D;max-width:900px;max-height:250px}
.where{margin-top:auto;position:relative;display:flex;gap:26px;align-items:center;background:var(--card);border-radius:28px;
 padding:32px 34px;border:3px solid var(--line);width:840px;box-shadow:0 18px 40px rgba(30,26,23,.08)}
.where>div:nth-child(2){padding-right:118px;min-width:0}
.pin{flex:none;width:64px;height:64px;border-radius:50% 50% 50% 0;background:var(--acc);transform:rotate(-45deg)}
.where b{display:block;font:800 46px/1.15 Inter;max-height:110px}
.where span{display:block;font:500 37px/1.25 Inter;color:var(--muted);margin-top:6px}
.badge{position:absolute;right:-24px;top:-96px;width:170px;height:170px;border-radius:50%;background:var(--acc);
 display:flex;align-items:center;justify-content:center;box-shadow:0 12px 28px rgba(217,72,43,.35)}
.badge svg{width:98px;height:98px}
.badge svg *{stroke-dasharray:100;animation:draw 1s 2.1s both}
.price{position:absolute;right:0;top:20px;background:var(--acc);color:#fff;font:800 40px Inter;padding:16px 30px;border-radius:999px;z-index:3}
/* foto dell'evento */
.foto{margin-top:30px;position:relative;width:920px;height:470px;border-radius:30px;overflow:hidden;border:8px solid #fff;
 box-shadow:0 22px 50px rgba(30,26,23,.18);transform:rotate(-1.2deg);background:#222;flex:none}
.foto .bg{position:absolute;inset:-40px;background-size:cover;background-position:center;filter:blur(26px) brightness(.75)}
.foto img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;animation:kb 9s linear both}
.foto.rit img{object-fit:contain;animation:kb2 9s linear both}
@keyframes kb{from{transform:scale(1.02)}to{transform:scale(1.13)}}
@keyframes kb2{from{transform:scale(.98)}to{transform:scale(1.04)}}
.foto .cr{position:absolute;left:0;right:0;bottom:0;padding:44px 22px 12px;font:600 22px/1.2 Inter;color:#fff;background:linear-gradient(transparent,rgba(0,0,0,.65))}
.ev.cf .cat{margin-top:28px}
.ev.cf h2{font-size:78px;max-height:170px;margin-top:12px}
.ev.cf p{font-size:42px;max-height:118px;margin-top:18px}
/* finale */
.fin{display:flex;flex-direction:column;justify-content:center;gap:34px}
.fin h2{font:400 250px/.9 Anton;color:var(--acc)}
.fin p{font:700 56px/1.2 Inter}
.brand{display:flex;align-items:center;gap:22px;font:800 84px/1.05 Inter;letter-spacing:-.015em;white-space:nowrap}
.brand .dot{width:34px;height:34px;flex:none}
.src{margin-top:20px;font:500 32px/1.45 Inter;color:var(--muted);border-top:4px solid var(--line);padding-top:30px}
"""

JS = """
const S = __SCENE__, TR = __TR__;
const scs = [...document.querySelectorAll('.sc')];
function fit(){
  document.querySelectorAll('[data-maxh]').forEach(el=>{let f=parseFloat(getComputedStyle(el).fontSize);const m=+el.dataset.maxh;
    while(el.scrollHeight>m+2 && f>20){f-=2;el.style.fontSize=f+'px';}});
  document.querySelectorAll('[data-maxw]').forEach(el=>{let f=parseFloat(getComputedStyle(el).fontSize);const m=+el.dataset.maxw;
    while(el.scrollWidth>m && f>20){f-=2;el.style.fontSize=f+'px';}});
}
fit();
const anims = scs.map(sc=>sc.getAnimations({subtree:true}));
anims.flat().forEach(a=>a.pause());
const ease = x => x<=0?0:x>=1?1:1-Math.pow(1-x,3);
window.setT = t => {
  scs.forEach((sc,i)=>{
    const s=S[i], loc=t-s.start, nx=S[i+1];
    const vis = (loc>=0 || i===0) && (!nx || t<nx.start+TR);
    if(!vis){sc.style.visibility='hidden';return;}
    sc.style.visibility='visible';
    let x=0, op=1;
    if(i>0 && loc<TR) x=1080*(1-ease(loc/TR));
    if(nx && t>=nx.start){const p=ease((t-nx.start)/TR); x=-420*p; op=1-p;}
    sc.style.transform=`translateX(${x}px)`; sc.style.opacity=op;
    const z=1+0.03*Math.min(1,Math.max(0,loc)/Math.max(1,s.dur));
    sc.querySelector('.in').style.transform=`scale(${z})`;
    anims[i].forEach(a=>{a.currentTime=Math.max(0,loc)*1000;});
    const n=sc.querySelector('.num'); if(n) n.style.translate=`0 ${Math.sin(t*1.4)*12}px`;
  });
  const run=document.querySelector('.band .run'); if(run){const w=run.scrollWidth/2; run.style.transform=`translateX(${-((t*90)%w)}px)`;}
  document.querySelectorAll('.prog b').forEach((b,i)=>{const s=S[i];b.style.width=(100*Math.max(0,Math.min(1,(t-s.start)/s.dur)))+'%';});
};
window.pronto = true;
"""


def an(nome, dur, rit):
    return f'style="animation:{nome} {dur}s {rit}s both cubic-bezier(.2,.8,.2,1)"'


def icona(nome):
    svg = ICONE.get(nome, ICONE["albero"])
    svg = re.sub(r"<(path|circle|rect)", r'<\1 pathLength="100"', svg)
    return (f'<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="1.7" stroke-linecap="round" '
            f'stroke-linejoin="round">{svg}</svg>')


def scena_apertura(acc, wk, n):
    return (f'<div class="ticket a" style="right:-70px;top:330px;animation:swing .9s .2s both cubic-bezier(.2,.8,.2,1)"></div>'
            f'<div class="ticket o a" style="right:-110px;bottom:440px;width:300px;height:170px;animation:swing2 .9s .5s both cubic-bezier(.2,.8,.2,1)"></div>'
            f'<div class="in cov"><div class="kick a" {an("left", .5, .05)}>Il weekend nel quartiere</div>'
            f'<div><div class="date a" {an("up", .7, .15)}>{esc(wk["giorni"])}</div>'
            f'<div class="month a" {an("up", .6, .4)}>{esc(wk["mese"])}</div></div>'
            f'<h1 class="a" data-maxh="260" {an("up", .6, .75)}>{n} cose da fare {esc(PREP[acc])}</h1>'
            f'<div class="chips"><span class="chip a" {an("pop", .5, 1.1)}>{esc(wk["etichetta"])}</span>'
            f'<span class="chip r a" {an("pop", .5, 1.25)}>{n} idee</span></div></div>')


def scena_evento(e, i, foto=None):
    parole = e["titolo"].split()
    h2 = "".join(f'<span class="w a" {an("up", .5, round(.45 + .07 * j, 2))}>{esc(w)}</span> ' for j, w in enumerate(parole))
    prezzo = f'<div class="price a" {an("pop", .5, 1.3)}>{esc(e["prezzo"])}</div>' if e.get("prezzo") else ""
    fh = ""
    if foto:
        url = "file://" + foto["path"]
        fh = (f'<div class="foto a{" rit" if foto["ritratto"] else ""}" {an("pop", .7, .3)}><div class="bg" style="background-image:url(\'{url}\')"></div>'
              f'<img src="{url}"><div class="cr">{esc(foto["credito"])}</div></div>')
    mh2, mp = ("170", "118") if foto else ("290", "250")
    return (f'<div class="num a" {an("grow", .8, .05)}>{i}</div>'
            f'<div class="in"><div class="ev{" cf" if foto else ""}">{prezzo}'
            f'<div class="when a" {an("left", .55, .15)}><div class="d" data-maxw="850">{esc(e["giorno"])}</div>'
            f'<div class="h" data-maxw="850">{esc(e["ora"])}</div></div>{fh}'
            f'<div class="cat a" {an("up", .5, .35)}>{esc(e["categoria"])}</div>'
            f'<h2 data-maxh="{mh2}">{h2}</h2>'
            f'<p class="a" data-maxh="{mp}" {an("up", .6, 1.0)}>{esc(e["frase"])}</p>'
            f'<div class="where a" {an("up", .6, 1.5)}><div class="pin a" style="animation:drop .7s 1.8s both"></div>'
            f'<div><b data-maxh="100">{esc(e["luogo"])}</b><span>{esc(e["indirizzo"])}</span></div>'
            f'<div class="badge a" {an("pop", .6, 2.0)}>{icona(e.get("icona", "albero"))}</div></div></div></div>')


def scena_finale(acc, fonti):
    return (f'<div class="ticket a" style="right:-90px;bottom:380px;animation:swing .9s .3s both cubic-bezier(.2,.8,.2,1)"></div>'
            f'<div class="in fin"><h2 class="a" {an("pop", .7, .1)}>Ci vai?</h2>'
            f'<p class="a" {an("up", .6, .5)}>Salva il reel e segui</p>'
            f'<div class="brand a" data-maxw="920" {an("up", .6, .7)}><span class="dot"></span>{esc(A[acc]["nome"])} da vicino</div>'
            f'<div class="src a" {an("up", .6, 1.1)}>Fonti: {esc(fonti)}. Orari e programmi possono cambiare: controlla prima di andare.</div></div>')


def pagina(acc, wk, ev, fonti, scene, foto=None):
    foto = foto or [None] * len(ev)
    uno = solo_un_giorno(wk, ev)
    corpi = [scena_apertura(acc, dict(wk, etichetta=uno[1]) if uno else wk, len(ev))] + [scena_evento(e, i + 1, foto[i]) for i, e in enumerate(ev)] + [scena_finale(acc, fonti)]
    vars_ = ";".join(f"--{k}:{v}" for k, v in PALETTE.items())
    prog = "".join("<i><b></b></i>" for _ in corpi)
    voce_f = f"<span>Il weekend</span><i>●</i><span>{esc(wk['giorni'])} {esc(wk['mese'])}</span><i>●</i><span>{esc(A[acc]['nome'])} da vicino</span><i>●</i>"
    fascia = voce_f * 4
    js = JS.replace("__SCENE__", json.dumps(scene)).replace("__TR__", str(TR))
    return (f"<!doctype html><html><head><meta charset='utf-8'><style>:root{{{vars_}}}{CSS}</style></head><body>"
            f"<div class='paper'></div><div class='hdr'><div class='rub'><span class='dot'></span>Il weekend</div>"
            f"<div class='acc'>{esc(A[acc]['nome'])} da vicino</div></div><div class='prog'>{prog}</div>"
            f"<div class='band'><div class='run'>{fascia}{fascia}</div></div>"
            + "".join(f"<section class='sc' id='sc{k}'>{c}</section>" for k, c in enumerate(corpi))
            + f"<script>{js}</script></body></html>")


# ---------------------------------------------------------------- montaggio
def monta_uno(acc, wk, ev, fonti, d, brano, foto=None):
    from playwright.sync_api import sync_playwright
    info, controllo, sentito = taglia(d)
    scene, t = [], 0.0
    for k, p in enumerate(info):
        lead = LEAD0 if k == 0 else LEAD
        coda = CODA if k == len(info) - 1 else TAIL
        scene.append({"start": round(t, 3), "dur": round(lead + p["durata"] + coda, 3), "voce": round(t + lead, 3)})
        t += lead + p["durata"] + coda
    tot = t
    open(f"{d}/reel.html", "w", encoding="utf-8").write(pagina(acc, wk, ev, fonti, scene, foto))
    nf = int(round(tot * FPS))
    muto = f"{d}/muto.mp4"
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "mjpeg", "-i", "-",
                           "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", "-r", str(FPS), muto],
                          stdin=subprocess.PIPE)
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        pg = b.new_page(viewport={"width": W, "height": H}, device_scale_factor=1)
        pg.goto("file://" + f"{d}/reel.html")
        pg.evaluate("document.fonts.ready")
        pg.wait_for_function("window.pronto === true")
        for f in range(nf):
            pg.evaluate(f"setT({f / FPS:.4f})")
            ff.stdin.write(pg.screenshot(type="jpeg", quality=90))
        pg.evaluate(f"setT({min(tot, 2.3):.3f})")
        pg.screenshot(path=f"{d}/copertina.jpg", type="jpeg", quality=90)
        b.close()
    ff.stdin.close(); ff.wait()
    # audio: voce a pezzi, musica bassa, fruscio a ogni cambio scena, pop quando cade lo spillo, campanello sul finale
    ins, filt, mix = [], [], []
    for k, s in enumerate(scene):
        ins += ["-i", f"{d}/seg-{k}.wav"]
        filt.append(f"[{len(ins)//2}:a]adelay={int(s['voce']*1000)}:all=1[v{k}]"); mix.append(f"[v{k}]")
    ins += ["-i", f"{MAT}/musica/{brano}.mp3"]; m = len(ins) // 2
    filt.append(f"[{m}:a]atrim=0:{tot:.3f},asetpts=N/SR/TB,volume=0.13,afade=t=in:d=0.4,afade=t=out:st={tot-1.6:.3f}:d=1.6[mu]"); mix.append("[mu]")
    eff = []
    for k, s in enumerate(scene[1:], 1):
        eff.append((f"vip-whoosh-0{1 + k % 2}", s["start"] - 0.05, 0.45))
        if k < len(scene) - 1:
            eff.append((f"vip-pop-0{2 + k % 2}", s["start"] + 2.2, 0.55))
    eff.append(("vip-ding-01", scene[-1]["start"] + 0.55, 0.35))
    for j, (nome, at, vol) in enumerate(eff):
        ins += ["-i", f"{MAT}/effetti/{nome}.mp3"]; q = len(ins) // 2
        filt.append(f"[{q}:a]volume={vol},adelay={int(max(0, at)*1000)}:all=1[e{j}]"); mix.append(f"[e{j}]")
    filt.append("".join(mix) + f"amix=inputs={len(mix)}:normalize=0:duration=longest,atrim=0:{tot:.3f},"
                "loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[out]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", muto] + ins +
                   ["-filter_complex", ";".join(filt), "-map", "0:v", "-map", "[out]", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k",
                    "-ar", "48000", "-shortest", "-movflags", "+faststart", f"{d}/reel.mp4"], check=True)
    os.remove(muto)
    json.dump({"scene": scene, "totale": round(tot, 2), "brano": brano, "effetti": [e[0] for e in eff]},
              open(f"{d}/montaggio.json", "w"), indent=1)
    return tot, controllo, sentito


def didascalia(acc, wk, ev, fonti):
    righe = [f"Il weekend {PREP[acc]}: {len(ev)} cose da fare sabato e domenica, {wk['giorni']} {wk['mese']}.", ""]
    for e in ev:
        prezzo = f" · {e['prezzo']}" if e.get("prezzo") else ""
        righe.append(f"📍 {e['titolo'].replace('«', '').replace('»', '')} — {e['giorno']}, {e['ora']}, {e['luogo']} ({e['indirizzo']}){prezzo}")
    tag = "#" + re.sub(r"[^A-Za-z]", "", unicodedata.normalize("NFKD", A[acc]["nome"]).encode("ascii", "ignore").decode()) + "davicino"
    cr = []
    for e in ev:
        m = IE.immagine(SIGLA[0], acc, e["titolo"])
        if m and m["credito"] not in cr: cr.append(m["credito"])
    righe += ["", "Tu dove vai? Scrivilo nei commenti.", "", f"Fonti: {fonti}. Orari e programmi possono cambiare: controlla prima di andare."]
    if cr: righe += ["Immagini: " + "; ".join(c.split(": ", 1)[1] for c in cr) + "."]
    righe += [
              "", f"{tag.lower()} #ilweekend #roma #eventiroma"]
    return "\n".join(righe)


def monta(file, sigla, solo=None):
    D = yaml.safe_load(open(file))
    for i, (acc, ev) in enumerate(D["account"].items()):
        if solo and acc not in solo:
            continue
        d = cartella(sigla, acc)
        if not os.path.exists(f"{d}/voce.wav"):
            print(acc, "manca la voce"); continue
        fonti = ", ".join(sorted({{"060608": "060608 Turismo Roma", "RomaToday": "RomaToday", "Facebook": "pagine Facebook degli organizzatori"}[e["fonte"]] for e in ev}))
        t0 = time.time()
        sig = os.path.basename(file)[0]
        foto = [IE.immagine(sig, acc, e["titolo"]) for e in ev]
        tot, controllo, sentito = monta_uno(acc, D["weekend"], ev, fonti, d, BRANI[i % len(BRANI)], foto)
        SIGLA[0] = sig
        open(f"{d}/didascalia.txt", "w").write(didascalia(acc, D["weekend"], ev, fonti))
        bassi = [c for c in controllo if c["riconosciute"] < 0.8 * c["parole"]]
        print(f"{acc}: {tot:.1f} s, montato in {time.time()-t0:.0f} s; righe poco riconosciute: {bassi or 'nessuna'}", flush=True)
        print("   sentito:", sentito, flush=True)


if __name__ == "__main__":
    cmd, file, sigla, *solo = sys.argv[1:]
    {"voce": voce, "monta": monta}[cmd](file, sigla, solo or None)
