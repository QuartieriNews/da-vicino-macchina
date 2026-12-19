"""Un reel di «Scritto qui» dall'inizio alla fine, su HyperFrames: impianto del vecchio motore → voce e immagini dal
magazzino → tempi delle parole → sfondo (foto, disegni, effetti, audio) → scritte in HTML → controllo → render →
volume → foglio dei fotogrammi → zona sicura.

  python3 produci_scritto.py <id del registro, es. scritto-qui-centocelle-01-teorema-incompletezza> <cartella di lavoro>

Il vecchio motore (render.py, fx.py, graphics.py, episodes*.py…) è in macchina/scritto-qui/motore/ e si installa in
/home/claude/scritto-qui se manca. Voce e immagini vengono dal magazzino: nessuna spesa e nessuna richiesta a Wikimedia.
Se un'immagine non è nel magazzino lo script si ferma e la nomina.
Uscita: <id>.mp4, foglio.jpg (12 fotogrammi da guardare con Read), check.json, zona.json, didascalia.txt, esito.json.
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
SQ = os.path.dirname(HFDIR)
MACCHINA = os.path.dirname(SQ)
sys.path.insert(0, f"{MACCHINA}/quiz")
from produci import HFV, foglio, gsap, sh  # noqa: E402

MAG = os.environ.get("MAGAZZINO", "/home/claude/da-vicino-materiali")
ROOT = os.environ.get("SCRITTO_QUI", "/home/claude/scritto-qui")
VOCE0 = {"1": "umbriel", "2": "vindemiatrix", "3": "umbriel"}   # le prime puntate non hanno voice_name


def assicura(rel):
    manca = [r for r in rel if r and not os.path.exists(f"{MAG}/{r}")]
    if not manca:
        return
    with open(f"{MAG}/.git/info/sparse-checkout", "a") as f:
        f.write("".join(f"/{r}\n" for r in manca))
    subprocess.run(["git", "-C", MAG, "read-tree", "-mu", "HEAD"], check=True)
    ancora = [r for r in manca if not os.path.exists(f"{MAG}/{r}")]
    if ancora:
        raise SystemExit(f"mancano nel magazzino: {ancora}")


def impianto():
    if not os.path.exists(f"{ROOT}/scripts/render.py"):
        shutil.copytree(f"{SQ}/motore", ROOT, dirs_exist_ok=True)
    for d in ("dl/img", "dl/voce", "dl/music", "work", "out"):
        os.makedirs(f"{ROOT}/{d}", exist_ok=True)
    if not os.path.exists(f"{ROOT}/dl/music/racconto.mp3"):
        assicura(["musica/scritto-qui-racconto-chitarra-pianoforte-01.mp3"])
        shutil.copy(f"{MAG}/musica/scritto-qui-racconto-chitarra-pianoforte-01.mp3", f"{ROOT}/dl/music/racconto.mp3")


def puntata(rid):
    """L'id del registro (numeri a due cifre) → la chiave della puntata in episodes.py."""
    sys.path.insert(0, f"{ROOT}/scripts")
    import episodes
    nid = re.sub(r"-0(\d)-", r"-\1-", rid).replace("scritto-qui-trieste-salario-", "scritto-qui-trieste-")
    for k, e in episodes.EP.items():
        if e["slug"] in (rid, nid):
            return k, e
    raise SystemExit(f"puntata non trovata per {rid}")


