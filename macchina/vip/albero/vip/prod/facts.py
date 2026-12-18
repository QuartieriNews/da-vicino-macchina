"""Scheda dei fatti per scrivere un racconto: dati dal foglio di Riccardo + passi delle fonti (Wikipedia e pagine citate).

Uso: python3 facts.py <slug|nome> [<slug|nome> ...] [--max 3200]
Per ogni frase di «Esordi e fatto curioso» cerca nelle fonti il passo più simile, così si vede se è confermata.
Scrive anche prod/sources/<slug>.txt con il testo completo delle fonti (per controlli successivi).
"""
import hashlib
import json
import os
import re
import sys
import unicodedata
import urllib.parse

sys.path.insert(0, "/home/claude/vip/scripts")
import harvest  # noqa: E402

ROOT = "/home/claude/vip"
PROD = f"{ROOT}/prod"
os.makedirs(f"{PROD}/sources", exist_ok=True)
PAGES = json.load(open(f"{ROOT}/data/pages.json"))
Q = json.load(open(f"{PROD}/queue.json"))
STOP = set("il lo la i gli le un uno una di a da in con su per tra fra e ed o che non si è era sono fu del della dei delle al alla ai alle "
           "nel nella nei nelle dal dalla sul sulla come anche più suo sua suoi sue ha aveva dove quando poi dopo prima ancora "
           "molto tutto questa questo quel quella ma se".split())


def fold(s):
    s = unicodedata.normalize("NFD", s or "")
    return "".join(c for c in s if unicodedata.category(c) != "Mn").lower()


def words(s):
    return [w for w in re.findall(r"[a-z0-9]+", fold(s)) if w not in STOP and len(w) > 2]


def wiki_titles(fonti):
    out = []
    for u in fonti:
        if "wikipedia.org" not in u:
            continue
        p = urllib.parse.urlparse(u.strip())
        qs = urllib.parse.parse_qs(p.query)
        t = qs["title"][0] if "title" in qs else (p.path.split("/wiki/", 1)[1] if "/wiki/" in p.path else None)
        if t:
            out.append((p.netloc.split(".")[0], urllib.parse.unquote(t).replace("_", " ")))
    return out


def wiki_text(lang, title):
    if lang == "it" and title in PAGES:
        return PAGES[title]["text"], f"https://it.wikipedia.org/w/index.php?title={urllib.parse.quote(title.replace(' ', '_'))}&oldid={PAGES[title]['revid']}"
    if lang != "it":
        harvest.API = f"https://{lang}.wikipedia.org/w/api.php"
    js = harvest.api({"action": "query", "prop": "revisions", "rvprop": "ids|content", "rvslots": "main", "titles": title, "redirects": 1})
    harvest.API = "https://it.wikipedia.org/w/api.php"
    pages = js.get("query", {}).get("pages", [])
    if not pages or "revisions" not in pages[0]:
        return "", ""
    rv = pages[0]["revisions"][0]
    t = pages[0]["title"]
    return harvest.plain(rv["slots"]["main"].get("content", "")), \
        f"https://{lang}.wikipedia.org/w/index.php?title={urllib.parse.quote(t.replace(' ', '_'))}&oldid={rv['revid']}"


def clean_wiki(t):
    """Wikitext residue → plain text (templates, refs, links, bold/italic, headings)."""
    for _ in range(6):
        t2 = re.sub(r"\{\{[^{}]*\}\}", "", t)
        if t2 == t:
            break
        t = t2
    t = re.sub(r"<ref[^>]*/>|<ref[^>]*>.*?</ref>", "", t, flags=re.S)
    t = re.sub(r"<[^>]+>", "", t)
    t = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", t)
    t = re.sub(r"\[https?://\S+ ([^\]]*)\]", r"\1", t)
    t = re.sub(r"'{2,}", "", t)
    t = re.sub(r"^=+\s*(.*?)\s*=+\s*$", r"\1.", t, flags=re.M)
    t = re.sub(r"\n{3,}", "\n\n", t)
    return t.strip()


def page_text(url):
    f = f"{ROOT}/merge/pages/{hashlib.sha1(url.encode()).hexdigest()[:16]}.json"
    if os.path.exists(f):
        d = json.load(open(f))
        return d.get("text", "") or ""
    return ""


def find_by_name(nome):
    base = re.sub(r"\(.*?\)|«.*?»", "", nome).strip()
    if base in PAGES:
        return base
    cands = [t for t in PAGES if fold(t).startswith(fold(base) + " (") or fold(t) == fold(base)]
    return cands[0] if cands else None


