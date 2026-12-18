# Macchina «da vicino» · codice (4): Il weekend e galleria dei caroselli

Aggiunto il 23 novembre 2026, sera; aggiornato alle 23 con le immagini degli eventi e gli eventi da Facebook. Completa `claude/macchina-da-vicino-codice.md`, `-2` e `-3`. Percorsi relativi a `/home/claude/macchina`.

Uso (reel del giovedì, eventi del weekend dopo):
1. ricerca eventi: `weekend/tr_elenco.py`, `tr_dettagli.py`, `rt_elenco.py`, `rt_dettagli.py`, `candidati.py`, `stampa.py B` (vedi codice-3); in più gli eventi di Facebook: Riccardo salva i link della pagina eventi con l'intervallo di date, si tengono quelli del weekend e si passano ad Apify (`alfalfa/facebook-events-scraper`, `startUrls` come elenco di stringhe, `maxEvents` 1, tetto di spesa); il dataset si legge solo dal connettore Apify (`get-dataset-items` con `fields` compatti), poi `weekend/fb/coord.tsv` → `python3 weekend/fb/assegna_fb.py`. Le coordinate di Facebook a volte sono sbagliate: l'indirizzo si legge nella descrizione;
2. scegliere 2-3 eventi per account in `weekend/<sigla>.yaml` (giorno, ora, categoria, titolo, frase, luogo, indirizzo, prezzo, icona, fonte `060608`/`RomaToday`/`Facebook`, `link` per Facebook, voce);
3. immagini: `weekend/img/immagini.json` (file, credito, pagina, autore, licenza, w, h) e `weekend/img/eventi.yaml` («A|account|titolo: nome»). Locandine ufficiali solo senza persone riconoscibili («Immagine: organizzatore»); altrimenti foto del luogo da Wikimedia Commons (client `codice/wm.py`, solo miniature di larghezza standard);
4. `GEMINI_TTS_KEY=… python3 caroselli/weekend_reel.py voce weekend/B.yaml <data-uscita> [acc…]` (una richiesta per reel; per rifare una voce spostare prima `voce.wav` e `voce_meta.json`);
5. `python3 caroselli/weekend_reel.py monta weekend/B.yaml <data-uscita> [acc…]` (circa 100 s a reel);
6. `TETTO_EUR=… GEMINI_API_KEY=… python3 innesto/weekend_in_coda.py weekend/B.yaml <data-uscita> <sabato> [acc…]` (controlli e revisori; cancellare prima `innesto/misure/<id>.json` se il reel è cambiato);
7. caroselli: `PYTHONPATH=weekend python3 caroselli/fai_weekend.py weekend/A.yaml <data-uscita> [acc…]` e `caroselli/didascalie_weekend.py`;
8. coda: `innesto/weekend_fb_in_coda.py` (modello per i prossimi: anteprime, schede, strisce dei caroselli, calendario, registro), poi pubblicare `coda.json`, `lancio.json`, `v/`, `p/`, `cs/` partendo dalla versione viva della pagina.

Lezioni: i revisori bocciano gli eventi fuori dalle zone dell'account (Teatro Ghione per Aurelio, PalaTiziano al Flaminio per Cassia), due eventi nello stesso posto e la frase «sabato e domenica» se gli eventi sono tutti dello stesso giorno (ora il codice lo gestisce: `solo_un_giorno`); la metà bassa dello schermo va usata (striscia rossa che scorre). Con la versione di `av` installata faster-whisper vuole l'audio già decodificato (numpy). Nella scheda finale dei caroselli il biglietto rosso va in alto, altrimenti copre le fonti.

## `caroselli/weekend_reel.py`

Reel di Il weekend: voce, taglio per scena, grafica animata con le immagini degli eventi, montaggio

```python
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
```

## `weekend/immagini_evento.py`

Immagine e credito di un evento

```python
"""Immagine e credito di un evento di Il weekend (img/eventi.yaml + img/immagini.json)."""
import json, os, yaml
D = os.path.dirname(os.path.abspath(__file__))
_M = json.load(open(f"{D}/img/immagini.json"))
_E = yaml.safe_load(open(f"{D}/img/eventi.yaml")) or {}

def immagine(sigla, acc, titolo):
    n = _E.get(f"{sigla}|{acc}|{titolo}")
    if not n or n not in _M:
        return None
    m = dict(_M[n]); m["path"] = f"{D}/{m['file']}"; m["nome"] = n
    m["ritratto"] = m["h"] / m["w"] > 0.8   # locandine verticali: intere, su sfondo sfocato
    return m
```

## `caroselli/weekend.py`

Caroselli di Il weekend (schede 1080×1350): copertina, una scheda per evento con l'immagine, scheda finale

