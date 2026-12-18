"""Ripristino dei «VIP del quartiere» in una sessione nuova, con lo stesso schema di cartelle della prima
(/home/claude/vip, /home/claude/rubriche, /home/claude/davicino).

  python3 ripristino.py impianto [--senza-venv]
      font, icone, mappe del mondo, pacchetti Python e ambiente per i tempi delle parole (faster-whisper); tutto gratuito
  python3 ripristino.py dati <cartella_dati> <magazzino> [--immagini] [--voci] [--allinea] [--controllo]
      <cartella_dati>: i file dati/* della pagina «Tutti i reel VIP», scaricati con lo strumento degli artefatti
      <magazzino>: la copia locale del repository QuartieriNews/da-vicino-materiali
      Senza opzioni rimette elenco (prod/queue.json), schede, catalogo, registri delle pagine, ordine di rotazione,
      metadati delle foto, kit degli account e la libreria musicale con i nomi originali (quelli di music.reuse).
      --immagini  rimette al loro percorso originale le foto dei reel che stanno nel magazzino
      --voci      rimette le voci (work/<slug>_voice.mp3), i loro tempi delle parole (da dati/parole.json, così il rimontaggio
                  torna identico) e material/<slug>.json: il montaggio non rigenera voce e musica
      --allinea   ricalcola i tempi delle parole che mancano in dati/parole.json (faster-whisper, gratuito, circa un minuto a voce)
      --controllo non scrive niente: dice che cosa si può rimettere e che cosa manca

La radice si cambia con la variabile RIPRISTINO_RADICE (predefinita /home/claude), utile per una prova.
Chiavi e password non passano mai di qui: chiave Gemini e credenziali Wikimedia vanno messe a mano (vedi il documento di ripartenza).
"""
import collections
import glob
import json
import os
import shutil
import subprocess
import sys

R = os.environ.get("RIPRISTINO_RADICE", "/home/claude")
V = f"{R}/vip"
V2 = f"{V}/v2"
FONTSOURCE = ["anton", "caveat", "courier-prime", "playfair-display", "special-elite"]
GFONTS = {"InstrumentSerif-Regular.ttf": "instrumentserif", "InstrumentSerif-Italic.ttf": "instrumentserif",
          "CrimsonText-Regular.ttf": "crimsontext", "CrimsonText-Italic.ttf": "crimsontext", "CrimsonText-SemiBold.ttf": "crimsontext",
          "BebasNeue-Regular.ttf": "bebasneue", "Limelight-Regular.ttf": "limelight", "PoiretOne-Regular.ttf": "poiretone"}
TOPO2GEO = """const fs = require('fs');
const topo = require('topojson-client');
for (const [src, obj, out] of [['countries-50m.json','countries','countries50.geojson'], ['land-50m.json','land','land50.geojson'], ['countries-110m.json','countries','countries110.geojson']]) {
  const t = JSON.parse(fs.readFileSync('node_modules/world-atlas/' + src));
  fs.writeFileSync(out, JSON.stringify(topo.feature(t, t.objects[obj])));
  console.log(out, fs.statSync(out).size);
}
"""


def P(path):
    """Percorso originale (/home/claude/...) -> lo stesso sotto la radice scelta."""
    return R + path[len("/home/claude"):] if path.startswith("/home/claude") else path


def sh(cmd, cwd=None):
    print("  $", " ".join(cmd), flush=True)
    subprocess.run(cmd, cwd=cwd, check=True)


