/* ==========================================================================
   "Perché adesso?" n.1 · MONTESACRO — i platani di Prati Fiscali
   Illustrazioni della puntata. Cartolina 980 × 900 px, t = secondi del video,
   A.<ancora> = tempi delle parole (puntata.json → "ancore").
   ========================================================================== */
(function () {
  "use strict";
  var C = QN.C, A = QN.A, CW = QN.CW, CH = QN.CH;
  var clamp = QN.clamp, lerp = QN.lerp, P = QN.P, eo = QN.eo, eio = QN.eio, bk = QN.bk;
  var T = QN.T, G = QN.G, popT = QN.popT, popG = QN.popG, tag = QN.tag;

  QN.periodo = function (t) {
    if (t >= A.italia && t < A.roma2) return { testo: "1970", colore: C.qd };
    return { testo: "OGGI", colore: C.tree2 };
  };

  // colori della puntata
  var BARK = "#C9BE98", BARK1 = "#E6DDBA", BARK2 = "#A39C7A", BARK3 = "#8D8C6E";
  var LES = "#6E3B52", LES2 = "#A0525E";          // il «colore» del cancro colorato
  var SKY = "#E8EEE4", SOIL = "#B59B74", SOIL2 = "#9E845F", ROOT = "#6F5236";
  var GIALLO = "#C9B458";

  // numeri pseudo-casuali deterministici
  function h(i) { var x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); }

  // macchie della corteccia del platano dentro un rettangolo
  function chiazze(x0, y0, w, hh, n, seed, sc) {
    var o = "", cols = [BARK1, BARK2, BARK3, "#B5B08C"];
    for (var i = 0; i < n; i++) {
      var x = x0 + h(seed + i) * w, y = y0 + h(seed + i + 50) * hh, rx = (6 + h(seed + i + 90) * 16) * sc, ry = rx * (0.6 + h(seed + i + 130) * 0.6);
      o += '<ellipse cx="' + x + '" cy="' + y + '" rx="' + rx + '" ry="' + ry + '" fill="' + cols[i % 4] + '" opacity=".9"/>';
    }
    return o;
  }

  // fiamma della lesione (centrata in basso su 0,0, alta hh)
  function fiamma(w, hh) {
    return '<path d="M ' + -w / 2 + ' 0 C ' + -w * 0.55 + ' ' + -hh * 0.3 + ' ' + -w * 0.15 + ' ' + -hh * 0.45 + ' ' + -w * 0.3 + ' ' + -hh * 0.7 +
      ' C ' + -w * 0.1 + ' ' + -hh * 0.62 + ' ' + -w * 0.05 + ' ' + -hh * 0.85 + ' 0 ' + -hh +
      ' C ' + w * 0.08 + ' ' + -hh * 0.8 + ' ' + w * 0.25 + ' ' + -hh * 0.72 + ' ' + w * 0.22 + ' ' + -hh * 0.55 +
      ' C ' + w * 0.4 + ' ' + -hh * 0.42 + ' ' + w * 0.6 + ' ' + -hh * 0.25 + ' ' + w / 2 + ' 0 Z" fill="' + LES + '"/>' +
      '<path d="M ' + -w * 0.25 + ' 0 C ' + -w * 0.3 + ' ' + -hh * 0.3 + ' 0 ' + -hh * 0.45 + ' ' + -w * 0.05 + ' ' + -hh * 0.7 + ' C ' + w * 0.15 + ' ' + -hh * 0.4 + ' ' + w * 0.3 + ' ' + -hh * 0.25 + ' ' + w * 0.25 + ' 0 Z" fill="' + LES2 + '" opacity=".7"/>';
  }

  // un platano visto di lato: base del tronco in (x,y), scala s
  // o.mal 0..1 chioma che ingiallisce e si dirada, o.les 0..1 lesione sul tronco, o.sway oscillazione
  function platano(x, y, s, o) {
    o = o || {};
    var mal = o.mal || 0, les = o.les || 0, sw = o.sway || 0;
    var th = 210 * s, tw = 40 * s;
    var g = '<g transform="translate(' + x + ',' + y + ')">';
    // tronco
    g += '<path d="M ' + -tw / 2 + ' 0 L ' + -tw * 0.36 + ' ' + -th + ' L ' + tw * 0.36 + ' ' + -th + ' L ' + tw / 2 + ' 0 Z" fill="' + BARK + '"/>';
    g += '<clipPath id="tr' + Math.round(x) + '_' + Math.round(y) + '"><path d="M ' + -tw / 2 + ' 0 L ' + -tw * 0.36 + ' ' + -th + ' L ' + tw * 0.36 + ' ' + -th + ' L ' + tw / 2 + ' 0 Z"/></clipPath>';
    g += '<g clip-path="url(#tr' + Math.round(x) + '_' + Math.round(y) + ')">' + chiazze(-tw / 2, -th, tw, th, 14, Math.round(x), s) +
      (les > 0 ? '<g transform="translate(0,0) scale(' + les + ')">' + fiamma(tw * 1.1, th * 0.75) + '</g>' : '') + '</g>';
    // rami
    g += '<path d="M 0 ' + -th * 0.9 + ' L ' + -46 * s + ' ' + -th * 1.12 + ' M 0 ' + -th * 0.92 + ' L ' + 52 * s + ' ' + -th * 1.15 + '" stroke="' + BARK2 + '" stroke-width="' + 12 * s + '" stroke-linecap="round"/>';
    // chioma
    var cy = -th - 70 * s, R = 100 * s, cols = [C.tree, C.tree2, "#8DB06E"];
    var gC = mal > 0 ? GIALLO : null;
    var blobs = [[0, 0, 1], [-62, 18, 0.72], [64, 14, 0.75], [-30, -48, 0.7], [36, -46, 0.68], [0, 40, 0.7]];
    g += '<g transform="translate(' + (sw * s) + ',0)">';
    blobs.forEach(function (b, i) {
      var r = R * b[2] * (1 - mal * 0.35), op = 1 - mal * 0.35;
      var col = cols[i % 3];
      g += '<circle cx="' + b[0] * s + '" cy="' + (cy + b[1] * s) + '" r="' + r + '" fill="' + col + '" opacity="' + op + '"/>';
      if (gC) g += '<circle cx="' + b[0] * s + '" cy="' + (cy + b[1] * s) + '" r="' + r + '" fill="' + gC + '" opacity="' + mal * 0.7 + '"/>';
    });
    g += '</g></g>';
    return g;
  }

  function nastro(x, y, w) { // nastro bianco e rosso intorno al tronco
    var o = '<g transform="translate(' + x + ',' + y + ')"><rect x="' + -w / 2 + '" y="-9" width="' + w + '" height="18" fill="#FBF7EE" stroke="' + C.ink + '" stroke-width="2"/>';
    for (var i = 0; i < 4; i++) o += '<rect x="' + (-w / 2 + i * w / 4) + '" y="-9" width="' + w / 8 + '" height="18" fill="' + C.acc + '"/>';
    return o + '<path d="M ' + w / 2 + ' 0 l 26 22 l 10 -4 l -22 -26 Z" fill="' + C.acc + '"/></g>';
  }

  // ---------- 1 · GANCIO: il viale di platani e la domanda ----------
  QN.scene.gancio = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + SKY + '"/>';
    o += '<rect y="690" width="' + CW + '" height="70" fill="#D9CBB0"/><rect y="690" width="' + CW + '" height="8" fill="#C2B190"/>';
    o += '<rect y="760" width="' + CW + '" height="140" fill="' + C.asph + '"/>';
    for (var i = 0; i < 9; i++) o += '<rect x="' + (i * 130 - ((t * 40) % 130)) + '" y="826" width="70" height="10" fill="' + C.line + '" opacity=".8"/>';
    var xs = [100, 295, 490, 685, 880];
    xs.forEach(function (x, i) { o += platano(x, 720, 1.0, { sway: Math.sin(t * 1.4 + i) * 6 }); });
    // nastro sui tre platani centrali
    [295, 490, 685].forEach(function (x, i) { var k = popT(t, A.sembrano + 0.1 + i * 0.15, 0.35); if (k.o > 0) o += '<g opacity="' + k.o + '">' + nastro(x, 640, 44 * Math.max(0.2, k.s)) + '</g>'; });
    var l1 = popT(t, -1, 0.35), l2 = popT(t, A.abbattere - 0.08, 0.35), l3 = popT(t, A.sembrano - 0.1, 0.4);
    var th = lerp(lerp(128, 214, eo(P(t, A.abbattere - 0.12, 0.3))), 318, eo(P(t, A.sembrano - 0.12, 0.3)));
    o += '<g transform="translate(40,40) rotate(-2)">' +
      '<rect width="900" height="' + th + '" rx="26" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5" opacity="' + l1.o + '"/>' +
      G(T(36, 92, "PERCHÉ A PRATI FISCALI", { size: 74 }), "", l1.o) +
      G(T(36, 180, "SI ABBATTONO PLATANI", { size: 74 }), "", l2.o) +
      G(T(36, 282, 'che sembrano sani<tspan fill="' + C.acc + '">?</tspan>', { f: "Ser", size: 100, fill: C.q }), "", l3.o) + "</g>";
    return o;
  };

  // ---------- 2 · LUOGO: Roma, le aree delimitate, Prati Fiscali ----------
  QN.scene.luogo = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.card + '"/>';
    for (var i = 1; i < 10; i++) o += '<line x1="' + i * 100 + '" y1="0" x2="' + i * 100 + '" y2="' + CH + '" stroke="' + C.ink + '" stroke-opacity=".05" stroke-width="2"/>';
    for (i = 1; i < 9; i++) o += '<line x1="0" y1="' + i * 100 + '" x2="' + CW + '" y2="' + i * 100 + '" stroke="' + C.ink + '" stroke-opacity=".05" stroke-width="2"/>';
    var cx = 490, cy = 470, R = 330, dr = eo(P(t, A.siamo, 1.0));
    o += '<circle cx="' + cx + '" cy="' + cy + '" r="' + R + '" fill="' + C.ql + '" fill-opacity=".35" stroke="' + C.ink + '" stroke-width="6" stroke-dasharray="' + 2 * Math.PI * R * dr + ' 4000" transform="rotate(-90 ' + cx + ' ' + cy + ')"/>';
    o += '<path d="M 300 -20 C 380 150 300 260 420 360 C 520 440 380 560 330 640 C 280 720 170 800 120 920" fill="none" stroke="' + C.water + '" stroke-width="18" stroke-linecap="round" opacity="' + P(t, A.siamo + 0.2, 0.5) + '"/>';
    o += T(cx + 40, cy + 200, "ROMA", { size: 44, fill: C.ink, anchor: "middle", op: P(t, A.siamo + 0.3, 0.4), ls: 6 });
    // la Nomentana, verso nord-est
    var np = eo(P(t, A.siamo + 0.3, 0.9)), ex = cx + 330 * Math.cos(-0.95), ey = cy + 330 * Math.sin(-0.95);
    o += '<line x1="' + (cx + 20) + '" y1="' + (cy - 20) + '" x2="' + lerp(cx + 20, ex, np) + '" y2="' + lerp(cy - 20, ey, np) + '" stroke="' + C.ink + '" stroke-opacity=".55" stroke-width="8" stroke-dasharray="20 12" stroke-linecap="round"/>';
    // aree delimitate (posizioni indicative)
    var aree = [[575, 345, "nom"], [455, 330], [420, 485], [500, 545], [585, 560], [600, 215, "pf"]];
    aree.forEach(function (a, k) {
      var q = popT(t, A.delimitate + k * 0.12, 0.35);
      if (q.o <= 0) return;
      var hi = (a[2] === "nom" && t >= A.nomentana - 0.1) ? 1.25 : 1;
      o += '<g opacity="' + q.o + '" transform="translate(' + a[0] + ',' + a[1] + ') scale(' + q.s * hi + ')"><circle r="34" fill="' + C.acc + '" opacity=".22"/><circle r="15" fill="' + C.acc + '" stroke="' + C.ink + '" stroke-width="4"/></g>';
    });
    // pin su Prati Fiscali
    var px = 600, py = 215, pd = P(t, A.fiscali - 0.1, 0.45), pdy = lerp(-160, 0, bk(pd));
    if (pd > 0) o += '<g transform="translate(' + px + ',' + (py + pdy) + ')" opacity="' + clamp(pd * 3) + '"><ellipse cx="0" cy="6" rx="22" ry="7" fill="' + C.ink + '" opacity=".25"/><path d="M 0 0 C -10 -26 -42 -46 -42 -78 A 42 42 0 1 1 42 -78 C 42 -46 10 -26 0 0 Z" fill="' + C.q + '" stroke="' + C.ink + '" stroke-width="5"/><circle cy="-80" r="15" fill="' + C.card + '"/></g>';
    o += popG(t, A.fiscali + 0.15, 330, 150, tag("PRATI FISCALI", C.card, C.q, 46, 22, -3), 0.35);
    o += popG(t, A.nomentana - 0.05, 760, 420, tag("NOMENTANA", C.ink, C.card, 40, 18, -3), 0.35);
    o += popG(t, A.delimitate - 0.1, 490, 830, tag("AREE DELIMITATE", C.card, C.acc, 50, 24, -2), 0.4);
    o += QN.timbroSbatte(t, A.novembre + 0.05, "6", "NOV", "2026", C.acc);
    return o;
  };

  // ---------- 3 · IL FUNGO: corteccia, l'oceano, 1970 ----------
  QN.scene.fungo = function (t) {
    var o = "";
    // A · la corteccia e la lesione
    var fa = 1 - P(t, A.fungo + 0.6, 0.4);
    if (fa > 0) {
      var a = '<rect width="' + CW + '" height="' + CH + '" fill="' + BARK + '"/>' + chiazze(0, 0, CW, CH, 90, 7, 4.2);
      var lg = eo(P(t, A.cancro - 0.2, 1.4));
      if (lg > 0) a += '<g transform="translate(490,900) scale(' + lerp(0.2, 1, lg) + ')" opacity="' + clamp(lg * 3) + '">' + fiamma(420, 760) + '</g>';
      a += popG(t, A.cancro + 0.2, 490, 140, tag("CANCRO COLORATO", C.card, C.ink, 58, 26, -3), 0.4);
      a += popG(t, A.fungo - 0.1, 490, 260, '<rect x="-190" y="-62" width="380" height="96" rx="22" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="4"/>' + T(0, 4, "è un fungo", { f: "Ser", size: 70, fill: C.qd, anchor: "middle" }), 0.35);
      o += '<g opacity="' + fa + '">' + a + '</g>';
    }
    // B · dal Nord America all'Europa
    var fb = P(t, A.fungo + 0.6, 0.4) * (1 - P(t, A.italia - 0.25, 0.35));
    if (fb > 0) {
      var b = '<rect width="' + CW + '" height="' + CH + '" fill="#CFE0E6"/>';
      for (var i = 0; i < 9; i++) b += '<path d="M ' + (40 + i * 110) + ' ' + (520 + (i % 3) * 70) + ' q 20 -12 40 0 q 20 12 40 0" fill="none" stroke="' + C.water + '" stroke-width="4"/>';
      b += '<path d="M -40 120 C 120 90 260 160 300 260 C 330 340 250 420 280 520 C 300 600 200 700 120 760 L -40 780 Z" fill="' + C.past2 + '" stroke="' + C.ink + '" stroke-width="5"/>';
      b += '<path d="M 1020 140 C 860 150 760 220 740 300 C 720 360 790 380 760 440 C 730 510 820 560 800 640 C 790 700 900 720 1020 700 Z" fill="' + C.past2 + '" stroke="' + C.ink + '" stroke-width="5"/>';
      var ap = eio(P(t, A.america, 1.6));
      var arc = "M 270 420 Q 520 220 770 400";
      b += '<path d="' + arc + '" fill="none" stroke="' + C.acc + '" stroke-width="8" stroke-dasharray="' + 640 * ap + ' 2000" stroke-linecap="round"/>';
      // nave che attraversa
      var bx = lerp(270, 770, ap), by = (1 - ap) * (1 - ap) * 420 + 2 * (1 - ap) * ap * 220 + ap * ap * 400;
      if (ap > 0 && ap < 1) b += '<g transform="translate(' + bx + ',' + (by - 18) + ')"><path d="M -40 0 L 40 0 L 28 22 L -28 22 Z" fill="' + C.ink + '"/><rect x="-14" y="-26" width="28" height="26" fill="' + C.qd + '"/></g>';
      b += popG(t, A.america - 0.1, 170, 220, tag("NORD AMERICA", C.card, C.ink, 42, 20, -3), 0.35);
      b += popG(t, A.america + 1.0, 820, 220, tag("EUROPA", C.card, C.ink, 42, 20, 3), 0.35);
      b += popG(t, A.guerra - 0.3, 490, 640, '<rect x="-330" y="-70" width="660" height="140" rx="22" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5"/>' + T(0, -6, "probabilmente con la", { f: "Ser", size: 52, fill: C.qd, anchor: "middle" }) + T(0, 50, "SECONDA GUERRA MONDIALE", { size: 46, anchor: "middle", ls: 2 }), 0.4, -2);
      o += '<g opacity="' + fb + '">' + b + '</g>';
    }
    // C · 1970, in Italia
    var fc = P(t, A.italia - 0.25, 0.35);
    if (fc > 0) {
      var c = QN.sfondoEpoca(t);
      var k = popT(t, A.anno - 0.25, 0.4);
      c += '<g opacity="' + k.o + '" transform="translate(490,430) rotate(-4) scale(' + k.s + ')"><rect x="-300" y="-170" width="600" height="300" rx="26" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="6"/>' + T(0, 70, "1970", { size: 230, anchor: "middle", fill: C.qd, ls: 8 }) + "</g>";
      c += popG(t, A.italia + 0.1, 490, 690, T(0, 0, "le prime segnalazioni", { f: "Ser", size: 72, fill: C.qd, anchor: "middle" }) + T(0, 84, "IN ITALIA", { size: 64, anchor: "middle", ls: 4 }), 0.4);
      o += '<g opacity="' + fc + '">' + c + '</g>';
    }
    return o;
  };

  // ---------- 4 · ROMA, SETTEMBRE: ventuno campioni ----------
  QN.scene.campioni = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.card + '"/>' + QN.retino(CW, CH, 0.05);
    o += popG(t, A.roma2 + 0.1, 330, 110, tag("ROMA · SETTEMBRE 2026", C.card, C.q, 46, 22, -2), 0.35);
    for (var i = 0; i < 21; i++) {
      var r = Math.floor(i / 7), c = i % 7, x = 80 + c * 82, y = 240 + r * 205;
      var f = P(t, A.confermano + i * 0.055, 0.2);
      var col = f > 0.5 ? LES : "#E2DCC4";
      o += '<g transform="translate(' + x + ',' + y + ')">' +
        '<path d="M -24 0 L -24 120 A 24 24 0 0 0 24 120 L 24 0" fill="#FBF7EE" stroke="' + C.ink + '" stroke-width="4"/>' +
        '<path d="M -20 ' + (60 - 10 * f) + ' L -20 120 A 20 20 0 0 0 20 120 L 20 ' + (60 - 10 * f) + ' Z" fill="' + col + '"/>' +
        '<rect x="-30" y="-12" width="60" height="16" rx="4" fill="' + C.ink + '"/></g>';
    }
    var k = popT(t, A.ventuno - 0.1, 0.4);
    if (k.o > 0) {
      var n = Math.round(21 * clamp(P(t, A.confermano, 1.2)));
      o += '<g opacity="' + k.o + '" transform="translate(800,520) scale(' + k.s + ')">' + T(0, 40, String(n), { size: 240, anchor: "middle", fill: LES }) +
        T(0, 120, "campioni", { f: "Ser", size: 60, anchor: "middle", fill: C.ink }) + T(0, 178, "POSITIVI", { size: 48, anchor: "middle", ls: 4 }) + "</g>";
    }
    return o;
  };

  // ---------- 5 · IL DETTAGLIO: le radici che si saldano ----------
  var RADICI = [
    "M 180 380 C 200 440 260 500 335 520", "M 490 380 C 470 440 410 500 335 520",
    "M 490 380 C 510 450 570 520 645 540", "M 800 380 C 780 450 720 520 645 540",
    "M 180 380 C 150 450 100 500 40 540", "M 800 380 C 840 450 900 490 960 520",
    "M 490 380 C 492 470 488 560 494 640", "M 180 380 C 186 470 176 560 190 620", "M 800 380 C 806 470 796 560 808 620"
  ];
  QN.scene.radici = function (t) {
    var o = '<rect width="' + CW + '" height="380" fill="' + SKY + '"/><rect y="380" width="' + CW + '" height="520" fill="' + SOIL + '"/>';
    for (var i = 0; i < 6; i++) o += '<rect y="' + (430 + i * 80) + '" width="' + CW + '" height="3" fill="' + SOIL2 + '" opacity=".5"/>';
    for (i = 0; i < 40; i++) o += '<circle cx="' + h(i + 400) * CW + '" cy="' + (400 + h(i + 450) * 480) + '" r="' + (3 + h(i + 500) * 6) + '" fill="' + SOIL2 + '" opacity=".6"/>';
    o += '<rect y="372" width="' + CW + '" height="12" fill="#8C9A62"/>';
    // radici che crescono
    var rg = eo(P(t, A.radici - 0.3, 1.2));
    RADICI.forEach(function (d, k) { o += '<path d="' + d + '" fill="none" stroke="' + ROOT + '" stroke-width="' + (k < 6 ? 12 : 9) + '" stroke-linecap="round" stroke-dasharray="' + 420 * rg + ' 900"/>'; });
    // il fungo passa: dal primo albero agli altri, sotto terra
    var f1 = eio(P(t, A.passa - 0.2, 1.4)), f2 = eio(P(t, A.passa + 0.9, 1.4));
    [[0, f1], [1, f1], [2, f2], [3, f2]].forEach(function (p) {
      var d = RADICI[p[0]], rev = p[0] === 1 || p[0] === 3;
      if (p[1] > 0) o += '<path d="' + d + '" fill="none" stroke="' + LES + '" stroke-width="8" stroke-linecap="round" stroke-dasharray="' + 210 * p[1] + ' 900"' + (rev ? ' stroke-dashoffset="0"' : '') + '/>';
    });
    // saldature
    [[335, 520], [645, 540]].forEach(function (s, k) {
      var q = popT(t, A.saldano - 0.1 + k * 0.2, 0.4);
      if (q.o > 0) o += '<g opacity="' + q.o + '" transform="translate(' + s[0] + ',' + s[1] + ') scale(' + q.s + ')"><circle r="34" fill="none" stroke="' + C.acc + '" stroke-width="6"/><circle r="12" fill="' + ROOT + '"/></g>';
    });
    // alberi
    var m2 = eo(P(t, A.malato - 0.1, 0.6));
    o += platano(180, 380, 0.72, { les: eo(P(t, A.passa - 0.6, 0.6)) * 0.9, mal: 0.55, sway: Math.sin(t * 1.3) * 5 });
    o += platano(490, 380, 0.72, { les: m2 * 0.8, sway: Math.sin(t * 1.3 + 1) * 5 });
    o += platano(800, 380, 0.72, { sway: Math.sin(t * 1.3 + 2) * 5 });
    // testi
    var td = 1 - P(t, A.radici, 0.3);
    if (td > 0) o += '<g opacity="' + td + '">' + popG(t, A.dett + 0.05, 190, 70, tag("IL DETTAGLIO", C.card, C.acc, 50, 24, -4), 0.35) + '</g>';
    o += popG(t, A.saldano + 0.3, 490, 780, '<rect x="-330" y="-62" width="660" height="100" rx="22" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="4"/>' + T(0, 8, "le radici si saldano", { f: "Ser", size: 64, fill: C.qd, anchor: "middle" }), 0.4, -1);
    var ts = popT(t, A.terra - 0.2, 0.35), tsOff = 1 - P(t, A.sano - 0.3, 0.25);
    if (ts.o > 0 && tsOff > 0) o += '<g opacity="' + ts.o * tsOff + '" transform="translate(490,860) scale(' + ts.s + ')">' + tag("SOTTO TERRA", C.card, LES, 40, 18, 2) + '</g>';
    o += popG(t, A.sano - 0.2, 490, 66, '<rect x="-210" y="-50" width="420" height="80" rx="20" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="4"/>' + T(0, 6, "sembra sano…", { f: "Ser", size: 54, fill: C.tree2, anchor: "middle" }), 0.35);
    o += popG(t, A.malato - 0.1, 645, 300, tag("GIÀ MALATO", C.card, LES, 46, 22, -4), 0.35);
    return o;
  };

  // ---------- 6 · LA REGOLA: giù i malati e i vicini ----------
  QN.scene.regola = function (t) {
    var o = '<rect width="' + CW + '" height="600" fill="' + SKY + '"/><rect y="600" width="' + CW + '" height="300" fill="' + SOIL + '"/><rect y="592" width="' + CW + '" height="12" fill="#8C9A62"/>';
    var xs = [110, 300, 490, 680, 870];
    xs.forEach(function (x, i) {
      var ordine = i === 2 ? 1 : (i === 1 || i === 3 ? 0 : -1);   // prima i vicini, poi il malato
      var tc = ordine === 0 ? A.vicini2 : A.vicini2 + 0.7;
      var fall = ordine >= 0 ? eio(P(t, tc, 0.7)) : 0, lift = ordine >= 0 ? eo(P(t, A.radici2 - 0.1, 0.6)) : 0;
      var dir = i < 2 ? -1 : 1;
      if (fall < 1) o += '<g opacity="' + (1 - fall * 0.85) + '" transform="rotate(' + (dir * 82 * fall) + ' ' + x + ' 600)">' + platano(x, 600, 0.62, { les: i === 2 ? 0.8 : 0, mal: i === 2 ? 0.5 : 0, sway: Math.sin(t * 1.2 + i) * 4 * (1 - fall) }) + '</g>';
      if (ordine >= 0 && fall > 0.4) {
        // ceppaia con le radici, che poi viene tolta
        o += '<g opacity="' + (1 - lift) + '" transform="translate(' + x + ',' + (600 - 60 * lift) + ')"><rect x="-17" y="-14" width="34" height="18" rx="4" fill="' + BARK2 + '"/>' +
          '<path d="M -10 4 C -20 30 -40 50 -60 70 M 10 4 C 20 34 34 54 56 74 M 0 4 L 2 80" stroke="' + ROOT + '" stroke-width="7" fill="none" stroke-linecap="round"/></g>';
        if (lift > 0) o += '<ellipse cx="' + x + '" cy="612" rx="' + 46 * lift + '" ry="' + 14 * lift + '" fill="#5E4A33"/>';
      }
      if (ordine === 0) { var q = popT(t, A.abbattono + 0.15, 0.35); if (q.o > 0 && fall < 0.5) o += '<g opacity="' + q.o * (1 - fall * 2) + '" transform="translate(' + x + ',470) scale(' + q.s + ')"><circle r="30" fill="' + C.acc + '" stroke="' + C.ink + '" stroke-width="4"/>' + T(0, 13, "1", { size: 40, fill: C.card, anchor: "middle" }) + '</g>'; }
      if (ordine === 1) { var q2 = popT(t, A.abbattono + 0.35, 0.35); if (q2.o > 0 && fall < 0.5) o += '<g opacity="' + q2.o * (1 - fall * 2) + '" transform="translate(' + x + ',470) scale(' + q2.s + ')"><circle r="30" fill="' + C.ink + '" stroke="' + C.card + '" stroke-width="4"/>' + T(0, 13, "2", { size: 40, fill: C.card, anchor: "middle" }) + '</g>'; }
    });
    var t1 = popT(t, A.abbattono - 0.1, 0.35), t1off = 1 - P(t, A.radici2 - 0.3, 0.25);
    if (t1.o > 0 && t1off > 0) o += '<g opacity="' + t1.o * t1off + '" transform="translate(490,110) scale(' + t1.s + ')">' + tag("MALATI E VICINI", C.card, C.ink, 56, 26, -3) + '</g>';
    // attrezzi disinfettati
    var ka = popT(t, A.attrezzi - 0.15, 0.4);
    if (ka.o > 0) {
      var spray = '';
      for (var i = 0; i < 7; i++) { var sp = ((t * 3 + i * 0.14) % 1); spray += '<circle cx="' + (60 + sp * 120) + '" cy="' + (-30 + Math.sin(i * 2) * 20 * sp) + '" r="' + (6 - sp * 4) + '" fill="' + C.water + '" opacity="' + (1 - sp) + '"/>'; }
      o += '<g opacity="' + ka.o + '" transform="translate(250,760) scale(' + ka.s + ')"><rect x="-120" y="-24" width="200" height="48" rx="6" fill="#C9CDD2" stroke="' + C.ink + '" stroke-width="4"/>' +
        '<path d="M -120 24 ' + Array.apply(null, { length: 10 }).map(function (_, k) { return 'l 10 14 l 10 -14'; }).join(' ') + '" fill="#C9CDD2" stroke="' + C.ink + '" stroke-width="3"/>' +
        '<rect x="80" y="-34" width="70" height="68" rx="16" fill="' + C.ink + '"/>' + spray + '</g>';
      o += '<g opacity="' + ka.o + '" transform="translate(660,770) scale(' + ka.s + ')">' + tag("ATTREZZI DISINFETTATI", C.card, C.q, 40, 18, -2) + '</g>';
    }
    o += popG(t, A.radici2 - 0.1, 490, 110, tag("VIA ANCHE LE RADICI", C.card, ROOT, 56, 26, 2), 0.35);
    return o;
  };

  // ---------- 7 · AL LORO POSTO: niente platani, tranne la Vallis Clausa ----------
  QN.scene.alposto = function (t) {
    var o = '<rect width="' + CW + '" height="620" fill="' + SKY + '"/><rect y="620" width="' + CW + '" height="280" fill="' + SOIL + '"/><rect y="612" width="' + CW + '" height="12" fill="#8C9A62"/>';
    [300, 490, 680].forEach(function (x) { o += '<ellipse cx="' + x + '" cy="628" rx="52" ry="16" fill="#5E4A33"/>'; });
    var k = popT(t, A.posto + 0.15, 0.4), off = 1 - P(t, A.resistente - 0.4, 0.3);
    if (k.o > 0 && off > 0) {
      var x1 = eo(P(t, A.niente - 0.05, 0.25)), x2 = eo(P(t, A.niente + 0.12, 0.25));
      o += '<g opacity="' + k.o * off + '" transform="translate(490,300) scale(' + k.s + ')">' + T(0, 50, "PLATANI?", { size: 170, anchor: "middle", fill: C.ink, ls: 4 }) +
        '<line x1="-360" y1="-90" x2="' + lerp(-360, 360, x1) + '" y2="' + lerp(-90, 110, x1) + '" stroke="' + C.acc + '" stroke-width="22" stroke-linecap="round"/>' +
        '<line x1="360" y1="-90" x2="' + lerp(360, -360, x2) + '" y2="' + lerp(-90, 110, x2) + '" stroke="' + C.acc + '" stroke-width="22" stroke-linecap="round"/></g>';
      o += '<g opacity="' + k.o * off + '">' + popG(t, A.niente - 0.05, 490, 470, T(0, 0, "niente", { f: "Ser", size: 80, fill: C.acc, anchor: "middle" }), 0.35) + '</g>';
    }
    // la giovane pianta resistente
    var g = eo(P(t, A.resistente - 0.3, 1.0));
    if (g > 0) {
      o += '<g transform="translate(490,628)"><rect x="-6" y="' + (-200 * g) + '" width="12" height="' + 200 * g + '" fill="' + BARK2 + '"/>' +
        '<line x1="-30" y1="-40" x2="-30" y2="0" stroke="' + ROOT + '" stroke-width="5"/><line x1="30" y1="-40" x2="30" y2="0" stroke="' + ROOT + '" stroke-width="5"/>' +
        '<line x1="-30" y1="' + (-110 * g) + '" x2="-6" y2="' + (-120 * g) + '" stroke="' + ROOT + '" stroke-width="4"/><line x1="30" y1="' + (-110 * g) + '" x2="6" y2="' + (-120 * g) + '" stroke="' + ROOT + '" stroke-width="4"/>';
      [[0, -250, 70], [-50, -220, 48], [50, -222, 50], [0, -300, 46]].forEach(function (b, i) { o += '<circle cx="' + b[0] * g + '" cy="' + b[1] * g + '" r="' + b[2] * g + '" fill="' + [C.tree, "#8DB06E", C.tree2, C.tree][i] + '"/>'; });
      o += '</g>';
      o += popG(t, A.resistente - 0.1, 490, 120, T(0, 0, "una varietà resistente", { f: "Ser", size: 72, fill: C.qd, anchor: "middle" }), 0.35);
    }
    o += popG(t, A.vallis - 0.1, 490, 770, tag("VALLIS CLAUSA", C.card, C.q, 66, 30, -3), 0.4);
    return o;
  };

  // ---------- 8 · RISPOSTA: perché adesso? ----------
  QN.scene.risposta = function (t) {
    var o = '<rect width="' + CW + '" height="250" fill="' + SKY + '"/><rect y="250" width="' + CW + '" height="190" fill="' + SOIL + '"/><rect y="244" width="' + CW + '" height="10" fill="#8C9A62"/>';
    var xs = [170, 490, 810];
    var cut = eo(P(t, A.radice - 0.2, 0.5));
    // radici collegate, poi tagliate
    [[170, 490], [490, 810]].forEach(function (p) {
      var m = (p[0] + p[1]) / 2;
      o += '<path d="M ' + p[0] + ' 250 C ' + (p[0] + 40) + ' 320 ' + (m - 60) + ' 360 ' + (m - 18 * cut) + ' 370" fill="none" stroke="' + ROOT + '" stroke-width="10" stroke-linecap="round"/>';
      o += '<path d="M ' + p[1] + ' 250 C ' + (p[1] - 40) + ' 320 ' + (m + 60) + ' 360 ' + (m + 18 * cut) + ' 370" fill="none" stroke="' + ROOT + '" stroke-width="10" stroke-linecap="round"/>';
      if (cut > 0) o += '<g opacity="' + cut + '" transform="translate(' + m + ',370)"><line x1="-22" y1="-22" x2="22" y2="22" stroke="' + C.acc + '" stroke-width="8" stroke-linecap="round"/><line x1="22" y1="-22" x2="-22" y2="22" stroke="' + C.acc + '" stroke-width="8" stroke-linecap="round"/></g>';
    });
    xs.forEach(function (x, i) { o += platano(x, 250, 0.5, { sway: Math.sin(t * 1.3 + i) * 4 }); });
    o += '<rect y="430" width="' + CW + '" height="470" fill="' + C.card + '" opacity=".96"/><line x1="0" y1="430" x2="' + CW + '" y2="430" stroke="' + C.ink + '" stroke-width="5"/>';
    o += popG(t, A.risp - 0.05, 490, 545, QN.marchio(0, 0, 100, { anchor: "middle", maxW: 880 }), 0.35);
    o += popG(t, A.arrivato - 0.3, 490, 650, T(0, 0, "il fungo è arrivato qui", { f: "Ser", size: 70, fill: C.q, anchor: "middle" }), 0.35);
    o += popG(t, A.fermarlo - 0.1, 490, 752, T(0, 0, "PER FERMARLO", { size: 80, anchor: "middle", ls: 3 }), 0.35);
    o += popG(t, A.radice - 0.15, 490, 850, T(0, 0, "radice per radice", { f: "Ser", size: 66, fill: C.tree2, anchor: "middle" }), 0.35);
    return o;
  };
})();
