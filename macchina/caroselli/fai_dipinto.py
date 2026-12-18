import sys, json, csv, glob, yaml
sys.path.insert(0, "/home/claude/macchina/caroselli")
import dipinto
R = json.load(open("/home/claude/macchina/registro/registro.json"))
A = yaml.safe_load(open("/home/claude/macchina/dati/account.yaml"))
D = yaml.safe_load(open("/home/claude/macchina/caroselli/dati/dipinto.yaml"))
meta = {}
for f in glob.glob("/home/claude/macchina/innesto/estratti/dipinto*/elenco*.csv"):
    for r in csv.DictReader(open(f)): meta[r["file"][:-4]] = r
cat = dipinto.catalogo()
for id_, d in D.items():
    if len(sys.argv) > 1 and id_ not in sys.argv[1:]: continue
    m = meta.get(id_, {})
    d = {**dict(pittore=m.get("pittore"), luogo=m.get("luogo"), cartellino=m.get("cartellino")), **d}
    r = cat[d["foto"]]
    credito = f'Foto: {r["autore"]}, {r["licenza"]} · Wikimedia Commons. Rielaborazione digitale alla maniera di {d["pittore"]}.'
    acc = R[id_]["account"]
    out = dipinto.carosello(id_, R[id_]["file"]["originale"], A[acc]["nome"], d, credito, f"/home/claude/macchina/caroselli/out/dipinto/{id_}")
    open(f"/home/claude/macchina/caroselli/out/dipinto/{id_}/didascalia.txt", "w").write(
        f"Bello come un dipinto. Sì, ma di chi?\n\n{d['luogo']}, alla maniera di {d['pittore']}.\n{d['cartellino']}\n\n"
        f"Più bello dipinto o dal vero? Scrivilo nei commenti.\n\n{credito}\n\n#{A[acc]['nome'].replace(' ','').replace('à','a')}davicino #dipintoqui #roma #{d['pittore'].replace(' ','').lower()}")
    print(id_, len(out), flush=True)
