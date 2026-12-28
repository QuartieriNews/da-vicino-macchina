import json
p="/home/claude/lab/pt-rebibbia/mix.json"; m=json.load(open(p))
m["sfx"]=[s for s in m["sfx"] if not s["f"].startswith("chi-era-")]+[dict(f="chi-era-pascolo-d-arcadia-02.mp3",t=12.40,g=-19,dur=3.7),dict(f="chi-era-mare-e-gabbiani-01.mp3",t=16.20,g=-20,dur=3.5),dict(f="chi-era-campane-riverbero-01.mp3",t=24.95,g=-18,dur=2.7),dict(f="chi-era-campane-di-chiesa-03.mp3",t=40.45,g=-17,dur=1.6)]
json.dump(m,open(p,"w")); print(len(m["sfx"]))
