/* ==========================================================================
   "Perché chiuso?" n.3 · MONTEVERDE — l'ex ospedale Forlanini
   Cartolina 980 × 900 px, t = secondi del video.
   ========================================================================== */
(function () {
  "use strict";
  var C = QN.C, A = QN.A, CW = QN.CW, CH = QN.CH;
  var clamp = QN.clamp, lerp = QN.lerp, P = QN.P, eo = QN.eo, eio = QN.eio;
  var T = QN.T, G = QN.G, popT = QN.popT, popG = QN.popG, tag = QN.tag;

  QN.periodo = function (t) {
    if (t >= A.torniamo && t < A.nel2008 - 0.3) return { testo: "1934", colore: C.qd };
    if (t >= A.nel2008 - 0.3 && t < A.dett) return { testo: "2008", colore: C.qd };
    if (t >= A.dett && t < A.poi) return { testo: "2015", colore: C.qd };
    if (t >= A.poi && t < A.anno2025 - 0.3) return { testo: "PROGETTI", colore: C.qd };
    if (t >= A.anno2025 - 0.3 && t < A.aprile - 0.3) return { testo: "2025", colore: C.qd };
    return { testo: "OGGI", colore: C.tree2 };
  };

  var SKY = "#D9DEE4", PRATO = "#A9B68E", PRATO2 = "#93A27A", RAME = "#C8783A", GIALLO = "#F3E27A";

  function h(i) { var x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); }
  function hex(c) { return [parseInt(c.substr(1, 2), 16), parseInt(c.substr(3, 2), 16), parseInt(c.substr(5, 2), 16)]; }
  function mix(a, b, p) {
    var x = hex(a), y = hex(b);
    return "rgb(" + Math.round(lerp(x[0], y[0], p)) + "," + Math.round(lerp(x[1], y[1], p)) + "," + Math.round(lerp(x[2], y[2], p)) + ")";
  }

  // il sanatorio: base al centro (x, y), scala s; v = abbandono 0..1; luce = finestre accese 0..1
  function ospedale(x, y, s, v, luce) {
    var muro = mix("#F2E6CC", "#BDB09A", v), muro2 = mix("#E6D6B6", "#A99D88", v);
    var fin = mix("#3A3540", GIALLO, luce === undefined ? 1 - v : luce);
    var r = '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')">';
    r += '<rect x="-420" y="-270" width="840" height="270" fill="' + muro + '" stroke="' + C.ink + '" stroke-width="5"/>';
    r += '<rect x="-120" y="-380" width="240" height="380" fill="' + muro2 + '" stroke="' + C.ink + '" stroke-width="5"/>';
    r += '<rect x="-140" y="-404" width="280" height="28" fill="' + muro + '" stroke="' + C.ink + '" stroke-width="4"/>';
    for (var f = 0; f < 4; f++) {
      var yy = -250 + f * 62;
      for (var k = 0; k < 7; k++) {
        [-400 + k * 40, 140 + k * 40].forEach(function (wx, sd) {
          var id = f * 20 + k + sd * 10, tav = v > 0.5 && h(id) < 0.24;
          r += '<rect x="' + wx + '" y="' + yy + '" width="24" height="38" fill="' + (tav ? "#9C7A55" : fin) + '" stroke="' + C.ink + '" stroke-width="2"/>';
          if (tav) r += '<path d="M ' + wx + ' ' + yy + ' l 24 38 M ' + (wx + 24) + ' ' + yy + ' l -24 38" stroke="' + C.ink + '" stroke-width="2"/>';
        });
      }
      // le verande del sanatorio
      r += '<rect x="-432" y="' + (yy + 42) + '" width="312" height="9" fill="#FBF7EE" stroke="' + C.ink + '" stroke-width="2.5"/>';
      r += '<rect x="120" y="' + (yy + 42) + '" width="312" height="9" fill="#FBF7EE" stroke="' + C.ink + '" stroke-width="2.5"/>';
    }
    for (var f2 = 0; f2 < 4; f2++) for (var k2 = 0; k2 < 4; k2++)
      r += '<rect x="' + (-96 + k2 * 52) + '" y="' + (-350 + f2 * 62) + '" width="30" height="42" fill="' + fin + '" stroke="' + C.ink + '" stroke-width="2"/>';
    r += '<rect x="-50" y="-74" width="100" height="74" fill="' + mix("#7A5A3A", "#3A3238", v) + '" stroke="' + C.ink + '" stroke-width="4"/>';
    r += '<rect x="-80" y="-8" width="160" height="8" fill="' + muro + '" stroke="' + C.ink + '" stroke-width="2"/>';
    if (v > 0) {
      var g = '<g opacity="' + v + '">';
      // crepe
      g += '<path d="M -300 -270 l 14 30 l -10 22 l 12 26 M 260 -160 l -12 24 l 10 20 M 90 -380 l -8 26 l 12 18" fill="none" stroke="' + C.ink + '" stroke-width="2.5" opacity=".6"/>';
      // edera sui muri
      [[-420, -120, 60], [-360, -40, 48], [420, -90, 64], [350, -20, 46], [-120, -200, 40], [120, -60, 44], [-200, -250, 30]].forEach(function (e, i) {
        g += '<circle cx="' + e[0] + '" cy="' + e[1] + '" r="' + e[2] + '" fill="' + (i % 2 ? C.tree : C.tree2) + '" opacity=".92"/>';
        g += '<circle cx="' + (e[0] + e[2] * 0.4) + '" cy="' + (e[1] + e[2] * 0.5) + '" r="' + e[2] * 0.6 + '" fill="' + C.tree + '" opacity=".9"/>';
      });
      // cespugli alla base
      for (var b = 0; b < 9; b++) g += '<circle cx="' + (-430 + b * 108) + '" cy="-6" r="' + (26 + h(b + 40) * 22) + '" fill="' + (b % 2 ? C.tree2 : C.tree) + '"/>';
      r += g + '</g>';
    }
    return r + '</g>';
  }

  function recinto(y) {
    var r = '<g opacity=".9">';
    r += '<line x1="0" y1="' + (y - 70) + '" x2="' + CW + '" y2="' + (y - 70) + '" stroke="#6B6670" stroke-width="5"/>';
    for (var x = 20; x < CW; x += 120) r += '<rect x="' + (x - 5) + '" y="' + (y - 80) + '" width="10" height="90" fill="#6B6670"/>';
    for (var d = -100; d < CW + 100; d += 30) r += '<path d="M ' + d + ' ' + (y - 70) + ' l 70 70 M ' + (d + 70) + ' ' + (y - 70) + ' l -70 70" stroke="#8A8590" stroke-width="2" opacity=".7"/>';
    return r + '</g>';
  }

  function lettino(x, y, s) {
    return '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')"><rect x="-60" y="-34" width="120" height="16" rx="4" fill="#FBF7EE" stroke="' + C.ink + '" stroke-width="3"/>' +
      '<rect x="-60" y="-52" width="22" height="20" rx="5" fill="#FBF7EE" stroke="' + C.ink + '" stroke-width="3"/>' +
      '<line x1="-48" y1="-18" x2="-48" y2="-4" stroke="' + C.ink + '" stroke-width="3"/><line x1="48" y1="-18" x2="48" y2="-4" stroke="' + C.ink + '" stroke-width="3"/>' +
      '<circle cx="-48" cy="0" r="6" fill="' + C.ink + '"/><circle cx="48" cy="0" r="6" fill="' + C.ink + '"/></g>';
  }

  // ---------- 1 · GANCIO ----------
  QN.scene.gancio = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + SKY + '"/><rect y="790" width="' + CW + '" height="110" fill="' + PRATO + '"/>';
    o += QN.albero(70, 700, 80, 1) + QN.albero(920, 690, 86, 1);
    o += ospedale(490, 800, 0.95, 1);
    o += recinto(880);
    o += popG(t, A.chiuso1 - 0.1, 490, 600, tag("CHIUSO", C.card, C.acc, 84, 30, -8), 0.35);
    o += popG(t, A.dieci - 0.15, 490, 735, tag("DA PIÙ DI 10 ANNI", C.ink, C.card, 46, 20, 3), 0.35);
    var l1 = popT(t, -1, 0.35), l2 = popT(t, A.portuense - 0.3, 0.35), l3 = popT(t, A.ospedale1 - 0.4, 0.4);
    var th = lerp(lerp(118, 200, eo(P(t, A.portuense - 0.35, 0.3))), 300, eo(P(t, A.ospedale1 - 0.42, 0.3)));
    o += '<g transform="translate(40,40) rotate(-2)">' +
      '<rect width="900" height="' + th + '" rx="26" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5" opacity="' + l1.o + '"/>' +
      G(T(36, 88, "PERCHÉ TRA MONTEVERDE", { size: 64 }), "", l1.o) +
      G(T(36, 172, "E IL PORTUENSE", { size: 64 }), "", l2.o) +
      G(T(36, 268, 'un ospedale chiuso<tspan fill="' + C.acc + '">?</tspan>', { f: "Ser", size: 74, fill: C.q }), "", l3.o) + "</g>";
    return o;
  };

  // ---------- 2 · LUOGO: la mappa, poi che cosa c'è dentro ----------
  QN.scene.luogo = function (t) {
    var cut = A.corridoi - 0.35;
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.card + '"/>' + QN.retino(CW, CH, 0.05);
    var fa = 1 - P(t, cut, 0.3);
    if (fa > 0) {
      var m = '<rect width="' + CW + '" height="' + CH + '" fill="#EEF0E2"/>';
      m += '<path d="M 0 0 L 560 0 C 470 160 330 260 0 330 Z" fill="' + PRATO + '" opacity=".55"/>';
      m += '<path d="M ' + CW + ' 900 L ' + CW + ' 600 C 840 650 700 760 620 900 Z" fill="#D9CDB8" opacity=".7"/>';
      // la strada che passa davanti ai due ospedali
      m += '<path d="M 1000 140 C 820 220 640 280 560 380 C 470 500 300 700 -20 760" fill="none" stroke="' + C.asph + '" stroke-width="30"/>';
      m += '<path d="M 1000 140 C 820 220 640 280 560 380 C 470 500 300 700 -20 760" fill="none" stroke="' + C.line + '" stroke-width="3" stroke-dasharray="24 18"/>';
      m += popG(t, A.siamo - 0.1, 220, 120, T(0, 0, "Monteverde", { f: "Ser", size: 56, anchor: "middle", fill: C.qd }), 0.35);
      m += popG(t, A.siamo + 0.1, 790, 830, T(0, 0, "Portuense", { f: "Ser", size: 56, anchor: "middle", fill: C.qd }), 0.35);
      // San Camillo
      var sc = popT(t, A.camillo - 0.3, 0.4);
      if (sc.o > 0) m += '<g opacity="' + sc.o + '" transform="translate(760,390) scale(' + sc.s + ')"><rect x="-120" y="-70" width="240" height="140" rx="10" fill="#E8D9C0" stroke="' + C.ink + '" stroke-width="4"/><rect x="-14" y="-40" width="28" height="80" fill="' + C.acc + '"/><rect x="-40" y="-14" width="80" height="28" fill="' + C.acc + '"/></g>';
      m += popG(t, A.camillo - 0.1, 760, 520, tag("SAN CAMILLO", C.ink, C.card, 40, 18, 2), 0.35);
      // il Forlanini
      var fo = popT(t, A.forlanini1 - 0.2, 0.4);
      if (fo.o > 0) m += '<g opacity="' + fo.o + '" transform="translate(330,520) scale(' + fo.s + ')"><rect x="-180" y="-100" width="360" height="200" rx="12" fill="#BDB09A" stroke="' + C.ink + '" stroke-width="5"/><rect x="-60" y="-150" width="120" height="70" fill="#A99D88" stroke="' + C.ink + '" stroke-width="4"/>' + '</g>';
      m += popG(t, A.forlanini1, 330, 690, tag("EX FORLANINI", C.card, C.q, 50, 22, -3), 0.35);
      var pin = popT(t, A.forlanini1 + 0.3, 0.4);
      if (pin.o > 0) m += '<g opacity="' + pin.o + '" transform="translate(330,420) scale(' + pin.s + ')"><path d="M 0 0 C -40 -50 -40 -110 0 -110 C 40 -110 40 -50 0 0 Z" fill="' + C.acc + '" stroke="' + C.ink + '" stroke-width="4"/><circle cx="0" cy="-74" r="14" fill="' + C.card + '"/></g>';
      o += '<g opacity="' + fa + '">' + m + '</g>';
    }
    var fb = P(t, cut, 0.3);
    if (fb > 0) {
      var b = "";
      // corridoi
      var c1 = popT(t, A.corridoi - 0.15, 0.4);
      if (c1.o > 0) b += '<g opacity="' + c1.o + '" transform="translate(180,300) scale(' + c1.s + ')"><rect x="-120" y="-120" width="240" height="240" rx="14" fill="#E9E4D8" stroke="' + C.ink + '" stroke-width="5"/>' +
        '<path d="M -120 -120 L -30 -40 L 30 -40 L 120 -120 M -120 120 L -30 40 L 30 40 L 120 120" fill="none" stroke="' + C.ink + '" stroke-width="3"/><rect x="-30" y="-40" width="60" height="80" fill="#3A3540"/>' +
        '<path d="M -100 -80 L -60 -50 L -60 50 L -100 80 Z M 100 -80 L 60 -50 L 60 50 L 100 80 Z" fill="#B9AE98" stroke="' + C.ink + '" stroke-width="2.5"/></g>';
      b += popG(t, A.corridoi, 180, 485, T(0, 0, "CORRIDOI", { size: 42, anchor: "middle", ls: 1.5 }), 0.35);
      // la chiesa
      var c2 = popT(t, A.chiesa - 0.2, 0.4);
      if (c2.o > 0) b += '<g opacity="' + c2.o + '" transform="translate(490,300) scale(' + c2.s + ')"><path d="M -100 120 L -100 -30 L 0 -110 L 100 -30 L 100 120 Z" fill="#EFE3C8" stroke="' + C.ink + '" stroke-width="5"/>' +
        '<rect x="-6" y="-170" width="12" height="60" fill="' + C.ink + '"/><rect x="-24" y="-152" width="48" height="12" fill="' + C.ink + '"/>' +
        '<path d="M -34 120 L -34 30 A 34 34 0 0 1 34 30 L 34 120 Z" fill="#7A5A3A" stroke="' + C.ink + '" stroke-width="4"/><circle cx="0" cy="-30" r="22" fill="' + C.ql + '" stroke="' + C.ink + '" stroke-width="3"/></g>';
      b += popG(t, A.chiesa, 490, 485, T(0, 0, "UNA CHIESA", { size: 42, anchor: "middle", ls: 1.5 }), 0.35);
      // l'aula magna
      var c3 = popT(t, A.aula - 0.2, 0.4);
      if (c3.o > 0) {
        var aul = '<g opacity="' + c3.o + '" transform="translate(800,300) scale(' + c3.s + ')"><rect x="-120" y="-120" width="240" height="240" rx="14" fill="#E9E4D8" stroke="' + C.ink + '" stroke-width="5"/>';
        aul += '<rect x="-24" y="-96" width="48" height="56" fill="#7A5A3A" stroke="' + C.ink + '" stroke-width="3"/>';
        for (var rr = 0; rr < 4; rr++) for (var cc = 0; cc < 6 - (rr === 0 ? 2 : 0); cc++) {
          var n = 6 - (rr === 0 ? 2 : 0), sx = -((n - 1) * 34) / 2 + cc * 34;
          aul += '<rect x="' + (sx - 12) + '" y="' + (-20 + rr * 32) + '" width="24" height="20" rx="5" fill="' + C.q + '" stroke="' + C.ink + '" stroke-width="2"/>';
        }
        b += aul + '</g>';
      }
      b += popG(t, A.aula, 800, 485, T(0, 0, "L'AULA MAGNA", { size: 42, anchor: "middle", ls: 1.5 }), 0.35);
      var mq = popT(t, A.mq - 0.25, 0.4);
      if (mq.o > 0) b += '<g opacity="' + mq.o + '" transform="translate(490,660) scale(' + mq.s + ')">' + T(0, 0, "170.000", { size: 150, anchor: "middle", fill: C.qd, ls: 4 }) + T(0, 58, "METRI QUADRI", { size: 44, anchor: "middle", ls: 6 }) + '</g>';
      b += popG(t, A.chiusi - 0.05, 490, 838, tag("CHIUSI", C.card, C.acc, 60, 24, -4), 0.35);
      o += '<g opacity="' + fb + '">' + b + '</g>';
    }
    return o;
  };

  // ---------- 3 · 1934: il grande sanatorio ----------
  QN.scene.storia = function (t) {
    var o = QN.sfondoEpoca(t);
    o += QN.timbroSbatte(t, A.anno1934 - 0.1, "1", "DIC", "1934", C.qd);
    var b = eo(P(t, A.dicembre - 0.45, 0.7));
    if (b > 0) {
      o += '<rect y="' + lerp(900, 840, b) + '" width="' + CW + '" height="80" fill="' + PRATO + '" opacity="' + b + '"/>';
      o += '<g opacity="' + b + '">' + ospedale(490, lerp(940, 860, b), 0.85, 0, 0.15) + '</g>';
      // il sole sulle verande: la cura d'aria e di sole
      var su = popT(t, A.tubercolosi - 0.2, 0.5);
      if (su.o > 0) o += '<g opacity="' + su.o + '" transform="translate(120,560) scale(' + su.s + ')"><circle r="46" fill="#F2C14E" stroke="' + C.ink + '" stroke-width="4"/>' +
        [0, 1, 2, 3, 4, 5, 6, 7].map(function (i) { var a = i * Math.PI / 4 + t * 0.4; return '<line x1="' + Math.cos(a) * 60 + '" y1="' + Math.sin(a) * 60 + '" x2="' + Math.cos(a) * 80 + '" y2="' + Math.sin(a) * 80 + '" stroke="' + C.ink + '" stroke-width="5" stroke-linecap="round"/>'; }).join("") + '</g>';
    }
    var f1 = 1 - P(t, A.istituto - 0.45, 0.3);
    if (f1 > 0) {
      o += '<g opacity="' + f1 + '">' + popG(t, A.tubercolosi - 0.3, 430, 300, tag("SANATORIO CONTRO LA TUBERCOLOSI", C.card, C.qd, 40, 18, -2), 0.35);
      o += popG(t, A.avanguardia - 0.2, 400, 410, T(0, 0, "all'avanguardia per l'epoca", { f: "Ser", size: 50, anchor: "middle", fill: C.qd }), 0.35) + '</g>';
    }
    var pl = popT(t, A.istituto - 0.3, 0.45);
    if (pl.o > 0) {
      var st = eo(P(t, A.carlo - 0.45, 0.35));
      o += '<g opacity="' + pl.o + '" transform="translate(450,340) rotate(-2) scale(' + pl.s + ')"><rect x="-370" y="-110" width="740" height="230" rx="16" fill="#FBF7EE" stroke="' + C.ink + '" stroke-width="6"/>' +
        T(0, -30, "ISTITUTO BENITO MUSSOLINI", { size: 48, anchor: "middle", ls: 2, fill: st > 0 ? "#8A8090" : C.ink }) +
        '<line x1="-330" y1="-46" x2="' + lerp(-330, 330, st) + '" y2="-46" stroke="' + C.acc + '" stroke-width="7" stroke-linecap="round"/>' +
        '<g opacity="' + clamp(st * 2 - 0.6) + '">' + T(0, 62, "CARLO FORLANINI", { size: 62, anchor: "middle", ls: 3, fill: C.q }) + '</g></g>';
      o += popG(t, A.carlo + 0.1, 710, 525, tag("UN MEDICO", C.card, C.ink, 36, 16, 3), 0.35);
    }
    return o;
  };

  // ---------- 4 · 2008: la legge ----------
  QN.scene.legge = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.paper + '"/>' + QN.retino(CW, CH, 0.06);
    var d = popT(t, A.nel2008 - 0.25, 0.45);
    if (d.o > 0) {
      var r = '<g opacity="' + d.o + '" transform="translate(490,480) rotate(-2) scale(' + d.s + ')"><rect x="-320" y="-330" width="640" height="660" rx="10" fill="#FFFDF7" stroke="' + C.ink + '" stroke-width="6"/>';
      r += T(0, -240, "LEGGE REGIONALE", { size: 54, anchor: "middle", ls: 3 });
      r += '<line x1="-250" y1="-205" x2="250" y2="-205" stroke="' + C.ink + '" stroke-width="3"/>';
      [-160, -120, -80].forEach(function (yy, i) { r += '<rect x="-250" y="' + yy + '" width="' + [500, 440, 470][i] + '" height="14" rx="7" fill="#D8D2C4"/>'; });
      var hl = eo(P(t, A.legge + 0.5, 2.4));
      if (hl > 0) r += '<rect x="-262" y="-40" width="' + 524 * hl + '" height="170" rx="10" fill="' + GIALLO + '" opacity=".75"/>';
      var tx = P(t, A.legge + 0.3, 0.4);
      r += '<g opacity="' + tx + '">' + T(0, 10, "il Forlanini", { f: "Ser", size: 50, anchor: "middle", fill: C.qd }) +
        T(0, 66, "non sarà più destinato", { f: "Ser", size: 44, anchor: "middle" }) + T(0, 118, "alla sanità", { f: "Ser", size: 44, anchor: "middle" }) + '</g>';
      [170, 210, 250].forEach(function (yy, i) { r += '<rect x="-250" y="' + yy + '" width="' + [420, 300, 360][i] + '" height="14" rx="7" fill="#D8D2C4"/>'; });
      o += r + '</g>';
    }
    o += popG(t, A.nel2008 - 0.05, 770, 150, tag("2008", C.card, C.qd, 60, 24, 5), 0.35);
    var cr = popT(t, A.sanita1 - 0.1, 0.35);
    if (cr.o > 0) o += '<g opacity="' + cr.o + '" transform="translate(720,760) rotate(-8) scale(' + cr.s + ')"><circle r="66" fill="#FBF7EE" stroke="' + C.ink + '" stroke-width="5"/><rect x="-14" y="-42" width="28" height="84" fill="' + C.acc + '"/><rect x="-42" y="-14" width="84" height="28" fill="' + C.acc + '"/><line x1="-60" y1="60" x2="60" y2="-60" stroke="' + C.ink + '" stroke-width="10" stroke-linecap="round"/></g>';
    return o;
  };

  // ---------- 5 · IL DETTAGLIO: il furto di rame ----------
  QN.scene.dettaglio = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.card + '"/>' + QN.retino(CW, CH, 0.05);
    var a1 = 1 - P(t, A.giugno - 0.45, 0.3);
    if (a1 > 0) o += '<g opacity="' + a1 + '">' + popG(t, A.dett + 0.05, 490, 450, tag("IL DETTAGLIO", C.card, C.acc, 64, 28, -4), 0.35) + '</g>';
    var fb = P(t, A.giugno - 0.45, 0.35);
    if (fb > 0) {
      var b = '<rect y="650" width="' + CW + '" height="250" fill="' + PRATO + '" opacity=".6"/>';
      b += popG(t, A.giugno - 0.2, 490, 120, tag("GIUGNO 2015", C.card, C.qd, 54, 22, -3), 0.35);
      var luce = 1 - P(t, A.corrente - 0.25, 0.3);
      b += ospedale(690, 650, 0.48, 0.35, luce);
      // il palo e il cavo di rame
      b += '<rect x="132" y="300" width="18" height="350" fill="#6B6670" stroke="' + C.ink + '" stroke-width="3"/><rect x="104" y="300" width="74" height="14" fill="#6B6670" stroke="' + C.ink + '" stroke-width="3"/>';
      var cut = P(t, A.rame - 0.05, 0.2), via = eo(P(t, A.rame + 0.15, 0.8));
      if (cut <= 0) b += '<path d="M 170 310 Q 330 430 500 520" fill="none" stroke="' + RAME + '" stroke-width="9"/>';
      else {
        b += '<path d="M 170 310 Q 210 360 222 420" fill="none" stroke="' + RAME + '" stroke-width="9" stroke-linecap="round"/>';
        b += '<path d="M 500 520 Q 440 520 420 560" fill="none" stroke="' + RAME + '" stroke-width="9" stroke-linecap="round"/>';
        // il pezzo rubato vola via
        b += '<g opacity="' + (1 - via) + '" transform="translate(' + lerp(0, -260, via) + ',' + lerp(0, -200, via) + ')"><path d="M 240 400 Q 330 440 400 480" fill="none" stroke="' + RAME + '" stroke-width="9" stroke-linecap="round"/></g>';
      }
      // la tronchese
      var tr = popT(t, A.rame - 0.45, 0.3), chiude = eo(P(t, A.rame - 0.15, 0.15));
      if (tr.o > 0) b += '<g opacity="' + tr.o * (1 - P(t, A.rame + 0.6, 0.3)) + '" transform="translate(320,425) scale(' + tr.s + ')"><g transform="rotate(' + lerp(-22, -6, chiude) + ')"><rect x="-8" y="0" width="16" height="110" rx="8" fill="' + C.acc + '" stroke="' + C.ink + '" stroke-width="3"/><path d="M -8 0 L -4 -40 L 6 -40 L 8 0 Z" fill="#8A8590" stroke="' + C.ink + '" stroke-width="3"/></g>' +
        '<g transform="rotate(' + lerp(22, 6, chiude) + ')"><rect x="-8" y="0" width="16" height="110" rx="8" fill="' + C.acc + '" stroke="' + C.ink + '" stroke-width="3"/><path d="M -8 0 L -6 -40 L 4 -40 L 8 0 Z" fill="#8A8590" stroke="' + C.ink + '" stroke-width="3"/></g></g>';
      var sp = P(t, A.rame - 0.05, 0.4);
      if (sp > 0 && sp < 1) for (var i = 0; i < 6; i++) { var a = i * 1.05; b += '<line x1="' + (230 + Math.cos(a) * 20 * sp) + '" y1="' + (420 + Math.sin(a) * 20 * sp) + '" x2="' + (230 + Math.cos(a) * 46 * sp) + '" y2="' + (420 + Math.sin(a) * 46 * sp) + '" stroke="#F2C14E" stroke-width="5" opacity="' + (1 - sp) + '"/>'; }
      b += popG(t, A.rame - 0.1, 260, 240, tag("FURTO DI RAME", C.card, RAME, 46, 20, -4), 0.35);
      b += '<g opacity="' + (1 - P(t, A.estate - 0.35, 0.3)) + '">' + popG(t, A.corrente - 0.1, 700, 300, tag("SENZA CORRENTE", C.card, C.ink, 44, 18, 3), 0.35) + '</g>';
      // la chiusura accelera, poi via gli ultimi reparti
      var ac = 1 - P(t, A.estate - 0.35, 0.3);
      b += '<g opacity="' + ac + '">' + popG(t, A.accelera - 0.15, 490, 770, tag("LA CHIUSURA ACCELERA ▸▸", C.card, C.acc, 46, 20, -2), 0.35) + '</g>';
      for (var k = 0; k < 3; k++) {
        var pr = P(t, A.estate + k * 0.45, 2.2);
        if (pr > 0 && pr < 1) b += lettino(lerp(700, 1080, eio(pr)), 700, 0.8);
      }
      b += popG(t, A.estate - 0.1, 490, 820, T(0, 0, "in estate, via gli ultimi reparti", { f: "Ser", size: 48, anchor: "middle", fill: C.qd }), 0.35);
      o += '<g opacity="' + fb + '">' + b + '</g>';
    }
    return o;
  };

  // ---------- 6 · POI: i progetti, la Regione, lo Stato ----------
  QN.scene.poi = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + SKY + '"/><rect y="860" width="' + CW + '" height="40" fill="' + PRATO + '"/>';
    o += QN.albero(70, 780, 70, 1) + QN.albero(915, 790, 74, 1);
    o += ospedale(490, 880, 0.8, 1);
    var fp = 1 - P(t, A.anno2025 - 0.45, 0.3);
    if (fp > 0) {
      var p = "";
      var c1 = popT(t, A.agenzia - 0.25, 0.4);
      if (c1.o > 0) p += '<g opacity="' + c1.o * (A.cittadella - 0.3 < t ? 0.7 : 1) + '" transform="translate(300,210) rotate(-3) scale(' + c1.s + ')"><rect x="-250" y="-90" width="500" height="170" rx="22" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5" stroke-dasharray="16 10"/>' +
        T(0, -18, "AGENZIA EUROPEA", { size: 50, anchor: "middle", ls: 2, fill: C.q }) + T(0, 46, "per la ricerca", { f: "Ser", size: 44, anchor: "middle", fill: C.qd }) + '</g>';
      var c2 = popT(t, A.cittadella - 0.25, 0.4);
      if (c2.o > 0) p += '<g opacity="' + c2.o + '" transform="translate(660,400) rotate(3) scale(' + c2.s + ')"><rect x="-270" y="-90" width="540" height="170" rx="22" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5" stroke-dasharray="16 10"/>' +
        T(0, -18, "CITTADELLA", { size: 50, anchor: "middle", ls: 2, fill: C.q }) + T(0, 46, "degli uffici pubblici", { f: "Ser", size: 44, anchor: "middle", fill: C.qd }) + '</g>';
      o += '<g opacity="' + fp + '">' + p + '</g>';
    }
    var fs = P(t, A.anno2025 - 0.45, 0.3);
    if (fs > 0) {
      var s = popG(t, A.anno2025 - 0.2, 490, 110, tag("2025 · UN DECRETO", C.card, C.qd, 50, 22, -3), 0.35);
      var rg = popT(t, A.regione - 0.25, 0.4);
      if (rg.o > 0) s += '<g opacity="' + rg.o + '" transform="translate(230,260) scale(' + rg.s + ')">' + tag("REGIONE LAZIO", C.ink, C.card, 44, 20, -2) + '</g>';
      var fr = eo(P(t, A.regione + 0.1, 0.6));
      if (fr > 0) s += '<path d="M 420 262 L ' + lerp(420, 600, fr) + ' 262" stroke="' + C.ink + '" stroke-width="8" stroke-linecap="round"/>' + (fr > 0.9 ? '<path d="M 588 244 L 618 262 L 588 280" fill="none" stroke="' + C.ink + '" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>' : "");
      s += popG(t, A.stato - 0.2, 760, 262, tag("STATO", C.card, C.q, 56, 24, 3), 0.35);
      var bu = popT(t, A.governo - 0.25, 0.45);
      if (bu.o > 0) s += '<g opacity="' + bu.o + '" transform="translate(490,450) scale(' + bu.s + ')"><path d="M -360 -80 Q -360 -100 -340 -100 L 340 -100 Q 360 -100 360 -80 L 360 60 Q 360 80 340 80 L 60 80 L 0 130 L 10 80 L -340 80 Q -360 80 -360 60 Z" fill="#FFFDF7" stroke="' + C.ink + '" stroke-width="5"/>' +
        T(0, -22, "PER ORA,", { size: 50, anchor: "middle", ls: 2, fill: C.qd }) + T(0, 44, "NESSUN INTERVENTO PREVISTO", { size: 48, anchor: "middle", ls: 1 }) + '</g>';
      s += popG(t, A.aprile - 0.15, 240, 360, tag("APRILE 2026", C.card, C.acc, 38, 16, -5), 0.35);
      o += '<g opacity="' + fs + '">' + s + '</g>';
    }
    return o;
  };

  // ---------- 7 · RISPOSTA ----------
  QN.scene.risposta = function (t) {
    var o = '<rect width="490" height="430" fill="' + C.past + '"/>' + ospedale(245, 400, 0.52, 0, 1);
    o += '<rect x="490" width="490" height="430" fill="' + SKY + '"/>' + ospedale(735, 400, 0.52, 1);
    o += '<g transform="translate(130,70)">' + tag("1934", C.card, C.qd, 40, 16, -4) + '</g>';
    o += '<g transform="translate(860,70)">' + tag("OGGI", C.card, C.tree2, 40, 16, 4) + '</g>';
    o += '<line x1="490" y1="0" x2="490" y2="430" stroke="' + C.ink + '" stroke-width="5"/>';
    o += '<rect y="430" width="' + CW + '" height="470" fill="' + C.card + '" opacity=".97"/><line x1="0" y1="430" x2="' + CW + '" y2="430" stroke="' + C.ink + '" stroke-width="5"/>';
    o += popG(t, A.risp - 0.05, 490, 545, QN.marchio(0, 0, 100, { anchor: "middle", maxW: 880 }), 0.35);
    o += popG(t, A.lasciato - 0.45, 490, 652, T(0, 0, "la sanità lo ha lasciato", { f: "Ser", size: 66, fill: C.qd, anchor: "middle" }), 0.35);
    o += popG(t, A.ildopo - 0.35, 490, 755, T(0, 0, "PER IL DOPO, FINORA", { size: 58, anchor: "middle", ls: 2 }), 0.35);
    o += popG(t, A.nessun - 0.3, 490, 852, T(0, 0, "nessun progetto partito", { f: "Ser", size: 66, fill: C.q, anchor: "middle" }), 0.35);
    return o;
  };
})();
