"""Correzioni automatiche in codice (gratuite), fatte prima del revisore del reel.

1. Volume: normalizzazione a -14 LUFS con picco massimo -1,5 dBTP (loudnorm a due passaggi).
2. Coda: se dopo l'ultima frase della voce restano più di 3 s, il video si taglia a fine voce + 2,5 s,
   con dissolvenza dell'audio nell'ultimo mezzo secondo.
Funzionano anche sui reel già finiti, senza i materiali di partenza.

Uso: python3 -I correzioni.py <video_in> <misure.json> <video_out>
"""
import json
import re
import subprocess
import sys

LUFS = -14.0
TP = -1.5
CODA_MAX = 3.0
CODA_TENUTA = 2.5


def misura_loudnorm(path):
    err = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", path, "-af",
                          f"loudnorm=I={LUFS}:TP={TP}:LRA=11:print_format=json", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    blocco = err[err.rfind("{"):err.rfind("}") + 1]
    return json.loads(blocco)


def correggi(src, misure, dst):
    fatto = []
    durata = misure["durata_s"]
    fine = misure.get("voce", {}).get("fine_voce_s")
    taglio = None
    if fine is not None and durata - fine > CODA_MAX:
        taglio = round(fine + CODA_TENUTA, 2)
        fatto.append(f"coda accorciata da {round(durata - fine, 1)} s a {CODA_TENUTA} s")
    ln = misura_loudnorm(src)
    af = (f"loudnorm=I={LUFS}:TP={TP}:LRA=11:measured_I={ln['input_i']}:measured_TP={ln['input_tp']}:"
          f"measured_LRA={ln['input_lra']}:measured_thresh={ln['input_thresh']}:offset={ln['target_offset']}:"
          f"linear=true")
    if taglio:
        af += f",afade=t=out:st={taglio - 0.5}:d=0.5"
    cmd = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-i", src]
    if taglio:
        cmd += ["-t", str(taglio)]
    cmd += ["-af", af, "-ar", "48000", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
            "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", dst]
    subprocess.run(cmd, check=True)
    fatto.append(f"volume portato a {LUFS} LUFS, picco {TP} dBTP (prima {ln['input_i']} LUFS, picco {ln['input_tp']})")
    return fatto


if __name__ == "__main__":
    src, mis, dst = sys.argv[1:4]
    print(json.dumps(correggi(src, json.load(open(mis)), dst), ensure_ascii=False))
