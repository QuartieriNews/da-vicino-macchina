# Macchina «da vicino» · codice, parte 5

Codice del 24 novembre 2026 (aggiornato alle 16:30): i caroselli di racconto (Chi era?, I VIP del quartiere, Scritto qui) rifatti dai testi e dalle immagini dei reel, e il loro innesto nella coda. Le parti precedenti sono in `claude/macchina-da-vicino-codice.md` … `codice-4.md`; il motore delle schede (`caroselli/motore.py`) e i quiz (`caroselli/quiz.py`, `caroselli/fai_quiz.py`) sono nella parte 4.

Uso: `python3 caroselli/racconto.py chi-era <slug>...` (slug come `prati_3`), `python3 caroselli/racconto.py vip <id del reel>...`, `python3 caroselli/racconto.py scritto <id del reel>...`; le schede vanno in `caroselli/out/racconti/<id>/` con `didascalia.txt` e `info.json`. Quiz: righe in `caroselli/dati/una-e-falsa.yaml` o `quizzone.yaml`, poi `cd caroselli; python3 fai_quiz.py <id>`. Per un'uscita fuori dal piano di lancio si scrive nell'`info.json` della cartella `lancio` (es. «Esce mar 15/12 · carosello (settimana 3)»), `lancio_ord` (20261215) e `nota_correzioni`. Poi `python3 innesto/racconti_in_coda.py` mette tutto in coda (idempotente: rifà strisce, schede della coda e caselle del piano). Dati di partenza: `storie/carica34.py` (testi e scene di Chi era? puntate 3 e 4 dal documento `claude/chi-era-codice.md`), `storie/vip/*.json` (dalla pagina dei VIP del 16 novembre, artifact f2a47bbc-0ef8-4a20-ad84-d60799daf15a), `storie/scritto/galleria.html` (pagina «Scritto qui · i reel», artifact 7fa31869-21c0-4476-82d6-99ddd58feaa9). Immagini: prima il magazzino, poi miniature di Wikimedia Commons con il client `codice/wm.py`.

## caroselli/racconto.py

