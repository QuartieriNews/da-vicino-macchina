/* ==========================================================================
   "Perché la biblioteca?" n.8 · MONTEVERDE — la biblioteca degli alberi della FAO a Villa Pamphilj
   Cartolina 980 × 900 px, t = secondi del video.
   ========================================================================== */
(function () {
  "use strict";
  var C = QN.C, A = QN.A, CW = QN.CW, CH = QN.CH;
  var clamp = QN.clamp, lerp = QN.lerp, P = QN.P, eo = QN.eo, eio = QN.eio;
  var T = QN.T, G = QN.G, popT = QN.popT, popG = QN.popG, tag = QN.tag;
  function popF(t, a, cx, cy, inner, d, rot, fine) { var f = 1 - P(t, fine, 0.3); if (f <= 0) return ""; return '<g opacity="' + f + '">' + popG(t, a, cx, cy, inner, d, rot) + "</g>"; }

  QN.periodo = function (t) {
    if (t >= A.y2023 - 0.3 && t < A.dett) return { testo: "2023", colore: C.qd };
    if (t >= A.y2024 - 0.3 && t < A.risp) return { testo: "DAL 2024", colore: C.qd };
    return { testo: "OGGI", colore: C.tree2 };
  };

  var SKY = "#DCE6EE", VIALE = "#E9DDC2", LEGNO = "#9C6B43", LEGNO2 = "#C79A6B", TRONCO = "#7A5A3A", CREMA = "#FBF3E0";
  var LOTTO = "#D3E0B5", GLOBO = "#7FB3D1";
  var AREE = [
    { n: "NORD AMERICA", a: "nord", x: 220, y: 330, col: "#4FA3A5" },
    { n: "AMERICA LATINA", a: "latina", x: 290, y: 610, col: "#7FB069" },
    { n: "EUROPA", a: "europa", x: 500, y: 300, col: "#6F95C9" },
    { n: "AFRICA", a: "africa", x: 500, y: 590, col: "#E3A857" },
    { n: "VICINO ORIENTE", a: "oriente", x: 650, y: 440, col: "#C98BB9" },
    { n: "ASIA", a: "asia", x: 780, y: 330, col: "#D96C5A" },
    { n: "PACIFICO", a: "pacifico", x: 810, y: 630, col: "#E6C84F" }
  ];

  // pino domestico: tronco sottile e chioma a ombrello
  function pino(x, y, h, w) {
    return '<path d="M ' + x + " " + y + " Q " + (x - 14) + " " + (y - h * 0.5) + " " + (x + w * 0.1) + " " + (y - h) + '" fill="none" stroke="#6B4A32" stroke-width="10" stroke-linecap="round"/>' +
      '<ellipse cx="' + (x + w * 0.1) + '" cy="' + (y - h) + '" rx="' + w + '" ry="' + w * 0.32 + '" fill="' + C.tree2 + '" stroke="' + C.ink + '" stroke-width="3"/>' +
      '<ellipse cx="' + (x + w * 0.02) + '" cy="' + (y - h - w * 0.1) + '" rx="' + w * 0.7 + '" ry="' + w * 0.16 + '" fill="' + C.tree + '"/>';
  }
  // alberello giovane con il paletto
  function alberello(x, y, k, col) {
    if (k <= 0) return "";
    return '<g transform="translate(' + x + "," + y + ") scale(" + k + ')"><line x1="12" y1="0" x2="12" y2="-74" stroke="#B08A5A" stroke-width="4"/><line x1="0" y1="0" x2="0" y2="-62" stroke="' + TRONCO + '" stroke-width="7" stroke-linecap="round"/><line x1="0" y1="-40" x2="12" y2="-40" stroke="#B08A5A" stroke-width="3"/>' +
      '<circle cx="0" cy="-80" r="30" fill="' + col + '" stroke="' + C.ink + '" stroke-width="3"/><circle cx="-9" cy="-89" r="11" fill="#FFFFFF" opacity=".22"/></g>';
  }
  // persona stilizzata (piedi in x,y)
  function persona(x, y, col, k, fascia) {
    var o = '<g transform="translate(' + x + "," + y + ") scale(" + (k || 1) + ')"><path d="M -48 0 L -40 -112 Q 0 -132 40 -112 L 48 0 Z" fill="' + col + '" stroke="' + C.ink + '" stroke-width="4"/>';
    if (fascia) o += '<path d="M -36 -112 L 40 -30 L 46 -46 L -24 -120 Z" fill="#3C8D4F"/><path d="M -30 -116 L 43 -38" stroke="#FFFFFF" stroke-width="7"/><path d="M -22 -122 L 46 -48" stroke="#C8423A" stroke-width="6"/>';
    return o + '<circle cx="0" cy="-152" r="34" fill="#E8C3A0" stroke="' + C.ink + '" stroke-width="4"/></g>';
  }
  // fiorellino
  function fiore(x, y, col, k) {
    if (k <= 0) return "";
    var o = '<g transform="translate(' + x + "," + y + ") scale(" + k + ')">';
    for (var i = 0; i < 5; i++) { var an = (i * 72 * Math.PI) / 180; o += '<circle cx="' + Math.cos(an) * 8 + '" cy="' + Math.sin(an) * 8 + '" r="6.5" fill="' + col + '" stroke="' + C.ink + '" stroke-width="1.5"/>'; }
    return o + '<circle r="5" fill="#F2C94C" stroke="' + C.ink + '" stroke-width="1.5"/></g>';
  }
  // codice QR disegnato (fisso, 9 × 9)
  var QR = ["111111101", "100000101", "101110100", "101110111", "100000010", "111111101", "000101100", "110110011", "101011101"];
  function qr(cx, cy, cell) {
    var n = QR.length, o = '<rect x="' + (cx - (n * cell) / 2 - cell * 0.6) + '" y="' + (cy - (n * cell) / 2 - cell * 0.6) + '" width="' + (n * cell + cell * 1.2) + '" height="' + (n * cell + cell * 1.2) + '" fill="#FFFFFF"/>';
    for (var r = 0; r < n; r++) for (var c = 0; c < n; c++) if (QR[r][c] === "1") o += '<rect x="' + (cx - (n * cell) / 2 + c * cell) + '" y="' + (cy - (n * cell) / 2 + r * cell) + '" width="' + cell + '" height="' + cell + '" fill="' + C.ink + '"/>';
    return o;
  }
  // mappamondo
  function globo(r) {
    var id = "m8globo" + Math.round(r);
    var m = function (cx, cy, rx, ry, rot, col) { return '<ellipse cx="' + cx * r + '" cy="' + cy * r + '" rx="' + rx * r + '" ry="' + ry * r + '" transform="rotate(' + rot + " " + cx * r + " " + cy * r + ')" fill="' + col + '"/>'; };
    var terre = m(-0.5, -0.38, 0.26, 0.17, -20, "#7FB069") + m(-0.36, -0.12, 0.12, 0.14, 0, "#7FB069") + m(-0.3, 0.32, 0.13, 0.3, 15, "#7FB069") +
      m(0.12, -0.42, 0.16, 0.11, 10, "#6F95C9") + m(0.16, 0.14, 0.19, 0.3, -10, "#E3A857") + m(0.5, -0.28, 0.3, 0.2, 5, "#D96C5A") + m(0.62, 0.42, 0.14, 0.09, 0, "#E6C84F");
    return '<clipPath id="' + id + '"><circle r="' + r + '"/></clipPath><circle r="' + r + '" fill="' + GLOBO + '"/>' +
      '<g clip-path="url(#' + id + ')">' + terre + '<ellipse rx="' + r * 0.45 + '" ry="' + r + '" fill="none" stroke="' + C.ink + '" stroke-width="2" opacity=".3"/><line x1="' + -r + '" y1="0" x2="' + r + '" y2="0" stroke="' + C.ink + '" stroke-width="2" opacity=".3"/></g>' +
      '<circle r="' + r + '" fill="none" stroke="' + C.ink + '" stroke-width="5"/>';
  }

  // ---------- 1 · GANCIO: una libreria dove i libri mettono le foglie ----------
  var LIBRI_W = [46, 38, 54, 42, 50, 36, 48, 44, 40, 52, 38, 46, 42];
  var LIBRI_H = [92, 80, 98, 84, 90, 96, 78, 94, 86, 100, 82, 88, 90];
  var LIBRI_C = ["#C8503A", "#4F7AA8", "#E3A857", "#6E9654", "#8C5E9E", "#D9C27A", "#3E6E8E", "#B5573A", "#5E8C6A"];
  function libreria(t) {
    var o = '<rect x="150" y="380" width="680" height="520" fill="' + LEGNO + '" stroke="' + C.ink + '" stroke-width="6"/><rect x="172" y="396" width="636" height="504" fill="' + LEGNO2 + '"/>';
    var idx = 0, basi = [540, 700, 860];
    for (var s = 0; s < 3; s++) {
      var x = 180, yb = basi[s], k = s * 5;
      while (true) {
        var w = LIBRI_W[k % LIBRI_W.length], h = LIBRI_H[(k + s * 3) % LIBRI_H.length], col = LIBRI_C[(k + s) % LIBRI_C.length];
        if (x + w > 800) break;
        o += '<rect x="' + x + '" y="' + (yb - h) + '" width="' + w + '" height="' + h + '" fill="' + col + '" stroke="' + C.ink + '" stroke-width="3"/><line x1="' + (x + 8) + '" y1="' + (yb - h + 16) + '" x2="' + (x + w - 8) + '" y2="' + (yb - h + 16) + '" stroke="' + CREMA + '" stroke-width="3" opacity=".7"/>';
        var g = popT(t, A.alberi1 - 0.35 + idx * 0.022, 0.4);
        if (g.o > 0) {
          var r = Math.min(w * 0.5, 26), cx = x + w / 2;
          o += '<g opacity="' + g.o + '" transform="translate(' + cx + "," + (yb - h) + ") scale(" + g.s + ')"><line x1="0" y1="0" x2="0" y2="' + -r * 0.8 + '" stroke="' + TRONCO + '" stroke-width="5"/><circle cx="0" cy="' + (-r * 0.8) + '" r="' + r + '" fill="' + (idx % 3 === 0 ? C.tree2 : idx % 3 === 1 ? C.tree : "#8DB06E") + '" stroke="' + C.ink + '" stroke-width="3"/></g>';
        }
        x += w + 4; k++; idx++;
      }
      o += '<rect x="160" y="' + yb + '" width="660" height="16" fill="#7E5434" stroke="' + C.ink + '" stroke-width="3"/>';
    }
    return o;
  }
  QN.scene.gancio = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.lawn + '"/>';
    o += libreria(t);
    var l1 = popT(t, -1, 0.35), l2 = popT(t, A.bibl1 - 0.35, 0.35), l3 = popT(t, A.alberi1 - 0.25, 0.4);
    var th = lerp(lerp(118, 200, eo(P(t, A.bibl1 - 0.4, 0.3))), 300, eo(P(t, A.alberi1 - 0.3, 0.3)));
    o += '<g transform="translate(40,40) rotate(-2)">' +
      '<rect width="900" height="' + th + '" rx="26" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5" opacity="' + l1.o + '"/>' +
      G(T(36, 88, "PERCHÉ A VILLA PAMPHILJ", { size: 64 }), "", l1.o) +
      G(T(36, 172, "C'È UNA BIBLIOTECA", { size: 66 }), "", l2.o) +
      G(T(36, 272, 'di alberi<tspan fill="' + C.acc + '">?</tspan>', { f: "Ser", size: 84, fill: C.q }), "", l3.o) + "</g>";
    return o;
  };

  // ---------- 2 · LUOGO: il bosco giovane e il cartello ----------
  var SAP = [[470, 640], [570, 600], [660, 650], [760, 610], [860, 660], [520, 750], [625, 780], [730, 735], [835, 795], [920, 730], [420, 830], [905, 850]];
  var SAPC = ["#6E9654", "#8DB06E", "#4F7A3E", "#C98BB9", "#6E9654", "#E3A857", "#4F7A3E", "#8DB06E", "#D96C5A", "#6E9654", "#7FB069", "#4F7A3E"];
  QN.scene.luogo = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + SKY + '"/>';
    o += '<path d="M 0 380 Q 490 340 980 380 L 980 900 L 0 900 Z" fill="' + C.lawn + '"/>';
    o += '<path d="M 300 900 Q 330 640 250 390" fill="none" stroke="' + VIALE + '" stroke-width="54" stroke-linecap="round"/>';
    o += pino(70, 420, 170, 95) + pino(200, 400, 130, 70) + pino(880, 430, 170, 100) + pino(720, 395, 120, 70);
    // il Giardino dei Giusti: siepe e pietre
    var gq = popT(t, A.giardino - 0.25, 0.4);
    o += '<rect x="40" y="610" width="250" height="44" rx="20" fill="' + C.tree2 + '" stroke="' + C.ink + '" stroke-width="3"/>';
    if (gq.o > 0) o += '<g opacity="' + gq.o + '" transform="translate(165,700) scale(' + gq.s + ')"><rect x="-90" y="-46" width="44" height="60" rx="8" fill="#CFCAC0" stroke="' + C.ink + '" stroke-width="3"/><rect x="-26" y="-60" width="52" height="74" rx="8" fill="#DAD5CB" stroke="' + C.ink + '" stroke-width="3"/><rect x="46" y="-40" width="44" height="54" rx="8" fill="#CFCAC0" stroke="' + C.ink + '" stroke-width="3"/></g>';
    // il bosco giovane
    for (var i = 0; i < SAP.length; i++) o += alberello(SAP[i][0], SAP[i][1], eo(P(t, A.bosco - 0.25 + i * 0.07, 0.5)) * (0.9 + (i % 3) * 0.12), SAPC[i]);
    o += popF(t, A.siamo - 0.1, 360, 140, tag("VILLA PAMPHILJ · MONTEVERDE", C.card, C.qd, 40, 20, -2), 0.4, 0, A.giardino - 0.3);
    o += popF(t, A.giardino - 0.15, 250, 520, tag("GIARDINO DEI GIUSTI", C.card, C.ink, 40, 20, 2), 0.4, 0, A.bosco + 0.4);
    // il cartello col nome strano
    var cq = popT(t, A.strano - 0.25, 0.45);
    if (cq.o > 0) {
      var r1 = P(t, A.bibl2 - 0.2, 0.3), r2 = P(t, A.fiori - 1.15, 0.3), r3 = P(t, A.fiori - 0.3, 0.3);
      var g = '<rect x="-210" y="90" width="22" height="170" fill="' + TRONCO + '" stroke="' + C.ink + '" stroke-width="4"/><rect x="188" y="90" width="22" height="170" fill="' + TRONCO + '" stroke="' + C.ink + '" stroke-width="4"/>' +
        '<rect x="-370" y="-140" width="740" height="250" rx="18" fill="#7A4E2E" stroke="' + C.ink + '" stroke-width="6"/><rect x="-352" y="-122" width="704" height="214" rx="12" fill="none" stroke="' + LEGNO2 + '" stroke-width="4"/>';
      g += G(T(0, -50, "BIBLIOTECA GLOBALE", { size: 58, anchor: "middle", fill: CREMA, ls: 2 }), "", r1);
      g += G(T(0, 16, "DEGLI ALBERI", { size: 52, anchor: "middle", fill: CREMA, ls: 2 }), "", r2);
      g += G(T(0, 78, "E DEI FIORI", { size: 52, anchor: "middle", fill: "#F2C94C", ls: 2 }), "", r3);
      g += fiore(-300, 60, "#E78FB3", r3) + fiore(300, 60, "#C98BB9", r3);
      o += '<g opacity="' + cq.o + '" transform="translate(490,370) rotate(-1.5) scale(' + cq.s + ')">' + g + "</g>";
    }
    return o;
  };

  // ---------- 3 · PASSATO: il lancio del 2023 e i primi alberi ----------
  var LX = 265, LY = 390;
  QN.scene.passato = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="#F3EEE2"/>';
    var via = 1 - P(t, A.ettari - 0.45, 0.3);
    if (via > 0) {
      var s = '<rect y="640" width="' + CW + '" height="260" fill="' + C.lawn + '"/>';
      var p1 = popT(t, A.direttore - 0.2, 0.4), p2 = popT(t, A.sindaco - 0.2, 0.4);
      if (p1.o > 0) s += '<g opacity="' + p1.o + '" transform="translate(270,660) scale(' + p1.s + ') translate(-270,-660)">' + persona(270, 660, "#5B8FC9", 1.25) + "</g>";
      if (p2.o > 0) s += '<g opacity="' + p2.o + '" transform="translate(710,660) scale(' + p2.s + ') translate(-710,-660)">' + persona(710, 660, "#3E4A5C", 1.25, true) + "</g>";
      s += alberello(490, 690, eo(P(t, A.progetto - 0.25, 0.6)) * 1.9, C.tree);
      s += popG(t, A.direttore - 0.05, 270, 770, tag("DIRETTORE FAO", C.card, "#4A78AE", 44, 20, -2), 0.4);
      s += popG(t, A.sindaco - 0.05, 710, 770, tag("SINDACO DI ROMA", C.card, C.qd, 44, 20, 2), 0.4);
      o += G(s, "", via);
    }
    // il lotto di 2,5 ettari
    var lq = P(t, A.ettari - 0.3, 0.5);
    if (lq > 0) {
      var e = eo(lq), s2 = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.lawn + '"/>';
      s2 += pino(70, 430, 120, 70) + pino(910, 430, 120, 70) + pino(80, 880, 130, 70) + pino(905, 880, 130, 70);
      s2 += '<g transform="translate(490,560) scale(' + lerp(0.7, 1, e) + ') translate(-490,-560)"><rect x="230" y="350" width="520" height="420" rx="30" fill="' + LOTTO + '" stroke="' + C.ink + '" stroke-width="5" stroke-dasharray="20 12"/></g>';
      // il mondo intero, in piccolo
      var gl = popT(t, A.mondo1 - 0.2, 0.4), gv = 1 - P(t, A.primi - 0.2, 0.3);
      if (gl.o > 0 && gv > 0) s2 += '<g opacity="' + gl.o * gv + '" transform="translate(490,560) scale(' + gl.s * lerp(1, 0.4, 1 - gv) + ')">' + globo(90) + "</g>";
      // 85 alberi
      for (var i = 0; i < 85; i++) {
        var a = popT(t, A.primi - 0.1 + i * 0.014, 0.25);
        if (a.o <= 0) continue;
        var x = LX + (i % 10) * 50, y = LY + Math.floor(i / 10) * 44;
        s2 += '<g opacity="' + a.o + '" transform="translate(' + x + "," + y + ") scale(" + a.s + ')"><circle r="17" fill="' + (i % 4 === 0 ? C.tree2 : i % 4 === 1 ? C.tree : i % 4 === 2 ? "#8DB06E" : "#5E8C4A") + '" stroke="' + C.ink + '" stroke-width="2.5"/></g>';
      }
      // 15 piante fiorite
      var FC = ["#E78FB3", "#F2C94C", "#C98BB9", "#E8843A", "#FBF7EE"];
      for (var j = 0; j < 15; j++) {
        var f = popT(t, A.quindici - 0.2 + j * 0.04, 0.3);
        s2 += fiore(LX + 25 + (j % 5) * 100, LY + 22 + Math.floor(j / 5) * 132, FC[j % 5], f.o > 0 ? f.s : 0);
      }
      o += G(s2, "", e);
      o += popF(t, A.ettari - 0.15, 490, 290, tag("2,5 ETTARI", C.card, C.tree2, 52, 22, -2), 0.4, 0, A.ottantacinque - 0.3);
      o += popG(t, A.ottantacinque - 0.15, 320, 835, tag("85 ALBERI", C.card, C.tree2, 52, 22, -3), 0.4);
      o += popG(t, A.quindici - 0.15, 670, 835, tag("15 PIANTE", C.card, "#C8508A", 52, 22, 2), 0.4);
    }
    o += G(QN.timbroSbatte(t, A.y2023 - 0.1, "3", "LUG", "2023", C.acc), "", 1 - P(t, A.ottobre - 0.45, 0.3));
    o += QN.timbroSbatte(t, A.ottobre - 0.1, "16", "OTT", "2023", C.qd);
    return o;
  };

  // ---------- 4 · IL DETTAGLIO: sette aree, come su una mappa ----------
  QN.scene.dettaglio = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.lawn + '"/>';
    o += '<rect x="40" y="180" width="900" height="600" rx="40" fill="' + LOTTO + '" stroke="' + C.ink + '" stroke-width="5" stroke-dasharray="20 12"/>';
    // reticolo della mappa
    var mg = eo(P(t, A.mappa - 0.2, 0.5));
    if (mg > 0) {
      var rg = "";
      for (var x = 140; x < 940; x += 120) rg += '<line x1="' + x + '" y1="190" x2="' + x + '" y2="770" stroke="' + C.ink + '" stroke-width="2" stroke-dasharray="6 10"/>';
      for (var y = 260; y < 780; y += 120) rg += '<line x1="50" y1="' + y + '" x2="930" y2="' + y + '" stroke="' + C.ink + '" stroke-width="2" stroke-dasharray="6 10"/>';
      o += G(rg, "", mg * 0.22);
      var rosa = '<circle r="44" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="4"/><path d="M 0 -40 L 10 0 L 0 40 L -10 0 Z" fill="' + C.acc + '" stroke="' + C.ink + '" stroke-width="2"/><path d="M -40 0 L 0 -10 L 40 0 L 0 10 Z" fill="' + C.ink + '" opacity=".6"/>' + T(0, -54, "N", { size: 36, anchor: "middle", weight: 700 });
      o += popG(t, A.mappa - 0.2, 110, 850, rosa, 0.4);
    }
    // le sette aree
    for (var i = 0; i < AREE.length; i++) {
      var a = AREE[i], q = popT(t, A.sette - 0.2 + i * 0.08, 0.35), pieno = eo(P(t, A[a.a] - 0.25, 0.3));
      if (q.o <= 0) continue;
      var g = '<ellipse rx="105" ry="85" fill="' + a.col + '" fill-opacity="' + lerp(0, 0.55, pieno) + '" stroke="' + (pieno > 0 ? a.col : C.ink) + '" stroke-width="5" stroke-dasharray="' + (pieno > 0.5 ? "none" : "12 9") + '"/>';
      for (var k = 0; k < 3; k++) {
        var tk = popT(t, A[a.a] - 0.1 + k * 0.08, 0.3);
        if (tk.o > 0) g += '<g opacity="' + tk.o + '" transform="translate(' + [-48, 6, 52][k] + "," + [12, -26, 20][k] + ") scale(" + tk.s + ')"><circle r="22" fill="' + [C.tree2, C.tree, "#5E8C4A"][k] + '" stroke="' + C.ink + '" stroke-width="3"/></g>';
      }
      o += '<g opacity="' + q.o + '" transform="translate(' + a.x + "," + a.y + ") scale(" + q.s + ')">' + g + "</g>";
    }
    // il giro del mondo a piedi
    var u = eio(P(t, A.passi - 0.35, 2.1));
    if (u > 0) {
      var ord = [0, 1, 3, 2, 4, 5, 6], pts = ord.map(function (n) { return [AREE[n].x, AREE[n].y + 50]; });
      var lens = [], tot = 0;
      for (var s = 1; s < pts.length; s++) { var l = Math.hypot(pts[s][0] - pts[s - 1][0], pts[s][1] - pts[s - 1][1]); lens.push(l); tot += l; }
      var dist = u * tot, d = "M " + pts[0][0] + " " + pts[0][1], pos = pts[0];
      for (var s2 = 1; s2 < pts.length; s2++) {
        var l2 = lens[s2 - 1];
        if (dist >= l2) { d += " L " + pts[s2][0] + " " + pts[s2][1]; dist -= l2; pos = pts[s2]; }
        else { var f = dist / l2; pos = [lerp(pts[s2 - 1][0], pts[s2][0], f), lerp(pts[s2 - 1][1], pts[s2][1], f)]; d += " L " + pos[0] + " " + pos[1]; break; }
      }
      o += '<path d="' + d + '" fill="none" stroke="' + C.ink + '" stroke-width="6" stroke-dasharray="2 14" stroke-linecap="round"/>';
      var pas = Math.sin(t * 18) * 6;
      o += '<g transform="translate(' + pos[0] + "," + pos[1] + ')"><line x1="0" y1="-20" x2="' + (-8 + pas) + '" y2="10" stroke="' + C.ink + '" stroke-width="7" stroke-linecap="round"/><line x1="0" y1="-20" x2="' + (8 - pas) + '" y2="10" stroke="' + C.ink + '" stroke-width="7" stroke-linecap="round"/><rect x="-14" y="-58" width="28" height="42" rx="10" fill="' + C.acc + '" stroke="' + C.ink + '" stroke-width="3"/><circle cx="0" cy="-72" r="14" fill="#E8C3A0" stroke="' + C.ink + '" stroke-width="3"/></g>';
    }
    // etichette: una o due alla volta
    o += popF(t, A.dett + 0.1, 250, 100, tag("IL DETTAGLIO", C.card, C.acc, 54, 24, -3), 0.4, -2, A.mappa - 0.3);
    for (var n = 0; n < AREE.length; n++) {
      var ar = AREE[n];
      o += popF(t, A[ar.a] - 0.2, ar.x, ar.y - 4, tag(ar.n, C.card, C.ink, 40, 18, n % 2 ? 2 : -2), 0.35, 0, A[ar.a] + 0.85);
    }
    o += popG(t, A.giro - 0.3, 535, 845, tag("IL GIRO DEL MONDO IN POCHI PASSI", C.card, C.qd, 40, 20, -1), 0.4);
    return o;
  };

  // ---------- 5 · OGGI: il percorso, la targhetta e l'app ----------
  QN.scene.oggi = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + SKY + '"/><path d="M 0 420 Q 490 380 980 420 L 980 900 L 0 900 Z" fill="' + C.lawn + '"/>';
    o += pino(860, 440, 140, 80) + pino(110, 430, 120, 64);
    o += alberello(230, 800, 2.5, "#5E8C4A");
    // la targhetta col codice
    var tq = popT(t, A.oggi + 0.1, 0.45), hi = P(t, A.codice - 0.2, 0.3) * (1 - P(t, A.racconta, 0.4));
    if (tq.o > 0) {
      var g = '<rect x="-10" y="60" width="20" height="200" fill="' + TRONCO + '" stroke="' + C.ink + '" stroke-width="4"/>' +
        '<rect x="-160" y="-110" width="320" height="200" rx="14" fill="#2F5A3A" stroke="' + C.ink + '" stroke-width="5"/>' +
        T(0, -62, "LUMA APICULATA", { size: 34, anchor: "middle", fill: CREMA, ls: 1 }) + qr(0, 12, 10);
      if (hi > 0) g += '<rect x="-62" y="-50" width="124" height="124" rx="8" fill="none" stroke="' + C.acc + '" stroke-width="7" opacity="' + hi * (0.6 + 0.4 * Math.sin(t * 12)) + '"/>';
      o += '<g opacity="' + tq.o + '" transform="translate(440,600) scale(' + tq.s + ')">' + g + "</g>";
    }
    // scuole e famiglie
    var fam = popT(t, A.scuole - 0.2, 0.4), fv = 1 - P(t, A.inquadri - 0.3, 0.3);
    if (fam.o > 0 && fv > 0) o += '<g opacity="' + fam.o * fv + '">' + persona(640, 880, "#C8503A", 0.9 * fam.s) + persona(745, 885, "#E3A857", 0.62 * fam.s) + persona(830, 885, "#4F7AA8", 0.55 * fam.s) + "</g>";
    o += popF(t, A.y2024 - 0.2, 230, 120, tag("DAL 2024", C.card, C.qd, 52, 22, -3), 0.4, 0, A.inquadri - 0.2);
    o += popF(t, A.scuole - 0.2, 400, 235, tag("PER SCUOLE E FAMIGLIE", C.card, C.tree2, 44, 20, 2), 0.4, 0, A.inquadri - 0.2);
    // il telefono
    var ph = eo(P(t, A.inquadri - 0.3, 0.5));
    if (ph > 0) {
      var px = lerp(1180, 745, ph), app = eo(P(t, A.app - 0.2, 0.35));
      var sc = '<rect x="-112" y="-200" width="224" height="400" fill="#DDE8D0"/>';
      // inquadratura del codice
      var cam = 1 - app;
      if (cam > 0) {
        var sl = -60 + ((t * 1.6) % 1) * 120;
        sc += '<g opacity="' + cam + '">' + qr(0, 0, 11) +
          '<path d="M -80 -50 L -80 -80 L -50 -80 M 50 -80 L 80 -80 L 80 -50 M 80 50 L 80 80 L 50 80 M -50 80 L -80 80 L -80 50" fill="none" stroke="' + C.acc + '" stroke-width="6"/>' +
          (t > A.codice - 0.2 ? '<line x1="-76" y1="' + sl + '" x2="76" y2="' + sl + '" stroke="' + C.acc + '" stroke-width="4" opacity=".8"/>' : "") + "</g>";
      }
      if (app > 0) {
        var rac = P(t, A.racconta - 0.2, 1.4);
        sc += '<g opacity="' + app + '"><rect x="-112" y="-200" width="224" height="64" fill="' + C.tree2 + '"/>' + QN.albero(0, -60, 46, 1) +
          '<line x1="0" y1="-14" x2="0" y2="-36" stroke="' + TRONCO + '" stroke-width="8"/>';
        for (var b = 0; b < 4; b++) sc += '<rect x="-84" y="' + (20 + b * 34) + '" width="' + 168 * clamp(rac * 4 - b) * [1, 0.85, 0.95, 0.6][b] + '" height="14" rx="7" fill="#8C8374"/>';
        sc += "</g>";
      }
      o += '<g transform="translate(' + px + ',520) rotate(-6)"><rect x="-130" y="-232" width="260" height="464" rx="36" fill="' + C.ink + '"/><clipPath id="m8schermo"><rect x="-112" y="-200" width="224" height="400" rx="10"/></clipPath><g clip-path="url(#m8schermo)">' + sc + '</g><rect x="-30" y="-220" width="60" height="8" rx="4" fill="#555"/></g>';
    }
    return o;
  };

  // ---------- 6 · LA RISPOSTA: la FAO a Roma, 194 paesi, il mondo in un parco ----------
  QN.scene.risposta = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + SKY + '"/>';
    var pt = eo(P(t, A.piantato - 0.3, 0.7));
    o += '<path d="M 0 720 Q 490 660 980 720 L 980 900 L 0 900 Z" fill="' + C.lawn + '" stroke="' + C.ink + '" stroke-width="4"/>';
    o += popF(t, A.perche2 - 0.2, 470, 130, QN.marchio(0, 0, 80, { anchor: "middle", maxW: 640 }), 0.4, -2, A.fao2 - 0.3);
    // la sede della FAO
    var bq = popT(t, A.fao2 - 0.25, 0.45), bv = 1 - P(t, A.n194 - 0.4, 0.3);
    if (bq.o > 0 && bv > 0) {
      var g = '<rect x="-330" y="-120" width="660" height="250" fill="#E9E1CF" stroke="' + C.ink + '" stroke-width="5"/><rect x="-330" y="-140" width="660" height="24" fill="#D8CDB5" stroke="' + C.ink + '" stroke-width="4"/>';
      for (var r = 0; r < 3; r++) for (var c = 0; c < 11; c++) g += '<rect x="' + (-300 + c * 56) + '" y="' + (-96 + r * 66) + '" width="30" height="40" fill="#9DB4C6" stroke="' + C.ink + '" stroke-width="2"/>';
      g += '<rect x="-50" y="60" width="100" height="70" fill="#7A6A55" stroke="' + C.ink + '" stroke-width="4"/>';
      var sv = Math.sin(t * 4) * 6;
      g += '<line x1="240" y1="-140" x2="240" y2="-300" stroke="' + C.ink + '" stroke-width="6"/><path d="M 243 -298 q 50 ' + (-8 + sv) + " 100 0 l 0 60 q -50 " + (8 - sv) + ' -100 0 Z" fill="#5B92E5" stroke="' + C.ink + '" stroke-width="3"/>';
      o += '<g opacity="' + bq.o * bv + '" transform="translate(490,560) scale(' + bq.s * lerp(0.6, 1, bv) + ')">' + g + "</g>";
      // il cibo: una spiga
      var sp = popT(t, A.cibo - 0.25, 0.4);
      if (sp.o > 0) {
        var sg = '<line x1="0" y1="60" x2="0" y2="-60" stroke="#B08A3A" stroke-width="5"/>';
        for (var k = 0; k < 5; k++) sg += '<ellipse cx="-12" cy="' + (-50 + k * 20) + '" rx="12" ry="7" transform="rotate(-30 -12 ' + (-50 + k * 20) + ')" fill="#E3B857" stroke="' + C.ink + '" stroke-width="2"/><ellipse cx="12" cy="' + (-50 + k * 20) + '" rx="12" ry="7" transform="rotate(30 12 ' + (-50 + k * 20) + ')" fill="#E3B857" stroke="' + C.ink + '" stroke-width="2"/>';
        o += '<g opacity="' + sp.o * bv + '" transform="translate(110,780) scale(' + sp.s + ')">' + sg + "</g>";
      }
    }
    o += popF(t, A.sede - 0.25, 330, 140, tag("LA FAO HA SEDE A ROMA", C.card, "#4A78AE", 46, 22, -2), 0.4, 0, A.n194 - 0.3);
    // il mondo: 194 paesi
    var gq = popT(t, A.n194 - 0.35, 0.45);
    if (gq.o > 0) {
      var gy = lerp(470, 430, pt), gs = lerp(1, 0.78, pt), rv = 1 - P(t, A.piantato - 0.2, 0.4);
      var rc = ["#4FA3A5", "#7FB069", "#6F95C9", "#E3A857", "#C98BB9", "#D96C5A", "#E6C84F"];
      var pal = "";
      if (rv > 0) for (var i = 0; i < 194; i++) {
        var inner = i < 100, nn = inner ? 100 : 94, ii = inner ? i : i - 100, an = (ii / nn) * Math.PI * 2 - Math.PI / 2 + (inner ? 0 : 0.03), rr = inner ? 205 : 240;
        var dq = P(t, A.n194 - 0.2 + i * 0.006, 0.2);
        if (dq > 0) pal += '<circle cx="' + Math.cos(an) * rr + '" cy="' + Math.sin(an) * rr + '" r="' + 5.5 * dq + '" fill="' + rc[i % 7] + '" stroke="' + C.ink + '" stroke-width="1.2"/>';
      }
      var tr = pt > 0 ? '<rect x="-22" y="' + (gs > 0 ? 140 : 0) + '" width="44" height="' + 260 * pt + '" fill="' + TRONCO + '" stroke="' + C.ink + '" stroke-width="4"/>' : "";
      o += '<g opacity="' + gq.o + '" transform="translate(490,' + gy + ") scale(" + gq.s * gs + ')">' + tr + G(pal, "", rv) + globo(150) + "</g>";
    }
    o += popF(t, A.n194 - 0.1, 490, 830, tag("194 PAESI", C.card, C.acc, 58, 24, -2), 0.4, 0, A.piantato - 0.2);
    // gli alberi del mondo intorno
    var ALB = [[150, 700, "#4FA3A5"], [270, 660, "#7FB069"], [380, 640, "#E3A857"], [600, 640, "#6F95C9"], [710, 660, "#D96C5A"], [830, 700, "#C98BB9"]];
    var via0 = 1 - eo(P(t, A.fao2 - 0.45, 0.35));
    for (var a = 0; a < ALB.length; a++) o += alberello(ALB[a][0], ALB[a][1] + 40, Math.max(via0 * eo(P(t, A.risp - 0.1 + a * 0.06, 0.4)), eo(P(t, A.intero - 0.3 + a * 0.08, 0.45))) * 1.15, ALB[a][2]);
    o += popG(t, A.intero - 0.2, 490, 845, tag("IL MONDO INTERO IN UN PARCO", C.card, C.tree2, 44, 20, -1), 0.4);
    return o;
  };
})();