```python
"""Caroselli di «Il weekend»: copertina, una scheda per evento, scheda finale con domanda e fonti."""
import motore
from motore import esc

PALETTE = {"bg": "#F3ECE0", "ink": "#1E1A17", "acc": "#D9482B", "line": "#E2D6C3", "card": "#FFFDF8", "muted": "#6E6258"}
GIORNI = {"sab": "Sabato", "dom": "Domenica"}

CSS = """
.cov{height:100%;display:flex;flex-direction:column;justify-content:center;gap:34px}
.cov .kick{font:700 30px Inter;letter-spacing:.2em;text-transform:uppercase;color:var(--acc)}
.cov .date{font:400 270px/0.86 Anton;letter-spacing:-.01em;color:var(--ink)}
.cov .date small{display:block;font-size:120px;color:var(--acc);margin-top:14px}
.cov h1{font:800 62px/1.08 Inter;max-width:900px}
.cov .chips{display:flex;gap:14px;flex-wrap:wrap}
.chip{display:inline-block;border:3px solid var(--ink);border-radius:999px;padding:10px 24px;font:700 28px Inter}
.ticket{position:absolute;right:-40px;top:120px;width:300px;height:170px;background:var(--acc);border-radius:22px;transform:rotate(12deg);opacity:.95}
.ticket:before,.ticket:after{content:"";position:absolute;top:58px;width:54px;height:54px;border-radius:50%;background:var(--bg)}
.ticket:before{left:-27px}.ticket:after{right:-27px}
.ev{height:100%;display:flex;flex-direction:column;gap:26px;padding-top:30px}
.ev .when{display:flex;align-items:stretch;gap:0;align-self:flex-start;border:4px solid var(--ink);border-radius:22px;overflow:hidden}
.ev .when .d{background:var(--ink);color:var(--bg);padding:18px 26px;font:400 64px/1 Anton;text-transform:uppercase;letter-spacing:.02em}
.ev .when .h{padding:18px 26px;font:800 44px/1 Inter;display:flex;align-items:center}
.ev .cat{font:700 26px Inter;letter-spacing:.18em;text-transform:uppercase;color:var(--acc)}
.ev h2{font:800 70px/1.05 Inter;letter-spacing:-.01em}
.ev p{font:500 37px/1.38 Inter;color:#3B332D;max-width:930px}
.ev .where{margin-top:auto;display:flex;gap:22px;align-items:flex-start;background:var(--card);border-radius:24px;padding:28px 30px;border:2px solid var(--line)}
.ev .pin{flex:none;width:58px;height:58px;border-radius:50% 50% 50% 0;transform:rotate(-45deg);background:var(--acc);margin-top:6px}
.ev .where b{display:block;font:800 36px/1.2 Inter}
.ev .where span{display:block;font:500 30px/1.3 Inter;color:var(--muted);margin-top:6px}
.ev .price{position:absolute;right:0;top:30px;background:var(--acc);color:#fff;font:800 34px Inter;padding:14px 26px;border-radius:999px;transform:rotate(4deg)}
.deco{position:absolute;right:-30px;top:330px;width:520px;height:520px;pointer-events:none}
.deco .num{position:absolute;right:40px;top:-40px;font:400 520px/1 Anton;color:transparent;-webkit-text-stroke:4px var(--line)}
.deco .ico{position:absolute;right:120px;top:150px;width:250px;height:250px;color:var(--acc);opacity:.9}
.deco .ico svg{width:100%;height:100%}
.ev .where{position:relative;z-index:2}
.ev p{position:relative;z-index:2;max-width:640px}
.foto{position:relative;width:100%;height:460px;border-radius:24px;overflow:hidden;border:6px solid #fff;box-shadow:0 16px 36px rgba(30,26,23,.16);
 transform:rotate(-1deg);background:#222;flex:none;z-index:2}
.foto .bg{position:absolute;inset:-30px;background-size:cover;background-position:center;filter:blur(22px) brightness(.75)}
.foto img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.foto.rit img{object-fit:contain}
.foto .cr{position:absolute;left:0;right:0;bottom:0;padding:34px 18px 10px;font:600 19px/1.2 Inter;color:#fff;background:linear-gradient(transparent,rgba(0,0,0,.65))}
.ev.cf{gap:18px;padding-top:10px}
.ev.cf .when .d{font-size:52px;padding:12px 22px}
.ev.cf .when .h{font-size:34px;padding:12px 22px}
.ev.cf h2{font-size:56px}
.ev.cf p{font-size:31px;max-width:900px}
.ev.cf .where{padding:20px 24px}
.ev.cf .where b{font-size:31px}.ev.cf .where span{font-size:26px}
.ev.cf ~ .deco, .deco.cf{display:none}
.fin{height:100%;display:flex;flex-direction:column;justify-content:center;gap:40px}
.fin h2{font:400 150px/0.9 Anton;color:var(--acc)}
.fin p{font:700 46px/1.25 Inter;max-width:900px}
.fin .src{font:500 27px/1.45 Inter;color:var(--muted);border-top:3px solid var(--line);padding-top:28px}
"""

def copertina(acc, weekend, n_eventi):
    return (f'<div class="ticket"></div><div class="cov"><div class="kick">Il weekend nel quartiere</div>'
            f'<div class="date">{esc(weekend["giorni"])}<small>{esc(weekend["mese"])}</small></div>'
            f'<h1>{n_eventi} cose da fare {esc(acc["prep_apertura"])} questo fine settimana</h1>'
            f'<div class="chips"><span class="chip">{esc(weekend["etichetta"])}</span><span class="chip">Scorri →</span></div></div>')

ICONE = {  # pittogrammi a tratto, 24×24
 "musica": '<path d="M9 18V5l11-2v13"/><circle cx="6" cy="18" r="3"/><circle cx="17" cy="16" r="3"/>',
 "teatro": '<path d="M3 4h8v6a4 4 0 0 1-8 0z"/><path d="M13 9h8v6a4 4 0 0 1-8 0z"/><path d="M5 7h.01M9 7h.01M15 12h.01M19 12h.01"/><path d="M5.5 10.5q1.5 1 3 0M15.5 16.5q1.5-1 3 0"/>',
 "libro": '<path d="M2 5c3-1 6-1 10 1v14c-4-2-7-2-10-1z"/><path d="M22 5c-3-1-6-1-10 1v14c4-2 7-2 10-1z"/>',
 "foto": '<rect x="2" y="6" width="20" height="14" rx="2"/><circle cx="12" cy="13" r="4"/><path d="M8 6l2-3h4l2 3"/>',
 "arte": '<path d="M12 3a9 9 0 1 0 0 18c1.5 0 2-1 2-2s-1-2 0-3 3 0 4-1 3-2 3-5c0-4-4-7-9-7z"/><circle cx="7.5" cy="11" r="1.3"/><circle cx="11" cy="7" r="1.3"/><circle cx="16" cy="8.5" r="1.3"/>',
 "regalo": '<rect x="3" y="9" width="18" height="12" rx="1"/><path d="M2 9h20v-3H2zM12 6v15"/><path d="M12 6c-2-4-6-3-5 0M12 6c2-4 6-3 5 0"/>',
 "bambini": '<circle cx="12" cy="9" r="6"/><path d="M12 15v6M9 21h6"/><path d="M10 8h.01M14 8h.01M10 11q2 1.5 4 0"/>',
 "albero": '<path d="M12 2l5 7h-3l4 6h-3l4 5H5l4-5H6l4-6H7z"/><path d="M12 20v2"/>',
 "sport": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3v18"/><path d="M5.6 5.6q4 6.4 0 12.8M18.4 5.6q-4 6.4 0 12.8"/>',
}

def icona(nome, colore="currentColor"):
    return (f'<svg viewBox="0 0 24 24" fill="none" stroke="{colore}" stroke-width="1.6" stroke-linecap="round" '
            f'stroke-linejoin="round">{ICONE.get(nome, ICONE["albero"])}</svg>')

def evento(e, i=1, foto=None):
    prezzo = f'<div class="price">{esc(e["prezzo"])}</div>' if e.get("prezzo") else ""
    if foto:
        url = "file://" + foto["path"]
        fh = (f'<div class="foto{" rit" if foto["ritratto"] else ""}"><div class="bg" style="background-image:url(\'{url}\')"></div>'
              f'<img src="{url}"><div class="cr">{esc(foto["credito"])}</div></div>')
        return (f'<div class="ev cf">{prezzo}<div class="when"><div class="d">{esc(e["giorno"])}</div><div class="h">{esc(e["ora"])}</div></div>{fh}'
                f'<div class="cat">{esc(e["categoria"])}</div><h2>{esc(e["titolo"])}</h2><p>{esc(e["frase"])}</p>'
                f'<div class="where"><div class="pin"></div><div><b>{esc(e["luogo"])}</b><span>{esc(e["indirizzo"])}</span></div></div></div>')
    deco = (f'<div class="deco"><div class="num">{i}</div><div class="ico">{icona(e.get("icona", "albero"))}</div></div>')
    return (f'{deco}<div class="ev">{prezzo}<div class="when"><div class="d">{esc(e["giorno"])}</div><div class="h">{esc(e["ora"])}</div></div>'
            f'<div class="cat">{esc(e["categoria"])}</div><h2>{esc(e["titolo"])}</h2><p>{esc(e["frase"])}</p>'
            f'<div class="where"><div class="pin"></div><div><b>{esc(e["luogo"])}</b><span>{esc(e["indirizzo"])}</span></div></div></div>')

def finale(acc, domanda, fonti):
    return (f'<div class="ticket" style="top:150px;right:-60px;transform:rotate(-10deg)"></div>'
            f'<div class="fin"><h2>Ci vai?</h2><p>{esc(domanda)}</p><p style="font-weight:500;color:var(--muted)">Salva il post per non perderti niente.</p>'
            f'<div class="src">Fonti: {esc(fonti)}. Orari e programmi possono cambiare: controlla prima di andare.</div></div>')

def carosello(acc, weekend, eventi, domanda, fonti, cartella, foto=None):
    foto = foto or [None] * len(eventi)
    schede = [copertina(acc, weekend, len(eventi))] + [evento(e, i + 1, foto[i]) for i, e in enumerate(eventi)] + [finale(acc, domanda, fonti)]
    return motore.rendi(schede, CSS, cartella, "Il weekend", acc["nome"], PALETTE)

if __name__ == "__main__":
    acc = {"nome": "Garbatella", "prep_apertura": "a Garbatella"}
    wk = {"giorni": "5-6", "mese": "dicembre", "etichetta": "Sabato e domenica"}
    ev = [{"giorno": "Sab 5", "ora": "ore 17", "categoria": "Concerto", "titolo": "Canti di Natale al Palladium",
           "frase": "Un coro di quartiere e una piccola orchestra per aprire le feste: un'ora di musica nel teatro di piazza Bartolomeo Romano.",
           "luogo": "Teatro Palladium", "indirizzo": "Piazza Bartolomeo Romano 8", "prezzo": "Gratis"},
          {"giorno": "Dom 6", "ora": "10-19", "categoria": "Mercatino", "titolo": "Mercatino dell'artigianato",
           "frase": "Banchi di artigiani e piccoli produttori, per i primi regali fatti a mano.", "luogo": "Piazza Sauli", "indirizzo": "Garbatella", "prezzo": ""}]
    print(carosello(acc, wk, ev, "Con chi ci vai? Taggalo nei commenti.", "060608 Turismo Roma, RomaToday", "/tmp/prova-weekend"))
```

