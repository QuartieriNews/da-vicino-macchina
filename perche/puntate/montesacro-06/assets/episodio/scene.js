/* ==========================================================================
   "Perché le montagne?" n.6 · MONTESACRO — le strade con i nomi dei monti
   Cartolina 980 × 900 px, t = secondi del video.
   ========================================================================== */
(function () {
  "use strict";
  var C = QN.C, A = QN.A, CW = QN.CW, CH = QN.CH;
  var clamp = QN.clamp, lerp = QN.lerp, P = QN.P, eo = QN.eo;
  var T = QN.T, G = QN.G, popT = QN.popT, popG = QN.popG, tag = QN.tag;

  QN.periodo = function (t) {
    if (t >= A.torniamo && t < A.guerra) return { testo: "1924", colore: C.qd };
    if (t >= A.guerra && t < A.fino) return { testo: "1947", colore: C.qd };
    return { testo: "OGGI", colore: C.tree2 };
  };

  var SKY = "#D8E6EE", ROCCIA = "#8E8A99", ROCCIA2 = "#77738A", NEVE = "#FFFFFF", COLLE = "#8DAE6A", COLLE2 = "#76985A";
  var OCRA = "#E3B37A", OCRA2 = "#CE9A5E", ROSA = "#E6A98E", ROSA2 = "#D08E72", TETTO = "#B5523B";
  var TRAV = "#EFE6D2", TRAV2 = "#BDB29A", FUSTO = "#8A6A4E", ALB = "#5E8F3E", MURO = "#E8C79A", MURO2 = "#D2AD7C";
  var ITA = "#C6D8A0", ESTERO = "#DCCDB0", ORO = "#E8B931", ORO2 = "#C9961E";

  function h(i) { var x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); }

  // una montagna: cima a (x, y-hh), base larga w; neve in cima se snow
  function monte(x, y, w, hh, col, snow, seed) {
    var l = x - w / 2, r = x + w / 2, tx = x + (h(seed) - 0.5) * w * 0.15, ty = y - hh;
    var d = "M " + l + " " + y + " L " + lerp(l, tx, 0.45) + " " + lerp(y, ty, 0.5 + h(seed + 1) * 0.15) + " L " + lerp(l, tx, 0.7) + " " + lerp(y, ty, 0.62) +
      " L " + tx + " " + ty + " L " + lerp(tx, r, 0.35) + " " + lerp(ty, y, 0.3) + " L " + lerp(tx, r, 0.55) + " " + lerp(ty, y, 0.42) + " L " + r + " " + y + " Z";
    var o = '<path d="' + d + '" fill="' + col + '" stroke="' + C.ink + '" stroke-width="4" stroke-linejoin="round"/>';
    if (snow) {
      var k = 0.3;
      o += '<path d="M ' + lerp(tx, lerp(l, tx, 0.7), 1 - k) + " " + lerp(ty, lerp(y, ty, 0.62), 1 - k) + " L " + tx + " " + ty + " L " + lerp(tx, lerp(tx, r, 0.35), k * 2.2) + " " + lerp(ty, lerp(ty, y, 0.3), k * 2.2) +
        " L " + lerp(tx, r, 0.12) + " " + (ty + hh * 0.2) + " L " + (tx - w * 0.03) + " " + (ty + hh * 0.14) + ' Z" fill="' + NEVE + '" stroke="' + C.ink + '" stroke-width="3" stroke-linejoin="round"/>';
    }
    return o;
  }
  // colline tonde (Euganei, Gargano)
  function colle(x, y, w, hh, col) {
    return '<path d="M ' + (x - w / 2) + " " + y + " Q " + (x - w / 4) + " " + (y - hh * 1.3) + " " + x + " " + (y - hh) + " Q " + (x + w / 4) + " " + (y - hh * 0.7) + " " + (x + w / 2) + " " + y + ' Z" fill="' + col + '" stroke="' + C.ink + '" stroke-width="4" stroke-linejoin="round"/>';
  }
  // le cinque montagne delle targhe, sulla linea dell'orizzonte
  var CIME = [
    function (s) { return monte(150, 900, 300 * s, 250 * s, ROCCIA, true, 1); },   // Gottardo
    function (s) { return monte(330, 900, 260 * s, 190 * s, ROCCIA2, true, 4); },  // Cimone
    function (s) { return monte(505, 900, 280 * s, 220 * s, ROCCIA, true, 7); },   // Maiella
    function (s) { return monte(680, 900, 320 * s, 290 * s, ROCCIA2, true, 10); }, // Monte Rosa
    function (s) { return colle(860, 900, 260 * s, 120 * s, COLLE); }              // Euganei
  ];
  function orizzonte(vis) {
    var o = "";
    for (var i = 0; i < 5; i++) if (vis[i] > 0) o += '<g opacity="' + clamp(vis[i] * 3) + '">' + CIME[i](Math.max(0.01, vis[i])) + '</g>';
    return o;
  }
  // targa di strada romana in travertino, centrata in 0,0
  function targa(text, size) {
    var w = text.length * size * 0.56 + 90, hh = size * 1.9;
    return '<rect x="' + -w / 2 + '" y="' + -hh / 2 + '" width="' + w + '" height="' + hh + '" rx="6" fill="' + TRAV + '" stroke="' + C.ink + '" stroke-width="5"/>' +
      '<rect x="' + (-w / 2 + 12) + '" y="' + (-hh / 2 + 12) + '" width="' + (w - 24) + '" height="' + (hh - 24) + '" fill="none" stroke="' + TRAV2 + '" stroke-width="3"/>' +
      T(0, size * 0.36, text, { size: size, anchor: "middle", fill: "#3A3340", ls: 3 });
  }
  function villino(x, y, s, col, col2) {
    var r = '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')">';
    r += '<rect x="-100" y="-170" width="200" height="170" fill="' + col + '" stroke="' + C.ink + '" stroke-width="4"/>';
    r += '<path d="M -118 -170 L -60 -230 L 60 -230 L 118 -170 Z" fill="' + TETTO + '" stroke="' + C.ink + '" stroke-width="4" stroke-linejoin="round"/>';
    for (var k = 0; k < 2; k++) r += '<rect x="' + (-70 + k * 100) + '" y="-145" width="40" height="50" rx="4" fill="#5C6E7A" stroke="' + C.ink + '" stroke-width="3"/><rect x="' + (-76 + k * 100) + '" y="-145" width="52" height="50" fill="none" stroke="' + col2 + '" stroke-width="5"/>';
    r += '<path d="M -22 0 L -22 -56 Q 0 -76 22 -56 L 22 0 Z" fill="#6E5A44" stroke="' + C.ink + '" stroke-width="3"/>';
    return r + '</g>';
  }
  function albero(x, y, s) {
    return '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')"><rect x="-7" y="-80" width="14" height="80" fill="' + FUSTO + '" stroke="' + C.ink + '" stroke-width="3"/><circle cx="0" cy="-112" r="50" fill="' + ALB + '" stroke="' + C.ink + '" stroke-width="3"/></g>';
  }
  function corona(s) {
    return '<g transform="scale(' + s + ')"><path d="M -120 60 L -140 -60 L -70 0 L 0 -90 L 70 0 L 140 -60 L 120 60 Z" fill="' + ORO + '" stroke="' + C.ink + '" stroke-width="5" stroke-linejoin="round"/>' +
      '<rect x="-128" y="56" width="256" height="40" rx="8" fill="' + ORO2 + '" stroke="' + C.ink + '" stroke-width="5"/>' +
      '<circle cx="-140" cy="-66" r="14" fill="' + ORO + '" stroke="' + C.ink + '" stroke-width="4"/><circle cx="0" cy="-98" r="16" fill="' + ORO + '" stroke="' + C.ink + '" stroke-width="4"/><circle cx="140" cy="-66" r="14" fill="' + ORO + '" stroke="' + C.ink + '" stroke-width="4"/>' +
      '<circle cx="-60" cy="76" r="9" fill="' + C.acc + '"/><circle cx="0" cy="76" r="9" fill="#3E7CB1"/><circle cx="60" cy="76" r="9" fill="' + C.acc + '"/></g>';
  }

  // ---- la cartina dell'alto Adriatico: confine 1924 (k=0) → 1947 (k=1) ----
  var B24 = [[600, 0], [700, 200], [720, 380], [650, 470], [605, 515], [560, 900]];
  var B47 = [[250, 0], [262, 200], [252, 330], [238, 385], [232, 420], [200, 900]];
  var MARE = "M 0 380 L 200 380 L 232 420 L 252 470 L 282 560 L 302 680 L 342 800 L 382 860 L 420 800 L 452 700 L 502 600 L 562 530 L 600 518 L 650 560 L 720 640 L 820 720 L 980 780 L 980 900 L 0 900 Z";
  function mappa(t, k, pulse) {
    var b = B24.map(function (p, i) { return [lerp(p[0], B47[i][0], k), lerp(p[1], B47[i][1], k)]; });
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + ESTERO + '"/>';
    o += '<path d="M 0 0 ' + b.map(function (p) { return "L " + p[0] + " " + p[1]; }).join(" ") + ' L 0 900 Z" fill="' + ITA + '"/>';
    o += '<path d="' + MARE + '" fill="' + C.water + '" stroke="' + C.ink + '" stroke-width="4" stroke-linejoin="round"/>';
    o += '<path d="M ' + b.slice(0, 5).map(function (p) { return p[0] + " " + p[1]; }).join(" L ") + '" fill="none" stroke="' + C.acc + '" stroke-width="7" stroke-dasharray="18 12" stroke-linecap="round"/>';
    o += '<circle cx="232" cy="420" r="11" fill="' + C.ink + '"/><circle cx="590" cy="512" r="12" fill="' + C.ink + '"/>';
    // il Monte Nevoso
    o += '<g transform="translate(645,395)">' + monte(0, 0, 120, 90, ROCCIA, true, 13) + '</g>';
    if (pulse > 0) o += '<circle cx="645" cy="355" r="' + (70 + 10 * Math.sin(t * 6)) + '" fill="none" stroke="' + C.acc + '" stroke-width="6" opacity="' + pulse + '"/>';
    return o;
  }

  // ---------- 1 · GANCIO ----------
  QN.scene.gancio = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + SKY + '"/>' + orizzonte([1, 1, 1, 1, 1]);
    var l1 = popT(t, -1, 0.35), l2 = popT(t, A.strade1 - 0.3, 0.35), l3 = popT(t, A.montagne1 - 0.5, 0.4);
    var th = lerp(lerp(118, 200, eo(P(t, A.strade1 - 0.35, 0.3))), 300, eo(P(t, A.montagne1 - 0.55, 0.3)));
    o += '<g transform="translate(40,90) rotate(-2)">' +
      '<rect width="900" height="' + th + '" rx="26" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5" opacity="' + l1.o + '"/>' +
      G(T(36, 88, "PERCHÉ A MONTESACRO", { size: 62 }), "", l1.o) +
      G(T(36, 172, "LE STRADE HANNO I NOMI", { size: 62 }), "", l2.o) +
      G(T(36, 268, 'delle montagne<tspan fill="' + C.acc + '">?</tspan>', { f: "Ser", size: 64, fill: C.q }), "", l3.o) + "</g>";
    return o;
  };

  // ---------- 2 · LUOGO: le targhe, una dopo l'altra ----------
  var TARGHE = ["VIALE GOTTARDO", "VIA CIMONE", "VIA MAIELLA", "VIA MONTE ROSA", "PIAZZA DEGLI EUGANEI"];
  QN.scene.luogo = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + SKY + '"/>';
    var st = [A.viale - 0.2, A.cimone - 0.3, A.maiella - 0.3, A.rosa - 0.5, A.euganei - 0.7, A.atlante1 - 0.5];
    var vis = [];
    for (var i = 0; i < 5; i++) vis.push(eo(P(t, st[i + 1] - 0.05, 0.4)));
    var at = P(t, A.atlante1 - 0.45, 0.4);
    o += '<g opacity="' + (1 - 0.6 * at) + '">' + orizzonte(vis) + '</g>';
    var a = 1 - P(t, A.viale - 0.45, 0.3);
    if (a > 0) o += '<g opacity="' + a + '">' + popG(t, A.siamo + 0.1, 490, 300, tag("MONTESACRO", C.card, C.q, 70, 34, -3), 0.35) + '</g>';
    for (var j = 0; j < 5; j++) {
      var out = P(t, st[j + 1] - 0.15, 0.25);
      if (out >= 1) continue;
      var p = popT(t, st[j], 0.35);
      if (p.o <= 0) continue;
      var sz = TARGHE[j].length > 15 ? 52 : 60;
      o += '<g opacity="' + (p.o * (1 - out)) + '" transform="translate(490,' + lerp(400, 560, eo(out)) + ') rotate(-2) scale(' + (p.s * lerp(1, 0.6, out)) + ')">' + targa(TARGHE[j], sz) + '</g>';
    }
    if (at > 0) {
      var bk = popT(t, A.atlante1 - 0.4, 0.45);
      var lib = '<path d="M -300 -150 Q -150 -190 0 -150 L 0 170 Q -150 130 -300 170 Z" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5"/>' +
        '<path d="M 300 -150 Q 150 -190 0 -150 L 0 170 Q 150 130 300 170 Z" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5"/>' +
        '<g transform="translate(-150,110)">' + monte(0, 0, 200, 170, ROCCIA, true, 21) + '</g><g transform="translate(150,110)">' + monte(-40, 0, 150, 120, ROCCIA2, true, 23) + colle(70, 0, 140, 70, COLLE) + '</g>';
      o += '<g opacity="' + bk.o + '" transform="translate(490,500) scale(' + bk.s + ')">' + lib + '</g>';
      o += popG(t, A.atlante1 - 0.2, 490, 200, T(0, 0, "un atlante delle montagne", { f: "Ser", size: 58, anchor: "middle", fill: C.qd }), 0.35);
    }
    return o;
  };

  // ---------- 3 · 1924: la Città Giardino diventa Monte Sacro; le Alpi, gli Appennini, il Gargano ----------
  QN.scene.storia = function (t) {
    var o = QN.sfondoEpoca(t, false);
    var fa = 1 - P(t, A.strade2 - 0.5, 0.35);
    if (fa > 0) {
      var g = "";
      var vf = 1 - P(t, A.collina - 0.6, 0.35);
      if (vf > 0) {
        for (var i = 0; i < 3; i++) { var v = popT(t, A.villini - 0.3 + i * 0.18, 0.4); if (v.o > 0) g += '<g opacity="' + (v.o * vf) + '">' + villino(200 + i * 290, 880, 0.95 * v.s, i % 2 ? ROSA : OCRA, i % 2 ? ROSA2 : OCRA2) + '</g>'; }
        var tr = popT(t, A.villini + 0.2, 0.4);
        if (tr.o > 0) g += '<g opacity="' + (tr.o * vf) + '">' + albero(345, 890, 0.75 * tr.s) + albero(635, 890, 0.75 * tr.s) + '</g>';
      }
      var cl = popT(t, A.collina - 0.4, 0.5);
      if (cl.o > 0) g += '<g opacity="' + cl.o + '"><path d="M 0 900 L 0 760 Q 260 520 520 620 Q 760 700 980 640 L 980 900 Z" fill="' + COLLE + '" stroke="' + C.ink + '" stroke-width="5"/>' +
        '<path d="M 0 860 Q 240 800 490 850 Q 740 900 980 830 L 980 900 L 0 900 Z" fill="' + C.water + '" stroke="' + C.ink + '" stroke-width="4"/></g>';
      // il vecchio nome, poi barrato
      var old = popT(t, A.citta - 0.3, 0.4), of = 1 - P(t, A.collina - 0.5, 0.3);
      if (old.o > 0 && of > 0) {
        var bar = eo(P(t, A.nome1 - 0.1, 0.4));
        g += '<g opacity="' + (old.o * of) + '" transform="translate(400,225) scale(' + old.s + ')">' + tag("CITTÀ GIARDINO ANIENE", C.card, C.q, 46, 36, -2) +
          (bar > 0 ? '<line x1="-290" y1="0" x2="' + lerp(-290, 290, bar) + '" y2="' + lerp(10, -10, bar) + '" stroke="' + C.acc + '" stroke-width="10" stroke-linecap="round"/>' : "") + '</g>';
      }
      var imp = 1 - P(t, A.nome1 - 0.5, 0.3);
      if (imp > 0) g += '<g opacity="' + imp + '">' + popG(t, A.impiegati - 0.3, 490, 370, T(0, 0, "per gli impiegati dello Stato", { f: "Ser", size: 52, anchor: "middle", fill: C.qd }), 0.35) + '</g>';
      g += popG(t, A.sacro - 0.35, 400, 360, tag("MONTE SACRO", C.card, C.acc, 70, 34, -3), 0.4);
      g += popG(t, A.collina - 0.25, 490, 490, T(0, 0, "come la collina sull'Aniene", { f: "Ser", size: 52, anchor: "middle", fill: C.qd }), 0.35);
      o += '<g opacity="' + fa + '">' + g + '</g>';
    }
    var fb = P(t, A.strade2 - 0.5, 0.35);
    if (fb > 0) {
      var al = 0.35 + 0.65 * P(t, A.alpi - 0.2, 0.3), ap = 0.35 + 0.65 * P(t, A.appennini - 0.2, 0.3), ga = 0.35 + 0.65 * P(t, A.gargano - 0.2, 0.3);
      var g2 = '<rect y="690" width="' + CW + '" height="210" fill="' + C.past2 + '"/>';
      g2 += '<g opacity="' + al + '">' + monte(120, 700, 260, 330, ROCCIA, true, 31) + monte(270, 700, 240, 380, ROCCIA2, true, 33) + monte(380, 700, 200, 260, ROCCIA, true, 35) + '</g>';
      g2 += '<g opacity="' + ap + '">' + monte(500, 700, 220, 200, "#9C8F7E", true, 37) + monte(620, 700, 220, 230, "#A89A86", false, 39) + '</g>';
      g2 += '<g opacity="' + ga + '">' + colle(800, 700, 220, 140, COLLE2) + '<path d="M 900 700 L 980 700 L 980 900 L 880 900 Z" fill="' + C.water + '" stroke="' + C.ink + '" stroke-width="4"/></g>';
      var lp = function (a) { return clamp(P(t, a - 0.25, 0.3)); };
      g2 += T(490, 820, '<tspan fill-opacity="' + lp(A.alpi) + '">ALPI</tspan><tspan fill-opacity="' + lp(A.appennini) + '">  ·  APPENNINI</tspan><tspan fill-opacity="' + lp(A.gargano) + '">  ·  GARGANO</tspan>', { size: 52, anchor: "middle", fill: C.ink, ls: 2 });
      g2 += popG(t, A.monti - 0.4, 400, 270, T(0, 0, "strade con i nomi dei monti", { f: "Ser", size: 52, anchor: "middle", fill: C.qd }), 0.35);
      o += '<g opacity="' + fb + '">' + g2 + '</g>';
    }
    o += QN.timbroSbatte(t, A.y1924 - 0.1, "", "", "1924", C.qd);
    return o;
  };

  // ---------- 4 · IL DETTAGLIO: via Monte Nevoso, il principe, il confine che si sposta ----------
  QN.scene.dettaglio = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.past + '"/>' + QN.retino(CW, CH, 0.06);
    var m1 = P(t, A.y1924b - 0.4, 0.4) * (1 - P(t, A.re - 0.6, 0.35));
    var m2 = P(t, A.guerra - 0.5, 0.4);
    if (m1 > 0) o += '<g opacity="' + m1 + '">' + mappa(t, 0, P(t, A.italiano - 0.3, 0.3) * (1 - P(t, A.fiume - 0.3, 0.3))) + '</g>';
    if (m2 > 0) o += '<g opacity="' + m2 + '">' + mappa(t, eo(P(t, A.y1947 + 0.2, 1.4)), P(t, A.slovenia - 0.4, 0.3)) + '</g>';
    var a1 = 1 - P(t, A.anche - 0.2, 0.3);
    if (a1 > 0) o += '<g opacity="' + a1 + '">' + popG(t, A.dett + 0.05, 490, 450, tag("IL DETTAGLIO", C.card, C.acc, 64, 28, -4), 0.35) + '</g>';
    // la targa: prima grande, poi in alto sopra la cartina
    var tg = popT(t, A.anche + 0.05, 0.4), up = eo(P(t, A.y1924b - 0.45, 0.5)), tf = 1 - P(t, A.re - 0.6, 0.35);
    if (tg.o > 0 && tf > 0) o += '<g opacity="' + (tg.o * tf) + '" transform="translate(490,' + lerp(450, 120, up) + ') rotate(-2) scale(' + (tg.s * lerp(1.1, 0.8, up)) + ')">' + targa("VIA MONTE NEVOSO", 60) + '</g>';
    if (m1 > 0) {
      o += '<g opacity="' + m1 + '">' + popG(t, A.italiano - 0.3, 300, 285, tag("NEL 1924: ITALIA", C.card, C.q, 46, 30, -3), 0.35) +
        popG(t, A.fiume - 0.3, 640, 650, tag("FIUME", C.card, C.ink, 46, 26, -2), 0.35) + '</g>';
    }
    // il principe di Montenevoso
    var pr = P(t, A.re - 0.45, 0.35) * (1 - P(t, A.guerra - 0.5, 0.35));
    if (pr > 0) {
      var cr = popT(t, A.re - 0.35, 0.45);
      o += '<g opacity="' + (pr * cr.o) + '" transform="translate(490,380) scale(' + (1.4 * cr.s) + ')">' + corona(1) + '</g>';
      o += '<g opacity="' + pr + '">' + popG(t, A.dannunzio - 0.35, 490, 640, tag("GABRIELE D'ANNUNZIO", C.card, C.q, 52, 36, -2), 0.35) +
        popG(t, A.principe - 0.25, 490, 790, T(0, 0, "principe di Montenevoso", { f: "Ser", size: 58, anchor: "middle", fill: C.qd }), 0.35) + '</g>';
    }
    if (m2 > 0) {
      var ju = 1 - P(t, A.slovenia - 0.6, 0.3);
      o += '<g opacity="' + m2 + '">' + popG(t, A.y1947 - 0.3, 300, 285, tag("1947", C.card, C.acc, 60, 30, -3), 0.35) +
        (ju > 0 ? '<g opacity="' + ju + '">' + popG(t, A.jugoslavia - 0.35, 720, 220, tag("JUGOSLAVIA", C.card, C.ink, 52, 30, 2), 0.35) + '</g>' : "") +
        popG(t, A.slovenia - 0.55, 700, 220, tag("OGGI: SLOVENIA", C.card, C.q, 52, 32, 2), 0.35) + '</g>';
    }
    return o;
  };

  // ---------- 5 · OGGI: la targa è ancora lì ----------
  QN.scene.oggi = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + MURO + '"/>';
    for (var r = 0; r < 9; r++) o += '<line x1="0" y1="' + (100 * r + 40) + '" x2="' + CW + '" y2="' + (100 * r + 40) + '" stroke="' + MURO2 + '" stroke-width="3"/>';
    o += '<rect x="930" y="0" width="22" height="900" fill="#9A8B78" stroke="' + C.ink + '" stroke-width="3"/>';
    o += '<path d="M 70 900 L 70 800 Q 150 760 230 800 L 230 900 Z" fill="#6E5A44" stroke="' + C.ink + '" stroke-width="4"/>';
    o += '<g transform="translate(490,330) rotate(-1)">' + targa("VIA MONTE NEVOSO", 66) + '</g>';
    o += popG(t, A.ancora - 0.35, 490, 560, tag("LA VIA C'È ANCORA", C.card, C.q, 62, 34, -3), 0.35);
    o += popG(t, A.italia - 0.45, 490, 720, T(0, 0, "la montagna, in Slovenia", { f: "Ser", size: 56, anchor: "middle", fill: C.qd, stroke: MURO, sw: 10 }), 0.35);
    return o;
  };

  // ---------- 6 · RISPOSTA ----------
  QN.scene.risposta = function (t) {
    var o = '<rect width="' + CW + '" height="430" fill="' + SKY + '"/>';
    o += '<g transform="translate(0,-470)">' + orizzonte([1, 1, 1, 1, 1]) + '</g>';
    o += '<rect y="430" width="' + CW + '" height="470" fill="' + C.card + '" opacity=".97"/><line x1="0" y1="430" x2="' + CW + '" y2="430" stroke="' + C.ink + '" stroke-width="5"/>';
    o += popG(t, A.risp - 0.05, 490, 545, QN.marchio(0, 0, 100, { anchor: "middle", maxW: 880 }), 0.35);
    var p = 1 - P(t, A.quartiere2 - 0.45, 0.3);
    if (p > 0) o += '<g opacity="' + p + '">' + popG(t, A.documento - 0.3, 490, 700, tag("NESSUN DOCUMENTO LO SPIEGA", C.card, C.ink, 44, 44, -2), 0.35) + '</g>';
    o += popG(t, A.quartiere2 - 0.3, 490, 690, T(0, 0, "un quartiere col nome di un monte", { f: "Ser", size: 50, anchor: "middle", fill: C.qd }), 0.35);
    o += popG(t, A.atlante2 - 0.4, 490, 815, T(0, 0, "UN ATLANTE DI MONTAGNE", { size: 62, anchor: "middle", ls: 2 }), 0.35);
    return o;
  };
})();
