import json
p="/home/claude/lab/mv-jenner/mix.json"; m=json.load(open(p))
m["sfx"]=[s for s in m["sfx"] if not s["f"].startswith(("chi-era-","perche-"))]+[dict(f="perche-zoccoli.mp3",t=9.05,g=-15,dur=3.0),dict(f="chi-era-mucche-nella-stalla-04.mp3",t=3.70,g=-15,dur=1.9),dict(f="chi-era-mucche-nella-stalla-02.mp3",t=16.9,g=-20,dur=4.2),dict(f="chi-era-mucche-nella-stalla-04.mp3",t=39.0,g=-13,dur=1.8),dict(f="chi-era-mucche-nella-stalla-04.mp3",t=49.95,g=-11,dur=1.9)]
json.dump(m,open(p,"w")); print(len(m["sfx"]))
