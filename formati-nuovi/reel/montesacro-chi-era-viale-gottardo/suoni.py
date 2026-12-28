import json
p="/home/claude/lab/ms-gottardo/mix.json"; m=json.load(open(p))
m["sfx"]=[s for s in m["sfx"] if not s["f"].startswith(("chi-era-","perche-","esperimento-"))]+[dict(f="perche-zoccoli.mp3",t=6.3,g=-17,dur=3.0),dict(f="esperimento-treno-01.mp3",t=13.6,g=-19,dur=2.6),dict(f="esperimento-treno-01.mp3",t=48.6,g=-15,dur=3.6)]
json.dump(m,open(p,"w")); print(len(m["sfx"]))
