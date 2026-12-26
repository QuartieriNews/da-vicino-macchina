#!/usr/bin/env python3
"""anteprime.py: i video in bassa qualita' che si aprono dal «Calendario da vicino».

  python3 strumenti/anteprime.py prepara <clone uscite> <cartella> [--dal AAAA-MM-GG] [--max N] [--senza pagina,pagina]
      per ogni reel del pacco (uscite.json) che non ha ancora l'anteprima, o il cui file e' cambiato,
      prende il video (dal clone se c'e', se no da GitHub) e fa <cartella>/v/<sha12>.mp4 (432x768, circa 1 MB)
  python3 strumenti/anteprime.py lotto <cartella>          i prossimi 25 file da caricare con upload_asset (JSON: name, path)
  python3 strumenti/anteprime.py caricati <cartella> <id> <id> …   segna gli opaque_id dati da upload_asset, nell'ordine del lotto
  python3 strumenti/anteprime.py lottofile <cartella>      i prossimi file (fino a 58 MB) da mettere nella pagina con publish_files, come v/<sha12>.mp4; poi «pubblicati <cartella>»
  python3 strumenti/anteprime.py documenti <clone uscite> <cartella>   scrive <cartella>/db/<pagina>.json, un documento per pagina
                                                           da mettere nella collezione «video» del database della pagina

Attenzione (26/12): una versione della pagina tiene al massimo 256 MB di file, e con 138 anteprime siamo a 229: le nuove
vanno caricate con upload_asset (lotto + caricati). Per fare posto si tolgono con publish_files/remove i v/<sha12>.mp4 dei giorni passati.

Il registro e' <cartella>/registro.json: {sha del file nel pacco: indirizzo dell'anteprima}; copia nel repository: strumenti/calendario-pagina/anteprime.json.
La chiave e' lo sha di git: se nel pacco arriva una versione nuova dello stesso reel, l'anteprima si rifa' da sola."""
import json, os, subprocess, sys, urllib.parse, datetime
RAW = "https://raw.githubusercontent.com/QuartieriNews/da-vicino-macchina/uscite/"

def leggi(f, d):
    return json.load(open(f, encoding="utf8")) if os.path.exists(f) else d
def scrivi(f, x):
    json.dump(x, open(f + ".tmp", "w", encoding="utf8"), ensure_ascii=False, indent=0); os.replace(f + ".tmp", f)
def alberi(clone):
    r = subprocess.run(["git", "-C", clone, "ls-tree", "-r", "-z", "origin/uscite"], capture_output=True, text=True, check=True).stdout
    return {p.split("\t")[1]: p.split()[2] for p in r.split("\0") if p}
def righe(clone, dal=""):
    u = json.loads(subprocess.run(["git", "-C", clone, "show", "origin/uscite:uscite.json"], capture_output=True, text=True, check=True).stdout)
    return sorted((x for x in u if x["data"] >= dal), key=lambda x: (x["data"], x["ora"]))

