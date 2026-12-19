"""Stili di «Dipinto qui»: ogni motore costruisce il quadro a pezzi (Matisse e Seurat).

Interfaccia comune: Engine(photo_bgr, spec, rng) con .frame(p) per p in [0,1] (float32 RGB 1080x1920)
e .final() (il quadro finito). Copiato il 19/12 dal documento di progetto claude/dipinto-qui-codice-pittori.md,
già senza Mondrian e Warhol.
"""
import numpy as np
import cv2

W, H = 1080, 1920
PAPER = (238, 230, 214)


# ------------------------------------------------------------------ utilità comuni
def smooth(img):
    sm = img.copy()
    for _ in range(2):
        sm = cv2.bilateralFilter(sm, 13, 60, 13)
    return cv2.pyrMeanShiftFiltering(sm, 16, 26)


def kmeans_labels(sm, k=8):
    small = cv2.resize(sm, (270, 480), interpolation=cv2.INTER_AREA)
    lab = cv2.cvtColor(small, cv2.COLOR_BGR2LAB).reshape(-1, 3).astype(np.float32)
    cv2.setRNGSeed(1)
    _, _, cen = cv2.kmeans(lab, k, None, (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 30, 0.5), 3, cv2.KMEANS_PP_CENTERS)
    full = cv2.cvtColor(sm, cv2.COLOR_BGR2LAB).astype(np.float32)
    best = np.full((H, W), 1e12, np.float32)
    idx = np.zeros((H, W), np.uint8)
    for i, c in enumerate(cen):
        d = ((full - c) ** 2).sum(-1)
        m = d < best
        best[m] = d[m]
        idx[m] = i
    idx = cv2.medianBlur(idx, 9)
    bgr = cv2.cvtColor(cen.reshape(1, k, 3).astype(np.uint8), cv2.COLOR_LAB2BGR)[0]
    return idx, bgr


def sky_mask(sm, idx, bgr, sky_max=0.62):
    """Cielo: gruppi di colore che stanno in alto e toccano il bordo superiore."""
    k = len(bgr)
    ys = np.arange(H)[:, None]
    hsv = cv2.cvtColor(bgr.reshape(1, k, 3), cv2.COLOR_BGR2HSV)[0].astype(int)
    top_band = idx[: int(H * 0.06)]
    sky = np.zeros((H, W), bool)
    for c in range(k):
        m = idx == c
        n = m.sum()
        if n == 0:
            continue
        frac_top = (m & (ys < H * 0.45)).sum() / n
        cover = (top_band == c).mean()
        h, s, v = hsv[c]
        bluish = 88 <= h <= 132 and s > 30 and v > 110
        pale = s < 45 and v > 185
        if (cover > 0.2 and frac_top > 0.5 and (bluish or pale or cover > 0.6)) or (frac_top > 0.6 and (bluish or (pale and cover > 0.08))):
            sky |= m
    full = cv2.cvtColor(sm, cv2.COLOR_BGR2HSV)
    sky |= (full[..., 1] < 50) & (full[..., 2] > 165)      # cielo coperto: chiaro e senza colore
    sky &= ys < H * sky_max
    # tiene solo ciò che è collegato al bordo alto
    n, lab = cv2.connectedComponents(sky.astype(np.uint8))
    keep = np.unique(lab[0])
    keep = keep[keep != 0]
    return np.isin(lab, keep)


def paper_ground(rng, color=PAPER):
    n = rng.normal(0, 1, (H, W)).astype(np.float32)
    g = np.empty((H, W, 3), np.float32)
    g[:] = color
    return g + (cv2.GaussianBlur(n, (0, 0), 1.0) * 4 + cv2.GaussianBlur(n, (0, 0), 40) * 40)[..., None]


def blit(canvas, rgba, x, y):
    h, w = rgba.shape[:2]
    xa, ya, xb, yb = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
    if xa >= xb or ya >= yb:
        return
    src = rgba[ya - y:yb - y, xa - x:xb - x]
    a = src[..., 3:4] / 255
    canvas[ya:yb, xa:xb] = canvas[ya:yb, xa:xb] * (1 - a) + src[..., :3] * a


