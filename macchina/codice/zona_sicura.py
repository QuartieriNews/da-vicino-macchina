"""Controllo dei testi a schermo per i reel di ogni rubrica, anche quelli non fatti con HyperFrames (regia, 18/12).

  python3 codice/zona_sicura.py <video.mp4> [--json out.json] [--fotogrammi 24] [--solo-frasi]

--solo-frasi: solo le frasi vietate. Per i reel fatti con HyperFrames (i quiz), dove la zona sicura l'ha già controllata
`hyperframes check` e le decorazioni del terzo basso (il tavolo di Una è falsa, lo studio del Quizzone) sono volute.

Porta a tutti i motori (Chi era?, VIP, Scritto qui, Dipinto qui…) i due controlli che HyperFrames fa da solo sui quiz:
1. **Zona sicura** di Instagram Reels, TikTok e Shorts: il testo da leggere sta tra 288 e 1248 px in verticale; sotto i 1248
   px (didascalia, nome dell'account) e nella colonna destra dei pulsanti (x > 888 tra 840 e 1248 px) viene coperto.
   Su 24 fotogrammi si leggono con tesseract (gratuito) le due fasce e si segnala il testo trovato.
2. **Frasi vietate** su tutto lo schermo: la riga «realizzati con l'IA» (decisione di Riccardo del 26/11), «Ogni martedì»
   per Chi era? (dal 18/12 esce due volte a settimana).
Esito: «errore» (una frase vietata: il reel non passa il cancello), «fuori zona» (testo da leggere fuori zona in più di un
terzo dei fotogrammi: blocca i quiz; per Chi era? e VIP, che oggi hanno i sottotitoli sotto i 1248 px, finché il loro
montaggio non è corretto è solo una nota per Riccardo), «avviso» (poco testo fuori zona, per esempio un credito) o «ok».
"""
import json
import os
import re
import subprocess
import sys
import tempfile

# tolleranti agli errori di lettura di tesseract («con|'lA», «conl'lA» per «con l'IA»)
VIETATE = [(re.compile(r"realizzat\w*\s*con\W*l\W*[il1|]a\b|\(\s*[il1|]a\s*\)|intelligenza artificiale", re.I), "riga «fatto con l'IA» (tolta il 26/11)"),
           (re.compile(r"ogni marted", re.I), "«Ogni martedì»: Chi era? esce due volte a settimana dal 18/12")]


def durata(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p],
                                capture_output=True, text=True).stdout)


def ocr(png, psm=11):
    """Parole lette (testo, confidenza, x, y, larghezza, altezza) con tesseract: italiano non c'è, si usa l'inglese."""
    out = subprocess.run(["tesseract", png, "-", "--psm", str(psm), "-l", "eng", "tsv"], capture_output=True, text=True).stdout
    righe = []
    for r in out.splitlines()[1:]:
        c = r.split("\t")
        if len(c) < 12 or not c[11].strip():
            continue
        try:
            conf = float(c[10])
        except ValueError:
            continue
        righe.append((c[11].strip(), conf, int(c[6]), int(c[7]), int(c[8]), int(c[9])))
    return righe


def parole_vere(righe, conf=70):
    return [r for r in righe if r[1] >= conf and len(re.sub(r"[^A-Za-zÀ-ÿ]", "", r[0])) >= 3]


def controlla(video, n=24, solo_frasi=False):
    d = durata(video)
    tmp = tempfile.mkdtemp()
    fuori, vietate, campioni = [], [], []
    for i in range(n):
        t = d * (i + 0.5) / n
        f = f"{tmp}/f{i:02d}.png"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", video, "-frames:v", "1", "-vf", "scale=1080:1920", f], check=True)
        # tutto lo schermo, per le frasi vietate (righe intere)
        testo = " ".join(r[0] for r in ocr(f, psm=3))
        for rx, perche in VIETATE:
            if rx.search(testo):
                vietate.append({"t": round(t, 1), "perche": perche})
        # fascia bassa (y >= 1248) e colonna dei pulsanti (x > 888, 840-1248), ingrandite per leggere meglio
        trovato = []
        for nome, crop in ([] if solo_frasi else  (("sotto 1248 px", "1080:672:0:1248"), ("colonna dei pulsanti", "192:408:888:840"))):
            g = f"{tmp}/g{i:02d}.png"
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f, "-vf", f"crop={crop},scale=iw*2:ih*2", g], check=True)
            pv = parole_vere(ocr(g))
            if pv:
                trovato.append({"fascia": nome, "parole": " ".join(p[0] for p in pv)[:120], "n": len(pv),
                                "alte_px": max(p[5] for p in pv) // 2})
        if trovato:
            fuori.append({"t": round(t, 1), "trovato": trovato})
        campioni.append(round(t, 1))
    # cartello finale: le righe piccole (crediti, «fatto con l'IA») si leggono solo ingrandite, sugli ultimi 3 secondi
    for k, t in enumerate((d - 2.0, d - 1.0, d - 0.6, d - 0.25)):
        f = f"{tmp}/fine{k}.png"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{max(0, t):.2f}", "-i", video, "-frames:v", "1",
                        "-vf", "scale=2160:3840,format=gray", f], check=True)
        testo = " ".join(r[0] for r in ocr(f, psm=3))
        for rx, perche in VIETATE:
            if rx.search(testo):
                vietate.append({"t": round(t, 1), "perche": perche})
    # testo da leggere = almeno 3 parole o lettere alte almeno 26 px (i crediti sono più piccoli)
    gravi = [x for x in fuori if any(z["n"] >= 3 or z["alte_px"] >= 26 for z in x["trovato"])]
    viet = {v["perche"]: v["t"] for v in vietate}
    esito = "errore" if viet else ("fuori zona" if len(gravi) > n / 3 else ("avviso" if fuori else "ok"))
    return {"video": os.path.basename(video), "esito": esito, "fotogrammi": n,
            "fuori_zona": len(fuori), "fuori_zona_testo": len(gravi), "frasi_vietate": [{"perche": k, "t": v} for k, v in viet.items()],
            "esempi": fuori[:6]}


if __name__ == "__main__":
    a = sys.argv[1:]
    n = int(a[a.index("--fotogrammi") + 1]) if "--fotogrammi" in a else 24
    r = controlla(a[0], n, solo_frasi="--solo-frasi" in a)
    if "--json" in a:
        json.dump(r, open(a[a.index("--json") + 1], "w"), ensure_ascii=False, indent=1)
    print(json.dumps(r, ensure_ascii=False, indent=1))
