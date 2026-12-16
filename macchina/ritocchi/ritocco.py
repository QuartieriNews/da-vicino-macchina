"""Ritocco della voce di un reel già montato: una frase rifatta con Gemini TTS, il resto invariato.

Si separa voce e base (Demucs) solo nella finestra della frase, si toglie la frase vecchia dalla voce, si mette la
nuova al suo posto (adattata in durata), si rimette la base; fuori dalla finestra l'audio resta l'originale.
Facoltativo: scritte aggiunte (PNG con testo) in certi istanti, per esempio la parola «Quartiere» sopra i sottotitoli.

  python3 ritocco.py lavoro.json      (un oggetto o una lista di oggetti)

Campi del lavoro:
  id, src, out          reel di partenza e di arrivo
  voce, stile           voce Gemini (Umbriel, Vindemiatrix) e stile della lettura (racconto, falsa, quizzone)
  frase: {da, a, testo, anticipo}
      da, a             inizio e fine approssimativi della frase vecchia (s); si agganciano all'energia della voce
      testo             la frase nuova
      anticipo          secondi di cui la frase nuova può cominciare prima della vecchia (se lì c'è silenzio)
      fine_max          facoltativo: la frase nuova non deve andare oltre (default: inizio della frase dopo - 0,08 s)
  scritte: [{da, a, testo, y, size, colore, font}]  testo centrato; da/a possono essere «inizio»/«fine» della frase nuova
"""
import json, os, re, subprocess, sys, base64, time, urllib.request, urllib.error
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

SR = 48000
W = "/home/claude/ritocchi"
KEY = open(os.path.expanduser("~/.config/davicino/gemini.key")).read().strip()
MODEL = "gemini-3.1-flash-tts-preview"
STILI = {
    "racconto_svelto": ("# AUDIO PROFILE: A Roman storyteller telling a true local story to friends.\n"
                        "## DIRECTOR'S NOTES\n"
                        "Style: natural and conversational, warm, not an announcer. This is the opening line of a short video: say it briskly, "
                        "with only a very short pause after the comma. Read the transcript exactly as written: do not add, drop or change any word.\n"
                        "Accent: native Italian from Rome, light and natural.\n"
                        "Pace: brisk.\n"
                        "## TRANSCRIPT\n"),
    "racconto": ("# AUDIO PROFILE: A Roman storyteller telling a true local story to friends.\n"
                 "## THE SCENE: An evening chat at a café table in Rome. Relaxed, intimate, the listeners are curious.\n"
                 "## DIRECTOR'S NOTES\n"
                 "Style: completely natural and conversational, like a real person talking, not an announcer, not an audiobook, not a commercial. "
                 "Warm and curious, with a slight smile in the voice. Natural micro-pauses and breaths, varied rhythm, gentle emphasis on the surprising details. "
                 "Read the transcript exactly as written: do not add, drop or change any word.\n"
                 "Accent: native Italian from Rome, light and natural, never exaggerated.\n"
                 "Pace: relaxed but lively.\n"
                 "## TRANSCRIPT\n"),
}
FONT = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"


def sh(*a, **k):
    return subprocess.run(list(a), capture_output=True, text=True, **k)


def load(path, ch=2):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", str(ch), "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, ch).copy()


def save(path, x):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", str(x.shape[1]), "-i", "-",
                    "-c:a", "pcm_s16le", path], input=x.astype(np.float32).tobytes(), check=True)


def energia_db(x, passo=0.02):
    m = x.mean(1) if x.ndim == 2 else x
    n = int(passo * SR)
    k = len(m) // n
    e = np.sqrt((m[:k * n].reshape(k, n) ** 2).mean(1) + 1e-12)
    return 20 * np.log10(e + 1e-9)


def tratti(x, soglia=-40, minimo=0.06, unisci=0.18):
    """Tratti di parlato [(inizio, fine)] in una traccia di sola voce."""
    db = energia_db(x)
    on = db > soglia
    out, s = [], None
    for i, v in enumerate(on):
        t = i * 0.02
        if v and s is None:
            s = t
        if not v and s is not None:
            out.append([s, t]); s = None
    if s is not None:
        out.append([s, len(on) * 0.02])
    fuse = []
    for a, b in out:
        if fuse and a - fuse[-1][1] < unisci:
            fuse[-1][1] = b
        else:
            fuse.append([a, b])
    return [(a, b) for a, b in fuse if b - a >= minimo]


