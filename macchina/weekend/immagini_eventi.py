"""Candidate immagini ufficiali per gli eventi di A.yaml e B.yaml: og:image delle pagine ufficiali citate da 060608
(«Sito web», «Link al programma»), delle pagine RomaToday e dei link Facebook trovati con Apify. Scarica in
/home/claude/scarichi/eventi-img (cartella di file esterni) e scrive candidati.json."""
import json, re, time, yaml, requests, hashlib, sys
from bs4 import BeautifulSoup
UA = {"User-Agent": (__import__("os").environ.get("DAVICINO_UA") or open(__import__("os").path.expanduser("~/.config/davicino/user-agent")).read().strip())}
OUT = "/home/claude/scarichi/eventi-img"
T = json.load(open("tr-dettagli.json")); T = T if isinstance(T, list) else list(T.values())
R = json.load(open("rt-dettagli.json")); R = R if isinstance(R, list) else list(R.values())
CHIAVI = {"Harry Potter": "Harry Potter", "illusione coniugale": "L'illusione coniugale", "Racconti romani» a Villa": "Racconti romani – prima",
          "Racconti romani», seconda": "Racconti romani – seconda", "Figlie di papà": "Figlie di", "Marialba Russo": "Marialba Russo",
          "Modena City": "Modena City", "Proximity": "Proximity", "Ukulele": "Ukulele", "Fra'": "Fiera del Regalo Accessibile", "Cool Britannia": "Cool Britannia",
          "A noi gli occhi": "A noi gli occhi", "Antartide": "Antartide", "Quando il cinema canta": "Quando il cinema canta", "Danilo Rea": "Danilo Rea",
          "Bazaar": "Bazaar", "Più libri": "Più libri", "Lucio Corsi": "Lucio Corsi", "villaggio sul lago": "Natale all", "nozze con Figaro": "nozze con Figaro",
          "Ostia va in scena": "Ostia va in scena", "Dario Fo": "Dario Fo", "Sleeping Queen": "Sleeping Queen", "Christmas Garden": "CHRISTMAS GARDEN",
          "Rock ballad": "Rock Ballad", "Sherlock": "SHERLOCK ELF", "MACRO": "Essere e tempo", "C'mon Tigre": "C'mon Tigre", "GiftLand": "Giftland",
          "Giovani jazzisti": "Martha Deribe", "Irama": "Irama", "Urbs": "Roma Urbs Mundi 2026", "Hospitality": "HOSPITALITY SUITE",
          "Caro mercato": "Caro mercato", "Note di Cinema": "Note di Cinema", "Antigoni": "ANTIGONI", "giallo e una fiaba": "NATALE CON DELITTO"}
FB = {"Fra'": "https://www.facebook.com/events/1951743359568122/", "Bazaar": "https://www.facebook.com/events/2623471898129580/",
      "Più libri": "https://www.facebook.com/events/2400017900734916/"}
SKIP = re.compile(r"facebook|instagram|youtube|ticketone|vivaticket|dice\.fm|eventbrite|feverup|twitter|x\.com|tiktok", re.I)

def og(url):
    try:
        h = requests.get(url, headers=UA, timeout=25); time.sleep(1.1)
        s = BeautifulSoup(h.text, "html.parser")
        for p in ("og:image", "twitter:image"):
            m = s.find("meta", property=p) or s.find("meta", attrs={"name": p})
            if m and m.get("content"): return requests.compat.urljoin(url, m["content"])
    except Exception as e:
        print("   errore", url, str(e)[:80])
    return None

cand = {}
for f in ("A.yaml", "B.yaml"):
    D = yaml.safe_load(open(f))
    for acc, ev in D["account"].items():
        for e in ev:
            k = next((v for kk, v in CHIAVI.items() if kk.lower() in e["titolo"].lower()), None)
            fonti = [x for x in R + T if k and k.lower() in x["titolo"].lower()]
            pagine = []
            for x in fonti:
                if "romatoday" in x["url"]: pagine.append(("RomaToday", x["url"]))
                for u in re.findall(r"(?:Sito web|Link al programma):\s*(\S+)", x.get("testo", "")):
                    u = u if u.startswith("http") else "https://" + u
                    if not SKIP.search(u): pagine.append(("sito ufficiale", u.rstrip(".,;")))
            imgs = []
            for tipo, u in dict.fromkeys(pagine):
                i = og(u)
                if i and not re.search(r"logo|favicon|default|placeholder", i, re.I): imgs.append({"tipo": tipo, "pagina": u, "img": i})
            chiave = f"{f[0]}|{acc}|{e['titolo']}"
            cand[chiave] = imgs
            print(chiave, "→", len(imgs), [x["pagina"][:60] for x in imgs])
json.dump(cand, open(f"{OUT}/candidati.json", "w"), ensure_ascii=False, indent=1)
