"""Caroselli di «Il weekend»: copertina, una scheda per evento, scheda finale con domanda e fonti."""
import motore
from motore import esc

PALETTE = {"bg": "#F3ECE0", "ink": "#1E1A17", "acc": "#D9482B", "line": "#E2D6C3", "card": "#FFFDF8", "muted": "#6E6258"}
GIORNI = {"sab": "Sabato", "dom": "Domenica"}

CSS = """
.cov{height:100%;display:flex;flex-direction:column;justify-content:center;gap:34px}
.cov .kick{font:700 30px Inter;letter-spacing:.2em;text-transform:uppercase;color:var(--acc)}
.cov .date{font:400 270px/0.86 Anton;letter-spacing:-.01em;color:var(--ink)}
.cov .date small{display:block;font-size:120px;color:var(--acc);margin-top:14px}
.cov h1{font:800 62px/1.08 Inter;max-width:900px}
.cov .chips{display:flex;gap:14px;flex-wrap:wrap}
.chip{display:inline-block;border:3px solid var(--ink);border-radius:999px;padding:10px 24px;font:700 28px Inter}
.ticket{position:absolute;right:-40px;top:120px;width:300px;height:170px;background:var(--acc);border-radius:22px;transform:rotate(12deg);opacity:.95}
.ticket:before,.ticket:after{content:"";position:absolute;top:58px;width:54px;height:54px;border-radius:50%;background:var(--bg)}
.ticket:before{left:-27px}.ticket:after{right:-27px}
.ev{height:100%;display:flex;flex-direction:column;gap:26px;padding-top:30px}
.ev .when{display:flex;align-items:stretch;gap:0;align-self:flex-start;border:4px solid var(--ink);border-radius:22px;overflow:hidden}
.ev .when .d{background:var(--ink);color:var(--bg);padding:18px 26px;font:400 64px/1 Anton;text-transform:uppercase;letter-spacing:.02em}
.ev .when .h{padding:18px 26px;font:800 44px/1 Inter;display:flex;align-items:center}
.ev .cat{font:700 26px Inter;letter-spacing:.18em;text-transform:uppercase;color:var(--acc)}
.ev h2{font:800 70px/1.05 Inter;letter-spacing:-.01em}
.ev p{font:500 37px/1.38 Inter;color:#3B332D;max-width:930px}
.ev .where{margin-top:auto;display:flex;gap:22px;align-items:flex-start;background:var(--card);border-radius:24px;padding:28px 30px;border:2px solid var(--line)}
.ev .pin{flex:none;width:58px;height:58px;border-radius:50% 50% 50% 0;transform:rotate(-45deg);background:var(--acc);margin-top:6px}
.ev .where b{display:block;font:800 36px/1.2 Inter}
.ev .where span{display:block;font:500 30px/1.3 Inter;color:var(--muted);margin-top:6px}
.ev .price{position:absolute;right:0;top:30px;background:var(--acc);color:#fff;font:800 34px Inter;padding:14px 26px;border-radius:999px;transform:rotate(4deg)}
.deco{position:absolute;right:-30px;top:330px;width:520px;height:520px;pointer-events:none}
.deco .num{position:absolute;right:40px;top:-40px;font:400 520px/1 Anton;color:transparent;-webkit-text-stroke:4px var(--line)}
.deco .ico{position:absolute;right:120px;top:150px;width:250px;height:250px;color:var(--acc);opacity:.9}
.deco .ico svg{width:100%;height:100%}
.ev .where{position:relative;z-index:2}
.ev p{position:relative;z-index:2;max-width:640px}
.foto{position:relative;width:100%;height:460px;border-radius:24px;overflow:hidden;border:6px solid #fff;box-shadow:0 16px 36px rgba(30,26,23,.16);
 transform:rotate(-1deg);background:#222;flex:none;z-index:2}
.foto .bg{position:absolute;inset:-30px;background-size:cover;background-position:center;filter:blur(22px) brightness(.75)}
.foto img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.foto.rit img{object-fit:contain}
.foto .cr{position:absolute;left:0;right:0;bottom:0;padding:34px 18px 10px;font:600 19px/1.2 Inter;color:#fff;background:linear-gradient(transparent,rgba(0,0,0,.65))}
.ev.cf{gap:18px;padding-top:10px}
.ev.cf .when .d{font-size:52px;padding:12px 22px}
.ev.cf .when .h{font-size:34px;padding:12px 22px}
.ev.cf h2{font-size:56px}
.ev.cf p{font-size:31px;max-width:900px}
.ev.cf .where{padding:20px 24px}
.ev.cf .where b{font-size:31px}.ev.cf .where span{font-size:26px}
.ev.cf ~ .deco, .deco.cf{display:none}
.fin{height:100%;display:flex;flex-direction:column;justify-content:center;gap:40px}
.fin h2{font:400 150px/0.9 Anton;color:var(--acc)}
.fin p{font:700 46px/1.25 Inter;max-width:900px}
.fin .src{font:500 27px/1.45 Inter;color:var(--muted);border-top:3px solid var(--line);padding-top:28px}
"""

