"""Client Wikimedia: firma con contatto, 1 richiesta al secondo, rispetta Retry-After, accesso con la password per bot.

Il client di riferimento del documento di progetto «claude/wikimedia-accesso.md» (get e search sono quelli),
con tre aggiunte che seguono le stesse regole:
- un lucchetto su file, così anche due script lanciati insieme fanno una richiesta alla volta, al massimo una al secondo;
- api(), per le chiamate all'API MediaWiki di Commons, Wikipedia e Wikisource usate dagli script di Chi era?;
- l'accesso con la password per bot del progetto (bot del progetto, sola lettura). Le credenziali si leggono
  dalle variabili WIKIMEDIA_USER e WIKIMEDIA_BOT_PASSWORD, oppure da un file KEY=valore indicato da WIKIMEDIA_SECRETS_FILE:
  mai nel codice, nei documenti o nel repository. La sessione resta in un file di cookie accanto alle credenziali, così
  l'accesso si rifà solo quando scade (le chiamate all'API chiedono assert=user e, se la sessione non c'è più, si rientra).
  Senza credenziali, o se l'accesso non riesce, si continua con la sola firma.
"""
import fcntl, http.cookiejar, json, os, re, sys, time, urllib.parse, urllib.request

UA = __import__("os").environ.get("DAVICINO_UA") or open(__import__("os").path.expanduser("~/.config/davicino/user-agent")).read().strip()
_last = [0.0]
_LOCK = "/tmp/davicino-wikimedia.lock"   # condiviso tra i processi: ora dell'ultima richiesta ed eventuale Retry-After
SECRETS = os.environ.get("WIKIMEDIA_SECRETS_FILE", os.path.expanduser("~/.wikimedia.env"))   # chmod 600, mai nel repository
COOKIES = os.path.expanduser("~/.wikimedia-cookies.txt")                                           # sessione salvata, chmod 600
_jar = http.cookiejar.LWPCookieJar(COOKIES)
try:
    _jar.load(ignore_discard=True)
except (OSError, http.cookiejar.LoadError):
    pass
_open = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(_jar)).open
_session = {}   # sito -> True se si lavora con l'accesso, False con la sola firma
LONG = 90       # oltre un minuto e mezzo di attesa richiesta, il client si ferma (regola 3 di claude/wikimedia-accesso.md)


class Blocked(RuntimeError):
    """Wikimedia chiede un'attesa lunga: fermarsi e riprendere dopo `wait` secondi, mai prima."""
    def __init__(self, wait):
        super().__init__(f"Wikimedia chiede di aspettare {wait} s: riprendere dopo, non prima"); self.wait = wait


def _state(fd):
    raw = os.read(fd, 128).decode().strip()
    try:
        s = json.loads(raw) if raw.startswith("{") else {"last": float(raw or 0)}
    except ValueError:
        s = {}
    return float(s.get("last", 0)), float(s.get("until", 0))


def _save(fd, last, until):
    os.lseek(fd, 0, 0); os.ftruncate(fd, 0); os.write(fd, json.dumps({"last": last, "until": until}).encode())


def _turn():
    """Aspetta il proprio turno: al massimo una richiesta al secondo, anche tra processi diversi,
    e nessuna richiesta finché vale un Retry-After ricevuto da uno qualsiasi degli script."""
    fd = os.open(_LOCK, os.O_RDWR | os.O_CREAT, 0o644)
    fcntl.flock(fd, fcntl.LOCK_EX)
    try:
        last, until = _state(fd)
        last = max(_last[0], last)
        if until - time.time() > LONG:            # attesa lunga chiesta da Wikimedia: ci si ferma e si riprende dopo
            raise Blocked(int(until - time.time()) + 1)
        time.sleep(max(0, 1.05 - (time.time() - last), until - time.time()))
        _last[0] = time.time()
        _save(fd, _last[0], until)
    finally:
        fcntl.flock(fd, fcntl.LOCK_UN); os.close(fd)


def _block(seconds):
    """Annota il Retry-After nel lucchetto comune: vale per tutti gli script, non solo per questo."""
    fd = os.open(_LOCK, os.O_RDWR | os.O_CREAT, 0o644)
    fcntl.flock(fd, fcntl.LOCK_EX)
    try:
        last, until = _state(fd)
        _save(fd, last, max(until, time.time() + seconds))
    finally:
        fcntl.flock(fd, fcntl.LOCK_UN); os.close(fd)


