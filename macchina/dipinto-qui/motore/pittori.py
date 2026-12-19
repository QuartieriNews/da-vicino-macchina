"""Dipinto qui · pittori animati: Van Gogh, Munch, Hokusai, Klimt, Leonardo (il quadro finito; motori.py li anima).

Copiato il 19/12 dal documento di progetto claude/dipinto-qui-codice-pittori.md (versione del 16 novembre), solo i
cinque pittori in uso nella serie e gli strumenti che servono loro (Monet, Cézanne, Caravaggio, Giotto e Turner
erano solo nel provino).
"""
import sys
import os
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from base import (W, H, Ctx, Canvas, blur, gradmap, orientation, blend_field, trace, seeds, paint_layer,  # noqa: E402,F401
                  finish, paper, hsv_of, lic, weave)

YY, XX = np.mgrid[0:H, 0:W].astype(np.float32)


def ground_field(c, dx=1.0, dy=0.0, rho=9, wmax=1.0):
    tx, ty, coh, st = orientation(c.gray, 2.0, rho)
    w = np.clip(coh * 1.6, 0, 1) * np.clip(st / (np.percentile(st, 70) + 1e-9), 0, 1) * wmax
    return blend_field(tx, ty, w.astype(np.float32), np.full((H, W), dx, np.float32), np.full((H, W), dy, np.float32))


def stream_field(psi):
    gy, gx = np.gradient(psi)
    vx, vy = gy, -gx
    n = np.hypot(vx, vy) + 1e-6
    return (vx / n).astype(np.float32), (vy / n).astype(np.float32)


