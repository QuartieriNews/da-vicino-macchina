import json, re, subprocess, os, html as H
M = "/home/claude/macchina"
E = f"{M}/innesto/estratti"
R = {  # id: (giorno, account, file originale)
 "chi-era-prati-5": ("ven", "prati", f"{M}/innesto/rifatti/chi-era-prati-5/chi-era-prati-5.mp4"),
 "vip-ostia-matteo-miceli": ("ven", "ostia", f"{E}/vip-del-quartiere-tutti-i-reel-parte4-di-5/ostia/vip-ostia-matteo-miceli.mp4"),
 "dipinto-qui-monteverde-porta-san-pancrazio": ("ven", "monteverde", f"{E}/dipinto-qui-7-pittori-tutti-i-reel-parte2/dipinto-qui-monteverde-porta-san-pancrazio.mp4"),
 "dipinto-qui-garbatella-piazza-sant-eurosia": ("ven", "garbatella", f"{E}/dipinto-qui-reel-chat-parte2/08-Garbatella/dipinto-qui-garbatella-piazza-sant-eurosia.mp4"),
 "vip-centocelle-tazio-secchiaroli": ("ven", "centocelle", f"{E}/vip-del-quartiere-tutti-i-reel-parte2-di-5/centocelle/vip-centocelle-tazio-secchiaroli.mp4"),
 "vip-montesacro-giorgio-bassani": ("ven", "montesacro", f"{E}/vip-del-quartiere-tutti-i-reel-parte1-di-5/montesacro/vip-montesacro-giorgio-bassani.mp4"),
 "chi-era-prati-2": ("dom", "prati", f"{M}/innesto/rifatti/chi-era-prati-2/chi-era-prati-2.mp4"),
 "scritto-qui-ostia-05-la-meta-di-sophia": ("dom", "ostia", f"{E}/scritto-qui-reel-1080p-A4/a/scritto-qui-ostia-05-la-meta-di-sophia-1080p.mp4"),
 "scritto-qui-monteverde-05-roma-zola": ("dom", "monteverde", f"{E}/scritto-qui-reel-1080p-A3/a/scritto-qui-monteverde-05-roma-zola-1080p.mp4"),
 "dipinto-qui-garbatella-san-paolo-fuori-le-mura": ("dom", "garbatella", f"{E}/dipinto-qui-7-pittori-tutti-i-reel-parte1/dipinto-qui-garbatella-san-paolo-fuori-le-mura.mp4"),
 "scritto-qui-centocelle-01-teorema-incompletezza": ("dom", "centocelle", f"{E}/scritto-qui-reel-1080p-B1/b/scritto-qui-centocelle-01-teorema-incompletezza-1080p.mp4"),
 "scritto-qui-montesacro-04-fuga": ("dom", "montesacro", f"{E}/scritto-qui-reel-1080p-B2/b/scritto-qui-montesacro-04-fuga-1080p.mp4"),
}
C = {x["id"]: x for x in json.load(open(f"{M}/coda/coda.json"))}
T = {x["slug"]: x for x in json.load(open(f"{M}/storie/vip/tutti.json"))}
S = json.load(open(f"{M}/storie/vip/specs.json"))
G = open(f"{M}/storie/scritto/galleria.html").read()
D = json.load(open("dip_caps.json"))

def pulisci(c):
    c = c.replace("Voce sintetica, musica e montaggio realizzati con l'IA da fonti aperte. ", "")
    c = c.replace("Voce sintetica, musica e montaggio realizzati con l'IA da fonti aperte.", "")
    c = re.sub(r"Voce e musica realizzate con l'IA\. ?", "", c)
    c = re.sub(r"Video e musica realizzati con l'IA\. ?", "", c)
    c = "\n".join(l.rstrip() for l in c.strip().split("\n"))
    c = re.sub(r"\n{3,}", "\n\n", c)
    # hashtag doppi
    def dd(line):
        if not line.startswith("#"): return line
        seen, out = set(), []
        for t in line.split():
            if t.lower() not in seen: seen.add(t.lower()); out.append(t)
        return " ".join(out)
    c = "\n".join(dd(l) for l in c.split("\n")).strip()
    assert "IA" not in re.findall(r"\bIA\b", c) and "intelligenza artificiale" not in c.lower(), c
    return c

caps = {}
for i in R:
    if i.startswith("chi-era"): c = C[i]["didascalia"]
    elif i.startswith("vip"): c = T.get(i, {}).get("caption") or S[i]["caption"]
    elif i.startswith("dipinto"): c = D[i]
    else:
        k = i.replace("scritto-qui-", "")
        q, n, rest = k.split("-", 2)
        key = f"{q}-{int(n)}-{rest}"
        m = re.search(r'<pre id="cap-' + re.escape(key) + r'">(.*?)</pre>', G, re.S)
        c = H.unescape(m.group(1))
    caps[i] = pulisci(c)
json.dump(caps, open("caps.json", "w"), ensure_ascii=False, indent=1)

for i, (g, a, f) in R.items():
    d = f"/home/claude/pubblica/{i}"; os.makedirs(d, exist_ok=True)
    out = f"{d}/{i}.mp4"
    if not os.path.exists(out):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000",
                        "-c:v", "libx264", "-preset", "veryfast", "-crf", "24", "-maxrate", "2600k", "-bufsize", "5200k",
                        "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-ar", "48000", "-movflags", "+faststart", out], check=True)
    subprocess.run(f"rm -f {d}/part_*; split -b 3500000 -d -a 2 {out} {d}/part_", shell=True, check=True)
    parts = sorted(x for x in os.listdir(d) if x.startswith("part_"))
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", out], capture_output=True, text=True).stdout)
    print(i, g, a, round(os.path.getsize(f)/2**20,1), "->", round(os.path.getsize(out)/2**20,1), "MB", round(dur,1), "s", len(parts), "pezzi", flush=True)
