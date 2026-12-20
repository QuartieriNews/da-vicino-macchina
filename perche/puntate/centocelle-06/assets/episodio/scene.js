/* ==========================================================================
   "Perché il mercato?" n.6 · CENTOCELLE — il mercato di piazza dei Mirti
   Cartolina 980 × 900 px, t = secondi del video.
   ========================================================================== */
(function () {
  "use strict";
  var C = QN.C, A = QN.A, CW = QN.CW, CH = QN.CH;
  var clamp = QN.clamp, lerp = QN.lerp, P = QN.P, eo = QN.eo;
  var T = QN.T, G = QN.G, popT = QN.popT, popG = QN.popG, tag = QN.tag;

  QN.periodo = function (t) {
    if (t >= A.torniamo && t < A.dett) return { testo: "PRIMA", colore: C.qd };
    if (t >= A.dett && t < A.fino) return { testo: "2006", colore: C.qd };
    if (t >= A.fino && t < A.risp) return { testo: "2015", colore: C.qd };
    return { testo: "OGGI", colore: C.tree2 };
  };

  var SKY = "#D7E6EC", LAST = "#D9D2C2", LAST2 = "#C7BEAB", ALB = "#5E8F3E", ALB2 = "#4A7431", FUSTO = "#8A6A4E";
  var TENDA = "#D8432E", TENDA2 = "#F4EDE0", BANCO = "#C9A271", MAPPA = "#EFE6D2", STRADA = "#CFC6B2", TRAM = "#E8B83A", METRO = "#2E9A57";
  var RECINTO = "#E8742E", PALAZZO = "#E3D3B4", PALAZZO2 = "#CDB98F";

  function h(i) { var x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); }

  // bancarella vista di fronte, con la tenda a strisce
  function bancarella(x, y, s, col) {
    var r = '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')">';
    r += '<line x1="-60" y1="0" x2="-60" y2="-110" stroke="' + C.ink + '" stroke-width="5"/><line x1="60" y1="0" x2="60" y2="-110" stroke="' + C.ink + '" stroke-width="5"/>';
    r += '<rect x="-70" y="-50" width="140" height="22" fill="' + BANCO + '" stroke="' + C.ink + '" stroke-width="4"/>';
    for (var i = 0; i < 4; i++) r += '<circle cx="' + (-48 + i * 32) + '" cy="-58" r="11" fill="' + ["#E08A3C", "#8CB84A", "#D8432E", "#E8C23A"][i] + '" stroke="' + C.ink + '" stroke-width="2"/>';
    r += '<path d="M -78 -110 L 78 -110 L 86 -78 L -86 -78 Z" fill="' + TENDA2 + '" stroke="' + C.ink + '" stroke-width="4"/>';
    for (var j = 0; j < 5; j++) r += '<path d="M ' + (-78 + j * 32) + ' -110 L ' + (-62 + j * 32) + ' -110 L ' + (-66 + j * 34.4) + ' -78 L ' + (-86 + j * 34.4) + ' -78 Z" fill="' + (col || TENDA) + '"/>';
    r += '<path d="M -78 -110 L 78 -110 L 86 -78 L -86 -78 Z" fill="none" stroke="' + C.ink + '" stroke-width="4"/>';
    return r + '</g>';
  }
  // bancarella vista dall'alto (per la mappa)
  function banco(x, y, rot, col) {
    return '<g transform="translate(' + x + ',' + y + ') rotate(' + rot + ')"><rect x="-22" y="-13" width="44" height="26" fill="' + TENDA2 + '" stroke="' + C.ink + '" stroke-width="2.5"/>' +
      '<rect x="-22" y="-13" width="11" height="26" fill="' + (col || TENDA) + '"/><rect x="0" y="-13" width="11" height="26" fill="' + (col || TENDA) + '"/></g>';
  }
  function albero(x, y, s) {
    return '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')"><rect x="-7" y="-90" width="14" height="90" fill="' + FUSTO + '" stroke="' + C.ink + '" stroke-width="3"/>' +
      '<circle cx="0" cy="-120" r="56" fill="' + ALB + '" stroke="' + C.ink + '" stroke-width="3"/><circle cx="-20" cy="-134" r="24" fill="' + ALB2 + '" opacity=".6"/></g>';
  }
  function persona(x, y, s, col) {
    return '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')"><circle cx="0" cy="-62" r="12" fill="#E7C4A0" stroke="' + C.ink + '" stroke-width="3"/>' +
      '<path d="M -16 -46 L 16 -46 L 13 -8 L -13 -8 Z" fill="' + col + '" stroke="' + C.ink + '" stroke-width="3"/><path d="M -8 -8 L -9 0 M 8 -8 L 9 0" stroke="' + C.ink + '" stroke-width="5" stroke-linecap="round"/></g>';
  }
  // ingresso della metro C con il cartello M
  function metro(x, y, s) {
    return '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')"><rect x="-90" y="-60" width="180" height="60" fill="#8D8D8D" stroke="' + C.ink + '" stroke-width="4"/>' +
      '<path d="M -70 0 L -70 -48 L 70 -48 L 70 0" fill="#3A3A3A"/><path d="M -60 -14 L 60 -14 M -60 -28 L 60 -28 M -60 -42 L 60 -42" stroke="#6A6A6A" stroke-width="4"/>' +
      '<line x1="110" y1="0" x2="110" y2="-170" stroke="' + C.ink + '" stroke-width="6"/><rect x="80" y="-232" width="60" height="60" rx="8" fill="' + METRO + '" stroke="' + C.ink + '" stroke-width="4"/>' +
      T(110, -186, "M", { size: 44, anchor: "middle", fill: "#fff", weight: 700 }) + '</g>';
  }
  function piazza(t, ombre) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + SKY + '"/>';
    o += '<path d="M 0 560 L 980 560 L 980 900 L 0 900 Z" fill="' + LAST + '"/>';
    for (var i = 0; i < 8; i++) o += '<line x1="0" y1="' + (600 + i * 40) + '" x2="980" y2="' + (600 + i * 40) + '" stroke="' + LAST2 + '" stroke-width="3"/>';
    for (var j = -6; j < 14; j++) o += '<line x1="' + (490 + j * 70 * 0.55) + '" y1="560" x2="' + (490 + j * 70) + '" y2="900" stroke="' + LAST2 + '" stroke-width="3"/>';
    [[70, 0.9], [230, 0.8], [760, 0.85], [920, 0.9]].forEach(function (p) { o += albero(p[0], 570, p[1]); });
    if (ombre > 0) for (var k = 0; k < 5; k++) o += '<g opacity="' + (0.45 * ombre) + '">' + bancarella(170 + k * 160, 760 + (k % 2) * 40, 0.95, k % 2 ? "#3E7CB1" : TENDA) + '</g>';
    return o;
  }

  // ---------- 1 · GANCIO ----------
  QN.scene.gancio = function (t) {
    var o = piazza(t, 0);
    // i banchi che svaniscono
    var sv = 1 - P(t, A.mirti1 - 0.6, 0.8) * 0.65;
    for (var k = 0; k < 5; k++) o += '<g opacity="' + sv + '">' + bancarella(170 + k * 160, 760 + (k % 2) * 40, 0.95, k % 2 ? "#3E7CB1" : TENDA) + '</g>';
    var l1 = popT(t, -1, 0.35), l2 = popT(t, A.mercato1 - 0.3, 0.35), l3 = popT(t, A.mirti1 - 0.55, 0.4);
    var th = lerp(lerp(118, 200, eo(P(t, A.mercato1 - 0.35, 0.3))), 300, eo(P(t, A.mirti1 - 0.6, 0.3)));
    o += '<g transform="translate(40,150) rotate(-2)">' +
      '<rect width="900" height="' + th + '" rx="26" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5" opacity="' + l1.o + '"/>' +
      G(T(36, 88, "PERCHÉ IL MERCATO", { size: 64 }), "", l1.o) +
      G(T(36, 172, "NON STA PIÙ", { size: 64 }), "", l2.o) +
      G(T(36, 268, 'in piazza dei Mirti<tspan fill="' + C.acc + '">?</tspan>', { f: "Ser", size: 64, fill: C.q }), "", l3.o) + "</g>";
    return o;
  };

  // ---------- 2 · LUOGO: piazza dei Mirti oggi, e il mercato di una volta ----------
  QN.scene.luogo = function (t) {
    var om = eo(P(t, A.decenni - 0.2, 0.8));
    var o = piazza(t, om);
    // la metro e le persone (spariscono quando torna il ricordo del mercato)
    var oggi = 1 - om * 0.8;
    var m = popT(t, A.metro1 - 0.4, 0.45);
    if (m.o > 0) o += '<g opacity="' + (m.o * oggi) + '" transform="translate(620,700) scale(' + m.s + ')">' + metro(0, 0, 1.1) + '</g>';
    for (var i = 0; i < 5; i++) {
      var p = popT(t, A.pedonale - 0.3 + i * 0.12, 0.35);
      if (p.o > 0) o += '<g opacity="' + (p.o * oggi) + '">' + persona(120 + i * 95 + (i % 2) * 20, 780 + (i % 3) * 30, 1.1 * p.s, ["#3E7CB1", "#D8432E", "#8CB84A", "#E8C23A", "#7A5BA8"][i]) + '</g>';
    }
    var a = 1 - P(t, A.pedonale - 0.45, 0.3);
    if (a > 0) o += '<g opacity="' + a + '">' + popG(t, A.siamo + 0.1, 490, 150, tag("PIAZZA DEI MIRTI", C.card, C.q, 56, 34, -3), 0.35) +
      popG(t, A.cuore - 0.2, 490, 260, T(0, 0, "il cuore di Centocelle", { f: "Ser", size: 56, anchor: "middle", fill: C.qd }), 0.35) + '</g>';
    var b = 1 - P(t, A.decenni - 0.45, 0.3);
    if (b > 0) o += '<g opacity="' + b + '">' + popG(t, A.pedonale - 0.2, 490, 150, tag("PEDONALE", C.card, C.ink, 56, 30, -3), 0.35) +
      popG(t, A.metro1 - 0.2, 490, 260, tag("METRO C", "#fff", METRO, 56, 30, 3), 0.35) + '</g>';
    o += popG(t, A.decenni - 0.2, 490, 160, T(0, 0, "per decenni, qui", { f: "Ser", size: 56, anchor: "middle", fill: C.qd }), 0.35);
    o += popG(t, A.mercato2 - 0.3, 490, 270, tag("IL MERCATO", C.card, TENDA, 64, 34, -3), 0.35);
    return o;
  };

  // la mappa: piazza dei Mirti, via dei Platani, via delle Giunchiglie, piazza delle Peonie
  function mappa(t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + MAPPA + '"/>' + QN.retino(CW, CH, 0.05);
    o += '<path d="M 0 450 L 980 450 M 760 450 L 760 900 M 300 0 L 300 900" stroke="' + STRADA + '" stroke-width="56"/>';
    o += '<ellipse cx="300" cy="450" rx="160" ry="105" fill="' + LAST + '" stroke="' + C.ink + '" stroke-width="5"/>';
    o += '<circle cx="760" cy="790" r="62" fill="' + LAST + '" stroke="' + C.ink + '" stroke-width="5"/>';
    return o;
  }

  // ---------- 3 · PRIMA: il mercato all'aperto, il tram intorno alla piazza ----------
  QN.scene.storia = function (t) {
    var o = mappa(t);
    var b = P(t, A.banchi - 0.3, 3.0);
    // banchi lungo via dei Platani (orizzontale) e via delle Giunchiglie (verticale), fino a piazza delle Peonie
    for (var i = 0; i < 6; i++) { var k = clamp(b * 14 - i); if (k > 0) o += '<g opacity="' + k + '">' + banco(490 + i * 46, 436 + (i % 2) * 28, 0, i % 2 ? "#3E7CB1" : TENDA) + '</g>'; }
    for (var j = 0; j < 6; j++) { var k2 = clamp(b * 14 - 6 - j); if (k2 > 0) o += '<g opacity="' + k2 + '">' + banco(746 + (j % 2) * 28, 510 + j * 40, 90, j % 2 ? TENDA : "#3E7CB1") + '</g>'; }
    for (var q = 0; q < 5; q++) { var k3 = clamp(b * 14 - 12 - q); var an = q / 5 * Math.PI * 2; if (k3 > 0) o += '<g opacity="' + k3 + '">' + banco(760 + Math.cos(an) * 38, 790 + Math.sin(an) * 38, an * 57.3 + 90, q % 2 ? TENDA : "#3E7CB1") + '</g>'; }
    // il tram intorno alla piazza
    var tr = P(t, A.intorno - 0.4, 0.4);
    if (tr > 0) {
      o += '<g opacity="' + tr + '"><ellipse cx="300" cy="450" rx="188" ry="132" fill="none" stroke="#6B6358" stroke-width="12"/><ellipse cx="300" cy="450" rx="188" ry="132" fill="none" stroke="' + MAPPA + '" stroke-width="4" stroke-dasharray="6 10"/>';
      var a = (t - A.intorno) * 0.9;
      var tx = 300 + Math.cos(a) * 188, ty = 450 + Math.sin(a) * 132, ang = Math.atan2(132 * Math.cos(a), -188 * Math.sin(a)) * 57.3;
      o += '<g transform="translate(' + tx + ',' + ty + ') rotate(' + ang + ')"><rect x="-38" y="-14" width="76" height="28" rx="8" fill="' + TRAM + '" stroke="' + C.ink + '" stroke-width="4"/><rect x="-28" y="-8" width="16" height="16" fill="#9FC3D6"/><rect x="-6" y="-8" width="16" height="16" fill="#9FC3D6"/><rect x="16" y="-8" width="14" height="16" fill="#9FC3D6"/></g>';
      var bl = P(t, A.binari - 0.1, 0.4) * (1 - P(t, A.bordo + 0.6, 0.3));
      if (bl > 0) o += '<ellipse cx="300" cy="450" rx="188" ry="132" fill="none" stroke="' + C.acc + '" stroke-width="8" opacity="' + bl + '"/>';
      o += '</g>';
    }
    o += QN.timbroSbatte(t, A.y1982 - 0.1, "FINO", "AL", "1982", C.qd);
    // scritte
    var a1 = 1 - P(t, A.banchi - 0.45, 0.3);
    if (a1 > 0) o += '<g opacity="' + a1 + '">' + popG(t, A.dopoguerra - 0.2, 600, 180, tag("NEL DOPOGUERRA", C.card, C.q, 56, 34, -3), 0.35) +
      popG(t, A.aperto - 0.3, 600, 280, T(0, 0, "all'aperto", { f: "Ser", size: 56, anchor: "middle", fill: C.qd }), 0.35) + '</g>';
    var nomi = 1 - P(t, A.intorno - 0.45, 0.3);
    if (nomi > 0) o += '<g opacity="' + nomi + '">' +
      popG(t, A.platani - 0.3, 640, 370, tag("VIA DEI PLATANI", C.card, C.ink, 38, 24, 0), 0.3) +
      popG(t, A.giunchiglie - 0.3, 470, 620, tag("VIA DELLE GIUNCHIGLIE", C.card, C.ink, 38, 34, 0), 0.3) +
      popG(t, A.peonie - 0.3, 470, 820, tag("PIAZZA DELLE PEONIE", C.card, C.ink, 38, 34, 0), 0.3) + '</g>';
    o += popG(t, A.tram - 0.3, 600, 250, tag("IL TRAM", C.ink, TRAM, 56, 28, 3), 0.35);
    o += popG(t, A.binari - 0.2, 300, 650, T(0, 0, "i binari", { f: "Ser", size: 54, anchor: "middle", fill: C.qd }), 0.35);
    o += popG(t, A.bordo - 0.3, 300, 730, T(0, 0, "ne disegnano il bordo", { f: "Ser", size: 50, anchor: "middle", fill: C.qd }), 0.35);
    return o;
  };

  // il mercato coperto con i portici
  function coperto(x, y, s) {
    var r = '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')">';
    r += '<rect x="-230" y="-260" width="460" height="260" fill="' + PALAZZO + '" stroke="' + C.ink + '" stroke-width="5"/>';
    r += '<rect x="-250" y="-280" width="500" height="28" fill="' + PALAZZO2 + '" stroke="' + C.ink + '" stroke-width="5"/>';
    for (var i = 0; i < 5; i++) r += '<rect x="' + (-200 + i * 85) + '" y="-230" width="54" height="60" fill="#9FC3D6" stroke="' + C.ink + '" stroke-width="3"/>';
    for (var j = 0; j < 5; j++) r += '<path d="M ' + (-220 + j * 90) + ' 0 L ' + (-220 + j * 90) + ' -90 Q ' + (-175 + j * 90) + ' -150 ' + (-130 + j * 90) + ' -90 L ' + (-130 + j * 90) + ' 0 Z" fill="#6E5A44" stroke="' + C.ink + '" stroke-width="4"/>';
    return r + '</g>';
  }
  function transenna(x, y) {
    return '<g transform="translate(' + x + ',' + y + ')"><rect x="-60" y="-70" width="120" height="70" fill="none" stroke="' + C.ink + '" stroke-width="4"/>' +
      '<path d="M -60 -70 L -30 -70 L -60 -40 Z M -30 -70 L 0 -70 L -60 -10 L -60 -40 Z" fill="' + RECINTO + '"/>' +
      (function () { var s = ""; for (var i = 0; i < 4; i++) s += '<path d="M ' + (-60 + i * 36) + ' 0 L ' + (-24 + i * 36) + ' -70 L ' + (-6 + i * 36) + ' -70 L ' + (-42 + i * 36) + ' 0 Z" fill="' + RECINTO + '"/>'; return s; })() +
      '<rect x="-60" y="-70" width="120" height="70" fill="none" stroke="' + C.ink + '" stroke-width="4"/><line x1="-50" y1="0" x2="-50" y2="20" stroke="' + C.ink + '" stroke-width="5"/><line x1="50" y1="0" x2="50" y2="20" stroke="' + C.ink + '" stroke-width="5"/></g>';
  }

  // ---------- 4 · IL DETTAGLIO: 2006 al coperto, 2007 il cantiere ----------
  QN.scene.dettaglio = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.past + '"/>' + QN.retino(CW, CH, 0.06);
    var a1 = 1 - P(t, A.settembre - 0.6, 0.3);
    if (a1 > 0) o += '<g opacity="' + a1 + '">' + popG(t, A.dett + 0.05, 490, 450, tag("IL DETTAGLIO", C.card, C.acc, 64, 28, -4), 0.35) + '</g>';
    var f1 = 1 - P(t, A.anno - 0.4, 0.35);
    if (f1 > 0) {
      var g = "";
      o += '<g opacity="' + f1 + '">' + QN.timbroSbatte(t, A.y2006 - 0.1, "", "SET", "2006", C.qd) + '</g>';
      var ed = popT(t, A.coperto1 - 0.4, 0.45);
      if (ed.o > 0) g += '<g opacity="' + ed.o + '" transform="translate(610,800) scale(' + ed.s + ')">' + coperto(0, 0, 0.95) + '</g>';
      // le bancarelle che volano dentro l'edificio
      var vo = P(t, A.trasf - 0.1, 1.0);
      for (var i = 0; i < 3; i++) {
        var k = eo(clamp(vo * 1.4 - i * 0.2));
        if (k < 1 && vo > 0) g += '<g opacity="' + (1 - k) + '">' + bancarella(lerp(120, 560 + i * 40, k), lerp(560 + i * 90, 760, k) - Math.sin(k * Math.PI) * 120, lerp(0.8, 0.3, k), i % 2 ? "#3E7CB1" : TENDA) + '</g>';
      }
      var pt = P(t, A.portici - 0.1, 0.4) * (1 - P(t, A.portici + 0.8, 0.3));
      if (pt > 0) g += '<rect x="390" y="650" width="440" height="160" rx="20" fill="none" stroke="' + C.acc + '" stroke-width="7" opacity="' + pt + '"/>';
      g += popG(t, A.coperto1 - 0.2, 300, 190, tag("AL COPERTO", C.card, C.q, 56, 30, -3), 0.35);
      g += popG(t, A.primavera - 0.4, 300, 290, T(0, 0, "viale della Primavera", { f: "Ser", size: 50, anchor: "middle", fill: C.qd }), 0.35);
      g += popG(t, A.insieme - 0.3, 600, 450, tag("MERCATO INSIEME", C.card, TENDA, 52, 36, 2), 0.35);
      o += '<g opacity="' + f1 + '">' + g + '</g>';
    }
    // l'anno dopo: il cantiere della metro C in piazza
    var c = P(t, A.anno - 0.3, 0.4);
    if (c > 0) {
      o += QN.timbroSbatte(t, A.anno - 0.1, "", "", "2007", C.acc);
      for (var j = 0; j < 6; j++) {
        var pj = popT(t, A.cantiere1 - 0.6 + j * 0.1, 0.35);
        if (pj.o > 0) o += '<g opacity="' + pj.o + '" transform="translate(' + (130 + j * 145) + ',700) scale(' + pj.s + ')">' + transenna(0, 0) + '</g>';
      }
      var gr = popT(t, A.cantiere1 - 0.2, 0.45);
      if (gr.o > 0) o += '<g opacity="' + gr.o + '"><path d="M 300 680 L 300 260 L 720 260 M 300 300 L 360 260 M 640 260 L 640 420" stroke="' + RECINTO + '" stroke-width="12" fill="none" stroke-linecap="round"/><rect x="620" y="420" width="40" height="30" fill="' + C.ink + '"/></g>';
      o += popG(t, A.cantiere1 - 0.1, 490, 820, tag("CANTIERE METRO C", C.card, RECINTO, 52, 40, -2), 0.35);
    }
    return o;
  };

  // ---------- 5 · 2015: apre la stazione Mirti, la piazza senza auto ----------
  QN.scene.oggi = function (t) {
    var o = piazza(t, 0);
    var rec = 1 - P(t, A.stazione - 0.4, 0.5);
    for (var j = 0; j < 6; j++) if (rec > 0) o += '<g opacity="' + rec + '" transform="translate(' + (130 + j * 145) + ',' + lerp(700, 1000, 1 - rec) + ')">' + transenna(0, 0) + '</g>';
    var m = popT(t, A.stazione - 0.2, 0.45);
    if (m.o > 0) o += '<g opacity="' + m.o + '" transform="translate(560,720) scale(' + m.s + ')">' + metro(0, 0, 1.1) + '</g>';
    for (var i = 0; i < 6; i++) {
      var p = popT(t, A.rinasce - 0.2 + i * 0.1, 0.35);
      if (p.o > 0) o += '<g opacity="' + p.o + '">' + persona(90 + i * 70 + (i % 2) * 14, 800 + (i % 3) * 28, 1.1 * p.s, ["#3E7CB1", "#D8432E", "#8CB84A", "#E8C23A", "#7A5BA8", "#E08A3C"][i]) + '</g>';
    }
    o += QN.timbroSbatte(t, A.giugno - 0.4, "29", "GIU", "2015", C.acc);
    o += popG(t, A.stazione - 0.1, 470, 200, tag("STAZIONE MIRTI", "#fff", METRO, 56, 34, -3), 0.35);
    // senza auto: l'auto barrata
    var au = popT(t, A.auto - 0.4, 0.4);
    if (au.o > 0) o += '<g opacity="' + au.o + '" transform="translate(470,350) scale(' + au.s + ')"><circle r="66" fill="' + C.card + '" stroke="' + C.acc + '" stroke-width="12"/>' +
      '<path d="M -40 10 L -32 -14 Q -26 -24 -14 -24 L 14 -24 Q 26 -24 32 -14 L 40 10 L 40 22 L -40 22 Z" fill="#6A6A6A" stroke="' + C.ink + '" stroke-width="3"/><circle cx="-24" cy="24" r="9" fill="' + C.ink + '"/><circle cx="24" cy="24" r="9" fill="' + C.ink + '"/>' +
      '<line x1="-46" y1="-46" x2="46" y2="46" stroke="' + C.acc + '" stroke-width="12" stroke-linecap="round"/></g>';
    return o;
  };

  // ---------- 6 · RISPOSTA ----------
  QN.scene.risposta = function (t) {
    var o = '<rect width="' + CW + '" height="430" fill="' + SKY + '"/><rect y="340" width="' + CW + '" height="90" fill="' + LAST + '"/>';
    o += coperto(210, 400, 0.48);
    o += albero(620, 400, 0.55) + albero(900, 400, 0.6);
    for (var i = 0; i < 4; i++) o += persona(700 + i * 55, 410, 0.8, ["#3E7CB1", "#D8432E", "#8CB84A", "#E8C23A"][i]);
    // i passi dal mercato coperto alla piazza
    var pa = P(t, A.minuti - 0.2, 1.2);
    for (var k = 0; k < 8; k++) if (pa * 8 > k) o += '<ellipse cx="' + (360 + k * 38) + '" cy="' + (370 + (k % 2) * 16) + '" rx="9" ry="5" fill="' + C.ink + '" opacity=".7"/>';
    o += '<rect y="430" width="' + CW + '" height="470" fill="' + C.card + '" opacity=".97"/><line x1="0" y1="430" x2="' + CW + '" y2="430" stroke="' + C.ink + '" stroke-width="5"/>';
    o += popG(t, A.risp - 0.05, 490, 545, QN.marchio(0, 0, 100, { anchor: "middle", maxW: 880 }), 0.35);
    var d = 1 - P(t, A.otto - 0.4, 0.3);
    if (d > 0) o += '<g opacity="' + d + '">' +
      popG(t, A.y2006b - 0.3, 490, 680, tag("DAL 2006 AL COPERTO", C.card, C.q, 48, 44, -2), 0.35) +
      popG(t, A.minuti - 0.3, 490, 800, tag("A POCHI MINUTI A PIEDI", C.card, C.ink, 46, 46, 2), 0.35) + '</g>';
    o += popG(t, A.otto - 0.3, 490, 690, T(0, 0, "dopo otto anni di cantiere", { f: "Ser", size: 52, anchor: "middle", fill: C.qd }), 0.35);
    o += popG(t, A.tornata - 0.3, 490, 800, T(0, 0, "IL POSTO DOVE CI SI INCONTRA", { size: 50, anchor: "middle", ls: 1 }), 0.35);
    return o;
  };
})();
