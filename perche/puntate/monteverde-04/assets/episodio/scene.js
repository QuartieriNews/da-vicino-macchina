/* ==========================================================================
   "Perché i pappagalli?" n.4 · MONTEVERDE — i parrocchetti di Villa Pamphilj
   Cartolina 980 × 900 px, t = secondi del video.
   ========================================================================== */
(function () {
  "use strict";
  var C = QN.C, A = QN.A, CW = QN.CW, CH = QN.CH;
  var clamp = QN.clamp, lerp = QN.lerp, P = QN.P, eo = QN.eo;
  var T = QN.T, G = QN.G, popT = QN.popT, popG = QN.popG, tag = QN.tag;

  QN.periodo = function (t) {
    if (t >= A.torniamo && t < A.dett) return { testo: "ANNI '70", colore: C.qd };
    return { testo: "OGGI", colore: C.tree2 };
  };

  var SKY = "#D7E6EC", PRATO = "#B7CE8A", PRATO2 = "#9DB870", PINO = "#4E7A39", PINO2 = "#3D6430", FUSTO = "#8A6A4E";
  var VERDE = "#5DBA47", VERDE2 = "#3E9634", BECCO = "#D8432E", ROSA = "#E68FA2", LEGNO = "#C9A271", LEGNO2 = "#A27C4E";

  function h(i) { var x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); }

  // parrocchetto dal collare: posato (ali undefined) o in volo (ali = fase del battito)
  function pappagallo(x, y, s, verso, ali) {
    var r = '<g transform="translate(' + x + ',' + y + ') scale(' + s * (verso || 1) + ',' + s + ')">';
    r += (ali === undefined ? '<path d="M -24 6 L -66 92 L -53 98 L -10 22 Z"' : '<path d="M -22 8 L -118 58 L -110 70 L -14 24 Z"') + ' fill="' + VERDE2 + '" stroke="' + C.ink + '" stroke-width="3" stroke-linejoin="round"/>';
    if (ali !== undefined) {
      var a = Math.sin(ali * Math.PI * 2) * 38;
      r += '<path d="M -14 -6 L ' + (-34) + ' ' + (-46 - a) + ' L 18 -10 Z" fill="' + VERDE2 + '" stroke="' + C.ink + '" stroke-width="3" stroke-linejoin="round"/>';
    }
    r += '<ellipse cx="0" cy="0" rx="42" ry="25" fill="' + VERDE + '" stroke="' + C.ink + '" stroke-width="4" transform="rotate(-18)"/>';
    if (ali === undefined) r += '<path d="M -30 2 Q -6 -18 22 -6 Q 0 14 -30 2 Z" fill="' + VERDE2 + '" stroke="' + C.ink + '" stroke-width="3"/>';
    r += '<circle cx="34" cy="-26" r="22" fill="' + VERDE + '" stroke="' + C.ink + '" stroke-width="4"/>';
    r += '<path d="M 18 -10 Q 32 2 50 -10" fill="none" stroke="' + C.ink + '" stroke-width="5" stroke-linecap="round"/>';
    r += '<path d="M 20 -4 Q 33 7 50 -4" fill="none" stroke="' + ROSA + '" stroke-width="4" stroke-linecap="round"/>';
    r += '<path d="M 52 -34 Q 72 -32 68 -14 Q 62 -20 52 -20 Z" fill="' + BECCO + '" stroke="' + C.ink + '" stroke-width="3" stroke-linejoin="round"/>';
    r += '<circle cx="40" cy="-31" r="5" fill="' + C.ink + '"/><circle cx="41.5" cy="-32.5" r="1.7" fill="#fff"/>';
    return r + '</g>';
  }
  // pino domestico (a ombrello)
  function pino(x, y, s) {
    return '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')">' +
      '<path d="M -8 0 Q -14 -110 4 -210 L 16 -210 Q 6 -110 10 0 Z" fill="' + FUSTO + '" stroke="' + C.ink + '" stroke-width="3"/>' +
      '<ellipse cx="0" cy="-232" rx="130" ry="46" fill="' + PINO + '" stroke="' + C.ink + '" stroke-width="3"/>' +
      '<ellipse cx="-50" cy="-250" rx="70" ry="28" fill="' + PINO2 + '" opacity=".7"/><ellipse cx="44" cy="-256" rx="60" ry="22" fill="#6E9A52" opacity=".7"/></g>';
  }
  function parco(t, yPrato) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + SKY + '"/>';
    o += '<rect y="' + yPrato + '" width="' + CW + '" height="' + (CH - yPrato) + '" fill="' + PRATO + '"/>';
    o += '<path d="M 0 ' + (yPrato + 40) + ' Q 300 ' + (yPrato + 10) + ' 620 ' + (yPrato + 50) + ' T ' + CW + ' ' + (yPrato + 30) + ' L ' + CW + ' ' + CH + ' L 0 ' + CH + ' Z" fill="' + PRATO2 + '" opacity=".6"/>';
    [[110, 1.0], [400, 1.15], [700, 0.95], [900, 1.1]].forEach(function (p) { o += pino(p[0], yPrato + 10, p[1]); });
    return o;
  }
  // uno stormo che attraversa la scena da sinistra a destra
  function stormo(t, t0, n, y0, k, vel) {
    var o = "";
    for (var i = 0; i < n; i++) {
      var x = -160 + ((t - t0) * (vel || 260) + h(i) * 700 + i * 90) % 1300;
      var y = y0 + Math.sin(t * 2.2 + i) * 14 + h(i + 9) * 180 - 90;
      o += pappagallo(x, y, k * (0.75 + h(i + 3) * 0.4), 1, t * 3.1 + h(i + 5));
    }
    return o;
  }
  function verso(t, a, x, y, rot) {
    var p = popT(t, a, 0.3);
    if (p.o <= 0) return "";
    return '<g opacity="' + p.o + '" transform="translate(' + x + ',' + y + ') scale(' + p.s + ')">' + tag("CRA!", BECCO, C.card, 48, 16, rot) + '</g>';
  }

  // ---------- 1 · GANCIO ----------
  QN.scene.gancio = function (t) {
    var o = parco(t, 690);
    o += stormo(t, -2, 6, 190, 0.7, 220);
    var l1 = popT(t, -1, 0.35), l2 = popT(t, A.papp1 - 0.4, 0.35), l3 = popT(t, A.verdi1 - 0.45, 0.4);
    var th = lerp(lerp(118, 200, eo(P(t, A.papp1 - 0.45, 0.3))), 300, eo(P(t, A.verdi1 - 0.5, 0.3)));
    o += '<g transform="translate(40,330) rotate(-2)">' +
      '<rect width="900" height="' + th + '" rx="26" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5" opacity="' + l1.o + '"/>' +
      G(T(36, 88, "PERCHÉ A VILLA PAMPHILJ", { size: 60 }), "", l1.o) +
      G(T(36, 172, "CI SONO I PAPPAGALLI", { size: 64 }), "", l2.o) +
      G(T(36, 268, 'verdi<tspan fill="' + C.acc + '">?</tspan>', { f: "Ser", size: 64, fill: VERDE2 }), "", l3.o) + "</g>";
    return o;
  };

  // ---------- 2 · LUOGO: la villa, lo stormo, il parrocchetto ----------
  QN.scene.luogo = function (t) {
    var o = parco(t, 690);
    var via = 1 - P(t, A.stormi - 0.4, 0.3);
    if (via > 0) o += '<g opacity="' + via + '">' +
      popG(t, A.villa2 - 0.2, 490, 160, tag("VILLA PAMPHILJ", C.card, VERDE2, 56, 24, -3), 0.35) +
      popG(t, A.monteverde - 0.2, 490, 260, T(0, 0, "Monteverde", { f: "Ser", size: 56, anchor: "middle", fill: C.qd }), 0.35) + '</g>';
    // lo stormo arriva con «stormi» e se ne va quando entra il parrocchetto
    var st = P(t, A.stormi - 0.5, 0.3) * (1 - P(t, A.parr1 - 0.4, 0.4));
    if (st > 0) {
      o += '<g opacity="' + st + '">' + stormo(t, A.stormi - 0.5, 9, 330, 0.95, 300) + '</g>';
      var cr = 1 - P(t, A.parr1 - 0.5, 0.3);
      if (cr > 0) o += '<g opacity="' + cr + '">' + verso(t, A.chiassosi - 0.2, 250, 790, -8) + verso(t, A.chiassosi + 0.25, 720, 780, 7) + '</g>';
    }
    // il parrocchetto posato su un ramo
    var pp = popT(t, A.parr1 - 0.3, 0.45);
    if (pp.o > 0) {
      o += '<g opacity="' + pp.o + '"><path d="M 80 640 Q 400 600 760 650" fill="none" stroke="' + FUSTO + '" stroke-width="22" stroke-linecap="round"/>';
      o += '<g transform="translate(430,560) scale(' + pp.s + ')">' + pappagallo(0, 0, 2.4, 1) + '</g>';
      var cl = P(t, A.collare1 - 0.1, 0.35);
      if (cl > 0) o += '<circle cx="' + (430 + 82) + '" cy="' + (560 - 10) + '" r="' + lerp(110, 62, eo(cl)) + '" fill="none" stroke="' + C.acc + '" stroke-width="7" opacity="' + cl + '"/>';
      o += '</g>';
    }
    o += popG(t, A.parr1 - 0.1, 490, 170, tag("PARROCCHETTO DAL COLLARE", C.card, VERDE2, 46, 20, -3), 0.35);
    o += popG(t, A.africa - 0.2, 490, 800, tag("DA AFRICA E ASIA", C.card, C.ink, 46, 20, 2), 0.35);
    return o;
  };

  // gabbia, voliera e cassa per la storia
  function gabbia(x, y, aperta) {
    var r = '<g transform="translate(' + x + ',' + y + ')">';
    r += '<path d="M -80 60 L -80 -50 Q 0 -130 80 -50 L 80 60 Z" fill="none" stroke="' + C.ink + '" stroke-width="5"/>';
    for (var i = -50; i <= 50; i += 25) r += '<line x1="' + i + '" y1="' + (-72 - Math.abs(i) * -0.0) + '" x2="' + i + '" y2="60" stroke="' + C.ink + '" stroke-width="3"/>';
    r += '<rect x="-90" y="56" width="180" height="16" fill="' + LEGNO2 + '" stroke="' + C.ink + '" stroke-width="4"/>';
    r += '<circle cx="0" cy="-96" r="10" fill="none" stroke="' + C.ink + '" stroke-width="4"/>';
    // lo sportello
    r += '<g transform="translate(80,-10) rotate(' + (-70 * aperta) + ')"><rect x="0" y="-30" width="44" height="60" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="4"/></g>';
    return r + '</g>';
  }
  function voliera(x, y, aperta) {
    var r = '<g transform="translate(' + x + ',' + y + ')">';
    r += '<rect x="-110" y="-110" width="220" height="180" fill="' + C.card + '" opacity=".6" stroke="' + C.ink + '" stroke-width="5"/>';
    for (var i = -110; i <= 110; i += 22) r += '<line x1="' + i + '" y1="-110" x2="' + i + '" y2="70" stroke="' + C.ink + '" stroke-width="1.5" opacity=".6"/>';
    for (var j = -110; j <= 70; j += 22) r += '<line x1="-110" y1="' + j + '" x2="110" y2="' + j + '" stroke="' + C.ink + '" stroke-width="1.5" opacity=".6"/>';
    r += '<path d="M -126 -110 L 0 -160 L 126 -110 Z" fill="' + LEGNO + '" stroke="' + C.ink + '" stroke-width="4"/>';
    r += '<rect x="30" y="-40" width="60" height="110" fill="#3A332C"/>';
    r += '<g transform="translate(30,-40) scale(' + (1 - 0.8 * aperta) + ',1)"><rect x="0" y="0" width="60" height="110" fill="' + C.past + '" stroke="' + C.ink + '" stroke-width="4"/></g>';
    return r + '</g>';
  }
  function cassa(x, y, aperta) {
    var r = '<g transform="translate(' + x + ',' + y + ')">';
    r += '<rect x="-100" y="-50" width="200" height="120" fill="' + LEGNO + '" stroke="' + C.ink + '" stroke-width="5"/>';
    r += '<line x1="-100" y1="-10" x2="100" y2="-10" stroke="' + LEGNO2 + '" stroke-width="4"/><line x1="-100" y1="30" x2="100" y2="30" stroke="' + LEGNO2 + '" stroke-width="4"/>';
    r += T(0, 46, "FCO", { size: 44, anchor: "middle", fill: C.ink, weight: 700 });
    r += '<g transform="translate(-100,-50) rotate(' + (-38 * aperta) + ')"><rect x="0" y="-16" width="200" height="16" fill="' + LEGNO2 + '" stroke="' + C.ink + '" stroke-width="4"/></g>';
    return r + '</g>';
  }

  // ---------- 3 · ANNI '70: i primi parrocchetti liberi ----------
  QN.scene.storia = function (t) {
    var o = QN.sfondoEpoca(t, false);
    // i primi in volo sopra Roma
    var vl = P(t, A.volano - 0.5, 0.4) * (1 - P(t, A.liberati - 0.7, 0.4));
    if (vl > 0) {
      o += '<g opacity="' + vl + '">';
      for (var i = 0; i < 3; i++) o += pappagallo(lerp(-120, 1100, P(t, A.volano - 0.6 + i * 0.25, 3.2)), 420 + i * 70, 1.1, 1, t * 3 + i * 0.3);
      o += '</g>';
      o += '<g opacity="' + vl + '">' + popG(t, A.volano - 0.1, 490, 700, tag("I PRIMI VOLANO LIBERI", C.card, VERDE2, 46, 20, -2), 0.35) + '</g>';
    }
    // tre versioni: liberati, scappati dalla voliera, la cassa di Fiumicino
    var y = 520;
    var k1 = popT(t, A.liberati - 0.4, 0.4);
    if (k1.o > 0) {
      o += '<g opacity="' + k1.o + '" transform="translate(170,' + y + ') scale(' + k1.s + ')">' + gabbia(0, 0, eo(P(t, A.liberati - 0.1, 0.5))) + '</g>';
      o += pappagallo(lerp(250, 300, eo(P(t, A.liberati, 0.8))), lerp(500, 330, eo(P(t, A.liberati, 0.8))), 0.8 * k1.o, 1, t * 3);
      o += popG(t, A.liberati - 0.1, 170, y + 170, tag("LIBERATI", C.card, C.q, 40, 16, -3), 0.35);
    }
    var k2 = popT(t, A.voliera - 0.4, 0.4);
    if (k2.o > 0) {
      o += '<g opacity="' + k2.o + '" transform="translate(490,' + (y + 10) + ') scale(' + k2.s + ')">' + voliera(0, 0, eo(P(t, A.voliera - 0.1, 0.5))) + '</g>';
      o += pappagallo(lerp(550, 640, eo(P(t, A.voliera, 0.8))), lerp(520, 330, eo(P(t, A.voliera, 0.8))), 0.8 * k2.o, 1, t * 3 + 0.4);
      o += popG(t, A.voliera - 0.1, 490, y + 170, tag("SCAPPATI", C.card, C.q, 40, 16, 2), 0.35);
    }
    var k3 = popT(t, A.casse - 0.4, 0.4);
    if (k3.o > 0) {
      o += '<g opacity="' + k3.o + '" transform="translate(810,' + (y + 10) + ') scale(' + k3.s + ')">' + cassa(0, 0, eo(P(t, A.casse + 0.4, 0.5))) + '</g>';
      var es = P(t, A.casse + 0.5, 0.8);
      if (es > 0) o += '<g opacity="' + clamp(es * 4) + '">' + pappagallo(lerp(810, 850, eo(es)), lerp(470, 330, eo(es)), 0.8, -1, t * 3 + 0.7) + '</g>';
    }
    o += popG(t, A.racconta - 0.2, 810, y + 170, tag("SI RACCONTA…", C.card, C.acc, 40, 16, -2), 0.35);
    o += QN.timbroSbatte(t, A.settanta - 0.1, "FINE", "ANNI", "'70", C.qd);
    return o;
  };

  // tronco con la cavità
  function tronco(x, op) {
    var r = '<g opacity="' + op + '"><path d="M ' + (x - 150) + ' ' + CH + ' Q ' + (x - 130) + ' 400 ' + (x - 110) + ' 0 L ' + (x + 120) + ' 0 Q ' + (x + 140) + ' 420 ' + (x + 170) + ' ' + CH + ' Z" fill="' + FUSTO + '" stroke="' + C.ink + '" stroke-width="5"/>';
    for (var i = 0; i < 7; i++) r += '<path d="M ' + (x - 100 + i * 34) + ' ' + (40 + h(i) * 80) + ' q ' + (h(i + 2) * 16 - 8) + ' 200 0 ' + (300 + h(i + 4) * 200) + '" fill="none" stroke="#6E523A" stroke-width="4" opacity=".7"/>';
    r += '<ellipse cx="' + x + '" cy="440" rx="74" ry="96" fill="#3A2A1F" stroke="' + C.ink + '" stroke-width="5"/>';
    r += '<ellipse cx="' + x + '" cy="440" rx="88" ry="110" fill="none" stroke="#6E523A" stroke-width="10"/>';
    return r + '</g>';
  }
  function nido(x, y) {
    var r = '<g transform="translate(' + x + ',' + y + ')"><path d="M -110 -10 Q 0 90 110 -10 Z" fill="' + LEGNO + '" stroke="' + C.ink + '" stroke-width="5"/>';
    for (var i = 0; i < 9; i++) r += '<line x1="' + (-120 + i * 26) + '" y1="' + (-14 + h(i) * 30) + '" x2="' + (-80 + i * 22) + '" y2="' + (30 + h(i + 1) * 20) + '" stroke="' + LEGNO2 + '" stroke-width="5" stroke-linecap="round"/>';
    return r + '</g>';
  }

  // ---------- 4 · IL DETTAGLIO: nessun nido, i buchi nei tronchi ----------
  QN.scene.dettaglio = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.past + '"/>' + QN.retino(CW, CH, 0.06);
    var a1 = 1 - P(t, A.nido - 0.7, 0.3);
    if (a1 > 0) o += '<g opacity="' + a1 + '">' + popG(t, A.dett + 0.05, 490, 450, tag("IL DETTAGLIO", C.card, C.acc, 64, 28, -4), 0.35) + '</g>';
    // a sinistra: il nido costruito, barrato
    var sx = 1 - P(t, A.villa3 - 0.5, 0.4);
    var n = popT(t, A.nido - 0.3, 0.4);
    if (n.o > 0 && sx > 0) {
      var g = '<g transform="translate(250,470) scale(' + n.s + ')">' + nido(0, 0) + '</g>';
      var x = P(t, A.niente - 0.1, 0.25);
      if (x > 0) g += '<g opacity="' + x + '"><line x1="120" y1="350" x2="380" y2="590" stroke="' + C.acc + '" stroke-width="14" stroke-linecap="round"/><line x1="380" y1="350" x2="120" y2="590" stroke="' + C.acc + '" stroke-width="14" stroke-linecap="round"/></g>';
      g += popG(t, A.niente - 0.1, 250, 690, tag("NESSUN NIDO", C.card, C.acc, 44, 18, -3), 0.35);
      o += '<g opacity="' + Math.min(n.o, sx) + '">' + g + '</g>';
    }
    // a destra: il tronco con il buco, e il parrocchetto che si affaccia
    var tr = P(t, A.usano - 0.4, 0.5);
    if (tr > 0) {
      var xT = lerp(1000, 720, eo(tr));
      o += tronco(xT, 1);
      var pk = P(t, A.buchi + 0.2, 0.6);
      if (pk > 0) o += '<g transform="translate(' + (xT - 30) + ',' + lerp(560, 470, eo(pk)) + ')">' + pappagallo(0, 0, 1.3, 1) + '</g>' +
        '<path d="M ' + (xT - 90) + ' 520 Q ' + xT + ' 570 ' + (xT + 90) + ' 520 L ' + (xT + 90) + ' 600 L ' + (xT - 90) + ' 600 Z" fill="' + FUSTO + '"/>';
    }
    var dx = 1 - P(t, A.villa3 - 0.5, 0.4);
    if (dx > 0) o += '<g opacity="' + dx + '">' +
      popG(t, A.buchi - 0.2, 720, 140, tag("UN BUCO NEL TRONCO", C.card, C.ink, 44, 18, -3), 0.35) +
      popG(t, A.vecchi1 - 0.2, 720, 800, T(0, 0, "dei vecchi alberi", { f: "Ser", size: 50, anchor: "middle", fill: C.card }), 0.35) + '</g>';
    // Villa Pamphilj: tanti alberi vecchi
    var vp = P(t, A.villa3 - 0.3, 0.4);
    if (vp > 0) {
      var g2 = '<g opacity="' + vp + '">';
      for (var i = 0; i < 4; i++) {
        var px = 90 + i * 130, py = 820;
        g2 += '<g transform="translate(' + px + ',' + py + ') scale(.5)">' + '<path d="M -40 0 Q -30 -200 -20 -360 L 30 -360 Q 40 -200 50 0 Z" fill="' + FUSTO + '" stroke="' + C.ink + '" stroke-width="5"/><ellipse cx="5" cy="-220" rx="20" ry="28" fill="#3A2A1F"/><ellipse cx="5" cy="-390" rx="150" ry="56" fill="' + PINO + '" stroke="' + C.ink + '" stroke-width="5"/></g>';
      }
      o += g2 + '</g>';
      o += popG(t, A.villa3 - 0.1, 290, 230, tag("VILLA PAMPHILJ", C.card, VERDE2, 50, 20, -3), 0.35);
      o += popG(t, A.tanti - 0.3, 290, 330, T(0, 0, "tanti alberi vecchi", { f: "Ser", size: 52, anchor: "middle", fill: C.qd }), 0.35);
    }
    return o;
  };

  // binocolo dello studio
  function binocolo(x, y, s) {
    return '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')"><rect x="-70" y="-40" width="56" height="90" rx="16" fill="' + C.ink + '"/><rect x="14" y="-40" width="56" height="90" rx="16" fill="' + C.ink + '"/>' +
      '<rect x="-16" y="-20" width="32" height="30" fill="#3A3A3A"/><circle cx="-42" cy="54" r="26" fill="#9FC3D6" stroke="' + C.ink + '" stroke-width="6"/><circle cx="42" cy="54" r="26" fill="#9FC3D6" stroke="' + C.ink + '" stroke-width="6"/></g>';
  }

  // ---------- 5 · OGGI: lo studio del 2026 ----------
  QN.scene.oggi = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="#EEF3E2"/>' + QN.retino(CW, CH, 0.05);
    var cnt = 1 - P(t, A.queste - 0.5, 0.35);
    if (cnt > 0) {
      var g = "";
      var b = popT(t, A.studio - 0.3, 0.4);
      if (b.o > 0) g += '<g opacity="' + b.o + '" transform="translate(200,470) scale(' + b.s + ')">' + binocolo(0, 0, 1.5) + '</g>';
      g += popG(t, A.studio - 0.1, 200, 680, tag("UNO STUDIO", C.card, C.q, 44, 18, -3), 0.35);
      var c = P(t, A.quaranta - 0.2, 0.7);
      if (c > 0) g += '<g opacity="' + clamp(c * 3) + '">' + T(620, 520, String(Math.round(44 * eo(c))), { f: "Ser", size: 230, anchor: "middle", fill: VERDE2 }) + '</g>';
      g += popG(t, A.quaranta + 0.4, 620, 630, tag("SPECIE DI UCCELLI", C.card, C.ink, 44, 18, 2), 0.35);
      g += popG(t, A.nidificano - 0.2, 620, 740, T(0, 0, "nidificano nella villa", { f: "Ser", size: 48, anchor: "middle", fill: C.qd }), 0.35);
      o += '<g opacity="' + cnt + '">' + g + '</g>';
    }
    var pq = popT(t, A.queste - 0.2, 0.45);
    if (pq.o > 0) {
      o += '<g opacity="' + pq.o + '"><path d="M 140 610 Q 490 570 840 620" fill="none" stroke="' + FUSTO + '" stroke-width="22" stroke-linecap="round"/>';
      o += '<g transform="translate(470,530) scale(' + pq.s + ')">' + pappagallo(0, 0, 2.2, 1) + '</g></g>';
      o += popG(t, A.queste - 0.1, 490, 300, tag("TRA QUESTE", C.card, C.acc, 50, 20, -3), 0.35);
      o += popG(t, A.collare2 - 0.5, 490, 790, T(0, 0, "il parrocchetto dal collare", { f: "Ser", size: 50, anchor: "middle", fill: C.qd }), 0.35);
    }
    o += QN.timbroSbatte(t, A.giugno - 0.1, "3", "GIU", "2026", C.acc, 820, 150);
    return o;
  };

  // ---------- 6 · RISPOSTA ----------
  QN.scene.risposta = function (t) {
    var o = '<rect width="' + CW + '" height="430" fill="' + SKY + '"/><rect y="360" width="' + CW + '" height="70" fill="' + PRATO + '"/>';
    [[120, 0.7], [460, 0.8], [820, 0.72]].forEach(function (p) { o += pino(p[0], 380, p[1]); });
    o += pappagallo(500, 168, 0.8, 1) + pappagallo(800, 186, 0.7, -1);
    // il sole d'inverno
    var su = popT(t, A.inverni - 0.3, 0.4);
    if (su.o > 0) o += '<g opacity="' + su.o + '" transform="translate(110,90) scale(' + su.s + ')"><circle r="44" fill="#F2C94C" stroke="' + C.ink + '" stroke-width="4"/></g>';
    o += '<rect y="430" width="' + CW + '" height="470" fill="' + C.card + '" opacity=".97"/><line x1="0" y1="430" x2="' + CW + '" y2="430" stroke="' + C.ink + '" stroke-width="5"/>';
    o += popG(t, A.risp - 0.05, 490, 545, QN.marchio(0, 0, 100, { anchor: "middle", maxW: 880 }), 0.35);
    var tre = 1 - P(t, A.per3 - 0.3, 0.3);
    if (tre > 0) o += '<g opacity="' + tre + '">' +
      popG(t, A.inverni - 0.2, 490, 660, tag("INVERNI MITI", C.card, C.q, 46, 18, -2), 0.35) +
      popG(t, A.cibo - 0.2, 490, 750, tag("CIBO TUTTO L'ANNO", C.card, VERDE2, 46, 18, 2), 0.35) +
      popG(t, A.alberi3 - 0.2, 490, 840, tag("ALBERI PIENI DI CAVITÀ", C.card, C.ink, 46, 18, -2), 0.35) + '</g>';
    o += popG(t, A.tropicale - 0.3, 490, 690, T(0, 0, "per un uccello tropicale", { f: "Ser", size: 54, anchor: "middle", fill: C.qd }), 0.35);
    o += popG(t, A.perfetto - 0.4, 490, 800, T(0, 0, "IL POSTO PERFETTO", { size: 64, anchor: "middle", ls: 1 }), 0.35);
    return o;
  };
})();
