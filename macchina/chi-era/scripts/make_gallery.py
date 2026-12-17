#!/usr/bin/env python3
"""Pagina di revisione dei reel: gallery/index.html (video in gallery/reels, copertine in gallery/poster).
  python3 make_gallery.py       prime puntate (versione 2)
  python3 make_gallery.py 2     seconde puntate: gallery2/index.html, dati in out/gallery2.json
"""
import html, json, os, subprocess, sys

ROOT = "/home/claude/davicino"
EP2 = sys.argv[1:] == ["2"]
G = f"{ROOT}/gallery2" if EP2 else f"{ROOT}/gallery"
items = json.load(open(f"{ROOT}/out/gallery2.json" if EP2 else f"{ROOT}/out/gallery.json"))
DMIN, DMAX = round(min(i["dur"] for i in items)), round(max(i["dur"] for i in items))
os.makedirs(f"{G}/poster", exist_ok=True)
for it in items:
    src = f"{ROOT}/out/web/{it['slug']}.mp4"
    poster = f"{G}/poster/{it['slug']}.jpg"
    if os.path.exists(src) and not os.path.exists(poster):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "2.0", "-i", src, "-frames:v", "1", "-vf", "scale=540:-2", "-q:v", "4", poster], check=True)

NOTES = {
    "primavalle": "Ascoltate l'incisione del 1906 (dopo «è il 1906»): ho scelto l'attacco di «O sommo Carlo», che nell'opera canta il baritono da solo, ma non posso sentirla.",
    "monteverde": "La foto d'apertura è il Casino del Bel Respiro di Villa Pamphili: su Commons non ci sono foto libere di via di Donna Olimpia.",
    "garbatella": "Apertura e chiusura mostrano le case della Garbatella: su Commons non c'è una foto libera di piazza Benedetto Brin.",
    "pietralata": "In apertura c'è la chiesa di San Michele Arcangelo a Pietralata: di via Galla Placidia non ci sono foto libere.",
    "montesacro": "In apertura il Ponte Nomentano: di piazza Menenio Agrippa non ci sono foto libere.",
    "torrino": "In apertura una veduta del Torrino: del viale non ci sono foto libere.",
    "cassia": "In apertura la Tomba di Nerone, sulla Cassia.",
}
NOTES2 = {
    "prati_2": "In apertura un luogo del quartiere, la chiesa del Sacro Cuore del Suffragio, non la via.",
    "trieste_2": "In apertura l'arco del quartiere Coppedè, non la piazza.",
    "montesacro_2": "In apertura la Città Giardino, non la via.",
    "pietralata_2": "In apertura una strada di Pietralata, non via Mozart.",
    "centocelle_2": "In apertura piazza dei Mirti, non la via.",
    "torreangela_2": "In apertura la stazione Torre Angela della metro C, non la via.",
    "cinecitta_2": "In apertura la basilica di San Giovanni Bosco, vicina al viale.",
    "garbatella_2": "In apertura un lotto della Garbatella, non la via.",
    "torrino_2": "In apertura e in chiusura la stessa veduta del Torrino, non la via.",
    "ostia_2": "In apertura il pontile di Ostia, non la piazza.",
    "marconi_2": "In apertura il ponte Marconi, non la via.",
    "monteverde_2": "In apertura la circonvallazione Gianicolense a Ponte Bianco, non la via.",
    "aurelio_2": "In apertura la targa di via Maria Malibran, fotografata da Livia Capasso.",
    "primavalle_2": "In apertura una strada di Primavalle, non la via.",
    "cassia_2": "In apertura l'arco di Malborghetto, sulla Flaminia.",
}
if EP2:
    NOTES = NOTES2

def card(it):
    cap = html.escape(it["caption"])
    note = NOTES.get(it["slug"])
    kind = html.escape(it["kind"].upper())
    name = html.escape(it["street"].upper())
    m, s = divmod(round(it["dur"]), 60)
    return f'''
  <article class="reel" id="{it['slug']}" style="--acc:{it['color']}">
    <header class="reel-head">
      <span class="mun">Municipio {it['mun']}</span>
      <h2 class="acct">{html.escape(it['account'])}</h2>
      <span class="dur">{m}:{s:02d}</span>
    </header>
    <div class="frame"><video src="reels/{it['slug']}.mp4" poster="poster/{it['slug']}.jpg" controls playsinline preload="none"></video></div>
    <p class="street">{html.escape(it['kind'] + ' ' + it['street'])}</p>
    <p class="who"><strong>{html.escape(it['person'])}</strong> · {html.escape(it['role'])}</p>
    {f'<p class="note">{html.escape(note)}</p>' if note else ''}
    <details class="cap">
      <summary>Didascalia del post</summary>
      <pre id="cap-{it['slug']}">{cap}</pre>
      <button type="button" class="copy" data-target="cap-{it['slug']}">Copia didascalia</button>
    </details>
  </article>'''