def main():
    rid, lavoro = sys.argv[1], os.path.abspath(sys.argv[2])
    os.makedirs(lavoro, exist_ok=True)
    os.environ["MAGAZZINO"], os.environ["SCRITTO_QUI"] = MAG, ROOT
    tempi = {}
    t = time.time()
    impianto()
    gsap()
    k, e = puntata(rid)
    # 1 · voce dal magazzino (la lettura finale del reel) e tempi delle parole
    nome = (e.get("voice_name") or VOCE0.get(k, "")).lower()
    voce = f"voci/{rid}-{nome}.mp3"
    assicura([voce])
    for v in {e["voice_src"], e["voice"]}:
        shutil.copy(f"{MAG}/{voce}", f"{ROOT}/dl/voce/{v}.mp3")
    testo = " ".join(c.replace("|", " ") for c in e["chunks"])
    p = subprocess.run(["python3", "-I", f"{ROOT}/scripts/galign2.py", e["voice"], testo], cwd=f"{ROOT}/scripts",
                       capture_output=True, text=True)
    allin = (p.stdout.strip().splitlines() or [""])[0]
    print(allin, flush=True)
    if p.returncode:
        raise SystemExit(f"allineamento non riuscito: {p.stderr[-800:]}")
    # 2 · immagini dal magazzino, disegni rifatti
    p = subprocess.run(["python3", "-I", f"{ROOT}/scripts/dal_magazzino.py", k], cwd=f"{ROOT}/scripts", capture_output=True, text=True)
    imm = json.loads(p.stdout.strip().splitlines()[-1])
    if imm["mancano"]:
        raise SystemExit(f"immagini che non sono nel magazzino: {imm['mancano']}")
    tempi["preparazione"] = round(time.time() - t, 1)
    # 3 · sfondo e audio dal vecchio motore
    _, tempi["sfondo"] = sh(["python3", "-I", f"{HFDIR}/sfondo.py", k, f"{lavoro}/sfondo"], timeout=1800)
    # 4 · progetto HyperFrames
    hf = f"{lavoro}/hf"
    if os.path.exists(hf):
        shutil.rmtree(hf)
    _, tempi["init"] = sh(["npx", "-y", f"hyperframes@{HFV}", "init", hf, "--skip-skills", "--non-interactive", "--resolution", "portrait"],
                          cwd=lavoro, timeout=600)
    for f in os.listdir(f"{hf}/compositions") if os.path.isdir(f"{hf}/compositions") else []:
        os.remove(f"{hf}/compositions/{f}")
    p, tempi["generatore"] = sh(["python3", f"{HFDIR}/crea_hf_scritto.py", f"{lavoro}/sfondo", hf], timeout=600)
    scaletta = json.loads(p.stdout.strip().splitlines()[-1])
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
        except (SystemExit, subprocess.TimeoutExpired) as ex:
            print(f"render {prova} non riuscito: {str(ex)[:500]}", flush=True)
            if prova == 2:
                raise SystemExit("render non riuscito due volte")
    # 5 · volume −14 LUFS, foglio, zona sicura, didascalia della galleria
    sys.path.insert(0, f"{MACCHINA}/codice")
    import correzioni
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", grezzo],
                               capture_output=True, text=True).stdout)
    finale = f"{lavoro}/{rid}.mp4"
    fatto = correzioni.correggi(grezzo, {"durata_s": dur}, finale)
    os.remove(grezzo)
    foglio(finale, f"{lavoro}/foglio.jpg")
    subprocess.run(["python3", f"{MACCHINA}/codice/zona_sicura.py", finale, "--json", f"{lavoro}/zona.json"], capture_output=True, text=True)
    zona = json.load(open(f"{lavoro}/zona.json")) if os.path.exists(f"{lavoro}/zona.json") else {}
    cap = None
    g = f"{MACCHINA}/storie/scritto/galleria.html"
    if os.path.exists(g):
        acc, n, slug = re.match(r"scritto-qui-(.+?)-0?(\d+)-(.+)$", rid).groups()
        m = re.search(r'<pre id="cap-' + re.escape(f"{acc}-{n}-{slug}") + r'">(.*?)</pre>', open(g).read(), re.S)
        cap = html.unescape(m.group(1)) if m else None
    if cap:
        open(f"{lavoro}/didascalia.txt", "w").write(cap)
    esito = {"id": rid, "puntata": k, "rubrica": "scritto-qui", "video": finale, "foglio": f"{lavoro}/foglio.jpg",
             "durata_s": round(dur, 2), "allineamento": allin, "scaletta": scaletta, "volume": fatto, "tempi_s": tempi,
             "check_avvisi": avvisi, "didascalia": bool(cap), "zona_sicura": zona.get("esito"), "frasi_vietate": zona.get("frasi_vietate")}
    json.dump(esito, open(f"{lavoro}/esito.json", "w"), ensure_ascii=False, indent=1)
    print(json.dumps(esito, ensure_ascii=False, indent=1), flush=True)


if __name__ == "__main__":
    main()