## `caroselli/fai_weekend.py`

Rende i caroselli da un file di eventi

```python
"""Rende i caroselli di Il weekend da un file di eventi (A.yaml / B.yaml)."""
import sys, yaml, json
sys.path.insert(0, "/home/claude/macchina/caroselli")
import weekend
sys.path.insert(0, "/home/claude/macchina/weekend")
import immagini_evento as IE, os
PREP = {"prati": "nel quartiere Prati e dintorni", "trieste-salario": "nei quartieri Trieste e Salario", "pietralata": "a Pietralata e dintorni",
        "centocelle": "a Centocelle e dintorni", "torre-angela": "a Torre Angela e dintorni", "garbatella": "alla Garbatella e dintorni",
        "torrino": "tra il quartiere Torrino e l'EUR", "ostia": "a Ostia", "monteverde": "a Monteverde e dintorni",
        "montesacro": "a Montesacro", "cinecitta": "nel quartiere Cinecittà", "marconi": "nel quartiere Marconi", "aurelio": "nel quartiere Aurelio",
        "primavalle": "a Primavalle", "cassia": "nel quartiere Cassia"}
A = yaml.safe_load(open("/home/claude/macchina/dati/account.yaml"))
DOMANDE = ["Quale scegli? Scrivilo nei commenti.", "Con chi ci vai? Taggalo nei commenti.", "Manca qualcosa? Segnalacelo nei commenti."]
def main(file, sigla, solo=None):
    D = yaml.safe_load(open(file)); out = {}
    for i, (acc, ev) in enumerate(D["account"].items()):
        if solo and acc not in solo: continue
        fonti = ", ".join(sorted({{"060608": "060608 Turismo Roma", "RomaToday": "RomaToday", "Facebook": "pagine Facebook degli organizzatori"}[e["fonte"]] for e in ev}))
        a = {"nome": A[acc]["nome"], "prep_apertura": PREP[acc]}
        sig = os.path.basename(file)[0]
        foto = [IE.immagine(sig, acc, e["titolo"]) for e in ev]
        g = " ".join(e["giorno"] for e in ev); sab, dom = D["weekend"]["giorni"].split("-")
        wk = dict(D["weekend"], etichetta=f"Sabato {sab}") if "Dom" not in g else dict(D["weekend"], etichetta=f"Domenica {dom}") if "Sab" not in g else D["weekend"]
        out[acc] = weekend.carosello(a, wk, ev, DOMANDE[i % 3], fonti, f"/home/claude/macchina/caroselli/out/il-weekend-{sigla}/{acc}", foto)
        print(acc, len(out[acc]), flush=True)
    return out
if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3:] or None)
```

