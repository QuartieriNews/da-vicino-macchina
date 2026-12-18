"""Raccoglie dalle biografie di it.wikipedia i candidati per «I VIP del quartiere».

Uso:  python3 -I harvest.py [area ...]      (senza argomenti: tutte le 15 aree)

Per ogni area:
  1. cerca le frasi dei toponimi tra le voci col template {{Bio}};
  2. scarica il wikitesto (con l'id di revisione, per citare la versione esatta);
  3. tiene le frasi che citano il toponimo e classifica il legame (nato, cresciuto, vissuto…);
  4. aggiunge le visite degli ultimi 60 giorni come misura di notorietà.
Scrive data/areas/<area>.json e data/areas/<area>.txt (versione compatta da leggere).

L'IP in uscita è condiviso e Wikimedia lo limita: le richieste vanno piano, con attesa sui 429,
e ogni risposta resta in cache, quindi rilanciare lo script non rifà le richieste già fatte.
"""
import gzip, hashlib, json, os, re, sys, time, urllib.error, urllib.parse, urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from areas import AREAS, ROMA

ROOT = "/home/claude/vip"
CACHE = f"{ROOT}/data/cache"
OUT = f"{ROOT}/data/areas"
API = "https://it.wikipedia.org/w/api.php"
sys.path.insert(0, "/home/claude/vip")
import wm  # noqa: E402  client Wikimedia del progetto

UA = wm.UA
PACE = 1.2
os.makedirs(CACHE, exist_ok=True)
os.makedirs(OUT, exist_ok=True)


def log(*a):
    print(time.strftime("%H:%M:%S"), *a, flush=True)


def api(params):
    params = dict(params, format="json", formatversion="2")
    key = hashlib.sha1(json.dumps(params, sort_keys=True).encode()).hexdigest()
    f = f"{CACHE}/{key}.json"
    if os.path.exists(f):
        return json.load(open(f))
    body = urllib.parse.urlencode(params).encode()
    import random
    for attempt in range(80):
        try:
            data = wm.request(API, data=body, raw=True, timeout=90)
            js = json.loads(data)
            if "error" in js:
                code = js["error"].get("code")
                if code in ("ratelimited", "maxlag", "internal_api_error_DBQueryTimeoutError"):
                    time.sleep(5 + attempt * 3)
                    continue
                log("API error", code, js["error"].get("info", "")[:200])
                return js
            json.dump(js, open(f, "w"))
            time.sleep(PACE)
            return js
        except urllib.error.HTTPError as e:
            if e.code in (429, 502, 503, 504):
                ra = float(e.headers.get("retry-after") or 5)
                time.sleep(min(90, max(ra, 6 + 4 * attempt)) + random.uniform(0, 4))
                continue
            raise
        except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
            time.sleep(5 + attempt * 3)
            continue
    log("RINUNCIO dopo 80 tentativi:", json.dumps(params)[:200])
    return {}


# ------------------------------------------------------------------ ricerca --
def search(phrase):
    q = phrase if phrase.startswith("insource:") else phrase
    q = f'{q} hastemplate:"Bio"'
    out, off = [], 0
    while True:
        js = api({"action": "query", "list": "search", "srsearch": q, "srlimit": 500, "sroffset": off,
                  "srprop": "", "srnamespace": 0})
        res = js.get("query", {}).get("search", [])
        out += [(r["pageid"], r["title"]) for r in res]
        nxt = js.get("continue", {}).get("sroffset")
        if not nxt or nxt >= 2000:
            break
        off = nxt
    return out


