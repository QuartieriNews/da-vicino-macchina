/* ==========================================================================
   "Perché qui?" n.1 · CENTOCELLE — illustrazioni della puntata (rubrica "Perché…?")
   --------------------------------------------------------------------------
   È l'unico codice che cambia da una puntata all'altra.
   Ogni scena è una funzione QN.scene.<nome>(t) che restituisce SVG
   in coordinate della cartolina (980 × 900 px, origine in alto a sinistra).
   t = secondi dall'inizio del video; le ancore A.<nome> sono i tempi delle
   parole della voce, definiti in puntata.json → "ancore".
   L'ordine e i tempi delle scene stanno in puntata.json → "scene".
   ========================================================================== */
(function () {
  "use strict";
  var C = QN.C, A = QN.A, CW = QN.CW, CH = QN.CH;
  var clamp = QN.clamp, lerp = QN.lerp, P = QN.P, eo = QN.eo, eio = QN.eio, bk = QN.bk;
  var T = QN.T, G = QN.G, popT = QN.popT, popG = QN.popG, tag = QN.tag;

  // etichetta del periodo accanto al badge (null = nessuna)
  QN.periodo = function (t) {
    if (t >= A.torniamo && t < A.poi) return { testo: "1909", colore: C.qd };
    if (t >= A.poi && t < A.fino) return null;
    return { testo: "OGGI", colore: C.tree2 };
  };

  // tracciati che servono solo a questa puntata
  QN.defsEpisodio = '<clipPath id="ep-meta-sinistra"><path d="M 0 0 L 620 0 L 360 900 L 0 900 Z"/></clipPath>';

  // ---------- disegni della puntata ----------
  function flyerSide(s, col) { // Wright Flyer di profilo, muso a destra
    s = s || 1; col = col || C.ink;
    var st = "";
    for (var i = 0; i < 6; i++) { var x = -110 + i * 44; st += '<line x1="' + x * s + '" y1="' + -34 * s + '" x2="' + x * s + '" y2="' + 10 * s + '" stroke="' + col + '" stroke-width="' + 3 * s + '"/>'; }
    return '<g>' +
      '<rect x="' + -130 * s + '" y="' + -40 * s + '" width="' + 260 * s + '" height="' + 8 * s + '" rx="' + 3 * s + '" fill="' + col + '"/>' +
      '<rect x="' + -130 * s + '" y="' + 8 * s + '" width="' + 260 * s + '" height="' + 8 * s + '" rx="' + 3 * s + '" fill="' + col + '"/>' + st +
      '<line x1="' + 130 * s + '" y1="' + -10 * s + '" x2="' + 230 * s + '" y2="' + -14 * s + '" stroke="' + col + '" stroke-width="' + 3 * s + '"/>' +
      '<line x1="' + 130 * s + '" y1="' + 12 * s + '" x2="' + 230 * s + '" y2="' + -2 * s + '" stroke="' + col + '" stroke-width="' + 3 * s + '"/>' +
      '<rect x="' + 200 * s + '" y="' + -24 * s + '" width="' + 60 * s + '" height="' + 6 * s + '" rx="' + 2 * s + '" fill="' + col + '"/>' +
      '<rect x="' + 200 * s + '" y="' + -6 * s + '" width="' + 60 * s + '" height="' + 6 * s + '" rx="' + 2 * s + '" fill="' + col + '"/>' +
      '<line x1="' + -130 * s + '" y1="' + -10 * s + '" x2="' + -210 * s + '" y2="' + -12 * s + '" stroke="' + col + '" stroke-width="' + 3 * s + '"/>' +
      '<line x1="' + -130 * s + '" y1="' + 12 * s + '" x2="' + -210 * s + '" y2="' + 2 * s + '" stroke="' + col + '" stroke-width="' + 3 * s + '"/>' +
      '<rect x="' + -222 * s + '" y="' + -36 * s + '" width="' + 8 * s + '" height="' + 44 * s + '" rx="' + 2 * s + '" fill="' + col + '"/>' +
      '<rect x="' + -206 * s + '" y="' + -36 * s + '" width="' + 8 * s + '" height="' + 44 * s + '" rx="' + 2 * s + '" fill="' + col + '"/>' +
      '<circle cx="' + 10 * s + '" cy="' + -2 * s + '" r="' + 9 * s + '" fill="' + col + '"/><rect x="0" y="' + 4 * s + '" width="' + 22 * s + '" height="' + 6 * s + '" fill="' + col + '"/>' +
      '<circle cx="' + -60 * s + '" cy="' + -12 * s + '" r="' + 14 * s + '" fill="none" stroke="' + col + '" stroke-width="' + 3 * s + '"/>' +
      '<circle cx="' + -60 * s + '" cy="' + -12 * s + '" r="' + 3 * s + '" fill="' + col + '"/></g>';
  }
  function flyerTop(s, col, op) { // ombra dall'alto
    return '<g opacity="' + op + '" fill="' + col + '">' +
      '<rect x="' + -40 * s + '" y="' + -260 * s + '" width="' + 80 * s + '" height="' + 520 * s + '" rx="' + 10 * s + '"/>' +
      '<rect x="' + 70 * s + '" y="' + -70 * s + '" width="' + 36 * s + '" height="' + 140 * s + '" rx="' + 6 * s + '"/>' +
      '<rect x="' + 40 * s + '" y="' + -14 * s + '" width="' + 40 * s + '" height="' + 8 * s + '"/><rect x="' + 40 * s + '" y="' + 6 * s + '" width="' + 40 * s + '" height="' + 8 * s + '"/>' +
      '<rect x="' + -150 * s + '" y="' + -26 * s + '" width="' + 10 * s + '" height="' + 52 * s + '"/><rect x="' + -140 * s + '" y="' + -14 * s + '" width="' + 100 * s + '" height="' + 6 * s + '"/><rect x="' + -140 * s + '" y="' + 8 * s + '" width="' + 100 * s + '" height="' + 6 * s + '"/></g>';
  }
  function horse(t, s, col, ph) {
    var sw = Math.sin(t * 9 + ph) * 22, sw2 = -sw;
    var leg = function (x, ang) { return '<g transform="translate(' + x * s + "," + 18 * s + ") rotate(" + ang + ')"><rect x="' + -6 * s + '" y="0" width="' + 12 * s + '" height="' + 62 * s + '" rx="' + 5 * s + '" fill="' + col + '"/><rect x="' + -8 * s + '" y="' + 56 * s + '" width="' + 16 * s + '" height="' + 9 * s + '" rx="' + 3 * s + '" fill="' + col + '"/></g>'; };
    return '<g>' + leg(-48, sw2 * 0.8) + leg(42, sw * 0.8) +
      '<path d="M ' + -80 * s + " " + -10 * s + " Q " + -102 * s + " " + 10 * s + " " + -96 * s + " " + 48 * s + " Q " + -84 * s + " " + 14 * s + " " + -72 * s + " " + 2 * s + ' Z" fill="' + col + '"/>' +
      '<ellipse cx="0" cy="0" rx="' + 76 * s + '" ry="' + 34 * s + '" fill="' + col + '"/>' +
      '<path d="M ' + 44 * s + " " + -18 * s + " L " + 78 * s + " " + -78 * s + " L " + 102 * s + " " + -70 * s + " L " + 74 * s + " " + 6 * s + ' Z" fill="' + col + '"/>' +
      '<path d="M ' + 74 * s + " " + -86 * s + " Q " + 92 * s + " " + -98 * s + " " + 128 * s + " " + -70 * s + " L " + 126 * s + " " + -56 * s + " Q " + 100 * s + " " + -56 * s + " " + 82 * s + " " + -60 * s + ' Z" fill="' + col + '"/>' +
      '<path d="M ' + 80 * s + " " + -90 * s + " L " + 86 * s + " " + -106 * s + " L " + 94 * s + " " + -90 * s + ' Z" fill="' + col + '"/>' +
      leg(-30, sw * 0.8) + leg(58, sw2 * 0.8) + "</g>";
  }
  function crown(s, col) { return '<path transform="scale(' + s + ')" d="M -40 20 L -46 -22 L -22 0 L 0 -34 L 22 0 L 46 -22 L 40 20 Z" fill="' + col + '"/><rect transform="scale(' + s + ')" x="-40" y="24" width="80" height="10" fill="' + col + '"/>'; }
  function cap(s, col) { return '<g transform="scale(' + s + ')"><path d="M -44 6 Q -40 -34 0 -36 Q 40 -34 44 6 Z" fill="' + col + '"/><path d="M -50 6 L 56 6 Q 70 10 62 20 L -50 18 Z" fill="' + col + '"/><rect x="-10" y="-20" width="20" height="12" rx="3" fill="' + C.card + '" opacity=".85"/></g>'; }
  function camera(s, col) { return '<g transform="scale(' + s + ')"><rect x="-90" y="-50" width="180" height="120" rx="12" fill="' + col + '"/><circle cx="-45" cy="-92" r="46" fill="none" stroke="' + col + '" stroke-width="14"/><circle cx="50" cy="-92" r="46" fill="none" stroke="' + col + '" stroke-width="14"/><rect x="90" y="-10" width="60" height="40" fill="' + col + '"/><circle cx="160" cy="10" r="26" fill="' + col + '"/><circle cx="-110" cy="20" r="14" fill="' + col + '"/><line x1="-110" y1="20" x2="-140" y2="50" stroke="' + col + '" stroke-width="10" stroke-linecap="round"/></g>'; }
  function crowd(t) {
    var o = "";
    for (var i = 0; i < 14; i++) { var x = 40 + i * 70, y = 860 + (i % 2) * 14, h = Math.sin(t * 3 + i) * 2; o += '<g transform="translate(' + x + "," + (y + h) + ')"><rect x="-22" y="-60" width="44" height="80" rx="18" fill="' + C.ink + '"/><circle cy="-78" r="20" fill="' + C.ink + '"/><rect x="-24" y="-104" width="48" height="10" fill="' + C.ink + '"/><rect x="-14" y="-124" width="28" height="22" rx="4" fill="' + C.ink + '"/></g>'; }
    return o;
  }
  function court(kind) {
    if (kind === "basket") return '<rect x="-120" y="-80" width="240" height="160" fill="' + C.ball + '"/><rect x="-120" y="-80" width="240" height="160" fill="none" stroke="' + C.line + '" stroke-width="5"/><line x1="0" y1="-80" x2="0" y2="80" stroke="' + C.line + '" stroke-width="5"/><circle r="30" fill="none" stroke="' + C.line + '" stroke-width="5"/><rect x="-120" y="-30" width="50" height="60" fill="none" stroke="' + C.line + '" stroke-width="5"/><rect x="70" y="-30" width="50" height="60" fill="none" stroke="' + C.line + '" stroke-width="5"/>';
    if (kind === "volley") return '<rect x="-120" y="-80" width="240" height="160" fill="' + C.q + '"/><rect x="-120" y="-80" width="240" height="160" fill="none" stroke="' + C.line + '" stroke-width="5"/><line x1="0" y1="-94" x2="0" y2="94" stroke="' + C.ink + '" stroke-width="9"/><line x1="-40" y1="-80" x2="-40" y2="80" stroke="' + C.line + '" stroke-width="4"/><line x1="40" y1="-80" x2="40" y2="80" stroke="' + C.line + '" stroke-width="4"/>';
    if (kind === "ping") return [-70, 70].map(function (x) { return '<g transform="translate(' + x + ',0)"><rect x="-46" y="-70" width="92" height="140" rx="6" fill="#3F7F8C" stroke="' + C.line + '" stroke-width="5"/><line x1="-54" y1="0" x2="54" y2="0" stroke="' + C.ink + '" stroke-width="6"/></g>'; }).join("");
    if (kind === "fit") return '<rect x="-120" y="-80" width="240" height="160" rx="10" fill="' + C.acc + '"/><g stroke="' + C.line + '" stroke-width="12" stroke-linecap="round"><line x1="-50" y1="0" x2="50" y2="0"/><line x1="-58" y1="-30" x2="-58" y2="30"/><line x1="58" y1="-30" x2="58" y2="30"/><line x1="-80" y1="-18" x2="-80" y2="18"/><line x1="80" y1="-18" x2="80" y2="18"/></g>';
    return "";
  }
  function rep(n, f) { var o = ""; for (var i = 0; i < n; i++) o += f(i); return o; }

  // ---------- 1 · GANCIO: la domanda sopra la pista ----------
  QN.scene.gancio = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.lawn + '"/>';
    for (var i = -2; i < 14; i++) o += '<rect x="' + i * 90 + '" y="-100" width="45" height="1200" fill="' + C.lawn2 + '" opacity=".35" transform="rotate(-18 490 450)"/>';
    o += '<g transform="translate(490 500) rotate(-18)">' +
      '<rect x="-170" y="-1100" width="340" height="2200" fill="' + C.asph + '"/>' +
      rep(22, function (i) { return '<rect x="-6" y="' + (-1100 + i * 100) + '" width="12" height="54" fill="' + C.line + '" opacity=".85"/>'; }) +
      '<rect x="-158" y="-1100" width="6" height="2200" fill="' + C.line + '" opacity=".7"/><rect x="152" y="-1100" width="6" height="2200" fill="' + C.line + '" opacity=".7"/>' +
      '<g transform="translate(0,140)">' +
      '<rect x="-150" y="-250" width="300" height="500" fill="' + C.q + '"/>' +
      '<rect x="-150" y="-250" width="300" height="500" fill="none" stroke="' + C.line + '" stroke-width="6"/>' +
      '<line x1="-150" y1="0" x2="150" y2="0" stroke="' + C.line + '" stroke-width="6"/><circle r="50" fill="none" stroke="' + C.line + '" stroke-width="6"/>' +
      '<rect x="-50" y="-250" width="100" height="140" fill="' + C.qd + '" stroke="' + C.line + '" stroke-width="6"/><circle cy="-110" r="50" fill="none" stroke="' + C.line + '" stroke-width="6"/>' +
      '<path d="M -130 -250 L -130 -190 A 132 132 0 0 0 130 -190 L 130 -250" fill="none" stroke="' + C.line + '" stroke-width="6"/>' +
      '<rect x="-50" y="110" width="100" height="140" fill="' + C.qd + '" stroke="' + C.line + '" stroke-width="6"/><circle cy="110" r="50" fill="none" stroke="' + C.line + '" stroke-width="6"/>' +
      '<path d="M -130 250 L -130 190 A 132 132 0 0 1 130 190 L 130 250" fill="none" stroke="' + C.line + '" stroke-width="6"/>' +
      '<circle cy="-222" r="14" fill="none" stroke="' + C.acc + '" stroke-width="6"/><rect x="-30" y="-244" width="60" height="7" fill="' + C.ink + '"/>' +
      "</g></g>";
    // pallone che rimbalza
    var bt = t * 2.2, bx = 490 + Math.sin(t * 1.3) * 60, by = 640 - Math.abs(Math.sin(bt * Math.PI)) * 70, bs = 1 + 0.15 * Math.abs(Math.sin(bt * Math.PI));
    o += '<ellipse cx="' + bx + '" cy="652" rx="26" ry="8" fill="' + C.ink + '" opacity=".25"/><g transform="translate(' + bx + "," + by + ") scale(" + bs + ')"><circle r="24" fill="' + C.ball + '" stroke="' + C.ink + '" stroke-width="4"/><path d="M -24 0 L 24 0 M 0 -24 L 0 24" stroke="' + C.ink + '" stroke-width="3"/></g>';
    // ombra dell'aereo che passa
    var sp = eio(P(t, 0.2, 3.2));
    o += '<g transform="translate(' + lerp(1150, -250, sp) + "," + lerp(-120, 980, sp) + ') rotate(-18)">' + flyerTop(0.9, C.ink, 0.22) + "</g>";
    // biglietto con la domanda, cresce riga per riga
    var l1 = popT(t, -1, 0.35), l2 = popT(t, A.gioca - 0.05, 0.35), l3 = popT(t, A.su - 0.05, 0.4);
    var th = lerp(lerp(140, 232, eo(P(t, A.gioca - 0.1, 0.3))), 330, eo(P(t, A.su - 0.1, 0.3)));
    o += '<g transform="translate(40,40) rotate(-2)">' +
      '<rect width="900" height="' + th + '" rx="26" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5" opacity="' + l1.o + '"/>' +
      G(T(36, 100, "PERCHÉ A CENTOCELLE", { size: 84 }), "translate(0,0)", l1.o) +
      G(T(36, 190, "SI GIOCA A BASKET", { size: 84 }), "", l2.o) +
      G(T(36, 292, "su una pista d'aereo<tspan fill=\"" + C.acc + '">?</tspan>', { f: "Ser", size: 104, fill: C.q }), "", l3.o) +
      "</g>";
    return o;
  };

  // ---------- 2 · LUOGO: mappa di Roma → zoom sulla pista del parco ----------
  function mappaRoma(t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.card + '"/>';
    for (var i = 1; i < 10; i++) o += '<line x1="' + i * 100 + '" y1="0" x2="' + i * 100 + '" y2="' + CH + '" stroke="' + C.ink + '" stroke-opacity=".05" stroke-width="2"/>';
    for (i = 1; i < 9; i++) o += '<line x1="0" y1="' + i * 100 + '" x2="' + CW + '" y2="' + i * 100 + '" stroke="' + C.ink + '" stroke-opacity=".05" stroke-width="2"/>';
    var cx = 490, cy = 470, R = 330, dr = eo(P(t, A.siamo, 1.1));
    o += '<circle cx="' + cx + '" cy="' + cy + '" r="' + R + '" fill="' + C.ql + '" fill-opacity=".35" stroke="' + C.ink + '" stroke-width="6" stroke-dasharray="' + 2 * Math.PI * R * dr + ' 4000" transform="rotate(-90 ' + cx + " " + cy + ')"/>';
    o += '<path d="M 300 -20 C 380 150 300 260 420 360 C 520 440 380 560 330 640 C 280 720 170 800 120 920" fill="none" stroke="' + C.water + '" stroke-width="18" stroke-linecap="round" opacity="' + P(t, A.siamo + 0.2, 0.5) + '"/>';
    o += T(cx - 40, cy - 12, "ROMA", { size: 44, fill: C.ink, anchor: "middle", op: P(t, A.siamo + 0.3, 0.4), ls: 6 });
    o += T(cx + R - 10, cy - R + 40, "GRA", { f: "Int", size: 30, fill: C.ink, op: 0.55 * P(t, A.siamo + 0.6, 0.4) });
    var px = cx + R * 0.62 * Math.cos(0.3), py = cy + R * 0.62 * Math.sin(0.3);
    var cp = eo(P(t, A.casilina - 0.1, 0.8));
    o += '<line x1="' + (cx + 10) + '" y1="' + (cy + 18) + '" x2="' + lerp(cx + 10, cx + 10 + 560 * Math.cos(0.36), cp) + '" y2="' + lerp(cy + 18, cy + 18 + 560 * Math.sin(0.36), cp) + '" stroke="' + C.acc + '" stroke-width="10" stroke-dasharray="26 14" stroke-linecap="round"/>';
    o += G(T(0, 0, "via Casilina", { f: "Ser", size: 46, fill: C.acc }), "translate(" + (cx + 300) + "," + (cy + 175) + ") rotate(20)", P(t, A.casilina, 0.4));
    var pd = P(t, A.cc1 - 0.1, 0.45), pdy = lerp(-160, 0, bk(pd));
    if (pd > 0) o += '<g transform="translate(' + px + "," + (py + pdy) + ')" opacity="' + clamp(pd * 3) + '"><ellipse cx="0" cy="6" rx="22" ry="7" fill="' + C.ink + '" opacity=".25"/><path d="M 0 0 C -10 -26 -42 -46 -42 -78 A 42 42 0 1 1 42 -78 C 42 -46 10 -26 0 0 Z" fill="' + C.q + '" stroke="' + C.ink + '" stroke-width="5"/><circle cy="-80" r="15" fill="' + C.card + '"/></g>';
    o += popG(t, A.cc1 + 0.15, px + 10, py - 150, tag(QN.var().quartiere, C.card, C.q, 42, 22, -3), 0.35);
    return { o: o, px: px, py: py };
  }
  function zoomParco(t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.lawn + '"/>';
    for (var i = 0; i < 40; i++) { var x = (i * 137) % CW, y = (i * 251) % CH; o += QN.albero(x, y, 22 + (i % 3) * 6, 1); }
    o += '<rect x="-50" y="760" width="1100" height="90" fill="#CFC6B6"/><rect x="-50" y="800" width="1100" height="8" fill="' + C.line + '" stroke-dasharray="40 30"/>';
    o += T(70, 838, "VIA CASILINA", { size: 40, fill: C.ink, ls: 6, op: 0.8 });
    o += '<g transform="translate(500 400) rotate(-10)"><rect x="-420" y="-70" width="840" height="140" fill="' + C.asph + '"/>' +
      rep(12, function (i) { return '<rect x="' + (-410 + i * 72) + '" y="-5" width="40" height="10" fill="' + C.line + '"/>'; }) +
      '<rect x="-420" y="-70" width="840" height="140" fill="none" stroke="' + C.acc + '" stroke-width="8" stroke-dasharray="' + 1960 * eo(P(t, A.questa + 0.2, 0.9)) + ' 3000"/>' +
      G('<line x1="-420" y1="-120" x2="420" y2="-120" stroke="' + C.ink + '" stroke-width="5"/><path d="M -420 -132 L -420 -108 M 420 -132 L 420 -108" stroke="' + C.ink + '" stroke-width="5"/>' +
        '<rect x="-150" y="-178" width="300" height="80" rx="16" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5"/>' + T(0, -120, "350+ METRI", { size: 56, anchor: "middle" }), "", P(t, A.metri - 0.35, 0.35)) +
      G('<line x1="460" y1="-70" x2="460" y2="70" stroke="' + C.ink + '" stroke-width="5"/>' + T(480, 16, "23 m", { f: "Int", size: 36, weight: 800 }), "", P(t, A.metri + 0.1, 0.35)) +
      "</g>";
    o += popG(t, A.no - 0.05, 490, 640, "<g>" + tag("NON È UNA STRADA", C.acc, C.card, 58, 26, -5) + "</g>", 0.4);
    return o;
  }
  QN.scene.luogo = function (t) {
    var zp = eio(P(t, A.questa - 0.15, 0.9));
    var m = mappaRoma(t), o = "";
    if (zp < 1) { var k = lerp(1, 5, zp); o += '<g transform="translate(' + m.px + "," + m.py + ") scale(" + k + ") translate(" + -m.px + "," + -m.py + ')" opacity="' + (1 - clamp((zp - 0.55) / 0.45)) + '">' + m.o + "</g>"; }
    if (zp > 0.5) o += '<g opacity="' + clamp((zp - 0.5) / 0.4) + '">' + zoomParco(t) + "</g>";
    return o;
  };

  // ---------- 3 · 1909: il prato fuori città ----------
  function campo(t, hy) {
    hy = hy || 520;
    var o = '<rect width="' + CW + '" height="' + hy + '" fill="' + C.past + '"/>';
    for (var i = 0; i < 3; i++) { var x = ((150 + i * 330 + t * 12) % 1150) - 80, y = 110 + i * 60; o += '<g transform="translate(' + x + "," + y + ')" fill="none" stroke="' + C.qd + '" stroke-width="4" opacity=".55"><path d="M -70 0 Q -66 -34 -30 -30 Q -16 -62 22 -48 Q 50 -66 66 -34 Q 96 -30 90 0 Z"/></g>'; }
    var aq = "";
    for (i = 0; i < 16; i++) aq += '<path d="M ' + i * 38 + " 0 L " + i * 38 + " -48 A 15 15 0 0 1 " + (i * 38 + 30) + " -48 L " + (i * 38 + 30) + ' 0" fill="none" stroke="' + C.qd + '" stroke-width="7"/>';
    o += '<g transform="translate(480,' + hy + ')" opacity=".6"><rect x="-4" y="-78" width="616" height="14" fill="' + C.qd + '"/>' + aq + "</g>";
    o += '<rect y="' + hy + '" width="' + CW + '" height="' + (CH - hy) + '" fill="' + C.past2 + '"/>';
    for (i = 0; i < 26; i++) { var yy = hy + 14 + i * 16 + i * i * 0.6; o += '<line x1="0" y1="' + yy + '" x2="' + CW + '" y2="' + yy + '" stroke="' + C.qd + '" stroke-opacity="' + (0.12 + i * 0.008) + '" stroke-width="' + (2 + i * 0.15) + '"/>'; }
    for (i = 0; i < 30; i++) { var gx = (i * 97 + 13) % CW, gy = hy + 30 + ((i * 61) % (CH - hy - 40)); o += '<path d="M ' + gx + " " + gy + " l -6 -16 M " + gx + " " + gy + " l 0 -20 M " + gx + " " + gy + ' l 6 -16" stroke="' + C.qd + '" stroke-width="3" opacity=".35"/>'; }
    o += QN.retino(CW, CH, 0.08);
    return o;
  }
  QN.scene.prato1909 = function (t) {
    var o = campo(t);
    o += '<g opacity="' + clamp(1 - P(t, A.torniamo, 0.35)) + '"><rect width="' + CW + '" height="' + CH + '" fill="' + C.q + '"/></g>';
    o += QN.timbroSbatte(t, A.torniamo + 0.05, "15", "APR", "1909", C.qd);
    o += popG(t, A.prato - 0.1, 330, 640, T(0, 0, "un grande prato,", { f: "Ser", size: 84, fill: C.qd, anchor: "middle" }) + T(0, 86, "fuori città", { f: "Ser", size: 84, fill: C.qd, anchor: "middle" }), 0.45, -3);
    return o;
  };

  // ---------- 4 · CAVALLI: l'aereo trainato per Roma + scheda Wright ----------
  QN.scene.cavalli = function (t) {
    var o = QN.sfondoEpoca(t);
    var bx = -((t - A.per) * 90) % 240;
    var b = "";
    for (var i = -1; i < 8; i++) {
      var x = i * 240 + bx, h = 330 + ((i + 20) % 3) * 60;
      var win = "";
      for (var r = 0; r < Math.floor(h / 90); r++) for (var c = 0; c < 3; c++) win += '<rect x="' + (26 + c * 64) + '" y="' + (30 + r * 90) + '" width="38" height="56" rx="' + (r === 0 ? 19 : 3) + '" fill="' + C.qd + '" opacity=".45"/>';
      b += '<g transform="translate(' + x + "," + (640 - h) + ')"><rect width="220" height="' + h + '" fill="' + C.past2 + '" stroke="' + C.qd + '" stroke-width="5"/>' + win + '<rect x="0" y="-16" width="220" height="16" fill="' + C.qd + '" opacity=".6"/></g>';
    }
    o += b;
    o += '<rect y="640" width="' + CW + '" height="' + (CH - 640) + '" fill="' + C.past2 + '"/>';
    for (i = 0; i < 14; i++) o += '<rect x="' + (((i * 80 + bx * 1.4) % 1120) - 60) + '" y="' + (700 + (i % 3) * 40) + '" width="60" height="22" rx="6" fill="' + C.qd + '" opacity=".18"/>';
    var cx = lerp(-420, 460, eo(P(t, A.per, 2.6)));
    o += '<g transform="translate(' + cx + ',610)">' +
      '<g transform="translate(-260,-120)">' + flyerSide(1.0, C.ink) + "</g>" +
      '<rect x="-420" y="-60" width="330" height="22" rx="6" fill="' + C.qd + '"/><circle cx="-380" cy="-26" r="26" fill="none" stroke="' + C.ink + '" stroke-width="8"/><circle cx="-130" cy="-26" r="26" fill="none" stroke="' + C.ink + '" stroke-width="8"/>' +
      '<line x1="-90" y1="-50" x2="10" y2="-60" stroke="' + C.ink + '" stroke-width="6"/>' +
      '<g transform="translate(80,-70)">' + horse(t, 0.9, C.ink, 0) + "</g>" +
      '<g transform="translate(230,-74)">' + horse(t, 0.9, C.ink, 1.6) + "</g></g>";
    o += QN.retino(CW, CH, 0.06);
    o += popG(t, A.trainato - 0.05, 490, 150, tag("TRAINATO DAI CAVALLI", C.card, C.qd, 54, 26, -3), 0.4);
    var bp = P(t, A.flyer - 0.15, 0.45);
    if (bp > 0) {
      var y = lerp(CH, 0, eo(bp)), grid = "";
      for (i = 0; i < 20; i++) grid += '<line x1="' + i * 50 + '" y1="0" x2="' + i * 50 + '" y2="' + CH + '" stroke="' + C.card + '" stroke-opacity=".12" stroke-width="2"/>';
      for (i = 0; i < 19; i++) grid += '<line x1="0" y1="' + i * 50 + '" x2="' + CW + '" y2="' + i * 50 + '" stroke="' + C.card + '" stroke-opacity=".12" stroke-width="2"/>';
      o += '<g transform="translate(0,' + y + ')"><rect width="' + CW + '" height="' + CH + '" fill="' + C.qd + '"/>' + grid +
        '<g transform="translate(490,330)">' + flyerSide(1.55, C.card) + "</g>" +
        '<line x1="110" y1="470" x2="870" y2="470" stroke="' + C.card + '" stroke-width="3" stroke-dasharray="10 8"/>' +
        T(490, 590, "WILBUR WRIGHT", { size: 104, fill: C.card, anchor: "middle", ls: 4 }) +
        G(T(490, 690, "uno dei fratelli pionieri del volo", { f: "Ser", size: 62, fill: C.ql, anchor: "middle" }), "", P(t, A.pionieri - 0.4, 0.4)) +
        T(60, 860, "FLYER · 1909", { f: "Int", size: 30, fill: C.card, op: 0.6, ls: 4 }) + "</g>";
    }
    return o;
  };

  // ---------- 5 · VOLO: il re, gli ufficiali, il primo aeroporto d'Italia ----------
  QN.scene.volo = function (t) {
    var o = campo(t, 560);
    var fp = P(t, A.s5, 3.2), fx = lerp(-300, 1250, eio(fp)), fy = lerp(640, 470, eo(fp)) + Math.sin(t * 2.5) * 8;
    o += '<path d="M -300 640 Q 400 600 1250 470" fill="none" stroke="' + C.qd + '" stroke-width="4" stroke-dasharray="14 12" opacity=".5"/>';
    o += '<g transform="translate(' + fx + "," + fy + ') rotate(-8)">' + flyerSide(0.9, C.ink) + "</g>";
    o += crowd(t);
    o += popG(t, A.re - 0.1, 450, 690, crown(1.1, C.acc) + T(0, -48, "il re", { f: "Ser", size: 56, fill: C.acc, anchor: "middle" }), 0.35);
    if (P(t, A.insegna, 0.4) > 0) {
      o += popG(t, A.insegna, 360, 170, '<circle r="86" fill="' + C.ql + '" stroke="' + C.ink + '" stroke-width="6"/>' + cap(1.15, C.qd), 0.4);
      o += popG(t, A.insegna + 0.15, 620, 170, '<circle r="86" fill="' + C.ql + '" stroke="' + C.ink + '" stroke-width="6"/>' + cap(1.15, C.qd), 0.4);
      o += popG(t, A.insegna + 0.35, 490, 380, '<rect x="-330" y="-74" width="660" height="150" rx="22" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5"/>' + T(0, -8, "2 ufficiali italiani", { f: "Ser", size: 64, fill: C.qd, anchor: "middle" }) + T(0, 54, "IMPARANO A VOLARE", { size: 44, fill: C.ink, anchor: "middle", ls: 3 }), 0.4, -2);
    }
    var hp = P(t, A.quel - 0.05, 0.3);
    if (hp > 0) {
      o += '<rect width="' + CW + '" height="' + CH + '" fill="' + C.q + '" opacity="' + clamp(hp * 2) + '"/>';
      o += popG(t, A.quel + 0.05, 490, 250, T(0, 0, "il primo", { f: "Ser", size: 120, fill: C.ql, anchor: "middle" }), 0.35);
      o += popG(t, A.quel + 0.3, 490, 470, T(0, 0, "AEROPORTO", { size: 168, fill: C.card, anchor: "middle", ls: 2 }), 0.35);
      o += popG(t, A.quel + 0.55, 490, 620, T(0, 0, "D'ITALIA", { size: 120, fill: C.card, anchor: "middle", ls: 8 }), 0.35);
      o += popG(t, A.scuola - 0.25, 490, 780, tag("+ LA PRIMA SCUOLA DI VOLO", C.card, C.acc, 46, 24, -3), 0.4);
    }
    return o;
  };

  // ---------- 6 · DETTAGLIO: le prime riprese da un aereo ----------
  QN.scene.dettaglio = function (t) {
    var o = QN.sfondoEpoca(t);
    var off = ((t - A.s6) * 120) % 300, fr = "";
    for (var i = -1; i < 5; i++) {
      var y = i * 300 + off - 60, kind = ((i % 3) + 3) % 3, ill = "";
      if (kind === 0) ill = '<rect x="20" y="20" width="250" height="210" fill="' + C.past2 + '"/>' + rep(7, function (k) { return '<rect x="' + (40 + k * 32) + '" y="110" width="20" height="40" rx="10" fill="none" stroke="' + C.qd + '" stroke-width="5"/>'; }) + '<rect x="30" y="100" width="230" height="8" fill="' + C.qd + '"/>';
      if (kind === 1) ill = '<rect x="20" y="20" width="250" height="210" fill="' + C.past2 + '"/>' + rep(4, function (k) { return '<line x1="20" y1="' + (50 + k * 50) + '" x2="270" y2="' + (70 + k * 44) + '" stroke="' + C.qd + '" stroke-width="4" opacity=".5"/>'; }) + '<circle cx="150" cy="130" r="12" fill="' + C.ink + '"/><circle cx="196" cy="150" r="9" fill="' + C.ink + '"/>';
      if (kind === 2) ill = '<rect x="20" y="20" width="250" height="210" fill="' + C.past2 + '"/>' + rep(6, function (k) { return '<circle cx="' + (50 + k * 40) + '" cy="' + (80 + (k % 2) * 60) + '" r="20" fill="' + C.qd + '" opacity=".5"/>'; });
      fr += '<g transform="translate(0,' + y + ')"><rect width="290" height="250" fill="' + C.ink + '"/>' + ill + rep(5, function (k) { return '<rect x="4" y="' + (10 + k * 48) + '" width="10" height="22" rx="3" fill="' + C.past + '"/><rect x="276" y="' + (10 + k * 48) + '" width="10" height="22" rx="3" fill="' + C.past + '"/>'; }) + "</g>";
    }
    o += '<g transform="translate(650,0)"><rect x="-10" y="-20" width="310" height="' + (CH + 40) + '" fill="' + C.ink + '"/>' + fr + "</g>";
    o += popG(t, A.s6 + 0.05, 190, 90, tag("IL DETTAGLIO", C.card, C.acc, 50, 24, -4), 0.35);
    o += popG(t, A.s6 + 0.6, 300, 380, camera(1.25, C.qd), 0.45);
    var p = P(t, A.ap24 - 0.15, 0.3), s = p < 1 ? lerp(2.2, 1, eo(p)) : 1;
    if (p > 0) o += '<g opacity="' + clamp(p * 4) + '" transform="translate(470,190) rotate(8) scale(' + s * 0.55 + ')">' + QN.timbro("24", "APR", "1909", C.acc, 175) + "</g>";
    o += popG(t, A.sono - 0.1, 320, 680, '<rect x="-300" y="-90" width="600" height="220" rx="24" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5"/>' + T(0, -4, "LE PRIME RIPRESE", { size: 70, anchor: "middle", ls: 2 }) + T(0, 86, "da un aereo in volo", { f: "Ser", size: 70, fill: C.q, anchor: "middle" }), 0.4, -2);
    return o;
  };

  // ---------- 7 · DECENNI: la città cresce, arrivano gli sfasciacarrozze ----------
  QN.scene.decenni = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.past + '"/>';
    o += '<rect x="300" y="250" width="380" height="420" rx="20" fill="' + C.past2 + '" stroke="' + C.qd + '" stroke-width="5"/>';
    o += '<g transform="translate(490 460) rotate(-12)"><rect x="-40" y="-190" width="80" height="380" fill="' + C.qd + '" opacity=".55"/></g>';
    var k = 0;
    for (var r = 0; r < 5; r++) for (var i = 0; i < 24; i++) {
      var ang = (i / 24) * Math.PI * 2, rad = 270 + r * 70, x = 490 + Math.cos(ang) * rad * 1.15, y = 460 + Math.sin(ang) * rad * 0.95;
      if (x > 260 && x < 720 && y > 210 && y < 710) continue;
      var st = A.poi + 0.1 + (k % 60) * 0.035; k++;
      var q = P(t, st, 0.25);
      if (q <= 0) continue;
      o += '<rect x="' + (x - 24) + '" y="' + (y - 24) + '" width="48" height="48" rx="4" fill="' + C.qd + '" opacity="' + (0.25 + r * 0.08) + '" transform="rotate(' + ang * 20 + " " + x + " " + y + ") translate(" + x + "," + y + ") scale(" + eo(q) + ") translate(" + -x + "," + -y + ')"/>';
    }
    var yp = P(t, A.poi, 1.8), yr = Math.round(lerp(1909, 1990, eio(yp)));
    o += '<g transform="translate(490,130)">' + T(0, 0, yp >= 1 ? "ANNI DOPO" : String(yr), { size: 110, anchor: "middle", fill: C.ink, ls: 6 }) + "</g>";
    var sp = P(t, A.decenni - 0.3, 0.5);
    if (sp > 0) {
      o += '<rect x="300" y="250" width="380" height="420" rx="20" fill="#8C8790" opacity="' + 0.85 * clamp(sp * 2) + '"/>';
      var cars = [[360, 330, 0, 8], [470, 320, 1.1, -6], [590, 345, 0.9, 10], [380, 450, 0.8, -12], [520, 460, 1.2, 4], [620, 470, 0.8, -8], [400, 580, 1, 6], [540, 600, 0.9, -10], [640, 610, 1.1, 12]];
      cars.forEach(function (c, ci) {
        var cq = P(t, A.decenni - 0.2 + ci * 0.08, 0.3);
        if (cq > 0) o += '<g opacity="' + clamp(cq * 3) + '">' + QN.auto(c[0], c[1] + lerp(-60, 0, eo(cq)), c[2] * 0.85, ci % 2 ? "#6C6670" : "#57525C", c[3]) + "</g>";
      });
      o += popG(t, A.decenni + 0.1, 490, 790, T(0, 0, "per decenni", { f: "Ser", size: 72, fill: C.qd, anchor: "middle" }), 0.35);
      o += popG(t, A.sfascia - 0.1, 490, 870, tag("SFASCIACARROZZE", C.card, C.ink, 50, 24, -2), 0.35);
    }
    o += QN.retino(CW, CH, 0.08);
    return o;
  };

  // ---------- 8 · OGGI: la pista riapre con campi e 600 alberi ----------
  QN.scene.oggi = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.lawn + '"/>';
    for (var i = -2; i < 14; i++) o += '<rect x="' + i * 90 + '" y="-100" width="45" height="1200" fill="' + C.lawn2 + '" opacity=".35" transform="rotate(8 490 450)"/>';
    var tp = A.accanto;
    for (i = 0; i < 46; i++) {
      var side = i % 2 ? 1 : -1, x = 490 + side * (300 + ((i * 53) % 160)), y = 40 + ((i * 97) % 820), q = P(t, tp + 0.05 + i * 0.028, 0.3);
      if (q > 0) o += QN.albero(x, y, 18 + (i % 4) * 5, bk(q));
    }
    var rz = lerp(1.1, 1, eo(P(t, A.fino, 3.5)));
    o += '<g transform="translate(490 450) rotate(8) scale(' + rz + ')"><rect x="-150" y="-700" width="300" height="1400" fill="' + C.asph + '"/>' +
      '<rect x="-142" y="-700" width="5" height="1400" fill="' + C.line + '" opacity=".7"/><rect x="137" y="-700" width="5" height="1400" fill="' + C.line + '" opacity=".7"/>';
    var items = [["basket", A.basket, -300, "BASKET"], ["volley", A.pallavolo, -90, "PALLAVOLO"], ["ping", A.ping, 120, "PING PONG"], ["fit", A.fitness, 330, "FITNESS"]];
    var lab = "";
    items.forEach(function (it) {
      var q2 = popT(t, it[1] - 0.12, 0.4);
      if (q2.o > 0) {
        o += '<g opacity="' + q2.o + '" transform="translate(0,' + it[2] + ") scale(" + q2.s + ')">' + court(it[0]) + "</g>";
        lab += '<g opacity="' + q2.o + '" transform="translate(' + (it[0] === "volley" || it[0] === "fit" ? 250 : -250) + "," + it[2] + ') rotate(-8)">' + tag(it[3], C.ink, C.card, 34, 16, -3) + "</g>";
      }
    });
    o += lab + "</g>";
    var vp = popT(t, A.vecchia - 0.15, 0.4), vo = vp.o * (1 - P(t, A.basket - 0.3, 0.3));
    if (vo > 0) o += '<g opacity="' + vo + '" transform="translate(490,450) scale(' + vp.s + ')">' + tag("LA VECCHIA PISTA", C.card, C.ink, 58, 26, -4) + "</g>";
    o += '<g opacity="' + clamp(1 - P(t, A.fino, 0.35)) + '"><rect width="' + CW + '" height="' + CH + '" fill="' + C.acc + '"/></g>';
    o += QN.timbroSbatte(t, A.fino + 0.03, "22", "SET", "2026", C.acc);
    var cp = P(t, A.accanto + 0.1, 1.4);
    if (cp > 0) {
      var n = Math.round(600 * eo(cp));
      o += '<g transform="translate(490,470) rotate(-3) scale(' + lerp(0.6, 1, bk(clamp(cp * 3))) + ')" opacity="' + clamp(cp * 4) + '"><rect x="-260" y="-80" width="520" height="120" rx="24" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5"/>' + T(-230, 8, String(n), { size: 96, fill: C.tree2 }) + T(-30, 6, "alberi", { f: "Ser", size: 76, fill: C.ink }) + "</g>";
    }
    return o;
  };

  // ---------- 9 · RISPOSTA: 1909 | 2026, "Perché qui?" ----------
  QN.scene.risposta = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.past + '"/>';
    o += '<path d="M 0 0 L 620 0 L 360 ' + CH + " L 0 " + CH + ' Z" fill="' + C.past2 + '"/><g clip-path="url(#ep-meta-sinistra)"><g transform="translate(250,230) rotate(-8)">' + flyerSide(0.75, C.qd) + "</g></g>";
    o += '<path d="M 620 0 L ' + CW + " 0 L " + CW + " " + CH + " L 360 " + CH + ' Z" fill="' + C.lawn + '"/>';
    o += '<g transform="translate(780,280)">' + court("basket") + "</g>";
    var bt = t * 2.2, by = 240 - Math.abs(Math.sin(bt * Math.PI)) * 60;
    o += '<g transform="translate(780,' + by + ')"><circle r="22" fill="' + C.ball + '" stroke="' + C.ink + '" stroke-width="4"/></g>';
    o += '<line x1="620" y1="0" x2="360" y2="' + CH + '" stroke="' + C.ink + '" stroke-width="6"/>';
    o += T(150, 90, "1909", { size: 54, fill: C.qd, ls: 4 }) + T(830, 90, "2026", { size: 54, fill: C.tree2, ls: 4 });
    o += '<rect y="430" width="' + CW + '" height="470" fill="' + C.card + '" opacity=".94"/><line x1="0" y1="430" x2="' + CW + '" y2="430" stroke="' + C.ink + '" stroke-width="5"/>';
    o += popG(t, A.s9 - 0.05, 490, 540, QN.marchio(0, 0, 100, { anchor: "middle", maxW: 900 }), 0.35);
    o += popG(t, A.cominciata - 0.6, 490, 650, T(0, 0, "qui è cominciata", { f: "Ser", size: 72, fill: C.q, anchor: "middle" }), 0.35);
    o += popG(t, A.cominciata + 0.1, 490, 750, T(0, 0, "L'AVIAZIONE ITALIANA", { size: 78, anchor: "middle", ls: 2 }), 0.35);
    o += popG(t, A.oggi - 0.1, 490, 850, T(0, 0, "e oggi è tornato al quartiere", { f: "Ser", size: 62, fill: C.tree2, anchor: "middle" }), 0.35);
    return o;
  };
})();
