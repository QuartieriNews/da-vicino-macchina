#!/usr/bin/env python3
"""Rifà un quiz già fatto (Il Quizzone o Una è falsa) nel formato 2027, con le voci già nel magazzino (nessuna spesa).

  MAGAZZINO=/home/claude/da-vicino-materiali python3 strumenti/rifai_quiz_2027.py <id> [<id> …]

Per ogni id: legge macchina/officina/specs/<id>.json, prende dal magazzino (clone sparso) voci, immagini e musica,
mette "formato_2027": true e le voci del magazzino, lancia quiz/produci.py --solo-tempi in /home/claude/rifacimento/<id>.
Esito in /home/claude/rifacimento/<id>/esito.json (scritto da produci.py) e riga in /home/claude/rifacimento/esiti.jsonl.
"""
import json, os, subprocess, sys, time

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAC = os.path.join(REPO, "macchina")
MAG = os.environ.get("MAGAZZINO", "/home/claude/da-vicino-materiali")
OUT = os.environ.get("RIFACIMENTO", "/home/claude/rifacimento")


def raccogli(o, acc):
    if isinstance(o, dict):
        for v in o.values(): raccogli(v, acc)
    elif isinstance(o, list):
        for v in o: raccogli(v, acc)
    elif isinstance(o, str) and o.split("/")[0] in ("immagini", "musica", "effetti", "voci") and "." in o:
        acc.add(o)


def uno(id_):
    spec = json.load(open(os.path.join(MAC, "officina", "specs", id_ + ".json")))
    voci = {}
    for k, v in (spec.get("voci") or {}).items():
        voci[k] = "voci/" + os.path.basename(v)
    if not voci:   # schede più vecchie senza "voci": i nomi del magazzino sono <id>-a1…a7 (Quizzone) o <id>-b1…b9 (Una è falsa)
        segs = [f"a{i}" for i in range(1, 8)] if spec.get("tipo") == "quizzone" else [f"b{i}" for i in range(1, 10)]
        voci = {k: f"voci/{id_}-{k}.mp3" for k in segs}
    file_ = set(voci.values()); raccogli({k: v for k, v in spec.items() if k != "voci"}, file_)
    manca = [f for f in sorted(file_) if not os.path.exists(os.path.join(MAG, f))]
    if manca:
        subprocess.run(["git", "-C", MAG, "sparse-checkout", "add"] + ["/" + f for f in manca], check=True)
    manca = [f for f in sorted(file_) if not os.path.exists(os.path.join(MAG, f))]
    if manca:
        raise SystemExit(f"{id_}: non nel magazzino: {manca}")
    spec["voci"] = {k: os.path.join(MAG, v) for k, v in voci.items()}
    spec["formato_2027"] = True
    lav = os.path.join(OUT, id_); os.makedirs(lav, exist_ok=True)
    sp = os.path.join(OUT, id_ + ".json"); json.dump(spec, open(sp, "w"), ensure_ascii=False, indent=1)
    t = time.time()
    p = subprocess.run(["python3", os.path.join(MAC, "quiz", "produci.py"), sp, lav, "--solo-tempi"],
                       env=dict(os.environ, MAGAZZINO=MAG), capture_output=True, text=True)
    open(os.path.join(lav, "log.txt"), "w").write(p.stdout + "\n" + p.stderr)
    vid = os.path.join(lav, id_ + ".mp4")
    ok = p.returncode == 0 and os.path.exists(vid)
    riga = {"id": id_, "ok": ok, "secondi": round(time.time() - t), "video": vid if ok else None,
            "coda_log": (p.stdout + p.stderr)[-600:] if not ok else ""}
    open(os.path.join(OUT, "esiti.jsonl"), "a").write(json.dumps(riga, ensure_ascii=False) + "\n")
    print(json.dumps(riga, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    for i in sys.argv[1:]:
        try:
            uno(i)
        except SystemExit as e:
            open(os.path.join(OUT, "esiti.jsonl"), "a").write(json.dumps({"id": i, "ok": False, "errore": str(e)}, ensure_ascii=False) + "\n")
            print(e, flush=True)
