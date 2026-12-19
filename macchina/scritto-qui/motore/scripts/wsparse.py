"""Rendered text of Wikisource pages (API action=parse, project signature): python3 -I wsparse.py outdir "Title" ..."""
import html, os, re, sys, urllib.parse
sys.path.insert(0, "/home/claude/scritto-qui/scripts")
import wm
out = sys.argv[1]
os.makedirs(out, exist_ok=True)
for t in sys.argv[2:]:
    d = wm.get("https://it.wikisource.org/w/api.php?" + urllib.parse.urlencode(
        {"action": "parse", "page": t, "prop": "text", "format": "json", "disablelimitreport": 1}))
    h = d.get("parse", {}).get("text", {}).get("*", "")
    h = re.sub(r'<span class="pagenum[^>]*>.*?</span>', lambda m: " [[" + re.sub("<[^>]+>", "", m.group(0)).strip() + "]] ", h, flags=re.S)
    h = re.sub(r"<(script|style)[^>]*>.*?</\1>", "", h, flags=re.S)
    txt = html.unescape(re.sub(r"<[^>]+>", "", re.sub(r"</p>|<br ?/?>", "\n", h)))
    txt = re.sub(r"\n\s*\n+", "\n\n", txt)
    open(f"{out}/{t.replace('/', '__')}.txt", "w").write(txt)
    print(t, len(txt), flush=True)