## `caroselli/didascalie_weekend.py`

Didascalie dei caroselli

```python
import yaml, sys, re
sys.path.insert(0, ".")
from fai_weekend import PREP
import immagini_evento as IE, os
A = yaml.safe_load(open("/home/claude/macchina/dati/account.yaml"))
def tag(nome): return "#" + re.sub(r"[^A-Za-zÀ-ÿ]", "", nome.replace("à", "a").replace("è", "e")) + "davicino"
def scrivi(file, sigla):
    D = yaml.safe_load(open(file))
    for acc, ev in D["account"].items():
        righe = [f"Il weekend {PREP[acc]}: {len(ev)} cose da fare {D['weekend']['giorni']} {D['weekend']['mese']}.", ""]
        for e in ev:
            prezzo = f" · {e['prezzo']}" if e.get("prezzo") else ""
            righe.append(f"📍 {e['titolo'].replace('«','').replace('»','')} — {e['giorno']}, {e['ora']}, {e['luogo']} ({e['indirizzo']}){prezzo}")
        fonti = ", ".join(sorted({{"060608": "060608 Turismo Roma", "RomaToday": "RomaToday", "Facebook": "pagine Facebook degli organizzatori"}[e["fonte"]] for e in ev}))
        cr = []
        for e in ev:
            m = IE.immagine(os.path.basename(file)[0], acc, e["titolo"])
            if m and m["credito"] not in cr: cr.append(m["credito"])
        righe += ["", "Tu dove vai? Scrivilo nei commenti.", "", f"Fonti: {fonti}. Orari e programmi possono cambiare: controlla prima di andare."]
        if cr: righe += ["Immagini: " + "; ".join(c.split(": ", 1)[1] for c in cr) + "."]
        righe += ["",
                  f"{tag(A[acc]['nome'])} #ilweekend #roma #eventiroma"]
        open(f"/home/claude/macchina/caroselli/out/il-weekend-{sigla}/{acc}/didascalia.txt", "w").write("\n".join(righe))
if __name__ == "__main__":
    scrivi(sys.argv[1], sys.argv[2])
```

