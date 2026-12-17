#!/usr/bin/env python3
"""Pagina unica di «Chi era?»: un tab per quartiere con tutte le puntate (gallery_all/index.html).

  python3 make_gallery_all.py

Video: copie leggere 720 × 1280 (scripts/web720.sh) caricate nel deposito dell'artefatto; i loro indirizzi stanno in
out/assets_720.json (slug -> url). Dati delle puntate: out/gallery.json (prime puntate, versione 2) e out/gallery2.json (seconde).
Le puntate senza video compaiono come «in arrivo».
"""
import html, json, os, sys

ROOT = "/home/claude/davicino"
G = f"{ROOT}/gallery_all"
ep1 = json.load(open(f"{ROOT}/out/gallery.json"))
ep2 = json.load(open(f"{ROOT}/out/gallery2.json"))
assets = json.load(open(f"{ROOT}/out/assets_720.json")) if os.path.exists(f"{ROOT}/out/assets_720.json") else {}
if "--local" in sys.argv:  # anteprima in locale: i video dalla cartella gallery_all/reels
    assets = {f[:-4]: f"reels/{f}" for f in os.listdir(f"{G}/reels") if f.endswith(".mp4")}
sys.path.insert(0, f"{ROOT}/scripts")
from build_materials import EP

ORDER = ["prati", "trieste", "montesacro", "pietralata", "centocelle", "torreangela", "cinecitta", "garbatella", "torrino", "ostia",
         "marconi", "monteverde", "aurelio", "primavalle", "cassia"]
PENDING2 = {"monteverde_2": ("Edward Jenner", "medico, 1749–1823"), "aurelio_2": ("Maria Malibran", "cantante lirica, 1808–1836"),
            "cassia_2": ("Gaio Flaminio", "console romano, morto nel 217 a.C.")}
NOTES = {
    "primavalle": "Ascoltate l'incisione del 1906 (dopo «è il 1906»): ho scelto l'attacco di «O sommo Carlo», che nell'opera canta il baritono da solo, ma non posso sentirla.",
    "monteverde": "La foto d'apertura è il Casino del Bel Respiro di Villa Pamphili: su Commons non ci sono foto libere di via di Donna Olimpia.",
    "garbatella": "Apertura e chiusura mostrano le case della Garbatella: su Commons non c'è una foto libera di piazza Benedetto Brin.",
    "pietralata": "In apertura c'è la chiesa di San Michele Arcangelo a Pietralata: di via Galla Placidia non ci sono foto libere.",
    "montesacro": "In apertura il Ponte Nomentano: di piazza Menenio Agrippa non ci sono foto libere.",
    "torrino": "In apertura una veduta del Torrino: del viale non ci sono foto libere.",
    "cassia": "In apertura la Tomba di Nerone, sulla Cassia.",
    "prati_2": "In apertura un luogo del quartiere, la chiesa del Sacro Cuore del Suffragio, non la via. Da sentire: Sitti Maani, Persepoli e «il cuneiforme».",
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
    "primavalle_2": "In apertura una strada di Primavalle, non la via.",
}
NOTES3 = {}   # note delle puntate nel formato 3: che cosa è nuovo o corretto (v3/notes3.json)
if os.path.exists(f"{ROOT}/v3/notes3.json"):
    NOTES3 = json.load(open(f"{ROOT}/v3/notes3.json"))
CHECKS = [
    "Le voci sono controllate con il riconoscimento vocale, non all'ascolto: vanno sentite in cuffia, insieme all'equilibrio tra voce, musica ed effetti (il volume è misurato a −14 LUFS).",
    "Dove su Commons non c'era una foto libera della via, l'apertura mostra un luogo del quartiere: è scritto sotto il reel.",
    "Primavalle 1: l'incisione del 1906 va sentita a orecchio. Aurelio 1: la voce dice «Gregorio Settimo», i sottotitoli scrivono «Gregorio VII».",
    "Terze e quarte puntate: tutte e 30 montate. Le ultime nove (Marconi 3 e 4, Monteverde 3 e 4, Aurelio 4, Primavalle 3 e 4, Cassia 3 e 4) hanno la voce del 13 novembre, dopo la ricarica del credito Gemini.",
]

