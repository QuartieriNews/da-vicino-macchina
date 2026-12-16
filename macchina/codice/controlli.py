"""Controlli in codice sui reel (gratuiti): misure tecniche + trascrizione della voce.

Uso: python3 -I controlli.py <cartella_video> <cartella_uscita>
Per ogni video scrive <uscita>/<nome>.json con misure e trascrizione.
Si puo' rilanciare: salta i video gia' fatti.
"""
import json
import os
import re
import subprocess
import sys


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


def probe(path):
    out = run(["ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_streams", path]).stdout
    d = json.loads(out)
    v = next(s for s in d["streams"] if s["codec_type"] == "video")
    return {
        "durata_s": round(float(d["format"]["duration"]), 2),
        "larghezza": v["width"],
        "altezza": v["height"],
        "audio": any(s["codec_type"] == "audio" for s in d["streams"]),
    }


def volume(path):
    err = run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-af", "ebur128=peak=true", "-f", "null", "-"]).stderr
    lufs = re.findall(r"I:\s+(-?[\d.]+) LUFS", err)
    peak = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", err)
    return {
        "loudness_lufs": float(lufs[-1]) if lufs else None,
        "picco_dbfs": float(peak[-1]) if peak else None,
    }


def fermi(path, soglia_s=8.0):
    """Tratti in cui l'immagine resta ferma (freezedetect)."""
    err = run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-vf",
               f"freezedetect=n=-50dB:d={soglia_s}", "-map", "0:v:0", "-f", "null", "-"]).stderr
    starts = [float(x) for x in re.findall(r"freeze_start: ([\d.]+)", err)]
    durs = [float(x) for x in re.findall(r"freeze_duration: ([\d.]+)", err)]
    return [{"da_s": round(s, 1), "durata_s": round(d, 1)} for s, d in zip(starts, durs)]


def tagli(path):
    """Numero di cambi di scena (scdet)."""
    err = run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-vf", "scdet=threshold=12",
               "-map", "0:v:0", "-f", "null", "-"]).stderr
    return len(re.findall(r"lavfi.scd.time: ([\d.]+)", err))


_model = None


def trascrivi(path):
    global _model
    if _model is None:
        from faster_whisper import WhisperModel
        _model = WhisperModel(os.environ.get("WHISPER_MODELLO", "small"), device="cpu", compute_type="int8")
    import numpy as np
    raw = subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-i", path, "-ac", "1", "-ar", "16000",
                          "-f", "f32le", "-"], capture_output=True).stdout
    audio = np.frombuffer(raw, dtype=np.float32)
    segs, _info = _model.transcribe(audio, language="it", vad_filter=True, beam_size=1)
    segs = list(segs)
    testo = " ".join(s.text.strip() for s in segs)
    return {
        "testo": testo,
        "segmenti": [{"da": round(s.start, 1), "a": round(s.end, 1), "t": s.text.strip()} for s in segs],
        "fine_voce_s": round(segs[-1].end, 1) if segs else None,
        "inizio_voce_s": round(segs[0].start, 1) if segs else None,
    }


def controlla(path):
    m = probe(path)
    m.update(volume(path))
    m["fermi_oltre_8s"] = fermi(path)
    m["tagli"] = tagli(path)
    m["voce"] = trascrivi(path)
    fv = m["voce"]["fine_voce_s"]
    m["coda_s"] = round(m["durata_s"] - fv, 1) if fv is not None else None
    m["tagli_al_minuto"] = round(m["tagli"] / (m["durata_s"] / 60), 1) if m["durata_s"] else None
    # avvisi oggettivi (diventano modifiche gratuite)
    avvisi = []
    if m["picco_dbfs"] is not None and m["picco_dbfs"] > -1.0:
        avvisi.append(f"picco audio {m['picco_dbfs']} dBFS: abbassare il volume (limite -1 dBFS)")
    if m["coda_s"] is not None and m["coda_s"] > 3.0:
        avvisi.append(f"coda finale di {m['coda_s']} s dopo la voce: accorciare sotto i 3 s")
    for f in m["fermi_oltre_8s"]:
        avvisi.append(f"immagine ferma {f['durata_s']} s da {f['da_s']} s: aggiungere movimento o un cambio")
    m["avvisi"] = avvisi
    return m


def main():
    src, dst = sys.argv[1], sys.argv[2]
    os.makedirs(dst, exist_ok=True)
    for name in sorted(os.listdir(src)):
        if not name.endswith(".mp4"):
            continue
        out = os.path.join(dst, name[:-4] + ".json")
        if os.path.exists(out):
            continue
        m = controlla(os.path.join(src, name))
        with open(out, "w") as fh:
            json.dump(m, fh, ensure_ascii=False, indent=1)
        print(name, m["durata_s"], "s", len(m["avvisi"]), "avvisi", flush=True)


if __name__ == "__main__":
    main()
