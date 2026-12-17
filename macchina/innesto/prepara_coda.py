"""Porta nella pagina-coda i reel promossi dai revisori (esito «coda»): anteprima 540×960 con le correzioni
gratuite già applicate (volume a -14 LUFS, coda tagliata a 2,5 s dopo l'ultima frase), copertina, scheda in
coda/coda.json. Le stesse correzioni sull'originale 1080p si fanno al momento della pubblicazione."""
import json, os, subprocess, sys, glob
sys.path.insert(0, "/home/claude/macchina/codice")
os.chdir("/home/claude/macchina")
import yaml

ACC = yaml.safe_load(open("dati/account.yaml"))
NOMI = {"il-quizzone": "Il Quizzone", "una-e-falsa": "Una è falsa", "chi-era": "Chi era?",
        "vip-del-quartiere": "I VIP del quartiere", "scritto-qui": "Scritto qui", "dipinto-qui": "Dipinto qui"}
COLORI = {i["account"]: i["colore"] for i in json.load(open("lavoro/coda-items.json"))}


def anteprima(src, misure, dst_v, dst_p):
    af = ["loudnorm=I=-14:TP=-1.5:LRA=11"]
    durata = misure["durata_s"]
    fv = misure["voce"]["fine_voce_s"]
    t = None
    if fv is not None and misure.get("coda_s") is not None and misure["coda_s"] > 3:
        t = round(fv + 2.5, 2)
        af.append(f"afade=t=out:st={t - 0.6}:d=0.6")
    cmd = ["ffmpeg", "-v", "error", "-y", "-i", src]
    if t:
        cmd += ["-t", str(t)]
    cmd += ["-vf", "scale=540:960", "-af", ",".join(af), "-c:v", "libx264", "-preset", "veryfast", "-crf", "31",
            "-c:a", "aac", "-ar", "48000", "-b:a", "96k", "-movflags", "+faststart", dst_v]
    subprocess.run(cmd, check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(min(2.0, durata / 3)), "-i", src, "-frames:v", "1",
                    "-vf", "scale=540:960", "-q:v", "4", dst_p], check=True)
    correzioni = ["volume portato a -14 LUFS, picco sotto -1,5 dBTP"]
    if t:
        correzioni.append(f"coda tagliata: da {misure['coda_s']} s a 2,5 s dopo l'ultima frase")
    return (t or durata), correzioni


def scheda(rev, misure, durata, correzioni):
    acc = ACC[rev["account"]]
    rc, rr = rev["contenuto"], rev["reel"]
    didascalia = ""
    for f in glob.glob(os.path.join(os.path.dirname(rev["file"]), "*.txt")):
        if "didascalia" in os.path.basename(f).lower():
            didascalia = open(f, encoding="utf-8", errors="ignore").read().strip()
    return {
        "id": rev["id"], "rubrica": NOMI[rev["rubrica"]], "quartiere": acc["nome"], "account": rev["account"],
        "colore": COLORI.get(rev["account"], "#2F3A4A"), "titolo": rev["titolo"], "sottotitolo": "",
        "durata_s": round(durata, 1), "video": f"v/{rev['id']}.mp4", "copertina": f"p/{rev['id']}.jpg",
        "voto_contenuto": rc["voto"], "voto_reel": rr["voto"],
        "motivi_contenuto": rc.get("motivi", []), "suggerimenti_contenuto": [m["cosa"] for m in rc.get("modifiche", [])],
        "motivi_reel": rr.get("motivi", []), "suggerimenti_reel": [m["cosa"] for m in rr.get("modifiche", [])],
        "correzioni_codice": correzioni, "didascalia": didascalia,
        "didascalia_nota": "" if didascalia else "La didascalia arriva con i materiali del post.",
        "carosello": None, "stato": "da_confermare", "versione": 1, "inserito": rev["quando"],
        "origine": "reel già fatti, ripassati dai revisori il 23 novembre",
    }


if __name__ == "__main__":
    os.makedirs("coda/v", exist_ok=True); os.makedirs("coda/p", exist_ok=True)
    path = "coda/coda.json"
    lista = {i["id"]: i for i in (json.load(open(path)) if os.path.exists(path) else [])}
    for f in sorted(glob.glob("innesto/revisioni/*.json")):
        rev = json.load(open(f))
        if rev["esito"] != "coda" or rev["id"] in lista:
            continue
        m = json.load(open(f"innesto/misure/{rev['id']}.json"))
        durata, corr = anteprima(rev["file"], m, f"coda/v/{rev['id']}.mp4", f"coda/p/{rev['id']}.jpg")
        lista[rev["id"]] = scheda(rev, m, durata, corr)
        json.dump(list(lista.values()), open(path, "w"), ensure_ascii=False, indent=1)
        print(rev["id"], round(os.path.getsize(f"coda/v/{rev['id']}.mp4") / 1e6, 1), "MB", flush=True)
    print("in coda:", len(lista))
