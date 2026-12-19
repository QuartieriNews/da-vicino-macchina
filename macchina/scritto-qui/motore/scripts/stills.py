"""Stills at named moments: python3 -I stills.py <ep> word[:nth][+offset] ...  (use 'rev+2' for the reveal)."""
import sys
sys.path.insert(0, "/home/claude/scritto-qui/scripts")
sys.argv, args = [sys.argv[0], sys.argv[1], "x"], sys.argv[2:]
exec(open("/home/claude/scritto-qui/scripts/render.py").read().split('if __name__ == "__main__":')[0])
import episodes
ep = Episode(episodes.EP[sys.argv[1]])
ts = []
for a in args:
    base, off = (a.split("+") + ["0"])[:2] if "+" in a else (a.split("-")[0], "-" + a.split("-")[1]) if a.count("-") == 1 and not a.startswith("-") else (a, "0")
    if base == "rev":
        t = ep.t_rev
    elif base == "q":
        t = ep.t_q
    else:
        w, n = (base.split(":") + ["0"])[:2]
        t = ep.ts(w, int(n))
    ts.append(t + float(off))
ims = [Image.fromarray(ep.frame(float(t))).resize((432, 768)) for t in ts]
sheet = Image.new("RGB", (432 * len(ims), 768))
for i, im in enumerate(ims):
    sheet.paste(im, (432 * i, 0))
out = f"{ROOT}/work/{sys.argv[1]}_moments.jpg"
sheet.save(out, quality=88)
print(out, [round(t, 2) for t in ts])
