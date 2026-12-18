"""Base comune dei 5 formati di prova di «I VIP del quartiere».

Ogni formato è una sottoclasse di Reel con un metodo frame(t). Il materiale sta in material/<slug>.json.
Niente foto delle persone: solo luoghi, mappe e grafica.
"""
import json
import os
import re
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, "/home/claude/rubriche/scripts")
import reelkit as rk  # noqa: E402
import davicino_style as ds  # noqa: E402
from reelkit import FPS, OW, OH, CREAM, INK, font, smooth  # noqa: E402,F401

ROOT = "/home/claude/vip/reels"
W, OUT = f"{ROOT}/work", f"{ROOT}/out"
MUSIC = "/home/claude/rubriche/dl/music"
GOLD = (242, 193, 78)
KIT = {k["name"]: k for k in json.load(open("/home/claude/davicino/kit/kit.json"))}
AI_LINE = "Voce e video realizzati con l'IA da fonti aperte"
os.makedirs(W, exist_ok=True)
os.makedirs(OUT, exist_ok=True)


def clean(s):
    return s.strip(".,:;!?«»\"'()").lower()


class Timeline:
    def __init__(self, words, vo, gap_after=None, gap=0.0):
        self.words, self.vo = words, vo
        self.cut = self.idx(*gap_after) if gap_after else None
        self.gap = gap if gap_after else 0.0

    def shift(self, i):
        return self.gap if (self.cut is not None and i > self.cut) else 0.0

    def idx(self, text, nth=1):
        k = 0
        for i, w in enumerate(self.words):
            if clean(w["text"]) == clean(text):
                k += 1
                if k == nth:
                    return i
        raise KeyError((text, nth))

    def start(self, i):
        return self.vo + self.words[i]["start"] + self.shift(i)

    def end(self, i):
        return self.vo + self.words[i]["end"] + self.shift(i)

    def at(self, text, nth=1, lead=0.1):
        return self.start(self.idx(text, nth)) - lead

    def after(self, text, nth=1, lag=0.0):
        return self.end(self.idx(text, nth)) + lag


def extend_music(src, need, out):
    """Music at least `need` seconds long: two copies joined by a 3 s crossfade when the track is short."""
    L = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", src],
                             capture_output=True, text=True).stdout)
    if L >= need:
        return src
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-i", src, "-filter_complex",
                    "[0:a][1:a]acrossfade=d=3:c1=tri:c2=tri[a]", "-map", "[a]", "-c:a", "libmp3lame", "-b:a", "192k", out],
                   check=True)
    return out


def loudness(path):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", path, "-af", "loudnorm=print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    js = json.loads(r[r.rindex("{"):r.rindex("}") + 1])
    return float(js["input_i"]), float(js["input_tp"])