by1 = {i["slug"]: i for i in ep1}
by2 = {i["slug"]: i for i in ep2}
import subprocess  # noqa: E402
import captions  # noqa: E402

PEOPLE = {i["slug"]: (i["person"], i["role"]) for i in ep1 + ep2}
PEOPLE.update(PENDING2)
P34 = f"{ROOT}/v34/people.json"            # terze e quarte puntate: persona e ruolo
if os.path.exists(P34):
    PEOPLE.update({k: tuple(v) for k, v in json.load(open(P34)).items()})
V3DONE = set(json.load(open(f"{ROOT}/out/v3_done.json"))) if os.path.exists(f"{ROOT}/out/v3_done.json") else set()
REVIEWED = {"prati", "prati_2", "montesacro_2", "pietralata", "pietralata_2", "centocelle_2", "torreangela", "torreangela_2", "cinecitta_2",
            "garbatella", "garbatella_2", "torrino", "torrino_2", "ostia_2", "marconi", "marconi_2", "primavalle_2"}


def dur_of(slug):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f"{ROOT}/out/{slug}.mp4"],
                         capture_output=True, text=True).stdout
    return float(out) if out.strip() else 0.0


def item(slug):
    who, role = PEOPLE.get(slug, ("", ""))
    if slug not in EP:      # puntata scelta ma non ancora montata (per esempio voce in attesa)
        base = EP[slug.rsplit("_", 1)[0]]
        return {"slug": slug, "account": base["account"], "kind": "", "street": "", "person": who, "role": role, "pending": True}
    e = EP[slug]
    if slug in V3DONE:
        return {"slug": slug, "account": e["account"], "kind": e["street"]["kind"], "street": e["street"]["name"], "person": who, "role": role,
                "dur": dur_of(slug), "caption": captions.caption(slug)}
    base = by1.get(slug) or by2.get(slug)
    if base:
        return base
    return {"slug": slug, "account": e["account"] if slug in EP else "", "kind": e["street"]["kind"] if slug in EP else "",
            "street": e["street"]["name"] if slug in EP else "", "person": who, "role": role, "pending": True}


NEW13 = {"marconi_3", "marconi_4", "monteverde_3", "monteverde_4", "aurelio_4", "primavalle_3", "primavalle_4", "cassia_3", "cassia_4"}


def episodes(q):
    out = []
    for p in (1, 2, 3, 4):
        slug = q if p == 1 else f"{q}_{p}"
        if slug not in EP and slug not in PEOPLE:
            out.append((f"Puntata {p}", {"slug": slug, "account": EP[q]["account"], "kind": "", "street": "", "person": "", "role": "", "pending": True}, ""))
            continue
        it = item(slug)
        if slug in V3DONE:
            tag = "corretta il 12 novembre" if slug in REVIEWED else ("formato nuovo" if p <= 2 else ("nuova, 13 novembre" if slug in NEW13 else "nuova, 12 novembre"))
        else:
            tag = "versione 2" if p == 1 else ""
        out.append((f"Puntata {p}", it, tag))
    return out


def fmt_dur(d):
    m, s = divmod(round(d), 60)
    return f"{m}:{s:02d}"


def card(label, it, tag):
    slug = it["slug"]
    head = f'''<div class="ep-head"><span class="ep">{html.escape(label)}</span>{f'<span class="tag">{html.escape(tag)}</span>' if tag else ''}'''
    if it.get("pending") or slug not in assets:
        return f'''
      <article class="reel pending">
        {head}<span class="dur">in arrivo</span></div>
        <div class="frame waiting"><p><strong>In arrivo</strong><br>{"In preparazione." if it.get("pending") else "Il video si sta caricando."}</p></div>
        <p class="street">{html.escape(it['kind'] + ' ' + it['street'])}</p>
        <p class="who">{f"<strong>{html.escape(it['person'])}</strong> · {html.escape(it['role'])}" if it['person'] else "Via e persona in scelta"}</p>
      </article>'''
    note = NOTES3.get(slug) if slug in V3DONE else NOTES.get(slug)
    return f'''
      <article class="reel" id="r-{slug}">
        {head}<span class="dur">{fmt_dur(it['dur'])}</span></div>
        <div class="frame"><video src="{html.escape(assets[slug])}" poster="poster/{slug}.jpg" controls playsinline preload="none"></video></div>
        <p class="street">{html.escape(it['kind'] + ' ' + it['street'])}</p>
        <p class="who"><strong>{html.escape(it['person'])}</strong> · {html.escape(it['role'])}</p>
        {f'<p class="note">{html.escape(note)}</p>' if note else ''}
        <details class="cap">
          <summary>Didascalia del post</summary>
          <pre id="cap-{slug}">{html.escape(it['caption'])}</pre>
          <button type="button" class="copy" data-target="cap-{slug}">Copia didascalia</button>
        </details>
      </article>'''