def edge_strokes(cv, c, color, width, length, every=6, lo=40, hi=110, mask=None, jitter=0, keep=1.0, step=2.5):
    sm = cv2.cvtColor(c.sm, cv2.COLOR_BGR2GRAY)
    e = cv2.Canny(sm, lo, hi)
    if mask is not None:
        e[~mask] = 0
    ys, xs = np.nonzero(e)
    rng = cv.rng
    pick = rng.permutation(len(xs))[: max(1, len(xs) // every)]
    tx, ty, _, _ = orientation(c.gray, 1.5, 3.0)
    for i in pick:
        if rng.random() > keep:
            continue
        x, y = float(xs[i]), float(ys[i])
        col = np.asarray(color, np.float32) + rng.normal(0, jitter, 3)
        pts = trace(tx, ty, x, y, max(1, int(length / step)), step, 0.8)
        cv.stroke(pts, col, width)


def sky_layout(c):
    """Stelle, luna e vortici della «Notte stellata»: dati a mano o messi da soli dove il cielo è più libero."""
    if "stars" in c.extra:
        return c.extra["stars"], c.extra["moon"], c.extra["vort"]
    m = c.sky.astype(np.uint8)
    m[:24], m[:, :24], m[:, -24:] = 0, 0, 0
    dist = cv2.distanceTransform(m, cv2.DIST_L2, 5)
    d = dist.copy()
    picks = []
    while len(picks) < 8:
        y, x = np.unravel_index(int(d.argmax()), d.shape)
        r = float(dist[y, x])
        if r < 46:
            break
        picks.append((int(x), int(y), r))
        cv2.circle(d, (int(x), int(y)), int(min(r * 1.6, 420) + 60), 0, -1)
    if not picks:
        return [], None, [(W * 0.6, 300, 1.6, 160)]
    # la luna nel posto più libero in alto, le stelle negli altri
    picks.sort(key=lambda t: -t[2] + 0.25 * t[1])
    mx, my, mr = picks[0]
    moon = (mx, my, int(min(72, mr * 0.42)))
    stars = [(x, y, int(np.clip(r * 0.32, 18, 46))) for x, y, r in picks[1:7]]
    vort = [(mx - 120, my + 80, 2.2, int(min(190, mr * 0.9)))]
    for k, (x, y, r) in enumerate(picks[1:4]):
        vort.append((x + 40, y + 30, (-1.3, 1.1, -0.8)[k], int(min(140, r * 0.8))))
    return stars, moon, vort


# ============================================================ Van Gogh: notte stellata
def van_gogh(c):
    rng = c.rng(1)
    sky = c.sky
    psi = YY + 38 * np.sin(XX / 160 + YY / 290)
    stars, moon, vort = sky_layout(c)
    for vx, vy, s, r in vort:
        psi += s * r * np.log(((XX - vx) ** 2 + (YY - vy) ** 2 + r * r) / (r * r)) * 0.5
    sfx, sfy = stream_field(psi)
    noise = blur(rng.normal(0, 1, (H, W)).astype(np.float32), 30)
    noise = noise / (noise.std() + 1e-6) * 0.9
    t = np.clip(0.5 + 0.42 * np.sin(2 * np.pi * psi / 120 + noise) + 0.12 * noise, 0, 1)
    skycol = gradmap(t, [(0, (22, 44, 120)), (0.35, (40, 78, 165)), (0.62, (88, 132, 196)), (0.84, (150, 182, 212)), (1, (205, 214, 196))])
    skycol *= (0.78 + 0.22 * np.clip(YY / 1100, 0, 1))[..., None]

    lum = blur(c.gray, 1.0)
    hsv = hsv_of(c.rgb)
    night = gradmap(lum, [(0, (12, 18, 44)), (0.28, (30, 52, 108)), (0.48, (58, 98, 156)), (0.66, (108, 142, 168)), (0.82, (170, 178, 160)), (1, (230, 214, 150))])
    warm = ((hsv[..., 0] < 22) | (hsv[..., 0] > 165)) & (hsv[..., 1] > 70)
    warmcol = gradmap(lum, [(0, (40, 30, 30)), (0.4, (120, 78, 40)), (0.7, (190, 130, 50)), (1, (235, 190, 90))])
    w = blur(warm.astype(np.float32), 2.0)[..., None] * 0.75
    ground = night * (1 - w) + warmcol * w
    lit = (hsv[..., 1] > 105) & ((hsv[..., 0] < 16) | (hsv[..., 0] > 168)) & (hsv[..., 2] > 140) & ~sky
    ground[lit] = (246, 200, 70)
    ref = np.where(sky[..., None], skycol, ground)

    gfx, gfy = ground_field(c, 1.0, 0.0)
    fx = np.where(sky, sfx, gfx).astype(np.float32)
    fy = np.where(sky, sfy, gfy).astype(np.float32)

    cv = Canvas(blur(ref, 40) if c.extra.get("anim") else blur(ref, 6), rng)
    paint_layer(cv, blur(ref, 4), fx, fy, 15, 15, 44, jitter=6)
    paint_layer(cv, ref, fx, fy, 9, 10, 44, jitter=9, mask=sky)
    for x, y, r in stars + ([moon] if moon else []):
        for rr in np.arange(r * 2.4, r * 1.05, -9):
            col = [(230, 222, 150), (248, 242, 205), (160, 190, 210)][int(rr / 9) % 3]
            a0 = rng.uniform(0, 360)
            for k in range(3):
                ang = np.deg2rad(np.arange(a0 + k * 120, a0 + k * 120 + 100, 6))
                pts = np.stack([x + rr * np.cos(ang), y + rr * np.sin(ang)], -1)
                cv.stroke(pts, np.asarray(col) + rng.normal(0, 6, 3), 7)
    ground_mask = ~sky
    paint_layer(cv, ref, fx, fy, 8, 9, 28, jitter=10, mask=ground_mask)
    st = orientation(c.gray, 2.0, 4.0)[3]
    detail = ground_mask & (st > np.percentile(st, 75))
    paint_layer(cv, ref, fx, fy, 5, 6, 16, jitter=8, mask=detail)
    edge_strokes(cv, c, (16, 26, 64), 4, 18, every=5, mask=ground_mask, jitter=6)
    for x, y, r in stars:
        for rr in np.arange(r, 4, -6):
            ang = np.deg2rad(np.arange(0, 360, 8))
            pts = np.stack([x + rr * np.cos(ang), y + rr * np.sin(ang)], -1)
            cv.stroke(pts, (252, 220, 80) if rr > r * 0.45 else (255, 246, 200), 7)
    x, y, r = moon if moon else (0, 0, 0)
    for rr in (np.arange(r, r * 0.45, -7) if moon else []):
        ang = np.deg2rad(np.arange(-150, 120, 6))
        pts = np.stack([x + rr * np.cos(ang), y + rr * np.sin(ang)], -1)
        cv.stroke(pts, (250, 190, 56) if rr > r * 0.7 else (255, 226, 120), 8)
    return finish(cv, fx, fy, relief=1.25, streak=0.6, spec=0.08)


# ============================================================ Munch: onde di colore, cielo dell'Urlo
def munch(c):
    rng = c.rng(4)
    sky = c.sky
    band = YY + 60 * np.sin(XX / 170 + YY / 380) + 28 * np.sin(XX / 64 + 1.3)
    t = (band / 260) % 1.0
    skycol = gradmap(t, [(0, (214, 72, 38)), (0.22, (236, 128, 44)), (0.42, (240, 182, 72)), (0.58, (226, 112, 52)),
                         (0.74, (186, 60, 46)), (0.88, (232, 150, 60)), (1, (214, 72, 38))])
    low = np.clip((YY - 760) / 360, 0, 1)[..., None]
    skycol = skycol * (1 - 0.55 * low) + np.array((96, 130, 150), np.float32) * 0.55 * low
    sfx, sfy = stream_field(band)

    lum = blur(c.gray, 3)
    hsv = hsv_of(c.rgb)
    ground = gradmap(lum, [(0, (16, 22, 46)), (0.28, (34, 54, 104)), (0.45, (74, 98, 134)), (0.6, (150, 116, 72)), (0.78, (214, 160, 86)), (1, (236, 212, 160))])
    warm = blur((((hsv[..., 0] < 22) | (hsv[..., 0] > 165)) & (hsv[..., 1] > 60)).astype(np.float32), 4)[..., None]
    ground = ground * (1 - 0.5 * warm) + gradmap(lum, [(0, (60, 26, 26)), (0.5, (176, 82, 46)), (1, (232, 150, 80))]) * 0.5 * warm
    water = c.water & ~sky
    wv = (YY + 30 * np.sin(XX / 60 + YY / 40)) / 50 % 1
    ground = np.where(water[..., None], gradmap(wv, [(0, (18, 30, 70)), (0.5, (44, 72, 128)), (1, (18, 30, 70))]), ground)
    ref = np.where(sky[..., None], skycol, ground)

    tx, ty, coh, st = orientation(blur(c.gray, 6), 2.0, 14)
    gfx, gfy = blend_field(tx, ty, np.clip(coh * 1.5, 0, 1).astype(np.float32), np.ones((H, W), np.float32), np.zeros((H, W), np.float32))
    wfx, wfy = stream_field(YY + 30 * np.sin(XX / 60 + YY / 40))
    fx = np.where(sky, sfx, np.where(water, wfx, gfx)).astype(np.float32)
    fy = np.where(sky, sfy, np.where(water, wfy, gfy)).astype(np.float32)

    cv = Canvas(paper((150, 112, 72), rng, 10, 4), rng)
    paint_layer(cv, blur(ref, 5), fx, fy, 13, 13, 90, jitter=6, curv=0.5)
    paint_layer(cv, ref, fx, fy, 10, 9, 80, jitter=8, curv=0.5)
    paint_layer(cv, ref, fx, fy, 9, 6, 50, jitter=10, curv=0.6, mask=~sky)
    edge_strokes(cv, c, (20, 24, 44), 5, 30, every=10, lo=50, hi=140, mask=~sky, jitter=6)
    return finish(cv, fx, fy, relief=0.5, streak=0.5, weave_amp=0.0)


# ============================================================ Hokusai: stampa giapponese
def hokusai(c):
    rng = c.rng(5)
    sky = c.sky
    sm = c.sm
    lab = cv2.cvtColor(sm, cv2.COLOR_BGR2LAB).astype(np.float32)
    small = cv2.resize(lab, (270, 480), interpolation=cv2.INTER_AREA).reshape(-1, 3)
    cv2.setRNGSeed(3)
    _, _, cen = cv2.kmeans(small, 9, None, (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 30, 0.5), 3, cv2.KMEANS_PP_CENTERS)
    d = ((lab[:, :, None, :] - cen[None, None]) ** 2).sum(-1)
    idx = cv2.medianBlur(d.argmin(-1).astype(np.uint8), 11)
    pal = np.array([(236, 224, 196), (196, 206, 204), (150, 172, 180), (60, 92, 132), (34, 46, 76), (210, 184, 140), (156, 134, 104),
                    (180, 104, 70), (120, 132, 86), (60, 56, 52)], np.float32)
    pal_lab = cv2.cvtColor(pal.reshape(1, -1, 3).astype(np.uint8)[..., ::-1], cv2.COLOR_BGR2LAB).reshape(-1, 3).astype(np.float32)
    mapped = []
    for cc in cen:
        dd = (pal_lab[:, 0] - cc[0]) ** 2 + 2.2 * ((pal_lab[:, 1] - cc[1]) ** 2 + (pal_lab[:, 2] - cc[2]) ** 2)
        mapped.append(pal[int(dd.argmin())])
    img = np.array(mapped, np.float32)[idx]
    sky_rows = np.where(sky.any(1))[0]
    sky_bottom = sky_rows.max() if len(sky_rows) else H // 2
    tt = np.clip(YY / (sky_bottom * 0.62), 0, 1)
    bok = gradmap(tt, [(0, (38, 64, 116)), (0.35, (70, 108, 150)), (0.7, (184, 196, 196)), (1, (236, 224, 196))])
    img = np.where(sky[..., None], bok, img)
    water = c.water & ~sky
    img = np.where(water[..., None], np.array((120, 156, 176), np.float32), img)
    # bande di nebbia (suyari-gasumi)
    mist = np.zeros((H, W), np.uint8)
    rows = np.where(sky.mean(1) > 0.15)[0]
    sb = int(np.percentile(rows, 95)) if len(rows) else 0
    bands = [(-200, 640, 0.97, 110), (-200, 430, 0.89, 78), (500, 1300, 0.82, 100), (720, 1300, 0.75, 70),
             (-200, 300, 0.40, 84), (-200, 160, 0.345, 56), (660, 1300, 0.28, 80)] if sb > 400 else []
    for (x0, x1, fy, hh) in bands:
        y = int(fy * sb)
        cv2.rectangle(mist, (x0 + hh // 2, y - hh // 2), (x1 - hh // 2, y + hh // 2), 255, -1)
        cv2.circle(mist, (x0 + hh // 2, y), hh // 2, 255, -1, cv2.LINE_AA)
        cv2.circle(mist, (x1 - hh // 2, y), hh // 2, 255, -1, cv2.LINE_AA)
    mist = (mist > 127) & sky
    mcol = gradmap(np.clip((YY % 120) / 120, 0, 1), [(0, (238, 210, 200)), (1, (244, 230, 210))])
    img = np.where(mist[..., None], mcol, img)
    # contorni neri della matrice
    lbl = np.where(sky, 99, np.where(water, 98, idx.astype(np.int32)))
    bnd = np.zeros((H, W), np.uint8)
    bnd[:, 1:][lbl[:, 1:] != lbl[:, :-1]] = 255
    bnd[1:][lbl[1:] != lbl[:-1]] = 255
    e = cv2.Canny(cv2.cvtColor(sm, cv2.COLOR_BGR2GRAY), 80, 180)
    e[sky | water] = 0
    lines = cv2.dilate(np.maximum(bnd, e), np.ones((2, 2), np.uint8))
    n, labs, stats, _ = cv2.connectedComponentsWithStats((lines > 0).astype(np.uint8))
    small_c = np.isin(labs, np.where(stats[:, cv2.CC_STAT_AREA] < 120)[0])
    lines[small_c] = 0
    # onde nell'acqua
    wl = np.zeros((H, W), np.uint8)
    for row, y in enumerate(range(1570, H + 40, 34)):
        for x in range(-40 + (row % 2) * 30, W + 40, 60):
            cv2.ellipse(wl, (x, y), (30, 16), 0, 180, 360, 255, 3, cv2.LINE_AA)
    wl[~water] = 0
    img[wl > 0] = (236, 232, 214)
    sh = np.roll(np.roll(lines, 2, 0), 1, 1)
    ink = blur((sh > 0).astype(np.float32), 0.6)[..., None]
    img = img * (1 - ink * 0.92) + np.array((34, 32, 44), np.float32) * ink * 0.92
    wood = cv2.GaussianBlur(rng.normal(0, 1, (H, W)).astype(np.float32), (0, 0), sigmaX=22, sigmaY=1.4)
    wood /= wood.std() + 1e-6
    fib = blur(rng.normal(0, 1, (H, W)).astype(np.float32), 0.8)
    img = img * (1 + 0.015 * wood[..., None] * (~sky)[..., None]) + fib[..., None] * 2.5
    stain = blur(rng.normal(0, 1, (H, W)).astype(np.float32), 90)
    img *= (1 + 0.05 * stain / (stain.std() + 1e-6))[..., None]
    if c.extra.get("anim"):
        tex = (1 + 0.015 * wood[..., None] * (~sky)[..., None]) * (1 + 0.05 * stain / (stain.std() + 1e-6))[..., None]
        U = np.empty((H, W, 3), np.float32); U[:] = (236, 224, 196)
        U = U * tex + fib[..., None] * 2.5
        passes = np.where(sky, 99, np.where(water, 98, idx.astype(np.int32)))
        keys = list(np.unique(passes))
        lumk = {k: (230 if k == 99 else float(np.array(mapped[k] if k < 98 else (120, 156, 176)).mean())) for k in keys}
        keys.sort(key=lambda k: -lumk[k])                       # come una stampa: prima i colori chiari, poi gli scuri
        R = np.zeros((H, W), np.float32)
        for i, k in enumerate(keys):
            R[passes == k] = 0.36 + 0.5 * i / max(1, len(keys)) + 0.06 * YY[passes == k] / H
        R[mist] = 0.9
        R[wl > 0] = 0.93
        inkm = (blur((sh > 0).astype(np.float32), 0.6) > 0.25)
        R[inkm] = 0.03 + 0.28 * YY[inkm] / H                     # la matrice dei contorni, dall'alto in basso
        c.extra["anim_out"] = dict(layers=[(U, None), (np.clip(img, 0, 255), R)])
    return np.clip(img, 0, 255)


# ============================================================ Klimt: oro e mosaico
def klimt(c):
    rng = c.rng(6)
    sky = c.sky
    gold = np.empty((H, W, 3), np.float32)
    gold[:] = (206, 162, 64)
    leaf = 64
    for y in range(0, H, leaf):
        for x in range(0, W, leaf):
            gold[y:y + leaf, x:x + leaf] *= rng.uniform(0.94, 1.06)
    gold *= (1 + 0.06 * blur(rng.normal(0, 1, (H, W)).astype(np.float32), 2)[..., None])
    seam = ((XX % leaf) < 1.5) | ((YY % leaf) < 1.5)
    gold[seam] *= 0.95
    img = gold.copy()
    anim = bool(c.extra.get("anim"))
    rl = np.random.default_rng(c.seed + 66)
    Rleaf = np.zeros((H, W), np.float32)
    for y in range(0, H, leaf):                                  # i fogli d'oro si posano uno alla volta
        for x in range(0, W, leaf):
            Rleaf[y:y + leaf, x:x + leaf] = rl.uniform(0.08, 0.34)
    Rtop = Rleaf.copy()
    # spirali dell'albero della vita nel cielo
    sp = np.zeros((H, W), np.uint8)
    for _ in range(14):
        x0, y0 = rng.uniform(0, W), rng.uniform(0, 1050)
        R = rng.uniform(40, 95)
        th = np.linspace(0, 3.2 * 2 * np.pi, 220)
        r = R * th / th[-1]
        sgn = 1 if rng.random() < 0.5 else -1
        pts = np.stack([x0 + r * np.cos(sgn * th), y0 + r * np.sin(sgn * th)], -1)
        cv2.polylines(sp, [np.round(pts * 4).astype(np.int32)], False, 255, 5, cv2.LINE_AA, shift=2)
        if anim:
            cv2.polylines(Rtop, [np.round(pts * 4).astype(np.int32)], False, float(0.40 + rl.uniform(0, 0.16)), 6, cv2.LINE_8, shift=2)
    sp = (sp > 100) & sky
    img[sp] = (112, 70, 30)
    for _ in range(170):
        x, y = int(rng.uniform(0, W)), int(rng.uniform(0, 1050))
        if not sky[min(y, H - 1), x]:
            continue
        k = rng.random()
        s = int(rng.integers(8, 18))
        if anim:
            cv2.circle(Rtop, (x + s // 2 if k < 0.4 else x, y + s // 2 if k < 0.4 else y), s + 2, float(0.43 + rl.uniform(0, 0.15)), -1)
        if k < 0.4:
            cv2.rectangle(img, (x, y), (x + s, y + s), (30, 26, 24) if rng.random() < 0.5 else (240, 232, 214), -1)
        elif k < 0.75:
            cv2.circle(img, (x, y), s, (232, 220, 190), -1, cv2.LINE_AA)
            cv2.circle(img, (x, y), s // 2, (150, 52, 40), -1, cv2.LINE_AA)
            cv2.circle(img, (x, y), max(2, s // 5), (30, 26, 24), -1, cv2.LINE_AA)
        else:
            cv2.circle(img, (x, y), s, (122, 80, 34), 2, cv2.LINE_AA)
    img[~sky] = gold[~sky]
    # tessere sul ponte, la torre, l'acqua
    sm = c.sm[..., ::-1].astype(np.float32)
    hsv = hsv_of(sm)
    hsv[..., 1] = np.clip(hsv[..., 1] * 1.6 + 20, 0, 255)
    vivid = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2RGB).astype(np.float32)
    pal = np.array([(206, 162, 64), (226, 196, 120), (176, 104, 54), (140, 60, 42), (98, 120, 70), (52, 100, 96), (70, 96, 150),
                    (232, 224, 204), (172, 166, 150), (40, 34, 30), (120, 96, 70)], np.float32)
    ground = ~sky
    water = ground & c.water
    lab = cv2.cvtColor(np.clip(vivid, 0, 255).astype(np.uint8)[..., ::-1], cv2.COLOR_BGR2LAB).astype(np.float32)
    small = cv2.resize(lab, (270, 480), interpolation=cv2.INTER_AREA).reshape(-1, 3)
    cv2.setRNGSeed(6)
    _, _, cen = cv2.kmeans(small, 8, None, (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 30, 0.5), 3, cv2.KMEANS_PP_CENTERS)
    reg = cv2.medianBlur((((lab[:, :, None, :] - cen[None, None]) ** 2).sum(-1)).argmin(-1).astype(np.uint8), 9)
    pal_lab = cv2.cvtColor(pal.reshape(1, -1, 3).astype(np.uint8)[..., ::-1], cv2.COLOR_BGR2LAB).reshape(-1, 3).astype(np.float32)
    regcol = np.array([pal[int(((pal_lab - cc) ** 2 * (1, 1.6, 1.6)).sum(1).argmin())] for cc in cen], np.float32)
    vivid = regcol[reg]
    y = 0
    while y < H:
        th = int(rng.integers(12, 22))
        x = int(rng.integers(-10, 0))
        while x < W:
            tw = int(rng.integers(10, 26)) if not water[min(y, H - 1), min(max(x, 0), W - 1)] else int(rng.integers(26, 60))
            cx, cy = min(max(x + tw // 2, 0), W - 1), min(y + th // 2, H - 1)
            if ground[cy, cx]:
                cc = vivid[cy, cx] * rng.uniform(0.9, 1.1) + rng.normal(0, 7, 3)
                if rng.random() < 0.08:
                    cc = np.array((214, 172, 70)) + rng.normal(0, 8, 3)
                cv2.rectangle(img, (x + 1, y + 1), (x + tw - 2, y + th - 2), tuple(float(v) for v in cc), -1)
                if anim:
                    cv2.rectangle(Rtop, (x + 1, y + 1), (x + tw - 2, y + th - 2), float(0.06 + 0.36 * (0.75 * y / H + 0.25 * rl.random())), -1)
                if rng.random() < 0.05:
                    cv2.circle(img, (cx, cy), max(2, min(tw, th) // 3), (30, 26, 24), -1)
            x += tw
        y += th
    green = ground & (hsv[..., 0] > 18) & (hsv[..., 0] < 80) & (hsv[..., 1] > 70)
    ys, xs = np.nonzero(green)
    for i in rng.choice(len(xs), min(len(xs), 900), replace=False):
        x, y = int(xs[i]), int(ys[i])
        cv2.circle(img, (x, y), int(rng.integers(4, 9)), tuple(float(v) for v in pal[[4, 5, 1, 2][int(rng.integers(0, 4))]] + rng.normal(0, 10, 3)), -1, cv2.LINE_AA)
        if anim:
            cv2.circle(Rtop, (x, y), 9, float(0.60 + rl.uniform(0, 0.06)), -1)
        if rng.random() < 0.4:
            cv2.circle(img, (x, y), 2, (240, 232, 214), -1)
    e = cv2.Canny(cv2.cvtColor(c.sm, cv2.COLOR_BGR2GRAY), 70, 160)
    sky8 = sky.astype(np.uint8)
    e[(cv2.dilate(sky8, np.ones((3, 3), np.uint8)) - sky8) > 0] = 255
    outl = cv2.dilate(e, np.ones((2, 2), np.uint8)) > 0
    img[outl] = (36, 30, 26)
    sheen = blur(rng.normal(0, 1, (H, W)).astype(np.float32), 120)
    img *= (1 + 0.08 * sheen / (sheen.std() + 1e-6))[..., None]
    if anim:
        Rtop[outl] = 0.0 + 0.12 * YY[outl] / H                      # prima i contorni: la facciata si vede subito
        Rtop[sky & (Rtop < Rleaf)] = Rleaf[sky & (Rtop < Rleaf)]
        U = paper((240, 232, 214), np.random.default_rng(c.seed + 67), 8, 2)
        G = gold * (1 + 0.08 * sheen / (sheen.std() + 1e-6))[..., None]
        c.extra["anim_out"] = dict(layers=[(U, None), (np.clip(G, 0, 255), Rleaf), (np.clip(img, 0, 255), Rtop)])
    return np.clip(img, 0, 255)


# ============================================================ Leonardo: sanguigna, tratteggio mancino, scrittura a specchio
NOTES = ["Dell'acqua che passa sotto li archi, e del moto suo",
         "che percuote le pile e torna indietro in sé medesima.",
         "Nota come la torre fa l'ombra sua sopra il fiume,",
         "e come il lume dell'aria si posa sulle pietre vecchie",
         "più chiare in alto, e più scure dove l'acqua le bagna.",
         "Le piene del fiume portano terra, rami e foglie."]


def leonardo(c):
    rng = c.rng(8)
    sky = c.sky
    pap = paper((232, 212, 172), rng, 9, 3.5)
    for _ in range(70):
        x, y, r = rng.uniform(0, W), rng.uniform(0, H), rng.uniform(2, 9)
        cv2.circle(pap, (int(x), int(y)), int(r), (196, 160, 110), -1, cv2.LINE_AA)
    pap = blur(pap, 0.8) * 0.5 + pap * 0.5
    edge_d = np.minimum(np.minimum(XX, W - 1 - XX), np.minimum(YY, H - 1 - YY))
    pap *= (0.8 + 0.2 * np.clip(edge_d / 90, 0, 1))[..., None]
    ink = np.zeros((H, W), np.float32)
    g = cv2.cvtColor(c.sm, cv2.COLOR_BGR2GRAY)
    e = cv2.Canny(g, 50, 130)
    e[sky] = 0
    cs, _ = cv2.findContours(e, cv2.RETR_LIST, cv2.CHAIN_APPROX_NONE)
    anim = bool(c.extra.get("anim"))
    Rc = np.ones((H, W), np.float32)
    cs = sorted([cc for cc in cs if len(cc) >= 30], key=lambda cc: int(cc[:, 0, 1].min()))
    for i, cc in enumerate(cs):
        p = cc[:, 0, :].astype(np.float32) + rng.normal(0, 0.7, (len(cc), 2))
        cv2.polylines(ink, [np.round(p * 4).astype(np.int32)], False, float(rng.uniform(0.55, 0.9)), 2 if rng.random() < 0.6 else 1, cv2.LINE_AA, shift=2)
        if anim:                                                  # i contorni dall'alto in basso
            cv2.polylines(Rc, [np.round(p * 4).astype(np.int32)], False, float(0.03 + 0.32 * i / max(1, len(cs))), 4, cv2.LINE_8, shift=2)
    lum = blur(c.gray, 2.5)
    lo, hi = np.percentile(lum[~sky] if (~sky).sum() > 1000 else lum, [3, 97])
    dark = 1 - np.clip((lum - lo) / (hi - lo + 1e-6), 0, 1)        # toni normalizzati: foto scure e chiare rendono uguale
    dark = np.clip((dark - 0.3) / 0.62, 0, 1)
    dark[sky] = 0
    hatch = np.zeros((H, W), np.float32)
    levels = []
    for level, spacing, ang, op in [(0.12, 10, 45, 0.8), (0.38, 6, 45, 0.85), (0.62, 9, 22, 0.75)]:
        a = np.deg2rad(ang)
        dx, dy = np.cos(a), np.sin(a)
        nx, ny = -dy, dx
        span = int((W + H) / spacing) + 4
        lay = np.zeros((H, W), np.float32)
        for k in range(-span, span):
            ox, oy = W / 2 + nx * k * spacing, H / 2 + ny * k * spacing
            t0 = -1500
            while t0 < 1500:
                L = rng.uniform(30, 90)
                p0 = (ox + dx * t0, oy + dy * t0)
                p1 = (ox + dx * (t0 + L) + rng.normal(0, 1.2), oy + dy * (t0 + L) + rng.normal(0, 1.2))
                cv2.line(lay, (int(p0[0] * 4), int(p0[1] * 4)), (int(p1[0] * 4), int(p1[1] * 4)), float(rng.uniform(0.6, 1.0)), 2, cv2.LINE_AA, shift=2)
                t0 += L + rng.uniform(2, 9)
        soft = np.clip((dark - level) / 0.08, 0, 1)
        hatch = np.maximum(hatch, lay * op * soft)
        if anim:
            levels.append(lay * op * soft)
    ink_c = ink.copy()
    ink = np.maximum(ink, hatch)
    # scrittura a specchio, nel cielo
    txt = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(txt)
    f = ImageFont.truetype(f"{HERE}/fonts/Italianno-Regular.ttf", 46)
    y = c.extra.get("notes_y", 110)
    left = c.extra.get("notes_side") == "left"                    # "notes_side": "left" quando il cielo libero è a sinistra
    for line in c.extra.get("notes", NOTES):
        if left:
            d.text((W - 60, y), line, font=f, fill=200, anchor="ra")  # dopo lo specchio finisce a sinistra
        else:
            d.text((60, y), line, font=f, fill=200, anchor="la")     # dopo lo specchio finisce a destra, lontano dall'etichetta
        y += 54
    txt = np.asarray(txt.transpose(Image.FLIP_LEFT_RIGHT)).astype(np.float32) / 255
    clear = cv2.erode(sky.astype(np.uint8), np.ones((31, 31), np.uint8)).astype(bool)
    txt[~clear] = 0
    ink = np.maximum(ink, txt * 0.85)
    inkc = np.array((118, 54, 36), np.float32)
    if anim:
        diag = (XX + YY) / (W + H)
        nl = max(1, len(c.extra.get("notes", NOTES)))
        line_i = np.clip((YY - c.extra.get("notes_y", 110)) // 54, 0, nl - 1)
        Rt = 0.86 + 0.12 * (line_i + (1 - XX / W)) / nl          # la scrittura a specchio va da destra a sinistra
        lay_t = [(ink_c, Rc)] + [(lv, s + w * diag) for lv, (s, w) in zip(levels, [(0.38, 0.18), (0.56, 0.16), (0.72, 0.12)])] + [(txt * 0.85, Rt)]
        c.extra["anim_out"] = dict(ink=lay_t, pap=pap, inkc=inkc)
    ink = blur(ink, 0.5)
    img = pap * (1 - ink[..., None] * 0.9) + inkc * ink[..., None] * 0.9
    return np.clip(img, 0, 255)


STYLES = dict(van_gogh=van_gogh, munch=munch, hokusai=hokusai, klimt=klimt, leonardo=leonardo)
