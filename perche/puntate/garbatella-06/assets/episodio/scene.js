/* ==========================================================================
   "Perché in cortile?" n.6 · GARBATELLA — i lavatoi e i cortili dei lotti
   Cartolina 980 × 900 px, t = secondi del video.
   ========================================================================== */
(function () {
  "use strict";
  var C = QN.C, A = QN.A, CW = QN.CW, CH = QN.CH;
  var clamp = QN.clamp, lerp = QN.lerp, P = QN.P, eo = QN.eo;
  var T = QN.T, G = QN.G, popT = QN.popT, popG = QN.popG, tag = QN.tag;

  QN.periodo = function (t) {
    if (t >= A.torniamo && t < A.dett) return { testo: "1920", colore: C.qd };
    if (t >= A.dett && t < A.fino) return { testo: "ANNI '20", colore: C.qd };
    return { testo: "OGGI", colore: C.tree2 };
  };

  var SKY = "#D7E6EC", PRATO = "#B7CE8A", PRATO2 = "#9DB870", OCRA = "#E3B37A", OCRA2 = "#CE9A5E", ROSA = "#E6A98E", ROSA2 = "#D08E72", TETTO = "#B5523B";
  var PIETRA = "#CFC8BA", PIETRA2 = "#B3AA98", ACQUA = "#9FD0DA", FUSTO = "#8A6A4E", ALB = "#5E8F3E", ORTO = "#7FA04A", TERRA = "#B08A5E";
  var PANNI = ["#FFFFFF", "#3E7CB1", "#E8C23A", "#D8432E", "#8CB84A", "#F4EDE0"];

  function h(i) { var x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); }

  // casa della Garbatella: due o tre piani, tetto a falde, scala esterna
  function casa(x, y, s, col, col2, piani, scala) {
    var hh = piani * 90, r = '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')">';
    r += '<rect x="-110" y="' + (-hh) + '" width="220" height="' + hh + '" fill="' + col + '" stroke="' + C.ink + '" stroke-width="4"/>';
    r += '<path d="M -126 ' + (-hh) + ' L 0 ' + (-hh - 70) + ' L 126 ' + (-hh) + ' Z" fill="' + TETTO + '" stroke="' + C.ink + '" stroke-width="4" stroke-linejoin="round"/>';
    for (var p = 0; p < piani; p++) for (var k = 0; k < 3; k++) r += '<rect x="' + (-80 + k * 60) + '" y="' + (-hh + 22 + p * 90) + '" width="34" height="46" rx="4" fill="#5C6E7A" stroke="' + C.ink + '" stroke-width="3"/><rect x="' + (-84 + k * 60) + '" y="' + (-hh + 22 + p * 90) + '" width="42" height="46" fill="none" stroke="' + col2 + '" stroke-width="5"/>';
    r += '<path d="M -26 0 L -26 -60 Q 0 -84 26 -60 L 26 0 Z" fill="#6E5A44" stroke="' + C.ink + '" stroke-width="3"/>';
    if (scala) r += '<path d="M 110 0 L 170 0 L 170 -12 L 110 -100 Z" fill="' + col2 + '" stroke="' + C.ink + '" stroke-width="3"/><path d="M 120 -84 L 168 -2 M 110 -100 L 178 -10" stroke="' + C.ink + '" stroke-width="3"/>';
    return r + '</g>';
  }
  // lavatoio di pietra con la tettoia
  function lavatoio(x, y, s) {
    var r = '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')">';
    r += '<path d="M -120 -130 L 120 -130 L 140 -100 L -140 -100 Z" fill="' + TETTO + '" stroke="' + C.ink + '" stroke-width="4"/>';
    r += '<line x1="-110" y1="-100" x2="-110" y2="-40" stroke="' + C.ink + '" stroke-width="6"/><line x1="110" y1="-100" x2="110" y2="-40" stroke="' + C.ink + '" stroke-width="6"/>';
    r += '<path d="M -120 -46 L 120 -46 L 106 0 L -106 0 Z" fill="' + PIETRA + '" stroke="' + C.ink + '" stroke-width="4"/>';
    r += '<path d="M -108 -40 L 108 -40" stroke="' + ACQUA + '" stroke-width="8"/><path d="M -40 -46 L -36 0 M 40 -46 L 36 0" stroke="' + PIETRA2 + '" stroke-width="4"/>';
    return r + '</g>';
  }
  // filo con i panni che sventolano
  function filo(t, x1, x2, y, n, op) {
    var r = '<g opacity="' + op + '"><path d="M ' + x1 + ' ' + y + ' Q ' + ((x1 + x2) / 2) + ' ' + (y + 26) + ' ' + x2 + ' ' + y + '" fill="none" stroke="' + C.ink + '" stroke-width="3"/>';
    for (var i = 0; i < n; i++) {
      var u = (i + 0.5) / n, px = lerp(x1, x2, u), py = y + 26 * 4 * u * (1 - u) - 2;
      var sw = Math.sin(t * 2.6 + i * 1.3) * 5, w = 34 + h(i) * 14, hh2 = 44 + h(i + 3) * 20;
      r += '<path d="M ' + (px - w / 2) + ' ' + py + ' L ' + (px + w / 2) + ' ' + py + ' L ' + (px + w / 2 + sw) + ' ' + (py + hh2) + ' L ' + (px - w / 2 + sw) + ' ' + (py + hh2) + ' Z" fill="' + PANNI[i % PANNI.length] + '" stroke="' + C.ink + '" stroke-width="2.5"/>';
      r += '<rect x="' + (px - 4) + '" y="' + (py - 6) + '" width="8" height="10" fill="' + TERRA + '"/>';
    }
    return r + '</g>';
  }
  function albero(x, y, s) {
    return '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')"><rect x="-7" y="-80" width="14" height="80" fill="' + FUSTO + '" stroke="' + C.ink + '" stroke-width="3"/><circle cx="0" cy="-112" r="50" fill="' + ALB + '" stroke="' + C.ink + '" stroke-width="3"/></g>';
  }
  function persona(x, y, s, col, braccio) {
    var b = braccio ? '<path d="M 14 -40 L 30 -70" stroke="' + C.ink + '" stroke-width="5" stroke-linecap="round"/>' : "";
    return '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')"><circle cx="0" cy="-62" r="12" fill="#E7C4A0" stroke="' + C.ink + '" stroke-width="3"/>' +
      '<path d="M -16 -46 L 16 -46 L 13 -8 L -13 -8 Z" fill="' + col + '" stroke="' + C.ink + '" stroke-width="3"/>' + b + '<path d="M -8 -8 L -9 0 M 8 -8 L 9 0" stroke="' + C.ink + '" stroke-width="5" stroke-linecap="round"/></g>';
  }
  // il cortile visto di fronte
  function cortile(t, panni, lav) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + SKY + '"/><rect y="640" width="' + CW + '" height="260" fill="' + PRATO + '"/>';
    o += casa(130, 660, 1.0, OCRA, OCRA2, 3, true) + casa(850, 660, 1.0, ROSA, ROSA2, 3, false) + casa(490, 640, 0.75, OCRA, OCRA2, 2, false);
    o += albero(330, 700, 0.8) + albero(650, 700, 0.75);
    if (lav > 0) o += '<g opacity="' + lav + '">' + lavatoio(490, 820, 1.0) + '</g>';
    if (panni > 0) o += filo(t, 240, 740, 470, 6, panni) + filo(t, 210, 770, 560, 7, panni);
    return o;
  }

  // ---------- 1 · GANCIO ----------
  QN.scene.gancio = function (t) {
    var o = cortile(t, 1, 1);
    var l1 = popT(t, -1, 0.35), l2 = popT(t, A.panni1 - 0.3, 0.35), l3 = popT(t, A.cortile1 - 0.5, 0.4);
    var th = lerp(lerp(118, 200, eo(P(t, A.panni1 - 0.35, 0.3))), 300, eo(P(t, A.cortile1 - 0.55, 0.3)));
    o += '<g transform="translate(40,90) rotate(-2)">' +
      '<rect width="900" height="' + th + '" rx="26" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5" opacity="' + l1.o + '"/>' +
      G(T(36, 88, "PERCHÉ ALLA GARBATELLA", { size: 62 }), "", l1.o) +
      G(T(36, 172, "I PANNI, TUTTI INSIEME", { size: 62 }), "", l2.o) +
      G(T(36, 268, 'in cortile<tspan fill="' + C.acc + '">?</tspan>', { f: "Ser", size: 64, fill: C.q }), "", l3.o) + "</g>";
    return o;
  };

  // ---------- 2 · LUOGO: dentro un lotto ----------
  QN.scene.luogo = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + SKY + '"/><rect y="640" width="' + CW + '" height="260" fill="' + PRATO + '"/>';
    var c1 = popT(t, A.case1 - 0.4, 0.45), c2 = popT(t, A.case1 - 0.2, 0.45), c3 = popT(t, A.case1, 0.45);
    if (c1.o > 0) o += '<g opacity="' + c1.o + '">' + casa(130, 660, c1.s, OCRA, OCRA2, 3, P(t, A.scale1 - 0.3, 0.3) > 0) + '</g>';
    if (c2.o > 0) o += '<g opacity="' + c2.o + '">' + casa(850, 660, c2.s, ROSA, ROSA2, 3, false) + '</g>';
    if (c3.o > 0) o += '<g opacity="' + c3.o + '">' + casa(490, 640, 0.75 * c3.s, OCRA, OCRA2, 2, false) + '</g>';
    var g = popT(t, A.giardino1 - 0.3, 0.45);
    if (g.o > 0) o += '<g opacity="' + g.o + '">' + albero(330, 700, 0.8 * g.s) + albero(650, 700, 0.75 * g.s) + '</g>';
    var sc = P(t, A.scale1 - 0.1, 0.3) * (1 - P(t, A.scale1 + 0.8, 0.3));
    if (sc > 0) o += '<ellipse cx="275" cy="610" rx="70" ry="80" fill="none" stroke="' + C.acc + '" stroke-width="7" opacity="' + sc + '"/>';
    var lv = popT(t, A.lavatoi1 - 0.3, 0.45);
    if (lv.o > 0) o += '<g opacity="' + lv.o + '" transform="translate(490,820) scale(' + lv.s + ')">' + lavatoio(0, 0, 1) + '</g>';
    var fl = P(t, A.fili - 0.3, 0.5);
    if (fl > 0) o += filo(t, 240, 740, 470, 6, fl) + filo(t, 210, 770, 560, 7, fl);
    var a = 1 - P(t, A.case1 - 0.45, 0.3);
    if (a > 0) o += '<g opacity="' + a + '">' + popG(t, A.siamo + 0.1, 490, 150, tag("GARBATELLA", C.card, C.q, 60, 30, -3), 0.35) +
      popG(t, A.lotto - 0.3, 490, 260, T(0, 0, "dentro un lotto", { f: "Ser", size: 58, anchor: "middle", fill: C.qd }), 0.35) + '</g>';
    var b = P(t, A.case1 - 0.3, 0.3) * (1 - P(t, A.lavatoi1 - 0.45, 0.3));
    if (b > 0) o += '<g opacity="' + b + '">' + popG(t, A.case1 - 0.2, 490, 150, tag("DUE O TRE PIANI", C.card, C.ink, 52, 30, -2), 0.35) + '</g>';
    o += popG(t, A.lavatoi1 - 0.2, 490, 150, tag("LAVATOI E FILI", C.card, C.q, 56, 32, -3), 0.35);
    o += popG(t, A.tutti2 - 0.3, 490, 250, tag("DI TUTTI", C.card, C.acc, 60, 30, 3), 0.35);
    return o;
  };

  // la basilica di San Paolo, in silhouette
  function sanPaolo(x, y, s) {
    return '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')" opacity=".85"><path d="M -160 0 L -160 -120 L 0 -190 L 160 -120 L 160 0 Z" fill="#CDBE9C" stroke="' + C.ink + '" stroke-width="4"/>' +
      '<rect x="190" y="-290" width="60" height="290" fill="#CDBE9C" stroke="' + C.ink + '" stroke-width="4"/><path d="M 185 -290 L 220 -340 L 255 -290 Z" fill="#B9A97F" stroke="' + C.ink + '" stroke-width="4"/>' +
      '<path d="M -120 0 L -120 -80 M -60 0 L -60 -80 M 0 0 L 0 -80 M 60 0 L 60 -80 M 120 0 L 120 -80" stroke="' + C.ink + '" stroke-width="5"/></g>';
  }
  function cottage(x, y, s) {
    return '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')"><rect x="-90" y="-110" width="180" height="110" fill="#F0E2C4" stroke="' + C.ink + '" stroke-width="4"/>' +
      '<path d="M -110 -110 L 0 -190 L 110 -110 Z" fill="#8C6A48" stroke="' + C.ink + '" stroke-width="4"/><rect x="-60" y="-80" width="36" height="40" fill="#9FC3D6" stroke="' + C.ink + '" stroke-width="3"/><rect x="24" y="-80" width="36" height="40" fill="#9FC3D6" stroke="' + C.ink + '" stroke-width="3"/>' +
      '<path d="M -160 0 L 160 0" stroke="' + PRATO2 + '" stroke-width="18"/></g>';
  }
  // pianta di un lotto: case intorno al cortile, orti, lavatoi, stenditoi
  function pianta(t, orti, lav, sten, cuore) {
    var o = '<rect x="170" y="230" width="640" height="560" rx="10" fill="' + PRATO + '" stroke="' + C.ink + '" stroke-width="5"/>';
    [[200, 260, 240, 110], [540, 260, 240, 110], [200, 650, 240, 110], [540, 650, 240, 110], [200, 400, 100, 220], [680, 400, 100, 220]].forEach(function (r, i) {
      o += '<rect x="' + r[0] + '" y="' + r[1] + '" width="' + r[2] + '" height="' + r[3] + '" fill="' + (i % 2 ? ROSA : OCRA) + '" stroke="' + C.ink + '" stroke-width="4"/>';
    });
    if (orti > 0) for (var i = 0; i < 2; i++) { o += '<g opacity="' + orti + '"><rect x="' + (330 + i * 180) + '" y="400" width="140" height="90" fill="' + TERRA + '" stroke="' + C.ink + '" stroke-width="3"/>'; for (var k = 0; k < 4; k++) o += '<line x1="' + (340 + i * 180) + '" y1="' + (415 + k * 20) + '" x2="' + (460 + i * 180) + '" y2="' + (415 + k * 20) + '" stroke="' + ORTO + '" stroke-width="7" stroke-dasharray="10 6"/>'; o += '</g>'; }
    if (lav > 0) o += '<g opacity="' + lav + '"><rect x="400" y="525" width="180" height="40" rx="6" fill="' + PIETRA + '" stroke="' + C.ink + '" stroke-width="3"/><rect x="410" y="533" width="160" height="24" fill="' + ACQUA + '"/></g>';
    if (sten > 0) o += '<g opacity="' + sten + '"><path d="M 330 600 L 650 600 M 330 625 L 650 625" stroke="' + C.ink + '" stroke-width="3"/>' + (function () { var s = ""; for (var j = 0; j < 8; j++) s += '<rect x="' + (345 + j * 38) + '" y="' + (600 + (j % 2) * 25) + '" width="22" height="16" fill="' + PANNI[j % PANNI.length] + '" stroke="' + C.ink + '" stroke-width="1.5"/>'; return s; })() + '</g>';
    if (cuore > 0) o += '<path d="M 490 680 C 300 560 280 380 400 370 C 450 366 480 400 490 430 C 500 400 530 366 580 370 C 700 380 680 560 490 680 Z" fill="none" stroke="' + C.acc + '" stroke-width="10" opacity="' + cuore + '"/>';
    return o;
  }

  // ---------- 3 · 1920: l'ICP, la città giardino, i lotti ----------
  QN.scene.storia = function (t) {
    var o = QN.sfondoEpoca(t, false);
    o += QN.timbroSbatte(t, A.y1920 - 0.1, "", "", "1920", C.qd);
    var fa = 1 - P(t, A.inghilterra - 0.5, 0.35);
    if (fa > 0) {
      var g = "";
      var sp = popT(t, A.paolo - 0.4, 0.45);
      if (sp.o > 0) g += '<g opacity="' + sp.o + '" transform="translate(330,545) scale(' + sp.s + ')">' + sanPaolo(0, 0, 1) + '</g>';
      for (var i = 0; i < 3; i++) { var c = popT(t, A.famiglie - 0.4 + i * 0.2, 0.4); if (c.o > 0) g += '<g opacity="' + c.o + '">' + casa(220 + i * 260, 875, 0.65 * c.s, i % 2 ? ROSA : OCRA, i % 2 ? ROSA2 : OCRA2, 2, i === 0) + '</g>'; }
      g += popG(t, A.paolo - 0.2, 290, 170, T(0, 0, "davanti a San Paolo", { f: "Ser", size: 52, anchor: "middle", fill: C.qd }), 0.35);
      g += popG(t, A.istituto - 0.2, 490, 620, tag("ISTITUTO CASE POPOLARI", C.card, C.q, 46, 48, -2), 0.35);
      o += '<g opacity="' + fa + '">' + g + '</g>';
    }
    var fb = P(t, A.inghilterra - 0.5, 0.35) * (1 - P(t, A.lotti - 0.5, 0.35));
    if (fb > 0) {
      var g2 = '<g transform="translate(490,640)">' + cottage(0, 0, 1.3) + '</g>' + albero(200, 660, 0.9) + albero(780, 660, 0.9);
      var lu = popT(t, A.luce - 0.3, 0.4); if (lu.o > 0) g2 += '<g opacity="' + lu.o + '" transform="translate(180,360) scale(' + lu.s + ')"><circle r="50" fill="#F2C94C" stroke="' + C.ink + '" stroke-width="4"/></g>';
      var spz = popT(t, A.spazio1 - 0.3, 0.4); if (spz.o > 0) g2 += '<g opacity="' + spz.o + '" transform="translate(490,760) scale(' + spz.s + ')"><path d="M -220 0 L 220 0 M -220 0 L -190 -18 M -220 0 L -190 18 M 220 0 L 190 -18 M 220 0 L 190 18" stroke="' + C.ink + '" stroke-width="7" stroke-linecap="round" fill="none"/></g>';
      var vd = popT(t, A.verde - 0.3, 0.4); if (vd.o > 0) g2 += '<g opacity="' + vd.o + '">' + albero(640, 660, 0.8 * vd.s) + albero(340, 660, 0.7 * vd.s) + '</g>';
      g2 += popG(t, A.inghilterra - 0.2, 460, 230, tag("DALL'INGHILTERRA", C.card, C.ink, 52, 40, -3), 0.35);
      g2 += popG(t, A.giardino2 - 0.4, 460, 330, T(0, 0, "la città giardino", { f: "Ser", size: 56, anchor: "middle", fill: C.qd }), 0.35);
      o += '<g opacity="' + fb + '">' + g2 + '</g>';
    }
    var fc = P(t, A.lotti - 0.5, 0.35);
    if (fc > 0) {
      o += '<g opacity="' + fc + '">' + pianta(t, eo(P(t, A.orti - 0.2, 0.4)), eo(P(t, A.lavatoi2 - 0.2, 0.4)), eo(P(t, A.stenditoi - 0.2, 0.4)), 0) + '</g>';
      o += popG(t, A.lotti - 0.2, 490, 160, tag("A LOTTI", C.card, C.q, 60, 30, -3), 0.35);
      o += popG(t, A.paesino - 0.4, 490, 850, T(0, 0, "come in un paesino", { f: "Ser", size: 54, anchor: "middle", fill: C.qd }), 0.35);
    }
    return o;
  };

  // ---------- 4 · IL DETTAGLIO: il cortile come cuore del progetto ----------
  QN.scene.dettaglio = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.past + '"/>' + QN.retino(CW, CH, 0.06);
    var a1 = 1 - P(t, A.cortili - 0.6, 0.3);
    if (a1 > 0) o += '<g opacity="' + a1 + '">' + popG(t, A.dett + 0.05, 490, 450, tag("IL DETTAGLIO", C.card, C.acc, 64, 28, -4), 0.35) + '</g>';
    var fa = P(t, A.cortili - 0.5, 0.35) * (1 - P(t, A.scale2 - 0.5, 0.35));
    if (fa > 0) {
      o += '<g opacity="' + fa + '">' + pianta(t, 1, 1, 1, eo(P(t, A.cuore - 0.2, 0.5))) + '</g>';
      var nv = 1 - P(t, A.erano2 - 0.3, 0.3);
      if (nv > 0) o += '<g opacity="' + (nv * fa) + '">' + popG(t, A.avanzato - 0.4, 490, 150, T(0, 0, "non uno spazio avanzato", { f: "Ser", size: 54, anchor: "middle", fill: C.qd }), 0.35) + '</g>';
      o += '<g opacity="' + fa + '">' + popG(t, A.cuore - 0.3, 490, 160, tag("IL CUORE DEL PROGETTO", C.card, C.acc, 54, 44, -3), 0.35) + '</g>';
    }
    var fb = P(t, A.scale2 - 0.5, 0.35);
    if (fb > 0) {
      var g = '<g opacity="' + fb + '">' + casa(490, 860, 1.5, OCRA, OCRA2, 3, false);
      // il ballatoio
      var bl = popT(t, A.ballatoi - 0.3, 0.4);
      if (bl.o > 0) g += '<g opacity="' + bl.o + '"><rect x="300" y="575" width="380" height="16" fill="' + OCRA2 + '" stroke="' + C.ink + '" stroke-width="4"/><path d="M 300 575 L 300 530 L 680 530 L 680 575" fill="none" stroke="' + C.ink + '" stroke-width="4"/>' + (function () { var s = ""; for (var i = 0; i < 12; i++) s += '<line x1="' + (310 + i * 31) + '" y1="530" x2="' + (310 + i * 31) + '" y2="575" stroke="' + C.ink + '" stroke-width="3"/>'; return s; })() + '</g>';
      var inc = P(t, A.incontrare - 0.3, 0.4);
      if (inc > 0) {
        g += persona(lerp(330, 430, eo(inc)), 575, 1.3, "#3E7CB1", true) + persona(lerp(650, 550, eo(inc)), 575, 1.3, "#D8432E", true);
        g += '<g opacity="' + clamp(inc * 3) + '"><path d="M 470 420 q -20 -40 20 -50 q 40 -10 50 20 q 10 30 -30 36 l -24 16 Z" fill="#fff" stroke="' + C.ink + '" stroke-width="3"/><circle cx="488" cy="400" r="4" fill="' + C.ink + '"/><circle cx="502" cy="400" r="4" fill="' + C.ink + '"/><circle cx="516" cy="400" r="4" fill="' + C.ink + '"/></g>';
      }
      g += '</g>';
      o += g;
      o += popG(t, A.scale2 - 0.2, 490, 170, tag("SCALE, BALLATOI, LAVATOI", C.card, C.q, 48, 46, -2), 0.35);
      o += popG(t, A.incontrare - 0.3, 490, 270, T(0, 0, "per far incontrare la gente", { f: "Ser", size: 52, anchor: "middle", fill: C.qd }), 0.35);
    }
    return o;
  };

  // ---------- 5 · OGGI: cancelli aperti, panni ai balconi, bambini ----------
  QN.scene.oggi = function (t) {
    var o = cortile(t, 1, 1);
    // il cancello che si apre
    var ap = eo(P(t, A.cancelli - 0.3, 0.8));
    o += '<g transform="translate(40,900)"><rect x="0" y="-150" width="8" height="150" fill="' + C.ink + '"/></g>';
    o += '<g transform="translate(48,750) scale(' + lerp(1, 0.25, ap) + ',1)">' + (function () { var s = '<rect x="0" y="0" width="120" height="8" fill="' + C.ink + '"/>'; for (var i = 0; i < 7; i++) s += '<rect x="' + (i * 18) + '" y="0" width="5" height="150" fill="' + C.ink + '"/>'; return s; })() + '</g>';
    // bambini con la palla
    for (var i = 0; i < 3; i++) { var p = popT(t, A.bambini - 0.3 + i * 0.15, 0.35); if (p.o > 0) o += '<g opacity="' + p.o + '">' + persona(300 + i * 170, 890, 0.85 * p.s, ["#E8C23A", "#8CB84A", "#7A5BA8"][i], i === 1) + '</g>'; }
    var pb = P(t, A.bambini, 2.5);
    if (pb > 0) o += '<circle cx="' + lerp(330, 640, (Math.sin(pb * 9) + 1) / 2) + '" cy="' + (860 - Math.abs(Math.sin(pb * 14)) * 60) + '" r="14" fill="' + C.acc + '" stroke="' + C.ink + '" stroke-width="3"/>';
    o += popG(t, A.cancelli - 0.2, 490, 150, T(0, 0, "i cancelli spesso aperti", { f: "Ser", size: 54, anchor: "middle", fill: C.qd }), 0.35);
    o += popG(t, A.bambini - 0.2, 490, 250, tag("BAMBINI IN CORTILE", C.card, C.q, 54, 36, -3), 0.35);
    return o;
  };

  // ---------- 6 · RISPOSTA ----------
  QN.scene.risposta = function (t) {
    var o = '<rect width="' + CW + '" height="430" fill="' + SKY + '"/><rect y="370" width="' + CW + '" height="60" fill="' + PRATO + '"/>';
    o += casa(150, 400, 0.6, OCRA, OCRA2, 3, true) + casa(830, 400, 0.6, ROSA, ROSA2, 3, false) + casa(490, 395, 0.5, OCRA, OCRA2, 2, false);
    o += filo(t, 260, 720, 200, 6, 1);
    o += '<rect y="430" width="' + CW + '" height="470" fill="' + C.card + '" opacity=".97"/><line x1="0" y1="430" x2="' + CW + '" y2="430" stroke="' + C.ink + '" stroke-width="5"/>';
    o += popG(t, A.risp - 0.05, 490, 545, QN.marchio(0, 0, 100, { anchor: "middle", maxW: 880 }), 0.35);
    var p = 1 - P(t, A.bucato - 0.45, 0.3);
    if (p > 0) o += '<g opacity="' + p + '">' + popG(t, A.paese - 0.3, 490, 700, tag("UN PAESE DENTRO LA CITTÀ", C.card, C.q, 50, 46, -2), 0.35) + '</g>';
    o += popG(t, A.bucato - 0.3, 490, 690, T(0, 0, "anche il bucato", { f: "Ser", size: 56, anchor: "middle", fill: C.qd }), 0.35);
    o += popG(t, A.compagnia - 0.3, 490, 805, T(0, 0, "IN COMPAGNIA", { size: 72, anchor: "middle", ls: 2 }), 0.35);
    return o;
  };
})();