def get(url, raw=False, data=None):
    body = urllib.parse.urlencode(data).encode() if data else None
    for attempt in range(5):
        _turn()
        try:
            with _open(urllib.request.Request(url, data=body, headers={"User-Agent": UA}), timeout=60) as r:
                b = r.read()
                return b if raw else json.loads(b)
        except urllib.error.HTTPError as e:
            if e.code in (429, 503):
                w = e.headers.get("Retry-After", "")
                wait = int(w) if w.isdigit() else 20 * 2 ** attempt     # senza indicazione: 20 s, poi il doppio
                host = urllib.parse.urlsplit(url).hostname
                _block(wait)          # vale per tutti gli script: nessuno riprova prima della fine dell'attesa
                if wait > LONG:
                    print(f"  Wikimedia {e.code} ({host}): chiede {wait} s, mi fermo", file=sys.stderr, flush=True)
                    raise Blocked(wait)
                print(f"  Wikimedia {e.code} ({host}): aspetto {wait} s come richiesto", file=sys.stderr, flush=True)
                continue
            raise
    raise RuntimeError("Wikimedia: troppi 429, riprovare più tardi")


def _creds():
    user, pw = os.environ.get("WIKIMEDIA_USER", "").strip(), os.environ.get("WIKIMEDIA_BOT_PASSWORD", "").strip()
    if not (user and pw) and os.path.exists(SECRETS):
        kv = dict(l.strip().split("=", 1) for l in open(SECRETS) if "=" in l)
        user, pw = kv.get("WIKIMEDIA_USER", "").strip(), kv.get("WIKIMEDIA_BOT_PASSWORD", "").strip()
    return (user, pw) if user and pw else (None, None)


def _save_jar():
    fd = os.open(_LOCK, os.O_RDWR | os.O_CREAT, 0o644)
    fcntl.flock(fd, fcntl.LOCK_EX)
    try:
        _jar.save(ignore_discard=True)
        os.chmod(COOKIES, 0o600)
    finally:
        fcntl.flock(fd, fcntl.LOCK_UN); os.close(fd)


def login(host="commons.wikimedia.org"):
    """Accesso con la password per bot su un sito Wikimedia: due richieste (gettone e accesso). True se riuscito."""
    user, pw = _creds()
    if not user:
        _session[host] = False
        return False
    url = f"https://{host}/w/api.php"
    tok = get(url + "?" + urllib.parse.urlencode({"action": "query", "meta": "tokens", "type": "login", "format": "json"}))
    r = get(url, data={"action": "login", "lgname": user, "lgpassword": pw,
                       "lgtoken": tok["query"]["tokens"]["logintoken"], "format": "json"}).get("login", {})
    ok = r.get("result") == "Success"
    _session[host] = ok
    if ok:
        _save_jar()
        print(f"  Wikimedia: accesso come {r.get('lgusername')} su {host}", file=sys.stderr, flush=True)
    else:
        print(f"  Wikimedia: accesso non riuscito su {host} ({r.get('result')}: {str(r.get('reason', ''))[:120]}); "
              "continuo con la sola firma", file=sys.stderr, flush=True)
    return ok


def search(q, n=40, width=1600):
    """Foto JPEG su Commons con licenza, autore e miniatura."""
    r = api({"action": "query", "generator": "search", "gsrnamespace": 6, "gsrlimit": n, "gsrsearch": q,
             "prop": "imageinfo", "iiprop": "url|extmetadata|size|mime", "iiurlwidth": width})
    out = []
    for p in (r.get("query", {}).get("pages") or []):
        ii = (p.get("imageinfo") or [{}])[0]
        m = ii.get("extmetadata", {})
        if ii.get("mime") != "image/jpeg":
            continue
        clean = lambda k: re.sub("<[^>]+>", "", m.get(k, {}).get("value", "")).strip()
        out.append({"title": p["title"], "w": ii["width"], "h": ii["height"], "thumb": ii.get("thumburl"),
                    "page": ii.get("descriptionurl"), "license": clean("LicenseShortName"),
                    "artist": clean("Artist")[:120], "desc": clean("ImageDescription")[:200]})
    return out


def api(params, host="commons.wikimedia.org"):
    """Una chiamata all'API MediaWiki (Commons, it.wikipedia, it.wikisource) con la firma e i limiti di get(),
    con l'accesso del bot quando ci sono le credenziali."""
    params = dict(params, format="json", formatversion=2, maxlag=5)
    if host not in _session:
        _session[host] = _creds()[0] is not None     # si prova con la sessione salvata; se è scaduta si rientra
    entered = False
    for attempt in range(6):
        p = dict(params, **({"assert": "user"} if _session[host] else {}))
        r = get(f"https://{host}/w/api.php?" + urllib.parse.urlencode(p))
        code = r.get("error", {}).get("code")
        if code == "maxlag":                              # server sotto carico: si aspetta e si riprova
            time.sleep(5 * (attempt + 1)); continue
        if code == "assertuserfailed":                    # sessione assente o scaduta: accesso, poi si riprova
            if entered:                                   # accesso riuscito ma la sessione non tiene: sola firma
                print(f"  Wikimedia: la sessione su {host} non tiene, continuo con la sola firma", file=sys.stderr, flush=True)
                _session[host] = False
            else:
                entered = True
                login(host)
            continue
        return r
    raise RuntimeError("Wikimedia: server sotto carico (maxlag), riprovare più tardi")