def impianto(venv=True):
    for d in (f"{V2}/fonts/npm", f"{V2}/fonts/ttf", f"{V2}/icons", f"{V}/geo", f"{R}/rubriche/fonts", f"{R}/davicino/kit"):
        os.makedirs(d, exist_ok=True)
    for f in FONTSOURCE:                                  # font dei titoli dei reel (storia.py), dal registro npm
        base = f"fontsource-{f}-5.3.0"
        sh(["npm", "pack", f"@fontsource/{f}@5.3.0", "--silent"], cwd=f"{V2}/fonts/npm")
        os.makedirs(f"{V2}/fonts/npm/{base}", exist_ok=True)
        sh(["tar", "xzf", f"{base}.tgz", "-C", base], cwd=f"{V2}/fonts/npm")
        for w in glob.glob(f"{V2}/fonts/npm/{base}/package/files/*-latin-[0-9]*.woff2"):
            shutil.copy(w, f"{V2}/fonts/ttf/")
    sh(["npm", "pack", "@tabler/icons@3.51.0", "--silent"], cwd=f"{V2}/icons")      # icone delle scene (svg)
    sh(["tar", "xzf", "tabler-icons-3.51.0.tgz"], cwd=f"{V2}/icons")
    for name, fam in GFONTS.items():                      # font di reelkit.py, da Google Fonts su GitHub
        sh(["curl", "-sSfL", "-o", f"{R}/rubriche/fonts/{name}", f"https://raw.githubusercontent.com/google/fonts/main/ofl/{fam}/{name}"])
    sh(["npm", "install", "--silent", "--no-save", "world-atlas@2.0.2", "topojson-client@3.1.0"], cwd=f"{V}/geo")   # mappe del mondo
    open(f"{V}/geo/topo2geo.js", "w").write(TOPO2GEO)
    sh(["node", "topo2geo.js"], cwd=f"{V}/geo")
    sh(["pip", "install", "-q", "--break-system-packages", "svgpathtools", "yt-dlp", "requests", "numpy", "pillow"])
    if venv and not os.path.exists(f"{R}/davicino/stt-venv/bin/python"):
        sh(["python3", "-m", "venv", f"{R}/davicino/stt-venv"])
        sh([f"{R}/davicino/stt-venv/bin/pip", "install", "-q", "faster-whisper==1.2.1"])
    print("impianto fatto. Restano a mano: align_words.py in davicino/ (dal documento del codice), la chiave Gemini e,"
          " per le foto nuove, le credenziali Wikimedia (vedi il documento di ripartenza).")


def refs_of(spec):
    out = []
    for b in spec["beats"]:
        out += [b["pic"]] if b.get("pic") else []
        out += [b["portrait"]] if b.get("portrait") else []
        out += [it["pic"] for it in b.get("pics", [])]
    return out


