"""Client Wikimedia per tutti i lavori di QN - Other (regola del progetto, claude/wikimedia-accesso.md).

- firma con il contatto del progetto (UA);
- una richiesta alla volta e al massimo una al secondo, anche tra processi diversi (lucchetto su file);
- su 429/503 aspetta il Retry-After indicato (senza indicazione 20 s, poi il doppio), mai subito, e la stessa attesa
  vale per tutti i processi;
- nessun aggiramento: dopo troppi rifiuti si ferma con un errore;
- accesso con la «password per bot» del progetto (action=login) per le chiamate all'API dei siti Wikimedia, se le
  credenziali ci sono (variabili WIKIMEDIA_USER e WIKIMEDIA_BOT_PASSWORD, oppure il file protetto CRED); altrimenti
  si continua con la sola firma. La sessione resta in un file di cookie protetto, così i processi successivi la riusano.
"""
import fcntl
import http.cookiejar
import json
import os
import time
import urllib.error
import urllib.parse
import urllib.request

UA = "DaVicinoBot/1.0 (Quartieri News; Riccardo Benvenuti; info@quartierinews.it) reel di quartiere"
LOCK = "/home/claude/vip/.wm.lock"
NEXT = "/home/claude/vip/.wm_next"   # primo istante in cui è permessa la prossima richiesta
GAP = 1.05
CRED = os.environ.get("WIKIMEDIA_ENV", "/home/claude/.config/davicino/wikimedia.env")
JAR = "/home/claude/.config/davicino/wm_cookies.txt"
API_HOSTS = ("commons.wikimedia.org", "it.wikipedia.org", "en.wikipedia.org", "www.wikidata.org", "it.wikisource.org")

_cj = http.cookiejar.MozillaCookieJar(JAR)
try:
    _cj.load(ignore_discard=True)
except (OSError, http.cookiejar.LoadError):
    pass
_opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(_cj))
_logged = {}   # host -> True/False, verificato una volta per processo


def _read_next():
    try:
        return float(open(NEXT).read().strip() or 0)
    except (OSError, ValueError):
        return 0.0


def _creds():
    u, p = os.environ.get("WIKIMEDIA_USER"), os.environ.get("WIKIMEDIA_BOT_PASSWORD")
    for path in (CRED, os.path.expanduser("~/.wikimedia.env")):   # il secondo è il file indicato nel documento di progetto
        if u and p:
            break
        if os.path.exists(path):
            for line in open(path, encoding="utf-8"):
                k, _, v = line.strip().partition("=")
                if k == "WIKIMEDIA_USER" and not u:
                    u = v.strip()
                elif k == "WIKIMEDIA_BOT_PASSWORD" and not p:
                    p = v.strip()
    return (u, p) if u and p else (None, None)


def _save_jar():
    old = os.umask(0o077)
    try:
        _cj.save(ignore_discard=True)
    finally:
        os.umask(old)
    os.chmod(JAR, 0o600)


def _do(url, data=None, raw=True, timeout=60, tries=6):
    """Una richiesta nel rispetto della regola (lucchetto, 1/s, Retry-After)."""
    wait = 20
    for attempt in range(tries):
        with open(LOCK, "a+") as lk:
            fcntl.flock(lk, fcntl.LOCK_EX)
            nxt = None
            try:
                time.sleep(max(0.0, _read_next() - time.time()))
                try:
                    req = urllib.request.Request(url, data=data, headers={"User-Agent": UA})
                    with _opener.open(req, timeout=timeout) as r:
                        body = r.read()
                    nxt = time.time() + GAP
                    return body if raw else json.loads(body)
                except urllib.error.HTTPError as e:
                    if e.code not in (429, 503):
                        nxt = time.time() + GAP
                        raise
                    ra = e.headers.get("Retry-After")
                    pause = min(int(ra), 300) if ra and ra.strip().isdigit() else wait
                    wait = min(wait * 2, 300)
                    nxt = time.time() + pause
                    print(f"  Wikimedia {e.code}: attendo {pause} s", flush=True)
                except Exception:
                    nxt = time.time() + GAP
                    raise
            finally:
                if nxt is None:
                    nxt = time.time() + GAP
                open(NEXT, "w").write(str(nxt))
                fcntl.flock(lk, fcntl.LOCK_UN)
    raise RuntimeError("Wikimedia: troppi rifiuti, riprovare più tardi")


def whoami(host="commons.wikimedia.org"):
    js = _do(f"https://{host}/w/api.php?action=query&meta=userinfo&uiprop=groups|rights|ratelimits&format=json", raw=False)
    return js.get("query", {}).get("userinfo", {})


def login(host="commons.wikimedia.org", force=False):
    """Accede con la password per bot; True se la sessione è attiva. Non stampa mai le credenziali."""
    if host in _logged and not force:
        return _logged[host]
    user, pwd = _creds()
    if not user:
        _logged[host] = False
        return False
    if not force and "anon" not in whoami(host):
        _logged[host] = True
        return True
    api = f"https://{host}/w/api.php"
    tok = _do(f"{api}?action=query&meta=tokens&type=login&format=json", raw=False)["query"]["tokens"]["logintoken"]
    body = urllib.parse.urlencode({"action": "login", "lgname": user, "lgpassword": pwd, "lgtoken": tok, "format": "json"}).encode()
    res = _do(api, data=body, raw=False).get("login", {})
    ok = res.get("result") == "Success"
    if ok:
        _save_jar()
    else:
        print(f"  Wikimedia: accesso non riuscito su {host} ({res.get('result')}: {res.get('reason', '')}); continuo con la sola firma",
              flush=True)
    _logged[host] = ok
    return ok


def request(url, data=None, raw=True, timeout=60, tries=6):
    """GET (o POST se data) verso Wikimedia nel rispetto della regola; restituisce i byte (o il JSON se raw=False).
    Per l'API dei siti in API_HOSTS accede prima con la password per bot, se disponibile."""
    host = urllib.parse.urlsplit(url).hostname or ""
    if host in API_HOSTS and "/w/api.php" in url:
        try:
            login(host)
        except Exception as e:  # l'accesso non deve fermare il lavoro: si resta con la sola firma
            _logged[host] = False
            print(f"  Wikimedia: accesso non riuscito su {host} ({type(e).__name__}); continuo con la sola firma", flush=True)
    return _do(url, data=data, raw=raw, timeout=timeout, tries=tries)


def get(url, raw=False):
    return request(url, raw=raw)
