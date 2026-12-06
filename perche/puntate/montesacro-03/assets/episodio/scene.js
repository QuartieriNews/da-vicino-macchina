/* ==========================================================================
   "Perché l'aria?" n.3 · MONTESACRO — il tornado del 3 giugno e le centraline
   Cartolina 980 × 900 px, t = secondi del video.
   ========================================================================== */
(function () {
  "use strict";
  var C = QN.C, A = QN.A, CW = QN.CW, CH = QN.CH;
  var clamp = QN.clamp, lerp = QN.lerp, P = QN.P, eo = QN.eo, eio = QN.eio;
  var T = QN.T, G = QN.G, popT = QN.popT, popG = QN.popG, tag = QN.tag;

  QN.periodo = function (t) {
    if (t >= A.torniamo && t < A.g3b) return { testo: "1645", colore: C.qd };
    if (t >= A.risp) return { testo: "OGGI", colore: C.tree2 };
    return { testo: "GIUGNO", colore: C.qd };
  };

  var CIELO = "#9AA6B2", CIELO2 = "#C9D2DA", ASF = "#8F8B86", PRATO = "#A9C08A", ETERNIT = "#B9B6AE", SEA = "#6F9CC2";

  function h(i) { var x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); }

  // imbuto del tornado: base (x, y), altezza hh, larghezza in alto w
  function imbuto(x, y, hh, w, t, op) {
    var r = '<g opacity="' + (op === undefined ? 1 : op) + '">';
    var path = "M " + (x - w / 2) + " " + (y - hh);
    for (var k = 0; k <= 10; k++) { var u = k / 10, yy = y - hh + u * hh, ww = lerp(w / 2, 14, Math.pow(u, 0.7)); path += " L " + (x + ww + Math.sin(u * 7 + t * 3) * 10 * u) + " " + yy; }
    for (k = 10; k >= 0; k--) { var u2 = k / 10, yy2 = y - hh + u2 * hh, ww2 = lerp(w / 2, 14, Math.pow(u2, 0.7)); path += " L " + (x - ww2 + Math.sin(u2 * 7 + t * 3) * 10 * u2) + " " + yy2; }
    r += '<path d="' + path + ' Z" fill="#6B737C" stroke="' + C.ink + '" stroke-width="4" opacity=".92"/>';
    for (k = 0; k < 5; k++) {
      var v = ((t * 0.9 + k * 0.2) % 1), yy3 = y - hh + v * hh, ww3 = lerp(w / 2, 14, Math.pow(v, 0.7));
      r += '<path d="M ' + (x - ww3) + ' ' + yy3 + ' Q ' + x + ' ' + (yy3 + 14) + ' ' + (x + ww3) + ' ' + yy3 + '" fill="none" stroke="#C9D2DA" stroke-width="4" opacity=".7"/>';
    }
    r += '<ellipse cx="' + x + '" cy="' + y + '" rx="60" ry="14" fill="#8A7A66" opacity=".55"/>';
    return r + '</g>';
  }
  function nuvola(x, y, s) {
    return '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')"><path d="M -300 40 Q -320 -40 -230 -50 Q -210 -130 -110 -110 Q -60 -180 40 -140 Q 120 -190 190 -120 Q 300 -130 300 -40 Q 360 0 300 40 Z" fill="#596370" stroke="' + C.ink + '" stroke-width="5"/></g>';
  }
  function pino(x, y, s, rot) {
    return '<g transform="translate(' + x + ',' + y + ') rotate(' + (rot || 0) + ') scale(' + s + ')"><rect x="-7" y="-150" width="14" height="150" fill="#8A6A44" stroke="' + C.ink + '" stroke-width="3"/><ellipse cx="0" cy="-160" rx="80" ry="34" fill="' + C.tree + '" stroke="' + C.ink + '" stroke-width="3"/></g>';
  }
  // centralina dell'aria: base (x, y)
  function centralina(x, y, s, t) {
    var r = '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')">';
    r += '<line x1="-40" y1="0" x2="0" y2="-90" stroke="' + C.ink + '" stroke-width="6"/><line x1="40" y1="0" x2="0" y2="-90" stroke="' + C.ink + '" stroke-width="6"/><line x1="0" y1="0" x2="0" y2="-90" stroke="' + C.ink + '" stroke-width="6"/>';
    r += '<rect x="-48" y="-190" width="96" height="104" rx="10" fill="#F2F0EA" stroke="' + C.ink + '" stroke-width="5"/>';
    r += '<circle cx="0" cy="-145" r="26" fill="#DCE6EE" stroke="' + C.ink + '" stroke-width="4"/>';
    var a = (t || 0) * 400;
    r += '<g transform="translate(0,-145) rotate(' + a + ')"><path d="M 0 0 L 20 -6 L 20 6 Z M 0 0 L -20 -6 L -20 6 Z" fill="' + C.ink + '"/></g>';
    r += '<line x1="30" y1="-190" x2="30" y2="-235" stroke="' + C.ink + '" stroke-width="4"/><circle cx="30" cy="-238" r="6" fill="' + C.acc + '"/>';
    return r + '</g>';
  }
  function onde(x, y, t, col) {
    var r = "";
    for (var k = 0; k < 3; k++) { var p = (t * 0.8 + k / 3) % 1; r += '<circle cx="' + x + '" cy="' + y + '" r="' + lerp(20, 110, p) + '" fill="none" stroke="' + (col || C.q) + '" stroke-width="4" opacity="' + (1 - p) + '"/>'; }
    return r;
  }
  function lastra(x, y, s, rot) {
    var r = '<g transform="translate(' + x + ',' + y + ') rotate(' + rot + ') scale(' + s + ')"><path d="M -50 -26 L 46 -30 L 54 18 L -40 28 Z" fill="' + ETERNIT + '" stroke="' + C.ink + '" stroke-width="3"/>';
    for (var k = -3; k <= 3; k++) r += '<line x1="' + (k * 13) + '" y1="-28" x2="' + (k * 13 + 4) + '" y2="24" stroke="#8E8B84" stroke-width="3"/>';
    return r + '</g>';
  }
  function bancoMercato(x, y, s, rot) {
    return '<g transform="translate(' + x + ',' + y + ') rotate(' + rot + ') scale(' + s + ')"><path d="M -60 -50 L 60 -50 L 72 -20 L -72 -20 Z" fill="' + C.q + '" stroke="' + C.ink + '" stroke-width="3"/><path d="M -60 -50 L -36 -50 L -42 -20 L -72 -20 Z M -12 -50 L 12 -50 L 14 -20 L -14 -20 Z M 36 -50 L 60 -50 L 72 -20 L 42 -20 Z" fill="#FBF7EE"/><rect x="-60" y="-20" width="120" height="50" fill="#D9C7A6" stroke="' + C.ink + '" stroke-width="3"/></g>';
  }

  // ---------- 1 · GANCIO ----------
  QN.scene.gancio = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + CIELO + '"/><rect y="760" width="' + CW + '" height="140" fill="' + ASF + '"/>';
    o += nuvola(600, 230, 1.3);
    o += imbuto(640 + Math.sin(t * 0.6) * 40, 760, 470, 260, t, 0.9);
    for (var i = 0; i < 4; i++) o += pino(90 + i * 120, 770, 0.9, Math.sin(t * 3 + i) * 6 + 8);
    var c = popT(t, A.aria1 - 0.5, 0.4);
    if (c.o > 0) o += '<g opacity="' + c.o + '">' + centralina(820, 860, 1.2 * c.s, t) + onde(820, 685, t, C.acc) + '</g>';
    var l1 = popT(t, -1, 0.35), l2 = popT(t, A.tornado1 - 0.25, 0.35), l3 = popT(t, A.aria1 - 0.8, 0.4);
    var th = lerp(lerp(118, 200, eo(P(t, A.tornado1 - 0.3, 0.3))), 300, eo(P(t, A.aria1 - 0.82, 0.3)));
    o += '<g transform="translate(40,40) rotate(-2)">' +
      '<rect width="900" height="' + th + '" rx="26" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5" opacity="' + l1.o + '"/>' +
      G(T(36, 88, "PERCHÉ A MONTESACRO", { size: 64 }), "", l1.o) +
      G(T(36, 172, "DOPO IL TORNADO", { size: 62 }), "", l2.o) +
      G(T(36, 268, 'hanno controllato l\'aria<tspan fill="' + C.acc + '">?</tspan>', { f: "Ser", size: 76, fill: C.q }), "", l3.o) + "</g>";
    return o;
  };

  // ---------- 2 · LUOGO: Conca d'Oro, la mattina del 3 giugno ----------
  QN.scene.luogo = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="#EEF0E2"/>';
    for (var i = 0; i < 12; i++) { var bx = 40 + (i % 4) * 240, by = 60 + Math.floor(i / 4) * 290; o += '<rect x="' + bx + '" y="' + by + '" width="170" height="200" rx="10" fill="#DCDDC8"/>'; }
    o += '<rect x="0" y="300" width="' + CW + '" height="46" fill="#FBF7EE" stroke="#B9BAA4" stroke-width="2"/>';
    o += '<rect x="610" y="0" width="46" height="' + CH + '" fill="#FBF7EE" stroke="#B9BAA4" stroke-width="2"/>';
    o += popG(t, A.maggia1 - 0.2, 300, 331, T(0, 0, "via Val Maggia", { f: "Ser", size: 36, anchor: "middle", fill: C.qd }), 0.35);
    o += popG(t, A.valsava - 0.2, 633, 720, '<g transform="rotate(-90)">' + T(0, 12, "via Valsavaranche", { f: "Ser", size: 36, anchor: "middle", fill: C.qd }) + '</g>', 0.35);
    o += popG(t, A.conca - 0.15, 250, 130, tag("CONCA D'ORO", C.card, C.q, 50, 22, -3), 0.35);
    var k = popT(t, A.nove - 0.25, 0.4);
    if (k.o > 0) {
      o += '<g opacity="' + k.o + '" transform="translate(250,560) scale(' + k.s + ')"><circle r="92" fill="#FBF7EE" stroke="' + C.ink + '" stroke-width="6"/>';
      for (i = 0; i < 12; i++) o += '<line x1="0" y1="-78" x2="0" y2="-66" stroke="' + C.ink + '" stroke-width="4" transform="rotate(' + i * 30 + ')"/>';
      o += '<line x1="0" y1="0" x2="-48" y2="0" stroke="' + C.ink + '" stroke-width="8" stroke-linecap="round"/><line x1="0" y1="0" x2="0" y2="-66" stroke="' + C.ink + '" stroke-width="5" stroke-linecap="round"/>' + T(0, 140, "ore 9", { f: "Ser", size: 40, anchor: "middle", fill: C.qd }) + '</g>';
    }
    var tp = P(t, A.tornado2 - 0.4, 1.6);
    if (tp > 0) o += imbuto(lerp(1060, 700, eio(tp)), 640, 360, 200, t, clamp(tp * 3));
    o += QN.timbroSbatte(t, A.g3a - 0.3, "3", "GIU", "2026", C.q, 820, 150);
    return o;
  };

  // ---------- 3 · STORIA: 1645 e il litorale ----------
  QN.scene.storia = function (t) {
    var o = QN.sfondoEpoca(t);
    var cut = A.solito - 0.5;
    var fa = 1 - P(t, cut, 0.35);
    if (fa > 0) {
      var a = '<rect y="560" width="330" height="340" fill="' + SEA + '" opacity=".7"/>';
      for (var i = 0; i < 4; i++) a += '<path d="M ' + (20 + i * 70) + ' ' + (620 + (i % 2) * 60) + ' q 18 -14 36 0 q 18 14 36 0" fill="none" stroke="#FBF7EE" stroke-width="4"/>';
      a += '<rect x="330" y="760" width="650" height="140" fill="#C8B892"/>';
      // il profilo di Roma
      a += '<path d="M 420 760 L 420 650 L 470 650 L 470 610 L 520 610 L 520 650 L 580 650 L 580 560 A 70 70 0 0 1 720 560 L 720 650 L 780 650 L 780 600 L 830 600 L 830 650 L 900 650 L 900 760 Z" fill="#D4B58C" stroke="' + C.ink + '" stroke-width="5"/>';
      a += '<line x1="650" y1="490" x2="650" y2="450" stroke="' + C.ink + '" stroke-width="5"/>';
      var k = popT(t, A.anno1645 - 0.25, 0.4), kf = 1 - P(t, A.mare - 0.5, 0.35);
      if (k.o > 0 && kf > 0) a += '<g opacity="' + k.o * kf + '" transform="translate(490,300) rotate(-4) scale(' + k.s + ')"><rect x="-240" y="-120" width="480" height="220" rx="24" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="6"/>' + T(0, 40, "1645", { size: 150, anchor: "middle", fill: C.qd, ls: 6 }) + '</g>';
      var mv = P(t, A.mare - 0.4, A.centro - A.mare + 0.9);
      if (mv > 0) a += imbuto(lerp(140, 650, eio(mv)), 770, 420, 220, t, clamp(mv * 4));
      a += popG(t, A.mare - 0.1, 170, 520, tag("DAL MARE", C.card, "#3D6A9C", 40, 18, -3), 0.35);
      a += popG(t, A.centro - 0.1, 650, 380, tag("FINO AL CENTRO", C.ink, C.card, 40, 18, 3), 0.35);
      var st = P(t, A.enormi - 0.1, 0.3);
      if (st > 0) a += '<g opacity="' + clamp(st * 4) + '" transform="translate(490,170) rotate(-6) scale(' + lerp(2.2, 1, eo(st)) + ')"><rect x="-230" y="-55" width="460" height="100" rx="14" fill="' + C.card + '" fill-opacity=".9" stroke="' + C.acc + '" stroke-width="8"/>' + T(0, 20, "DANNI ENORMI", { size: 56, anchor: "middle", fill: C.acc, ls: 2 }) + '</g>';
      o += '<g opacity="' + fa + '">' + a + '</g>';
    }
    var fb = P(t, cut, 0.35);
    if (fb > 0) {
      var b = '<rect width="' + CW + '" height="' + CH + '" fill="#EEF0E2"/>';
      b += '<path d="M 0 0 L 250 0 C 300 200 220 400 300 600 C 340 720 300 820 330 900 L 0 900 Z" fill="' + SEA + '" opacity=".75"/>';
      b += '<circle cx="660" cy="380" r="180" fill="#DCDDC8" stroke="' + C.ink + '" stroke-width="4"/>' + T(660, 395, "ROMA", { size: 60, anchor: "middle", fill: C.qd, ls: 4 });
      [[300, 560, 0], [270, 300, 0.6]].forEach(function (pp, k) {
        var q = P(t, A.litorale - 0.6 + pp[2], 0.4);
        if (q > 0) b += '<g transform="translate(' + pp[0] + ',' + pp[1] + ') scale(0.45)">' + imbuto(0, 0, 320, 180, t + k, clamp(q * 3)) + '</g>';
      });
      b += popG(t, A.litorale - 0.2, 330, 760, tag("DI SOLITO SUL LITORALE", C.card, "#3D6A9C", 40, 18, -2), 0.35);
      b += popG(t, A.litorale + 0.3, 660, 640, T(0, 0, "in città è raro", { f: "Ser", size: 46, anchor: "middle", fill: C.qd }), 0.35);
      o += '<g opacity="' + fb + '">' + b + '</g>';
    }
    return o;
  };

  // ---------- 4 · IL 3 GIUGNO ----------
  QN.scene.giugno = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + CIELO + '"/><rect y="720" width="' + CW + '" height="180" fill="' + ASF + '"/>';
    var sc = eo(P(t, A.supercella - 0.5, 0.8));
    o += nuvola(490, lerp(40, 190, sc), lerp(0.9, 1.5, sc));
    var fu = P(t, A.invece, 0.8);
    if (fu > 0) o += imbuto(490 + Math.sin(t * 0.7) * 50, 730, lerp(60, 520, eo(fu)), 260, t, clamp(fu * 3));
    o += popG(t, A.supercella - 0.1, 220, 110, tag("SUPERCELLA", C.card, C.ink, 46, 20, -3), 0.35);
    o += popG(t, A.municipio - 0.3, 760, 110, tag("III MUNICIPIO", C.card, C.q, 46, 20, 3), 0.35);
    // gli alberi che cadono
    var al = P(t, A.alberi - 0.6, 0.8);
    if (al > 0) for (var i = 0; i < 3; i++) o += pino(90 + i * 90, 770, 0.7, eo(clamp(al * 1.5 - i * 0.2)) * (70 + i * 6));
    o += popG(t, A.alberi - 0.3, 200, 400, tag("60 ALBERI", C.card, C.tree2, 52, 22, -3), 0.35);
    // i banchi del mercato
    var bk = P(t, A.banchi - 0.3, 1.2);
    if (bk > 0) for (i = 0; i < 3; i++) { var f = eo(clamp(bk * 1.6 - i * 0.25)); o += bancoMercato(lerp(700 + i * 90, 640 + i * 120 + h(i) * 60, f), lerp(800, 480 - i * 70, f), 0.8, f * (120 + i * 70)); }
    o += popG(t, A.banchi - 0.1, 780, 340, tag("26 BANCHI", C.card, C.acc, 52, 22, 3), 0.35);
    // i tetti
    var tt = P(t, A.tetti1 - 0.4, 0.8);
    if (tt > 0) for (i = 0; i < 3; i++) o += lastra(420 + i * 70, lerp(640, 300 - i * 60, eo(tt)), 0.9, tt * (200 + i * 90));
    o += popG(t, A.tetti1 - 0.1, 490, 520, T(0, 0, "tetti scoperchiati", { f: "Ser", size: 44, anchor: "middle", fill: C.card }), 0.35);
    return o;
  };

  // ---------- 5 · IL DETTAGLIO: l'amianto e le centraline ----------
  QN.scene.dettaglio = function (t) {
    var cut = A.asl - 0.35;
    var o = "";
    var fa = 1 - P(t, cut, 0.35);
    if (fa > 0) {
      var a = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.card + '"/>' + QN.retino(CW, CH, 0.05);
      var t1 = 1 - P(t, A.detriti - 0.3, 0.3);
      if (t1 > 0) a += '<g opacity="' + t1 + '">' + popG(t, A.dett + 0.05, 490, 450, tag("IL DETTAGLIO", C.card, C.acc, 64, 28, -4), 0.35) + '</g>';
      var st = P(t, A.detriti - 0.3, 0.4);
      if (st > 0) {
        a += '<g opacity="' + clamp(st * 2) + '"><rect y="520" width="' + CW + '" height="380" fill="' + ASF + '"/><line x1="0" y1="710" x2="' + CW + '" y2="710" stroke="#FBF7EE" stroke-width="8" stroke-dasharray="50 40"/>';
        var sg = P(t, A.sigilla - 0.2, 0.8), via = P(t, A.sigilla + 0.9, 0.8);
        for (var i = 0; i < 7; i++) {
          var x = 90 + i * 130 + h(i) * 30, y = 600 + h(i + 4) * 220, q = clamp(st * 3 - i * 0.2);
          if (q <= 0) continue;
          var xx = x + eio(via) * 1100;
          a += '<g opacity="' + q + '">' + lastra(xx, y, 0.9, h(i + 1) * 60 - 30);
          if (sg > 0) a += '<rect x="' + (xx - 62) + '" y="' + (y - 40) + '" width="124" height="80" rx="16" fill="#E6F0F7" opacity="' + 0.6 * clamp(sg * 2 - i * 0.15) + '" stroke="' + C.ink + '" stroke-width="2"/>';
          a += '</g>';
        }
        a += '</g>';
      }
      a += popG(t, A.amianto1 - 0.2, 490, 180, tag("AMIANTO", C.card, C.acc, 64, 28, -3), 0.35);
      a += popG(t, A.coperture - 0.2, 490, 300, T(0, 0, "dalle coperture", { f: "Ser", size: 50, anchor: "middle", fill: C.qd }), 0.35);
      a += popG(t, A.sigilla - 0.1, 490, 420, tag("SIGILLATO E PORTATO VIA", C.ink, C.card, 40, 18, 2), 0.35);
      o += '<g opacity="' + fa + '">' + a + '</g>';
    }
    var fb = P(t, cut, 0.35);
    if (fb > 0) {
      var b = '<rect width="' + CW + '" height="' + CH + '" fill="#EEF0E2"/>';
      b += '<rect x="0" y="380" width="' + CW + '" height="46" fill="#FBF7EE" stroke="#B9BAA4" stroke-width="2"/><rect x="560" y="0" width="46" height="' + CH + '" fill="#FBF7EE" stroke="#B9BAA4" stroke-width="2"/><rect x="0" y="700" width="' + CW + '" height="40" fill="#FBF7EE" stroke="#B9BAA4" stroke-width="2"/>';
      b += popG(t, A.asl - 0.15, 260, 110, tag("ASL ROMA 1", C.card, C.q, 50, 22, -3), 0.35);
      var pts = [[230, 400, A.tre - 0.3], [583, 250, A.tre - 0.05], [800, 720, A.tre + 0.2], [330, 640, A.scuola - 0.3]];
      pts.forEach(function (pp, k) {
        var q = popT(t, Math.min(pp[2], A.centraline + 0.2 + k * 0.25), 0.35);
        if (q.o > 0) b += '<g opacity="' + q.o + '">' + onde(pp[0], pp[1] - 60, t + k * 0.3) + centralina(pp[0], pp[1], 0.6 * q.s, t) + '</g>';
      });
      var sc = popT(t, A.scuola - 0.35, 0.35);
      if (sc.o > 0) b += '<g opacity="' + sc.o + '" transform="translate(330,800) scale(' + sc.s + ')"><path d="M -110 60 L -110 -10 L 0 -60 L 110 -10 L 110 60 Z" fill="#E9D8B6" stroke="' + C.ink + '" stroke-width="4"/>' + T(0, 40, "SCUOLA", { size: 34, anchor: "middle", ls: 2 }) + '</g>';
      b += popG(t, A.centraline - 0.1, 760, 110, tag("4 CENTRALINE", C.card, C.ink, 50, 22, 3), 0.35);
      o += '<g opacity="' + fb + '">' + b + '</g>';
    }
    return o;
  };

  // ---------- 6 · POI: la richiesta di stato di calamità ----------
  QN.scene.poi = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.card + '"/>' + QN.retino(CW, CH, 0.05);
    function palazzo(x, y, nome, col) {
      return '<g transform="translate(' + x + ',' + y + ')"><path d="M -130 0 L -130 -170 L 0 -240 L 130 -170 L 130 0 Z" fill="' + col + '" stroke="' + C.ink + '" stroke-width="5"/>' +
        [-80, -27, 27, 80].map(function (cx) { return '<rect x="' + (cx - 12) + '" y="-150" width="24" height="130" fill="#FBF7EE" stroke="' + C.ink + '" stroke-width="3"/>'; }).join("") +
        T(0, 60, nome, { size: 40, anchor: "middle", ls: 2 }) + '</g>';
    }
    o += popG(t, A.poi + 0.1, 220, 640, palazzo(0, 0, "COMUNE", "#E6D9C2"), 0.35);
    o += popG(t, A.regione - 0.4, 760, 640, palazzo(0, 0, "REGIONE", "#D9E2E8"), 0.35);
    var d = P(t, A.calamita - 0.6, 1.4);
    if (d > 0) {
      var x = lerp(220, 760, eio(d)), y = 330 - Math.sin(d * Math.PI) * 120;
      o += '<g opacity="' + clamp(d * 4) + '" transform="translate(' + x + ',' + y + ') rotate(' + lerp(-6, 4, d) + ')"><rect x="-150" y="-100" width="300" height="200" rx="10" fill="#FBF7EE" stroke="' + C.ink + '" stroke-width="5"/>' +
        T(0, -40, "RICHIESTA", { size: 36, anchor: "middle", ls: 2 }) + T(0, 6, "stato di", { f: "Ser", size: 36, anchor: "middle", fill: C.qd }) + T(0, 52, "calamità", { f: "Ser", size: 44, anchor: "middle", fill: C.acc }) + '</g>';
    }
    return o;
  };

  // ---------- 7 · RISPOSTA ----------
  QN.scene.risposta = function (t) {
    var o = '<rect width="490" height="430" fill="' + CIELO + '"/><path d="M 40 300 L 245 160 L 450 300 Z" fill="' + ETERNIT + '" stroke="' + C.ink + '" stroke-width="5"/><path d="M 245 160 L 300 205 L 260 250 L 310 300 L 210 300 L 230 240 Z" fill="' + CIELO + '" stroke="' + C.ink + '" stroke-width="4"/><rect x="80" y="300" width="330" height="130" fill="#E6D9C2" stroke="' + C.ink + '" stroke-width="5"/>';
    o += lastra(120 + Math.sin(t) * 6, 110, 0.7, 20 + t * 20) + lastra(380, 80 + Math.sin(t * 1.3) * 8, 0.6, -30 - t * 15);
    o += '<rect x="490" width="490" height="430" fill="' + CIELO2 + '"/><rect x="490" y="380" width="490" height="50" fill="' + PRATO + '"/>';
    o += centralina(735, 400, 1.0, t) + onde(735, 255, t, C.q);
    o += '<line x1="490" y1="0" x2="490" y2="430" stroke="' + C.ink + '" stroke-width="5"/>';
    o += '<rect y="430" width="' + CW + '" height="470" fill="' + C.card + '" opacity=".97"/><line x1="0" y1="430" x2="' + CW + '" y2="430" stroke="' + C.ink + '" stroke-width="5"/>';
    o += popG(t, A.risp - 0.05, 490, 545, QN.marchio(0, 0, 100, { anchor: "middle", maxW: 880 }), 0.35);
    o += popG(t, A.prudenza - 0.35, 490, 652, T(0, 0, "per prudenza", { f: "Ser", size: 70, fill: C.qd, anchor: "middle" }), 0.35);
    o += popG(t, A.tetti2 - 0.35, 490, 755, T(0, 0, "TETTI CON L'AMIANTO", { size: 62, anchor: "middle", ls: 2 }), 0.35);
    o += popG(t, A.controllata - 0.45, 490, 852, T(0, 0, "l'aria va controllata", { f: "Ser", size: 64, fill: C.q, anchor: "middle" }), 0.35);
    return o;
  };
})();