class Events:
    """Tela su cui gli eventi (ts, dur, draw(canvas, e)) si posano in ordine; quelli finiti restano."""

    def __init__(self, ground, events):
        self.ground = ground
        self.ev = sorted(events, key=lambda e: e[0] + e[1])
        self.done, self.canvas = 0, ground.copy()

    def frame(self, p):
        if self.done and self.ev[self.done - 1][0] + self.ev[self.done - 1][1] > p:
            self.done, self.canvas = 0, self.ground.copy()
        while self.done < len(self.ev) and self.ev[self.done][0] + self.ev[self.done][1] <= p:
            self.ev[self.done][2](self.canvas, 1.0)
            self.done += 1
        fr = self.canvas.copy()
        for ts, dur, draw in self.ev[self.done:]:
            if ts <= p:
                draw(fr, (p - ts) / dur)
        return fr

    def final(self):
        return self.frame(1.0001)


# ------------------------------------------------------------------ Matisse: ritagli di carta
def shapes(mask, k_close, k_open, min_area, keep):
    m = mask.astype(np.uint8) * 255
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k_close, k_close)))
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (k_open, k_open)))
    m = (cv2.GaussianBlur(m, (0, 0), 5) > 127).astype(np.uint8)
    cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    cs = [c for c in cs if cv2.contourArea(c) >= min_area]
    cs.sort(key=cv2.contourArea, reverse=True)
    return [cv2.approxPolyDP(c, 2.5, True) for c in cs[:keep]]


