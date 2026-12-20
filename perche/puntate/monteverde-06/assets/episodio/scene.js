/* ==========================================================================
   "Perché americane?" n.6 · MONTEVERDE — le tartarughe dei laghetti di Villa Pamphilj
   Cartolina 980 × 900 px, t = secondi del video.
   ========================================================================== */
(function () {
  "use strict";
  var C = QN.C, A = QN.A, CW = QN.CW, CH = QN.CH;
  var clamp = QN.clamp, lerp = QN.lerp, P = QN.P, eo = QN.eo;
  var T = QN.T, G = QN.G, popT = QN.popT, popG = QN.popG, tag = QN.tag;

  QN.periodo = function (t) {
    if (t >= A.torniamo && t < A.dett) return { testo: "ANNI '90", colore: C.qd };
    if (t >= A.dett && t < A.y2016 - 0.3) return { testo: "1997", colore: C.qd };
    if (t >= A.y2016 - 0.3 && t < A.fino) return { testo: "2016", colore: C.qd };
    return { testo: "OGGI", colore: C.tree2 };
  };

  var SKY = "#D7E6EC", ACQUA = "#8FBFCB", ACQUA2 = "#6FA6B4", RIVA = "#B7CE8A", PINO = "#4E7A39", PINO2 = "#3D6430", FUSTO = "#8A6A4E";
  var SASSO = "#A8A299", SASSO2 = "#8C867D", GUSCIO = "#6E8B3D", GUSCIO2 = "#55702C", PELLE = "#7FA04A", ROSSO = "#D8432E", GIALLO = "#E8C23A";
  var PALU = "#3B3A30", PALU2 = "#E3C64A", PLAST = "#E9F1F2", PALMA = "#4FA34A";

  function h(i) { var x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); }

  // tartaruga vista di lato (verso 1 = guarda a destra); macchia: colore della macchia dietro l'occhio
  function tartaruga(x, y, s, verso, macchia, palustre) {
    var g = palustre ? PALU : GUSCIO, g2 = palustre ? "#26251E" : GUSCIO2, pe = palustre ? "#4A4A3C" : PELLE;
    var r = '<g transform="translate(' + x + ',' + y + ') scale(' + s * (verso || 1) + ',' + s + ')">';
    r += '<path d="M -40 -4 L -50 14 L -36 16 L -28 0 Z M 30 -4 L 40 14 L 26 16 L 18 0 Z" fill="' + pe + '" stroke="' + C.ink + '" stroke-width="3" stroke-linejoin="round"/>';
    r += '<path d="M -64 -4 L -78 4 L -62 6 Z" fill="' + pe + '" stroke="' + C.ink + '" stroke-width="3"/>';
    r += '<path d="M 50 -10 Q 70 -22 86 -20 Q 104 -18 104 -6 Q 102 4 86 4 Q 70 2 52 4 Z" fill="' + pe + '" stroke="' + C.ink + '" stroke-width="3.5" stroke-linejoin="round"/>';
    if (!palustre) r += '<path d="M 58 -8 Q 76 -14 96 -12 M 60 -2 Q 78 -4 98 -2" fill="none" stroke="' + GIALLO + '" stroke-width="2.5" opacity=".8"/>';
    if (macchia) r += '<ellipse cx="80" cy="-12" rx="9" ry="5" fill="' + macchia + '" stroke="' + C.ink + '" stroke-width="1.5"/>';
    r += '<circle cx="94" cy="-12" r="3.6" fill="' + C.ink + '"/>';
    r += '<path d="M -66 0 Q -60 -58 0 -62 Q 60 -58 66 0 Z" fill="' + g + '" stroke="' + C.ink + '" stroke-width="4" stroke-linejoin="round"/>';
    r += '<path d="M -36 -2 Q -30 -36 0 -42 Q 30 -36 36 -2 M -18 -40 L -22 -2 M 18 -40 L 22 -2" fill="none" stroke="' + g2 + '" stroke-width="3"/>';
    if (palustre) for (var i = 0; i < 7; i++) r += '<circle cx="' + (-44 + i * 15) + '" cy="' + (-14 - h(i) * 30) + '" r="3" fill="' + PALU2 + '"/>';
    r += '<path d="M -68 0 L 68 0" stroke="' + C.ink + '" stroke-width="4" stroke-linecap="round"/>';
    return r + '</g>';
  }
  // testa grande in primo piano, con la macchia dietro l'occhio
  function testa(x, y, s, macchia, acceso) {
    var r = '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')">';
    r += '<path d="M -150 120 Q -120 10 -40 -20 Q 40 -50 110 -30 Q 160 -14 150 30 Q 140 70 70 70 Q 0 72 -40 120 Z" fill="' + PELLE + '" stroke="' + C.ink + '" stroke-width="5" stroke-linejoin="round"/>';
    r += '<path d="M -110 96 Q -60 30 20 18 M -90 116 Q -40 58 40 48 M 60 54 Q 110 56 140 36" fill="none" stroke="' + GIALLO + '" stroke-width="6" stroke-linecap="round" opacity=".85"/>';
    var k = 1 + 0.18 * acceso;
    r += '<ellipse cx="0" cy="-4" rx="' + 46 * k + '" ry="' + 22 * k + '" fill="' + macchia + '" stroke="' + C.ink + '" stroke-width="3" transform="rotate(-10)"/>';
    r += '<circle cx="74" cy="-6" r="17" fill="#F4E6A8" stroke="' + C.ink + '" stroke-width="4"/><circle cx="78" cy="-6" r="9" fill="' + C.ink + '"/><circle cx="80" cy="-9" r="3" fill="#fff"/>';
    r += '<path d="M 120 34 Q 136 40 148 32" fill="none" stroke="' + C.ink + '" stroke-width="4" stroke-linecap="round"/>';
    return r + '</g>';
  }
  function pino(x, y, s) {
    return '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')">' +
      '<path d="M -8 0 Q -14 -110 4 -210 L 16 -210 Q 6 -110 10 0 Z" fill="' + FUSTO + '" stroke="' + C.ink + '" stroke-width="3"/>' +
      '<ellipse cx="0" cy="-232" rx="130" ry="46" fill="' + PINO + '" stroke="' + C.ink + '" stroke-width="3"/>' +
      '<ellipse cx="-50" cy="-250" rx="70" ry="28" fill="' + PINO2 + '" opacity=".7"/></g>';
  }
  // il laghetto: cielo, pini sulla riva, acqua con le increspature, il sasso
  function lago(t, yAcqua, sasso) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + SKY + '"/>';
    o += '<rect y="' + (yAcqua - 40) + '" width="' + CW + '" height="60" fill="' + RIVA + '"/>';
    [[90, 0.8], [330, 0.95], [640, 0.85], [900, 0.9]].forEach(function (p) { o += pino(p[0], yAcqua - 20, p[1]); });
    o += '<rect y="' + yAcqua + '" width="' + CW + '" height="' + (CH - yAcqua) + '" fill="' + ACQUA + '"/>';
    for (var i = 0; i < 9; i++) {
      var xx = (h(i) * 1100 + t * 18 * (h(i + 4) + 0.4)) % 1100 - 60, yy = yAcqua + 30 + h(i + 2) * (CH - yAcqua - 50);
      o += '<path d="M ' + xx + ' ' + yy + ' q 20 -8 40 0 t 40 0" fill="none" stroke="' + ACQUA2 + '" stroke-width="4" stroke-linecap="round"/>';
    }
    if (sasso) o += '<path d="M 140 ' + (sasso + 50) + ' Q 160 ' + (sasso - 30) + ' 380 ' + (sasso - 40) + ' Q 650 ' + (sasso - 50) + ' 830 ' + (sasso - 10) + ' Q 880 ' + (sasso + 30) + ' 850 ' + (sasso + 56) + ' Z" fill="' + SASSO + '" stroke="' + C.ink + '" stroke-width="5" stroke-linejoin="round"/>' +
      '<path d="M 220 ' + (sasso + 20) + ' Q 400 ' + (sasso - 6) + ' 560 ' + (sasso + 14) + '" fill="none" stroke="' + SASSO2 + '" stroke-width="5"/>';
    return o;
  }
  function divieto(x, y, p, icona) {
    if (p.o <= 0) return "";
    return '<g opacity="' + p.o + '" transform="translate(' + x + ',' + y + ') scale(' + p.s + ')">' +
      '<circle r="86" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5"/>' + icona +
      '<circle r="78" fill="none" stroke="' + ROSSO + '" stroke-width="14"/><line x1="-55" y1="-55" x2="55" y2="55" stroke="' + ROSSO + '" stroke-width="14" stroke-linecap="round"/></g>';
  }

  // ---------- 1 · GANCIO ----------
  QN.scene.gancio = function (t) {
    var o = lago(t, 640, 790);
    for (var i = 0; i < 3; i++) {
      var p = popT(t, 0.3 + i * 0.35, 0.4);
      if (p.o > 0) o += '<g opacity="' + p.o + '">' + tartaruga(300 + i * 190, 742 - (i % 2) * 6, 0.95 * p.s, 1, i === 1 ? GIALLO : ROSSO) + '</g>';
    }
    var l1 = popT(t, -1, 0.35), l2 = popT(t, A.tartarughe1 - 0.4, 0.35), l3 = popT(t, A.americane1 - 0.45, 0.4);
    var th = lerp(lerp(118, 200, eo(P(t, A.tartarughe1 - 0.45, 0.3))), 300, eo(P(t, A.americane1 - 0.5, 0.3)));
    o += '<g transform="translate(40,150) rotate(-2)">' +
      '<rect width="900" height="' + th + '" rx="26" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5" opacity="' + l1.o + '"/>' +
      G(T(36, 88, "PERCHÉ A VILLA PAMPHILJ", { size: 60 }), "", l1.o) +
      G(T(36, 172, "NUOTANO TARTARUGHE", { size: 64 }), "", l2.o) +
      G(T(36, 268, 'americane<tspan fill="' + C.acc + '">?</tspan>', { f: "Ser", size: 64, fill: GUSCIO2 }), "", l3.o) + "</g>";
    return o;
  };

  // ---------- 2 · LUOGO: il lago, le tartarughe in fila, la macchia, da dove vengono ----------
  QN.scene.luogo = function (t) {
    var o = "";
    var lg = 1 - P(t, A.tartarughe2 - 0.4, 0.3);
    if (lg > 0) {
      var g = lago(t, 470, 700);
      var sole = popT(t, A.sole - 0.3, 0.4);
      if (sole.o > 0) g += '<g opacity="' + sole.o + '" transform="translate(830,110) scale(' + sole.s + ')"><circle r="52" fill="#F2C94C" stroke="' + C.ink + '" stroke-width="4"/></g>';
      for (var i = 0; i < 4; i++) {
        var p = popT(t, A.sassi - 0.2 + i * 0.4, 0.4);
        if (p.o > 0) g += '<g opacity="' + p.o + '">' + tartaruga(250 + i * 150, 652 - (i % 2) * 8, 0.9 * p.s, 1, i % 2 ? GIALLO : ROSSO) + '</g>';
      }
      var via = 1 - P(t, A.sole - 0.4, 0.3);
      if (via > 0) g += '<g opacity="' + via + '">' +
        popG(t, A.siamo + 0.1, 490, 160, tag("VILLA PAMPHILJ", C.card, PINO2, 56, 24, -3), 0.35) +
        popG(t, A.monteverde - 0.2, 490, 260, T(0, 0, "Monteverde", { f: "Ser", size: 56, anchor: "middle", fill: C.qd }), 0.35) + '</g>';
      g += popG(t, A.fila - 0.2, 490, 830, tag("IN FILA AL SOLE", C.card, C.ink, 48, 22, 2), 0.35);
      o += '<g opacity="' + lg + '">' + g + '</g>';
    }
    // primo piano: la macchia dietro l'occhio, rossa o gialla
    var pp = P(t, A.tartarughe2 - 0.4, 0.3) * (1 - P(t, A.vengono - 0.45, 0.3));
    if (pp > 0) {
      var g2 = '<rect width="' + CW + '" height="' + CH + '" fill="#E4EFE9"/>' + QN.retino(CW, CH, 0.05);
      var r1 = popT(t, A.tartarughe2 - 0.2, 0.4), y1 = popT(t, A.gialla1 - 0.35, 0.4);
      if (r1.o > 0) g2 += '<g opacity="' + r1.o + '">' + testa(250, 470, 1.15 * r1.s, ROSSO, clamp(P(t, A.rossa1 - 0.1, 0.25) * (1 - P(t, A.rossa1 + 0.4, 0.3)))) + '</g>';
      if (y1.o > 0) g2 += '<g opacity="' + y1.o + '">' + testa(720, 470, 1.15 * y1.s, GIALLO, clamp(P(t, A.gialla1, 0.25) * (1 - P(t, A.gialla1 + 0.5, 0.3)))) + '</g>';
      g2 += popG(t, A.rossa1 - 0.15, 250, 700, tag("ROSSA", C.card, ROSSO, 50, 24, -3), 0.3);
      g2 += popG(t, A.gialla1 - 0.15, 720, 700, tag("GIALLA", C.ink, GIALLO, 50, 24, 3), 0.3);
      g2 += popG(t, A.occhio - 0.35, 490, 190, T(0, 0, "una macchia dietro l'occhio", { f: "Ser", size: 54, anchor: "middle", fill: C.qd }), 0.35);
      o += '<g opacity="' + pp + '">' + g2 + '</g>';
    }
    // da dove vengono: sud degli Stati Uniti → Roma
    var mp = P(t, A.vengono - 0.45, 0.3);
    if (mp > 0) {
      var g3 = '<rect width="' + CW + '" height="' + CH + '" fill="#DCE9EE"/>' + QN.retino(CW, CH, 0.05);
      g3 += '<path d="M 0 610 Q 180 560 260 640 Q 300 700 250 900 L 0 900 Z" fill="#E7DDB8" stroke="' + C.ink + '" stroke-width="4"/>';
      g3 += '<path d="M 980 560 Q 800 560 760 640 Q 720 760 800 900 L 980 900 Z" fill="#E7DDB8" stroke="' + C.ink + '" stroke-width="4"/>';
      var ar = P(t, A.vengono + 0.3, 1.7);
      var d = "M 170 620 Q 490 330 830 610";
      g3 += '<path d="' + d + '" fill="none" stroke="' + C.ink + '" stroke-width="5" stroke-dasharray="18 14" opacity="' + clamp(P(t, A.vengono - 0.2, 0.3)) + '"/>';
      var bx = lerp(170, 830, eo(ar)), by = 620 - Math.sin(eo(ar) * Math.PI) * 145 - eo(ar) * 10;
      g3 += tartaruga(bx, by - 30, 0.6, 1, ROSSO);
      g3 += '<circle cx="170" cy="640" r="14" fill="' + ROSSO + '" stroke="' + C.ink + '" stroke-width="4"/><circle cx="830" cy="630" r="14" fill="' + ROSSO + '" stroke="' + C.ink + '" stroke-width="4"/>';
      g3 += popG(t, A.vengono - 0.2, 250, 760, tag("SUD DEGLI STATI UNITI", C.card, C.q, 40, 36, -3), 0.35);
      g3 += popG(t, A.stati + 0.35, 800, 760, tag("ROMA", C.card, C.acc, 48, 24, 3), 0.35);
      o += '<g opacity="' + mp + '">' + g3 + '</g>';
    }
    return o;
  };

  // vaschetta con l'isolotto di plastica e la palmetta
  function vaschetta(x, y, s, isola) {
    var r = '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')">';
    r += '<ellipse cx="0" cy="-40" rx="200" ry="44" fill="' + PLAST + '" stroke="' + C.ink + '" stroke-width="5"/>';
    r += '<path d="M -200 -40 L -170 50 Q 0 92 170 50 L 200 -40 Q 0 4 -200 -40 Z" fill="' + PLAST + '" stroke="' + C.ink + '" stroke-width="5" stroke-linejoin="round"/>';
    r += '<ellipse cx="0" cy="-34" rx="176" ry="32" fill="#9FD0DA" opacity=".9"/>';
    if (isola > 0) {
      r += '<g opacity="' + isola + '"><path d="M 30 -34 Q 70 -78 130 -40 Q 90 -22 30 -34 Z" fill="#E0B86A" stroke="' + C.ink + '" stroke-width="4"/>';
      r += '<path d="M 86 -56 Q 80 -110 94 -140" fill="none" stroke="' + FUSTO + '" stroke-width="7" stroke-linecap="round"/>';
      r += '<path d="M 94 -140 Q 60 -150 44 -124 M 94 -140 Q 130 -156 146 -128 M 94 -140 Q 92 -176 70 -186 M 94 -140 Q 116 -178 138 -176" fill="none" stroke="' + PALMA + '" stroke-width="10" stroke-linecap="round"/></g>';
    }
    return r + '</g>';
  }
  function righello(x, y, w) {
    var r = '<g transform="translate(' + x + ',' + y + ')"><rect x="0" y="0" width="' + w + '" height="40" fill="#F2DE8A" stroke="' + C.ink + '" stroke-width="4"/>';
    for (var i = 0; i <= 10; i++) r += '<line x1="' + (10 + i * (w - 20) / 10) + '" y1="0" x2="' + (10 + i * (w - 20) / 10) + '" y2="' + (i % 5 ? 14 : 24) + '" stroke="' + C.ink + '" stroke-width="3"/>';
    return r + '</g>';
  }

  // ---------- 3 · ANNI '90: la vaschetta, la crescita, il parco ----------
  QN.scene.storia = function (t) {
    var o = QN.sfondoEpoca(t, false);
    o += QN.timbroSbatte(t, A.novanta - 0.1, "ANNI", "", "'90", C.qd);
    var vs = 1 - P(t, A.parco - 0.5, 0.4);
    var v = popT(t, A.negozi - 0.2, 0.45);
    if (v.o > 0 && vs > 0) {
      var g = '<g transform="translate(490,560) scale(' + v.s + ')">' + vaschetta(0, 0, 1.25, eo(P(t, A.isolotto - 0.2, 0.4))) + '</g>';
      // la tartarughina, poi cresce
      var cr = eo(P(t, A.crescono - 0.1, 1.2));
      var tp = popT(t, A.piccolissime - 0.3, 0.4);
      if (tp.o > 0) g += '<g opacity="' + tp.o + '">' + tartaruga(lerp(400, 470, cr), lerp(505, 470, cr), lerp(0.42, 1.7, cr) * tp.s, 1, ROSSO) + '</g>';
      var rg = P(t, A.centimetri - 0.4, 0.3) * (1 - P(t, A.crescono - 0.4, 0.3));
      if (rg > 0) g += '<g opacity="' + rg + '">' + righello(330, 650, 300) + '</g>';
      o += '<g opacity="' + vs + '">' + g + '</g>';
      var t1 = 1 - P(t, A.centimetri - 0.45, 0.3);
      if (t1 > 0) o += '<g opacity="' + t1 + '">' + popG(t, A.negozi - 0.1, 440, 240, tag("IN NEGOZIO", C.card, C.q, 52, 24, -3), 0.35) + '</g>';
      var t2 = 1 - P(t, A.crescono - 0.45, 0.3);
      if (t2 > 0) o += '<g opacity="' + t2 + '">' + popG(t, A.centimetri - 0.3, 440, 240, tag("POCHI CENTIMETRI", C.card, C.ink, 52, 30, 2), 0.35) + '</g>';
      o += '<g opacity="' + vs + '">' + popG(t, A.fretta - 0.2, 440, 240, tag("CRESCONO IN FRETTA", C.card, C.acc, 52, 34, -3), 0.35) + '</g>';
    }
    // il parco: la tartaruga lasciata nel laghetto
    var pk = P(t, A.parco - 0.5, 0.4);
    if (pk > 0) {
      var g2 = '<g opacity="' + pk + '"><ellipse cx="560" cy="640" rx="330" ry="110" fill="' + ACQUA + '" stroke="' + C.ink + '" stroke-width="5"/>';
      for (var i = 0; i < 4; i++) g2 += '<path d="M ' + (360 + i * 110) + ' ' + (620 + (i % 2) * 40) + ' q 20 -8 40 0 t 40 0" fill="none" stroke="' + ACQUA2 + '" stroke-width="4" stroke-linecap="round"/>';
      [[120, 0.75], [880, 0.7]].forEach(function (p) { g2 += pino(p[0], 520, p[1]); });
      var wk = eo(P(t, A.lasciano - 0.6, 1.0));
      g2 += tartaruga(lerp(200, 520, wk), lerp(470, 610, wk), 1.2, 1, ROSSO);
      g2 += '</g>';
      o += g2;
      o += popG(t, A.lasciano - 0.2, 490, 830, tag("LASCIATE AL PARCO", C.card, PINO2, 52, 30, 2), 0.35);
    }
    return o;
  };

  // ---------- 4 · IL DETTAGLIO: 1997 stop alla rossa, arriva la gialla; 2016 lista europea ----------
  QN.scene.dettaglio = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.past + '"/>' + QN.retino(CW, CH, 0.06);
    var a1 = 1 - P(t, A.y1997 - 0.6, 0.3);
    if (a1 > 0) o += '<g opacity="' + a1 + '">' + popG(t, A.dett + 0.05, 490, 450, tag("IL DETTAGLIO", C.card, C.acc, 64, 28, -4), 0.35) + '</g>';
    var parte1 = 1 - P(t, A.y2016 - 0.6, 0.4);
    if (parte1 > 0) {
      var g = "";
      o += '<g opacity="' + parte1 + '">' + QN.timbroSbatte(t, A.y1997 - 0.1, "", "", "1997", C.qd) + '</g>';
      // le stelle dell'Unione Europea
      var ue = popT(t, A.unione - 0.3, 0.4);
      if (ue.o > 0) {
        g += '<g opacity="' + ue.o + '" transform="translate(150,150) scale(' + ue.s + ')"><circle r="86" fill="#2D4E9B" stroke="' + C.ink + '" stroke-width="5"/>';
        for (var i = 0; i < 12; i++) { var an = i / 12 * Math.PI * 2; g += '<circle cx="' + (Math.cos(an) * 56) + '" cy="' + (Math.sin(an) * 56) + '" r="8" fill="#F2C94C"/>'; }
        g += '</g>';
      }
      // la rossa: vietata
      var rr = popT(t, A.vieta - 0.3, 0.4);
      var esce = eo(P(t, A.commercio - 0.3, 0.6));
      if (rr.o > 0) {
        g += '<g opacity="' + (rr.o * (1 - 0.55 * esce)) + '">' + testa(260, 520, 0.95 * rr.s, ROSSO, 0) + '</g>';
        var x = P(t, A.importare + 0.1, 0.3);
        if (x > 0) g += '<g opacity="' + x + '"><line x1="120" y1="400" x2="400" y2="660" stroke="' + ROSSO + '" stroke-width="16" stroke-linecap="round"/><line x1="400" y1="400" x2="120" y2="660" stroke="' + ROSSO + '" stroke-width="16" stroke-linecap="round"/></g>';
      }
      g += popG(t, A.rossa2 - 0.2, 260, 770, tag("STOP ALLA ROSSA", C.card, ROSSO, 46, 34, -3), 0.35);
      // la gialla entra al suo posto
      var gl = P(t, A.commercio - 0.2, 0.6);
      if (gl > 0) g += '<g opacity="' + clamp(gl * 3) + '">' + testa(lerp(1100, 720, eo(gl)), 520, 0.95, GIALLO, 0) + '</g>';
      g += popG(t, A.gialla2 - 0.2, 720, 770, tag("ARRIVA LA GIALLA", C.ink, GIALLO, 46, 34, 3), 0.35);
      o += '<g opacity="' + parte1 + '">' + g + '</g>';
    }
    // 2016: specie invasiva, tre divieti
    var p2 = P(t, A.y2016 - 0.5, 0.4);
    if (p2 > 0) {
      o += QN.timbroSbatte(t, A.y2016 - 0.1, "", "", "2016", C.acc);
      var tg = 1 - P(t, A.vendere - 0.5, 0.3);
      if (tg > 0) o += '<g opacity="' + tg + '">' + popG(t, A.specie - 0.3, 490, 230, T(0, 0, "lista europea", { f: "Ser", size: 56, anchor: "middle", fill: C.qd }), 0.35) +
        popG(t, A.invasive - 0.3, 490, 330, tag("SPECIE INVASIVA", C.card, C.acc, 60, 40, -3), 0.35) + '</g>';
      var tg2 = P(t, A.vendere - 0.5, 0.3);
      if (tg2 > 0) o += '<g opacity="' + tg2 + '">' + T(490, 300, "VIETATO", { size: 72, anchor: "middle", ls: 2 }) + '</g>';
      var ic1 = '<path d="M -40 -30 L 30 -30 L 50 0 L 30 30 L -40 30 Z" fill="#F2DE8A" stroke="' + C.ink + '" stroke-width="4"/><circle cx="26" cy="0" r="7" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="3"/>';
      var ic2 = tartaruga(-8, 18, 0.42, 1, ROSSO) + tartaruga(20, 44, 0.32, -1, GIALLO);
      var ic3 = '<path d="M -50 20 q 16 -8 32 0 t 32 0 t 32 0" fill="none" stroke="' + ACQUA2 + '" stroke-width="6" stroke-linecap="round"/><path d="M 0 -50 L 0 6 M -18 -14 L 0 6 L 18 -14" fill="none" stroke="' + C.ink + '" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>';
      o += divieto(190, 520, popT(t, A.vendere - 0.25, 0.4), ic1) + divieto(490, 520, popT(t, A.allevare - 0.25, 0.4), ic2) + divieto(790, 520, popT(t, A.liberare - 0.25, 0.4), ic3);
      o += popG(t, A.vendere - 0.15, 190, 690, T(0, 0, "vendere", { f: "Ser", size: 46, anchor: "middle", fill: C.ink }), 0.3);
      o += popG(t, A.allevare - 0.15, 490, 690, T(0, 0, "allevare", { f: "Ser", size: 46, anchor: "middle", fill: C.ink }), 0.3);
      o += popG(t, A.liberare - 0.15, 790, 690, T(0, 0, "liberare", { f: "Ser", size: 46, anchor: "middle", fill: C.ink }), 0.3);
    }
    return o;
  };

  // ---------- 5 · OGGI: nei laghi di Roma, la palustre perde cibo e spazio ----------
  QN.scene.oggi = function (t) {
    var o = lago(t, 470, 700);
    var sp = eo(P(t, A.spazio - 0.2, 0.8));
    for (var i = 0; i < 3; i++) {
      var p = popT(t, A.fino - 0.1 + i * 0.3, 0.4);
      if (p.o > 0) o += '<g opacity="' + p.o + '">' + tartaruga(lerp(250, 300, sp) + i * 150, 652 - (i % 2) * 8, 0.9 * p.s, 1, i % 2 ? GIALLO : ROSSO) + '</g>';
    }
    // la nostra tartaruga palustre, spinta in acqua
    var pl = popT(t, A.cibo - 0.6, 0.45);
    if (pl.o > 0) o += '<g opacity="' + pl.o + '">' + tartaruga(lerp(740, 800, sp), lerp(650, 760, sp), 0.75 * pl.s, -1, null, true) + '</g>';
    // il cibo che passa alle americane
    var cb = P(t, A.cibo - 0.1, 0.8);
    if (cb > 0 && cb < 1) o += '<g opacity="' + clamp((1 - cb) * 4) + '" transform="translate(' + lerp(720, 520, eo(cb)) + ',' + (600 - Math.sin(cb * Math.PI) * 120) + ')"><ellipse rx="22" ry="10" fill="#E08A3C" stroke="' + C.ink + '" stroke-width="3"/><path d="M -20 0 L -34 -10 L -34 10 Z" fill="#E08A3C" stroke="' + C.ink + '" stroke-width="3"/></g>';
    var t1 = 1 - P(t, A.cibo - 0.5, 0.3);
    if (t1 > 0) o += '<g opacity="' + t1 + '">' + popG(t, A.laghi - 0.2, 490, 170, tag("NEI LAGHI DI ROMA", C.card, PINO2, 56, 34, -3), 0.35) + '</g>';
    o += popG(t, A.cibo - 0.25, 490, 170, T(0, 0, "meno cibo, meno spazio", { f: "Ser", size: 56, anchor: "middle", fill: C.qd }), 0.35);
    o += popG(t, A.palustre - 0.5, 490, 840, tag("ALLA TARTARUGA PALUSTRE", C.card, PALU, 44, 46, 2), 0.35);
    return o;
  };

  // ---------- 6 · RISPOSTA ----------
  QN.scene.risposta = function (t) {
    var o = '<rect width="' + CW + '" height="430" fill="' + SKY + '"/><rect y="330" width="' + CW + '" height="100" fill="' + ACQUA + '"/>';
    [[120, 0.62], [470, 0.7], [840, 0.64]].forEach(function (p) { o += pino(p[0], 320, p[1]); });
    o += '<path d="M 300 380 Q 330 330 480 326 Q 640 324 680 370 Q 690 400 660 410 L 320 410 Z" fill="' + SASSO + '" stroke="' + C.ink + '" stroke-width="4"/>';
    o += tartaruga(410, 340, 0.6, 1, ROSSO) + tartaruga(560, 336, 0.6, -1, GIALLO);
    o += '<rect y="430" width="' + CW + '" height="470" fill="' + C.card + '" opacity=".97"/><line x1="0" y1="430" x2="' + CW + '" y2="430" stroke="' + C.ink + '" stroke-width="5"/>';
    o += popG(t, A.risp - 0.05, 490, 545, QN.marchio(0, 0, 100, { anchor: "middle", maxW: 880 }), 0.35);
    var due = 1 - P(t, A.avete - 0.4, 0.3);
    if (due > 0) o += '<g opacity="' + due + '">' +
      popG(t, A.comprate - 0.3, 490, 680, tag("LE ABBIAMO COMPRATE NOI", C.card, C.q, 46, 48, -2), 0.35) +
      popG(t, A.abbandonate - 0.3, 490, 800, tag("E POI ABBANDONATE", C.card, C.acc, 46, 40, 2), 0.35) + '</g>';
    o += popG(t, A.avete - 0.3, 490, 690, T(0, 0, "se ne avete una", { f: "Ser", size: 56, anchor: "middle", fill: C.qd }), 0.35);
    o += popG(t, A.liberatela - 0.4, 490, 805, T(0, 0, "NON LIBERATELA", { size: 70, anchor: "middle", ls: 1 }), 0.35);
    return o;
  };
})();