```python
"""Caroselli «racconto» (Chi era?, poi VIP e Scritto qui): copertina, una scheda per passaggio della storia con la sua
immagine, scheda finale con la domanda. Testi = frasi della voce del reel (nessun fatto nuovo), immagini = quelle del reel
prese dal magazzino, credito su ogni immagine e nella didascalia. Schede 1080×1350 fotografate con Chromium (motore.py).

Uso: python3 caroselli/racconto.py chi-era <slug> [...]   (slug delle puntate 3 e 4, es. prati_3)
"""
import base64, contextlib, csv, glob, io, json, os, re, sys, urllib.parse
from PIL import Image, ImageOps
import yaml
sys.path.insert(0, "/home/claude/macchina/caroselli")
import motore
from motore import esc

MAT = "/home/claude/da-vicino-materiali/immagini"
A = yaml.safe_load(open("/home/claude/macchina/dati/account.yaml"))
OUT = "/home/claude/macchina/caroselli/out/racconti"
MAX_STORIA = 7          # schede della storia (più copertina e finale: al massimo 9)


# ---------------------------------------------------------------- immagini
def catalogo(rubrica):
    righe = list(csv.DictReader(open(f"{MAT}/catalogo-{rubrica}.csv")))
    per_titolo = {}
    for r in righe:
        if "commons.wikimedia.org/wiki/" in r["fonte"]:
            t = urllib.parse.unquote(r["fonte"].split("/wiki/")[1]).replace("_", " ")
            per_titolo.setdefault(t, r)
    per_file = {r["file"]: r for r in righe}
    return per_titolo, per_file


def data_uri(path, w, h, pos=(0.5, 0.5), scuro=0.0):
    im = ImageOps.exif_transpose(Image.open(path)).convert("RGB")
    r = max(w / im.width, h / im.height)
    im = im.resize((max(w, round(im.width * r)), max(h, round(im.height * r))), Image.LANCZOS)
    x = int((im.width - w) * pos[0]); y = int((im.height - h) * pos[1])
    im = im.crop((x, y, x + w, y + h))
    if scuro:
        im = Image.blend(im, Image.new("RGB", im.size, (20, 16, 14)), scuro)
    b = io.BytesIO(); im.save(b, "JPEG", quality=86)
    return "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode()


def pulisci_cred(c):
    """«Unknown authorUnknown author» e simili diventano «autore sconosciuto»."""
    c = re.sub(r"(?i)(unknown author\s*)+|autore sconosciuto(\s*autore sconosciuto)*", "autore sconosciuto", c or "").strip()
    c = re.sub(r"sconosciuto\s*\(", "sconosciuto (", c)
    return "autore sconosciuto (pubblico dominio)" if c == "autore sconosciuto" else c


def credito_riga(r, spec=""):
    return pulisci_cred(_credito_riga(r, spec))


def _credito_riga(r, spec=""):
    """«Autore (licenza)» dal catalogo; se manca, dal credito della scheda del reel."""
    if r:
        aut = re.sub(r"\s+", " ", r.get("autore") or "").strip(); lic = (r.get("licenza") or "").strip()
        if aut.lower().startswith("unknown") or aut.lower().startswith("sconosciuto"):
            aut = "autore sconosciuto"
        if aut == "autore sconosciuto" and lic.lower() in ("public domain", "pubblico dominio", "pd"):
            return "autore sconosciuto (pubblico dominio)"
        if "openstreetmap" in (aut + lic + r.get("fonte", "")).lower():
            return "mappa © OpenStreetMap"
        if aut and lic:
            return aut if lic.lower() in ("public domain", "pubblico dominio", "pd") else f"{aut} ({lic})"
    if spec:
        if "OpenStreetMap" in spec:
            return "mappa © OpenStreetMap"
        p = [x.strip() for x in spec.split("·")]
        who = re.sub(r"^Foto ", "", p[0]); lic = p[-1] if len(p) > 1 else ""
        return who if lic in ("", "pubblico dominio") else f"{who} ({lic})"
    return ""


# ---------------------------------------------------------------- testo
def frasi(testo):
    """Frasi della voce con la loro posizione (senza spezzare «Umberto D.», «a.C.», «G. B. Piranesi»)."""
    spans = []
    for m in re.finditer(r"[^.?!]+(?:[.?!]+[»\"]?|$)", testo):
        if not m.group(0).strip():
            continue
        a = m.start() + len(m.group(0)) - len(m.group(0).lstrip()); b = m.end()
        prev = testo[spans[-1][0]:spans[-1][1]].rstrip() if spans else ""
        nuovo = testo[a:b].strip()
        if spans and (re.search(r"(?:^|[\s(])[A-Za-z]\.$", prev) or nuovo[:1].islower() or nuovo[:1] in ",;:"):
            spans[-1] = (spans[-1][0], b)
        else:
            spans.append((a, b))
    return [(a, testo[a:b].strip()) for a, b in spans]


def apertura_quartiere(testo, acc):
    """Regola dei nomi: per i sette account, «quartiere <Nome>» alla prima menzione."""
    a = A[acc]
    if not a.get("con_quartiere"):
        return testo
    nome = a["nome"] if acc != "trieste-salario" else None
    if acc == "trieste-salario":
        # dati/account.yaml: apertura «quartieri Trieste e Salario»
        t2 = re.sub(r"^(Al|Nel) Trieste\b", "Nei quartieri Trieste e Salario", testo, count=1)
        if t2 == testo:
            t2 = re.sub(r"\bdal Trieste\b", "dai quartieri Trieste e Salario", testo, count=1)
        if t2 == testo:
            t2 = re.sub(r"\bnel quartiere Trieste\b", "nei quartieri Trieste e Salario", testo, count=1)
        return t2
    for pre, nuovo in ((f"A {nome}", f"Nel quartiere {nome}"), (f"All'{nome}", f"Nel quartiere {nome}"),
                       (f"Al {nome}", f"Nel quartiere {nome}"), (f"dal {nome}", f"dal quartiere {nome}"),
                       (f"a {nome}", f"nel quartiere {nome}")):
        m = re.search(r"(?<![\w'])" + re.escape(pre) + r"\b", testo)
        if m and m.start() < 160:
            return testo[:m.start()] + nuovo + testo[m.end():]
    return testo


# ---------------------------------------------------------------- stile
CSS = """
.s .body{left:0;right:0;top:0;bottom:0}
.s.dark .top,.s.ph-s .top{color:#fff;text-shadow:0 2px 10px rgba(0,0,0,.6)}
.s.ph-s .top .dot{box-shadow:0 0 0 3px rgba(255,255,255,.8)}
.cov{position:absolute;inset:0}
.cov .ph{position:absolute;inset:0;background-size:cover;background-position:center}
.cov .grad{position:absolute;inset:0;background:linear-gradient(180deg,rgba(20,16,14,.55) 0%,rgba(20,16,14,.05) 30%,rgba(20,16,14,.15) 55%,rgba(20,16,14,.88) 100%)}
.s.dark .top,.s.dark .n{color:#fff}
.plate{position:absolute;left:110px;right:110px;top:250px;background:linear-gradient(135deg,#FBFAF6,#E9E4DA 60%,#F7F4EE);border-radius:14px;
  padding:26px 30px 30px;box-shadow:0 26px 60px rgba(0,0,0,.45), inset 0 0 0 4px #CFC7B8, inset 0 0 0 12px #FBFAF6, inset 0 0 0 15px #2B2622;text-align:center;color:#2B2622}
.plate .spqr{font:600 30px/1 Cardo;letter-spacing:.32em}
.plate .k{font:600 40px/1.1 Cardo;letter-spacing:.12em;text-transform:uppercase;margin-top:16px}
.plate .nm{font:700 92px/1.02 Cardo;letter-spacing:.03em;text-transform:uppercase;margin-top:6px}
.plate .mun{font:600 26px/1 Inter;letter-spacing:.2em;text-transform:uppercase;margin-top:20px;color:#6B6155}
.hook{position:absolute;left:64px;right:64px;bottom:150px;color:#fff}
.hook .kk{font:700 26px Inter;letter-spacing:.2em;text-transform:uppercase;color:var(--acc2);margin-bottom:18px}
.hook h1{font:700 74px/1.06 Cardo;text-shadow:0 4px 24px rgba(0,0,0,.5)}
.hook .q{margin-top:22px;font:600 40px Inter;display:inline-block;background:var(--acc);padding:12px 26px;border-radius:999px}
.st{position:absolute;inset:0}
.st .ph{position:absolute;left:0;right:0;top:0;height:780px;background-size:cover;background-position:center}
.st .cap{position:absolute;left:64px;top:690px;max-width:900px;background:var(--acc);color:#fff;font:700 30px/1.2 Inter;padding:14px 24px;border-radius:12px;box-shadow:0 10px 26px rgba(0,0,0,.25)}
.st .cr{position:absolute;right:20px;top:748px;font:500 16px Inter;color:#fff;background:rgba(0,0,0,.45);padding:4px 10px;border-radius:6px;max-width:700px;text-align:right}
.st .tx{position:absolute;left:64px;right:64px;top:820px;bottom:140px;display:flex;align-items:center}
.st .tx p{font:500 50px/1.3 'Crimson Text',Cardo,serif;color:var(--ink)}
.st .tx p b{font-weight:700;color:var(--acc)}
.dt{position:absolute;inset:0;background:var(--acc);color:#fff}
.dt{display:flex;flex-direction:column;justify-content:center;padding:150px 64px 170px}
.dt .big{font:400 150px/.95 Anton;letter-spacing:.01em;text-transform:uppercase}
.dt .sm{margin-top:28px;font:700 46px/1.15 Inter;opacity:.92}
.dt .tx{margin-top:56px}
.dt .tx p{font:500 46px/1.32 'Crimson Text',Cardo,serif}
.dt.tt .tx{margin-top:0}.dt.tt .tx p{font:600 60px/1.25 'Crimson Text',Cardo,serif}
.s.dt-s .top,.s.dt-s .n{color:#fff}
.s.dt-s .bar{background:rgba(255,255,255,.3)} .s.dt-s .bar i{background:#fff}
.s.dt-s .arr{background:#fff} .s.dt-s .arr svg path{stroke:var(--acc)}
.fin .ph{position:absolute;left:0;right:0;top:0;height:640px;background-size:cover;background-position:center}
.fin .chip{position:absolute;left:64px;top:560px;background:#fff;color:var(--ink);font:700 28px Inter;padding:12px 22px;border-radius:999px;box-shadow:0 8px 20px rgba(0,0,0,.2)}
.fin .q{position:absolute;left:64px;right:64px;top:690px;font:700 66px/1.08 Cardo;color:var(--ink)}
.fin .call{position:absolute;left:64px;right:64px;top:930px;font:600 34px/1.3 Inter}
.fin .call b{color:var(--acc)}
.fin .cred{position:absolute;left:64px;right:64px;top:1040px;font:500 18px/1.38 Inter;color:var(--muted)}
"""
PALETTE = {"bg": "#F4F0E8", "ink": "#1E1A17", "line": "#DDD4C6", "muted": "#6E655B"}


def pagina_foto(uri, pos="center"):
    return f'<div class="ph" style="background-image:url({uri});background-position:{pos}"></div>'


def testo_html(t, evidenzia=None):
    t = esc(t)
    if evidenzia:
        t = t.replace(esc(evidenzia), f"<b>{esc(evidenzia)}</b>", 1)
    return t


# ---------------------------------------------------------------- Chi era?
# Correzioni dei «fatti da verificare» segnalati dai revisori sul reel (24 novembre): valgono per il carosello.
CORREZIONI_TESTO = {
    "trieste_3": [("È una delle immagini della Natività più antiche che conosciamo.",
                   "È considerata la più antica immagine della Madonna con il Bambino che conosciamo.")],
    "garbatella_3": [("È la più antica scritta che conosciamo in volgare, l'antenato dell'italiano.",
                      "È una delle più antiche scritte in volgare che conosciamo, l'antenato dell'italiano.")],
    "monteverde_4": [("Il 3 giugno 1849 muore sotto il fuoco nemico, sul Gianicolo, quasi nelle stesse ore in cui a Villa Corsini cade un altro varesino, Enrico Dandolo.",
                      "Il 3 giugno 1849 muore sul Gianicolo, nella battaglia per il Casino dei Quattro Venti di Villa Corsini. Quasi nelle stesse ore, lì, cade un altro varesino, Enrico Dandolo.")],
    "cassia_4": [("Muore nel 326.", "Nel 326 muore, fatta uccidere, secondo le fonti antiche, dallo stesso Costantino.")],
}


def chi_era(slug):
    with contextlib.redirect_stdout(io.StringIO()):
        g = {}
        exec(open("/home/claude/macchina/storie/carica34.py").read(), g)
    T3, HOOK, ASK, FONTI, V34, STREET = g["T3"], g["HOOK"], g["ASK"], g["FONTI"], g["V34"], g["STREET"]
    acc = {"trieste": "trieste-salario", "torreangela": "torre-angela"}.get(slug.split("_")[0], slug.split("_")[0])
    n = slug.split("_")[1]
    v = V34[slug]
    per_titolo, per_file = catalogo("chi-era")

    def file_di(sp):
        if sp.get("img"):
            t = sp["img"] if sp["img"].startswith("File:") else "File:" + sp["img"]
            r = per_titolo.get(t)
            return (f"{MAT}/{r['file']}", r) if r else (None, None)
        if sp.get("file"):
            nome = "chi-era-mappa-" + os.path.basename(sp["file"])
            if os.path.exists(f"{MAT}/{nome}"):
                return f"{MAT}/{nome}", per_file.get(nome)
        return None, None

    testo = re.sub(r"\s+", " ", T3[slug]).strip()
    for vecchio, nuovo in CORREZIONI_TESTO.get(slug, []):
        assert vecchio in testo, (slug, vecchio)
        testo = testo.replace(vecchio, nuovo)
    i_ma = testo.find("Ma chi")
    intro = apertura_quartiere(testo[:i_ma].strip(), acc)
    corpo = testo[i_ma:]
    fr = frasi(testo)
    k_ma = max(j for j, (q, _) in enumerate(fr) if q <= i_ma)      # la frase «Ma chi era?»
    k_fine = len(fr) - 1                                           # l'ultima frase è la domanda: va nella scheda finale
    scene = [sp for sp in v["scenes"] if sp.get("type") != "plaque"]
    inizi, da = [], fr[k_ma + 1][0] if k_ma + 1 < len(fr) else i_ma
    for sp in scene:
        p = testo.find(sp["cue"], da)
        if p < 0:
            p = testo.find(sp["cue"])
        k = max(j for j, (q, _) in enumerate(fr) if q <= p) if p >= 0 else (inizi[-1] if inizi else k_ma + 1)
        k = min(max(k, k_ma + 1), k_fine - 1)
        inizi.append(k)
        da = max(da, p if p >= 0 else da)
    inizi[0] = k_ma + 1
    gruppi = []
    for j, sp in enumerate(scene):
        a = inizi[j]
        if gruppi and a <= gruppi[-1]["a"]:
            gruppi[-1]["altre"].append(sp); continue
        gruppi.append({"sp": sp, "a": a, "b": k_fine, "altre": []})
    for j in range(len(gruppi) - 1):
        gruppi[j]["b"] = gruppi[j + 1]["a"]
    gruppi = [x for x in gruppi if x["b"] > x["a"]]
    # al massimo MAX_STORIA schede: si uniscono i gruppi più corti con il precedente
    while len(gruppi) > MAX_STORIA:
        lung = [sum(len(fr[k][1]) for k in range(x["a"], x["b"])) for x in gruppi]
        j = min(range(1, len(gruppi)), key=lambda j: lung[j] + lung[j - 1])
        prev, cur = gruppi[j - 1], gruppi[j]
        prev["altre"] += [cur["sp"]] + cur["altre"]; prev["b"] = cur["b"]; gruppi.pop(j)
    # immagini: nessuna ripetuta; se manca, un'altra scena dello stesso gruppo, altrimenti scheda di solo testo
    usate = {file_di(v["hook3"])[0], file_di(v["closing"])[0]}
    for x in gruppi:
        cand = [x["sp"]] + x["altre"]
        scelta = next((c for c in cand if c.get("type") == "date"), None) if x["sp"].get("type") == "date" else None
        if not scelta:
            scelta = next((c for c in cand if c.get("type") != "date" and file_di(c)[0] and file_di(c)[0] not in usate), None)
        if not scelta:
            scelta = next((c for c in cand if c.get("type") == "date"), None) or {"type": "testo"}
        x["sp"] = scelta
        if scelta.get("type") not in ("date", "testo"):
            usate.add(file_di(scelta)[0])

    acc2 = "#F2C14E"
    schede, classi, crediti = [], {}, []
    hook_f, hook_r = file_di(v["hook3"])
    kind, nome = STREET[slug]
    mun = f"{A[acc]['apertura'] if A[acc].get('con_quartiere') else A[acc]['nome']} · Municipio {A[acc]['municipio']}"
    cov = (f'<div class="cov">{pagina_foto(data_uri(hook_f, 1080, 1350, scuro=0.1)) if hook_f else ""}<div class="grad"></div>'
           f'<div class="plate"><div class="spqr">S·P·Q·R</div><div class="k">{esc(kind)}</div><div class="nm">{esc(nome)}</div>'
           f'<div class="mun">{esc(mun)}</div></div>'
           f'<div class="hook"><div class="kk">Chi era?</div><h1>{esc(" ".join(HOOK[slug]))}</h1><div class="q">Ma chi era? Scorri →</div></div></div>')
    schede.append(cov); classi[0] = "dark"
    if hook_f:
        crediti.append(credito_riga(hook_r, v["hook3"].get("credit", "")))
    for x in gruppi:
        t = " ".join(fr[k][1] for k in range(x["a"], x["b"]))
        if x is gruppi[0]:
            t = intro + " " + t
        sp = x["sp"]
        if sp["type"] == "testo":
            schede.append(f'<div class="dt tt"><div class="tx"><p>{esc(t)}</p></div></div>')
            classi[len(schede) - 1] = "dt-s"
            continue
        if sp["type"] == "date":
            schede.append(f'<div class="dt"><div class="big">{esc(sp["big"])}</div><div class="sm">{esc(" ".join(sp["small"]))}</div>'
                          f'<div class="tx"><p>{esc(t)}</p></div></div>')
            classi[len(schede) - 1] = "dt-s"
            continue
        f, r = file_di(sp)
        cr = credito_riga(r, sp.get("credit", "")) if f else ""
        if cr and cr not in crediti:
            crediti.append(cr)
        cap = (sp.get("chip") or {}).get("text") or ((sp.get("namecard") or {}).get("title", "") + (" · " + sp["namecard"]["sub"] if sp.get("namecard") else ""))
        ph = pagina_foto(data_uri(f, 1080, 780)) if f else '<div class="ph" style="background:var(--acc)"></div>'
        classi[len(schede)] = "ph-s"
        schede.append(f'<div class="st">{ph}{f"<div class=cap>{esc(cap)}</div>" if cap else ""}'
                      f'{f"<div class=cr>{esc(cr)}</div>" if cr else ""}<div class="tx"><p>{testo_html(t)}</p></div></div>')
    cl = v["closing"]
    cf, crr = file_di(cl)
    if cf:
        c = credito_riga(crr, cl.get("credit", ""))
        if c and c not in crediti:
            crediti.append(c)
    domanda = " ".join(ASK[slug])
    if cf:
        classi[len(schede)] = "ph-s"
    fin = (f'<div class="fin">{pagina_foto(data_uri(cf, 1080, 640)) if cf else ""}'
           f'{f"<div class=chip>{esc(cl[chr(99)+chr(104)+chr(105)+chr(112)])}</div>" if cl.get("chip") else ""}'
           f'<div class="q">{esc(domanda)}</div>'
           f'<div class="call">Scrivilo nei commenti. Salva il carosello e segui <b>{esc(A[acc]["nome"])} da vicino</b>.</div>'
           f'<div class="cred">Immagini: {esc("; ".join(c for c in crediti if c))}.</div></div>')
    schede.append(fin)
    colore = COLORI.get(acc, "#8C2F1B")
    pal = dict(PALETTE, acc=colore, acc2=acc2)
    rid = f"chi-era-{acc}-{n}"
    out = motore.rendi(schede, CSS, f"{OUT}/{rid}", "Chi era?", A[acc]["nome"], pal, classi)
    fonti = sorted(set(re.findall(r"voc[ei] ([^(]+?) \(data/wiki", FONTI.get(slug, ""))))
    fonti = [x.strip().strip("«»") for f in fonti for x in re.split(r" e (?=[A-Z])", f)]
    tag = "#" + re.sub(r"[^A-Za-z]", "", A[acc]["nome"]) + "davicino"
    did = (f"Chi era? {kind} {nome}, {A[acc]['apertura'] if A[acc].get('con_quartiere') else A[acc]['nome']}.\n\n"
           f"{intro} Scorri per scoprirlo.\n\n{domanda} Scrivilo nei commenti.\n\n"
           f"Fonti: Wikipedia ({'; '.join(fonti)}); OpenStreetMap.\nImmagini: {'; '.join(c for c in crediti if c)}.\n\n"
           f"{tag.lower()} #chiera #roma #storiadiroma")
    open(f"{OUT}/{rid}/didascalia.txt", "w").write(did)
    json.dump({"id": rid, "slug": slug, "schede": len(out), "crediti": crediti, "intro": intro}, open(f"{OUT}/{rid}/info.json", "w"),
              ensure_ascii=False, indent=1)
    return rid, out


def colori():
    try:
        C = json.load(open("/home/claude/macchina/coda/coda.json"))
        d = {}
        for i in C:
            if i.get("colore") and i.get("account"):
                d.setdefault(i["account"], i["colore"])
        return d
    except Exception:
        return {}


COLORI = colori()



# ---------------------------------------------------------------- I VIP del quartiere
VIPD = "/home/claude/macchina/storie/vip"


def vip_immagine(pic, pics, cat_vip):
    """«nome:id» -> (file locale, riga di credito). Prima il magazzino, poi una miniatura da Commons (client wm, regole del progetto)."""
    import urllib.parse as up
    nome, n = pic.split(":")
    e = next((x for x in pics.get(nome, []) if str(x.get("id")) == n), None)
    if not e:
        return None, ""
    cr = f"{e.get('artist') or 'autore su Commons'} ({e.get('license')})" if e.get("license") and "public" not in e.get("license", "").lower() else (e.get("artist") or "")
    cr = pulisci_cred(re.sub(r"<[^>]+>", "", cr).strip())
    pagina = up.unquote(e.get("page") or "").replace(" ", "_")
    r = cat_vip.get(pagina)
    if r:
        return f"{MAT}/{r['file']}", credito_riga(r) or cr
    dest = f"{VIPD}/img/{nome}_{n}.jpg"
    if os.path.exists(dest):
        return dest, cr
    w = e.get("w") or 0
    larg = next((x for x in (1280, 960, 640) if x < w), None)
    if not larg or not e.get("title"):
        return None, ""
    sys.path.insert(0, "/home/claude/macchina/codice")
    import wm
    q = wm.API + "?" + up.urlencode({"action": "query", "titles": e["title"], "prop": "imageinfo", "iiprop": "url", "iiurlwidth": larg, "format": "json"})
    try:
        pg = next(iter(wm.get(q)["query"]["pages"].values()))
        url = pg["imageinfo"][0]["thumburl"]
        os.makedirs(f"{VIPD}/img", exist_ok=True)
        b = wm.get(url, raw=True)
        open(dest, "wb").write(b)
        Image.open(dest).verify()
        return dest, cr
    except Exception as ex:
        print("   immagine non scaricata:", e.get("title"), ex, flush=True)
        return None, ""


def cue_pos(testo, cue, da=0):
    if isinstance(cue, list):
        parola, n = cue
        pos = -1
        for _ in range(n):
            pos = testo.find(parola, pos + 1)
            if pos < 0:
                return -1
        return pos
    return testo.find(cue, da)


def vip(rid):
    S = json.load(open(f"{VIPD}/specs.json"))[rid]
    pics = json.load(open(f"{VIPD}/pics.json"))
    tutti = {x["slug"]: x for x in json.load(open(f"{VIPD}/tutti.json"))}
    import urllib.parse as up
    cat_vip = {}
    for f in glob.glob(f"{MAT}/catalogo-*.csv"):
        for r in csv.DictReader(open(f)):
            if "commons.wikimedia.org" in r["fonte"]:
                cat_vip.setdefault(up.unquote(r["fonte"]).replace(" ", "_"), r)
    acc = acc_di(rid)
    testo = re.sub(r"\s+", " ", S["voice"]).strip()
    fr = frasi(testo)
    beats = S["beats"]
    # posizione di ogni battuta nel testo (la prima senza appiglio parte da zero)
    pos, da = [], 0
    for b in beats:
        p = 0 if not b.get("cue") else cue_pos(testo, b["cue"], da)
        if p < 0:
            p = da
        pos.append(p); da = max(da, p)
    k_of = lambda p: max(j for j, (q, _) in enumerate(fr) if q <= p)
    inizi = [k_of(p) for p in pos]
    k_fine = len(fr) - 1
    gruppi = []
    for b, k in zip(beats, inizi):
        if gruppi and k <= gruppi[-1]["a"]:
            gruppi[-1]["altre"].append(b); continue
        gruppi.append({"sp": b, "a": k, "b": k_fine, "altre": []})
    for j in range(len(gruppi) - 1):
        gruppi[j]["b"] = gruppi[j + 1]["a"]
    gruppi = [x for x in gruppi if x["b"] > x["a"]]
    while len(gruppi) > 6:
        lung = [sum(len(fr[k][1]) for k in range(x["a"], x["b"])) for x in gruppi]
        j = min(range(1, len(gruppi)), key=lambda j: lung[j] + lung[j - 1])
        prev, cur = gruppi[j - 1], gruppi[j]
        prev["altre"] += [cur["sp"]] + cur["altre"]; prev["b"] = cur["b"]; gruppi.pop(j)
    usate, crediti, schede, classi = set(), [], [], {}

    def img_di(b):
        if b.get("pic"):
            f, cr = vip_immagine(b["pic"], pics, cat_vip)
            return f, cr
        return None, ""
    # copertina: la prima foto
    prima = next((b for b in beats if b.get("pic") and img_di(b)[0]), None)
    cf, ccr = img_di(prima) if prima else (None, "")
    if cf:
        usate.add(cf); crediti.append(ccr)
    hook = S.get("hook", {}).get("text") or S["sub"]
    a = A[acc]
    if a.get("con_quartiere"):
        for nm in [a["nome"]] + (["Trieste", "Salario"] if acc == "trieste-salario" else []):
            if hook.startswith(nm) and not hook.lower().startswith("quartier"):
                hook = "Quartiere " + hook; break
    schede.append(f'<div class="cov">{pagina_foto(data_uri(cf, 1080, 1350, scuro=0.12)) if cf else ""}<div class="grad"></div>'
                  f'<div class="vipq">?</div>'
                  f'<div class="hook"><div class="kk">I VIP del quartiere</div><h1>{esc(hook)}</h1><div class="q">Chi è? Scorri →</div></div></div>')
    classi[0] = "dark"
    # scheda del nome con il timbro
    schede.append(f'<div class="dt vipn"><div class="stamp">VIP · {esc(a["nome"])}</div><div class="big">{esc(S["display_name"])}</div>'
                  f'<div class="sm">{esc(S["sub"])}</div></div>')
    classi[1] = "dt-s"
    for x in gruppi:
        t = " ".join(fr[k][1] for k in range(x["a"], x["b"]))
        cand = [x["sp"]] + x["altre"]
        foto = next((b for b in cand if b.get("kind") in ("photo", "print") and img_di(b)[0] and img_di(b)[0] not in usate), None)
        if foto:
            f, cr = img_di(foto); usate.add(f)
            if cr and cr not in crediti:
                crediti.append(cr)
            cap = foto.get("tag") or foto.get("caption") or ""
            classi[len(schede)] = "ph-s"
            schede.append(f'<div class="st">{pagina_foto(data_uri(f, 1080, 780))}{f"<div class=cap>{esc(cap)}</div>" if cap else ""}'
                          f'{f"<div class=cr>{esc(cr)}</div>" if cr else ""}<div class="tx"><p>{esc(t)}</p></div></div>')
            continue
        b = next((b for b in cand if b.get("kind") in ("kinetic", "counter", "icon", "quote")), None)
        big, sm = "", ""
        if b and b["kind"] == "kinetic":
            big = " · ".join(l["text"] for l in b.get("lines", [])[:2])
        elif b and b["kind"] == "counter":
            big = f"{b['to']:,}".replace(",", "."); sm = b.get("below", "")
        elif b and b["kind"] == "icon":
            big, sm = b.get("text", ""), b.get("small", "")
        elif b and b["kind"] == "quote":
            sm = b.get("text", "")
        cls = ("dt lungo" if len(big) > 16 else "dt") if big else "dt tt"
        schede.append(f'<div class="{cls}">{f"<div class=big>{esc(big)}</div>" if big else ""}{f"<div class=sm>{esc(sm)}</div>" if sm and big else ""}'
                      f'<div class="tx"><p>{esc(t)}</p></div></div>')
        classi[len(schede) - 1] = "dt-s"
    fine = fr[k_fine][1]
    schede.append(f'<div class="fin"><div class="q" style="top:300px">{esc(fine)}</div>'
                  f'<div class="call" style="top:auto;bottom:330px">Lo conoscevi? Scrivilo nei commenti. Salva il carosello e segui <b>{esc(a["nome"])} da vicino</b>.</div>'
                  f'<div class="cred" style="top:auto;bottom:170px">Immagini: {esc("; ".join(c for c in crediti if c))}.</div></div>')
    pal = dict(PALETTE, acc=COLORI.get(acc, "#8C2F1B"), acc2="#F2C14E")
    out = motore.rendi(schede, CSS + VIP_CSS, f"{OUT}/{rid}", "I VIP del quartiere", a["nome"], pal, classi)
    cap = tutti.get(rid, {}).get("caption") or S.get("caption", "")
    cap = cap.replace("Voce sintetica, musica e montaggio realizzati con l'IA da fonti aperte.", "Carosello realizzato con l'IA da fonti aperte, dal reel della rubrica.")
    cap = cap.replace("Il video contiene foto", "Il carosello contiene foto")
    cap = re.sub(r"Mappa del mondo: Natural Earth\. ?", "", cap)
    open(f"{OUT}/{rid}/didascalia.txt", "w").write(cap)
    json.dump({"id": rid, "rubrica": "vip-del-quartiere", "schede": len(out), "crediti": crediti,
               "titolo": f"I VIP del quartiere · {S['display_name']}",
               "nota": "Testi della voce del reel e immagini del reel (scheda dei VIP del 16 novembre); didascalia del reel con il credito adattato al carosello."},
              open(f"{OUT}/{rid}/info.json", "w"), ensure_ascii=False, indent=1)
    return rid, out


VIP_CSS = """
.vipq{position:absolute;right:70px;top:150px;font:400 330px/1 Anton;color:var(--acc2);text-shadow:0 10px 40px rgba(0,0,0,.5)}
.dt.vipn .big{font-size:120px}
.dt.lungo .big{font-size:104px;line-height:1}
.dt.vipn .stamp{align-self:flex-start;transform:rotate(-8deg);border:7px solid #fff;border-radius:16px;padding:10px 22px 4px;font:400 54px/1 Anton;
  letter-spacing:.08em;text-transform:uppercase;margin-bottom:60px;opacity:.95}
"""


def acc_di(id_):
    for a in sorted(A, key=len, reverse=True):
        if f"-{a}-" in id_:
            return a
    if "-trieste-" in id_:
        return "trieste-salario"




# ---------------------------------------------------------------- Scritto qui
SQD = "/home/claude/macchina/storie/scritto"
SQ_CSS = """
.s.libro{--bg:#F3ECDD}
.pg{position:absolute;inset:0;padding:170px 80px 170px;display:flex;flex-direction:column;justify-content:center}
.pg .kick{font:700 24px Inter;letter-spacing:.2em;text-transform:uppercase;color:var(--acc);margin-bottom:30px}
.pg .big{font:600 76px/1.08 'Crimson Text',Cardo,serif;color:var(--ink)}
.pg .open{margin-top:44px;font:italic 500 46px/1.25 'Crimson Text',Cardo,serif;color:var(--muted)}
.pg p.sqt{font:500 50px/1.34 'Crimson Text',Cardo,serif;color:var(--ink);text-indent:1.2em}
.pg p.sqt:first-letter{font-size:1.5em;color:var(--acc);font-weight:700}
.ph2{position:absolute;left:70px;right:70px;top:150px;height:560px;background-size:cover;background-position:center;border:14px solid #fff;
  box-shadow:0 18px 40px rgba(0,0,0,.25);transform:rotate(-1.2deg)}
.ph2+.cr2{position:absolute;right:80px;top:730px;font:500 17px Inter;color:var(--muted)}
.pg.conf{justify-content:flex-start;padding-top:790px}
.book3{position:relative;width:460px;height:560px;margin:0 auto;border-radius:8px 18px 18px 8px;background:var(--acc);color:#fff;flex:none;
  box-shadow:inset 22px 0 0 rgba(0,0,0,.18),0 30px 60px rgba(0,0,0,.3);padding:60px 44px;display:flex;flex-direction:column;justify-content:space-between}
.book3 .g{font:700 22px Inter;letter-spacing:.2em;text-transform:uppercase;opacity:.85}
.book3 .t{font:700 54px/1.05 Cardo}
.book3 .a{font:600 34px Inter}
.book3 .p{font:500 24px Inter;opacity:.85}
.book3:after{content:"";position:absolute;right:70px;top:-10px;width:40px;height:130px;background:#F2C14E;clip-path:polygon(0 0,100% 0,100% 100%,50% 82%,0 100%)}
.dove{margin-top:40px;font:500 34px/1.3 'Crimson Text',Cardo,serif;color:var(--ink)}
"""


def scritto(rid):
    import html as H
    h = open(f"{SQD}/galleria.html").read()
    acc = acc_di(rid)
    m = re.match(r"scritto-qui-(?:[a-z-]+?)-(\d+)-(.+)$", rid)
    n, slug = int(m.group(1)), m.group(2)
    accg = "trieste" if acc == "trieste-salario" else acc
    art_id = f"r-{accg}-{n}-{slug}"
    i = h.index(f'id="{art_id}"'); j = h.find('<article', i + 10); art = h[i:j if j > 0 else None]
    g = lambda pat: H.unescape(re.search(pat, art, re.S).group(1).strip()) if re.search(pat, art, re.S) else ""
    libro = {"genere": g(r'class="genre">(.*?)<'), "titolo": g(r'class="title">(.*?)<'), "autore": g(r'class="author">(.*?)<'), "ed": g(r'class="pub">(.*?)<')}
    apre = g(r"<dt>Si apre con</dt><dd>(.*?)</dd>")
    cap = g(r'<pre id="cap-[^"]+">(.*?)</pre>')
    righe = cap.split("\n")
    luogo = apertura_quartiere(righe[0].strip(), acc)
    par = [r for r in cap.split("\n\n")]
    storia = par[1].strip()
    i_lib = next(k for k, p in enumerate(par) if p.startswith("Questa storia è in un libro"))
    blocco_libro = par[i_lib]
    md = re.search(r"Dove lo dice il libro: (.*)", blocco_libro)
    dove = md.group(1).strip() if md else ""
    domanda = next((p for p in par if p.strip().startswith("E tu") or p.strip().startswith("E voi")), "").replace(" Scrivilo nei commenti.", "").strip()
    fr = [t for _, t in frasi(storia)]
    # tre pagine di racconto, di lunghezza simile
    tot = sum(len(t) for t in fr); pag, cur, acc_len = [], [], 0
    for t in fr:
        cur.append(t); acc_len += len(t)
        if acc_len >= tot / 3 * (len(pag) + 1) and len(pag) < 2:
            pag.append(" ".join(cur)); cur = []
    if cur:
        pag.append(" ".join(cur))
    # immagini del magazzino per il posto della storia
    cat = list(csv.DictReader(open(f"{MAT}/catalogo-scritto-qui.csv")))
    parole = set(w for w in re.findall(r"[a-zà-ù]{4,}", (righe[0] + " " + storia).lower()) if w not in ("della", "dello", "delle", "sono", "come", "dove", "quando", "anche"))
    cred_reel = next((l for l in righe if l.startswith("Immagini:")), "").lower()
    def nome_aut(r):
        x = re.sub(r"\s+", " ", r.get("autore") or "").strip()
        return "autore sconosciuto" if x.lower().startswith("unknown") or x.lower().startswith("sconosciuto") else x
    cand = []
    for k, r in enumerate(cat):
        if not (r["file"].startswith(f"scritto-qui-{accg}-") or r["file"].startswith(f"scritto-qui-{acc}-")):
            continue
        au = nome_aut(r).lower()
        if not au or au not in cred_reel or not os.path.exists(f"{MAT}/{r['file']}"):
            continue
        ws = set(re.findall(r"[a-zà-ù]{4,}", (r["file"] + " " + r["soggetto"]).lower().replace("-", " ")))
        cand.append((-len(ws & parole), k, r))
    cand.sort(key=lambda x: (x[0], x[1]))
    foto, aut_visti = [], {}
    for sc, k, r in cand:
        au = nome_aut(r)
        if aut_visti.get(au, 0) >= 2:
            continue
        foto.append(r); aut_visti[au] = aut_visti.get(au, 0) + 1
        if len(foto) == 4:
            break
    a = A[acc]
    schede, classi, crediti = [], {}, []
    cov_f = foto[0] if foto else None
    schede.append(f'<div class="cov">{pagina_foto(data_uri(f"{MAT}/{cov_f[chr(102)+chr(105)+chr(108)+chr(101)]}", 1080, 1350, scuro=0.15)) if cov_f else ""}<div class="grad"></div>'
                  f'<div class="hook"><div class="kk">Scritto qui</div><h1>{esc(luogo)}</h1>'
                  f'<div class="q">«{esc(apre)}» Scorri →</div></div></div>')
    classi[0] = "dark"
    if cov_f:
        crediti.append(credito_riga(cov_f))
    for k, t in enumerate(pag):
        f = foto[k + 1] if k + 1 < len(foto) else None
        if f:
            c = credito_riga(f)
            if c and c not in crediti:
                crediti.append(c)
            schede.append(f'<div class="ph2" style="background-image:url({data_uri(f"{MAT}/{f[chr(102)+chr(105)+chr(108)+chr(101)]}", 1000, 540)})"></div>'
                          f'<div class="cr2">{esc(c)}</div><div class="pg conf"><p class="sqt">{esc(t)}</p></div>')
        else:
            schede.append(f'<div class="pg"><p class="sqt">{esc(t)}</p></div>')
        classi[len(schede) - 1] = "libro"
    schede.append(f'<div class="pg"><div class="kick">Questa storia è in un libro</div><div class="book3"><div class="g">{esc(libro["genere"])}</div>'
                  f'<div class="t">{esc(libro["titolo"])}</div><div><div class="a">{esc(libro["autore"])}</div><div class="p">{esc(libro["ed"])}</div></div></div>'
                  f'<div class="dove">{esc(dove.replace("Dove lo dice il libro: ", ""))}</div></div>')
    classi[len(schede) - 1] = "libro"
    schede.append(f'<div class="fin"><div class="q" style="top:260px">{esc(domanda)}</div>'
                  f'<div class="call" style="top:560px">Scrivilo nei commenti. Cercalo in libreria o nelle Biblioteche di Roma, e segui <b>{esc(a["nome"])} da vicino</b>.</div>'
                  f'<div class="cred" style="top:auto;bottom:170px">Raccontato con parole nostre, senza citazioni dal libro.'
                  f'{(" Immagini: " + esc("; ".join(crediti)) + ".") if crediti else ""}</div></div>')
    pal = dict(PALETTE, acc=COLORI.get(acc, "#8C2F1B"), acc2="#F2C14E")
    out = motore.rendi(schede, CSS + SQ_CSS, f"{OUT}/{rid}", "Scritto qui", a["nome"], pal, classi)
    did = cap.replace(righe[0], luogo, 1)
    did = re.sub(r"Voce e musica realizzate con l'IA\.[^\n]*", "Carosello realizzato con l'IA dal reel della rubrica.", did)
    did = re.sub(r"Immagini: [^\n]*", ("Immagini: " + "; ".join(crediti) + ".") if crediti else "", did)
    open(f"{OUT}/{rid}/didascalia.txt", "w").write(did)
    json.dump({"id": rid, "rubrica": "scritto-qui", "schede": len(out), "crediti": crediti, "titolo": f"Scritto qui · {libro['titolo']}: {luogo.rstrip('.')}",
               "nota": "Testi della didascalia del reel (racconto con parole nostre), libro e domanda del reel; foto del posto dal magazzino."},
              open(f"{OUT}/{rid}/info.json", "w"), ensure_ascii=False, indent=1)
    return rid, out


if __name__ == "__main__":
    rub, *slugs = sys.argv[1:]
    for s in slugs:
        rid, out = {"chi-era": chi_era, "vip": vip, "scritto": scritto}[rub](s)
        print(rid, len(out), "schede", flush=True)
```

