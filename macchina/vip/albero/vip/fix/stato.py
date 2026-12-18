"""Stato dei reel corretti: scheda più nuova del video consegnato = in attesa di montaggio.
  python3 stato.py <prefisso slug> [...]"""
import os, sys, json, time
V2 = "/home/claude/vip/v2"
ex = json.load(open(f"{V2}/tutti_extra.json"))
for slug in sorted(ex):
    if not any(slug.startswith(p) for p in sys.argv[1:]): continue
    sp, dv = f"{V2}/specs/{slug}.json", f"{V2}/deliver/{slug}.mp4"
    mt = f"{V2}/material/{slug}.json"
    ok = os.path.exists(dv) and os.path.getmtime(dv) > os.path.getmtime(sp) and os.path.exists(mt) and os.path.getmtime(mt) >= os.path.getmtime(sp)
    st = "escluso" if ex[slug].get("escluso") else ("PRONTO" if ok else "in coda")
    print(f"{st:8s} {slug}  {time.strftime('%H:%M', time.localtime(os.path.getmtime(dv))) if os.path.exists(dv) else '-'}")
