"""Controlli gratuiti su tutti i reel dell'inventario, in ordine (prima i quiz). Riprende da dove si è fermato.
Rispetto a controlli.controlla: immagini ferme e cambi di scena in un solo passaggio su video ridotto (più veloce),
trascrizione con il modello «base» (più veloce di «small»)."""
import json, os, re, subprocess, sys, time
os.environ.setdefault("WHISPER_MODELLO", "base")
sys.path.insert(0, "/home/claude/macchina/codice")
import controlli, schermo, regole, yaml

OUT = "/home/claude/macchina/innesto/misure"
os.makedirs(OUT, exist_ok=True)
ACC = yaml.safe_load(open("/home/claude/macchina/dati/account.yaml"))
ORDINE = {"il-quizzone": 0, "una-e-falsa": 0, "chi-era": 1, "vip-del-quartiere": 2, "scritto-qui": 3, "dipinto-qui": 4}


def fermi_e_tagli(path):
    err = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-threads", "2", "-i", path, "-map", "0:v:0", "-vf",
                          "scale=360:-2,freezedetect=n=-50dB:d=8,scdet=threshold=12", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    starts = [float(x) for x in re.findall(r"freeze_start: ([\d.]+)", err)]
    durs = [float(x) for x in re.findall(r"freeze_duration: ([\d.]+)", err)]
    return ([{"da_s": round(s, 1), "durata_s": round(d, 1)} for s, d in zip(starts, durs)],
            len(re.findall(r"lavfi.scd.time: ([\d.]+)", err)))


def misura(r):
    p = r["file"]
    m = controlli.probe(p)
    m.update(controlli.volume(p))
    m["fermi_oltre_8s"], m["tagli"] = fermi_e_tagli(p)
    m["voce"] = controlli.trascrivi(p)
    fv = m["voce"]["fine_voce_s"]
    m["coda_s"] = round(m["durata_s"] - fv, 1) if fv is not None else None
    m["tagli_al_minuto"] = round(m["tagli"] / (m["durata_s"] / 60), 1) if m["durata_s"] else None
    m["schermo"] = schermo.fasce(p)
    avvisi = []
    if m["picco_dbfs"] is not None and m["picco_dbfs"] > -1.0:
        avvisi.append(f"picco audio {m['picco_dbfs']} dBFS: abbassare il volume (limite -1 dBFS)")
    if m["loudness_lufs"] is not None and abs(m["loudness_lufs"] + 14) > 2:
        avvisi.append(f"volume medio {m['loudness_lufs']} LUFS: portarlo a -14")
    if m["coda_s"] is not None and m["coda_s"] > 3:
        avvisi.append(f"coda di {m['coda_s']} s dopo l'ultima frase: tagliarla a 2,5 s")
    for f in m["fermi_oltre_8s"]:
        avvisi.append(f"immagine ferma {f['durata_s']} s da {f['da_s']} s")
    m["avvisi"] = avvisi
    ok, perche = regole.nome_in_apertura(m, ACC[r["account"]])
    m["regola_nomi"] = {"ok": ok, "perche": perche}
    m["modello_voce"] = os.environ["WHISPER_MODELLO"]
    return m


if __name__ == "__main__":
    inv = json.load(open("/home/claude/macchina/innesto/inventario.json"))
    inv.sort(key=lambda r: (ORDINE[r["rubrica"]], r["id"]))
    fatti = 0
    for i, r in enumerate(inv):
        dst = f"{OUT}/{r['id']}.json"
        if os.path.exists(dst):
            continue
        t = time.time()
        try:
            m = misura(r)
            m["id"] = r["id"]
            json.dump(m, open(dst, "w"), ensure_ascii=False, indent=1)
            fatti += 1
            print(f"{time.strftime('%H:%M:%S')} {i + 1}/{len(inv)} {r['id']} {time.time() - t:.0f}s"
                  f" nomi={m['regola_nomi']['ok']} avvisi={len(m['avvisi'])}", flush=True)
        except Exception as e:
            print(f"{time.strftime('%H:%M:%S')} {i + 1}/{len(inv)} {r['id']} ERRORE {str(e)[:150]}", flush=True)
    print("FINE", fatti, flush=True)