tabs, panels = [], []
n_ready = n_wait = 0
for i, q in enumerate(ORDER):
    e = EP[q]
    eps = episodes(q)
    ready = sum(1 for _, it, _ in eps if not it.get("pending") and it["slug"] in assets)
    n_ready += ready
    n_wait += len(eps) - ready
    tabs.append(f'''<button type="button" role="tab" class="tab" id="tab-{q}" aria-controls="p-{q}" aria-selected="false" data-q="{q}" style="--acc:{e['color']}">'''
                f'''<span class="dot"></span><span class="tname">{html.escape(e['account'])}</span><span class="tcount">{ready}</span></button>''')
    panels.append(f'''
    <section class="panel" role="tabpanel" id="p-{q}" aria-labelledby="tab-{q}" style="--acc:{e['color']}" hidden>
      <header class="panel-head">
        <span class="mun">Municipio {e['mun']}</span>
        <h2 class="acct">{html.escape(e['account'])} <span>da vicino</span></h2>
      </header>
      <div class="eps">{''.join(card(label, it, tag) for label, it, tag in eps)}
      </div>
    </section>''')

page = f'''<title>Chi era? · i reel</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Crimson+Text:wght@600&family=Inter:wght@400;500;600;700&display=swap">
<style>
/* Layout: testata breve, barra dei 15 quartieri (un tab per account, nel suo colore), poi le puntate del quartiere scelto affiancate */
:root {{
  --bg: #E7EAEE; --surface: #FBFBFC; --ink: #1D2530; --muted: #5B6170; --line: #CDD2D9; --gold: #C08A12; --tabbg: #F3F4F6;
  --f-display: "Bebas Neue", "Oswald", Impact, sans-serif;
  --f-plaque: "Crimson Text", Georgia, "Times New Roman", serif;
  --f-body: "Inter", system-ui, -apple-system, "Segoe UI", sans-serif;
}}
@media (prefers-color-scheme: dark) {{ :root:not([data-theme="light"]) {{
  --bg: #11151C; --surface: #1A2029; --ink: #ECE8E1; --muted: #A2A8B3; --line: #2C3440; --gold: #F2C14E; --tabbg: #161B23; color-scheme: dark; }} }}
:root[data-theme="dark"] {{ --bg: #11151C; --surface: #1A2029; --ink: #ECE8E1; --muted: #A2A8B3; --line: #2C3440; --gold: #F2C14E; --tabbg: #161B23; color-scheme: dark; }}
body {{ background: var(--bg); color: var(--ink); font-family: var(--f-body); font-size: 15px; line-height: 1.5; }}
.wrap {{ max-width: 1120px; margin: 0 auto; padding-block: 28px 56px; padding-left: max(16px, env(safe-area-inset-left, 0px)); padding-right: max(16px, env(safe-area-inset-right, 0px)); display: grid; gap: 22px; min-width: 0; }}
.top {{ display: grid; gap: 10px; max-width: 70ch; }}
.eyebrow {{ font-size: 12px; font-weight: 600; letter-spacing: .14em; text-transform: uppercase; color: var(--muted); display: flex; align-items: center; gap: 8px; }}
.eyebrow::before {{ content: ""; width: 12px; height: 12px; border-radius: 3px; background: #F2C14E; }}
h1 {{ font-family: var(--f-display); font-weight: 400; font-size: clamp(48px, 8vw, 80px); line-height: .92; margin: 0; letter-spacing: .01em; }}
.top p {{ margin: 0; color: var(--muted); }}
.top .count {{ font-variant-numeric: tabular-nums; color: var(--ink); font-weight: 600; }}
.checks {{ background: var(--surface); border: 1px solid var(--line); border-radius: 12px; padding: 12px 16px; max-width: 86ch; }}
.checks summary {{ cursor: pointer; font-size: 13px; font-weight: 700; letter-spacing: .08em; text-transform: uppercase; }}
.checks ul {{ margin: 10px 0 2px; padding-left: 18px; display: grid; gap: 4px; }}
.tabs-scroll {{ overflow-x: auto; scrollbar-width: thin; margin-inline: -4px; padding: 4px; }}
.tabs {{ display: flex; gap: 6px; width: max-content; }}
@media (min-width: 760px) {{ .tabs-scroll {{ overflow: visible; }} .tabs {{ flex-wrap: wrap; width: auto; }} }}
.tab {{ display: flex; align-items: center; gap: 8px; font: 600 14px var(--f-body); color: var(--ink); background: var(--tabbg); border: 1px solid var(--line);
  border-radius: 999px; padding: 7px 12px 7px 10px; cursor: pointer; white-space: nowrap; }}
.tab .dot {{ width: 10px; height: 10px; border-radius: 3px; background: var(--acc); flex: none; }}
.tab .tcount {{ font-variant-numeric: tabular-nums; font-size: 12px; color: var(--muted); background: var(--surface); border-radius: 999px; padding: 0 7px; border: 1px solid var(--line); }}
.tab:hover {{ border-color: var(--muted); }}
.tab[aria-selected="true"] {{ background: var(--acc); border-color: var(--acc); color: #FBF6EC; }}
.tab[aria-selected="true"] .tcount {{ background: rgba(255,255,255,.18); border-color: transparent; color: #FBF6EC; }}
.tab:focus-visible, .cap summary:focus-visible, .copy:focus-visible, .checks summary:focus-visible {{ outline: 2px solid var(--gold); outline-offset: 2px; }}
.panel {{ display: grid; gap: 16px; }}
.panel[hidden] {{ display: none; }}
.panel-head {{ display: grid; gap: 2px; border-left: 6px solid var(--acc); padding-left: 12px; }}
.mun {{ font-size: 11px; font-weight: 600; letter-spacing: .14em; text-transform: uppercase; color: var(--muted); }}
.acct {{ font-family: var(--f-display); font-weight: 400; font-size: clamp(36px, 6vw, 52px); line-height: 1; margin: 0; }}
.acct span {{ font-family: var(--f-plaque); font-style: italic; font-size: .5em; letter-spacing: .02em; color: var(--muted); }}
.eps {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(min(100%, 320px), 1fr)); gap: 20px; }}
.reel {{ background: var(--surface); border: 1px solid var(--line); border-radius: 14px; padding: 14px; display: grid; gap: 10px; align-content: start; min-width: 0; }}
.ep-head {{ display: flex; align-items: baseline; gap: 8px; }}
.ep {{ font-family: var(--f-display); font-size: 26px; line-height: 1; letter-spacing: .02em; }}
.tag {{ font-size: 11px; font-weight: 600; letter-spacing: .1em; text-transform: uppercase; color: var(--muted); border: 1px solid var(--line); border-radius: 999px; padding: 1px 8px; }}
.dur {{ margin-left: auto; font-variant-numeric: tabular-nums; font-size: 13px; color: var(--muted); }}
.frame {{ aspect-ratio: 9 / 16; max-width: 100%; background: var(--acc); border-radius: 10px; overflow: hidden; }}
.frame video {{ width: 100%; height: 100%; display: block; object-fit: cover; background: #000; }}
.frame.waiting {{ display: grid; place-items: center; text-align: center; color: #FBF6EC; padding: 24px; background: linear-gradient(160deg, var(--acc), #0A0E16); }}
.frame.waiting p {{ margin: 0; max-width: 24ch; }}
.frame.waiting strong {{ font-family: var(--f-display); font-weight: 400; font-size: 40px; letter-spacing: .03em; }}
.street {{ margin: 0; font-family: var(--f-plaque); font-weight: 600; font-size: 22px; line-height: 1.15; letter-spacing: .02em; }}
.who {{ margin: -4px 0 0; }}
.note {{ margin: 0; font-size: 13.5px; color: var(--muted); border-left: 3px solid var(--acc); padding-left: 10px; }}
.cap summary {{ cursor: pointer; font-weight: 600; font-size: 14px; }}
.cap pre {{ white-space: pre-wrap; word-wrap: break-word; font-family: var(--f-body); font-size: 13.5px; line-height: 1.5; margin: 10px 0; color: var(--ink); }}
.copy {{ font: 600 13px var(--f-body); color: var(--ink); background: transparent; border: 1px solid var(--line); border-radius: 999px; padding: 7px 14px; cursor: pointer; }}
.copy:hover {{ border-color: var(--muted); }}
footer {{ color: var(--muted); font-size: 13px; max-width: 86ch; }}
@media (prefers-reduced-motion: reduce) {{ * {{ scroll-behavior: auto; }} }}
</style>
<div class="wrap">
  <section class="top">
    <span class="eyebrow">Ogni martedì · Chi era?</span>
    <h1>Chi era?</h1>
    <p>Tutti i reel della rubrica, quartiere per quartiere, fino a quattro puntate. Le etichette dicono quali sono nuove o corrette con le linee guida del 12 novembre.</p>
    <p class="count">{n_ready} reel pronti{f", {n_wait} in arrivo" if n_wait else ""}.</p>
  </section>
  <details class="checks">
    <summary>Da controllare prima di pubblicare</summary>
    <ul>{''.join(f'<li>{html.escape(c)}</li>' for c in CHECKS)}</ul>
  </details>
  <div class="tabs-scroll"><nav class="tabs" role="tablist" aria-label="Quartieri">{''.join(tabs)}</nav></div>
  {''.join(panels)}
  <footer>Video in versione leggera 720 × 1280: i file per Instagram sono quelli inviati in chat. Fatti da Wikipedia in italiano e Wikidata; immagini da Wikimedia Commons
  e dal magazzino comune, con licenze libere. Voce Gemini (Umbriel), musica ed effetti sonori ElevenLabs.</footer>
</div>
<script>
(function () {{
  var order = {json.dumps(ORDER)};
  function show(q, focus) {{
    if (order.indexOf(q) < 0) q = order[0];
    document.querySelectorAll("video").forEach(function (v) {{ v.pause(); }});
    order.forEach(function (k) {{
      var on = k === q;
      document.getElementById("p-" + k).hidden = !on;
      var t = document.getElementById("tab-" + k);
      t.setAttribute("aria-selected", on ? "true" : "false");
      t.tabIndex = on ? 0 : -1;
      if (on && focus) t.focus();
      if (on) t.scrollIntoView({{ block: "nearest", inline: "nearest" }});
    }});
  }}
  document.querySelectorAll(".tab").forEach(function (t) {{
    t.addEventListener("click", function () {{ if (location.hash !== "#" + t.dataset.q) location.hash = t.dataset.q; else show(t.dataset.q); }});
    t.addEventListener("keydown", function (ev) {{
      var i = order.indexOf(t.dataset.q);
      if (ev.key === "ArrowRight" || ev.key === "ArrowLeft") {{
        ev.preventDefault();
        var n = order[(i + (ev.key === "ArrowRight" ? 1 : order.length - 1)) % order.length];
        location.hash = n; show(n, true);
      }}
    }});
  }});
  window.addEventListener("hashchange", function () {{ show(location.hash.slice(1)); }});
  show(location.hash.slice(1));
  document.querySelectorAll(".copy").forEach(function (b) {{
    b.addEventListener("click", function () {{
      var pre = document.getElementById(b.dataset.target), text = pre.textContent;
      function done(msg) {{ var t = b.textContent; b.textContent = msg; setTimeout(function () {{ b.textContent = t; }}, 1600); }}
      function select() {{ var r = document.createRange(); r.selectNodeContents(pre); var s = window.getSelection(); s.removeAllRanges(); s.addRange(r); done("Testo selezionato"); }}
      if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(text).then(function () {{ done("Copiata"); }}, select);
      else select();
    }});
  }});
  document.querySelectorAll("video").forEach(function (v) {{
    v.addEventListener("play", function () {{ document.querySelectorAll("video").forEach(function (o) {{ if (o !== v) o.pause(); }}); }});
  }});
}})();
</script>
'''
os.makedirs(G, exist_ok=True)
open(f"{G}/index.html", "w").write(page)
print("ok", len(page), "pronti", n_ready, "in arrivo", n_wait)
