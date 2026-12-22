/* ==========================================================================
   QN · rubrica "Perché…?" — kit grafico del format (Quartieri News)
   Marchio: PERCHÉ in grassetto (fisso) + seguito variabile (qui, adesso,
   si chiama così…) + punto di domanda rosso.
   --------------------------------------------------------------------------
   Questo file è l'identità del format: palette, caratteri, cornice
   (badge, titolo, barra di avanzamento), cartolina, timbri, etichette,
   chiusura. È uguale per ogni puntata: NON si modifica per una puntata.
   Le illustrazioni di ogni puntata stanno in assets/episodio/scene.js e
   usano gli strumenti qui sotto attraverso l'oggetto globale QN.

   Tempo: tutte le funzioni ricevono t = secondi dall'inizio del video
   (lo stesso orologio della voce), così ogni animazione si aggancia
   alle parole tramite QN.A (ancore calcolate da costruisci.py).
   ========================================================================== */
(function () {
  "use strict";
  var QN = (window.QN = window.QN || {});

  // ---------- misure del formato (verticale 9:16) ----------
  QN.W = 1080; QN.H = 1920;
  QN.CX = 50; QN.CY = 340; QN.CW = 980; QN.CH = 900; // la "cartolina"

  // ---------- palette ----------
  // q / qd / ql = colore del quartiere (pieno, scuro, chiaro): arrivano
  // dalle variabili del video. Il resto è fisso: è la carta del format.
  var C = (QN.C = {
    paper: "#F1EADB", card: "#FBF7EE", ink: "#1F1A26",
    q: "#705C88", qd: "#4B3D60", ql: "#D8CFE5",
    acc: "#E0533D",
    lawn: "#B9C99B", lawn2: "#A3B884", asph: "#3D3944", line: "#F7F3EA",
    ball: "#E8843A", tree: "#6E9654", tree2: "#4F7A3E",
    past: "#E9DFCB", past2: "#D9CBB0", water: "#8FB0C2"
  });

  // ---------- variabili del video (Studio → Variables) ----------
  var PREDEF = {
    seguito: "qui", quartiere: "CENTOCELLE", handle: "@centocelledavicino", numero: "1",
    colore: "#705C88", colore_scuro: "#4B3D60", colore_chiaro: "#D8CFE5",
    cta: "Quale vuoi scoprire? Scrivilo nei commenti"
  };
  QN.var = function () {
    if (QN._v) return QN._v;
    var v = {};
    try {
      if (window.__hyperframes && window.__hyperframes.getVariables) v = window.__hyperframes.getVariables() || {};
    } catch (e) { v = {}; }
    var out = {};
    for (var k in PREDEF) out[k] = v[k] !== undefined && v[k] !== "" ? String(v[k]) : PREDEF[k];
    if (v.seguito !== undefined) out.seguito = String(v.seguito).trim(); // vuoto = solo "PERCHÉ?"
    C.q = out.colore; C.qd = out.colore_scuro; C.ql = out.colore_chiaro;
    QN._v = out;
    return out;
  };

  // ---------- matematica del movimento ----------
  var clamp = (QN.clamp = function (x, a, b) { a = a === undefined ? 0 : a; b = b === undefined ? 1 : b; return Math.max(a, Math.min(b, x)); });
  var lerp = (QN.lerp = function (a, b, p) { return a + (b - a) * p; });
  var P = (QN.P = function (t, a, d) { return clamp((t - a) / d); });           // avanzamento 0→1
  var eo = (QN.eo = function (x) { return 1 - Math.pow(1 - x, 3); });          // frena
  QN.eio = function (x) { return x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; };
  var bk = (QN.bk = function (x) { var c1 = 1.9, c3 = c1 + 1; return 1 + c3 * Math.pow(x - 1, 3) + c1 * Math.pow(x - 1, 2); }); // rimbalzo

  // ---------- parole e ancore (da assets/episodio/dati.js) ----------
  QN.dati = function () { return window.QN_DATI || { parole: [], frasi: [], durata: 60, ancore: {} }; };
  QN.A = (window.QN_DATI && window.QN_DATI.ancore) || {};

  // ---------- testo SVG ----------
  // f: 'Osw' (Oswald, titoli) · 'Ser' (Instrument Serif corsivo, voce calda) · 'Int' (Inter Tight, dati)
  var T = (QN.T = function (x, y, s, o) {
    o = o || {};
    var f = o.f || "Osw", fs = o.size || 60, fill = o.fill || C.ink, an = o.anchor || "start";
    var wt = o.weight || (f === "Osw" ? 700 : f === "Int" ? 800 : 400);
    var st = f === "Ser" ? "italic" : "normal";
    var ls = o.ls !== undefined ? o.ls : f === "Osw" ? 1 : 0;
    var op = o.op !== undefined ? o.op : 1;
    var tr = o.tr ? ' transform="' + o.tr + '"' : "";
    var stroke = o.stroke ? ' stroke="' + o.stroke + '" stroke-width="' + (o.sw || 4) + '" paint-order="stroke" stroke-linejoin="round"' : "";
    return '<text x="' + x + '" y="' + y + '" font-family="' + f + '" font-size="' + fs + '" font-weight="' + wt + '" font-style="' + st +
      '" letter-spacing="' + ls + '" fill="' + fill + '" text-anchor="' + an + '" opacity="' + op + '"' + stroke + tr + ">" + s + "</text>";
  });
  var G = (QN.G = function (inner, tr, op) { return '<g transform="' + (tr || "") + '" opacity="' + (op === undefined ? 1 : op) + '">' + inner + "</g>"; });
  var popT = (QN.popT = function (t, a, d) { var p = P(t, a, d || 0.38); return { s: p <= 0 ? 0 : bk(p), o: clamp(p * 3) }; });
  QN.popG = function (t, a, cx, cy, inner, d, rot) {
    var k = popT(t, a, d || 0.38);
    if (k.o <= 0) return "";
    return '<g opacity="' + k.o + '" transform="translate(' + cx + "," + cy + ") rotate(" + (rot || 0) + ") scale(" + k.s + ')">' + inner + "</g>";
  };

  // ---------- marchio della rubrica: PERCHÉ (grassetto, fisso) + seguito (corsivo, variabile) + ? rosso ----------
  // o: anchor, maxW (riduce il corpo se non entra), seguito (per forzarne uno), fill (colore di PERCHÉ), colore (del seguito)
  QN.larghezzaMarchio = function (size, seg) { return size * (6 * 0.55 + (seg ? 0.3 + seg.length * 0.47 : 0) + 0.5); };
  QN.marchio = function (x, y, size, o) {
    o = o || {};
    var seg = o.seguito !== undefined ? o.seguito : QN.var().seguito;
    if (o.maxW) { var w = QN.larghezzaMarchio(size, seg); if (w > o.maxW) size = (size * o.maxW) / w; }
    var ls = o.ls !== undefined ? o.ls : size * 0.03;
    return '<text x="' + x + '" y="' + y + '" font-size="' + size + '" text-anchor="' + (o.anchor || "start") + '">' +
      '<tspan font-family="Osw" font-weight="700" letter-spacing="' + ls + '" fill="' + (o.fill || C.ink) + '">PERCHÉ</tspan>' +
      (seg ? '<tspan font-family="Ser" font-style="italic" font-weight="400" font-size="' + size * 1.18 + '" letter-spacing="0" fill="' + (o.colore || C.q) + '"> ' + seg + "</tspan>" : "") +
      '<tspan font-family="Osw" font-weight="700" letter-spacing="0"' + (seg ? ' dx="' + size * 0.06 + '"' : "") + ' fill="' + C.acc + '">?</tspan></text>';
  };
  QN.nomeRubrica = function () { var s = QN.var().seguito; return "Perché" + (s ? " " + s : "") + "?"; };

  // ---------- elementi del format ----------
  // Badge "<QUARTIERE> da vicino"
  QN.badge = function (r, label, sub) {
    sub = sub === undefined ? true : sub;
    var fs = Math.min(r * 0.36, (r * 1.5) / (label.length * 0.47));
    return '<circle r="' + r + '" fill="' + C.q + '"/><circle r="' + r * 0.9 + '" fill="none" stroke="#FBF7EE" stroke-opacity=".75" stroke-width="' + Math.max(1.5, r * 0.025) + '"/>' +
      T(0, sub ? r * 0.06 : r * 0.12, label, { size: fs, fill: "#FBF7EE", anchor: "middle", weight: 600, ls: 0.5 }) +
      (sub ? T(0, r * 0.42, "da vicino", { f: "Ser", size: fs * 0.95, fill: "#FBF7EE", anchor: "middle" }) : "");
  };

  // Timbro postale con data (la "data del fatto")
  var nTimbro = 0;
  QN.timbro = function (day, mon, year, col, r) {
    r = r || 170;
    var id = "qnpm" + nTimbro++ % 1000;
    var wav = "";
    for (var i = 0; i < 5; i++) {
      var d = "M " + r * 1.05 + " " + (-r * 0.55 + i * r * 0.27);
      for (var k = 0; k < 8; k++) d += " q " + r * 0.11 + " " + -r * 0.1 + " " + r * 0.22 + " 0";
      wav += '<path d="' + d + '" fill="none" stroke="' + col + '" stroke-width="' + r * 0.035 + '" stroke-linecap="round"/>';
    }
    var quart = QN.var().quartiere;
    return '<defs><path id="' + id + 't" d="M ' + -r * 0.72 + " 0 A " + r * 0.72 + " " + r * 0.72 + " 0 0 1 " + r * 0.72 + ' 0"/><path id="' + id + 'b" d="M ' + -r * 0.8 + " 0 A " + r * 0.8 + " " + r * 0.8 + " 0 0 0 " + r * 0.8 + ' 0"/></defs>' +
      '<circle r="' + r + '" fill="none" stroke="' + col + '" stroke-width="' + r * 0.045 + '"/><circle r="' + r * 0.86 + '" fill="none" stroke="' + col + '" stroke-width="' + r * 0.02 + '"/>' +
      '<text font-family="Osw" font-weight="600" font-size="' + r * 0.17 + '" fill="' + col + '" letter-spacing="' + r * 0.03 + '"><textPath href="#' + id + 't" startOffset="50%" text-anchor="middle">ROMA</textPath></text>' +
      '<text font-family="Osw" font-weight="600" font-size="' + Math.min(r * 0.15, (r * 2.2) / (quart.length * 0.62)) + '" fill="' + col + '" letter-spacing="' + r * 0.02 + '"><textPath href="#' + id + 'b" startOffset="50%" text-anchor="middle">' + quart + "</textPath></text>" +
      T(0, -r * 0.08, day + " " + mon, { size: r * 0.3, fill: col, anchor: "middle", weight: 700 }) +
      T(0, r * 0.32, year, { size: r * 0.36, fill: col, anchor: "middle", weight: 700, ls: 3 }) + wav;
  };

  // Timbro che "sbatte" al centro della cartolina e poi si ritira nell'angolo
  QN.timbroSbatte = function (t, t0, day, mon, year, col, tx, ty) {
    tx = tx === undefined ? 830 : tx; ty = ty === undefined ? 150 : ty;
    var p = P(t, t0, 0.32), s = p < 1 ? lerp(2.4, 1, eo(p)) : 1, o = clamp(p * 4);
    var shrink = QN.eio(P(t, t0 + 1.0, 0.6));
    var x = lerp(490, tx, shrink), y = lerp(450, ty, shrink), k = lerp(1, 0.5, shrink);
    return '<g opacity="' + o + '" transform="translate(' + x + "," + y + ") rotate(-9) scale(" + s * k + ')">' + QN.timbro(day, mon, year, col, 175) + "</g>";
  };

  // Etichetta (centrata in 0,0)
  QN.tag = function (text, col, bg, size, pad, rot, f) {
    size = size || 44; pad = pad === undefined ? 22 : pad; rot = rot === undefined ? -3 : rot; f = f || "Osw";
    var wd = text.length * size * (f === "Osw" ? 0.52 : 0.5) + pad * 2;
    return '<g transform="rotate(' + rot + ')"><rect x="' + -wd / 2 + '" y="' + -size * 0.95 + '" width="' + wd + '" height="' + size * 1.45 + '" rx="' + size * 0.3 + '" fill="' + bg + '" stroke="' + C.ink + '" stroke-width="4"/>' +
      T(0, size * 0.2, text, { f: f, size: size, fill: col, anchor: "middle", weight: f === "Osw" ? 700 : 800, ls: f === "Osw" ? 1.5 : 0 }) + "</g>";
  };

  // Retino tipografico (pattern #qn-ht definito una volta sola nella pagina)
  QN.retino = function (w, h, op) { return '<rect width="' + w + '" height="' + h + '" fill="url(#qn-ht)" opacity="' + op + '"/>'; };

  // Sfondo "d'epoca": carta antica + retino che vibra come una pellicola
  QN.sfondoEpoca = function (t, jit) {
    var j = jit === false ? 0 : Math.sin(t * 37) * 1.5;
    return '<rect width="' + QN.CW + '" height="' + QN.CH + '" fill="' + C.past + '"/><g transform="translate(' + j + "," + -j + ')">' + QN.retino(QN.CW, QN.CH, 0.1) + "</g>";
  };

  // Illustrazioni generiche riusabili
  QN.albero = function (x, y, r, k) {
    return '<g transform="translate(' + x + "," + y + ") scale(" + k + ')"><circle r="' + r + '" fill="' + C.tree + '"/><circle cx="' + r * 0.18 + '" cy="' + r * 0.18 + '" r="' + r * 0.62 + '" fill="' + C.tree2 + '" opacity=".55"/><circle cx="' + -r * 0.25 + '" cy="' + -r * 0.25 + '" r="' + r * 0.28 + '" fill="#8DB06E" opacity=".7"/></g>';
  };
  QN.auto = function (x, y, s, col, rot) {
    return '<g transform="translate(' + x + "," + y + ") rotate(" + (rot || 0) + ") scale(" + s + ')"><path d="M -60 0 L -60 -22 Q -56 -30 -40 -32 L -22 -52 L 26 -52 L 44 -32 Q 60 -30 62 -20 L 62 0 Z" fill="' + col + '"/><circle cx="-34" cy="2" r="14" fill="' + C.ink + '"/><circle cx="36" cy="2" r="14" fill="' + C.ink + '"/><rect x="-14" y="-46" width="30" height="14" fill="' + C.past + '" opacity=".6"/></g>';
  };

  // ---------- defs condivise (una per pagina) ----------
  QN.assicuraDefs = function () {
    if (document.getElementById("qn-defs")) return;
    QN.var();
    var box = document.createElement("div");
    box.setAttribute("aria-hidden", "true");
    box.style.cssText = "position:absolute;width:0;height:0;overflow:hidden;left:0;top:0";
    box.innerHTML = '<svg id="qn-defs" width="0" height="0" xmlns="http://www.w3.org/2000/svg"><defs>' +
      '<pattern id="qn-ht" width="14" height="14" patternUnits="userSpaceOnUse"><circle cx="7" cy="7" r="2.6" fill="' + C.qd + '"/></pattern>' +
      (QN.defsEpisodio || "") + "</defs></svg>";
    document.body.appendChild(box);
  };

  // ---------- cornice: badge, titolo del format, periodo, avanzamento, cartolina ----------
  QN.cornice = function (t) {
    var v = QN.var(), d = QN.dati();
    var per = QN.periodo ? QN.periodo(t) : null;
    var s = '<rect width="1080" height="1920" fill="' + C.paper + '"/>';
    s += '<g transform="translate(130,190)">' + QN.badge(72, v.quartiere) + "</g>";
    s += QN.marchio(1010, 180, 64, { anchor: "end", maxW: 640 });
    s += T(1010, 232, "Quartieri News", { f: "Ser", size: 40, anchor: "end", fill: C.q });
    if (per) s += '<g transform="translate(240,190)">' + T(0, 12, per.testo, { f: "Int", size: 30, weight: 800, fill: per.colore || C.tree2, ls: 3 }) + "</g>";
    var p = clamp(t / d.durata), x1 = 60, x2 = 1020, x = lerp(x1, x2, p);
    s += '<line x1="' + x1 + '" y1="300" x2="' + x2 + '" y2="300" stroke="' + C.ink + '" stroke-opacity=".25" stroke-width="4" stroke-dasharray="10 10"/>' +
      '<line x1="' + x1 + '" y1="300" x2="' + x + '" y2="300" stroke="' + C.q + '" stroke-width="6" stroke-linecap="round"/>' +
      '<circle cx="' + x + '" cy="300" r="10" fill="' + C.acc + '" stroke="' + C.ink + '" stroke-width="3"/>';
    s += '<g transform="translate(' + QN.CX + "," + QN.CY + ')"><rect x="10" y="14" width="' + QN.CW + '" height="' + QN.CH + '" rx="34" fill="' + C.ink + '"/><rect width="' + QN.CW + '" height="' + QN.CH + '" rx="34" fill="' + C.card + '"/></g>';
    return s;
  };

  // ---------- scena della cartolina: dissolvenza + leggero scivolamento ----------
  // nome = funzione in QN.scene, a/b = inizio/fine (s), prima = niente dissolvenza in entrata
  QN.pittoreScena = function (nome, a, b, prima) {
    return function (t) {
      QN.var(); QN.assicuraDefs();
      var fn = QN.scene && QN.scene[nome];
      if (!fn) return QN.T(40, 80, "scena mancante: " + nome, { f: "Int", size: 36, fill: C.acc });
      var fin = prima ? 1 : eo(P(t, a, 0.3)), fout = 1 - P(t, b, 0.3);
      var op = Math.min(fin, fout), dy = (1 - fin) * 40;
      return '<g opacity="' + op + '" transform="translate(0,' + dy + ')">' + fn(t) + "</g>";
    };
  };

  // ---------- chiusura (uguale in ogni puntata) ----------
  // inizio = QN.A.chiusura - 0.25 (parola "Ogni"); la CTA entra su QN.A.cta ("Quale")
  QN.chiusura = function (t) {
    var v = QN.var(), A = QN.A;
    var a0 = A.chiusura, cta = A.cta !== undefined ? A.cta : a0 + 1.6;
    var fade = P(t, a0 - 0.25, 0.35);
    var o = '<rect width="1080" height="1920" fill="' + C.paper + '"/>';
    var k = popT(t, a0 - 0.1, 0.5);
    o += '<g opacity="' + k.o + '" transform="translate(540,760) rotate(' + lerp(-25, -6, eo(P(t, a0 - 0.1, 0.6))) + ") scale(" + k.s + ')">' + QN.badge(270, v.quartiere) + "</g>";
    o += QN.popG(t, a0 + 0.2, 540, 1160, T(0, 0, "Ogni posto ha un perché.", { f: "Ser", size: 84, fill: C.ink, anchor: "middle" }), 0.4);
    var cw = Math.max(620, v.cta.length * 18.5 + 60); // 820 px per la CTA standard
    o += QN.popG(t, cta - 0.1, 540, 1290, '<rect x="' + -cw / 2 + '" y="-62" width="' + cw + '" height="100" rx="50" fill="' + C.ink + '"/>' + T(0, 8, v.cta, { f: "Int", size: 38, fill: C.card, anchor: "middle", weight: 700 }), 0.4);
    o += G(T(540, 1395, v.handle, { f: "Int", size: 40, anchor: "middle", fill: C.ink, weight: 700 }) +
      T(540, 1460, "QUARTIERI NEWS", { size: 40, anchor: "middle", ls: 8, fill: C.q }) +
      T(540, 1510, QN.nomeRubrica() + " · n." + v.numero, { f: "Ser", size: 40, anchor: "middle", fill: C.ink }), "", P(t, cta + 0.4, 0.5));
    return '<g opacity="' + fade + '">' + o + "</g>";
  };

  // ---------- invito a seguire (dal 1/1/2027, revisione delle rubriche del 22/12/2026) ----------
  // Una pillola scura esce dal badge in alto a sinistra e copre per ~4,6 s il nome della rubrica:
  // «Segui @account» + il beneficio. Non tocca la cartolina né le didascalie. Inizio = QN.A.segui.
  QN.SEGUI_DURATA = 4.6;
  QN.segui = function (t) {
    var v = QN.var(), t0 = QN.A.segui;
    if (t0 === undefined) return "";
    var d = QN.SEGUI_DURATA, u = t - t0;
    if (u < 0 || u > d) return "";
    var apri = eo(P(u, 0, 0.42)), chiudi = 1 - QN.eio(P(u, d - 0.42, 0.42));
    var k = Math.min(apri, chiudi);
    var x0 = 58, x1 = lerp(150, 1022, k), y0 = 108, h = 164;
    var o = '<rect x="210" y="92" width="850" height="200" fill="' + C.paper + '" opacity="' + clamp(k * 1.6) + '"/>'; // copre il nome della rubrica
    var op = clamp(k * 5);
    o += '<g opacity="' + op + '"><rect x="' + (x0 + 8) + '" y="' + (y0 + 10) + '" width="' + Math.max(0, x1 - x0) + '" height="' + h + '" rx="' + h / 2 + '" fill="' + C.ink + '" opacity=".25"/>';
    o += '<rect x="' + x0 + '" y="' + y0 + '" width="' + Math.max(0, x1 - x0) + '" height="' + h + '" rx="' + h / 2 + '" fill="' + C.ink + '"/></g>';
    var to = clamp((k - 0.55) / 0.35);
    var fs = Math.min(46, 700 / Math.max(10, ("Segui " + v.handle).length * 0.56));
    o += '<clipPath id="qn-segui-clip"><rect x="' + x0 + '" y="' + y0 + '" width="' + Math.max(0, x1 - x0 - 30) + '" height="' + h + '" rx="' + h / 2 + '"/></clipPath>';
    o += '<g clip-path="url(#qn-segui-clip)">' + G(T(232, 182, "Segui " + v.handle, { f: "Int", size: fs, weight: 800, fill: C.card }) +
      T(232, 236, "per scoprire i perché del tuo quartiere", { f: "Ser", size: 40, fill: C.ql }), "", to) + "</g>";
    var pulse = 1 + 0.06 * Math.sin(clamp(u / 0.5) * Math.PI);
    o += '<g transform="translate(130,190) scale(' + pulse + ')">' + QN.badge(72, v.quartiere) + "</g>";
    return o;
  };

  // le puntate registrano qui le loro scene: QN.scene.nome = function (t) {...}
  QN.scene = QN.scene || {};
})();