if EP2:
    TITLE, H1 = "Chi era? · seconde puntate", f"Chi era? · seconde puntate, {len(items)} reel"
    INTRO = (f"Un secondo personaggio per ogni quartiere, con la stessa grafica e la stessa voce delle prime puntate. Musiche d'epoca riusate dalla libreria, "
             f"14 effetti sonori nuovi, immagini da Wikimedia Commons. Durano tra {DMIN} e {DMAX} secondi.")
    CHECKS = ["Le voci: le ho controllate con il riconoscimento vocale, non all'ascolto. In Prati vanno sentiti i nomi orientali (Sitti Maani, Persepoli) e «il cuneiforme».",
              "Musica ed effetti: il volume è misurato (−14 LUFS, voce sempre sopra la musica), ma l'equilibrio va confermato in cuffia.",
              "Le foto d'apertura mostrano un luogo del quartiere e non la via (è scritto sotto ogni reel).",
              "Mancano ancora Monteverde (Edward Jenner), Aurelio (Maria Malibran) e Cassia (Gaio Flaminio): le voci si generano l'11 novembre, dopo le 9."]
    FOOT = ("Fatti da Wikipedia in italiano e Wikidata; immagini da Wikimedia Commons e dal magazzino comune, con licenze libere. Voce Gemini (Umbriel), musica ed effetti "
            "sonori ElevenLabs. I video qui sono la versione leggera; i file per Instagram sono quelli inviati in chat.")
else:
    TITLE, H1 = "Chi era? · versione 2", "Chi era? · i 15 reel, versione 2"
    INTRO = (f"Un reel per ogni quartiere, con la voce del martedì. Nella versione 2 ogni storia è più ricca: più immagini d'epoca, una musica per epoca, "
             f"effetti sonori e qualche animazione (neve, fuoco, lumini, pulviscolo). Durano tra {DMIN} e {DMAX} secondi.")
    CHECKS = ["Le voci: le ho controllate con il riconoscimento vocale, non all'ascolto. In Primavalle va sentita l'incisione del 1906.",
              "Musica ed effetti: il volume è misurato (−14 LUFS, voce sempre sopra la musica), ma l'equilibrio va confermato in cuffia.",
              "Le foto d'apertura: dove su Commons non c'era una foto libera della via, c'è un luogo del quartiere (è scritto sotto il reel).",
              "I numerali romani: la voce dice «Gregorio Settimo», i sottotitoli scrivono «Gregorio VII»."]
    FOOT = ("Fatti da Wikipedia in italiano e Wikidata; immagini e registrazione da Wikimedia Commons, con licenze libere. Voce Gemini (Umbriel), musica ed effetti sonori "
            "ElevenLabs (alcuni effetti sintetizzati). I video qui sono la versione leggera; i file per Instagram sono quelli inviati in chat.")
CHECKS_HTML = "".join(f"\n      <li>{html.escape(c)}</li>" for c in CHECKS)