def tts(testo, voce, stile, out):
    body = {"contents": [{"parts": [{"text": STILI[stile] + testo}]}],
            "generationConfig": {"responseModalities": ["AUDIO"],
                                 "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voce}}}}}
    for a in range(7):
        req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent",
                                     data=json.dumps(body).encode(), headers={"x-goog-api-key": KEY, "Content-Type": "application/json"})
        try:
            r = json.load(urllib.request.urlopen(req, timeout=180))
            cand = (r.get("candidates") or [{}])[0]
            if "content" in cand:
                break
            print("  nessun audio:", cand.get("finishReason"), json.dumps(r)[:300], flush=True)
        except urllib.error.HTTPError as e:
            print("  HTTP", e.code, e.read()[:200].decode(errors="replace").replace(KEY, "***"), flush=True)
            if e.code in (400, 401, 402, 403):
                raise SystemExit(2)
        time.sleep(6 * (a + 1))
    else:
        raise SystemExit("TTS non riuscito")
    part = cand["content"]["parts"][0]["inlineData"]
    rate = int(re.search(r"rate=(\d+)", part["mimeType"]).group(1)) if "rate=" in part["mimeType"] else 24000
    pcm = out + ".pcm"
    open(pcm, "wb").write(base64.b64decode(part["data"]))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", str(rate), "-ac", "1", "-i", pcm, "-ar", str(SR), out], check=True)
    os.remove(pcm)
    u = r.get("usageMetadata", {})
    open(f"{W}/registro-voci.jsonl", "a").write(json.dumps({"t": time.strftime("%Y-%m-%d %H:%M:%S"), "testo": testo, "voce": voce, "usage": u}, ensure_ascii=False) + "\n")
    return u


def atempo(x, r, path):
    tmp = path + ".in.wav"
    save(tmp, x)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-af", f"atempo={r:.4f}", path], check=True)
    os.remove(tmp)
    return load(path, x.shape[1])


def png_testo(testo, size, colore, path, font=FONT, w=1080, sfondo=None, pad=(18, 10)):
    f = ImageFont.truetype(font, size)
    tw = f.getbbox(testo)
    h = size * 2
    if sfondo:
        im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        bw, bh = tw[2] - tw[0], tw[3] - tw[1]
        x0 = (w - bw) // 2
        y0 = (h - bh) // 2
        d.rounded_rectangle((x0 - pad[0], y0 - pad[1], x0 + bw + pad[0], y0 + bh + pad[1]), radius=14, fill=tuple(sfondo))
        d.text((x0 - tw[0], y0 - tw[1]), testo, font=f, fill=colore)
        im.save(path)
        return h
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ombra = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    x = (w - (tw[2] - tw[0])) // 2 - tw[0]
    y = (h - size) // 2 - tw[1] // 2
    ImageDraw.Draw(ombra).text((x, y + 3), testo, font=f, fill=(0, 0, 0, 200))
    ombra = ombra.filter(ImageFilter.GaussianBlur(7))
    d = ImageDraw.Draw(im)
    d.text((x, y), testo, font=f, fill=colore)
    out = Image.alpha_composite(ombra, im)
    out = Image.alpha_composite(Image.alpha_composite(Image.new("RGBA", (w, h), (0, 0, 0, 0)), ombra), out)
    out.save(path)
    return h


def lavora(L):
    i = L["id"]; d = f"{W}/{i}"; os.makedirs(d, exist_ok=True)
    A = load(L["src"])
    F = L["frase"]
    wend = min(len(A) / SR, F["a"] + 6.0)
    seg = f"{d}/finestra.wav"
    if not os.path.exists(f"{d}/sepw/htdemucs/finestra/vocals.wav"):
        save(seg, A[:int(wend * SR)])
        subprocess.run(["python3", "-m", "demucs", "--two-stems=vocals", "-n", "htdemucs", "-o", f"{d}/sepw", seg], check=True, capture_output=True)
    V = load(f"{d}/sepw/htdemucs/finestra/vocals.wav")
    B = load(f"{d}/sepw/htdemucs/finestra/no_vocals.wav")
    n = min(len(V), len(B)); V, B = V[:n], B[:n]
    T = tratti(V, unisci=0.06)
    # frase vecchia: i tratti di parlato con il centro dentro [da, a] (da e a dalle parole di whisper)
    dentro = [t for t in T if F["da"] - 0.05 <= (t[0] + t[1]) / 2 <= F["a"] + 0.05]
    assert dentro, ("nessun parlato nella finestra", T[:8])
    v0, v1 = dentro[0][0], dentro[-1][1]
    v0, v1 = F.get("v0", v0), F.get("v1", v1)
    dopo = [t for t in T if t[0] > v1 + 0.05]
    fine_max = F.get("fine_max", (dopo[0][0] - 0.08) if dopo else wend - 0.3)
    prossima = F.get("prossima", (dopo[0][0]) if dopo else wend)
    prima = [t for t in T if t[1] < v0 - 0.05]
    inizio_min = max((prima[-1][1] + 0.12) if prima else 0.15, v0 - F.get("anticipo", 0.0))
    # voce nuova
    raw = f"{d}/frase-nuova.wav"
    if not os.path.exists(raw) or L.get("rifai"):
        u = tts(F["testo"], L["voce"], L.get("stile", "racconto"), raw)
        print("  token audio:", u, flush=True)
    N = load(raw, 1)
    tn = tratti(N, soglia=-42)
    N = N[int(max(0, tn[0][0] - 0.03) * SR):int(min(len(N) / SR, tn[-1][1] + 0.06) * SR)]
    # pause interne troppo lunghe: al massimo `pausa_max` s (gratuito)
    pm = L.get("pausa_max", 0.3)
    tn = tratti(N, soglia=-42, unisci=0.05)
    pezzi, prec = [], 0.0
    for a_, b_ in zip(tn[:-1], tn[1:]):
        if b_[0] - a_[1] > pm:
            taglio_da, taglio_a = a_[1] + pm / 2, b_[0] - pm / 2
            pezzi.append(N[int(prec * SR):int(taglio_da * SR)]); prec = taglio_a
    pezzi.append(N[int(prec * SR):])
    N = np.concatenate(pezzi)
    spazio = fine_max - inizio_min
    durata = len(N) / SR
    r = 1.0
    if durata > spazio:
        r = durata / spazio
        if r > L.get("max_veloce", 1.12):
            raise SystemExit(f"{i}: la frase nuova ({durata:.2f} s) non sta nello spazio ({spazio:.2f} s): servirebbe x{r:.2f}")
        N = atempo(N, r, f"{d}/frase-nuova-fit.wav")
    elif durata < (v1 - v0) * 0.85 and L.get("rallenta", True):
        r = max(0.92, durata / (v1 - v0))
        if r < 0.995:
            N = atempo(N, r, f"{d}/frase-nuova-fit.wav")
    durata = len(N) / SR
    # dove metterla: allineata alla fine della frase vecchia se c'è anticipo, altrimenti all'inizio
    s = v0 if inizio_min >= v0 else max(inizio_min, min(v0, v1 - durata))
    if s + durata > fine_max:
        s = fine_max - durata
    s = max(s, inizio_min)
    if "inizio" in F:
        s = F["inizio"]
    # livello: come la voce vecchia
    vv = V[int(v0 * SR):int(v1 * SR)].mean(1)
    g = np.sqrt((vv ** 2).mean()) / max(1e-6, np.sqrt((N[:, 0] ** 2).mean()))
    N = N * g
    V2 = V.copy()
    a0, a1 = int((v0 - 0.02) * SR), int((v1 + 0.04) * SR)
    fade = int(0.015 * SR)
    V2[a0:a1] = 0
    V2[a0 - fade:a0] *= np.linspace(1, 0, fade)[:, None]
    V2[a1:a1 + fade] *= np.linspace(0, 1, fade)[:, None]
    k = int(s * SR)
    V2[k:k + len(N)] += np.repeat(N, 2, axis=1)[:len(V2) - k]
    Wm = B + V2
    out = A.copy()
    m = len(Wm)
    xf = int(0.06 * SR)
    out[:m - xf] = Wm[:m - xf]
    w = np.linspace(1, 0, xf)[:, None]
    out[m - xf:m] = Wm[m - xf:m] * w + A[m - xf:m] * (1 - w)
    peak = np.abs(out).max()
    if peak > 0.99:
        out *= 0.99 / peak
    save(f"{d}/audio-nuovo.wav", out)
    info = {"vecchia": [round(v0, 2), round(v1, 2)], "nuova": [round(s, 2), round(s + durata, 2)], "velocita": round(r, 3),
            "spazio": [round(inizio_min, 2), round(fine_max, 2)]}
    # scritte
    filt, ins = [], ["-i", L["src"], "-i", f"{d}/audio-nuovo.wav"]
    for j, sc in enumerate(L.get("scritte", [])):
        p = f"{d}/scritta-{j}.png"
        h = png_testo(sc["testo"], sc.get("size", 82), tuple(sc.get("colore", (255, 255, 255, 255))), p, sc.get("font", FONT),
                      sfondo=sc.get("sfondo"), pad=tuple(sc.get("pad", (18, 10))))
        def tempo(v):
            if not isinstance(v, str): return v
            base, _, piu = v.partition("+")
            meno = 0.0
            if "-" in base:
                base, meno = base.split("-")[0], float(base.split("-")[1])
            v = {"inizio": s, "fine": s + durata, "dopo": prossima}[base] - meno
            return v + (float(piu) if piu else 0.0)
        t0, t1 = tempo(sc["da"]), tempo(sc["a"])
        ins += ["-i", p]
        prev = "[0:v]" if j == 0 else f"[v{j}]"
        filt.append(f"{prev}[{j + 2}:v]overlay=0:{sc['y'] - h // 2}:enable='between(t,{t0:.2f},{t1:.2f})'[v{j + 1}]")
        info.setdefault("scritte", []).append([sc["testo"], round(t0, 2), round(t1, 2)])
    if filt:
        cmd = ["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", ";".join(filt), "-map", f"[v{len(filt)}]", "-map", "1:a",
               "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
               "-movflags", "+faststart", L["out"]]
    else:
        cmd = ["ffmpeg", "-v", "error", "-y", *ins, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
               "-movflags", "+faststart", L["out"]]
    subprocess.run(cmd, check=True)
    json.dump(info, open(f"{d}/ritocco.json", "w"))
    return info


if __name__ == "__main__":
    J = json.load(open(sys.argv[1]))
    for L in (J if isinstance(J, list) else [J]):
        if len(sys.argv) > 2 and L["id"] not in sys.argv[2:]:
            continue
        print(L["id"], lavora(L), flush=True)
