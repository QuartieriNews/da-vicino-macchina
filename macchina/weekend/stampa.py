import json, re, sys, datetime as dt
C = json.load(open("candidati.json")); W = sys.argv[1]
accs = ["prati","trieste-salario","montesacro","pietralata","centocelle","torre-angela","cinecitta","garbatella","torrino","ostia","marconi","monteverde","aurelio","primavalle","cassia"]
def dur(e):
    try: return (dt.date.fromisoformat(e["al"]) - dt.date.fromisoformat(e["dal"])).days
    except Exception: return 999
NAT = re.compile(r"natal|villagg|mercat|presep|albero|babbo|christmas|xmas", re.I)
for a in accs:
    L = [e for e in C.get(f"{a}|{W}", []) if (dur(e) <= 10 or NAT.search(e["titolo"] + e["testo"][:400])) and e["tipo"] != "mostre"
         and not re.search(r"viterbo|grottaferrata|frascati|campagnano|tivoli|ostia antica scavi", e["luogo"] + e["titolo"], re.I)]
    seen = set(); U = []
    for e in sorted(L, key=lambda e: (dur(e), e["dist"])):
        k = re.sub(r"\W", "", e["titolo"].lower())[:25]
        if k in seen: continue
        seen.add(k); U.append(e)
    print(f"\n######## {a} ({len(U)})")
    for e in U[:12]:
        t = re.sub(r"\s+", " ", e["testo"])
        print(f"- [{e['fonte']}] {e['titolo'][:85]} | {e['dal'][5:]}→{e['al'][5:]} | {e['luogo'][:55]} | {e['zona']} {e['dist']}\n    {t[:260]}")
