"""Caroselli di «Dipinto qui» dal reel: il quadro (fotogramma a 11,5 s), un dettaglio, il pittore svelato con il cartellino,
il posto dal vero (foto del magazzino) e il confronto. Crediti della foto nell'ultima scheda e nella didascalia."""
import base64, csv, io, json, os, subprocess, yaml
from PIL import Image
import motore
from motore import esc

MAG = "/home/claude/da-vicino-materiali/immagini"
PAL = {"bg": "#E9E3D8", "ink": "#1E1B17", "acc": "#C8352B", "line": "#D6CEC0", "card": "#F7F2E8"}
CSS = """
.full{position:absolute;inset:0;background-size:cover;background-position:center}
.s.foto .top,.s.foto .bot{color:#fff;text-shadow:0 2px 10px rgba(0,0,0,.6)}
.cardx{position:absolute;left:0;bottom:30px;background:var(--card);border-radius:24px;padding:30px 36px;box-shadow:0 18px 40px rgba(0,0,0,.25);max-width:760px}
.cardx .t{font:500 66px/1.1 Lora}
.cardx .tag{display:inline-block;margin-top:14px;background:#F2C94C;font:800 32px Inter;padding:4px 14px;border-radius:6px}
.cardx p{font:600 34px/1.3 Inter;margin-top:10px}
.wall{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 30%,#F1ECE2,#DCD4C6)}
.cornice{position:absolute;left:50%;top:40px;transform:translateX(-50%);width:520px;height:650px;border:22px solid #4A3424;box-shadow:0 24px 40px rgba(0,0,0,.35),inset 0 0 0 4px #8A6A3E;background-size:cover;background-position:center}
.cart{position:absolute;left:0;right:0;bottom:0;background:var(--card);border-radius:24px;padding:30px 40px;box-shadow:0 14px 30px rgba(0,0,0,.18)}
.cart .k{font:700 24px Inter;letter-spacing:.2em;text-transform:uppercase;color:#7A7064}
.cart .p{font:500 110px/1 Lora;color:var(--acc);margin:6px 0 14px}
.cart .l{font:800 38px/1.2 Inter}
.cart .c{font:500 28px/1.4 Inter;color:#5E554B;margin-top:8px}
.dalvero{position:absolute;left:0;bottom:30px;background:rgba(20,18,15,.72);color:#fff;border-radius:18px;padding:18px 26px;font:700 34px/1.25 Inter;max-width:820px}
.duo{position:absolute;left:0;right:0;top:20px;display:flex;gap:24px;justify-content:center}
.duo figure{width:450px;height:600px;border:16px solid #4A3424;background-size:cover;background-position:center;position:relative;box-shadow:0 18px 30px rgba(0,0,0,.3)}
.duo figcaption{position:absolute;left:12px;top:12px;background:var(--card);font:800 24px Inter;letter-spacing:.12em;text-transform:uppercase;padding:6px 14px;border-radius:999px}
.dom{position:absolute;left:0;right:0;top:680px}
.dom .t{font:500 60px/1.1 Lora}
.dom .tag{display:inline-block;margin-top:12px;background:#F2C94C;font:800 30px Inter;padding:4px 14px;border-radius:6px}
.dom small{display:block;margin-top:26px;font:500 22px/1.4 Inter;color:#6F665A}
"""

def data_uri(img, q=88):
    b = io.BytesIO(); img.convert("RGB").save(b, "JPEG", quality=q)
    return "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode()

def cover(img, w, h):
    r = max(w / img.width, h / img.height)
    im = img.resize((round(img.width * r), round(img.height * r)), Image.LANCZOS)
    x, y = (im.width - w) // 2, (im.height - h) // 2
    return im.crop((x, y, x + w, y + h))

def catalogo():
    cat = {}
    for f in os.listdir(MAG):
        if f.startswith("catalogo-"):
            for r in csv.DictReader(open(os.path.join(MAG, f))): cat[r["file"]] = r
    return cat

def carosello(id_, video, acc_nome, d, credito, cartella):
    tmp = f"/tmp/quadro-{id_}.jpg"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "11.5", "-i", video, "-frames:v", "1", "-q:v", "2", tmp], check=True)
    quadro = Image.open(tmp)
    q45 = quadro.crop((0, 285, 1080, 1635))
    dett = quadro.crop((220, 560, 860, 1360)).resize((1080, 1350), Image.LANCZOS)
    foto = cover(Image.open(os.path.join(MAG, d["foto"])), 1080, 1350)
    Q, D, F = data_uri(q45), data_uri(dett), data_uri(foto)
    s = []
    s.append(f'<div class="full" style="background-image:url({Q});left:-64px;right:-64px;top:-130px;bottom:-140px"></div>'
             f'<div class="cardx"><div class="t">Bello come un dipinto.</div><span class="tag">Sì, ma di chi?</span></div>')
    s.append(f'<div class="full" style="background-image:url({D});left:-64px;right:-64px;top:-130px;bottom:-140px"></div>'
             f'<div class="cardx"><div class="t">Indovina il posto. E il pittore.</div><p>Scrivilo nei commenti, poi scorri.</p></div>')
    s.append(f'<div class="wall" style="left:-64px;right:-64px;top:-130px;bottom:-140px"></div><div class="cornice" style="background-image:url({Q})"></div>'
             f'<div class="cart"><div class="k">Alla maniera di</div><div class="p">{esc(d["pittore"])}</div><div class="l">{esc(d["luogo"])}</div>'
             f'<div class="c">{esc(d["cartellino"])}</div></div>')
    s.append(f'<div class="full" style="background-image:url({F});left:-64px;right:-64px;top:-130px;bottom:-140px"></div>'
             f'<div class="dalvero">Dal vero · {esc(d["luogo"])}</div>')
    s.append(f'<div class="wall" style="left:-64px;right:-64px;top:-130px;bottom:-140px"></div>'
             f'<div class="duo"><figure style="background-image:url({Q})"><figcaption>Dipinto</figcaption></figure>'
             f'<figure style="background-image:url({F})"><figcaption>Dal vero</figcaption></figure></div>'
             f'<div class="dom"><div class="t">Più bello dipinto o dal vero?</div><span class="tag">Scrivilo nei commenti</span>'
             f'<small>{esc(credito)}</small></div>')
    out = motore.rendi(s, CSS, cartella, "Dipinto qui", acc_nome, PAL, classi={0: "foto", 1: "foto", 3: "foto"})
    # le schede a tutta foto hanno la cornice in chiaro: classe «foto» sulla prima, seconda e quarta
    return out
