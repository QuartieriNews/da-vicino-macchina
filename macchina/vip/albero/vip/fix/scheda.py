"""Scheda di lavoro di un reel: correzione del revisore, scene con tempi, foto di persone, spezzoni.
  python3 scheda.py <slug>"""
import json, sys
sys.path.insert(0, "/home/claude/vip/v2")
import storia
V2 = "/home/claude/vip/v2"
slug = sys.argv[1]
plan = {p["slug"]: p for p in json.load(open("/home/claude/vip/fix/piano.json"))}
p = plan[slug]
print(f"== {p['area']} · {p['name']} · {p['verdetto']} · {p['costo']} · stato {p['stato']}\nREVISORE: {p['cosa']}")
s = json.load(open(f"{V2}/specs/{slug}.json"))
m = json.load(open(f"{V2}/material/{slug}.json"))
esc = {}
for line in open("/home/claude/vip/magazzino/esclusi.txt", encoding="utf-8"):
    q = [x.strip() for x in line.split(" | ")]
    if len(q) >= 3: esc[q[1]] = q[2]
class T(storia.Storia):
    def __init__(self, slug):
        self.slug, self.m = slug, m
        words = [w for w in json.load(open(m["words_file"]))["words"] if w.get("type", "word") == "word"]
        self.tl = storia.Timeline(words, self.VO)
        self.t_voice_end = self.tl.end(len(words) - 1)
        self.t_end = self.t_voice_end + 1.1
r = T(slug)
ts = [0.0 if i == 0 else r.cue_t(b["cue"], b.get("lead", 0.25)) for i, b in enumerate(s["beats"])] + [r.t_end]
print(f"VOCE ({len(s['voice'].split())} parole, fine voce {r.t_voice_end:.1f}s): {s['voice']}")
print(f"nome: {s['name']} | {s['sub']} | namecard cue {s['namecard']['cue']} | musica {s['music'].get('reuse')}")
pools = {}
def lab(k):
    pool, i = k.rsplit(":", 1)
    if pool not in pools:
        try: pools[pool] = {x["id"]: x for x in json.load(open(f"{V2}/pics/{pool}.json"))}
        except Exception: pools[pool] = {}
    it = pools[pool].get(int(i), {})
    flag = " [PERSONA]" if "persona" in esc.get(k, "") else (" [LICENZA?]" if k in esc else "")
    return f"{k} «{str(it.get('ok') or '')[:55]}» {it.get('license','')}{flag}"
for i, b in enumerate(s["beats"]):
    d = ts[i + 1] - ts[i]
    extra = ""
    if b.get("pic"): extra += " pic " + lab(b["pic"])
    if b.get("portrait"): extra += " portrait " + lab(b["portrait"])
    for it in b.get("pics", []): extra += " | " + lab(it["pic"])
    if b.get("clip"): extra += f" CLIP {b['clip']} da {b.get('start')}s"
    if b.get("lines"): extra += " lines " + " / ".join(l["text"] for l in b["lines"])
    if b.get("text"): extra += f" text «{b['text'][:60]}»"
    if b.get("tag"): extra += f" tag «{b['tag']}»"
    print(f"{i:2d} {ts[i]:5.1f}-{ts[i+1]:5.1f} ({d:4.1f}s) {b['kind']:9s} cue {b.get('cue')}{extra}")
print("didascalia:", s["caption"][:300].replace("\n", " "), "…")
print("fonti:", s["fonti"])