def copertina(acc, weekend, n_eventi):
    return (f'<div class="ticket"></div><div class="cov"><div class="kick">Il weekend nel quartiere</div>'
            f'<div class="date">{esc(weekend["giorni"])}<small>{esc(weekend["mese"])}</small></div>'
            f'<h1>{n_eventi} cose da fare {esc(acc["prep_apertura"])} questo fine settimana</h1>'
            f'<div class="chips"><span class="chip">{esc(weekend["etichetta"])}</span><span class="chip">Scorri →</span></div></div>')

ICONE = {  # pittogrammi a tratto, 24×24
 "musica": '<path d="M9 18V5l11-2v13"/><circle cx="6" cy="18" r="3"/><circle cx="17" cy="16" r="3"/>',
 "teatro": '<path d="M3 4h8v6a4 4 0 0 1-8 0z"/><path d="M13 9h8v6a4 4 0 0 1-8 0z"/><path d="M5 7h.01M9 7h.01M15 12h.01M19 12h.01"/><path d="M5.5 10.5q1.5 1 3 0M15.5 16.5q1.5-1 3 0"/>',
 "libro": '<path d="M2 5c3-1 6-1 10 1v14c-4-2-7-2-10-1z"/><path d="M22 5c-3-1-6-1-10 1v14c4-2 7-2 10-1z"/>',
 "foto": '<rect x="2" y="6" width="20" height="14" rx="2"/><circle cx="12" cy="13" r="4"/><path d="M8 6l2-3h4l2 3"/>',
 "arte": '<path d="M12 3a9 9 0 1 0 0 18c1.5 0 2-1 2-2s-1-2 0-3 3 0 4-1 3-2 3-5c0-4-4-7-9-7z"/><circle cx="7.5" cy="11" r="1.3"/><circle cx="11" cy="7" r="1.3"/><circle cx="16" cy="8.5" r="1.3"/>',
 "regalo": '<rect x="3" y="9" width="18" height="12" rx="1"/><path d="M2 9h20v-3H2zM12 6v15"/><path d="M12 6c-2-4-6-3-5 0M12 6c2-4 6-3 5 0"/>',
 "bambini": '<circle cx="12" cy="9" r="6"/><path d="M12 15v6M9 21h6"/><path d="M10 8h.01M14 8h.01M10 11q2 1.5 4 0"/>',
 "albero": '<path d="M12 2l5 7h-3l4 6h-3l4 5H5l4-5H6l4-6H7z"/><path d="M12 20v2"/>',
 "sport": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3v18"/><path d="M5.6 5.6q4 6.4 0 12.8M18.4 5.6q-4 6.4 0 12.8"/>',
}