## innesto/racconti_in_coda.py

```python
"""Caroselli che aspettavano gli zip del 16 novembre, rifatti dalla macchina (24 novembre): Chi era? (puntate 3 e 4),
Il Quizzone e Una è falsa (puntata 1), poi VIP e Scritto qui. Didascalie dei quiz, strisce per la pagina-coda, schede,
calendario (la casella «zip del 16/11» passa al carosello prodotto), registro.
Uso: python3 innesto/racconti_in_coda.py"""
import glob, json, os, sys, datetime as dt
os.chdir("/home/claude/macchina")
sys.path.insert(0, "codice")
from PIL import Image
import yaml
import registro as reg

A = yaml.safe_load(open("dati/account.yaml"))
C = json.load(open("coda/coda.json"))
L = json.load(open("coda/lancio.json"))
R = reg.Registro()
by = {i["id"]: i for i in C}
COL = {}
for it in C:
    if it.get("colore"):
        COL.setdefault(it["account"], it["colore"])
ORA = dt.datetime.now().strftime("%Y-%m-%d %H:%M")
GG = ["lun", "mar", "mer", "gio", "ven", "sab", "dom"]
NOMI = {"il-quizzone": "Il Quizzone", "una-e-falsa": "Una è falsa", "chi-era": "Chi era?", "vip-del-quartiere": "I VIP del quartiere", "scritto-qui": "Scritto qui"}
ORIG = "carosello rifatto dalla macchina il 24 novembre (gli zip del 16 novembre non sono mai arrivati): testi e immagini del reel"


def tag(acc):
    import re, unicodedata
    return "#" + re.sub(r"[^A-Za-z]", "", unicodedata.normalize("NFKD", A[acc]["nome"]).encode("ascii", "ignore").decode()) + "davicino"


def acc_di(id_):
    for a in sorted(A, key=len, reverse=True):
        if f"-{a}-" in id_:
            return a
    if "-trieste-" in id_:
        return "trieste-salario"


def didascalie_quiz():
    qz = yaml.safe_load(open("caroselli/dati/quizzone.yaml")); uf = yaml.safe_load(open("caroselli/dati/una-e-falsa.yaml"))
    for d in glob.glob("caroselli/out/quiz/*"):
        id_ = os.path.basename(d)
        if os.path.exists(f"{d}/didascalia.txt"):
            continue
        acc = acc_di(id_); a = A[acc]
        if id_ in qz:
            q = qz[id_]
            chi = f"del {a['apertura']}" if a.get("con_quartiere") else f"di {a['nome']}"
            o = q["opzioni"]
            t = (f"Il Quizzone {chi}: {q['anno']}, {q['luogo']}.\n\n{q['domanda']}\nA) {o[0]}  B) {o[1]}  C) {o[2]}\n\n"
                 f"Scorri per la risposta, poi rispondi al raddoppio nei commenti.\n\nFonti: {q['fonti']}.\n\n{tag(acc)} #ilquizzone #roma #quiz")
        else:
            u = uf[id_]
            su = f"sui {a['apertura']}" if a["apertura"].startswith("quartieri") else (f"sul {a['apertura']}" if a.get("con_quartiere") else f"su {a['nome']}")
            t = (f"Tre cose {su}. Due sono vere, una me la sono inventata.\n\nQuale è falsa? Scrivi 1, 2 o 3 nei commenti, poi scorri fino in fondo.\n\n"
                 f"Fonti: {u['fonti']}.\n\n{tag(acc)} #unaefalsa #roma #quiz")
        open(f"{d}/didascalia.txt", "w").write(t)


def striscia(cartella, cid):
    imgs = sorted(glob.glob(f"{cartella}/[0-9][0-9].jpg"))
    s = Image.new("RGB", (720 * len(imgs), 900))
    for k, f in enumerate(imgs):
        s.paste(Image.open(f).convert("RGB").resize((720, 900), Image.LANCZOS), (720 * k, 0))
    s.save(f"coda/cs/{cid}.jpg", "JPEG", quality=78, optimize=True)
    return len(imgs)


def metti(story, rubrica, cartella, titolo, nota):
    """story = id del reel; il carosello è story + «-carosello». Va nella casella del calendario che aspettava lo zip."""
    acc = acc_di(story); cid = story + "-carosello"
    giorno = None
    for g in L[acc]["giorni"]:
        s = g.get("slot") or {}
        if g.get("formato") == "carosello" and s.get("id") in (story, cid):
            giorno = g; break
    n = striscia(cartella, cid)
    did = open(f"{cartella}/didascalia.txt").read()
    voto = (R.righe.get(story, {}).get("voti") or {}).get("contenuto")
    if giorno:
        d, m = giorno["giorno"].split()[1].split("/")
        lancio, ordn = f"Esce {giorno['giorno']} · carosello", int(f"2026{int(m):02d}{int(d):02d}")
        giorno["slot"] = {"id": cid, "rubrica": rubrica, "rubrica_nome": NOMI[rubrica], "titolo": titolo, "formato": "carosello",
                          "livello": "prodotto", "stato_reel": R.righe.get(story, {}).get("stato"), "nota": ""}
        giorno["manca"] = None
    else:
        lancio, ordn = None, None
        try:  # uscita fuori dal piano di lancio (settimana 3 e oltre), scritta nell'info.json del carosello
            inf = json.load(open(f"{cartella}/info.json"))
            lancio, ordn = inf.get("lancio"), inf.get("lancio_ord")
            if inf.get("nota_correzioni"):
                nota = nota + " " + inf["nota_correzioni"]
        except (OSError, ValueError):
            pass
    it = {"id": cid, "rubrica": NOMI[rubrica], "quartiere": A[acc]["nome"], "account": acc, "colore": COL.get(acc, "#2F3A4A"),
          "titolo": titolo, "sottotitolo": f"Carosello · {n} schede", "formato": "carosello", "copertina": None, "video": None,
          "voto_contenuto": voto, "voto_reel": None, "motivi_contenuto": [nota], "suggerimenti_contenuto": [], "motivi_reel": [],
          "suggerimenti_reel": [], "correzioni_codice": [], "didascalia": did, "carosello": None, "stato": "da_confermare", "versione": 1,
          "lancio": lancio, "lancio_ord": ordn, "inserito": ORA, "origine": ORIG, "striscia": f"cs/{cid}.jpg", "schede": n}
    for k, x in enumerate(C):
        if x["id"] == cid:
            C[k] = it; break
    else:
        C.append(it)
    if cid not in R.righe:
        R.aggiungi({"id": cid, "rubrica": rubrica, "account": acc, "formato": "carosello", "stato": "da confermare", "titolo": titolo,
                    "voti": {"contenuto": voto} if voto else {}, "file": {"schede": cartella}, "didascalia": did, "origine": ORIG})
    return cid, n, (giorno or {}).get("giorno")


if __name__ == "__main__":
    didascalie_quiz()
    fatti = []
    for d in sorted(glob.glob("caroselli/out/racconti/chi-era-*")):
        info = json.load(open(f"{d}/info.json"))
        tit = "Chi era? " + open(f"{d}/didascalia.txt").read().split("\n")[0].replace("Chi era? ", "").rstrip(".")
        fatti.append(metti(info["id"], "chi-era", d, tit, "Testi della voce del reel (puntate 3 e 4 di Chi era?), immagini e crediti del reel; "
                           "per i sette quartieri «quartiere» davanti al nome nella prima frase."))
    for d in sorted(glob.glob("caroselli/out/racconti/vip-*")) + sorted(glob.glob("caroselli/out/racconti/scritto-qui-*")):
        info = json.load(open(f"{d}/info.json"))
        fatti.append(metti(info["id"], info["rubrica"], d, info["titolo"], info["nota"]))
    qz = yaml.safe_load(open("caroselli/dati/quizzone.yaml")); uf = yaml.safe_load(open("caroselli/dati/una-e-falsa.yaml"))
    # puntata 1 (prime due settimane) e quiz con info.json (settimana 3 e oltre: data di uscita nell'info.json)
    altri = [k for k in list(qz) + list(uf) if os.path.exists(f"caroselli/out/quiz/{k}/info.json")]
    for id_ in dict.fromkeys([k for k in qz if k.endswith("-1")] + [k for k in uf if k.endswith("-1")] + altri):
        d = f"caroselli/out/quiz/{id_}"
        if not os.path.exists(d):
            continue
        tit = qz[id_]["domanda"] if id_ in qz else " · ".join(c.rstrip(".") for c in uf[id_]["carte"])
        nota = ("Testi del reel del quiz (carte trascritte dal reel e controllate sul video); grafica senza foto."
                if id_ in altri else "Testi della puntata 1 del quiz (schede del 14 novembre, dopo le correzioni del revisore); grafica senza foto.")
        fatti.append(metti(id_, "il-quizzone" if id_ in qz else "una-e-falsa", d, tit, nota))
    R.salva()
    json.dump(C, open("coda/coda.json", "w"), ensure_ascii=False, indent=1)
    json.dump(L, open("coda/lancio.json", "w"), ensure_ascii=False, indent=1)
    for f in fatti:
        print(*f)
    print(len(fatti), "caroselli; in coda:", len(C))
```