def prepara(clone, cart, dal, massimo, senza=()):
    os.makedirs(f"{cart}/v", exist_ok=True); reg = leggi(f"{cart}/registro.json", {}); al = alberi(clone); fatti = 0
    for x in righe(clone, dal):
        if x["formato"] != "reel" or x["account"] in senza: continue
        sha = al.get(x["file"])
        if not sha: print("MANCA nel pacco", x["file"]); continue
        out = f"{cart}/v/{sha[:12]}.mp4"
        if sha in reg or os.path.exists(out): continue
        if fatti >= massimo: break
        loc = f"{clone}/{x['file']}"; tmp = None
        if not os.path.exists(loc) or subprocess.run(["git", "-C", clone, "hash-object", x["file"]], capture_output=True, text=True).stdout.strip() != sha:
            tmp = loc = f"{cart}/scarico.mp4"
            r = subprocess.run(["curl", "-fsS", "--retry", "2", "--max-time", "180", "-o", tmp, RAW + urllib.parse.quote(x["file"])], capture_output=True, text=True)
            if r.returncode: print("NON SCARICATO", x["file"], r.stderr.strip()[:120]); continue
        r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", loc, "-vf", "scale=432:-2", "-r", "24", "-c:v", "libx264", "-preset", "veryfast", "-crf", "30",
            "-maxrate", "400k", "-bufsize", "1200k", "-pix_fmt", "yuv420p", "-g", "72", "-c:a", "aac", "-b:a", "56k", "-ac", "1", "-movflags", "+faststart", out + ".p.mp4"], capture_output=True, text=True)
        if r.returncode: print("ERRORE", x["file"], r.stderr[-200:]); continue
        os.replace(out + ".p.mp4", out); fatti += 1; print(x["data"], x["account"], x["id"], os.path.getsize(out) // 1024, "KB", flush=True)
        if tmp: os.remove(tmp)
    print("FATTE", fatti)

def lotto(clone_o_cart, cart=None):
    cart = cart or clone_o_cart; reg = leggi(f"{cart}/registro.json", {}); corti = {s[:12] for s in reg}
    v = sorted((f for f in os.listdir(f"{cart}/v") if f.endswith(".mp4") and not f.endswith(".p.mp4") and f[:12] not in corti), key=lambda f: os.path.getmtime(f"{cart}/v/{f}"))[:25]
    scrivi(f"{cart}/lotto.json", v)
    print(json.dumps([{"name": f, "path": os.path.abspath(f"{cart}/v/{f}")} for f in v]))

def lottofile(cart, mega=58):
    """i prossimi file da mettere nella pagina con publish_files (piu' leggero di upload_asset): as = v/<sha12>.mp4"""
    reg = leggi(f"{cart}/registro.json", {}); corti = {s[:12] for s in reg}; v = []; peso = 0
    for f in sorted((f for f in os.listdir(f"{cart}/v") if f.endswith(".mp4") and not f.endswith(".p.mp4") and f[:12] not in corti), key=lambda f: os.path.getmtime(f"{cart}/v/{f}")):
        k = os.path.getsize(f"{cart}/v/{f}") / 1048576
        if peso + k > mega: break
        v.append(f); peso += k
    scrivi(f"{cart}/lotto.json", v); print(len(v), round(peso), "MB"); print(",".join('{"as":"v/%s","path":"%s"}' % (f, os.path.abspath(f"{cart}/v/{f}")) for f in v))

def documenti(clone, cart):
    reg = leggi(f"{cart}/registro.json", {}); al = alberi(clone); per = {}
    for x in righe(clone):
        sha = al.get(x["file"]); url = reg.get(sha or "", "")
        per.setdefault(x["account"], {})[f"{x['data']}|{x['id']}"] = {k: v for k, v in {"v": url, "f": x["file"], "t": x["didascalia"], "o": x["ora"]}.items() if v}
    os.makedirs(f"{cart}/db", exist_ok=True)
    adesso = datetime.datetime.now().strftime("%Y-%m-%dT%H:%M")
    for a, m in per.items():
        scrivi(f"{cart}/db/{a}.json", {"pagina": a, "aggiornato": adesso, "post": m})
        print(a, len(m), "post,", sum(1 for z in m.values() if "v" in z), "con video,", os.path.getsize(f"{cart}/db/{a}.json") // 1024, "KB")

if __name__ == "__main__":
    a = sys.argv[1:]; opz = lambda n, d: a[a.index(n) + 1] if n in a else d
    if a[0] == "prepara": prepara(a[1], a[2], opz("--dal", ""), int(opz("--max", 9999)), opz("--senza", "").split(","))
    elif a[0] == "lotto": lotto(a[1])
    elif a[0] == "documenti": documenti(a[1], a[2])
    elif a[0] == "lottofile": lottofile(a[1])
    elif a[0] == "pubblicati":   # dopo publish_files: segna i file del lotto come serviti dalla pagina
        cart = a[1]; reg = leggi(f"{cart}/registro.json", {}); interi = {s[:12]: s for s in alberi(opz("--clone", "/home/claude/uscite")).values()}
        for f in json.load(open(f"{cart}/lotto.json")): reg[interi[f[:12]]] = "v/" + f
        scrivi(f"{cart}/registro.json", reg); print(len(reg), "anteprime nella pagina")
    elif a[0] == "caricati":   # caricati <cartella> <id> <id> ...  nello stesso ordine del lotto (senza id: legge da stdin la risposta di list_assets o upload_asset e abbina per sha256)
        import hashlib
        cart = a[1]; reg = leggi(f"{cart}/registro.json", {}); interi = {s[:12]: s for s in alberi(opz("--clone", "/home/claude/uscite")).values()}
        nomi = json.load(open(f"{cart}/lotto.json")) if a[2:] else sorted(os.listdir(f"{cart}/v"))
        if a[2:]: coppie = list(zip(nomi, a[2:])); assert len(nomi) == len(a[2:]), (len(nomi), len(a[2:]))
        else:
            per = {x["sha256"]: x["opaque_id"] for x in json.load(sys.stdin)["assets"]}
            coppie = [(f, per[h]) for f in nomi for h in [hashlib.sha256(open(f"{cart}/v/{f}", "rb").read()).hexdigest()] if h in per]
        for f, k in coppie: reg[interi[f[:12]]] = "/_blob/" + k
        scrivi(f"{cart}/registro.json", reg); print(len(reg), "anteprime caricate")