def dati(D, M, immagini=False, voci=False, allinea=False, controllo=False):
    J = lambda n: json.load(open(f"{D}/{n}"))  # noqa: E731
    nomi, specs, pools, mats, clips = J("nomi.json"), J("specs.json"), J("pics.json"), J("materiali.json"), J("clips.json")
    parole = J("parole.json") if os.path.exists(f"{D}/parole.json") else {}
    esclusi = {}
    for line in open(f"{D}/esclusi.txt", encoding="utf-8"):
        parts = [p.strip() for p in line.split(" | ")]
        if len(parts) >= 3:
            esclusi[f"{parts[0]}:{parts[1]}"] = parts[2].split(":")[0]

    def put(dst, src=None, obj=None, indent=1):
        if controllo:
            return
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        if obj is not None:
            json.dump(obj, open(dst, "w"), ensure_ascii=False, indent=indent)
        elif not os.path.exists(dst) or os.path.getsize(dst) != os.path.getsize(src):
            shutil.copy2(src, dst)

    # elenco, schede, registri, ordine, metadati
    for src, dst in (("queue.json", f"{V}/prod/queue.json"), ("catalog.json", f"{V2}/catalog.json"), ("ordine.txt", f"{V2}/rr_order.txt"),
                     ("coda-ricerche.txt", f"{V2}/research_queue.txt"), ("nomi.json", f"{V}/magazzino/nomi.json"),
                     ("esclusi.txt", f"{V}/magazzino/esclusi.txt"), ("elenco-completo.json", f"{V}/merge/all.json"),
                     ("kit.json", f"{R}/davicino/kit/kit.json"), ("videos-pagina1.json", f"{V}/prod/gallery/videos.json")):
        put(dst, src=f"{D}/{src}")
    for n, obj in J("registri.json").items():
        put(f"{V2}/{n}", obj=obj)
    for slug, s in specs.items():
        put(f"{V2}/specs/{slug}.json", obj=s)
    for pool, items in pools.items():
        put(f"{V}/prod/photos/{pool}.json" if pool == "Trieste-Salario" else f"{V2}/pics/{pool}.json", obj=items)
    for cid, meta in clips.items():
        put(f"{V2}/yt/{cid}.json", obj=meta)
    if not controllo:
        open(f"{V2}/NO_PAID_MUSIC", "w").write("musica a pagamento sospesa: si riusa la libreria (decisione di Riccardo)\n")
        if not os.path.exists(f"{V2}/order.txt"):
            # coda del lavoratore (runner2.py) vuota: con i 129 reel vecchi in coda li rifarebbe tutti, e senza --voci
            # rigenererebbe le loro voci a pagamento. draft.py ci aggiunge solo le schede nuove.
            open(f"{V2}/order.txt", "w").write("# coda del lavoratore: solo schede nuove (vedi ripristino.py)\n")

    # libreria musicale con i nomi originali
    n_mus = 0
    for k, name in nomi.items():
        if k.startswith("musica:"):
            put(f"{V2}/music/{k[7:]}", src=f"{M}/musica/{name}")
            n_mus += 1

    # per ogni reel: che cosa si può rimettere
    why = collections.defaultdict(list)
    n_img = n_voc = 0
    for slug, s in specs.items():
        for k in refs_of(s):
            pool, i = k.rsplit(":", 1)
            name = nomi.get(f"immagini:{k}")
            if not name or not os.path.exists(f"{M}/immagini/{name}"):    # nomi.json tiene il nome anche delle foto poi escluse
                why[slug].append(f"foto {k}: {esclusi.get('immagini:' + k, 'non nel magazzino')}")
                continue
            if immagini:
                item = next(x for x in pools[pool] if x["id"] == int(i))
                put(P(item["file"]), src=f"{M}/immagini/{name}")
                n_img += 1
        for b in s["beats"]:
            if b.get("clip"):            # gli spezzoni YouTube non si salvano da nessuna parte (diritti e volti)
                why[slug].append(f"spezzone YouTube {b['clip']}: non salvato")
        vname = nomi.get(f"voci:{slug}")
        m = mats.get(slug, {})
        if not vname or not os.path.exists(f"{M}/voci/{vname}"):
            why[slug].append("voce: non nel magazzino")
        elif voci:
            put(f"{V2}/work/{slug}_voice.mp3", src=f"{M}/voci/{vname}")
            mm = {k: (P(v) if isinstance(v, str) and v.startswith("/home/claude") else v) for k, v in m.items()}
            mf = mm.get("music_file", "")
            if mf.endswith("_long.mp3") and not controllo and not os.path.exists(mf):
                base = mf.replace("_long.mp3", ".mp3")
                if os.path.exists(base):
                    sh(["ffmpeg", "-v", "error", "-y", "-i", base, "-i", base, "-filter_complex", "[0:a][1:a]acrossfade=d=4:c1=tri:c2=tri[a]",
                        "-map", "[a]", "-c:a", "libmp3lame", "-b:a", "192k", mf])
            if mf and not controllo and not os.path.exists(mf):
                why[slug].append(f"musica {os.path.basename(mf)}: non trovata")
                for k in ("music_file", "music_prompt", "music_reuse"):
                    mm.pop(k, None)
            put(f"{V2}/material/{slug}.json", obj=mm)
            n_voc += 1
            if parole.get(slug) and mm.get("words_file"):
                put(mm["words_file"], obj=parole[slug])      # tempi originali: scene e sottotitoli cadono come nel reel consegnato
            elif allinea and not controllo:
                open(f"{V2}/work/{slug}.txt", "w").write(s["voice"])
                sh([f"{R}/davicino/stt-venv/bin/python", "-I", f"{R}/davicino/align_words.py", f"{V2}/work/{slug}_voice.mp3",
                    f"{V2}/work/{slug}.txt", mm["words_file"]])

    ok = [s for s in specs if s not in why]
    print(f"{'CONTROLLO (niente scritto)' if controllo else 'RIPRISTINO'} in {R}")
    print(f"  schede {len(specs)} · brani musicali {n_mus} · foto rimesse {n_img} · voci rimesse {n_voc}")
    print(f"  reel rimontabili identici con i soli materiali salvati: {len(ok)} su {len(specs)}")
    cause = collections.Counter(w.split(":")[0].split(" ")[0] + (" (persona)" if "persona" in w else "") for ws in why.values() for w in ws)
    print("  motivi per gli altri:", dict(cause))
    rep = f"{V2}/ripristino_mancanze.json"
    if not controllo:
        json.dump(why, open(rep, "w"), ensure_ascii=False, indent=1)
        print("  dettaglio per reel:", rep)


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["impianto"]:
        impianto(venv="--senza-venv" not in a)
    elif a[:1] == ["dati"] and len(a) >= 3:
        dati(a[1], a[2], immagini="--immagini" in a, voci="--voci" in a, allinea="--allinea" in a, controllo="--controllo" in a)
    else:
        print(__doc__)
