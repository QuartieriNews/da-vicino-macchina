"""Legge l'indice (central directory) degli zip su Drive con richieste parziali, senza scaricarli."""
import io, json, sys, time, zipfile, urllib.request

URL = "https://drive.usercontent.google.com/download?id={}&export=download&confirm=t"

class Remoto(io.RawIOBase):
    def __init__(self, fid):
        self.url, self.pos = URL.format(fid), 0
        req = urllib.request.Request(self.url, headers={"Range": "bytes=0-0"})
        with urllib.request.urlopen(req, timeout=60) as r:
            self.size = int(r.headers["Content-Range"].split("/")[-1])
    def seekable(self): return True
    def readable(self): return True
    def tell(self): return self.pos
    def seek(self, off, whence=0):
        self.pos = {0: off, 1: self.pos + off, 2: self.size + off}[whence]; return self.pos
    def read(self, n=-1):
        if n is None or n < 0: n = self.size - self.pos
        if n == 0 or self.pos >= self.size: return b""
        end = min(self.pos + n, self.size) - 1
        req = urllib.request.Request(self.url, headers={"Range": f"bytes={self.pos}-{end}"})
        with urllib.request.urlopen(req, timeout=120) as r:
            data = r.read()
        self.pos += len(data); return data
    def readinto(self, b):
        d = self.read(len(b)); b[:len(d)] = d; return len(d)

zips = json.load(open("zip-drive.json"))
out = {}
for nome, fid in sorted(zips.items()):
    try:
        z = zipfile.ZipFile(io.BufferedReader(Remoto(fid), buffer_size=1 << 20))
        nomi = z.namelist()
        mp4 = [n for n in nomi if n.lower().endswith(".mp4")]
        car = sorted({n.split("/")[-2] if "/" in n else "" for n in nomi if "carosello" in n.lower() and n.lower().endswith(".jpg")})
        elenchi = [n for n in nomi if n.lower().endswith(".csv")]
        out[nome] = {"mp4": mp4, "caroselli": car, "elenchi": elenchi, "file": len(nomi)}
        print(f"{nome}: {len(mp4)} mp4, {len(car)} caroselli, elenchi {elenchi[:2]}", flush=True)
    except Exception as e:
        out[nome] = {"errore": str(e)[:200]}
        print(f"{nome}: ERRORE {str(e)[:120]}", flush=True)
    time.sleep(0.5)
json.dump(out, open("indice-zip.json", "w"), ensure_ascii=False, indent=1)
