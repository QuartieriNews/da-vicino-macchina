"""Una puntata di Chi era? (formato 3) su HyperFrames, dall'inizio alla fine:
materiali dal magazzino → progetto HyperFrames (tempi e mix dal vecchio motore) → controllo → render → volume →
foglio dei fotogrammi → zona sicura.

  python3 produci_chiera.py <material/<slug>.json> <cartella di lavoro> [--id chi-era-<pagina>-<n>]

Uscita nella cartella di lavoro: <id>.mp4, foglio.jpg (12 fotogrammi da guardare con Read), check.json, zona.json,
esito.json. Si ferma se il controllo di HyperFrames trova errori. Nessuna spesa (voce e foto ci sono già).
"""
import json
import os
import shutil
import subprocess
import sys

HFDIR = os.path.dirname(os.path.abspath(__file__))
MACCHINA = os.path.dirname(os.path.dirname(HFDIR))
sys.path.insert(0, f"{MACCHINA}/quiz")
from produci import HFV, foglio, gsap, sh  # noqa: E402


def main():
    mpath, lavoro = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
    m = json.load(open(mpath))
    ident = sys.argv[sys.argv.index("--id") + 1] if "--id" in sys.argv else "chi-era-" + m["slug"].replace("_", "-")
    os.makedirs(lavoro, exist_ok=True)
    tempi = {}
    p, tempi["magazzino"] = sh(["python3", f"{HFDIR}/dal_magazzino.py", mpath], timeout=1800)
    print(p.stdout[-800:], flush=True)
    gsap()
    hf = f"{lavoro}/hf"
    if os.path.exists(hf):
        shutil.rmtree(hf)
    _, tempi["init"] = sh(["npx", "-y", f"hyperframes@{HFV}", "init", hf, "--skip-skills", "--non-interactive", "--resolution", "portrait"],
                          cwd=lavoro, timeout=600)
    for f in os.listdir(f"{hf}/compositions") if os.path.isdir(f"{hf}/compositions") else []:
        os.remove(f"{hf}/compositions/{f}")
    _, tempi["generatore"] = sh(["python3", f"{HFDIR}/crea_hf_chiera.py", mpath, hf], timeout=900)
    scaletta = json.load(open(f"{hf}/scaletta.json"))
    p, tempi["check"] = sh(["npx", "-y", f"hyperframes@{HFV}", "check", "--json"], cwd=hf, timeout=600, check=False)
    try:
        ck = json.loads(p.stdout[p.stdout.index("{"):])
    except ValueError:
        ck = {"grezzo": p.stdout[-3000:]}
    json.dump(ck, open(f"{lavoro}/check.json", "w"), ensure_ascii=False, indent=1)
    errori = sum(v.get("errorCount", 0) for v in ck.values() if isinstance(v, dict))
    avvisi = sum(v.get("warningCount", 0) for v in ck.values() if isinstance(v, dict))
    if errori or ck.get("ok") is False:
        raise SystemExit(f"il controllo di HyperFrames ha trovato {errori} errori: vedi {lavoro}/check.json")
    grezzo = f"{lavoro}/grezzo.mp4"
    for prova in (1, 2):
        try:
            _, tempi[f"render{prova}"] = sh(["npx", "-y", f"hyperframes@{HFV}", "render", "--crf", "18", "-o", grezzo], cwd=hf, timeout=2400)
            break
        except (SystemExit, subprocess.TimeoutExpired) as e:
            print(f"render {prova} non riuscito: {str(e)[:500]}", flush=True)
            if prova == 2:
                raise SystemExit("render non riuscito due volte")
    sys.path.insert(0, f"{MACCHINA}/codice")
    import correzioni
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", grezzo],
                               capture_output=True, text=True).stdout)
    finale = f"{lavoro}/{ident}.mp4"
    fatto = correzioni.correggi(grezzo, {"durata_s": dur}, finale)
    os.remove(grezzo)
    foglio(finale, f"{lavoro}/foglio.jpg")
    subprocess.run(["python3", f"{MACCHINA}/codice/zona_sicura.py", finale, "--json", f"{lavoro}/zona.json"], capture_output=True, text=True)
    zona = json.load(open(f"{lavoro}/zona.json")) if os.path.exists(f"{lavoro}/zona.json") else {}
    esito = {"id": ident, "rubrica": "chi-era", "materiale": mpath, "video": finale, "foglio": f"{lavoro}/foglio.jpg",
             "durata_s": round(dur, 2), "scaletta": scaletta, "volume": fatto, "tempi_s": tempi, "check_avvisi": avvisi,
             "zona_sicura": zona.get("esito"), "frasi_vietate": zona.get("frasi_vietate")}
    json.dump(esito, open(f"{lavoro}/esito.json", "w"), ensure_ascii=False, indent=1)
    print(json.dumps(esito, ensure_ascii=False, indent=1), flush=True)


if __name__ == "__main__":
    main()
