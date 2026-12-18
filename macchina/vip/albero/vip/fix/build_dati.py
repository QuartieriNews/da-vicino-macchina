"""Prepara i dati di ripartenza dei VIP (prod/tutti/dati) da pubblicare nella pagina «Tutti i reel VIP»."""
import glob, json, os, shutil
V = "/home/claude/vip"; V2 = f"{V}/v2"; OUT = f"{V}/prod/tutti/dati"
os.makedirs(OUT, exist_ok=True)
J = lambda p: json.load(open(p))
def dump(name, obj):
    json.dump(obj, open(f"{OUT}/{name}", "w"), ensure_ascii=False, separators=(",", ":"))

specs = {os.path.basename(f)[:-5]: J(f) for f in sorted(glob.glob(f"{V2}/specs/*.json"))}
dump("specs.json", specs)
KEEP = ("voice", "voice_dir", "voice_file", "words_file", "voice_check", "music_file", "music_prompt", "music_reuse")
mats = {}
for slug in specs:
    m = J(f"{V2}/material/{slug}.json")
    mats[slug] = {k: m[k] for k in KEEP if k in m}
dump("materiali.json", mats)
shutil.copy(f"{V}/prod/queue.json", f"{OUT}/queue.json")
shutil.copy(f"{V2}/catalog.json", f"{OUT}/catalog.json")
dump("registri.json", {n: J(f"{V2}/{n}") for n in ("uploads.json", "uploads2.json", "uploads3.json", "uploads4.json", "uploads_tutti.json")})
shutil.copy(f"{V}/magazzino/nomi.json", f"{OUT}/nomi.json")
shutil.copy(f"{V}/magazzino/esclusi.txt", f"{OUT}/esclusi.txt")
pools = {os.path.basename(f)[:-5]: J(f) for f in sorted(glob.glob(f"{V2}/pics/*.json"))}
pools["Trieste-Salario"] = J(f"{V}/prod/photos/Trieste-Salario.json")
dump("pics.json", pools)
clips = {}
for s in specs.values():
    for b in s["beats"]:
        if b.get("clip") and os.path.exists(f"{V2}/yt/{b['clip']}.json"):
            clips[b["clip"]] = J(f"{V2}/yt/{b['clip']}.json")
dump("clips.json", clips)
shutil.copy(f"{V2}/rr_order.txt", f"{OUT}/ordine.txt")
shutil.copy(f"{V2}/research_queue.txt", f"{OUT}/coda-ricerche.txt")
shutil.copy(f"{V}/merge/all.json", f"{OUT}/elenco-completo.json")
shutil.copy("/home/claude/davicino/kit/kit.json", f"{OUT}/kit.json")
shutil.copy(f"{V}/prod/gallery/videos.json", f"{OUT}/videos-pagina1.json")
for f in sorted(os.listdir(OUT)):
    print(f"{os.path.getsize(f'{OUT}/{f}'):>9}  {f}")
print(len(specs), "schede,", len(mats), "materiali,", len(pools), "pool,", len(clips), "clip")
# 14 novembre: correzioni della revisione (note, esclusi, piano, registro) e tempi delle parole di tutte le voci
shutil.copy(f"{V2}/tutti_extra.json", f"{OUT}/tutti_extra.json")
shutil.copy(f"{V}/fix/piano.json", f"{OUT}/piano-correzioni.json")
shutil.copy(f"{V}/fix/registro.md", f"{OUT}/registro-correzioni.md")
parole = {}
for slug in specs:
    try:
        m = J(f"{V2}/material/{slug}.json")
        parole[slug] = J(m["words_file"])
    except Exception:
        pass
dump("parole.json", parole)
print(len(parole), "voci con i tempi delle parole")