class Matisse:
    name, technique = "Matisse", "carta ritagliata"

    def __init__(self, photo_bgr, spec, rng):
        self.rng = rng
        base = spec.get("base", 0.72)                # dove finisce il soggetto, in frazione d'altezza
        sm = smooth(photo_bgr)
        kidx, kbgr = kmeans_labels(sm, 8)
        sky = sky_mask(sm, kidx, kbgr, spec.get("sky_max", 0.62))
        L = cv2.cvtColor(sm, cv2.COLOR_BGR2LAB)[..., 0].astype(int)
        hsv = cv2.cvtColor(sm, cv2.COLOR_BGR2HSV)
        hh, ss, vv = (hsv[..., i].astype(int) for i in range(3))
        # classi per tinta: 1 muri caldi, 2 rossi, 3 verdi, 4 chiari, 5 scuri, 6 pietra in ombra, 7 azzurri
        idx = np.full((H, W), 6, np.uint8)
        idx[(ss < 55) & (vv > 172)] = 4
        warm = (ss >= 55) & ((hh < 34) | (hh > 135))
        idx[warm] = 1
        idx[warm & ((hh < 11) | (hh > 135))] = 2
        idx[warm & (hh >= 11) & (hh < 34) & (vv < 120)] = 2
        idx[(ss >= 45) & (hh >= 34) & (hh <= 90)] = 3
        idx[(ss >= 55) & (hh > 90) & (hh <= 135)] = 7
        idx[L < 62] = 5
        idx = cv2.medianBlur(idx, 9)
        ys = np.arange(H)[:, None]
        zone = (ys < H * (base + 0.028)) & ~sky
        rows = np.where(zone.mean(1) > 0.04)[0]
        top = rows[0] / H if len(rows) else 0.3

        pieces = []
        j = lambda: int(rng.integers(-10, 11))  # noqa: E731

        def block(y0, y1, color, tilt):
            poly = np.array([[-30, y0 + j() - tilt], [W + 30, y0 + j() + tilt], [W + 30, y1 + j() - tilt], [-30, y1 + j() + tilt]], np.int32)
            pieces.append((poly.reshape(-1, 1, 2), color, "fondo"))

        split = int(H * min(max(top + 0.10, 0.30), base - 0.12))
        block(-40, split + 50, (36, 92, 190), 14)
        block(split, int(H * (base - 0.015)), (70, 150, 214), -12)
        block(int(H * (base - 0.03)), int(H * (base + 0.15)), (243, 196, 70), 10)
        block(int(H * (base + 0.13)), H + 40, (226, 142, 170), -8)

        for c in shapes(zone, 25, 9, 6000, 3):               # la sagoma del soggetto, sotto a tutto
            pieces.append((c, (232, 112, 44), "casa"))
        cols = {1: [(248, 176, 52), (244, 150, 40)], 6: [(246, 190, 96), (240, 160, 70)], 4: [(250, 245, 232)],
                2: [(214, 40, 92), (226, 62, 44)], 7: [(120, 180, 226), (70, 150, 214)], 5: [(28, 40, 124), (24, 24, 30)],
                3: [(18, 140, 92), (112, 176, 60)]}
        for cls, keep, min_area in [(1, 10, 1500), (6, 10, 1500), (4, 12, 700), (2, 14, 600), (7, 6, 900), (5, 16, 600), (3, 10, 900)]:
            for i, sh in enumerate(shapes(zone & (idx == cls), 11, 7, min_area, keep)):
                pieces.append((sh, cols[cls][i % len(cols[cls])], "pezzo"))
        pieces = pieces[:70]

        n_bg = sum(1 for p in pieces if p[2] == "fondo")
        n = len(pieces)
        events = []
        for i, (poly, color, grp) in enumerate(pieces):
            rgba, x0, y0 = self.paper_piece(poly, color)
            if grp == "fondo":
                ts, fly = i * 0.038, 0.064
                side = -1 if i % 2 == 0 else 1
                start = (side * (W + 80), 0, side * 3.0)
            else:
                k = (i - n_bg) / max(1, n - n_bg - 1)
                ts, fly = n_bg * 0.038 + 0.03 + (1 - n_bg * 0.038 - 0.11) * k ** 0.9, 0.073
                ang = rng.uniform(0, 2 * np.pi)
                start = (np.cos(ang) * 900, np.sin(ang) * 1300 - 200, rng.uniform(-40, 40))
            events.append((ts, fly, self.flight(rgba, x0, y0, start)))
        self.n = n
        self.ev = Events(paper_ground(rng), events)

    def paper_piece(self, poly, color, pad=30):
        x, y, w, h = cv2.boundingRect(poly)
        x0, y0 = x - pad, y - pad
        m = np.zeros((h + 2 * pad, w + 2 * pad), np.uint8)
        cv2.fillPoly(m, [poly - (x0, y0)], 255, lineType=cv2.LINE_AA)
        a = m.astype(np.float32) / 255
        n = self.rng.normal(0, 1, m.shape).astype(np.float32)
        streak = cv2.GaussianBlur(n, (0, 0), sigmaX=22, sigmaY=1.5) * 26 + cv2.GaussianBlur(n, (0, 0), 0.8) * 3
        col = np.clip(np.array(color, np.float32)[None, None] + streak[..., None], 0, 255)
        sh = cv2.GaussianBlur(np.roll(np.roll(a, 7, 0), 5, 1), (0, 0), 6) * 0.30
        alpha = a + sh * (1 - a)
        rgb = col * (a / np.maximum(alpha, 1e-4))[..., None]
        return np.dstack([rgb, alpha * 255]).astype(np.float32), x0, y0

    @staticmethod
    def flight(rgba, x0, y0, start):
        h, w = rgba.shape[:2]

        def draw(canvas, p):
            p = min(p, 1.0)
            e = 1 - (1 - p) ** 3
            dx, dy, rot = (v * (1 - e) for v in start)
            sc = 1 + 0.10 * (1 - e)
            if abs(rot) > 0.2 or sc > 1.003:
                d = int(np.hypot(w, h) * sc) + 4
                M = cv2.getRotationMatrix2D((w / 2, h / 2), rot, sc)
                M[0, 2] += (d - w) / 2
                M[1, 2] += (d - h) / 2
                img = cv2.warpAffine(rgba, M, (d, d), flags=cv2.INTER_LINEAR)
                blit(canvas, img, int(x0 + dx) - (d - w) // 2, int(y0 + dy) - (d - h) // 2)
            else:
                blit(canvas, rgba, x0, y0)
        return draw

    def frame(self, p):
        return self.ev.frame(p)

    def final(self):
        return self.ev.final()


# ------------------------------------------------------------------ Seurat: puntini
class Seurat:
    name, technique = "Seurat", "puntini di colore puro"

    def __init__(self, photo_bgr, spec, rng, stages=22):
        dt = float(spec.get("detail", 0))          # "detail" nella scheda (0-1): più contrasto locale e meno rumore di colore, per i particolari
        if dt:
            lab = cv2.cvtColor(photo_bgr, cv2.COLOR_BGR2LAB)
            lab[..., 0] = cv2.createCLAHE(clipLimit=2 + 2 * dt, tileGridSize=(8, 8)).apply(lab[..., 0])
            photo_bgr = cv2.cvtColor(lab, cv2.COLOR_LAB2BGR)
        hsv = cv2.cvtColor(photo_bgr, cv2.COLOR_BGR2HSV).astype(np.float32)
        hsv[..., 1] = np.clip(hsv[..., 1] * 1.55 + 26, 0, 255)
        hsv[..., 2] = np.clip((hsv[..., 2] - 128) * 1.08 + 136, 0, 255)
        base = cv2.GaussianBlur(cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR), (0, 0), 2.2)
        bh = cv2.cvtColor(base, cv2.COLOR_BGR2HSV).astype(np.float32)
        dots = []
        layers = [tuple(x) for x in spec.get("dots", [(17, 12), (13, 9), (10, 7), (9, 5)])]   # "dots" nella scheda: puntini più fitti
        for li, (step, r) in enumerate(layers):
            xs, ys = np.meshgrid(np.arange(0, W + step, step), np.arange(0, H + step, step))
            xs = (xs + rng.uniform(-step / 2, step / 2, xs.shape)).clip(0, W - 1).astype(int).ravel()
            ys = (ys + rng.uniform(-step / 2, step / 2, ys.shape)).clip(0, H - 1).astype(int).ravel()
            c = bh[ys, xs].copy()
            n = len(xs)
            kind = rng.random(n)
            c[:, 0] = (c[:, 0] + rng.normal(0, 10, n) * (1 - 0.5 * dt)) % 180                     # tinta vicina
            comp = kind < 0.18 * (1 - 0.5 * dt)                                                   # ogni tanto il complementare
            c[comp, 0] = (c[comp, 0] + 90) % 180
            c[comp, 1] *= 0.8
            c[:, 1] = np.clip(c[:, 1] * rng.uniform(0.9, 1.3, n), 0, 255)
            c[:, 2] = np.clip(c[:, 2] + rng.normal(0, 16, n) * (1 - 0.5 * dt), 0, 255)
            rgb = cv2.cvtColor(c.reshape(1, n, 3).astype(np.uint8), cv2.COLOR_HSV2RGB)[0]
            key = rng.random(n) * 0.75 + li * 0.25 * 3 / max(1, len(layers) - 1)  # prima i grandi, poi i fini
            dots += [(key[i], int(xs[i]), int(ys[i]), r + int(rng.integers(-1, 2)), tuple(int(v) for v in rgb[i])) for i in range(n)]
        dots.sort()
        canvas = np.clip(paper_ground(rng, (236, 226, 204)), 0, 255).astype(np.uint8)
        self.stages = [canvas.copy()]
        # il ritmo: pochi puntini all'inizio, poi sempre più fitti
        cuts = [int(len(dots) * (i / stages) ** 2.4) for i in range(1, stages + 1)]
        a = 0
        for b in cuts:
            for _, x, y, r, col in dots[a:b]:
                cv2.circle(canvas, (x, y), r, col, -1, lineType=cv2.LINE_AA)
            a = b
            self.stages.append(canvas.copy())
        self.count = len(dots)

    def frame(self, p):
        x = min(max(p, 0.0), 1.0) * (len(self.stages) - 1)
        i = min(int(x), len(self.stages) - 2)
        f = x - i
        return self.stages[i].astype(np.float32) * (1 - f) + self.stages[i + 1].astype(np.float32) * f

    def final(self):
        return self.stages[-1].astype(np.float32)


ENGINES = {"matisse": Matisse, "seurat": Seurat}