## `innesto/weekend_in_coda.py`

Reel di Il weekend nella macchina: controlli, revisori

```python
"""Porta i reel di «Il weekend» nella macchina: controlli gratuiti, i due revisori, anteprima e scheda nella coda,
riga nel registro. Uso: python3 innesto/weekend_in_coda.py <eventi.yaml> <sigla-uscita> <sabato> [acc...]
  es. python3 innesto/weekend_in_coda.py weekend/B.yaml 2026-12-10 2026-12-12"""
import json, os, sys, time, importlib.util
os.chdir("/home/claude/macchina")
sys.path.insert(0, "/home/claude/macchina/codice"); sys.path.insert(0, "/home/claude/macchina/caroselli"); sys.path.insert(0, "/home/claude/macchina/innesto")
os.environ.setdefault("WHISPER_MODELLO", "base")
import yaml, revisori, regole
import misura as MIS
import prepara_coda as PC
from fai_weekend import PREP

PC.NOMI["il-weekend"] = "Il weekend"
ACC = yaml.safe_load(open("dati/account.yaml"))
FONTI = {"060608": "060608 Turismo Roma (turismoroma.it)", "RomaToday": "RomaToday (romatoday.it/eventi)",
         "Facebook": "Facebook, pagina dell'evento dell'organizzatore"}


def uno(acc, ev, wk, sigla, sabato):
    rid = f"il-weekend-{acc}-{sabato}-reel"
    d = f"caroselli/out/il-weekend-reel-{sigla}/{acc}"
    r = {"id": rid, "rubrica": "il-weekend", "account": acc, "file": os.path.abspath(f"{d}/reel.mp4")}
    fm = f"innesto/misure/{rid}.json"
    if not os.path.exists(fm):
        m = MIS.misura(r); m["id"] = rid
        json.dump(m, open(fm, "w"), ensure_ascii=False, indent=1)
    m = json.load(open(fm))
    rub = revisori.carica_rubrica("il-weekend")
    a = ACC[acc]
    titolo = f"Il weekend {PREP[acc]}: {wk['giorni']} {wk['mese']}"
    sotto = " · ".join(e["titolo"].replace("«", "").replace("»", "") for e in ev)
    copione = " ".join(json.load(open(f"{d}/copione.json")))
    didascalia = open(f"{d}/didascalia.txt").read()
    fonti = sorted({f"{FONTI[e['fonte']]}{(' ' + e['link']) if e.get('link') else ''}: {e['titolo']}, {e['giorno']} {e['ora']}, {e['luogo']}, {e['indirizzo']}" for e in ev})
    rc = revisori.rivedi_contenuto(rub, a["nome"], titolo, sotto, copione, didascalia, fonti, a.get("zone"))
    rr = revisori.rivedi_reel(rub, a["nome"], r["file"], m, apertura=a["apertura"] if a.get("con_quartiere") else None)
    blocchi = [] if m["regola_nomi"]["ok"] is not False else [m["regola_nomi"]["perche"]]
    blocchi += regole.blocchi_dai_fatti(rc)
    esito, motivi = regole.esito(rc["voto"], rr["voto"], 0, blocchi)
    out = {"id": rid, "rubrica": "il-weekend", "account": acc, "file": r["file"], "titolo": titolo, "contenuto": rc, "reel": rr,
           "blocchi": blocchi, "esito": esito, "motivi": motivi, "avvisi_codice": m["avvisi"], "quando": time.strftime("%Y-%m-%d %H:%M")}
    json.dump(out, open(f"innesto/revisioni/{rid}.json", "w"), ensure_ascii=False, indent=1)
    return out


if __name__ == "__main__":
    file, sigla, sabato, *solo = sys.argv[1:]
    D = yaml.safe_load(open(file))
    for acc, ev in D["account"].items():
        if solo and acc not in solo:
            continue
        o = uno(acc, ev, D["weekend"], sigla, sabato)
        print(f"{o['id']}: contenuto {o['contenuto']['voto']} reel {o['reel']['voto']} → {o['esito']}"
              f"{' | blocchi: ' + '; '.join(o['blocchi']) if o['blocchi'] else ''}", flush=True)
        for k in ("contenuto", "reel"):
            for x in o[k].get("modifiche", [])[:3]:
                print(f"   {k}: {x.get('cosa', x)}"[:260], flush=True)
```

## `weekend/fb/assegna_fb.py`

Eventi Facebook: account più vicino (soglia 1,6 km)

```python
import sys, csv
sys.path.insert(0, '.')
from assegna import account
righe = []
for r in csv.reader(open('fb/coord.tsv'), delimiter='\t'):
    if len(r) < 6 or not r[1]:
        continue
    acc, zona, d = account(float(r[1]), float(r[2]), soglia=1.6)
    righe.append((acc or '-', zona, d, r[3], r[4], r[5], r[0]))
righe.sort(key=lambda x: (x[0], x[3]))
for x in righe:
    if x[0] != '-':
        print('\t'.join(map(str, x)))
print('--- fuori soglia:', sum(1 for x in righe if x[0]=='-'))
```

