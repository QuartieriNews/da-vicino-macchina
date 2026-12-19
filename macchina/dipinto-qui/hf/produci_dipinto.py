"""Un reel di «Dipinto qui» dall'inizio alla fine, su HyperFrames: scheda → quadro (motori dei pittori) → progetto →
controllo → render → volume → foglio dei fotogrammi → zona sicura.

  python3 produci_dipinto.py <slug> <cartella di lavoro> [--schede <schede.json>]

Schede: copioni/dipinto-qui/schede.json del magazzino (una per identificativo). Foto e musica sono già nel magazzino:
nessuna spesa e nessuna richiesta a Wikimedia. Didascalia: quella della galleria «Dipinto qui · 90 reel»
(macchina/pubblica/dipinto90.html), copiata in didascalia.txt.

Uscita nella cartella di lavoro: <slug>.mp4, foglio.jpg (12 fotogrammi da guardare con Read), check.json, zona.json,
didascalia.txt ed esito.json. Si ferma se il controllo di HyperFrames trova errori.
"""
import html
import json
import os
import re
import shutil
import subprocess
import sys
import time

HFDIR = os.path.dirname(os.path.abspath(__file__))
DQ = os.path.dirname(HFDIR)
MACCHINA = os.path.dirname(DQ)
sys.path.insert(0, f"{MACCHINA}/quiz")
from produci import HFV, foglio, gsap, sh  # noqa: E402

MAG = os.environ.get("MAGAZZINO", "/home/claude/da-vicino-materiali")


def assicura(rel):
    """Nel magazzino clonato in modo sparso, aggiunge i file che mancano (senza scaricare tutto il resto)."""
    manca = [r for r in rel if r and not os.path.exists(f"{MAG}/{r}")]
    if not manca:
        return
    sc = f"{MAG}/.git/info/sparse-checkout"
    if not os.path.exists(sc):
        raise SystemExit(f"mancano nel magazzino: {manca}")
    with open(sc, "a") as f:
        f.write("".join(f"/{r}\n" for r in manca))
    subprocess.run(["git", "-C", MAG, "read-tree", "-mu", "HEAD"], check=True)
    ancora = [r for r in manca if not os.path.exists(f"{MAG}/{r}")]
    if ancora:
        raise SystemExit(f"mancano nel magazzino anche dopo il checkout: {ancora}")


def didascalia(slug):
    g = f"{MACCHINA}/pubblica/dipinto90.html"
    if not os.path.exists(g):
        return None
    m = re.search(r'<pre id="cap-' + re.escape(slug) + r'">(.*?)</pre>', open(g).read(), re.S)
    return html.unescape(m.group(1)) if m else None


def main():
    slug, lavoro = sys.argv[1], os.path.abspath(sys.argv[2])
    schede = sys.argv[sys.argv.index("--schede") + 1] if "--schede" in sys.argv else f"{MAG}/copioni/dipinto-qui/schede.json"
    os.makedirs(lavoro, exist_ok=True)
    tempi = {}
    t = time.time()
    if not os.path.exists(schede):
        assicura([os.path.relpath(schede, MAG)])
    S = json.load(open(schede))[slug]
    assicura([f"immagini/{S['photo']}", "musica/dipinto-qui-pianoforte-lento-01.mp3"])
    gsap()
    json.dump(S, open(f"{lavoro}/scheda.json", "w"), ensure_ascii=False, indent=1)
    os.environ["MAGAZZINO"] = MAG
    env = dict(os.environ)
    # 1 · il quadro che nasce (motori dei pittori), il quadro finito, la foto e la parete
    q = f"{lavoro}/quadro"
    subprocess.run(["python3", f"{DQ}/quadro.py", f"{lavoro}/scheda.json", q], check=True, env=env)
    tempi["quadro"] = round(time.time() - t, 1)
    # 2 · progetto HyperFrames e generatore
    hf = f"{lavoro}/hf"
    if os.path.exists(hf):
        shutil.rmtree(hf)
    _, tempi["init"] = sh(["npx", "-y", f"hyperframes@{HFV}", "init", hf, "--skip-skills", "--non-interactive", "--resolution", "portrait"],
                          cwd=lavoro, timeout=600)
    for f in os.listdir(f"{hf}/compositions") if os.path.isdir(f"{hf}/compositions") else []:
        os.remove(f"{hf}/compositions/{f}")
    p, tempi["generatore"] = sh(["python3", f"{HFDIR}/crea_hf_dipinto.py", f"{lavoro}/scheda.json", q, hf], timeout=600)
    scaletta = json.loads(p.stdout.strip().splitlines()[-1])
    # 3 · controllo di HyperFrames: zero errori, altrimenti ci si ferma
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
    # 4 · render (una ripresa se si blocca)
    grezzo = f"{lavoro}/grezzo.mp4"
    for prova in (1, 2):
        try:
            _, tempi[f"render{prova}"] = sh(["npx", "-y", f"hyperframes@{HFV}", "render", "--crf", "18", "-o", grezzo], cwd=hf, timeout=1800)
            break
        except (SystemExit, subprocess.TimeoutExpired) as e:
            print(f"render {prova} non riuscito: {str(e)[:500]}", flush=True)
            if prova == 2:
                raise SystemExit("render non riuscito due volte")
    # 5 · volume −14 LUFS, foglio dei fotogrammi, zona sicura
    sys.path.insert(0, f"{MACCHINA}/codice")
    import correzioni
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", grezzo],
                               capture_output=True, text=True).stdout)
    finale = f"{lavoro}/{slug}.mp4"
    fatto = correzioni.correggi(grezzo, {"durata_s": dur}, finale)
    os.remove(grezzo)
    foglio(finale, f"{lavoro}/foglio.jpg")
    subprocess.run(["python3", f"{MACCHINA}/codice/zona_sicura.py", finale, "--json", f"{lavoro}/zona.json"],
                   capture_output=True, text=True)
    zona = json.load(open(f"{lavoro}/zona.json")) if os.path.exists(f"{lavoro}/zona.json") else {}
    cap = didascalia(slug)
    if cap:
        open(f"{lavoro}/didascalia.txt", "w").write(cap)
    esito = {"id": slug, "rubrica": "dipinto-qui", "video": finale, "foglio": f"{lavoro}/foglio.jpg", "durata_s": round(dur, 2),
             "scaletta": scaletta, "volume": fatto, "tempi_s": tempi, "check_avvisi": avvisi, "didascalia": bool(cap),
             "zona_sicura": zona.get("esito"), "frasi_vietate": zona.get("frasi_vietate")}
    json.dump(esito, open(f"{lavoro}/esito.json", "w"), ensure_ascii=False, indent=1)
    print(json.dumps(esito, ensure_ascii=False, indent=1), flush=True)


if __name__ == "__main__":
    main()