def best_window(text, sent, span=320):
    """The passage of `text` with most content words of `sent` (rough check that a fact is in the source)."""
    ws = set(words(sent))
    if not ws or not text:
        return 0.0, ""
    ft = fold(text)
    best = (0, 0)
    step = 80
    for i in range(0, max(1, len(ft) - span), step):
        win = set(re.findall(r"[a-z0-9]+", ft[i:i + span]))
        sc = len(ws & win)
        if sc > best[0]:
            best = (sc, i)
    sc, i = best
    return sc / len(ws), text[max(0, i - 40): i + span + 40].strip()


def passages(text, terms, span=260, maxn=4):
    out, used = [], []
    ft = fold(text)
    for term in terms:
        for m in re.finditer(r"\b" + re.escape(fold(term)) + r"\b", ft):
            if any(abs(m.start() - u) < span for u in used):
                continue
            used.append(m.start())
            out.append(text[max(0, m.start() - span): m.end() + span].strip())
            if len(out) >= maxn:
                return out
    return out


def zone_terms(e):
    z = re.sub(r"\(.*?\)", " ", e["zona"] + " / " + e["area"])
    parts = re.split(r"[/,;·]| e | o ", z)
    terms = []
    for p in parts:
        p = re.sub(r"\b(quartiere|zona|rione|vicina|vicino|nei pressi di|area|di|del|della)\b", " ", p, flags=re.I)
        p = " ".join(p.split())
        if len(p) > 3 and p.lower() not in ("roma",):
            terms.append(p)
    return list(dict.fromkeys(terms))


def sheet(e, cap):
    srcs = []
    for lang, t in wiki_titles(e["fonti"]):
        txt, url = wiki_text(lang, t)
        if txt:
            srcs.append((url, clean_wiki(txt)))
    if not any("wikipedia" in u for u, _ in srcs):
        t = find_by_name(e["nome"])
        if t:
            txt, url = wiki_text("it", t)
            srcs.insert(0, (url, clean_wiki(txt)))
        else:
            txt, url = wiki_text("it", re.sub(r"\(.*?\)|«.*?»", "", e["nome"]).strip())
            if txt and len(txt) > 400:
                srcs.insert(0, (url, clean_wiki(txt)))
    for u in e["fonti"]:
        if "wikipedia.org" in u:
            continue
        txt = page_text(u.strip())
        if txt:
            srcs.append((u.strip(), txt))
    with open(f"{PROD}/sources/{e['slug']}.txt", "w") as f:
        for u, t in srcs:
            f.write(f"### {u}\n{t}\n\n")
    out = [f"=== {e['slug']} · {e['nome']} ({e['anni']}) · {e['categoria']} · {e['area']} / {e['zona']}",
           f"Chi è: {e['chi_e']}", f"Legame (scheda): {e['legame']}", f"Fatto (scheda): {e['fatto']}"]
    if e.get("citazione"):
        out.append(f"Citazione verificata: {e['citazione'][:380]}")
    if e.get("note"):
        out.append(f"Note: {e['note']}")
    budget = cap
    for k, (u, t) in enumerate(srcs[:3]):
        out.append(f"--- fonte {k + 1}: {u}  ({len(t)} car.)")
        if "wikipedia" in u:
            lead = t[:1100 if k == 0 else 500]
            out.append("INIZIO: " + lead)
            budget -= len(lead)
        for p in passages(t, zone_terms(e), maxn=3 if k == 0 else 2):
            out.append("ZONA: …" + p + "…")
            budget -= len(p)
        if budget < 0:
            break
    alltext = "\n".join(t for _, t in srcs)
    for s in re.split(r"(?<=[.;])\s+", e["fatto"] or ""):
        if len(words(s)) < 3:
            continue
        sc, w = best_window(alltext, s)
        out.append(f"VERIFICA {sc:.0%} «{s[:110]}» → …{w[:420]}…")
    return "\n".join(out)


def main():
    args = sys.argv[1:]
    cap = 3200
    if "--max" in args:
        i = args.index("--max")
        cap = int(args[i + 1])
        args = args[:i] + args[i + 2:]
    for a in args:
        e = next((q for q in Q if q["slug"] == a or fold(q["nome"]).startswith(fold(a))), None)
        if not e:
            print("?? non trovato:", a)
            continue
        print(sheet(e, cap))
        print()


if __name__ == "__main__":
    main()