## `innesto/weekend_fb_in_coda.py`

Reel e caroselli nella coda, strisce, calendario, registro (eventi Facebook del 23 novembre)

```python
"""Il weekend con gli eventi Facebook (23 nov 2026, sera): mette in coda i reel nuovi del 12-13 dicembre e il carosello
nuovo del 5-6 dicembre, rifà le strisce di tutti i caroselli del 5-6 (scheda finale corretta), aggiorna il calendario.
Uso: python3 innesto/weekend_fb_in_coda.py"""
import glob, json, os, sys, datetime as dt
os.chdir("/home/claude/macchina")
sys.path.insert(0, "codice"); sys.path.insert(0, "innesto")
from PIL import Image
import yaml
import registro as reg
import prepara_coda as PC

PC.NOMI["il-weekend"] = "Il weekend"
ACC = yaml.safe_load(open("dati/account.yaml"))
C = json.load(open("coda/coda.json"))
L = json.load(open("coda/lancio.json"))
R = reg.Registro()
by = {i["id"]: i for i in C}
COL = {i["account"]: i.get("colore") for i in C}
ORA = dt.datetime.now().strftime("%Y-%m-%d %H:%M")
B = yaml.safe_load(open("weekend/B.yaml"))
REEL = ["pietralata", "cinecitta", "montesacro"]
ORIG_R = "Il weekend: eventi del 12-13 dicembre dalle pagine Facebook degli organizzatori (Apify, 23 novembre), reel prodotti dalla macchina il 23 novembre"
ORIG_C = "caroselli prodotti dalla macchina il 23 novembre (eventi dalle pagine Facebook degli organizzatori)"
NOTA = "Eventi dalle pagine Facebook degli organizzatori, raccolti il 23 novembre: da ricontrollare martedì prima dell'uscita."


def metti(item):
    for k, x in enumerate(C):
        if x["id"] == item["id"]:
            C[k] = item; return
    C.append(item)


def libera(id_):
    """Una riserva tolta dal calendario torna libera."""
    if id_ in by:
        by[id_]["lancio"] = None; by[id_]["lancio_ord"] = None


def slot(acc, giorno, item, formato, titolo):
    for g in L[acc]["giorni"]:
        if g["giorno"] == giorno:
            vecchio = (g.get("slot") or {}).get("id")
            if vecchio and vecchio != item:
                libera(vecchio)
            g["slot"] = {"id": item, "rubrica": "il-weekend", "rubrica_nome": "Il weekend", "titolo": titolo, "formato": formato,
                         "livello": "prodotto" if formato == "carosello" else "da confermare", "stato_reel": "da confermare", "nota": ""}
            g["manca"] = None
            return vecchio
    raise KeyError(f"{acc} {giorno}")


# 1. reel del 12-13 dicembre
for acc in REEL:
    rid = f"il-weekend-{acc}-2026-12-12-reel"
    rev = json.load(open(f"innesto/revisioni/{rid}.json"))
    assert rev["esito"] == "coda", (rid, rev["esito"])
    m = json.load(open(f"innesto/misure/{rid}.json"))
    durata, corr = PC.anteprima(rev["file"], m, f"coda/v/{rid}.mp4", f"coda/p/{rid}.jpg")
    it = PC.scheda(rev, m, durata, corr)
    it.update({"sottotitolo": " · ".join(e["titolo"].replace("«", "").replace("»", "") for e in B["account"][acc]),
               "origine": ORIG_R, "lancio": "Esce gio 10/12", "lancio_ord": 20261210, "formato": "reel", "inserito": ORA})
    metti(it)
    v = slot(acc, "gio 10/12", rid, "reel", "Eventi del 12-13 dicembre (reel pronto)")
    print(rid, round(os.path.getsize(f"coda/v/{rid}.mp4") / 1e6, 1), "MB; tolto dal calendario:", v)
    if rid not in R.righe:
        R.aggiungi({"id": rid, "rubrica": "il-weekend", "account": acc, "formato": "reel", "stato": "da confermare",
                    "titolo": rev["titolo"], "voti": {"contenuto": rev["contenuto"]["voto"], "reel": rev["reel"]["voto"]},
                    "file": {"anteprima": f"coda/v/{rid}.mp4", "originale": rev["file"]}, "didascalia": it["didascalia"], "origine": ORIG_R})

# 2. strisce dei caroselli del 5-6 dicembre (tutti: la scheda finale è cambiata) e carosello nuovo di Cinecittà
for d in sorted(glob.glob("caroselli/out/il-weekend-2026-12-03/*")):
    acc = os.path.basename(d); cid = f"il-weekend-{acc}-2026-12-05-carosello"
    imgs = sorted(glob.glob(f"{d}/[0-9][0-9].jpg"))
    s = Image.new("RGB", (720 * len(imgs), 900))
    for k, f in enumerate(imgs):
        s.paste(Image.open(f).convert("RGB").resize((720, 900), Image.LANCZOS), (720 * k, 0))
    s.save(f"coda/cs/{cid}.jpg", "JPEG", quality=78, optimize=True)
    did = open(f"{d}/didascalia.txt").read()
    if cid in by:
        by[cid]["didascalia"] = did; by[cid]["schede"] = len(imgs); by[cid]["sottotitolo"] = f"Carosello · {len(imgs)} schede"
        continue
    it = {"id": cid, "rubrica": "Il weekend", "quartiere": ACC[acc]["nome"], "account": acc, "colore": COL.get(acc, "#2F3A4A"),
          "titolo": "Il weekend del 5-6 dicembre", "sottotitolo": f"Carosello · {len(imgs)} schede", "formato": "carosello",
          "copertina": None, "video": None, "voto_contenuto": None, "voto_reel": None, "motivi_contenuto": [NOTA],
          "suggerimenti_contenuto": [], "motivi_reel": [], "suggerimenti_reel": [], "correzioni_codice": [], "didascalia": did,
          "carosello": None, "stato": "da_confermare", "versione": 1, "lancio": "Esce gio 3/12 · carosello", "lancio_ord": 20261203,
          "inserito": ORA, "origine": ORIG_C, "striscia": f"cs/{cid}.jpg", "schede": len(imgs)}
    metti(it)
    v = slot(acc, "gio 3/12", cid, "carosello", "Eventi del 5-6 dicembre")
    print(cid, len(imgs), "schede; tolto dal calendario:", v)
    if cid not in R.righe:
        R.aggiungi({"id": cid, "rubrica": "il-weekend", "account": acc, "formato": "carosello", "stato": "da confermare",
                    "titolo": "Il weekend del 5-6 dicembre", "voti": {}, "file": {"schede": d}, "didascalia": did, "origine": ORIG_C})

R.salva()
json.dump(C, open("coda/coda.json", "w"), ensure_ascii=False, indent=1)
json.dump(L, open("coda/lancio.json", "w"), ensure_ascii=False, indent=1)
print("in coda:", len(C))
```

