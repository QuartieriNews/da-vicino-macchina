"""Scritto qui · la parte del reel che resta disegnata dal vecchio motore: foto con i movimenti, disegni ed effetti (fx),
grana e vignettatura, ma SENZA le scritte (etichetta, cartoncino, sottotitoli, scheda del libro, domanda, crediti), che
ora fa HyperFrames. Più l'audio (voce del magazzino + musica «racconto», come render.py) e i tempi per l'HTML.

  python3 sfondo.py <ep> <cartella>      (motore in $SCRITTO_QUI, di norma /home/claude/scritto-qui)

Scrive sfondo.mp4 (muto), audio.wav e tempi.json (parole, gruppi dei sottotitoli, pause dei sottotitoli, momenti della
chiusura, etichette per immagine, testi del cartoncino, del libro, della domanda e dei crediti).
"""
import json
import os
import subprocess
import sys

ROOT = os.environ.get("SCRITTO_QUI", "/home/claude/scritto-qui")
k, out = sys.argv[1], os.path.abspath(sys.argv[2])
os.makedirs(out, exist_ok=True)
sys.argv = [sys.argv[0], k, "x"]
sys.path.insert(0, f"{ROOT}/scripts")
exec(open(f"{ROOT}/scripts/render.py").read().split('if __name__ == "__main__":')[0])
import episodes  # noqa: E402

ep = Episode(episodes.EP[k])
c = ep.c


def frame_bg(t):
    f = ep.bg(t)
    for x in ep.fx:
        if x.pre:
            x.draw(f, t)
    kk = ease((t - ep.t_rev) / 0.6)
    for (layer, y), op in ((ep.scrim_top, 1.0), (ep.scrim_mid, 1 - kk), (ep.scrim_bot, 1 - kk)):
        blend(f, layer, 0, y, op)
    for x in ep.fx:
        if not x.pre:
            x.draw(f, t)
    ep.finish.apply(f, t)
    return np.clip(f, 0, 255).astype(np.uint8)


n = int(round(ep.dur * FPS))
tmp = f"{out}/sfondo.part.mp4"
p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                      "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p",
                      "-movflags", "+faststart", tmp], stdin=subprocess.PIPE)
for i in range(n):
    p.stdin.write(frame_bg(i / FPS).tobytes())
p.stdin.close()
if p.wait():
    raise SystemExit("ffmpeg: sfondo non scritto")
os.replace(tmp, f"{out}/sfondo.mp4")
# audio, come render.py
mus = f"{ROOT}/dl/music/{c['music']}.mp3"
tempo = f"atempo={1 / c.get('tscale', 1.0):.4f}," if c.get("tscale", 1.0) != 1.0 else ""
fc = (f"[0:a]{tempo}adelay={int(LEAD * 1000)}:all=1,volume={c.get('vgain', 1.0)}[v];"
      f"[1:a]atrim=0:{ep.dur},volume={c.get('mgain', 0.2)},afade=t=in:d=0.6,afade=t=out:st={ep.dur - 2.0}:d=2.0[m];"
      f"[v][m]amix=inputs=2:duration=longest:normalize=0,alimiter=limit=0.8,apad=whole_dur={ep.dur}[a]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{ROOT}/dl/voce/{c['voice_src']}.mp3", "-i", mus, "-filter_complex", fc,
                "-map", "[a]", "-t", str(ep.dur), "-ar", "48000", "-ac", "2", f"{out}/audio.wav"], check=True)
caps = ep.caps
tempi = {
    "ep": k, "slug": c["slug"], "dur": ep.dur, "place": c["place"],
    "toks": ep.toks, "times": [[round(a, 3), round(b, 3)] for a, b in ep.times],
    "gruppi": [{"righe": [" ".join(l) for l in it["lines"]], "i0": it["i0"], "i1": it["i1"], "t0": round(it["t0"], 3),
                "t_out": round(it["t_out"], 3)} for it in caps.items],
    "pause_sottotitoli": [[round(a, 3), round(b, 3)] for a, b in caps.mutes],
    "t_story": round(ep.t_story, 3), "t_rev": round(ep.t_rev, 3), "t_title": round(ep.t_title, 3),
    "t_close": round(ep.t_close, 3), "t_where": round(ep.t_where, 3), "t_q": round(ep.t_q, 3),
    "etichette": [[ep.tags[i], round(max(0.0, sh[1]), 3)] for i, sh in enumerate(ep.shots)],
    "hook": c["hook"], "sub": c["sub"], "small": c["small"], "book": c["book"], "question": c["question"],
    "credits": c["credits"],
}
json.dump(tempi, open(f"{out}/tempi.json", "w"), ensure_ascii=False, indent=1)
print(json.dumps({"ep": k, "durata": ep.dur, "cartella": out}))