def text_block(text, fnt, fill, maxw, lh=None, align="left", tracking=0):
    """RGBA block of wrapped text."""
    tmp = ImageDraw.Draw(Image.new("RGBA", (8, 8)))
    lines = []
    for para in text.split("\n"):
        lines += rk.wrap(tmp, para, fnt, maxw)
    asc, desc = fnt.getmetrics()
    lh = lh or int((asc + desc) * 1.1)
    w = int(maxw) + 20
    im = Image.new("RGBA", (w, lh * len(lines) + desc + 10), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for i, ln in enumerate(lines):
        y = asc + i * lh
        if align == "center":
            d.text((w / 2, y), ln, font=fnt, fill=fill, anchor="ms")
        else:
            d.text((0, y), ln, font=fnt, fill=fill, anchor="ls")
    return im


class Subtitles:
    """Word-by-word captions in the Chi era? style (gold on the word being said)."""

    def __init__(self, tl, first=0, last=None, maxc=30, y=1500, size=50):
        sys.path.insert(0, "/home/claude/rubriche/scripts")
        from chiera2 import build_chunks
        self.tl, self.words = tl, tl.words
        last = len(self.words) - 1 if last is None else last
        self.chunks = build_chunks(self.words, list(range(first, last + 1)), maxc=maxc)
        self.f = font("inter_semibold", size)
        self.y = y

    def paste(self, frame, t):
        for k, ch in enumerate(self.chunks):
            first, last = ch[0][0], ch[-1][-1]
            t0 = self.tl.start(first) - 0.08
            nxt = self.chunks[k + 1][0][0] if k + 1 < len(self.chunks) else None
            t1 = min(self.tl.start(nxt) - 0.08, self.tl.end(last) + 0.7) if nxt is not None else self.tl.end(last) + 0.6
            if t0 <= t < t1:
                im = Image.new("RGBA", (OW, 240), (0, 0, 0, 0))
                d = ImageDraw.Draw(im)
                a_in = smooth((t - t0) / 0.12) * (1 - smooth((t - t1 + 0.12) / 0.12))
                for li, ln in enumerate(ch):
                    txt = " ".join(self.words[i]["text"] for i in ln)
                    tw = d.textlength(txt, font=self.f)
                    x = OW / 2 - tw / 2
                    yy = 62 + li * 70
                    d.rounded_rectangle([x - 22, yy - 50, x + tw + 22, yy + 18], 16, fill=(10, 14, 22, int(176 * a_in)))
                    for i in ln:
                        s = self.tl.start(i)
                        cur = s <= t < self.tl.end(i) + 0.05
                        col = GOLD if cur else CREAM
                        d.text((x, yy), self.words[i]["text"], font=self.f, fill=col + (int((255 if t >= s else 120) * a_in),),
                               anchor="ls")
                        x += d.textlength(self.words[i]["text"] + " ", font=self.f)
                rk.paste_layer(frame, im, (0, self.y))
                return


class Reel:
    VO = 0.6           # voice starts here
    TAIL = 0.8         # after the last word, before the end card
    END = 3.2          # end card
    MUSIC_DB = -20.0

    def __init__(self, slug):
        self.slug = slug
        self.m = json.load(open(f"{ROOT}/material/{slug}.json"))
        self.area = self.m["area"]
        k = KIT[self.area]
        self.account = k["title"]
        self.accent = ds.hex2rgb(self.m.get("color") or k["color"])
        words = [w for w in json.load(open(self.m["words_file"]))["words"] if w.get("type", "word") == "word"]
        g = self.m.get("gap")
        self.tl = Timeline(words, self.VO, gap_after=g["after"] if g else None, gap=g["secs"] if g else 0.0)
        self.t_voice_end = self.tl.end(len(words) - 1)  # includes the pause, if any
        self.t_end = self.t_voice_end + self.TAIL
        self.dur = self.t_end + self.END
        self.lab, self.lab_pos = rk.label("I VIP DEL QUARTIERE", GOLD, sub=self.area)
        self.endcard = ds.end_card(self.account, "I VIP del quartiere", self.m["sources_line"], ai_line=AI_LINE)
        self.setup()

    def setup(self):
        pass

    # helpers ---------------------------------------------------------------
    def end_frame(self, frame, t, under=None):
        """Fade to the account ground and show the end card."""
        if t < self.t_end:
            return frame
        a = smooth((t - self.t_end) / 0.45)
        if not hasattr(self, "_endbg"):
            self._endbg = ds.dotted_ground(OW, OH, self.accent, seed=99)
        frame = Image.blend(frame, self._endbg, a)
        rk.paste_layer(frame, self.endcard, (0, 560), a)
        return frame

    def frame(self, t):
        raise NotImplementedError

    def render(self, preview=None):
        if preview:
            for t in preview:
                self.frame(t).save(f"{W}/{self.slug}_{t:05.2f}.jpg", quality=90)
            return
        n = int(round(self.dur * FPS))
        ok = rk.run_frames(self.slug, n, self.frame, out_dir=W)
        assert ok, "video failed"
        music = extend_music(f"{MUSIC}/{self.m['music']}", self.dur + self.m.get("music_start", 0) + 0.5,
                             f"{W}/{self.slug}_music.mp3")
        voice = self.m["voice_file"]
        if self.tl.cut is not None:
            # insert the pause into the voice track right after the cut word
            tc = self.tl.words[self.tl.cut]["end"] + 0.06
            voice = f"{W}/{self.slug}_voice_gap.wav"
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", self.m["voice_file"], "-filter_complex",
                            f"[0:a]asplit=2[a][b];[a]atrim=0:{tc},asetpts=PTS-STARTPTS[a1];"
                            f"[b]atrim=start={tc},asetpts=PTS-STARTPTS[b1];"
                            f"aevalsrc=0:d={self.tl.gap}:s=48000[z];[a1]aresample=48000[a2];[b1]aresample=48000[b2];"
                            f"[a2][z][b2]concat=n=3:v=0:a=1[o]", "-map", "[o]", "-ac", "1", voice], check=True)
        rk.mix_audio(f"{W}/{self.slug}_audio.m4a", self.dur, music, music_start=self.m.get("music_start", 0.0),
                     voice=voice, voice_at=self.VO, bed_db=self.MUSIC_DB, fade_in=0.3, fade_out=1.4)
        out = f"{OUT}/{self.slug}.mp4"
        rk.mux(f"{W}/{self.slug}_video.mp4", f"{W}/{self.slug}_audio.m4a", out)
        i, tp = loudness(out)
        print(f"done {self.slug} {self.dur:.2f}s  {i:.1f} LUFS  TP {tp:.1f} dBTP", flush=True)