## `rubriche/il-weekend.yaml`

Scheda della rubrica per i revisori

```yaml
nome: "Il weekend"
slug: il-weekend
stato: prova
promessa: "Due o tre cose da fare nel quartiere sabato e domenica, con giorno, ora e indirizzo."
pubblico: "chi abita nel quartiere o ci passa ogni giorno"

calendario:
  giorno: giovedì
  riserva: false
  carosello: true

reel:
  durata_s: [25, 40]
  voce: Vindemiatrix
  modello_voce: gemini-3.1-flash-tts-preview
  musica: "vip-pop-cool-01, vip-swing-giocoso-01, vip-pop-giocoso-01 (a rotazione)"
  struttura:
    - {momento: aggancio, da_s: 0, a_s: 6, cosa: "date del weekend e quartiere (con il nome di apertura di dati/account.yaml): «Questo weekend nel quartiere Prati…: due idee per…»"}
    - {momento: eventi, da_s: 6, a_s: 28, cosa: "una scena per evento: giorno e ora, categoria, titolo, una frase, luogo e indirizzo"}
    - {momento: uscita, da_s: 28, a_s: 35, cosa: "«Ci vai?», invito a salvare il reel e a seguire l'account, avviso che orari e programmi possono cambiare"}
  stile: "carta color crema, rosso #D9482B, Anton e Inter; biglietti, spillo sulla mappa, numeri grandi a contorno, striscia rossa che scorre in basso"
  codice: "caroselli/weekend_reel.py (reel) e caroselli/weekend.py (carosello); eventi in weekend/<sigla>.yaml"

soggetti:
  materia: illimitata
  fonti:
    - "060608 Turismo Roma (turismoroma.it, pagine degli eventi con le coordinate)"
    - "RomaToday, sezione eventi (con Crawl4AI)"
    - "pagine Facebook degli eventi, pubblicate dagli organizzatori (raccolte con Apify)"
  regole:
    - "l'evento è nel quartiere o a pochi minuti (assegnato per vicinanza alle zone dell'account)"
    - "si svolge sabato o domenica del weekend del reel"
    - "giorno, ora, luogo e indirizzo vengono dalla pagina della fonte"
  esclusi:
    - "eventi a pagamento molto cari o su invito"
    - "eventi politici o religiosi di parte"
  fatti_con_fonte: true
  esaurito_quando: "mai: ogni settimana ci sono eventi nuovi"

revisore_contenuto:
  criteri:
    - "gli eventi sono davvero nel quartiere o a pochi minuti, non in centro"
    - "giorno, ora e indirizzo sono chiari e coerenti tra voce, schermo e didascalia"
    - "le proposte sono varie (non tre spettacoli uguali) e adatte a chi abita lì"
    - "la frase su ogni evento dice perché andarci, senza tono da pubblicità"
  esempi_buoni: []
  esempi_cattivi: []

revisore_reel:
  criteri:
    - "nei primi 2 secondi si capiscono le date e il quartiere"
    - "giorno, ora, titolo e indirizzo si leggono anche senza audio"
    - "tutto lo schermo è usato: niente metà bassa vuota"
    - "nessuna scena ferma oltre 8 secondi"
    - "la voce e le scritte vanno insieme (la scena cambia quando cambia l'evento)"
    - "coda dopo l'ultima frase sotto i 3 secondi"
    - "audio senza picchi; musica sotto la voce"
  difetti_noti: []

didascalia:
  modello: "Il weekend {quartiere}: {n} cose da fare.\n\n📍 un evento per riga (titolo — giorno, ora, luogo, indirizzo)\n\nTu dove vai? Scrivilo nei commenti.\n\nFonti: {fonti}. Orari e programmi possono cambiare: controlla prima di andare."
  hashtag: ["#<quartiere>davicino", "#ilweekend", "#roma", "#eventiroma"]
  crediti: false

soglie:
  contenuto: 6.5
  reel: 6.5
```

