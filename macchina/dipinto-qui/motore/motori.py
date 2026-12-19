"""Motori animati dei 5 pittori nuovi di «Dipinto qui» (14 nov 2026).

Stessa interfaccia di styles.py: Engine(photo_bgr, spec, rng) con .name, .frame(p) per p in [0,1] e .final().
- Van Gogh e Munch: pennellate in ordine; si fotografa la tela 28 volte durante la pittura e si sfuma da una foto all'altra.
- Hokusai e Klimt: ogni pezzo del quadro ha un istante di comparsa (contorni, poi un colore alla volta; fogli d'oro, poi tessere).
- Leonardo: contorni, poi tre livelli di tratteggio, poi le note in scrittura a specchio, da destra a sinistra.
Copiato il 19/12 dal documento di progetto claude/dipinto-qui-codice-pittori.md.
"""
import numpy as np
import base
import pittori

STAGES = 28


def _ctx(photo_bgr, spec):
    extra = {k: spec[k] for k in ("notes", "notes_y", "notes_side", "stars", "moon", "vort", "deep_sky") if k in spec}
    return base.Ctx(img=photo_bgr, cx=0.5, cy=0.5, zoom=1.0, seed=spec.get("seed", 7), anim=True, **extra)


class _Stroke:
    fn = None

    def __init__(self, photo_bgr, spec, rng):
        c = _ctx(photo_bgr, spec)
        seen, cap = [], {}
        Orig, orig_finish = pittori.Canvas, pittori.finish

        class Counting(Orig):
            def __init__(s, *a, **k):
                super().__init__(*a, **k); seen.append(s)

        def capture(cv, fx, fy, **kw):
            cap.update(fx=fx, fy=fy, kw=kw)
            return orig_finish(cv, fx, fy, **kw)

        bounds = []
        orig_pl, orig_es = pittori.paint_layer, pittori.edge_strokes

        def wrap(fn):
            def w(cv, *a, **k):
                bounds.append(cv.count)                      # dove comincia ogni strato di pennellate
                return fn(cv, *a, **k)
            return w

        try:
            base.SWEEP = True
            pittori.Canvas, pittori.finish = Counting, capture
            pittori.paint_layer, pittori.edge_strokes = wrap(orig_pl), wrap(orig_es)
            type(self).fn(c)                                   # prima passata: quante pennellate e dove cominciano gli strati
            pittori.paint_layer, pittori.edge_strokes = orig_pl, orig_es
            total = seen[-1].count
            b = np.array(sorted(set([0] + bounds + [total])), float)
            w = np.sqrt(np.diff(b))                            # ogni strato ha il suo tempo: i contorni finali non arrivano tutti all'ultimo
            T = np.concatenate([[0], np.cumsum(w) / w.sum()])
            cuts = set(int(np.interp(i / STAGES, T, b)) for i in range(1, STAGES))
            snaps, recs = [], []

            class Rec(Orig):
                def __init__(s, *a, **k):
                    super().__init__(*a, **k); recs.append(s); snaps.append((s.img.copy(), s.hgt.copy()))

                def stroke(s, *a, **k):
                    super().stroke(*a, **k)
                    if s.count in cuts:
                        snaps.append((s.img.copy(), s.hgt.copy()))

            pittori.Canvas = Rec
            type(self).fn(c)                                    # ultima passata: le stesse pennellate, fotografate
        finally:
            base.SWEEP = False
            pittori.Canvas, pittori.finish = Orig, orig_finish
            pittori.paint_layer, pittori.edge_strokes = orig_pl, orig_es
        kw = dict(cap["kw"]); kw.pop("rng", None)
        st = base.lic(cap["fx"], cap["fy"], np.random.default_rng(1)) if kw.get("streak", 0.35) > 0 else 0
        wv = base.weave()
        self.F = base.shade(recs[-1].img, recs[-1].hgt, st, wv=wv, **kw)
        self.stages = [base.shade(im, hg, st, wv=wv, **kw).astype(np.uint8) for im, hg in snaps] + [np.clip(self.F, 0, 255).astype(np.uint8)]

    def frame(self, p):
        x = min(max(p, 0.0), 1.0) * (len(self.stages) - 1)
        i = min(int(x), len(self.stages) - 2)
        f = x - i
        return self.stages[i].astype(np.float32) * (1 - f) + self.stages[i + 1].astype(np.float32) * f

    def final(self):
        return self.F


class VanGogh(_Stroke):
    name, technique = "Van Gogh", "pennellate spesse, cielo a vortici"
    fn = staticmethod(pittori.van_gogh)


class Munch(_Stroke):
    name, technique = "Munch", "onde di colore"
    fn = staticmethod(pittori.munch)


class _Reveal:
    fn = None
    W_FADE = 0.035

    def __init__(self, photo_bgr, spec, rng):
        c = _ctx(photo_bgr, spec)
        self.F = type(self).fn(c).astype(np.float32)
        self.layers = c.extra["anim_out"]["layers"]

    def frame(self, p):
        out = self.layers[0][0].astype(np.float32).copy()
        for L, R in self.layers[1:]:
            a = np.clip((p - R) / self.W_FADE, 0, 1)[..., None]
            out += (L - out) * a
        return out

    def final(self):
        return self.F


class Hokusai(_Reveal):
    name, technique = "Hokusai", "stampa giapponese"
    fn = staticmethod(pittori.hokusai)


class Klimt(_Reveal):
    name, technique = "Klimt", "foglia d'oro e mosaico"
    fn = staticmethod(pittori.klimt)


class Leonardo:
    name, technique = "Leonardo", "sanguigna e scrittura a specchio"

    def __init__(self, photo_bgr, spec, rng):
        c = _ctx(photo_bgr, spec)
        self.F = pittori.leonardo(c).astype(np.float32)
        a = c.extra["anim_out"]
        self.ink, self.pap, self.inkc = a["ink"], a["pap"].astype(np.float32), a["inkc"]

    def frame(self, p):
        ink = np.zeros(self.pap.shape[:2], np.float32)
        for I, R in self.ink:
            ink = np.maximum(ink, I * np.clip((p - R) / 0.03, 0, 1))
        ink = base.blur(ink, 0.5)[..., None]
        return self.pap * (1 - ink * 0.9) + self.inkc * ink * 0.9

    def final(self):
        return self.F


ENGINES = {"van_gogh": VanGogh, "munch": Munch, "hokusai": Hokusai, "klimt": Klimt, "leonardo": Leonardo}
