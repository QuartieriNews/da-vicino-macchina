"""Un VIP dall'inizio alla fine, su HyperFrames: copione v2 → scheda pronta → mappe → progetto → controllo → render →
volume → foglio dei fotogrammi → zona sicura.

  python3 produci_vip.py <slug> <cartella di lavoro> [--dati <cartella>]

Copioni: i 129 VIP già scritti (pagina «Tutti i reel VIP», cartella dati/), copiati nel magazzino in copioni/vip/
(specs.json, nomi.json, parole.json, kit.json). Voce, musica, foto ed effetti sono già nel magazzino: nessuna spesa.
Serve l'impianto del vecchio motore in /home/claude (vip/, rubriche/, davicino/), che questo script prepara da
macchina/vip/albero/ se manca (font, icone Tabler, contorni del mondo: scarichi gratuiti da npm e GitHub).

Uscita nella cartella di lavoro: <slug>.mp4, foglio.jpg (12 fotogrammi da guardare con Read), check.json, zona.json,
didascalia.txt (quella del copione) ed esito.json. Si ferma se il controllo di HyperFrames trova errori.
"""
import json
import os
import shutil
import subprocess
import sys
import time

HFDIR = os.path.dirname(os.path.abspath(__file__))
VIP = os.path.dirname(HFDIR)
MACCHINA = os.path.dirname(VIP)
sys.path.insert(0, f"{MACCHINA}/quiz")
from produci import HFV, foglio, gsap, sh  # noqa: E402

MAG = os.environ.get("MAGAZZINO", "/home/claude/da-vicino-materiali")
CASA = "/home/claude"


def impianto(dati):
    """Il vecchio motore dei VIP (temi, mappe, font, icone) in /home/claude, come lo vuole crea_hf_vip.py."""
    if not os.path.isdir(f"{CASA}/vip/v2/fonts/ttf") or not os.path.isdir(f"{CASA}/vip/v2/icons/package/icons/outline"):
        shutil.copytree(f"{VIP}/albero", CASA, dirs_exist_ok=True)
        p, _ = sh(["python3", f"{CASA}/vip/v2/ripristino.py", "impianto", "--senza-venv"], timeout=1800, check=False)
        print(p.stdout[-1500:], p.stderr[-800:], flush=True)
    kit = f"{CASA}/davicino/kit/kit.json"
    if not os.path.exists(kit) and os.path.exists(f"{dati}/kit.json"):
        os.makedirs(os.path.dirname(kit), exist_ok=True)
        shutil.copy(f"{dati}/kit.json", kit)
    ua = os.path.expanduser("~/.config/davicino/user-agent")
    if not os.path.exists(ua):
        os.makedirs(os.path.dirname(ua), exist_ok=True)
        open(ua, "w").write("DaVicinoBot/1.0 (Quartieri News; Riccardo Benvenuti; info@quartierinews.it) reel di quartiere\n")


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


def main():
    slug, lavoro = sys.argv[1], os.path.abspath(sys.argv[2])
    dati = sys.argv[sys.argv.index("--dati") + 1] if "--dati" in sys.argv else f"{MAG}/copioni/vip"
    os.makedirs(lavoro, exist_ok=True)
    tempi = {}
    t = time.time()
    if not os.path.exists(f"{dati}/specs.json"):
        assicura([f"copioni/vip/{f}" for f in ("specs.json", "nomi.json", "parole.json", "kit.json")])
    impianto(dati)
    gsap()
    S = json.load(open(f"{dati}/specs.json"))[slug]
    effetti = [f"effetti/{f}" for f in ("vip-whoosh-01.mp3", "vip-whoosh-02.mp3", "vip-pop-02.mp3", "vip-tick-01.mp3",
                                        "vip-thud-01.mp3", "vip-ding-01.mp3")]
    assicura(["immagini/catalogo-vip.csv", "immagini/catalogo-quiz.csv"] + effetti)
    # 1 · scheda pronta dal copione (foto e crediti, voce, musica, tempi delle parole, colore della pagina)
    pronta = f"{lavoro}/scheda.json"
    env = dict(os.environ, MAGAZZINO=MAG)
    subprocess.run(["python3", f"{HFDIR}/da_v2.py", slug, dati, pronta], check=True, env=env)
    sc = json.load(open(pronta))
    file_ = [sc.get("voce_file"), sc.get("music")] + [p["file"] for p in sc.get("pics", {}).values()]
    assicura([os.path.relpath(f, MAG) for f in file_ if f])
    tempi["scheda"] = round(time.time() - t, 1)
    # 2 · progetto HyperFrames, mappe, generatore
    hf = f"{lavoro}/hf"
    if os.path.exists(hf):
        shutil.rmtree(hf)
    _, tempi["init"] = sh(["npx", "-y", f"hyperframes@{HFV}", "init", hf, "--skip-skills", "--non-interactive", "--resolution", "portrait"],
                          cwd=lavoro, timeout=600)
    _, tempi["mappe"] = sh(["python3", f"{HFDIR}/mappe.py", pronta, f"{hf}/assets"], timeout=600)
    _, tempi["generatore"] = sh(["python3", f"{HFDIR}/crea_hf_vip.py", pronta, hf], timeout=600)
    scaletta = json.load(open(f"{hf}/scaletta.json"))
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
    if S.get("caption"):
        open(f"{lavoro}/didascalia.txt", "w").write(S["caption"])
    esito = {"id": slug, "rubrica": "vip-del-quartiere", "video": finale, "foglio": f"{lavoro}/foglio.jpg", "durata_s": round(dur, 2),
             "scaletta": scaletta, "volume": fatto, "tempi_s": tempi, "check_avvisi": avvisi,
             "zona_sicura": zona.get("esito"), "frasi_vietate": zona.get("frasi_vietate")}
    json.dump(esito, open(f"{lavoro}/esito.json", "w"), ensure_ascii=False, indent=1)
    print(json.dumps(esito, ensure_ascii=False, indent=1), flush=True)


if __name__ == "__main__":
    main()