def fetch_pages(pageids):
    pages = {}
    ids = sorted(set(pageids))
    for i in range(0, len(ids), 50):
        batch = ids[i:i + 50]
        js = api({"action": "query", "prop": "revisions", "rvprop": "ids|content", "rvslots": "main",
                  "pageids": "|".join(map(str, batch))})
        for p in js.get("query", {}).get("pages", []):
            if "revisions" not in p:
                continue
            rv = p["revisions"][0]
            pages[p["pageid"]] = dict(title=p["title"], revid=rv["revid"], text=rv["slots"]["main"].get("content", ""))
        if (i // 50) % 10 == 0:
            log(f"  testi {min(i + 50, len(ids))}/{len(ids)}")
    return pages


def pageviews_rest(titles):
    import datetime
    out = {}
    end = datetime.date.today().replace(day=1) - datetime.timedelta(days=1)
    start = (end.replace(day=1) - datetime.timedelta(days=1)).replace(day=1)
    for t in titles:
        key = hashlib.sha1(("pv" + t + str(end)).encode()).hexdigest()
        f = f"{CACHE}/pv_{key}.json"
        if os.path.exists(f):
            out[t] = json.load(open(f)); continue
        url = ("https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article/it.wikipedia/all-access/user/"
               + urllib.parse.quote(t.replace(" ", "_"), safe="") + f"/monthly/{start:%Y%m%d}00/{end:%Y%m%d}00")
        v = 0
        try:
            js = wm.request(url, raw=False)
            v = sum(i.get("views", 0) for i in js.get("items", []))
        except urllib.error.HTTPError:
            v = 0
        json.dump(v, open(f, "w"))
        out[t] = v
    return out


def pageviews(pageids):
    pv = {}
    ids = sorted(set(pageids))
    for i in range(0, len(ids), 50):
        batch = ids[i:i + 50]
        params = {"action": "query", "prop": "pageviews", "pvipdays": 60, "pageids": "|".join(map(str, batch))}
        while True:
            js = api(params)
            for p in js.get("query", {}).get("pages", []):
                v = p.get("pageviews")
                if isinstance(v, dict):
                    pv[p["pageid"]] = pv.get(p["pageid"], 0) + sum(x or 0 for x in v.values())
            c = js.get("continue")
            if not c or "pvipcontinue" not in c:
                break
            params = dict(params, **{k: v for k, v in c.items()})
    return pv


# ------------------------------------------------------------- wikitesto --
def bio_params(wt):
    m = re.search(r"\{\{\s*[Bb]io\s*\|", wt)
    if not m:
        return {}
    # trova la fine del template contando le graffe
    i, depth = m.start(), 0
    while i < len(wt):
        if wt.startswith("{{", i):
            depth += 1; i += 2; continue
        if wt.startswith("}}", i):
            depth -= 1; i += 2
            if depth == 0:
                break
            continue
        i += 1
    body = wt[m.end():i - 2]
    # spezza sui | di primo livello
    parts, cur, d = [], "", 0
    for ch_i, ch in enumerate(body):
        if body.startswith("{{", ch_i) or body.startswith("[[", ch_i):
            d += 1
        if body.startswith("}}", ch_i) or body.startswith("]]", ch_i):
            d -= 1
        if ch == "|" and d <= 0:
            parts.append(cur); cur = ""
        else:
            cur += ch
    parts.append(cur)
    out = {}
    for p in parts:
        if "=" in p:
            k, v = p.split("=", 1)
            out[k.strip()] = plain(v.strip())
    return out


def strip_templates(s):
    for _ in range(8):
        n = re.sub(r"\{\{[^{}]*\}\}", "", s)
        if n == s:
            break
        s = n
    return s


def plain(s):
    s = re.sub(r"<!--.*?-->", "", s, flags=re.S)
    s = re.sub(r"<ref[^>]*/>", "", s)
    s = re.sub(r"<ref[^>]*>.*?</ref>", "", s, flags=re.S)
    s = strip_templates(s)
    s = re.sub(r"\{\|.*?\|\}", "", s, flags=re.S)
    s = re.sub(r"\[\[(?:File|Immagine|Image|Categoria|Category):[^\[\]]*(?:\[\[[^\]]*\]\][^\[\]]*)*\]\]", "", s, flags=re.I)
    s = re.sub(r"\[\[[^\]|]*\|([^\]]*)\]\]", r"\1", s)
    s = re.sub(r"\[\[([^\]]*)\]\]", r"\1", s)
    s = re.sub(r"\[https?://[^\s\]]+\s*([^\]]*)\]", r"\1", s)
    s = re.sub(r"'{2,}", "", s)
    s = re.sub(r"<[^>]+>", "", s)
    s = re.sub(r"^=+\s*(.*?)\s*=+\s*$", r"\n\1.\n", s, flags=re.M)
    s = re.sub(r"^[*#:;]+\s*", "", s, flags=re.M)
    s = re.sub(r"[ \t]+", " ", s)
    return s.strip()


SPLIT = re.compile(r"(?<=[.!?…])\s+(?=[A-ZÀ-ÝÈÉ«\"(“])|\n+")


def sentences(txt):
    return [x.strip() for x in SPLIT.split(txt) if x and len(x.strip()) > 3]


LINK = [   # sensibili alle maiuscole: «Natale» (nome) non deve contare come «natale»
    ("nato", r"\b[Nn]at[oaie]\b|\b[Nn]acque|\b[Nn]ascit|\bnatal[ei]\b"),
    ("cresciuto", r"[Cc]resciut|\b[Cc]rebbe|[Ii]nfanzia|[Gg]iovinezza|[Aa]dolescenza|[Dd]a ragazz|[Dd]a bambin|[Gg]iovanissim|\b[Ff]igli[oa] di"),
    ("vissuto", r"\b[Vv]iss|\b[Vv]ive\b|\b[Vv]iveva|\b[Aa]bit|[Rr]isied|[Rr]esiden|[Tt]rasfer|[Dd]omicili|\bcasa\b|[Aa]ppartament|[Vv]illino|[Pp]alazzina"),
    ("esordi", r"[Ss]tud|[Ll]iceo|[Ss]cuol|[Gg]innasio|[Ff]requent|[Oo]ratorio|[Pp]arrocchi|[Gg]iovanili|[Ss]quadra|[Ee]sord|[Dd]ebutt|[Pp]rim[oie] pass|[Bb]ottega|[Nn]egozio|[Cc]ircolo|[Ss]ezione|[Pp]olisportiva"),
    ("lavorato", r"[Ll]avor|\bsede\b|[Uu]fficio|[Ii]nsegn|[Pp]rimario|[Dd]irettor|[Ff]ond[òa]|[Aa]prì|[Gg]estiv"),
    ("morto", r"\b[Mm]or[tìi]\b|\b[Mm]orì|[Dd]eced|[Ss]compars|[Ss]pent[oa]|[Ss]i spense|[Uu]ccis|[Aa]ssassin"),
    ("sepolto", r"[Ss]epolt|[Tt]umulat|[Cc]imitero|[Rr]iposa"),
]
CRONACA = r"arrest|condann|omicid|rapin|assassin|strage|terroris|sequestr|\bbanda\b|\bclan\b|spaccio|mafi"
CRON_ATT = r"criminal|mafios|brigatist|terrorist|assassin|serial killer|rapinator|boss|camorrist|bandit|truffator"
ORDER = ["nato", "cresciuto", "vissuto", "esordi", "lavorato", "citato", "morto", "sepolto"]


def classify(s):
    kinds = [k for k, rx in LINK if re.search(rx, s)]
    return kinds or ["citato"]


def year(v):
    m = re.search(r"\d{3,4}", v or "")
    return int(m.group()) if m else None


def harvest(name):
    A = AREAS[name]
    log(f"== {name}")
    found = {}
    plain_ph = [p for p in A["search"] if not p.startswith("insource:")]
    groups, cur = [], []
    for ph in plain_ph:
        if cur and len(" OR ".join(cur + [ph])) > 230:
            groups.append(cur); cur = []
        cur.append(ph)
    if cur:
        groups.append(cur)
    groups = [" OR ".join(g) for g in groups] + [p for p in A["search"] if p.startswith("insource:")]
    for ph in groups:
        res = search(ph)
        log(f"  {ph[:90]}: {len(res)}")
        for pid, t in res:
            found.setdefault(pid, t)
    log(f"  candidati dalla ricerca: {len(found)}")
    pages = fetch_pages(list(found))
    rx, ctx, bad = re.compile(A["rx"]), re.compile(A.get("ctx", r"$^")), re.compile(A.get("bad", r"$^"))
    near = re.compile(A.get("near", r"$^"))
    roma = re.compile(ROMA)
    cands = []
    for pid, p in pages.items():
        bp = bio_params(p["text"])
        if not bp:
            continue
        yb, yd = year(bp.get("AnnoNascita")), year(bp.get("AnnoMorte"))
        ep = year(bp.get("Epoca"))
        if (yb and yb < 1840) or (not yb and ep and ep < 1800):
            continue
        txt = plain(p["text"])
        ss = sentences(txt)
        # nascita nel template (es. LuogoNascita = Ostia)
        luogo = " ".join(bp.get(k, "") for k in ("LuogoNascita", "LuogoNascitaLink", "LuogoNascitaAlt"))
        hits = []
        if rx.search(f"({luogo},") and not bad.search(luogo):
            hits.append(("nato", f"Nato a {bp.get('LuogoNascita')} (dal template Bio)", "nascita", False))
        for i, s in enumerate(ss):
            m = rx.search(s)
            is_near = False
            if not m:
                c = ctx.search(s)
                if c:
                    window = " ".join(ss[max(0, i - 1):i + 2])
                    if roma.search(window):
                        m = c
                if not m:
                    nm = near.search(s)
                    if nm:
                        m, is_near = nm, True
            if not m or bad.search(s):
                continue
            kinds = classify(s)
            if re.search(CRONACA, s, re.I):
                kinds = kinds + ["cronaca"]
            hits.append((kinds[0], s[:420], m.group(0), is_near))
        if not hits:
            continue
        best = min(hits, key=lambda h: ORDER.index(h[0]) if h[0] in ORDER else 9)
        kinds_all = sorted({k for h in hits for k in classify(h[1])} | ({"cronaca"} if any(re.search(CRONACA, h[1], re.I) for h in hits) else set()),
                           key=lambda k: ORDER.index(k) if k in ORDER else 99)
        att = ", ".join(x for x in (bp.get("Attività"), bp.get("Attività2"), bp.get("Attività3")) if x)
        if re.search(CRON_ATT, att + " " + bp.get("PostNazionalità", ""), re.I) and "cronaca" not in kinds_all:
            kinds_all.append("cronaca")
        cands.append(dict(
            pageid=pid, title=p["title"], revid=p["revid"],
            url=f"https://it.wikipedia.org/w/index.php?title={urllib.parse.quote(p['title'].replace(' ', '_'))}&oldid={p['revid']}",
            nome=(bp.get("Nome", "") + " " + bp.get("Cognome", "")).strip() or p["title"],
            nascita=yb, morte=yd, luogo_nascita=bp.get("LuogoNascita", ""),
            attivita=", ".join(x for x in (bp.get("Attività"), bp.get("Attività2"), bp.get("Attività3")) if x),
            post=bp.get("PostNazionalità", "")[:300],
            legame=best[0], legami=kinds_all, zona=sorted({h[2] for h in hits}),
            solo_zona_vicina=all(h[3] for h in hits),
            frasi=[h[1] for h in sorted(hits, key=lambda h: ORDER.index(h[0]) if h[0] in ORDER else 9)[:3]],
        ))
    if os.environ.get("PV_REST"):
        pvt = pageviews_rest([c["title"] for c in cands if c["legame"] not in ("citato", "morto", "sepolto")])
        for c in cands:
            c["visite60"] = pvt.get(c["title"], 0)
    else:
        pv = pageviews([c["pageid"] for c in cands])
        for c in cands:
            c["visite60"] = pv.get(c["pageid"], 0)
    cands.sort(key=lambda c: (ORDER.index(c["legame"]) if c["legame"] in ORDER else 9, -c["visite60"]))
    slug = re.sub(r"[^a-z]+", "-", name.lower().replace("à", "a")).strip("-")
    json.dump(dict(area=name, municipio=A["mun"], candidati=cands), open(f"{OUT}/{slug}.json", "w"), ensure_ascii=False, indent=1)
    with open(f"{OUT}/{slug}.txt", "w") as f:
        f.write(f"# {name} (Municipio {A['mun']}) — {len(cands)} candidati, ordinati per tipo di legame e poi per visite in 60 giorni\n")
        for c in cands:
            anni = f"{c['nascita'] or '?'}–{c['morte'] or ''}"
            flag = " [ZONA VICINA]" if c["solo_zona_vicina"] else ""
            f.write(f"\n[{c['visite60']}] {c['title']} ({anni}; n. {c['luogo_nascita']}) — {c['attivita']} {c['post'][:80]}\n"
                    f"   legami: {','.join(c['legami'])}{flag} | zona: {'; '.join(c['zona'])} | {c['url']}\n")
            for s in c["frasi"][:2]:
                f.write(f"   » {s[:300]}\n")
    log(f"  scritti {len(cands)} candidati -> {slug}.json")
    return cands


if __name__ == "__main__":
    names = sys.argv[1:] or list(AREAS)
    for n in names:
        harvest(n)
    log("FINE")
