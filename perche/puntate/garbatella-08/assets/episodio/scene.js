/* ==========================================================================
   "Perché il mare?" n.8 · GARBATELLA — il porto dello SMIR che non c'è mai stato
   Cartolina 980 × 900 px, t = secondi del video.
   ========================================================================== */
(function () {
  "use strict";
  var C = QN.C, A = QN.A, CW = QN.CW, CH = QN.CH;
  var clamp = QN.clamp, lerp = QN.lerp, P = QN.P, eo = QN.eo, eio = QN.eio;
  var T = QN.T, G = QN.G, popT = QN.popT, popG = QN.popG, tag = QN.tag;
  function popF(t, a, cx, cy, inner, d, rot, fine) { var f = 1 - P(t, fine, 0.3); if (f <= 0) return ""; return '<g opacity="' + f + '">' + popG(t, a, cx, cy, inner, d, rot) + "</g>"; }

  QN.periodo = function (t) {
    if (t >= A.y1920 - 0.3 && t < A.piano) return { testo: "1920", colore: C.qd };
    if (t >= A.piano && t < A.y1923 - 0.3) return { testo: "IL PIANO", colore: C.qd };
    if (t >= A.y1923 - 0.3 && t < A.y1924 - 0.3) return { testo: "1923", colore: C.qd };
    if (t >= A.y1924 - 0.3 && t < A.cresce - 0.2) return { testo: "1924", colore: C.qd };
    return { testo: "OGGI", colore: C.tree2 };
  };

  var SKY = "#DCE6EE", OCRA = "#E3B887", OCRA2 = "#C99A66", TEGOLA = "#B5573A", PERSIANA = "#5E7F57", MARMO = "#EFEBE2";
  var MARE = "#7FB3D1", MARE2 = "#5E97BA", FIUME = "#9CC6DD", TERRA = "#E6DCC4", CARTA = "#F4EEDF";

  // una casa della Garbatella: facciata, tetto di tegole, finestre con persiane
  function casa(x, y, w, h, col, k) {
    var r = '<rect x="' + x + '" y="' + (y - h) + '" width="' + w + '" height="' + h + '" fill="' + col + '" stroke="' + C.ink + '" stroke-width="4"/>';
    r += '<path d="M ' + (x - 12) + ' ' + (y - h) + ' L ' + (x + w / 2) + ' ' + (y - h - 34) + ' L ' + (x + w + 12) + ' ' + (y - h) + ' Z" fill="' + TEGOLA + '" stroke="' + C.ink + '" stroke-width="4"/>';
    for (var fy = y - h + 22; fy < y - 40; fy += 52) for (var fx = x + 16; fx < x + w - 30; fx += 40) r += '<rect x="' + fx + '" y="' + fy + '" width="20" height="28" fill="' + PERSIANA + '" stroke="' + C.ink + '" stroke-width="2"/>';
    return r;
  }
  // la facciata di piazza Brin con l'arco e la lapide (lapide = 0→1 evidenziata)
  function facciata(t, lap) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + SKY + '"/>';
    o += '<rect y="760" width="' + CW + '" height="140" fill="' + TERRA + '"/>';
    o += '<rect x="90" y="300" width="800" height="460" fill="' + OCRA + '" stroke="' + C.ink + '" stroke-width="5"/>';
    o += '<path d="M 70 300 L 490 200 L 910 300 Z" fill="' + TEGOLA + '" stroke="' + C.ink + '" stroke-width="5"/>';
    o += '<rect x="440" y="225" width="100" height="70" fill="' + OCRA2 + '" stroke="' + C.ink + '" stroke-width="4"/><circle cx="490" cy="260" r="22" fill="' + SKY + '" stroke="' + C.ink + '" stroke-width="3"/>';
    [[130, 340], [230, 340], [690, 340], [790, 340], [130, 470], [230, 470], [690, 470], [790, 470]].forEach(function (p) {
      o += '<rect x="' + p[0] + '" y="' + p[1] + '" width="60" height="80" fill="#F4E7CF" stroke="' + C.ink + '" stroke-width="3"/><rect x="' + (p[0] - 12) + '" y="' + p[1] + '" width="12" height="80" fill="' + PERSIANA + '" stroke="' + C.ink + '" stroke-width="2"/><rect x="' + (p[0] + 60) + '" y="' + p[1] + '" width="12" height="80" fill="' + PERSIANA + '" stroke="' + C.ink + '" stroke-width="2"/>';
    });
    // l'arco
    o += '<path d="M 380 760 L 380 520 A 110 110 0 0 1 600 520 L 600 760 Z" fill="#5A6B55" stroke="' + C.ink + '" stroke-width="5"/>';
    o += '<path d="M 400 760 L 400 528 A 90 90 0 0 1 580 528 L 580 760 Z" fill="#9DB88A"/>';
    o += '<path d="M 360 520 A 130 130 0 0 1 620 520" fill="none" stroke="' + OCRA2 + '" stroke-width="18"/>';
    // la lapide a destra dell'arco
    var s = lerp(1, 1.12, lap);
    o += '<g transform="translate(680,640) scale(' + s + ')"><rect x="-48" y="-62" width="96" height="124" rx="4" fill="' + MARMO + '" stroke="' + (lap > 0 ? C.acc : C.ink) + '" stroke-width="' + lerp(4, 8, lap) + '"/>';
    for (var i = 0; i < 7; i++) o += '<line x1="-34" y1="' + (-44 + i * 15) + '" x2="34" y2="' + (-44 + i * 15) + '" stroke="#9A948A" stroke-width="3"/>';
    o += "</g>";
    return o;
  }

  // ---------- 1 · GANCIO ----------
  QN.scene.gancio = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.lawn + '"/>';
    o += '<path d="M 0 900 L 0 720 Q 300 600 560 700 Q 760 770 980 690 L 980 900 Z" fill="#93B06B" stroke="' + C.ink + '" stroke-width="4"/>';
    o += casa(200, 740, 170, 150, OCRA, 1) + casa(400, 730, 150, 120, "#E9C9A0", 2);
    // il pensiero: una nave sul mare
    var b = popT(t, A.mare1 - 0.3, 0.45);
    if (b.o > 0) {
      var nv = '<circle cx="-200" cy="150" r="14" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="3"/><circle cx="-160" cy="100" r="22" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="3"/>';
      nv += '<ellipse cx="0" cy="0" rx="200" ry="120" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5"/>';
      nv += '<path d="M -150 40 Q -110 20 -70 40 T 10 40 T 90 40 T 160 40 L 160 80 Q 0 110 -150 80 Z" fill="' + MARE + '"/>';
      var dy = Math.sin(t * 3) * 4;
      nv += '<g transform="translate(0,' + dy + ')"><path d="M -70 20 L 70 20 L 50 52 L -50 52 Z" fill="' + C.acc + '" stroke="' + C.ink + '" stroke-width="4"/><rect x="-30" y="-10" width="60" height="30" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="3"/><rect x="0" y="-40" width="16" height="32" fill="' + C.ink + '"/></g>';
      o += '<g opacity="' + b.o + '" transform="translate(640,470) scale(' + b.s + ')">' + nv + "</g>";
    }
    var l1 = popT(t, -1, 0.35), l2 = popT(t, A.garb1 + 0.3, 0.35), l3 = popT(t, A.mare1 - 0.25, 0.4);
    var th = lerp(lerp(118, 200, eo(P(t, A.garb1 + 0.25, 0.3))), 300, eo(P(t, A.mare1 - 0.3, 0.3)));
    o += '<g transform="translate(40,40) rotate(-2)">' +
      '<rect width="900" height="' + th + '" rx="26" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5" opacity="' + l1.o + '"/>' +
      G(T(36, 88, "PERCHÉ LA GARBATELLA", { size: 66 }), "", l1.o) +
      G(T(36, 172, "È NATA PENSANDO", { size: 66 }), "", l2.o) +
      G(T(36, 272, 'al mare<tspan fill="' + C.acc + '">?</tspan>', { f: "Ser", size: 84, fill: C.q }), "", l3.o) + "</g>";
    return o;
  };

  // ---------- 2 · LUOGO: piazza Brin, l'arco e la lapide ----------
  QN.scene.luogo = function (t) {
    var o = facciata(t, P(t, A.lapide - 0.2, 0.4));
    o += popF(t, A.brin - 0.3, 330, 140, tag("PIAZZA BENEDETTO BRIN", C.card, C.qd, 44, 20, -3), 0.4, -2, A.y1920 - 0.5);
    o += popF(t, A.lapide - 0.1, 790, 540, tag("LAPIDE", C.card, C.acc, 40, 18, 4), 0.4, 0, A.pietra + 0.3);
    o += QN.timbroSbatte(t, A.y1920 - 0.1, "18", "FEB", "1920", C.acc);
    // la prima pietra con la cazzuola
    var pq = popT(t, A.pietra - 0.25, 0.4);
    if (pq.o > 0) {
      var g = '<rect x="-80" y="-50" width="160" height="100" fill="#D9D2C4" stroke="' + C.ink + '" stroke-width="5"/><line x1="-80" y1="0" x2="80" y2="0" stroke="#B5AD9F" stroke-width="3"/>' +
        '<g transform="translate(70,-70) rotate(30)"><path d="M -10 0 L 10 0 L 0 60 Z" fill="#B8BEC4" stroke="' + C.ink + '" stroke-width="3"/><rect x="-5" y="-40" width="10" height="40" fill="#8A5A3A" stroke="' + C.ink + '" stroke-width="3"/></g>';
      o += '<g opacity="' + pq.o + '" transform="translate(220,820) scale(' + pq.s + ')">' + g + "</g>";
    }
    o += popG(t, A.pietra - 0.1, 600, 845, tag("PRIMA PIETRA", C.card, C.ink, 44, 20, 2), 0.4);
    return o;
  };

  // ---------- 3 · IL DETTAGLIO: «marittimo» sulla lapide ----------
  QN.scene.dettaglio = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="#E8E2D6"/>';
    o += popF(t, A.dett + 0.1, 250, 90, tag("IL DETTAGLIO", C.card, C.acc, 54, 24, -3), 0.4, -2, A.lapide2 - 0.1);
    var lq = popT(t, A.dett + 0.5, 0.5);
    if (lq.o > 0) {
      var g = '<rect x="-420" y="-300" width="840" height="600" rx="10" fill="' + MARMO + '" stroke="' + C.ink + '" stroke-width="6"/><rect x="-400" y="-280" width="800" height="560" rx="6" fill="none" stroke="#C9C1B2" stroke-width="4"/>';
      var r1 = P(t, A.case - 0.3, 0.4), r2 = P(t, A.ente - 0.2, 0.4);
      g += G(T(0, -200, "ISTITUTO", { size: 46, anchor: "middle", fill: "#6E665A", ls: 6 }) + T(0, -145, "CASE POPOLARI", { size: 46, anchor: "middle", fill: "#6E665A", ls: 6 }), "", r1);
      g += '<line x1="-160" y1="-105" x2="160" y2="-105" stroke="#C9C1B2" stroke-width="4" opacity="' + r2 + '"/>';
      g += G(T(0, -30, "ENTE PER LO SVILUPPO", { size: 56, anchor: "middle", fill: C.ink, ls: 5 }), "", r2);
      // MARITTIMO: si accende sulla seconda volta
      var acc = eo(P(t, A.marittimo2 - 0.15, 0.3));
      var sm = 1 + Math.sin(clamp((t - A.marittimo2 + 0.15) / 0.5) * Math.PI) * 0.12;
      g += G('<g transform="translate(0,62) scale(' + sm + ')">' + (acc > 0 ? '<rect x="-230" y="-58" width="460" height="80" rx="12" fill="' + C.acc + '" opacity="' + acc + '"/>' : "") + T(0, 0, "MARITTIMO", { size: 76, anchor: "middle", fill: acc > 0.5 ? C.card : C.ink, ls: 8 }) + "</g>", "", P(t, A.marittimo - 0.2, 0.3));
      g += G(T(0, 150, "E INDUSTRIALE DI ROMA", { size: 50, anchor: "middle", fill: C.ink, ls: 5 }), "", P(t, A.marittimo + 0.2, 0.4) * lerp(1, 0.35, acc));
      g += G(T(0, 245, "XVIII FEBBRAIO MCMXX", { size: 40, anchor: "middle", fill: "#8C8374", ls: 4 }), "", r1 * lerp(1, 0.35, acc));
      o += '<g opacity="' + lq.o + '" transform="translate(490,470) scale(' + lq.s * lerp(1, 0.86, eo(P(t, A.maren - 0.3, 0.4))) + ') translate(0,' + lerp(0, -60, eo(P(t, A.maren - 0.3, 0.4))) + ')">' + g + "</g>";
    }
    o += popG(t, A.maren - 0.25, 490, 840, tag("MA QUI IL MARE NON C'È", C.card, C.qd, 50, 22, 2), 0.4);
    return o;
  };

  // ---------- 4 · IL PIANO: porto, canale, porto interno ----------
  var POSTA = [175, 650], PINT = [640, 470], BAS = [700, 360];
  var TEV = "M 150 700 C 260 760, 330 560, 430 600 S 560 520, 610 560 S 720 440, 780 420 S 900 360, 1000 330";
  function mappa(t, k) {
    // k: {porto, canale, interno, nave, fabbriche, case, fantasma}
    var fan = k.fantasma || 0, dash = fan > 0 ? ' stroke-dasharray="14 12"' : "";
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + TERRA + '"/>';
    o += '<path d="M 0 0 L 120 0 Q 150 200 110 400 Q 80 600 140 900 L 0 900 Z" fill="' + MARE + '" stroke="' + C.ink + '" stroke-width="4"/>';
    for (var w = 0; w < 5; w++) o += '<path d="M 20 ' + (120 + w * 170) + ' q 20 -12 40 0 t 40 0" fill="none" stroke="' + C.card + '" stroke-width="4" opacity=".7"/>';
    o += '<path d="' + TEV + '" fill="none" stroke="' + FIUME + '" stroke-width="30" stroke-linecap="round"/><path d="' + TEV + '" fill="none" stroke="' + MARE2 + '" stroke-width="3" opacity=".5"/>';
    // il porto sulla spiaggia di Ostia
    if (k.porto > 0) {
      var pp = eo(k.porto);
      o += '<g opacity="' + lerp(pp, 0.55, fan) + '"><path d="M 125 560 Q 60 560 40 610" fill="none" stroke="' + C.ink + '" stroke-width="12"' + dash + '/><path d="M 135 740 Q 60 740 40 690" fill="none" stroke="' + C.ink + '" stroke-width="12"' + dash + '/>' +
        '<rect x="135" y="590" width="80" height="120" rx="10" fill="' + MARE + '" stroke="' + C.ink + '" stroke-width="5"' + dash + '/></g>';
    }
    // il canale accanto al Tevere
    if (k.canale > 0) {
      var x2 = lerp(POSTA[0] + 40, PINT[0], eo(k.canale)), y2 = lerp(POSTA[1], PINT[1], eo(k.canale));
      o += '<line x1="' + (POSTA[0] + 40) + '" y1="' + POSTA[1] + '" x2="' + x2 + '" y2="' + y2 + '" stroke="' + C.ink + '" stroke-width="22" stroke-linecap="round" opacity="' + lerp(1, 0.5, fan) + '"' + dash + '/>';
      o += '<line x1="' + (POSTA[0] + 40) + '" y1="' + POSTA[1] + '" x2="' + x2 + '" y2="' + y2 + '" stroke="' + MARE + '" stroke-width="14" stroke-linecap="round" opacity="' + lerp(1, 0.4, fan) + '"/>';
    }
    // il grande porto interno vicino a San Paolo
    if (k.interno > 0) {
      var pi = eo(k.interno);
      o += '<g opacity="' + lerp(pi, 0.5, fan) + '" transform="translate(' + PINT[0] + ',' + PINT[1] + ') scale(' + lerp(0.5, 1, pi) + ')"><rect x="-70" y="-50" width="140" height="100" rx="12" fill="' + MARE + '" stroke="' + C.ink + '" stroke-width="5"' + dash + '/></g>';
    }
    // la basilica di San Paolo
    o += '<g transform="translate(' + BAS[0] + ',' + BAS[1] + ')"><rect x="-50" y="-30" width="100" height="50" fill="#F1EAD9" stroke="' + C.ink + '" stroke-width="4"/><path d="M -58 -30 L 0 -62 L 58 -30 Z" fill="' + TEGOLA + '" stroke="' + C.ink + '" stroke-width="4"/><rect x="56" y="-70" width="22" height="90" fill="#F1EAD9" stroke="' + C.ink + '" stroke-width="4"/></g>';
    // le fabbriche dell'Ostiense
    if (k.fabbriche > 0) {
      var fq = eo(k.fabbriche);
      var fb = '<rect x="-60" y="-40" width="120" height="60" fill="#B9A58A" stroke="' + C.ink + '" stroke-width="4"/><path d="M -60 -40 l 30 -24 l 0 24 l 30 -24 l 0 24 l 30 -24 l 0 24 l 30 -24 l 0 24" fill="#B9A58A" stroke="' + C.ink + '" stroke-width="4"/><rect x="40" y="-110" width="18" height="90" fill="#9A6B4B" stroke="' + C.ink + '" stroke-width="4"/>';
      var fu = (t * 0.6) % 1;
      fb += '<circle cx="49" cy="' + (-120 - fu * 40) + '" r="' + (10 + fu * 12) + '" fill="#C8C2B8" opacity="' + (1 - fu) + '"/>';
      fb += '<g transform="translate(-130,-10)"><rect x="-38" y="-70" width="76" height="90" fill="none" stroke="' + C.ink + '" stroke-width="4"/>' + [0, 1, 2, 3].map(function (i) { return '<line x1="-38" y1="' + (-70 + i * 30) + '" x2="38" y2="' + (-70 + i * 30) + '" stroke="' + C.ink + '" stroke-width="2"/>'; }).join("") + "</g>";
      o += '<g opacity="' + fq + '" transform="translate(560,730) scale(' + lerp(0.6, 1, fq) + ')">' + fb + "</g>";
    }
    // la Garbatella sulla collina
    if (k.case > 0) {
      var cq = eo(k.case);
      o += '<g opacity="' + cq + '"><path d="M 680 900 Q 760 640 980 600 L 980 900 Z" fill="#A9C27E" stroke="' + C.ink + '" stroke-width="4"/>' + casa(770, 760, 90, 70, OCRA, 1) + casa(880, 720, 80, 64, "#E9C9A0", 2) + casa(840, 830, 100, 70, OCRA, 3) + "</g>";
    }
    // la nave lungo il canale
    if (k.nave > 0) {
      var u = eio(clamp(k.nave)), nx = lerp(POSTA[0] + 40, PINT[0] - 30, u), ny = lerp(POSTA[1], PINT[1] + 10, u);
      o += '<g transform="translate(' + nx + ',' + (ny - 18) + ') rotate(-15)"><path d="M -34 0 L 34 0 L 24 18 L -24 18 Z" fill="' + C.acc + '" stroke="' + C.ink + '" stroke-width="3"/><rect x="-14" y="-14" width="28" height="14" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="2"/><rect x="2" y="-30" width="8" height="16" fill="' + C.ink + '"/></g>';
    }
    return o;
  }
  QN.scene.piano = function (t) {
    var o = mappa(t, { porto: P(t, A.porto1 - 0.2, 0.5), canale: P(t, A.canale - 0.1, 1.2), interno: P(t, A.interno - 0.2, 0.5), fabbriche: P(t, A.fabbriche - 0.25, 0.5), case: P(t, A.nasce - 0.2, 0.6), nave: P(t, A.navi - 0.1, 2.6) });
    o += popF(t, A.piano + 0.1, 470, 110, tag("IL PIANO DI PAOLO ORLANDO", C.card, C.qd, 44, 20, -2), 0.4, 0, A.paolo2 - 0.5);
    o += popG(t, A.ostia1 - 0.2, 300, 800, T(0, 0, "OSTIA", { size: 56, anchor: "middle" }), 0.4, -2);
    o += popG(t, A.paolo2 - 0.25, 540, 290, T(0, 0, "SAN PAOLO", { size: 54, anchor: "middle" }), 0.4, -2);
    o += popG(t, A.operai - 0.4, 820, 560, T(0, 0, "GARBATELLA", { size: 52, anchor: "middle", fill: C.qd }), 0.4, -4);
    return o;
  };

  // ---------- 5 · LA RISPOSTA: rimasto sulla carta ----------
  QN.scene.risposta = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.lawn + '"/>';
    // il piano diventa un foglio
    var fq = popT(t, A.risp - 0.1, 0.4), car = eo(P(t, A.carta - 0.4, 0.6));
    var giu = eio(P(t, A.idea - 0.3, 0.6));
    if (fq.o > 0) {
      var sc = lerp(0.62, 0.48, giu), fy = lerp(470, 380, giu);
      var inner = '<g transform="translate(-490,-450)">' + mappa(t, { porto: 1, canale: 1, interno: 1, fabbriche: 1, case: 1, nave: 0, fantasma: car }) + "</g>";
      o += '<g opacity="' + fq.o + '" transform="translate(490,' + fy + ') rotate(' + lerp(0, -3, car) + ') scale(' + fq.s * sc + ')"><rect x="-500" y="-460" width="1000" height="920" fill="' + CARTA + '" stroke="' + C.ink + '" stroke-width="10"/><clipPath id="g8foglio"><rect x="-490" y="-450" width="980" height="900"/></clipPath><g clip-path="url(#g8foglio)" opacity="' + lerp(1, 0.55, car) + '">' + inner + "</g></g>";
    }
    o += popF(t, A.perche2 - 0.2, 470, 130, QN.marchio(0, 0, 80, { anchor: "middle", maxW: 640 }), 0.4, -2, A.mancano - 0.2);
    o += popF(t, A.soldi - 0.25, 300, 140, tag("MANCANO I SOLDI", C.card, C.acc, 52, 24, -3), 0.4, 0, A.chiuso - 0.45);
    o += popF(t, A.carta - 0.2, 490, 820, tag("RESTANO SULLA CARTA", C.card, C.ink, 50, 22, 2), 0.4, 0, A.idea - 0.3);
    o += QN.timbroSbatte(t, A.y1923 - 0.1, "", "", "1923", C.acc);
    o += popF(t, A.chiuso - 0.2, 300, 140, tag("L'ENTE CHIUDE", C.card, C.qd, 52, 24, -3), 0.4, 0, A.treno - 0.3);
    // il treno per Ostia, l'unica cosa fatta
    var tq = P(t, A.treno - 0.3, 0.4);
    if (tq > 0) {
      var r = '<rect y="770" width="' + CW + '" height="12" fill="' + C.ink + '"/>';
      for (var i = 0; i < 20; i++) r += '<rect x="' + (i * 52) + '" y="782" width="26" height="10" fill="#7A5A3A"/>';
      var tx = lerp(-420, 1050, ((t - A.treno + 0.3) * 0.22) % 1);
      var tr = "";
      for (var v = 0; v < 2; v++) tr += '<g transform="translate(' + (v * -190) + ',0)"><rect x="0" y="690" width="180" height="76" rx="10" fill="#4E7A9E" stroke="' + C.ink + '" stroke-width="4"/>' + [0, 1, 2].map(function (j) { return '<rect x="' + (18 + j * 54) + '" y="704" width="38" height="28" rx="4" fill="#DCE9F2" stroke="' + C.ink + '" stroke-width="2"/>'; }).join("") + '<circle cx="36" cy="770" r="12" fill="' + C.ink + '"/><circle cx="144" cy="770" r="12" fill="' + C.ink + '"/></g>';
      o += '<g opacity="' + tq + '">' + r + '<g transform="translate(' + tx + ',0)">' + tr + "</g></g>";
    }
    o += popF(t, A.treno - 0.1, 330, 140, tag("IL TRENO PER OSTIA", C.card, C.tree2, 52, 24, -3), 0.4, 0, A.cresce - 0.3);
    o += popG(t, A.cresce - 0.2, 330, 140, tag("E LA GARBATELLA CRESCE", C.card, C.qd, 46, 22, -3), 0.4);
    return o;
  };
})();
