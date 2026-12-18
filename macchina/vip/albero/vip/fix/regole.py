"""Controllo rapido delle regole di tempo su uno o più reel (voce già generata).
  python3 regole.py <slug> [...]   segnala: cartelli di solo testo > 3 s, stessa foto > 8 s, icone > 6 s, apertura senza gancio."""
import json, sys
sys.path.insert(0, "/home/claude/vip/v2")
import storia
V2 = "/home/claude/vip/v2"
TEXT = ("kinetic", "quote", "title", "counter", "checklist")
class T(storia.Storia):
    def __init__(self, slug, m):
        self.slug, self.m = slug, m
        words = [w for w in json.load(open(m["words_file"]))["words"] if w.get("type", "word") == "word"]
        self.tl = storia.Timeline(words, self.VO)
        self.t_voice_end = self.tl.end(len(words) - 1)
        self.t_end = self.t_voice_end + self.TAIL
for slug in sys.argv[1:]:
    s = json.load(open(f"{V2}/specs/{slug}.json"))
    m = json.load(open(f"{V2}/material/{slug}.json"))
    if m.get("voice") and m["voice"].strip() != s["voice"].strip():
        print(f"{slug}: voce da rigenerare, tempi non affidabili"); continue
    r = T(slug, m)
    bs = s["beats"]
    ts = [0.0 if i == 0 else r.cue_t(b["cue"], b.get("lead", 0.25)) for i, b in enumerate(bs)] + [r.t_end]
    out = []
    for i, b in enumerate(bs):
        d = ts[i + 1] - ts[i]
        if b["kind"] in TEXT and not b.get("pic") and d > 3.05:
            out.append(f"  {i} {b['kind']} solo testo {d:.1f}s ({ts[i]:.1f}-{ts[i+1]:.1f})")
        if b["kind"] == "icon" and d > 6.05:
            out.append(f"  {i} icona {d:.1f}s ({ts[i]:.1f}-{ts[i+1]:.1f})")
    # stessa foto di fila
    i = 0
    while i < len(bs):
        p = bs[i].get("pic") if bs[i]["kind"] in ("photo", "print", "kinetic", "quote") else None
        j = i
        while p and j + 1 < len(bs) and bs[j + 1].get("pic") == p:
            j += 1
        if p and ts[j + 1] - ts[i] > 8.05:
            out.append(f"  {i}-{j} stessa foto {p} {ts[j+1]-ts[i]:.1f}s")
        i = j + 1
    if not s.get("hook"):
        out.append("  nessun gancio a schermo nei primi 2 s (controllare a occhio)")
    print(f"{slug}: " + ("ok" if not out else "\n" + "\n".join(out)))