def icona(nome, colore="currentColor"):
    return (f'<svg viewBox="0 0 24 24" fill="none" stroke="{colore}" stroke-width="1.6" stroke-linecap="round" '
            f'stroke-linejoin="round">{ICONE.get(nome, ICONE["albero"])}</svg>')

def evento(e, i=1, foto=None):
    prezzo = f'<div class="price">{esc(e["prezzo"])}</div>' if e.get("prezzo") else ""
    if foto:
        url = "file://" + foto["path"]
        fh = (f'<div class="foto{" rit" if foto["ritratto"] else ""}"><div class="bg" style="background-image:url(\'{url}\')"></div>'
              f'<img src="{url}"><div class="cr">{esc(foto["credito"])}</div></div>')
        return (f'<div class="ev cf">{prezzo}<div class="when"><div class="d">{esc(e["giorno"])}</div><div class="h">{esc(e["ora"])}</div></div>{fh}'
                f'<div class="cat">{esc(e["categoria"])}</div><h2>{esc(e["titolo"])}</h2><p>{esc(e["frase"])}</p>'
                f'<div class="where"><div class="pin"></div><div><b>{esc(e["luogo"])}</b><span>{esc(e["indirizzo"])}</span></div></div></div>')
    deco = (f'<div class="deco"><div class="num">{i}</div><div class="ico">{icona(e.get("icona", "albero"))}</div></div>')
    return (f'{deco}<div class="ev">{prezzo}<div class="when"><div class="d">{esc(e["giorno"])}</div><div class="h">{esc(e["ora"])}</div></div>'
            f'<div class="cat">{esc(e["categoria"])}</div><h2>{esc(e["titolo"])}</h2><p>{esc(e["frase"])}</p>'
            f'<div class="where"><div class="pin"></div><div><b>{esc(e["luogo"])}</b><span>{esc(e["indirizzo"])}</span></div></div></div>')

def finale(acc, domanda, fonti):
    return (f'<div class="ticket" style="top:150px;right:-60px;transform:rotate(-10deg)"></div>'
            f'<div class="fin"><h2>Ci vai?</h2><p>{esc(domanda)}</p><p style="font-weight:500;color:var(--muted)">Salva il post per non perderti niente.</p>'
            f'<div class="src">Fonti: {esc(fonti)}. Orari e programmi possono cambiare: controlla prima di andare.</div></div>')

def carosello(acc, weekend, eventi, domanda, fonti, cartella, foto=None):
    foto = foto or [None] * len(eventi)
    schede = [copertina(acc, weekend, len(eventi))] + [evento(e, i + 1, foto[i]) for i, e in enumerate(eventi)] + [finale(acc, domanda, fonti)]
    return motore.rendi(schede, CSS, cartella, "Il weekend", acc["nome"], PALETTE)

if __name__ == "__main__":
    acc = {"nome": "Garbatella", "prep_apertura": "a Garbatella"}
    wk = {"giorni": "5-6", "mese": "dicembre", "etichetta": "Sabato e domenica"}
    ev = [{"giorno": "Sab 5", "ora": "ore 17", "categoria": "Concerto", "titolo": "Canti di Natale al Palladium",
           "frase": "Un coro di quartiere e una piccola orchestra per aprire le feste: un'ora di musica nel teatro di piazza Bartolomeo Romano.",
           "luogo": "Teatro Palladium", "indirizzo": "Piazza Bartolomeo Romano 8", "prezzo": "Gratis"},
          {"giorno": "Dom 6", "ora": "10-19", "categoria": "Mercatino", "titolo": "Mercatino dell'artigianato",
           "frase": "Banchi di artigiani e piccoli produttori, per i primi regali fatti a mano.", "luogo": "Piazza Sauli", "indirizzo": "Garbatella", "prezzo": ""}]
    print(carosello(acc, wk, ev, "Con chi ci vai? Taggalo nei commenti.", "060608 Turismo Roma, RomaToday", "/tmp/prova-weekend"))