page = f'''<title>{TITLE}</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Crimson+Text:wght@600&family=Inter:wght@400;500;600;700&display=swap">
<style>
/* Layout: testata breve, poi una griglia di reel verticali; ogni scheda ha la targa di marmo della via, come nei video */
:root {{
  --bg: #E7EAEE; --surface: #FBFBFC; --ink: #1D2530; --muted: #5B6170; --line: #CDD2D9;
  --marble: #EFEBE4; --carve: #3A3737; --gold: #C08A12;
  --f-display: "Bebas Neue", "Oswald", Impact, sans-serif;
  --f-plaque: "Crimson Text", Georgia, "Times New Roman", serif;
  --f-body: "Inter", system-ui, -apple-system, "Segoe UI", sans-serif;
}}
@media (prefers-color-scheme: dark) {{ :root:not([data-theme="light"]) {{
  --bg: #11151C; --surface: #1A2029; --ink: #ECE8E1; --muted: #A2A8B3; --line: #2C3440; --gold: #F2C14E; color-scheme: dark; }} }}
:root[data-theme="dark"] {{ --bg: #11151C; --surface: #1A2029; --ink: #ECE8E1; --muted: #A2A8B3; --line: #2C3440; --gold: #F2C14E; color-scheme: dark; }}
body {{ background: var(--bg); color: var(--ink); font-family: var(--f-body); font-size: 15px; line-height: 1.5; }}
.wrap {{ max-width: 1240px; margin: 0 auto; padding-block: 28px 56px; padding-left: max(16px, env(safe-area-inset-left, 0px)); padding-right: max(16px, env(safe-area-inset-right, 0px)); display: grid; gap: 28px; }}
.top {{ display: grid; gap: 10px; max-width: 68ch; }}
.eyebrow {{ font-size: 12px; font-weight: 600; letter-spacing: .14em; text-transform: uppercase; color: var(--muted); display: flex; align-items: center; gap: 8px; }}
.eyebrow::before {{ content: ""; width: 12px; height: 12px; border-radius: 3px; background: #F2C14E; }}
h1 {{ font-family: var(--f-display); font-weight: 400; font-size: clamp(44px, 7vw, 72px); line-height: .95; margin: 0; letter-spacing: .01em; text-wrap: balance; }}
.top p {{ margin: 0; color: var(--muted); }}
.checks {{ background: var(--surface); border: 1px solid var(--line); border-radius: 12px; padding: 16px 18px; display: grid; gap: 8px; max-width: 80ch; }}
.checks h2 {{ font-size: 13px; font-weight: 700; letter-spacing: .08em; text-transform: uppercase; margin: 0; }}
.checks ul {{ margin: 0; padding-left: 18px; display: grid; gap: 4px; }}
.grid {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(min(100%, 330px), 1fr)); gap: 22px; }}
.reel {{ background: var(--surface); border: 1px solid var(--line); border-radius: 14px; padding: 14px; display: grid; gap: 12px; align-content: start; min-width: 0; }}
.reel-head {{ display: grid; grid-template-columns: 1fr auto; align-items: end; row-gap: 2px; }}
.mun {{ grid-column: 1 / -1; font-size: 11px; font-weight: 600; letter-spacing: .14em; text-transform: uppercase; color: var(--muted); display: flex; gap: 7px; align-items: center; }}
.mun::before {{ content: ""; width: 10px; height: 10px; border-radius: 3px; background: var(--acc); }}
.acct {{ font-family: var(--f-display); font-weight: 400; font-size: 34px; line-height: 1; margin: 0; }}
.dur {{ font-variant-numeric: tabular-nums; font-size: 13px; color: var(--muted); }}
.frame {{ aspect-ratio: 9 / 16; max-width: 100%; background: var(--acc); border-radius: 10px; overflow: hidden; }}
.frame video {{ width: 100%; height: 100%; display: block; object-fit: cover; background: #000; }}
.plaque {{ background: var(--marble); color: var(--carve); border-radius: 8px; padding: 10px 12px; display: grid; justify-items: center; gap: 1px; font-family: var(--f-plaque); font-weight: 600; text-align: center; box-shadow: inset 0 0 0 5px var(--marble), inset 0 0 0 7px #292421; text-shadow: 0 1px 0 rgba(255,255,255,.55); }}
.plaque .spqr {{ font-size: 11px; letter-spacing: .5em; padding-left: .5em; }}
.plaque .kind {{ font-size: 12px; letter-spacing: .16em; }}
.plaque .name {{ font-size: 21px; letter-spacing: .05em; line-height: 1.15; text-wrap: balance; }}
.plaque .munl {{ font-size: 10px; letter-spacing: .15em; }}
.street {{ margin: 0; font-family: var(--f-plaque); font-weight: 600; font-size: 22px; line-height: 1.15; letter-spacing: .02em; }}
.who {{ margin: -6px 0 0; }}
.note {{ margin: 0; font-size: 13.5px; color: var(--muted); border-left: 3px solid var(--acc); padding-left: 10px; }}
.cap summary {{ cursor: pointer; font-weight: 600; font-size: 14px; }}
.cap summary:focus-visible, .copy:focus-visible {{ outline: 2px solid var(--gold); outline-offset: 2px; border-radius: 4px; }}
.cap pre {{ white-space: pre-wrap; word-wrap: break-word; font-family: var(--f-body); font-size: 13.5px; line-height: 1.5; margin: 10px 0; color: var(--ink); }}
.copy {{ font: 600 13px var(--f-body); color: var(--ink); background: transparent; border: 1px solid var(--line); border-radius: 999px; padding: 7px 14px; cursor: pointer; }}
.copy:hover {{ border-color: var(--muted); }}
footer {{ color: var(--muted); font-size: 13px; max-width: 80ch; }}
@media (prefers-reduced-motion: reduce) {{ * {{ scroll-behavior: auto; }} }}
</style>
<div class="wrap">
  <section class="top">
    <span class="eyebrow">Ogni martedì · Chi era?</span>
    <h1>{html.escape(H1)}</h1>
    <p>{html.escape(INTRO)}</p>
  </section>
  <section class="checks" aria-label="Da controllare">
    <h2>Da controllare prima di pubblicare</h2>
    <ul>{CHECKS_HTML}
    </ul>
  </section>
  <section class="grid">{''.join(card(it) for it in items)}
  </section>
  <footer>{html.escape(FOOT)}</footer>
</div>
<script>
document.querySelectorAll(".copy").forEach(function (b) {{
  b.addEventListener("click", function () {{
    var pre = document.getElementById(b.dataset.target);
    var text = pre.textContent;
    function done(msg) {{ var t = b.textContent; b.textContent = msg; setTimeout(function () {{ b.textContent = t; }}, 1600); }}
    function select() {{ var r = document.createRange(); r.selectNodeContents(pre); var s = window.getSelection(); s.removeAllRanges(); s.addRange(r); done("Testo selezionato"); }}
    if (navigator.clipboard && navigator.clipboard.writeText) {{
      navigator.clipboard.writeText(text).then(function () {{ done("Copiata"); }}, select);
    }} else {{ select(); }}
  }});
}});
document.querySelectorAll("video").forEach(function (v) {{
  v.addEventListener("play", function () {{ document.querySelectorAll("video").forEach(function (o) {{ if (o !== v) o.pause(); }}); }});
}});
</script>
'''
open(f"{G}/index.html", "w").write(page)
print("ok", len(page))
