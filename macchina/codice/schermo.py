"""Misura in codice quanto dello schermo è usato: per ogni fotogramma campionato, densità di dettaglio
(gradiente) nelle tre fasce orizzontali. Una fascia «vuota» ha quasi solo fondo uniforme."""
import subprocess
import numpy as np

W, H = 135, 240


def fotogrammi(path, n=16, durata=None):
    if durata is None:
        out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                             capture_output=True, text=True).stdout
        durata = float(out)
    fps = n / durata
    raw = subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-i", path, "-vf",
                          f"fps={fps:.5f},scale={W}:{H},format=gray", "-f", "rawvideo", "-"],
                         capture_output=True).stdout
    k = len(raw) // (W * H)
    return np.frombuffer(raw[:k * W * H], dtype=np.uint8).reshape(k, H, W).astype(np.float32)


def fasce(path, soglia=4.0):
    fr = fotogrammi(path)
    gy = np.abs(np.diff(fr, axis=1))[:, :, :-1]
    gx = np.abs(np.diff(fr, axis=2))[:, :-1, :]
    g = gx + gy
    t = g.shape[1] // 3
    dens = np.stack([g[:, :t].mean(axis=(1, 2)), g[:, t:2 * t].mean(axis=(1, 2)), g[:, 2 * t:].mean(axis=(1, 2))], 1)
    vuoto_basso = float((dens[:, 2] < soglia).mean())
    return {"dettaglio_fasce": dens.round(1).tolist(), "terzo_basso_vuoto_quota": round(vuoto_basso, 2)}
