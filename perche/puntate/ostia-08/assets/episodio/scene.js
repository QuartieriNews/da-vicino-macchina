/* ==========================================================================
   "Perché le dune?" n.8 · OSTIA — il Parco del Mare e il Parco delle Dune
   Cartolina 980 × 900 px, t = secondi del video.
   ========================================================================== */
(function () {
  "use strict";
  var C = QN.C, A = QN.A, CW = QN.CW, CH = QN.CH;
  var clamp = QN.clamp, lerp = QN.lerp, P = QN.P, eo = QN.eo, eio = QN.eio;
  var T = QN.T, G = QN.G, popT = QN.popT, popG = QN.popG, tag = QN.tag;
  function popF(t, a, cx, cy, inner, d, rot, fine) { var f = 1 - P(t, fine, 0.3); if (f <= 0) return ""; return '<g opacity="' + f + '">' + popG(t, a, cx, cy, inner, d, rot) + "</g>"; }

  QN.periodo = function (t) {
    if (t >= A.progetto1 - 0.3 && t < A.fine - 0.3) return { testo: "PROGETTO", colore: C.qd };
    if (t >= A.fine - 0.3 && t < A.risp) return { testo: "PREVISTO", colore: C.qd };
    if (t >= A.risp && t < A.riportare - 0.3) return { testo: "PRIMA", colore: C.qd };
    if (t >= A.riportare - 0.3 && t < A.chiusura) return { testo: "DOMANI", colore: C.tree2 };
    return { testo: "OGGI", colore: C.tree2 };
  };

  var MARE = C.water, MARE2 = "#6F94AA", SABBIA = "#EAD9AE", SABBIA2 = "#D9C38E", ASF = "#7E7A78", ASF2 = "#6A6664";
  var MARC = "#D9CFC0", TETTO = "#D7A46A", TETTO2 = "#C48A52", VERDE = "#6E9B4E", VERDE2 = "#4F7A38", TERRA = "#EDE6D3";
  var AUTO = ["#D8443A", "#3E6FA8", "#E2B33C", "#FBF7EE", "#4E8A5A", "#8A5AA8"];

  function h(i) { var x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); }

  // ---------- pezzi della pianta del lungomare ----------
  function mare(y0, y1, t) {
    var r = '<rect y="' + y0 + '" width="' + CW + '" height="' + (y1 - y0) + '" fill="' + MARE + '"/>';
    for (var k = 0; k < 9; k++) {
      var wy = y0 + 22 + (k % 3) * ((y1 - y0 - 40) / 3), wx = ((h(k) * 900 + t * 18) % 1100) - 80;
      r += '<path d="M ' + wx + ' ' + wy + ' q 18 -10 36 0 t 36 0" fill="none" stroke="#FBF7EE" stroke-width="4" opacity=".7"/>';
    }
    return r;
  }
  function spiaggia(y0, y1) {
    var r = '<rect y="' + y0 + '" width="' + CW + '" height="' + (y1 - y0) + '" fill="' + SABBIA + '"/>';
    r += '<path d="M 0 ' + y0 + ' Q 120 ' + (y0 + 14) + ' 245 ' + y0 + ' T 490 ' + y0 + ' T 735 ' + y0 + ' T 980 ' + y0 + '" fill="none" stroke="#FBF7EE" stroke-width="8" opacity=".8"/>';
    return r;
  }
  function auto(x, y, col, s, rot) {
    return '<g transform="translate(' + x + ',' + y + ') rotate(' + (rot || 0) + ') scale(' + (s || 1) + ')"><rect x="-36" y="-17" width="72" height="34" rx="9" fill="' + col + '" stroke="' + C.ink + '" stroke-width="3"/><rect x="-14" y="-12" width="24" height="24" rx="4" fill="#CFE6F2" stroke="' + C.ink + '" stroke-width="2"/></g>';
  }
  function strada(y0, corsie, t, traffico, segna) {
    var lw = 60, y1 = y0 + corsie * lw;
    var r = '<rect y="' + y0 + '" width="' + CW + '" height="' + (y1 - y0) + '" fill="' + ASF + '"/>';
    for (var k = 1; k < corsie; k++) {
      var ly = y0 + k * lw;
      if (corsie === 4 && k === 2) r += '<line x1="0" y1="' + (ly - 4) + '" x2="' + CW + '" y2="' + (ly - 4) + '" stroke="#FBF7EE" stroke-width="4"/><line x1="0" y1="' + (ly + 4) + '" x2="' + CW + '" y2="' + (ly + 4) + '" stroke="#FBF7EE" stroke-width="4"/>';
      else r += '<line x1="0" y1="' + ly + '" x2="' + CW + '" y2="' + ly + '" stroke="#FBF7EE" stroke-width="5" stroke-dasharray="40 30"/>';
    }
    if (traffico > 0) {
      for (var c = 0; c < corsie * 2; c++) {
        var lane = c % corsie, dir = (corsie === 4 ? (lane < 2 ? -1 : 1) : (lane === 0 ? -1 : 1));
        var v = 70 + h(c + 3) * 40, base = h(c + 11) * 1200;
        var x = dir > 0 ? ((base + v * t) % 1200) - 110 : 1090 - ((base + v * t) % 1200);
        r += '<g opacity="' + traffico + '">' + auto(x, y0 + lane * lw + lw / 2, AUTO[c % AUTO.length], 1, dir > 0 ? 0 : 180) + '</g>';
      }
    }
    if (segna > 0) {
      for (var n = 0; n < corsie; n++) {
        var q = popT(segna, n * 0.18, 0.3);
        if (q.o > 0) r += '<g opacity="' + q.o + '" transform="translate(44,' + (y0 + n * lw + lw / 2) + ') scale(' + q.s + ')"><circle r="24" fill="' + C.acc + '" stroke="' + C.ink + '" stroke-width="4"/>' + T(0, 11, String(n + 1), { size: 34, anchor: "middle", fill: C.card }) + '</g>';
      }
    }
    return r;
  }
  function parcheggio(y0, k) {
    var r = '<rect y="' + y0 + '" width="' + CW + '" height="70" fill="' + ASF2 + '"/>';
    for (var x = 20; x < CW; x += 90) r += '<line x1="' + x + '" y1="' + y0 + '" x2="' + x + '" y2="' + (y0 + 70) + '" stroke="#FBF7EE" stroke-width="4"/>';
    for (var i = 0; i < 11; i++) if (h(i + 70) > 0.2) r += '<g opacity="' + k + '">' + auto(65 + i * 90, y0 + 35, AUTO[(i + 2) % AUTO.length], 0.9, 90) + '</g>';
    return r;
  }
  function citta(y0) {
    var r = '<rect y="' + y0 + '" width="' + CW + '" height="' + (CH - y0) + '" fill="' + MARC + '"/>';
    [[10, 160], [200, 190], [420, 150], [600, 200], [830, 150]].forEach(function (b, i) {
      r += '<rect x="' + b[0] + '" y="' + (y0 + 30) + '" width="' + b[1] + '" height="' + (CH - y0) + '" fill="' + (i % 2 ? TETTO : TETTO2) + '" stroke="' + C.ink + '" stroke-width="4"/><line x1="' + b[0] + '" y1="' + (y0 + 30 + 60) + '" x2="' + (b[0] + b[1]) + '" y2="' + (y0 + 30 + 60) + '" stroke="' + C.ink + '" stroke-width="2" opacity=".35"/>';
    });
    for (var p = 0; p < 6; p++) r += pino(90 + p * 165, y0 + 14, 0.8);
    return r;
  }
  function pino(x, y, s) {
    return '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')"><circle r="30" fill="' + VERDE2 + '" stroke="' + C.ink + '" stroke-width="3"/><circle cx="-12" cy="-8" r="16" fill="' + VERDE + '"/><circle cx="10" cy="6" r="14" fill="' + VERDE + '"/></g>';
  }
  // una fascia di dune vista dall'alto: sabbia ondulata e ciuffi verdi
  function dune(y0, y1, k, seme) {
    if (k <= 0) return "";
    var r = '<g opacity="' + clamp(k) + '"><rect y="' + y0 + '" width="' + CW + '" height="' + (y1 - y0) + '" fill="' + SABBIA2 + '"/>';
    for (var i = 0; i < 9; i++) {
      var cx = 50 + i * 110 + h(i + seme) * 30, cy = y0 + (y1 - y0) * (0.3 + 0.4 * h(i + seme + 5));
      r += '<ellipse cx="' + cx + '" cy="' + cy + '" rx="' + (70 + h(i + seme + 9) * 30) + '" ry="' + ((y1 - y0) * 0.32) + '" fill="' + SABBIA + '" stroke="#C9B07A" stroke-width="3"/>';
    }
    var n = Math.floor(26 * clamp(k * 1.2));
    for (var j = 0; j < n; j++) {
      var gx = 20 + h(j + seme + 20) * 940, gy = y0 + 12 + h(j + seme + 40) * (y1 - y0 - 24);
      r += '<g transform="translate(' + gx + ',' + gy + ')" stroke="' + VERDE2 + '" stroke-width="4" stroke-linecap="round" fill="none"><path d="M 0 8 L -8 -10"/><path d="M 0 8 L 0 -14"/><path d="M 0 8 L 8 -10"/></g>';
    }
    return r + '</g>';
  }
  function transenna(x, y, w) {
    var r = '<g transform="translate(' + x + ',' + y + ')"><rect x="0" y="-16" width="' + w + '" height="32" fill="#FBF7EE" stroke="' + C.ink + '" stroke-width="3"/>';
    for (var k = 0; k < w; k += 40) r += '<path d="M ' + k + ' 16 L ' + (k + 20) + ' -16 L ' + Math.min(k + 40, w) + ' -16 L ' + Math.min(k + 20, w) + ' 16 Z" fill="' + C.acc + '"/>';
    return r + '</g>';
  }

  // ---------- 1 · GANCIO: l'asfalto che diventa duna ----------
  QN.scene.gancio = function (t) {
    var o = mare(0, 360, t) + spiaggia(360, 470);
    o += strada(470, 4, t, 1, 0) + citta(710);
    var w = CW * eio(P(t, A.asfalto1 + 0.2, A.dune1 + 0.4 - A.asfalto1));
    if (w > 0) o += '<clipPath id="o8gclip"><rect width="' + w + '" height="' + CH + '"/></clipPath><g clip-path="url(#o8gclip)">' + dune(470, 710, 1, 3) + '</g>' +
      '<line x1="' + w + '" y1="460" x2="' + w + '" y2="720" stroke="' + C.ink + '" stroke-width="6"/>';
    var l1 = popT(t, -1, 0.35), l2 = popT(t, A.lungomare1 + 0.3, 0.35), l3 = popT(t, A.asfalto1 + 0.1, 0.4);
    var th = lerp(lerp(118, 200, eo(P(t, A.lungomare1 + 0.25, 0.3))), 300, eo(P(t, A.asfalto1 + 0.08, 0.3)));
    o += '<g transform="translate(40,40) rotate(-2)">' +
      '<rect width="900" height="' + th + '" rx="26" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5" opacity="' + l1.o + '"/>' +
      G(T(36, 88, "PERCHÉ SUL LUNGOMARE", { size: 62 }), "", l1.o) +
      G(T(36, 172, "DI OSTIA L'ASFALTO", { size: 62 }), "", l2.o) +
      G(T(36, 268, 'lascerà il posto alle dune<tspan fill="' + C.acc + '">?</tspan>', { f: "Ser", size: 56, fill: C.q }), "", l3.o) + "</g>";
    return o;
  };

  // ---------- 2 · LUOGO: oggi, quattro corsie e parcheggi ----------
  QN.scene.luogo = function (t) {
    var o = mare(0, 230, t) + spiaggia(230, 360) + '<rect y="360" width="' + CW + '" height="20" fill="' + MARC + '"/>';
    o += strada(380, 4, t, 1, t >= A.quattro - 0.3 ? t - (A.quattro - 0.3) : 0) + parcheggio(620, 1) + '<rect y="690" width="' + CW + '" height="30" fill="' + MARC + '"/>' + citta(720);
    var pk = P(t, A.parcheggi1 - 0.4, 0.4);
    if (pk > 0) o += '<rect x="6" y="614" width="968" height="82" rx="10" fill="none" stroke="' + C.acc + '" stroke-width="7" stroke-dasharray="22 12" opacity="' + pk + '"/>';
    o += popF(t, A.lungomare2 - 0.3, 490, 300, tag("LUNGOMARE DI OSTIA", C.card, C.ink, 48, 20, -2), 0.35, 0, A.quattro - 0.4);
    o += popG(t, A.corsie - 0.35, 560, 300, tag("4 CORSIE", C.card, C.acc, 50, 22, 2), 0.35);
    o += popG(t, A.parcheggi1 - 0.35, 490, 790, tag("PARCHEGGI", C.card, C.ink, 46, 20, -2), 0.35);
    return o;
  };

  // ---------- 3 · IL PROGETTO ----------
  QN.scene.storia = function (t) {
    var c1 = A.progetto1 - 0.35, c2 = A.ridurra - 0.7;
    var o = "";
    // (a) i primi cantieri
    var fa = 1 - P(t, c1, 0.3);
    if (fa > 0) {
      var a = mare(0, 230, t) + spiaggia(230, 360) + '<rect y="360" width="' + CW + '" height="20" fill="' + MARC + '"/>';
      a += strada(380, 4, t, 0.9, 0) + parcheggio(620, 1) + '<rect y="690" width="' + CW + '" height="30" fill="' + MARC + '"/>' + citta(720);
      // il canale a sinistra e la via a destra
      a += '<rect x="70" y="230" width="80" height="670" fill="' + MARE + '" stroke="' + MARE2 + '" stroke-width="4"/><rect x="60" y="372" width="100" height="330" fill="#C9C4BA" stroke="' + C.ink + '" stroke-width="4"/>';
      a += '<rect x="820" y="690" width="90" height="210" fill="' + ASF + '"/>';
      var tk = eo(P(t, A.cantieri - 0.3, 0.7));
      if (tk > 0) a += '<g opacity="' + tk + '">' + transenna(180, 400, 620 * tk) + transenna(180, 600, 620 * tk) + '<rect x="180" y="416" width="' + (620 * tk) + '" height="168" fill="' + SABBIA2 + '" opacity=".85"/></g>';
      a += QN.timbroSbatte(t, A.giugno - 0.1, "", "GIU", "2026", C.acc);
      a += popF(t, A.parco1 - 0.35, 490, 300, tag("PARCO DEL MARE", C.card, VERDE2, 52, 22, -2), 0.35, 0, A.canale1 - 0.35);
      a += popG(t, A.canale1 - 0.3, 270, 790, tag("CANALE DEI PESCATORI", C.card, MARE2, 36, 16, -2), 0.35);
      a += popG(t, A.quinqueremi - 0.4, 700, 860, tag("VIA DELLE QUINQUEREMI", C.card, C.ink, 36, 16, 2), 0.35);
      o += '<g opacity="' + fa + '">' + a + '</g>';
    }
    // (b) la costa: più di sette chilometri, il Parco delle Dune
    var fb = P(t, c1, 0.3) * (1 - P(t, c2, 0.3));
    if (fb > 0) {
      var b = '<rect width="' + CW + '" height="' + CH + '" fill="' + TERRA + '"/>' + mare(0, 400, t);
      b += '<path d="M 0 400 Q 245 380 490 410 T 980 395 L 980 470 L 0 470 Z" fill="' + SABBIA + '"/>';
      var lx0 = 60, lx1 = 920;
      b += '<line x1="' + lx0 + '" y1="490" x2="' + lx1 + '" y2="490" stroke="' + ASF + '" stroke-width="22" stroke-linecap="round"/>';
      var kb = eo(P(t, A.sette - 0.4, 0.8));
      if (kb > 0) {
        var bx = lerp(490, lx0, kb), bx2 = lerp(490, lx1, kb);
        b += '<g opacity="' + (1 - P(t, A.magellano - 0.4, 0.3)) + '"><line x1="' + bx + '" y1="560" x2="' + bx2 + '" y2="560" stroke="' + C.acc + '" stroke-width="6"/><line x1="' + bx + '" y1="540" x2="' + bx + '" y2="580" stroke="' + C.acc + '" stroke-width="6"/><line x1="' + bx2 + '" y1="540" x2="' + bx2 + '" y2="580" stroke="' + C.acc + '" stroke-width="6"/></g>';
      }
      b += popF(t, A.sette - 0.3, 490, 640, tag("PIÙ DI 7 KM DI COSTA", C.card, C.acc, 46, 20, -2), 0.35, 0, A.magellano - 0.4);
      var mg = 320, cc = 860;
      var dk = eo(P(t, A.nascera - 0.3, 1.0));
      if (dk > 0) {
        b += '<line x1="' + mg + '" y1="490" x2="' + lerp(mg, cc, dk) + '" y2="490" stroke="' + VERDE + '" stroke-width="30" stroke-linecap="round"/>';
        for (var i = 0; i < 9; i++) { var dx = mg + 30 + i * 60; if (dx < lerp(mg, cc, dk)) b += '<ellipse cx="' + dx + '" cy="476" rx="26" ry="14" fill="' + SABBIA2 + '" stroke="#C9B07A" stroke-width="3"/>'; }
      }
      var dm = popT(t, A.magellano - 0.25, 0.35), dc = popT(t, A.colombo - 0.25, 0.35);
      if (dm.o > 0) b += '<circle cx="' + mg + '" cy="490" r="' + 20 * dm.s + '" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="6" opacity="' + dm.o + '"/>';
      if (dc.o > 0) b += '<circle cx="' + cc + '" cy="490" r="' + 20 * dc.s + '" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="6" opacity="' + dc.o + '"/>';
      b += popG(t, A.magellano - 0.3, 300, 600, tag("P.LE MAGELLANO", C.card, C.ink, 38, 16, -2), 0.35);
      b += popG(t, A.colombo - 0.3, 760, 680, tag("P.LE C. COLOMBO", C.card, C.ink, 38, 16, 2), 0.35);
      b += popG(t, A.nascera - 0.3, 560, 790, tag("PARCO DELLE DUNE", C.card, VERDE2, 52, 22, -2), 0.35);
      o += '<g opacity="' + fb + '">' + b + '</g>';
    }
    // (c) meno asfalto, più piante
    var fc = P(t, c2, 0.3);
    if (fc > 0) {
      var c = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.card + '"/>' + QN.retino(CW, CH, 0.05);
      var s = lerp(1, Math.sqrt(0.45), eio(P(t, A.ridurra - 0.1, A.meta + 0.3 - A.ridurra)));
      var side = 330 * s;
      c += '<rect x="80" y="280" width="330" height="330" rx="14" fill="none" stroke="' + C.ink + '" stroke-width="4" stroke-dasharray="14 10" opacity=".4"/>';
      c += '<rect x="80" y="' + (610 - side) + '" width="' + side + '" height="' + side + '" rx="14" fill="' + ASF + '" stroke="' + C.ink + '" stroke-width="5"/>';
      for (var y = 0; y < 3; y++) c += '<line x1="95" y1="' + (610 - side * (y + 1) / 4) + '" x2="' + (65 + side) + '" y2="' + (610 - side * (y + 1) / 4) + '" stroke="#FBF7EE" stroke-width="4" stroke-dasharray="20 14" opacity="' + (side > 60 ? 1 : 0) + '"/>';
      c += popG(t, A.meta - 0.3, 245, 700, tag("−55% ASFALTO", C.card, C.ink, 44, 18, -2), 0.35);
      for (var p = 0; p < 20; p++) {
        var q = popT(t, A.duemila - 0.3 + p * 0.06, 0.3);
        if (q.o <= 0) continue;
        var px = 560 + (p % 5) * 85, py = 300 + Math.floor(p / 5) * 85;
        c += '<g opacity="' + q.o + '" transform="translate(' + px + ',' + py + ') scale(' + q.s + ')">' + (p % 3 ? pino(0, 0, 0.9) : '<g stroke="' + VERDE2 + '" stroke-width="6" stroke-linecap="round" fill="none"><path d="M 0 22 L -16 -16"/><path d="M 0 22 L 0 -26"/><path d="M 0 22 L 16 -16"/></g>') + '</g>';
      }
      c += popG(t, A.piante - 0.35, 735, 700, tag("2.000 PIANTE", C.card, VERDE2, 44, 18, 2), 0.35);
      o += '<g opacity="' + fc + '">' + c + '</g>';
    }
    return o;
  };

  // ---------- 4 · IL DETTAGLIO: le auto su una strada parallela, il ponte nuovo ----------
  QN.scene.dettaglio = function (t) {
    var cut = A.auto - 0.45;
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.card + '"/>' + QN.retino(CW, CH, 0.05);
    var a1 = 1 - P(t, cut, 0.3);
    if (a1 > 0) o += '<g opacity="' + a1 + '">' + popG(t, A.dett + 0.05, 490, 450, tag("IL DETTAGLIO", C.card, C.acc, 64, 28, -4), 0.35) + '</g>';
    var fb = P(t, cut, 0.35);
    if (fb > 0) {
      var m = mare(0, 200, t) + spiaggia(200, 300) + dune(300, 560, 1, 7);
      m += '<rect y="560" width="' + CW + '" height="20" fill="' + MARC + '"/>';
      m += strada(580, 2, t, P(t, A.auto - 0.3, 0.5), 0) + '<rect y="700" width="' + CW + '" height="20" fill="' + MARC + '"/>' + citta(720);
      // il canale, con il ponte nuovo sulla strada parallela
      m += '<rect x="90" y="200" width="80" height="700" fill="' + MARE + '" stroke="' + MARE2 + '" stroke-width="4"/>';
      var pk = popT(t, A.ponte - 0.3, 0.4);
      m += '<rect x="76" y="572" width="108" height="136" fill="' + (pk.o > 0 ? "#C9C4BA" : ASF) + '" stroke="' + C.ink + '" stroke-width="' + (pk.o > 0 ? 6 : 0) + '"/>';
      if (pk.o > 0) m += '<rect x="70" y="566" width="120" height="148" rx="8" fill="none" stroke="' + C.acc + '" stroke-width="7" opacity="' + pk.o + '"/>';
      var pa = P(t, A.parallela - 0.4, 0.4);
      if (pa > 0) m += '<rect x="196" y="574" width="780" height="132" rx="10" fill="none" stroke="' + C.acc + '" stroke-width="7" stroke-dasharray="22 12" opacity="' + pa + '"/>';
      m += popG(t, A.parallela - 0.35, 560, 790, tag("STRADA PARALLELA", C.card, C.ink, 46, 20, -2), 0.35);
      m += popG(t, A.ponte - 0.35, 330, 440, tag("PONTE NUOVO", C.card, C.acc, 46, 20, 2), 0.35);
      o += '<g opacity="' + fb + '">' + m + '</g>';
    }
    return o;
  };

  // ---------- 5 · LE DUE VERSIONI, e il 2028 ----------
  QN.scene.voci = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.card + '"/>' + QN.retino(CW, CH, 0.05);
    var fv = 1 - P(t, A.fine - 0.35, 0.3);
    if (fv > 0) {
      var v = '<g transform="translate(0,250)">' + mare(0, 120, t) + spiaggia(120, 190) + '<rect y="190" width="' + CW + '" height="130" fill="' + SABBIA2 + '"/>' + strada(320, 2, t, 1, 0) + '</g>';
      var rk = P(t, A.restera - 0.4, 0.4);
      if (rk > 0) v += '<rect x="8" y="562" width="964" height="136" rx="12" fill="none" stroke="' + C.acc + '" stroke-width="8" stroke-dasharray="24 12" opacity="' + rk + '"/>';
      for (var i = 0; i < 6; i++) {
        var q = popT(t, A.quattrocento - 0.4 + i * 0.08, 0.3);
        if (q.o <= 0) continue;
        v += '<g opacity="' + q.o + '" transform="translate(' + (165 + i * 130) + ',760) scale(' + q.s + ')"><rect x="-34" y="-34" width="68" height="68" rx="10" fill="#3E6FA8" stroke="' + C.ink + '" stroke-width="4"/>' + T(0, 16, "P", { size: 46, anchor: "middle", fill: C.card }) +
          '<path d="M -30 -30 L 30 30 M 30 -30 L -30 30" stroke="' + C.acc + '" stroke-width="9" stroke-linecap="round"/></g>';
      }
      v += popF(t, A.non2 - 0.1, 490, 140, tag("NON TUTTI SONO D'ACCORDO", C.card, C.ink, 44, 20, -2), 0.35, 0, A.italia - 0.4);
      v += popG(t, A.italia - 0.3, 420, 140, tag("ITALIA NOSTRA", C.card, C.acc, 50, 22, -2), 0.35);
      v += popG(t, A.restera - 0.35, 490, 228, T(0, 0, "una strada resterà", { f: "Ser", size: 48, anchor: "middle", fill: C.qd }), 0.35);
      v += popG(t, A.quattrocento - 0.35, 490, 852, tag("−400 PARCHEGGI", C.card, C.acc, 42, 18, 2), 0.35);
      o += '<g opacity="' + fv + '">' + v + '</g>';
    }
    var ff = P(t, A.fine - 0.35, 0.3);
    if (ff > 0) {
      var f = '<g opacity="' + ff + '">' + mare(320, 520, t) + spiaggia(520, 620) + dune(620, 900, 1, 15) + '</g>';
      f += popG(t, A.fine - 0.25, 490, 770, tag("FINE DEI LAVORI", C.card, C.ink, 52, 22, -3), 0.35);
      f += QN.timbroSbatte(t, A.y2028 - 0.1, "", "", "2028", C.acc);
      o += f;
    }
    return o;
  };

  // ---------- 6 · RISPOSTA ----------
  QN.scene.risposta = function (t) {
    var o = '<rect width="' + CW + '" height="430" fill="#DCE3EA"/>' + mare(80, 230, t) + spiaggia(230, 290) + dune(290, 430, 1, 21);
    var rk = 1 - P(t, A.prima - 0.3, 0.6);
    if (rk > 0) o += '<g opacity="' + rk + '">' + strada(300, 2, t, 1, 0) + '</g>';
    o += '<rect y="430" width="' + CW + '" height="470" fill="' + C.card + '" opacity=".97"/><line x1="0" y1="430" x2="' + CW + '" y2="430" stroke="' + C.ink + '" stroke-width="5"/>';
    o += popG(t, A.risp - 0.05, 490, 545, QN.marchio(0, 0, 100, { anchor: "middle", maxW: 880 }), 0.35);
    o += popG(t, A.prima - 0.4, 490, 652, T(0, 0, "prima della strada", { f: "Ser", size: 56, fill: C.qd, anchor: "middle" }), 0.35);
    o += popG(t, A.loro - 0.6, 490, 755, T(0, 0, "QUI C'ERANO LE DUNE", { size: 56, anchor: "middle", ls: 2 }), 0.35);
    o += popG(t, A.ambiente - 0.4, 490, 852, T(0, 0, "l'ambiente com'era", { f: "Ser", size: 62, fill: C.q, anchor: "middle" }), 0.35);
    return o;
  };
})();
