"""Client Wikimedia Commons (da claude/wikimedia-accesso.md): firma con contatto, 1 richiesta al secondo, rispetta Retry-After, login con password per bot."""
import http.cookiejar, json, os, re, sys, time, urllib.parse, urllib.request, urllib.error

# Firma (User-Agent) di Wikimedia: è nelle istruzioni del progetto «QN - Other». Non sta nel repository (è pubblico):
# si legge da DAVICINO_UA o dal file locale ~/.config/davicino/user-agent.
_UA_FILE = os.path.expanduser("~/.config/davicino/user-agent")
UA = os.environ.get("DAVICINO_UA") or (open(_UA_FILE).read().strip() if os.path.exists(_UA_FILE) else "")
if not UA:
    raise SystemExit("Manca la firma Wikimedia: scrivila in ~/.config/davicino/user-agent (vedi le istruzioni del progetto)")
ENV = os.path.expanduser("~/.wikimedia.env")  # file locale con le due variabili, mai nel repository
API = "https://commons.wikimedia.org/w/api.php"
_last = [0.0]
_op = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))
_logged = [None]


class Blocked(RuntimeError):
    def __init__(self, wait):
        super().__init__(f"Wikimedia chiede di aspettare {wait} s"); self.wait = wait


def get(url, raw=False, data=None):
    for attempt in range(4):
        time.sleep(max(0, 1.05 - (time.time() - _last[0])))
        _last[0] = time.time()
        try:
            with _op.open(urllib.request.Request(url, data=data, headers={"User-Agent": UA}), timeout=60) as r:
                b = r.read()
                return b if raw else json.loads(b)
        except urllib.error.HTTPError as e:
            if e.code in (429, 503):
                ra = e.headers.get("Retry-After", "")
                w = int(ra) if ra.isdigit() else 20 * (attempt + 1)
                if w > 90:
                    raise Blocked(w)
                print("429, aspetto", w, file=sys.stderr); time.sleep(w + 1); continue
            raise
    raise RuntimeError("Wikimedia: troppi 429, riprovare più tardi")


def _cred():
    c = {k: os.environ.get(k) for k in ("WIKIMEDIA_USER", "WIKIMEDIA_BOT_PASSWORD")}
    if not all(c.values()) and os.path.exists(ENV):
        c.update(l.strip().split("=", 1) for l in open(ENV) if "=" in l)
    return c.get("WIKIMEDIA_USER"), c.get("WIKIMEDIA_BOT_PASSWORD")


def login():
    if _logged[0] is not None:
        return _logged[0]
    u, pw = _cred()
    if not (u and pw):
        _logged[0] = False; return False
    tok = get(API + "?action=query&meta=tokens&type=login&format=json")["query"]["tokens"]["logintoken"]
    r = get(API, data=urllib.parse.urlencode(
        {"action": "login", "lgname": u, "lgpassword": pw, "lgtoken": tok, "format": "json"}).encode())
    _logged[0] = r.get("login", {}).get("result") == "Success"
    if not _logged[0]:
        print("login Wikimedia non riuscito:", r.get("login", {}).get("result"), file=sys.stderr)
    return _logged[0]


# Misure standard delle miniature di Wikimedia. Chiedere una miniatura larga quanto o più del file restituisce
# l'originale («thumbnail_unscaled») e upload.wikimedia.org può bloccare per 600 s: lo ha fatto il 18/12 nel giro
# di prova dei quiz (macchina/officina/DIARIO.md). Si chiede sempre la misura standard più grande sotto la larghezza del file.
STANDARD = (3840, 2560, 1920, 1280, 960, 500, 330, 250, 120)


def misura_sicura(larghezza_file, voluta=1920):
    """La misura standard più grande, non oltre «voluta» e strettamente sotto la larghezza del file."""
    return next((s_ for s_ in STANDARD if s_ <= voluta and s_ < larghezza_file), 120)


def miniatura(url_originale, larghezza_file, voluta=1920):
    """URL della miniatura standard di un file di Commons, costruito dall'URL dell'originale."""
    w = misura_sicura(larghezza_file, voluta)
    url_originale = (url_originale or "").split("?", 1)[0]   # dal 19/12 l'API aggiunge ?utm_source=… all'URL
    m = re.match(r"(https://upload\.wikimedia\.org/wikipedia/[^/]+)/(\w/\w\w)/([^/]+)$", url_originale or "")
    if not m:
        return None
    base, cart, nome = m.groups()
    return f"{base}/thumb/{cart}/{nome}/{w}px-{nome}"


def search(q, n=40, width=1920):
    login()
    u = API + "?" + urllib.parse.urlencode({
        "action": "query", "generator": "search", "gsrnamespace": 6, "gsrlimit": n, "gsrsearch": q,
        "prop": "imageinfo", "iiprop": "url|extmetadata|size|mime", "iiurlwidth": width, "format": "json", "maxlag": 5})
    out = []
    for p in (get(u).get("query", {}).get("pages", {}) or {}).values():
        ii = p["imageinfo"][0]
        m = ii.get("extmetadata", {})
        if ii.get("mime") != "image/jpeg":
            continue
        clean = lambda k: re.sub("<[^>]+>", "", m.get(k, {}).get("value", "")).strip()
        thumb = ii.get("thumburl")
        if ii["width"] <= width or (thumb and thumb == ii.get("url")):   # sarebbe l'originale: misura standard sotto
            thumb = miniatura(ii.get("url"), ii["width"], width) or thumb
        out.append({"title": p["title"], "w": ii["width"], "h": ii["height"], "thumb": thumb,
                    "page": ii.get("descriptionurl"), "license": clean("LicenseShortName"),
                    "artist": clean("Artist")[:120], "desc": clean("ImageDescription")[:200]})
    return out
