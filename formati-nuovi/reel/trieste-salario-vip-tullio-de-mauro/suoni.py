import json
p="/home/claude/lab/ts-demauro/mix.json"; m=json.load(open(p))
m["sfx"]=[s for s in m["sfx"] if not s["f"].startswith("chi-era-")]+[dict(f="chi-era-ragazzi-in-cortile-01.mp3",t=0.05,g=-20,dur=3.2),dict(f="chi-era-babele-di-lingue-02.mp3",t=11.45,g=-17,dur=2.3),dict(f="chi-era-babele-di-lingue-02.mp3",t=20.2,g=-13,dur=1.3),dict(f="chi-era-ragazzi-in-cortile-02.mp3",t=43.7,g=-19,dur=2.9)]
json.dump(m,open(p,"w")); print(len(m["sfx"]))
