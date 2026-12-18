"""Motore dei caroselli «da vicino»: una pagina HTML con N schede 1080×1350, fotografate una per una con Chromium.
Cornice comune (come i caroselli del 16 novembre): in alto rubrica e «<Quartiere> da vicino», in basso barra di
avanzamento e freccia. Ogni rubrica fornisce il contenuto delle schede (HTML interno) e la sua palette."""
import html, json, os, pathlib
from playwright.sync_api import sync_playwright

W, H = 1080, 1350
esc = html.escape

BASE_CSS = """
*{box-sizing:border-box;margin:0;padding:0}
body{background:#222;font-family:Inter,sans-serif}
.s{width:1080px;height:1350px;position:relative;overflow:hidden;background:var(--bg);color:var(--ink)}
.top{position:absolute;left:64px;right:64px;top:52px;display:flex;justify-content:space-between;align-items:center;
  font:700 26px/1 Inter;letter-spacing:.14em;text-transform:uppercase;z-index:5}
.top .rub{display:flex;align-items:center;gap:14px}
.top .dot{width:18px;height:18px;border-radius:50%;background:var(--acc)}
.top .acc{opacity:.8}
.bot{position:absolute;left:64px;right:64px;bottom:52px;display:flex;align-items:center;gap:22px;z-index:5}
.bar{flex:1;height:8px;border-radius:4px;background:var(--line);overflow:hidden}
.bar i{display:block;height:100%;background:var(--acc);border-radius:4px}
.n{font:700 24px Inter;letter-spacing:.08em;opacity:.75;min-width:70px;text-align:right}
.arr{width:64px;height:64px;border-radius:50%;background:var(--acc);display:flex;align-items:center;justify-content:center}
.arr svg{width:30px;height:30px}
.body{position:absolute;left:64px;right:64px;top:130px;bottom:140px}
.credits{position:absolute;left:64px;right:64px;bottom:120px;font:500 19px/1.35 Inter;opacity:.7}
"""

def freccia(colore="#fff"):
    return f'<svg viewBox="0 0 24 24"><path d="M5 12h13M12 5l7 7-7 7" stroke="{colore}" stroke-width="3" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'

def cornice(i, n, rubrica, account_nome, interno, ultima=False, classe=""):
    pct = int(100 * (i + 1) / n)
    arr = "" if ultima else f'<div class="arr">{freccia()}</div>'
    return (f'<section class="s {classe}" id="s{i}"><div class="top"><div class="rub"><span class="dot"></span>{esc(rubrica)}</div>'
            f'<div class="acc">{esc(account_nome)} da vicino</div></div>'
            f'<div class="body">{interno}</div>'
            f'<div class="bot"><div class="bar"><i style="width:{pct}%"></i></div><div class="n">{i+1}/{n}</div>{arr}</div></section>')

def rendi(schede_html, css, cartella, rubrica, account_nome, palette, classi=None):
    """schede_html: lista di HTML interni. Scrive 01.jpg… nella cartella e restituisce i percorsi."""
    cartella = pathlib.Path(cartella); cartella.mkdir(parents=True, exist_ok=True)
    n = len(schede_html)
    vars_ = ";".join(f"--{k}:{v}" for k, v in palette.items())
    pagina = (f"<!doctype html><html><head><meta charset='utf-8'><style>:root{{{vars_}}}{BASE_CSS}{css}</style></head><body>"
              + "".join(cornice(i, n, rubrica, account_nome, h, ultima=(i == n - 1), classe=(classi or {}).get(i, "")) for i, h in enumerate(schede_html)) + "</body></html>")
    (cartella / "pagina.html").write_text(pagina, encoding="utf-8")
    out = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": W, "height": H}, device_scale_factor=1)
        pg.goto("file://" + str((cartella / "pagina.html").resolve()))
        pg.wait_for_timeout(300)
        for i in range(n):
            f = cartella / f"{i+1:02d}.jpg"
            pg.locator(f"#s{i}").screenshot(path=str(f), type="jpeg", quality=92)
            out.append(str(f))
        b.close()
    return out
