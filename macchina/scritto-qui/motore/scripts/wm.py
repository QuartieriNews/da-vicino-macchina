"""Polite Wikimedia Commons client: identified User-Agent, 1 request/second, honours Retry-After."""
import http.cookiejar, json, os, sys, time, urllib.parse, urllib.request
UA = open("/home/claude/scritto-qui/scripts/wikimedia_ua.txt").read().strip()
_last = [0.0]
ENV = os.path.expanduser("~/.wikimedia.env")
API = "https://commons.wikimedia.org/w/api.php"
_op = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))
_logged = [None]
class Blocked(RuntimeError):
    """Wikimedia asked to wait longer than we can sit on: stop and come back after `wait` seconds."""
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
                    raise Blocked(w)          # never retry before the time the site indicated
                print("429, aspetto", w, file=sys.stderr); time.sleep(w + 1); continue
            raise
    raise RuntimeError("troppi 429")


def _cred():
    c = {k: os.environ.get(k) for k in ("WIKIMEDIA_USER", "WIKIMEDIA_BOT_PASSWORD")}
    if not all(c.values()) and os.path.exists(ENV):
        c.update(l.strip().split("=", 1) for l in open(ENV) if "=" in l)
    return c.get("WIKIMEDIA_USER"), c.get("WIKIMEDIA_BOT_PASSWORD")


def login():
    """Bot-password login on Commons; without credentials falls back to the signature only."""
    if _logged[0] is not None:
        return _logged[0]
    u, pw = _cred()
    if not (u and pw):
        _logged[0] = False; return False
    tok = get(API + "?action=query&meta=tokens&type=login&format=json")["query"]["tokens"]["logintoken"]
    r = get(API, data=urllib.parse.urlencode({"action": "login", "lgname": u, "lgpassword": pw, "lgtoken": tok, "format": "json"}).encode())
    _logged[0] = r.get("login", {}).get("result") == "Success"
    if not _logged[0]:
        print("login Wikimedia non riuscito:", r.get("login", {}).get("result"), r.get("login", {}).get("reason", ""), file=sys.stderr)
    return _logged[0]


def search(q, n=40):
    login()
    u = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode({
        "action": "query", "generator": "search", "gsrnamespace": 6, "gsrlimit": n, "gsrsearch": q,
        "prop": "imageinfo", "iiprop": "url|extmetadata|size|mime", "iiurlwidth": 1920, "format": "json", "maxlag": 5})
    d = get(u)
    out = []
    for p in (d.get("query", {}).get("pages", {}) or {}).values():
        ii = p["imageinfo"][0]; m = ii.get("extmetadata", {})
        if ii.get("mime") != "image/jpeg": continue
        out.append({"title": p["title"], "w": ii["width"], "h": ii["height"], "thumb": ii.get("thumburl"),
                    "page": ii.get("descriptionurl"), "license": m.get("LicenseShortName", {}).get("value"),
                    "artist": __import__("re").sub("<[^>]+>", "", m.get("Artist", {}).get("value", "")).strip()[:60],
                    "desc": __import__("re").sub("<[^>]+>", "", m.get("ImageDescription", {}).get("value", "")).strip()[:90]})
    return out
if __name__ == "__main__":
    for q in sys.argv[1:]:
        r = search(q)
        print("##", q, len(r))
        for x in r: print(" ", x["title"][5:75], "|", x["w"], "x", x["h"], "|", x["license"], "|", x["desc"][:60])