## Galleria dei caroselli nella pagina-coda (`coda/index.html`)

Sostituisce lo scorrimento nativo, che nell'app di Claude non funzionava: swipe gestito in JavaScript (`touch-action: pan-y`), frecce, pallini, strisce caricate solo vicino allo schermo.

```css
.gal { position: relative; width: 100%; aspect-ratio: 4 / 5; overflow: hidden; background: #111; touch-action: pan-y; user-select: none; -webkit-user-select: none; }
.gal .tr { display: flex; height: 100%; transition: transform .28s ease; will-change: transform; }
.gal .sl { flex: none; width: 100%; height: 100%; background-repeat: no-repeat; }
.gal .nav { position: absolute; top: 0; bottom: 0; width: 28%; border: 0; background: none; padding: 0; cursor: pointer; display: flex; align-items: center; -webkit-tap-highlight-color: transparent; }
.gal .nav.p { left: 0; justify-content: flex-start; } .gal .nav.n { right: 0; justify-content: flex-end; }
.gal .nav i { width: 38px; height: 38px; margin: 0 8px; border-radius: 50%; background: rgba(0,0,0,.55); color: #fff; font: 700 22px/38px system-ui; font-style: normal; text-align: center; }
.gal .nav[disabled] i { opacity: 0; }
.dots { display: flex; justify-content: center; gap: 6px; padding: 8px 0 10px; background: #111; }
.dots b { width: 7px; height: 7px; border-radius: 50%; background: #555; } .dots b.on { background: #fff; }
.galwrap { position: relative; background: #111; display: flex; justify-content: center; }
```

```javascript
  const lazy = new IntersectionObserver((es) => { es.forEach((en) => { if (!en.isIntersecting) return;
  en.target.querySelectorAll(".sl[data-bg]").forEach((d) => { d.style.backgroundImage = `url('${d.dataset.bg}')`; d.removeAttribute("data-bg"); });
  lazy.unobserve(en.target); }); }, { rootMargin: "600px 0px" });

      const n = it.schede || 1;
      const imgs = Array.from({ length: n }, (_, i) => el("div", { class: "sl", "data-bg": it.striscia, style: `background-size:${n * 100}% 100%;background-position:${n > 1 ? (i / (n - 1)) * 100 : 0}% 0` }));
      const cnt = el("span", { class: "cnt", text: "1/" + n });
      const tr = el("div", { class: "tr" }, ...imgs);
      const prev = el("button", { class: "nav p", "aria-label": "Scheda precedente" }, el("i", { text: "‹" }));
      const next = el("button", { class: "nav n", "aria-label": "Scheda successiva" }, el("i", { text: "›" }));
      const gal = el("div", { class: "gal" }, tr, prev, next);
      const dots = el("div", { class: "dots" }, ...imgs.map(() => el("b")));
      let cur = 0;
      const go = (i) => { cur = Math.max(0, Math.min(n - 1, i)); tr.style.transition = ""; tr.style.transform = `translateX(${-cur * 100}%)`;
        cnt.textContent = (cur + 1) + "/" + n; prev.disabled = cur === 0; next.disabled = cur === n - 1;
        dots.querySelectorAll("b").forEach((d, j) => d.classList.toggle("on", j === cur)); };
      prev.addEventListener("click", (e) => { e.stopPropagation(); go(cur - 1); });
      next.addEventListener("click", (e) => { e.stopPropagation(); go(cur + 1); });
      let x0 = null, y0 = 0, dx = 0, oriz = null;
      gal.addEventListener("touchstart", (e) => { x0 = e.touches[0].clientX; y0 = e.touches[0].clientY; dx = 0; oriz = null; }, { passive: true });
      gal.addEventListener("touchmove", (e) => { if (x0 === null) return; dx = e.touches[0].clientX - x0; const dy = e.touches[0].clientY - y0;
        if (oriz === null && Math.abs(dx) + Math.abs(dy) > 8) oriz = Math.abs(dx) > Math.abs(dy);
        if (oriz) { if (e.cancelable) e.preventDefault(); tr.style.transition = "none"; tr.style.transform = `translateX(calc(${-cur * 100}% + ${dx}px))`; } }, { passive: false });
      gal.addEventListener("touchend", () => { if (oriz) go(cur + (dx < -40 ? 1 : dx > 40 ? -1 : 0)); x0 = null; oriz = null; });
      go(0);
      lazy.observe(gal);
      card.append(el("div", { class: "galwrap" }, el("div", { style: "width:100%;max-width:480px;position:relative" }, gal, cnt, dots)));
```
