"""Le foto dei copioni VIP che non sono nel magazzino: le scarica da Wikimedia e le mette nel magazzino.

  python3 recupera_foto.py <slug> [<slug> …] [--pics <dati/pics.json>]

Il copione nomina le foto come «<pool>:<n>» (pagina «Tutti i reel VIP», dati/pics.json: titolo, autore, licenza,
URL di Commons o di Wikipedia). Quelle senza file stabile in nomi.json si scaricano con il client del progetto
(codice/wm.py: API ufficiali, firma DaVicinoBot, una richiesta al secondo, Retry-After rispettato, miniature
nelle misure standard), si salvano in immagini/vip-<pool>-<n>.jpg con la riga in immagini/catalogo-vip.csv
(file, quartiere, soggetto, fonte, autore, licenza) e si aggiungono a copioni/vip/nomi.json. Il commit nel
magazzino lo fa chi lancia lo script.
"""
import csv
import io
import json
import os
import re
import sys

from PIL import Image

HFDIR = os.path.dirname(os.path.abspath(__file__))
MACCHINA = os.path.dirname(os.path.dirname(HFDIR))
sys.path.insert(0, f"{MACCHINA}/codice")
import wm  # noqa: E402

MAG = os.environ.get("MAGAZZINO", "/home/claude/da-vicino-materiali")
DATI = f"{MAG}/copioni/vip"


def pulisci(u):
    return (u or "").split("?")[0]


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    pics_f = sys.argv[sys.argv.index("--pics") + 1] if "--pics" in sys.argv else f"{DATI}/pics.json"
    args = [a for a in args if a != pics_f]
    S = json.load(open(f"{DATI}/specs.json"))
    N = json.load(open(f"{DATI}/nomi.json"))
    P = json.load(open(pics_f))
    cat_f = f"{MAG}/immagini/catalogo-vip.csv"
    gia = {r["file"] for r in csv.DictReader(open(cat_f, encoding="utf-8"))}
    import subprocess
    albero = set(subprocess.run(["git", "-C", MAG, "ls-tree", "-r", "--name-only", "HEAD", "immagini"],
                                capture_output=True, text=True).stdout.split())  # anche i file fuori dal checkout sparso
    righe, esito = [], {}
    rifai = {x for a in sys.argv if a.startswith("--rifai=") for x in a.split("=", 1)[1].split(",")}  # foto da riscaricare
    via = set()
    wm.login()
    for slug in args:
        acc = slug.split("-")[1]
        quartiere = acc.title()
        rif = set(re.findall(r'"([A-Za-z][\w-]*:\d+)"', json.dumps(S[slug]["beats"])))  # pic, pics delle scene doppie…
        for k in sorted(rif):
            if not k or (k not in rifai and f"immagini:{k}" in N and f"immagini/{N[f'immagini:{k}']}" in albero):
                continue
            pool, n = k.rsplit(":", 1)
            lst = P.get(pool) or P.get(pool.lower()) or []
            it = next((x for x in lst if x.get("id") == int(n)), None)  # il numero è l'«id» della foto, non la posizione
            if not it:
                esito[k] = "non trovata in pics.json"
                continue
            nome = N.get(f"immagini:{k}") or f"vip-{re.sub(r'[^a-z0-9]+', '-', pool.lower()).strip('-')}-{int(n):02d}.jpg"
            dest = f"{MAG}/immagini/{nome}"
            if k in rifai or not os.path.exists(dest):
                orig = pulisci(it.get("orig")) or pulisci(it.get("thumb"))
                # sempre una miniatura standard più stretta del file: l'originale fa scattare il blocco di 600 s
                url = wm.miniatura(orig, it.get("w") or 4000, 1920)
                if not url:
                    esito[k] = "URL di Wikimedia non riconosciuto"
                    continue
                raw = None
                for u_ in dict.fromkeys([url, wm.miniatura(orig, it.get("w") or 4000, 960)]):  # se la grande risponde 429, la 960
                    try:
                        raw = wm.get(u_, raw=True)
                        break
                    except Exception as e:  # noqa: BLE001
                        esito[k] = f"non scaricata: {e}"
                if raw is None:
                    continue
                im = Image.open(io.BytesIO(raw)).convert("RGB")
                if max(im.size) > 2400:
                    im.thumbnail((2400, 2400))
                im.save(dest, quality=90)
            N[f"immagini:{k}"] = nome
            if k in rifai and nome in gia:
                via.add(nome)
                gia.discard(nome)
            if nome not in gia:
                autore = re.sub(r"(Unknown author)+", "autore sconosciuto", it.get("artist") or "").strip() or "autore sconosciuto"
                sogg = (it.get("desc") or it.get("title", "").replace("File:", "").rsplit(".", 1)[0])[:120]
                righe.append({"file": nome, "quartiere": quartiere, "soggetto": sogg, "fonte": it.get("page") or orig,
                              "autore": autore, "licenza": it.get("license") or ""})
                gia.add(nome)
            esito[k] = nome
    if via:
        tenute = [r for r in csv.DictReader(open(cat_f, encoding="utf-8")) if r["file"] not in via]
        with open(cat_f, "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=["file", "quartiere", "soggetto", "fonte", "autore", "licenza"])
            w.writeheader()
            w.writerows(tenute)
    if righe:
        with open(cat_f, "a", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=["file", "quartiere", "soggetto", "fonte", "autore", "licenza"])
            for r in righe:
                w.writerow(r)
    json.dump(N, open(f"{DATI}/nomi.json", "w"), ensure_ascii=False, indent=0)
    sc = f"{MAG}/.git/info/sparse-checkout"           # magazzino sparso: i file nuovi restano anche dopo un pull
    if os.path.exists(sc):
        gia_sc = set(open(sc).read().split())
        nuovi = [f"/immagini/{v}" for v in esito.values() if v.endswith(".jpg") and f"/immagini/{v}" not in gia_sc]
        if nuovi:
            open(sc, "a").write("".join(x + "\n" for x in nuovi))
    print(json.dumps(esito, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
