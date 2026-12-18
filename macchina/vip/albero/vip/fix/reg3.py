"""Registra i caricamenti di una pagina: righe «<slug>.<mp4|jpg> <id>».  python3 reg3.py <file> [pagina=3]"""
import sys, subprocess, collections
d = collections.defaultdict(dict)
for line in open(sys.argv[1]):
    if not line.strip(): continue
    f, i = line.split()
    slug, ext = f.rsplit(".", 1)
    d[slug][ext] = f"/_blob/{i}"
for slug, r in d.items():
    assert "mp4" in r and "jpg" in r, slug
    subprocess.run(["python3", "/home/claude/vip/v2/gallery2.py", "add", slug, r["mp4"], r["jpg"], sys.argv[2] if len(sys.argv) > 2 else "3"], check=True, cwd="/home/claude/vip/v2")
print(len(d), "reel registrati")
