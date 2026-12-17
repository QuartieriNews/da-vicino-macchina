"""Il Quizzone già montato: «quartiere X» in apertura senza rimontare il reel.
Il video resta quello di prima; sopra il nome del quartiere compare la scritta «QUARTIERE» (stesso carattere Bebas,
entra con il nome e resta fino allo stacco della scena d'apertura). La prima frase della voce («X, anno.») è rifatta
con la stessa voce (Umbriel) e va sulla base senza voce (Demucs); dalla frase dopo in poi l'audio è l'originale.

  python3 quizzone_apertura.py <id> <file originale> <uscita.mp4>
"""
import os, subprocess, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from apertura import W, SR, PROMPTS, sh, dur, load, save, tts, tratti_voce

# parola: la scritta da aggiungere; sopra_y: dove finisce (in basso) la scritta nuova, in pixel;
# entra/fino: quando compare e lo stacco della scena; frase_fine: fine della vecchia frase da sostituire;
# riprende: da qui in poi audio originale (silenzio tra le due frasi).
LAVORI = {
    "quiz-quizzone-prati-2": dict(parola="QUARTIERE", sopra_y=412, entra=0.50, fino=6.30, riprende=3.36,
                                  voce="Quartiere Prati, millenovecentosessantuno."),
}

HTML = """<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@font-face{font-family:Bebas;src:url("fonts/BebasNeue-Regular.ttf")}
html,body{margin:0;width:1080px;height:1920px;background:transparent}
p{position:absolute;left:0;right:0;margin:0;text-align:center;font:400 74px/1 Bebas;letter-spacing:.32em;padding-left:.32em;
  color:#FBF6EC;text-shadow:0 3px 18px #0009}
</style></head><body><p id="t" style="top:$TOPpx">$PAROLA</p></body></html>"""


def scritta(L, out):
    from playwright.sync_api import sync_playwright
    page = f"{W}/scritta.html"
    # Bebas: le maiuscole occupano circa 0,70 dell'altezza del carattere, con 0,14 sopra
    top = L["sopra_y"] - int(74 * 0.86)
    open(page, "w").write(HTML.replace("$TOP", str(top)).replace("$PAROLA", L["parola"]))
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--disable-gpu", "--hide-scrollbars"])
        pg = b.new_page(viewport={"width": 1080, "height": 1920})
        pg.goto(f"file://{page}")
        pg.evaluate("document.fonts.ready.then(()=>true)")
        pg.wait_for_timeout(300)
        pg.screenshot(path=out, omit_background=True)
        b.close()


def lavora(rid, orig, out):
    L = LAVORI[rid]
    d = f"{W}/{rid}"; os.makedirs(d, exist_ok=True)
    R = L["riprende"]
    save(f"{d}/apertura.wav", load(orig, 0, R + 1.5))
    sh("python3", "-m", "demucs", "--two-stems=vocals", "-n", "htdemucs", "-o", f"{d}/sep", f"{d}/apertura.wav")
    base = load(f"{d}/sep/htdemucs/apertura/no_vocals.wav")
    vecchia = load(f"{d}/sep/htdemucs/apertura/vocals.wav")
    v0, v1 = tratti_voce(vecchia[: int(R * SR)])
    print(f"{rid}: vecchia prima frase da {v0:.2f} a {v1:.2f} s", flush=True)
    raw = f"{d}/voce-nuova-grezza.wav"
    if not os.path.exists(raw):
        u = tts(L["voce"], "Umbriel", PROMPTS["quizzone"], raw)
        print("  voce nuova:", u.get("candidatesTokenCount"), "token", flush=True)
    proc = f"{d}/voce-nuova.wav"
    af = ("silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.02,areverse,"
          "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.06,areverse,atempo=1.07")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-af", af, "-ar", str(SR), proc], check=True)
    dn = dur(proc)
    inizio = min(v0, 0.10)
    spazio = R - 0.12 - inizio
    if dn > spazio:
        f = dn / spazio
        if f > 1.12:
            raise SystemExit(f"voce nuova troppo lunga ({dn:.2f} s in {spazio:.2f} s)")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", proc, "-af", f"atempo={f:.4f}", "-ar", str(SR), proc + ".tmp.wav"], check=True)
        os.replace(proc + ".tmp.wav", proc); dn = dur(proc)
        print(f"  voce accelerata ancora di {f:.3f}", flush=True)
    nuova = load(proc)
    def rms(x):
        m = x.mean(1); return np.sqrt((m[np.abs(m) > 0.01] ** 2).mean())
    g = rms(vecchia[int(v0 * SR): int(v1 * SR)]) / (rms(nuova) + 1e-9)
    nuova = nuova * g
    print(f"  voce nuova {dn:.2f} s da {inizio:.2f} (fine {inizio + dn:.2f}); guadagno {20 * np.log10(g):+.1f} dB", flush=True)
    full = load(orig)
    N = int(R * SR)
    ap = base[:N].copy()
    s = int(inizio * SR); n = min(len(nuova), N - s)
    ap[s:s + n] += nuova[:n]
    fx = int(0.04 * SR)
    out_a = full.copy()
    out_a[:N - fx] = ap[:N - fx]
    w = np.linspace(1, 0, fx)[:, None]
    out_a[N - fx:N] = ap[N - fx:N] * w + full[N - fx:N] * (1 - w)
    save(f"{d}/audio.wav", out_a)
    png = f"{d}/scritta.png"
    scritta(L, png)
    e, fino = L["entra"], L["fino"]
    fc = (f"[1:v]format=rgba,fade=in:st={e}:d=0.3:alpha=1[s];"
          f"[0:v][s]overlay=x=0:y='if(lt(t,{e + 0.35}),18*({e + 0.35}-t)/0.35,0)':enable='between(t,{e},{fino - 0.001})'[v]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", orig, "-loop", "1", "-framerate", "30", "-t", str(fino + 0.2), "-i", png,
                    "-i", f"{d}/audio.wav", "-filter_complex", fc, "-map", "[v]", "-map", "2:a",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", "-r", "30",
                    "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], check=True)
    print("  ok", out, round(dur(out), 2), "s (originale", round(dur(orig), 2), "s)", flush=True)


if __name__ == "__main__":
    lavora(sys.argv[1], sys.argv[2], sys.argv[3])
