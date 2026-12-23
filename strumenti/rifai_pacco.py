#!/usr/bin/env python3
"""Mette nel pacco la versione 2027 di un reel che c'è già (revisione delle rubriche, approvata da Riccardo il 23/12).

  python3 strumenti/rifai_pacco.py <id> <video> [--risposta "<testo>"] [--variante <nome>] [--uscite /home/claude/uscite]

Sostituisce il file della riga di uscite.json con lo stesso id (solo dal 1/1/2027 in poi), ricodificato come pubblica/pacco.py
(−14 LUFS, H.264 crf 24, max 2600k, faststart). Con --risposta aggiunge in fondo alla didascalia la riga «Risposta del
raddoppio: …» (Il Quizzone: nel reel c'è «La risposta è in fondo alla didascalia»). Con --variante scrive il campo «variante»
(test di gennaio: perche-chiusura-A/B, chiera-cartello-A/B). Segna «rifatto_2027» con la data. Non fa commit: li fa chi lo usa,
dopo aver guardato il risultato (git add --sparse, commit, push sul ramo uscite).
"""
import argparse, datetime, json, os, subprocess

ap = argparse.ArgumentParser()
ap.add_argument("id"); ap.add_argument("video")
ap.add_argument("--risposta"); ap.add_argument("--variante")
ap.add_argument("--cta", help="Perché…? chiusura B: la richiesta finale, al posto di «Quale vuoi scoprire? Scrivilo nei commenti.» in didascalia")
ap.add_argument("--solo-didascalia", action="store_true", help="non tocca il video, aggiorna solo la riga")
ap.add_argument("--uscite", default="/home/claude/uscite")
a = ap.parse_args()

U = os.path.join(a.uscite, "uscite.json")
rows = json.load(open(U))
hit = [r for r in rows if r["id"] == a.id and r["data"] >= "2027-01-01"]
assert len(hit) == 1, f"{a.id}: {len(hit)} righe dal 1/1"
r = hit[0]
assert r["formato"] == "reel", r["formato"]
dst = os.path.join(a.uscite, r["file"])
if not a.solo_didascalia and not os.path.exists(dst):
    subprocess.run(["git", "-C", a.uscite, "sparse-checkout", "add", "/" + r["file"]], check=True)
tmp = dst + ".tmp.mp4"
if not a.solo_didascalia:
  subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", a.video, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000",
                "-vf", "scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2,setsar=1",
                "-c:v", "libx264", "-preset", "veryfast", "-crf", "24", "-maxrate", "2600k", "-bufsize", "5200k",
                "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-ar", "48000", "-movflags", "+faststart", tmp], check=True)
if not a.solo_didascalia:
    os.replace(tmp, dst)
if a.cta:
    vecchia = "Quale vuoi scoprire? Scrivilo nei commenti."
    if vecchia in r["didascalia"]:
        r["didascalia"] = r["didascalia"].replace(vecchia, a.cta.strip(), 1)
if not a.risposta and r["rubrica"] == "Il Quizzone":
    sp = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "macchina", "officina", "specs", a.id + ".json")
    if os.path.exists(sp):
        a.risposta = json.load(open(sp)).get("rad_risposta")
    assert a.risposta, f"{a.id}: manca la risposta del raddoppio (--risposta o rad_risposta nella scheda)"
if a.risposta:
    d = r["didascalia"].rstrip()
    if "Risposta del raddoppio:" not in d:
        r["didascalia"] = d + "\n\nRisposta del raddoppio: " + a.risposta.strip()
if a.variante:
    r["variante"] = a.variante
r["rifatto_2027"] = datetime.date.today().isoformat()
open(U, "w").write(json.dumps(rows, indent=1, ensure_ascii=False))
print(json.dumps({"id": a.id, "data": r["data"], "file": r["file"], "MB": round(os.path.getsize(dst) / 1e6, 1) if os.path.exists(dst) else None,
                  "variante": r.get("variante"), "risposta": bool(a.risposta)}, ensure_ascii=False))
