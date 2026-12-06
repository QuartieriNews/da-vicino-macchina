/* ==========================================================================
   "Perché qui?" n.1 · MONTEVERDE — il mercato di Porta Portese e l'albo degli hobbisti
   Illustrazioni della puntata. Cartolina 980 × 900 px, t = secondi del video,
   A.<ancora> = tempi delle parole (puntata.json → "ancore").
   ========================================================================== */
(function () {
  "use strict";
  var C = QN.C, A = QN.A, CW = QN.CW, CH = QN.CH;
  var clamp = QN.clamp, lerp = QN.lerp, P = QN.P, eo = QN.eo, eio = QN.eio, bk = QN.bk;
  var T = QN.T, G = QN.G, popT = QN.popT, popG = QN.popG, tag = QN.tag;

  QN.periodo = function (t) {
    if (t >= A.torniamo && t < A.da1) return { testo: "1945", colore: C.qd };
    if (t >= A.da1 && t < A.nel) return { testo: "DAL 1945", colore: C.qd };
    if (t >= A.nel && t < A.risp) return { testo: "2026", colore: C.qd };
    return { testo: "OGGI", colore: C.tree2 };
  };

  // colori della puntata
  var SKY = "#E6EEE8", PIETRA = "#E7DCC4", PIETRA2 = "#CDBF9F", PIETRA3 = "#B3A37F", STRADA = "#CFCAC0", STRADA2 = "#BDB7AB";
  var TENDE = ["#C8553D", "#2F7FB0", "#D9A441", "#3E9A7E", "#7A5C9E", "#C8553D"];
  var SEPPIA = "#8C7356", SEPPIA2 = "#6E5940";
  var VERDE = "#4F9A62";

  function h(i) { var x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); }

  // Porta Portese stilizzata: base al centro in (x, base), scala s
  function porta(x, base, s, col) {
    col = col || PIETRA;
    var w = 300 * s, hh = 220 * s, o = '<g transform="translate(' + x + ',' + base + ')">';
    o += '<rect x="' + -w / 2 + '" y="' + -hh + '" width="' + w + '" height="' + hh + '" fill="' + col + '" stroke="' + C.ink + '" stroke-width="' + 4 + '"/>';
    // cornicione e attico
    o += '<rect x="' + (-w / 2 - 14 * s) + '" y="' + (-hh - 22 * s) + '" width="' + (w + 28 * s) + '" height="' + 22 * s + '" fill="' + PIETRA2 + '" stroke="' + C.ink + '" stroke-width="4"/>';
    o += '<rect x="' + (-w * 0.3) + '" y="' + (-hh - 62 * s) + '" width="' + w * 0.6 + '" height="' + 40 * s + '" fill="' + col + '" stroke="' + C.ink + '" stroke-width="4"/>';
    o += '<circle cx="0" cy="' + (-hh - 42 * s) + '" r="' + 13 * s + '" fill="' + PIETRA3 + '" stroke="' + C.ink + '" stroke-width="3"/>';
    // lesene
    [-0.42, -0.24, 0.24, 0.42].forEach(function (k) { o += '<rect x="' + (k * w - 9 * s) + '" y="' + -hh + '" width="' + 18 * s + '" height="' + hh + '" fill="' + PIETRA2 + '"/>'; });
    // arco
    var aw = 64 * s, ah = 150 * s;
    o += '<path d="M ' + -aw + ' 0 L ' + -aw + ' ' + (-ah + aw) + ' A ' + aw + ' ' + aw + ' 0 0 1 ' + aw + ' ' + (-ah + aw) + ' L ' + aw + ' 0 Z" fill="' + C.ink + '" opacity=".78"/>';
    return o + '</g>';
  }

  // banco con la tenda a strisce (base al centro in x, base), largo w
  function banco(x, base, w, col, seed) {
    var hh = w * 0.62, o = '<g transform="translate(' + x + ',' + base + ')">';
    o += '<line x1="' + (-w / 2 + 6) + '" y1="0" x2="' + (-w / 2 + 6) + '" y2="' + -hh + '" stroke="' + C.ink + '" stroke-width="4"/><line x1="' + (w / 2 - 6) + '" y1="0" x2="' + (w / 2 - 6) + '" y2="' + -hh + '" stroke="' + C.ink + '" stroke-width="4"/>';
    // tenda
    var tw = w + 12, n = 6;
    for (var i = 0; i < n; i++) o += '<path d="M ' + (-tw / 2 + i * tw / n) + ' ' + -hh + ' L ' + (-tw / 2 + (i + 1) * tw / n) + ' ' + -hh + ' L ' + (-tw / 2 + (i + 1) * tw / n) + ' ' + (-hh + w * 0.16) + ' Q ' + (-tw / 2 + (i + 0.5) * tw / n) + ' ' + (-hh + w * 0.24) + ' ' + (-tw / 2 + i * tw / n) + ' ' + (-hh + w * 0.16) + ' Z" fill="' + (i % 2 ? C.card : col) + '" stroke="' + C.ink + '" stroke-width="2.5"/>';
    // tavolo con la merce
    o += '<rect x="' + -w / 2 + '" y="' + (-w * 0.26) + '" width="' + w + '" height="' + w * 0.26 + '" fill="' + col + '" opacity=".35"/>';
    o += '<rect x="' + -w / 2 + '" y="' + (-w * 0.28) + '" width="' + w + '" height="10" fill="' + C.ink + '" opacity=".6"/>';
    for (var k = 0; k < 4; k++) {
      var ox = -w / 2 + 12 + k * (w - 24) / 4, oh = 10 + h(seed + k) * 22;
      o += '<rect x="' + ox + '" y="' + (-w * 0.28 - oh) + '" width="' + ((w - 24) / 4 - 6) + '" height="' + oh + '" rx="3" fill="' + TENDE[(seed + k) % 6] + '" stroke="' + C.ink + '" stroke-width="2"/>';
    }
    return o + '</g>';
  }

  // oggetti degli hobbisti (centro in 0,0)
  var OGG = {
    disco: function (s) { return '<circle r="' + 34 * s + '" fill="' + C.ink + '"/><circle r="' + 22 * s + '" fill="none" stroke="#4A4452" stroke-width="2"/><circle r="' + 10 * s + '" fill="' + C.acc + '"/>'; },
    lampada: function (s) { return '<path d="M ' + -26 * s + ' ' + -10 * s + ' L ' + -14 * s + ' ' + -44 * s + ' L ' + 14 * s + ' ' + -44 * s + ' L ' + 26 * s + ' ' + -10 * s + ' Z" fill="#E9C46A" stroke="' + C.ink + '" stroke-width="3"/><rect x="' + -3 * s + '" y="' + -10 * s + '" width="' + 6 * s + '" height="' + 34 * s + '" fill="' + C.ink + '"/><rect x="' + -16 * s + '" y="' + 22 * s + '" width="' + 32 * s + '" height="' + 8 * s + '" fill="' + C.ink + '"/>'; },
    libri: function (s) { return [0, 1, 2].map(function (i) { return '<rect x="' + (-30 + i * 4) * s + '" y="' + (8 - i * 16) * s + '" width="' + 60 * s + '" height="' + 14 * s + '" fill="' + ["#2F7FB0", "#C8553D", "#3E9A7E"][i] + '" stroke="' + C.ink + '" stroke-width="2"/>'; }).join(""); },
    scatola: function (s) { return '<rect x="' + -40 * s + '" y="' + -26 * s + '" width="' + 80 * s + '" height="' + 52 * s + '" fill="#C9A46B" stroke="' + C.ink + '" stroke-width="3"/><path d="M ' + -40 * s + ' ' + -26 * s + ' l 18 ' + -18 * s + ' M ' + 40 * s + ' ' + -26 * s + ' l -18 ' + -18 * s + '" stroke="' + C.ink + '" stroke-width="3"/>'; },
    macchina: function (s) { return '<rect x="' + -34 * s + '" y="' + -20 * s + '" width="' + 68 * s + '" height="' + 42 * s + '" rx="' + 6 * s + '" fill="#4A4452" stroke="' + C.ink + '" stroke-width="3"/><circle r="' + 14 * s + '" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="3"/><rect x="' + 14 * s + '" y="' + -28 * s + '" width="' + 14 * s + '" height="' + 8 * s + '" fill="#4A4452"/>'; },
    monete: function (s) { return [0, 1, 2].map(function (i) { return '<circle cx="' + (i - 1) * 24 * s + '" cy="' + (i % 2) * 6 * s + '" r="' + 14 * s + '" fill="#D9A441" stroke="' + C.ink + '" stroke-width="2"/>'; }).join(""); }
  };
  function oggetto(nome, x, y, s, k) {
    if (k.o <= 0) return "";
    return '<g opacity="' + k.o + '" transform="translate(' + x + ',' + y + ') scale(' + k.s + ')">' + OGG[nome](s) + '</g>';
  }

  // telo per terra (centro in x, y), largo w
  function telo(x, y, w, col) {
    return '<path d="M ' + (x - w / 2) + ' ' + (y - 30) + ' L ' + (x + w / 2) + ' ' + (y - 36) + ' L ' + (x + w / 2 + 14) + ' ' + (y + 40) + ' L ' + (x - w / 2 - 10) + ' ' + (y + 44) + ' Z" fill="' + col + '" stroke="' + C.ink + '" stroke-width="3"/>';
  }

  function cartellino(testo, size, col, w) {
    w = w || testo.length * size * 0.46 + 70;
    return '<rect x="' + -w / 2 + '" y="' + -size * 1.05 + '" width="' + w + '" height="' + size * 1.5 + '" rx="22" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="4"/>' +
      T(0, size * 0.12, testo, { f: "Ser", size: size, fill: col || C.qd, anchor: "middle" });
  }

  function timbroRosso(t, t0, testo, x, y, size, rot) {
    var p = P(t, t0, 0.3);
    if (p <= 0) return "";
    var w = testo.length * size * 0.53 + 80;
    return '<g opacity="' + clamp(p * 4) + '" transform="translate(' + x + ',' + y + ') rotate(' + (rot || -8) + ') scale(' + lerp(2.4, 1, eo(p)) + ')"><rect x="' + -w / 2 + '" y="' + -size * 1.1 + '" width="' + w + '" height="' + size * 1.75 + '" rx="14" fill="' + C.card + '" fill-opacity=".88" stroke="' + C.acc + '" stroke-width="8"/>' +
      T(0, size * 0.2, testo, { size: size, fill: C.acc, anchor: "middle", ls: 2 }) + '</g>';
  }

  // ---------- 1 · GANCIO: la domenica a Porta Portese ----------
  QN.scene.gancio = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + SKY + '"/>';
    o += '<path d="M 0 520 C 200 470 380 500 560 470 C 740 440 880 470 980 450 L 980 660 L 0 660 Z" fill="#9DBB8C"/>';
    o += porta(490, 660, 1.05);
    o += '<rect y="660" width="' + CW + '" height="240" fill="' + STRADA + '"/>';
    // gente che passa
    for (var i = 0; i < 6; i++) {
      var px = ((i * 190 + t * (i % 2 ? 38 : -30)) % 1100 + 1100) % 1100 - 60;
      o += '<g opacity=".8"><circle cx="' + px + '" cy="676" r="13" fill="' + C.ink + '"/><rect x="' + (px - 12) + '" y="690" width="24" height="46" rx="10" fill="' + TENDE[i] + '"/></g>';
    }
    // banchi in primo piano
    for (i = 0; i < 5; i++) {
      var k = P(t, 0.2 + i * 0.12, 0.35);
      if (k > 0) o += '<g opacity="' + clamp(k * 3) + '" transform="translate(0,' + lerp(40, 0, eo(k)) + ')">' + banco(98 + i * 196, 890, 184, TENDE[i], i * 7) + '</g>';
    }
    var l1 = popT(t, -1, 0.35), l2 = popT(t, A.grande - 0.12, 0.35), l3 = popT(t, A.proprio - 0.1, 0.4);
    var th = lerp(lerp(128, 214, eo(P(t, A.grande - 0.16, 0.3))), 318, eo(P(t, A.proprio - 0.12, 0.3)));
    o += '<g transform="translate(40,40) rotate(-2)">' +
      '<rect width="900" height="' + th + '" rx="26" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5" opacity="' + l1.o + '"/>' +
      G(T(36, 92, "PERCHÉ IL MERCATO", { size: 74 }), "", l1.o) +
      G(T(36, 180, "PIÙ GRANDE DI ROMA", { size: 74 }), "", l2.o) +
      G(T(36, 282, 'sta proprio qui<tspan fill="' + C.acc + '">?</tspan>', { f: "Ser", size: 100, fill: C.q }), "", l3.o) + "</g>";
    return o;
  };

  // ---------- 2 · LUOGO: la mappa, dalla porta a piazza Ippolito Nievo ----------
  var GX = 700, GY = 640, NX = 330, NY = 470; // porta e piazza Nievo (posizioni indicative)
  QN.scene.luogo = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.card + '"/>';
    for (var i = 1; i < 10; i++) o += '<line x1="' + i * 100 + '" y1="0" x2="' + i * 100 + '" y2="' + CH + '" stroke="' + C.ink + '" stroke-opacity=".05" stroke-width="2"/>';
    for (i = 1; i < 9; i++) o += '<line x1="0" y1="' + i * 100 + '" x2="' + CW + '" y2="' + i * 100 + '" stroke="' + C.ink + '" stroke-opacity=".05" stroke-width="2"/>';
    // la collina di Monteverde Vecchio
    var mv = eo(P(t, A.monteverde - 0.3, 0.7));
    o += '<g opacity="' + (0.25 + 0.75 * mv) + '">';
    [[200, 260, 260, 190], [200, 260, 190, 135], [200, 260, 120, 85]].forEach(function (c, k) {
      o += '<ellipse cx="' + c[0] + '" cy="' + c[1] + '" rx="' + c[2] + '" ry="' + c[3] + '" fill="' + C.ql + '" fill-opacity="' + (0.35 + k * 0.15) + '" stroke="' + C.q + '" stroke-opacity=".5" stroke-width="3"/>';
    });
    o += '</g>';
    o += popG(t, A.monteverde - 0.1, 200, 250, T(0, 0, "Monteverde", { f: "Ser", size: 54, fill: C.qd, anchor: "middle" }) + T(0, 52, "VECCHIO", { size: 40, fill: C.qd, anchor: "middle", ls: 6 }), 0.4);
    // il Tevere
    o += '<path d="M 900 -20 C 820 160 960 300 880 470 C 820 600 900 760 840 920" fill="none" stroke="' + C.water + '" stroke-width="40" stroke-linecap="round"/>';
    // le strade
    o += '<path d="M ' + GX + ' ' + GY + ' L 640 -10" stroke="' + C.ink + '" stroke-opacity=".25" stroke-width="16" stroke-linecap="round"/>';
    o += '<path d="M ' + GX + ' ' + GY + ' C 600 600 450 530 ' + NX + ' ' + NY + '" fill="none" stroke="' + C.ink + '" stroke-opacity=".3" stroke-width="22" stroke-linecap="round"/>';
    o += '<path d="M ' + GX + ' ' + GY + ' L 560 920" stroke="' + C.ink + '" stroke-opacity=".25" stroke-width="16" stroke-linecap="round"/>';
    // la distesa di banchi lungo la strada
    var ds = P(t, A.distesa - 0.3, 1.0);
    for (i = 0; i < 26; i++) {
      var u = i / 25, side = i % 2 ? 1 : -1;
      var bx = Math.pow(1 - u, 3) * GX + 3 * Math.pow(1 - u, 2) * u * 600 + 3 * (1 - u) * u * u * 450 + u * u * u * NX;
      var by = Math.pow(1 - u, 3) * GY + 3 * Math.pow(1 - u, 2) * u * 600 + 3 * (1 - u) * u * u * 530 + u * u * u * NY;
      var q = P(t, A.distesa - 0.3 + u * 0.9, 0.3);
      if (q > 0 && ds > 0) o += '<rect x="' + (bx - 13) + '" y="' + (by - 13 + side * 26) + '" width="26" height="22" rx="4" fill="' + TENDE[i % 6] + '" stroke="' + C.ink + '" stroke-width="2.5" transform="scale(1)" opacity="' + clamp(q * 3) + '"/>';
    }
    // la porta
    var gp = popT(t, A.portese - 0.2, 0.4);
    if (gp.o > 0) o += '<g opacity="' + gp.o + '" transform="translate(' + GX + ',' + (GY + 30) + ') scale(' + gp.s * 0.36 + ')">' + porta(0, 0, 1) + '</g>';
    o += popG(t, A.portese + 0.05, 700, 790, tag("PORTA PORTESE", C.card, C.q, 50, 24, -2), 0.35);
    // piazza Ippolito Nievo
    var pd = P(t, A.nievo - 0.2, 0.45), pdy = lerp(-160, 0, bk(pd));
    if (pd > 0) o += '<g transform="translate(' + NX + ',' + (NY + pdy) + ')" opacity="' + clamp(pd * 3) + '"><ellipse cx="0" cy="6" rx="22" ry="7" fill="' + C.ink + '" opacity=".25"/><path d="M 0 0 C -10 -26 -42 -46 -42 -78 A 42 42 0 1 1 42 -78 C 42 -46 10 -26 0 0 Z" fill="' + C.q + '" stroke="' + C.ink + '" stroke-width="5"/><circle cy="-80" r="15" fill="' + C.card + '"/></g>';
    o += popG(t, A.nievo + 0.1, 330, 620, tag("PIAZZA IPPOLITO NIEVO", C.ink, C.card, 38, 18, 2), 0.35);
    return o;
  };

  // ---------- 3 · DOPOGUERRA: 1945, il mercato nero, la porta ----------
  QN.scene.dopoguerra = function (t) {
    var o = QN.sfondoEpoca(t);
    var cut = A.nero - 0.3;
    var fa = 1 - P(t, cut, 0.35);
    if (fa > 0) {
      var a = "";
      var k = popT(t, A.anno - 0.25, 0.4);
      a += '<g opacity="' + k.o + '" transform="translate(490,300) rotate(-4) scale(' + k.s + ')"><rect x="-300" y="-170" width="600" height="300" rx="26" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="6"/>' + T(0, 70, "1945", { size: 230, anchor: "middle", fill: C.qd, ls: 8 }) + '</g>';
      a += popG(t, A.guerra - 0.2, 490, 540, cartellino("la guerra è appena finita", 52, SEPPIA2, 680), 0.4);
      // il baratto: una radio e un sacco di farina che si scambiano
      var b = eio(P(t, A.baratta - 0.2, 0.9)), bo = clamp(P(t, A.baratta - 0.4, 0.3) * 3);
      if (bo > 0) {
        var x1 = lerp(300, 680, b), x2 = lerp(680, 300, b);
        a += '<g opacity="' + bo + '">';
        a += '<g transform="translate(' + x1 + ',' + (730 - Math.sin(b * Math.PI) * 60) + ')"><rect x="-56" y="-40" width="112" height="80" rx="12" fill="' + SEPPIA + '" stroke="' + C.ink + '" stroke-width="4"/><circle cx="-20" cy="0" r="22" fill="' + C.past2 + '" stroke="' + C.ink + '" stroke-width="3"/><rect x="14" y="-20" width="30" height="8" fill="' + C.ink + '"/><rect x="14" y="0" width="30" height="8" fill="' + C.ink + '"/></g>';
        a += '<g transform="translate(' + x2 + ',' + (730 + Math.sin(b * Math.PI) * 60) + ')"><path d="M -44 40 C -54 -10 -40 -40 -20 -46 L 20 -46 C 40 -40 54 -10 44 40 Z" fill="#E9DFC6" stroke="' + C.ink + '" stroke-width="4"/>' + T(0, 14, "FARINA", { size: 24, anchor: "middle", fill: SEPPIA2 }) + '</g>';
        a += '<path d="M 420 650 Q 490 610 560 650" fill="none" stroke="' + C.acc + '" stroke-width="6" stroke-linecap="round"/><path d="M 560 650 l -16 -2 l 8 -12 z" fill="' + C.acc + '"/>';
        a += '<path d="M 560 810 Q 490 850 420 810" fill="none" stroke="' + C.acc + '" stroke-width="6" stroke-linecap="round"/><path d="M 420 810 l 16 2 l -8 12 z" fill="' + C.acc + '"/>';
        a += '</g>';
      }
      o += '<g opacity="' + fa + '">' + a + '</g>';
    }
    var fb = P(t, cut, 0.35);
    if (fb > 0) {
      var c = "";
      // il Tevere e i due posti (posizioni indicative)
      c += '<path d="M 780 -20 C 640 120 700 260 600 380 C 520 480 640 600 560 720 C 500 810 560 880 520 930" fill="none" stroke="' + SEPPIA + '" stroke-opacity=".55" stroke-width="40" stroke-linecap="round"/>';
      var cx = 820, cy = 220, px = 360, py = 690;
      var cp = popT(t, A.nero - 0.1, 0.4);
      if (cp.o > 0) c += '<g opacity="' + cp.o + '" transform="translate(' + cx + ',' + cy + ') scale(' + cp.s + ')"><circle r="46" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5"/><circle r="18" fill="' + C.ink + '"/></g>';
      c += popG(t, A.nero - 0.05, 650, 100, tag("IL MERCATO NERO", C.card, C.ink, 54, 26, -3), 0.35);
      c += popG(t, A.campo - 0.1, 740, 320, cartellino("Campo de' Fiori", 46, SEPPIA2, 400), 0.35);
      // la freccia che si sposta
      var ar = eio(P(t, A.sposta - 0.15, 1.1));
      if (ar > 0) {
        var dpath = "M " + cx + " " + (cy + 50) + " C 760 480 560 560 " + (px + 90) + " " + (py - 30);
        c += '<path d="' + dpath + '" fill="none" stroke="' + C.acc + '" stroke-width="10" stroke-dasharray="' + (720 * ar) + ' 2000" stroke-linecap="round"/>';
        if (ar > 0.95) c += '<path d="M ' + (px + 90) + ' ' + (py - 30) + ' l 34 -10 l -12 30 z" fill="' + C.acc + '"/>';
      }
      // la porta e lo spiazzo
      var sp = P(t, A.spiazzo - 0.25, 0.5);
      if (sp > 0) c += '<ellipse cx="' + px + '" cy="' + (py + 70) + '" rx="' + 220 * eo(sp) + '" ry="' + 60 * eo(sp) + '" fill="' + C.past2 + '" stroke="' + SEPPIA2 + '" stroke-width="4" stroke-dasharray="12 10"/>';
      var gp = popT(t, A.sposta + 0.6, 0.45);
      if (gp.o > 0) c += '<g opacity="' + gp.o + '" transform="translate(' + px + ',' + (py + 60) + ') scale(' + gp.s * 0.85 + ')">' + porta(0, 0, 1, "#E3D3B4") + '</g>';
      c += popG(t, A.seicentesca - 0.2, 360, 850, tag("LA PORTA DEL SEICENTO", C.card, SEPPIA2, 44, 20, -2), 0.35);
      o += '<g opacity="' + fb + '">' + c + '</g>';
    }
    return o;
  };

  // ---------- 4 · DA ALLORA, OGNI DOMENICA: il calendario che corre ----------
  QN.scene.domeniche = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.ql + '"/>' + QN.retino(CW, CH, 0.06);
    var p = eio(P(t, A.da1 + 0.2, A.dett - A.da1 - 0.6));
    var anno = Math.round(lerp(1945, 2026, p));
    // fogli che volano via
    for (var i = 0; i < 4; i++) {
      var f = ((t - A.da1) * 3.2 + i / 4) % 1;
      if (p > 0 && p < 1) o += '<g opacity="' + (1 - f) * 0.8 + '" transform="translate(' + (490 + f * 380) + ',' + (470 - f * 260) + ') rotate(' + (f * 50) + ')"><rect x="-200" y="-230" width="400" height="460" rx="18" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="4"/></g>';
    }
    var k = popT(t, A.da1 - 0.1, 0.4);
    o += '<g opacity="' + k.o + '" transform="translate(490,470) rotate(-3) scale(' + k.s + ')"><rect x="-230" y="-260" width="460" height="520" rx="22" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="6"/>' +
      '<rect x="-230" y="-260" width="460" height="110" rx="22" fill="' + C.q + '"/><rect x="-230" y="-180" width="460" height="30" fill="' + C.q + '"/>' +
      T(0, -185, "DOMENICA", { size: 66, fill: C.card, anchor: "middle", ls: 6 }) +
      T(0, 90, String(anno), { size: 190, fill: C.ink, anchor: "middle", ls: 4 }) +
      T(0, 190, "ogni domenica", { f: "Ser", size: 50, fill: C.qd, anchor: "middle" }) + '</g>';
    for (i = 0; i < 2; i++) o += '<circle cx="' + (400 + i * 180) + '" cy="225" r="16" fill="' + C.ink + '"/>';
    return o;
  };

  // ---------- 5 · IL DETTAGLIO: gli hobbisti ----------
  QN.scene.hobbisti = function (t) {
    var o = '<rect width="' + CW + '" height="380" fill="' + SKY + '"/><rect y="380" width="' + CW + '" height="520" fill="' + STRADA + '"/>';
    for (var i = 0; i < 7; i++) o += '<line x1="0" y1="' + (420 + i * 70) + '" x2="' + CW + '" y2="' + (420 + i * 70) + '" stroke="' + STRADA2 + '" stroke-width="3"/>';
    // i banchi dei commercianti, sullo sfondo
    for (i = 0; i < 6; i++) o += banco(82 + i * 164, 470, 140, TENDE[(i + 2) % 6], 30 + i * 5);
    // i teli degli hobbisti, davanti
    var kh = P(t, A.hobbisti - 0.3, 0.5);
    if (kh > 0) {
      [[200, 640, "#B5523F"], [520, 700, "#3F6E9A"], [810, 650, "#5E8050"]].forEach(function (tl, j) {
        var q = P(t, A.hobbisti - 0.3 + j * 0.15, 0.4);
        if (q > 0) o += '<g opacity="' + clamp(q * 3) + '">' + telo(tl[0], tl[1], 240, tl[2]) + '</g>';
      });
    }
    o += oggetto("scatola", 160, 640, 1.2, popT(t, A.cantina - 0.15, 0.4));
    o += oggetto("libri", 250, 650, 1.0, popT(t, A.cantina + 0.1, 0.4));
    o += oggetto("monete", 470, 690, 1.1, popT(t, A.collezionisti - 0.1, 0.4));
    o += oggetto("macchina", 575, 700, 1.1, popT(t, A.collezionisti + 0.15, 0.4));
    o += oggetto("disco", 770, 655, 1.1, popT(t, A.vintage - 0.15, 0.4));
    o += oggetto("lampada", 860, 640, 1.2, popT(t, A.vintage + 0.05, 0.4));
    // testi
    var a1 = 1 - P(t, A.hobbisti - 0.3, 0.25);
    if (a1 > 0) o += '<g opacity="' + a1 + '">' + popG(t, A.dett + 0.05, 250, 110, tag("IL DETTAGLIO", C.card, C.acc, 52, 24, -4), 0.35) + '</g>';
    var a2 = 1 - P(t, A.autorizzazione - 0.6, 0.25);
    if (a2 > 0) o += '<g opacity="' + a2 + '">' + popG(t, A.decenni - 0.1, 290, 110, tag("PER DECENNI", C.card, C.ink, 50, 24, 3), 0.35) + '</g>';
    o += popG(t, A.hobbisti - 0.1, 700, 120, tag("GLI HOBBISTI", C.card, C.q, 58, 26, -3), 0.35);
    o += popG(t, A.cantina - 0.2, 490, 850, cartellino("cantine, collezioni, vintage", 46, C.qd, 640), 0.4);
    if (P(t, A.autorizzazione - 0.7, 0.3) > 0) o += popG(t, A.autorizzazione - 0.7, 490, 250, T(0, 0, "spesso…", { f: "Ser", size: 56, fill: C.acc, anchor: "middle" }), 0.35);
    o += timbroRosso(t, A.autorizzazione + 0.05, "SENZA AUTORIZZAZIONE", 490, 340, 52, -6);
    return o;
  };

  // ---------- 6 · L'ALBO: 160 banchi, 36 domeniche, 144 ammessi ----------
  QN.scene.albo = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.card + '"/>' + QN.retino(CW, CH, 0.05);
    // la griglia dei 160 banchi
    var x0 = 70, y0 = 250, sz = 30, gp = 6;
    var gr = A.graduatoria - 0.1;
    for (var i = 0; i < 160; i++) {
      var r = Math.floor(i / 16), c = i % 16;
      var q = P(t, A.centosessanta - 0.2 + i * 0.006, 0.25);
      if (q <= 0) continue;
      var amm = i < 144 ? P(t, gr + i * 0.012, 0.2) : 0;
      var col = amm > 0.5 ? VERDE : (i >= 144 && t > gr + 1.6 ? "#D9D2C2" : C.ql);
      o += '<rect x="' + (x0 + c * (sz + gp)) + '" y="' + (y0 + r * (sz + gp)) + '" width="' + sz + '" height="' + sz + '" rx="5" fill="' + col + '" stroke="' + C.ink + '" stroke-width="2" opacity="' + clamp(q * 3) + '"/>';
    }
    // colonna di destra: i numeri, uno alla volta
    var rx = 805;
    var n1 = 1 - P(t, A.trentasei - 0.25, 0.25);
    if (n1 > 0) {
      var k = popT(t, A.centosessanta - 0.1, 0.4);
      if (k.o > 0) o += '<g opacity="' + k.o * n1 + '" transform="translate(' + rx + ',360) scale(' + k.s + ')">' + T(0, 40, "160", { size: 150, anchor: "middle", fill: C.q }) + T(0, 100, "BANCHI", { size: 50, anchor: "middle", ls: 4 }) + '</g>';
      o += '<g opacity="' + n1 + '">' + popG(t, A.tre - 0.1, rx, 540, tag("3 × 3 METRI", C.card, C.ink, 42, 18, -3), 0.35) + '</g>';
    }
    var n2 = 1 - P(t, A.graduatoria - 0.3, 0.25);
    if (n2 > 0) {
      var k2 = popT(t, A.trentasei - 0.1, 0.4);
      if (k2.o > 0) o += '<g opacity="' + k2.o * n2 + '" transform="translate(' + rx + ',360) scale(' + k2.s + ')">' + T(0, 40, "36", { size: 150, anchor: "middle", fill: C.q }) + T(0, 92, "domeniche l'anno", { f: "Ser", size: 44, anchor: "middle", fill: C.ink }) + T(0, 140, "AL MASSIMO", { size: 34, anchor: "middle", ls: 3 }) + '</g>';
    }
    var k3 = popT(t, A.ammessi - 0.3, 0.4);
    if (k3.o > 0) o += '<g opacity="' + k3.o + '" transform="translate(' + rx + ',360) scale(' + k3.s + ')">' + T(0, 40, "144", { size: 150, anchor: "middle", fill: VERDE }) + T(0, 100, "AMMESSI", { size: 50, anchor: "middle", ls: 4 }) + '</g>';
    // in alto e in basso
    o += popG(t, A.albo - 0.15, 400, 110, tag("ALBO DEGLI HOBBISTI", C.card, C.q, 50, 24, -2), 0.35);
    var b1 = 1 - P(t, A.novembre - 0.3, 0.25);
    if (b1 > 0) o += '<g opacity="' + b1 + '">' + popG(t, A.precedenza - 0.15, 490, 760, cartellino("precedenza a chi c'era già", 50, C.qd, 680), 0.4) + '</g>';
    o += popG(t, A.novembre - 0.05, 490, 760, cartellino("la graduatoria di novembre", 50, C.qd, 680), 0.4);
    o += QN.timbroSbatte(t, A.nel + 0.25, "", "GIUGNO", "2026", C.acc, 860, 120);
    return o;
  };

  // ---------- 7 · RISPOSTA: perché qui? ----------
  QN.scene.risposta = function (t) {
    var o = '<rect width="490" height="430" fill="' + C.past + '"/>' + '<g>' + QN.retino(490, 430, 0.12) + '</g>';
    o += '<rect x="490" width="490" height="430" fill="' + SKY + '"/>';
    // a sinistra il 1945: la porta e il baratto
    o += porta(240, 360, 0.75, "#E3D3B4");
    o += '<rect y="360" width="490" height="70" fill="' + C.past2 + '"/>';
    o += '<g transform="translate(110,390)"><rect x="-50" y="-26" width="100" height="40" fill="' + SEPPIA + '" stroke="' + C.ink + '" stroke-width="3"/><circle cx="-30" cy="18" r="14" fill="' + SEPPIA2 + '"/><circle cx="30" cy="18" r="14" fill="' + SEPPIA2 + '"/></g>';
    o += T(245, 70, "1945", { size: 64, anchor: "middle", fill: SEPPIA2, ls: 4 });
    // a destra oggi: i banchi in ordine
    o += '<rect x="490" y="360" width="490" height="70" fill="' + STRADA + '"/>';
    for (var i = 0; i < 3; i++) o += banco(570 + i * 150, 400, 120, TENDE[i + 1], 60 + i);
    o += T(735, 70, "2026", { size: 64, anchor: "middle", fill: C.q, ls: 4 });
    o += '<line x1="490" y1="0" x2="490" y2="430" stroke="' + C.ink + '" stroke-width="5"/>';
    o += '<rect y="430" width="' + CW + '" height="470" fill="' + C.card + '" opacity=".97"/><line x1="0" y1="430" x2="' + CW + '" y2="430" stroke="' + C.ink + '" stroke-width="5"/>';
    o += popG(t, A.risp - 0.05, 490, 545, QN.marchio(0, 0, 100, { anchor: "middle", maxW: 880 }), 0.35);
    o += popG(t, A.ricominciare - 0.9, 490, 650, T(0, 0, "dopo la guerra, per ricominciare", { f: "Ser", size: 58, fill: C.qd, anchor: "middle" }), 0.35);
    o += popG(t, A.ottanta - 0.2, 490, 752, T(0, 0, "OTTANT'ANNI DOPO", { size: 76, anchor: "middle", ls: 3 }), 0.35);
    o += popG(t, A.regola - 0.3, 490, 850, T(0, 0, "prova a mettersi in regola", { f: "Ser", size: 60, fill: C.tree2, anchor: "middle" }), 0.35);
    return o;
  };
})();
