/* ==========================================================================
   "Perché il biscione?" n.2 · MONTEVERDE — le statue dei Visconti a Villa Sciarra
   Cartolina 980 × 900 px, t = secondi del video.
   ========================================================================== */
(function () {
  "use strict";
  var C = QN.C, A = QN.A, CW = QN.CW, CH = QN.CH;
  var clamp = QN.clamp, lerp = QN.lerp, P = QN.P, eo = QN.eo, eio = QN.eio;
  var T = QN.T, G = QN.G, popT = QN.popT, popG = QN.popG, tag = QN.tag;

  QN.periodo = function (t) {
    if (t >= A.torniamo && t < A.morte) return { testo: "1902", colore: C.qd };
    if (t >= A.morte && t < A.dueanni - 0.2) return { testo: "1928", colore: C.qd };
    if (t >= A.dueanni - 0.2 && t < A.fino) return { testo: "1930", colore: C.qd };
    return { testo: "OGGI", colore: C.tree2 };
  };

  var PRATO = "#A9C08A", PRATO2 = "#8FAA6E", SIEPE = "#4F7A4A", VIALE = "#E3D7B8", PIETRA = "#D9D2C2", PIETRA2 = "#B9B1A0", ACQUA = "#7DB3CF";
  var AZZURRO = "#2F5FA8", SEP = "#B9A684";

  function h(i) { var x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); }

  // il biscione su scudo (araldica stilizzata, senza figure)
  function biscione(x, y, s, o) {
    o = o || {};
    var col = o.col || AZZURRO;
    var r = '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')">';
    if (o.scudo !== false) r += '<path d="M -90 -110 L 90 -110 L 90 10 Q 90 90 0 120 Q -90 90 -90 10 Z" fill="#F4F1E8" stroke="' + C.ink + '" stroke-width="6"/>';
    r += '<path d="M 0 -80 C 50 -80 50 -40 0 -30 C -50 -20 -50 20 0 25 C 50 30 50 70 10 85" fill="none" stroke="' + col + '" stroke-width="22" stroke-linecap="round"/>';
    r += '<circle cx="4" cy="-82" r="16" fill="' + col + '"/><circle cx="10" cy="-86" r="3.5" fill="#F4F1E8"/>';
    r += '<path d="M -14 -104 L -10 -116 L -2 -106 L 6 -118 L 12 -106 L 20 -116 L 22 -102 Z" fill="#E8C14A" stroke="' + C.ink + '" stroke-width="3"/>';
    return r + '</g>';
  }
  // statua su piedistallo (sagoma generica)
  function statua(x, y, s, tipo, col) {
    col = col || PIETRA;
    var r = '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')"><rect x="-34" y="-40" width="68" height="40" fill="' + PIETRA2 + '" stroke="' + C.ink + '" stroke-width="3"/>';
    if (tipo === "putto") r += '<circle cy="-72" r="14" fill="' + col + '" stroke="' + C.ink + '" stroke-width="3"/><ellipse cy="-46" rx="18" ry="16" fill="' + col + '" stroke="' + C.ink + '" stroke-width="3"/><path d="M -16 -56 Q -36 -70 -30 -82 M 16 -56 Q 36 -70 30 -82" stroke="' + C.ink + '" stroke-width="3" fill="none"/>';
    else if (tipo === "satiro") r += '<circle cy="-120" r="14" fill="' + col + '" stroke="' + C.ink + '" stroke-width="3"/><path d="M -8 -132 L -14 -146 M 8 -132 L 14 -146" stroke="' + C.ink + '" stroke-width="4"/><path d="M -16 -104 L 16 -104 L 12 -40 L -12 -40 Z" fill="' + col + '" stroke="' + C.ink + '" stroke-width="3"/><path d="M 16 -98 L 34 -84 L 30 -72" stroke="' + C.ink + '" stroke-width="4" fill="none"/><path d="M 18 -70 Q 40 -70 40 -54 Q 40 -40 26 -40 L 22 -54 Z" fill="' + PIETRA2 + '" stroke="' + C.ink + '" stroke-width="3"/>';
    else r += '<circle cy="-118" r="13" fill="' + col + '" stroke="' + C.ink + '" stroke-width="3"/><path d="M -18 -102 Q 0 -110 18 -102 L 22 -40 L -22 -40 Z" fill="' + col + '" stroke="' + C.ink + '" stroke-width="3"/>';
    return r + '</g>';
  }
  function fontana(x, y, s, t, o) {
    o = o || {};
    var r = '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')">';
    r += '<ellipse cx="0" cy="0" rx="190" ry="46" fill="' + PIETRA2 + '" stroke="' + C.ink + '" stroke-width="5"/><ellipse cx="0" cy="-6" rx="170" ry="36" fill="' + (o.secca ? "#C9C2B2" : ACQUA) + '"/>';
    r += '<rect x="-20" y="-120" width="40" height="114" fill="' + PIETRA + '" stroke="' + C.ink + '" stroke-width="4"/><ellipse cx="0" cy="-120" rx="70" ry="16" fill="' + PIETRA + '" stroke="' + C.ink + '" stroke-width="4"/>';
    if (!o.secca) for (var k = 0; k < 6; k++) { var ph = (t * 1.6 + k / 6) % 1; r += '<circle cx="' + lerp(0, (k - 2.5) * 30, ph) + '" cy="' + lerp(-150, -10, ph * ph) + '" r="5" fill="#FBF7EE" opacity="' + (1 - ph) + '"/>'; }
    if (o.biscione) r += biscione(0, -190, 0.42, {});
    return r + '</g>';
  }
  function parco(t, ep) {
    var s = '<rect width="' + CW + '" height="' + CH + '" fill="' + (ep ? "#E6DCC4" : "#DCE8EA") + '"/>';
    s += '<rect y="330" width="' + CW + '" height="570" fill="' + (ep ? SEP : PRATO) + '"/>';
    for (var i = 0; i < 10; i++) s += QN.albero(40 + i * 104, 330 + h(i) * 30, 60, 1.1);
    s += '<path d="M 380 900 L 450 420 L 530 420 L 600 900 Z" fill="' + (ep ? "#D9C9A6" : VIALE) + '"/>';
    s += '<rect x="0" y="560" width="300" height="40" rx="18" fill="' + SIEPE + '" opacity="' + (ep ? 0.5 : 1) + '"/><rect x="680" y="560" width="300" height="40" rx="18" fill="' + SIEPE + '" opacity="' + (ep ? 0.5 : 1) + '"/>';
    return s;
  }
  function figura(x, y, s, donna, col) {
    var r = '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')">';
    if (donna) r += '<path d="M -40 0 Q -36 -90 0 -110 Q 36 -90 40 0 Z" fill="' + col + '" stroke="' + C.ink + '" stroke-width="4"/><circle cy="-132" r="22" fill="#E8D2B8" stroke="' + C.ink + '" stroke-width="4"/><ellipse cy="-150" rx="42" ry="10" fill="' + C.ink + '"/><path d="M -20 -152 Q 0 -178 20 -152 Z" fill="' + C.ink + '"/>';
    else r += '<rect x="-30" y="-110" width="60" height="110" rx="10" fill="' + col + '" stroke="' + C.ink + '" stroke-width="4"/><circle cy="-132" r="22" fill="#E8D2B8" stroke="' + C.ink + '" stroke-width="4"/><rect x="-22" y="-196" width="44" height="46" fill="' + C.ink + '"/><rect x="-34" y="-154" width="68" height="8" fill="' + C.ink + '"/>';
    return r + '</g>';
  }

  // ---------- 1 · GANCIO ----------
  QN.scene.gancio = function (t) {
    var o = parco(t, false);
    o += fontana(490, 760, 1.15, t, {});
    o += statua(150, 700, 1.2, "satiro") + statua(830, 700, 1.2, "putto");
    var b = popT(t, A.biscione - 0.2, 0.45);
    if (b.o > 0) o += '<g opacity="' + b.o + '" transform="translate(490,500) scale(' + b.s + ')">' + biscione(0, 0, 0.9, {}) + '</g>';
    var l1 = popT(t, -1, 0.35), l2 = popT(t, A.villa - 0.12, 0.35), l3 = popT(t, A.biscione - 0.25, 0.4);
    var th = lerp(lerp(118, 200, eo(P(t, A.villa - 0.16, 0.3))), 300, eo(P(t, A.biscione - 0.28, 0.3)));
    o += '<g transform="translate(40,40) rotate(-2)">' +
      '<rect width="900" height="' + th + '" rx="26" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5" opacity="' + l1.o + '"/>' +
      G(T(36, 88, "PERCHÉ A MONTEVERDE,", { size: 64 }), "", l1.o) +
      G(T(36, 172, "DENTRO VILLA SCIARRA,", { size: 64 }), "", l2.o) +
      G(T(36, 268, 'c\'è il biscione di Milano<tspan fill="' + C.acc + '">?</tspan>', { f: "Ser", size: 82, fill: C.q }), "", l3.o) + "</g>";
    return o;
  };

  // ---------- 2 · LUOGO: la villa, le fontane, le statue ----------
  QN.scene.luogo = function (t) {
    var o = parco(t, false);
    var f = popT(t, A.fontane - 0.25, 0.4);
    if (f.o > 0) o += '<g opacity="' + f.o + '">' + fontana(490, 760, 1.0 * f.s, t, {}) + '</g>';
    var s1 = popT(t, A.satiri - 0.2, 0.35), s2 = popT(t, A.putti - 0.2, 0.35);
    if (s1.o > 0) o += '<g opacity="' + s1.o + '">' + statua(170, 720, 1.3 * s1.s, "satiro") + '</g>';
    if (s2.o > 0) o += '<g opacity="' + s2.o + '">' + statua(810, 720, 1.3 * s2.s, "putto") + '</g>';
    // i dodici mesi
    for (var i = 0; i < 12; i++) {
      var q = popT(t, A.mesi - 0.5 + i * 0.06, 0.25);
      if (q.o > 0) o += '<g opacity="' + q.o + '">' + statua(70 + i * 76, 540, 0.42 * q.s, "mese") + '</g>';
    }
    o += popG(t, A.siamo + 0.05, 490, 120, tag("VILLA SCIARRA", C.card, C.q, 60, 26, -2), 0.35);
    o += popG(t, A.gianicolo - 0.2, 490, 230, T(0, 0, "sotto il Gianicolo", { f: "Ser", size: 52, fill: C.qd, anchor: "middle" }), 0.35);
    o += popG(t, A.satiri - 0.1, 170, 820, tag("SATIRI", C.card, C.ink, 40, 16, -3), 0.35);
    o += popG(t, A.putti - 0.1, 810, 820, tag("PUTTI", C.card, C.ink, 40, 16, 3), 0.35);
    o += popG(t, A.mesi - 0.15, 490, 430, tag("I DODICI MESI", C.ink, C.card, 40, 16, 2), 0.35);
    return o;
  };

  // ---------- 3 · 1902: la coppia di americani ----------
  QN.scene.storia = function (t) {
    var o = QN.sfondoEpoca(t);
    var k = popT(t, A.anno - 0.25, 0.4), kf = 1 - P(t, A.compra + 0.3, 0.4);
    if (k.o > 0 && kf > 0) o += '<g opacity="' + k.o * kf + '" transform="translate(490,420) rotate(-4) scale(' + k.s + ')"><rect x="-250" y="-130" width="500" height="240" rx="26" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="6"/>' + T(0, 60, "1902", { size: 200, anchor: "middle", fill: C.qd, ls: 8 }) + '</g>';
    var c = P(t, A.compra + 0.1, 0.5);
    if (c > 0) {
      o += '<g opacity="' + clamp(c * 2) + '">';
      o += figura(lerp(200, 330, eo(c)), 640, 1.6, false, "#4A4E5A") + figura(lerp(780, 650, eo(c)), 640, 1.6, true, "#8E5A6A");
      o += '</g>';
      o += popG(t, A.americani - 0.2, 490, 170, tag("UNA COPPIA DI AMERICANI", C.card, "#6E5940", 46, 20, -2), 0.35);
      o += popG(t, A.george - 0.15, 290, 760, tag("GEORGE WURTS", C.card, "#4A4E5A", 38, 16, -3), 0.35);
      o += popG(t, A.george + 0.7, 290, 830, T(0, 0, "diplomatico", { f: "Ser", size: 44, fill: "#6E5940", anchor: "middle" }), 0.35);
      o += popG(t, A.henriette - 0.15, 690, 760, tag("HENRIETTE TOWER", C.card, "#8E5A6A", 38, 16, 3), 0.35);
      o += popG(t, A.filadelfia - 0.25, 690, 830, T(0, 0, "da Filadelfia", { f: "Ser", size: 44, fill: "#6E5940", anchor: "middle" }), 0.35);
    }
    var st = P(t, A.riempiono - 0.2, 1.0);
    if (st > 0) for (var i = 0; i < 6; i++) { var q = clamp(st * 6 - i); if (q > 0) o += '<g opacity="' + q + '">' + statua(80 + i * 164 + (i > 2 ? 40 : 0), 300 + (i % 2) * 40, 0.75, ["satiro", "putto", "mese"][i % 3], "#E3D8C0") + '</g>'; }
    return o;
  };

  // ---------- 4 · IL DETTAGLIO: dalla Lombardia, col biscione ----------
  QN.scene.dettaglio = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.card + '"/>' + QN.retino(CW, CH, 0.05);
    var cut = A.fontane2 - 0.4;
    var fa = 1 - P(t, cut, 0.35);
    if (fa > 0) {
      var a = "";
      var a1 = 1 - P(t, A.romane - 1.2, 0.3);
      if (a1 > 0) a += '<g opacity="' + a1 + '">' + popG(t, A.dett + 0.05, 490, 450, tag("IL DETTAGLIO", C.card, C.acc, 64, 28, -4), 0.35) + '</g>';
      var lo = popT(t, A.visconti - 0.4, 0.4), ro = popT(t, A.visconti - 0.2, 0.4);
      if (lo.o > 0) a += '<g opacity="' + lo.o + '" transform="translate(300,200) scale(' + lo.s + ')"><rect x="-200" y="-90" width="400" height="180" rx="20" fill="#F4F1E8" stroke="' + C.ink + '" stroke-width="5"/>' + T(0, -18, "VILLA VISCONTI", { size: 46, anchor: "middle", fill: C.ink, ls: 2 }) + T(0, 46, "Lombardia", { f: "Ser", size: 50, anchor: "middle", fill: AZZURRO }) + '</g>';
      if (ro.o > 0) a += '<g opacity="' + ro.o + '" transform="translate(680,720) scale(' + ro.s + ')"><rect x="-200" y="-90" width="400" height="180" rx="20" fill="#F4F1E8" stroke="' + C.ink + '" stroke-width="5"/>' + T(0, -18, "VILLA SCIARRA", { size: 46, anchor: "middle", fill: C.q, ls: 2 }) + T(0, 46, "Roma", { f: "Ser", size: 50, anchor: "middle", fill: C.qd }) + '</g>';
      var tr = eio(P(t, A.visconti + 0.2, 1.6));
      if (tr > 0) {
        a += '<path d="M 360 300 C 400 480 560 520 620 620" fill="none" stroke="' + C.ink + '" stroke-width="5" stroke-dasharray="14 12" opacity="' + clamp(tr * 3) + '"/>';
        a += statua(lerp(360, 610, tr), lerp(390, 600, tr), 0.9, "satiro");
      }
      a += popG(t, A.romane - 0.2, 760, 330, T(0, 0, "non sono romane", { f: "Ser", size: 52, fill: C.acc, anchor: "middle" }), 0.35);
      var bs = popT(t, A.biscione2 - 0.3, 0.45);
      if (bs.o > 0) a += '<g opacity="' + bs.o + '" transform="translate(190,620) rotate(-6) scale(' + bs.s + ')">' + biscione(0, 0, 1.15, {}) + '</g>';
      a += popG(t, A.stemma - 0.15, 230, 820, tag("LO STEMMA DEI VISCONTI", C.card, AZZURRO, 32, 14, -3), 0.35);
      o += '<g opacity="' + fa + '">' + a + '</g>';
    }
    var fb = P(t, cut, 0.35);
    if (fb > 0) {
      var b = parco(t, false);
      var f1 = popT(t, A.satiri2 - 0.35, 0.4), f2 = popT(t, A.putti2 - 0.35, 0.4);
      if (f1.o > 0) b += '<g opacity="' + f1.o + '">' + fontana(260, 760, 0.85 * f1.s, t, { biscione: true }) + '</g>';
      if (f2.o > 0) b += '<g opacity="' + f2.o + '">' + fontana(720, 760, 0.85 * f2.s, t, { biscione: true }) + '</g>';
      b += popG(t, A.fontane2 - 0.1, 490, 140, tag("IN DUE FONTANE", C.card, AZZURRO, 52, 22, -2), 0.35);
      b += popG(t, A.satiri2 - 0.1, 260, 860, tag("DEI SATIRI", C.card, C.ink, 36, 14, -3), 0.35);
      b += popG(t, A.putti2 - 0.1, 720, 860, tag("DEI PUTTI", C.card, C.ink, 36, 14, 3), 0.35);
      o += '<g opacity="' + fb + '">' + b + '</g>';
    }
    return o;
  };

  // ---------- 5 · IL DONO: 1928-1930, la condizione ----------
  QN.scene.dono = function (t) {
    var o = QN.sfondoEpoca(t);
    var m = popT(t, A.morte - 0.25, 0.4), mf = 1 - P(t, A.regala - 0.4, 0.35);
    if (m.o > 0 && mf > 0) o += '<g opacity="' + m.o * mf + '" transform="translate(490,420) scale(' + m.s + ')"><rect x="-220" y="-110" width="440" height="200" rx="24" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="6"/>' + T(0, 40, (t >= A.dueanni - 0.2 ? "1930" : "1928"), { size: 150, anchor: "middle", fill: "#6E5940", ls: 6 }) + '</g>';
    var g = popT(t, A.regala - 0.3, 0.45), gf = 1 - P(t, A.parco - 0.5, 0.4);
    if (g.o > 0 && gf > 0) {
      var D = '<rect x="-200" y="-150" width="400" height="300" rx="10" fill="#FFFDF7" stroke="' + C.ink + '" stroke-width="5"/>' + T(0, -86, "LA VILLA", { size: 50, anchor: "middle", fill: C.ink, ls: 3 }) + T(0, -36, "allo Stato", { f: "Ser", size: 48, anchor: "middle", fill: C.qd });
      for (var i = 0; i < 3; i++) D += '<rect x="-150" y="' + (10 + i * 34) + '" width="300" height="12" rx="6" fill="' + C.ink + '" opacity=".14"/>';
      o += '<g opacity="' + g.o * gf + '" transform="translate(490,440) rotate(-3) scale(' + g.s + ')">' + D + '</g>';
      o += '<g opacity="' + gf + '">' + popG(t, A.condizione - 0.2, 490, 740, tag("A UNA CONDIZIONE", C.card, C.acc, 52, 22, 3), 0.35) + '</g>';
    }
    var p = P(t, A.parco - 0.5, 0.4);
    if (p > 0) {
      var B = parco(t, true) + fontana(490, 760, 0.9, t, {});
      for (var k = 0; k < 5; k++) { var f = ((t * 0.12 + k / 5) % 1); B += '<g transform="translate(' + (120 + k * 180) + ',' + (650 + (k % 2) * 60) + ')"><circle cy="-62" r="12" fill="' + C.ink + '"/><path d="M -14 0 L -10 -48 L 10 -48 L 14 0" fill="' + ["#6E5940", "#8E5A6A", "#4A4E5A"][k % 3] + '"/></g>'; }
      o += '<g opacity="' + p + '">' + B + '</g>';
      o += popG(t, A.parco - 0.2, 490, 200, tag("PARCO PUBBLICO", C.card, C.q, 66, 28, -2), 0.35);
    }
    return o;
  };

  // ---------- 6 · OGGI: al Comune, i restauri ----------
  QN.scene.oggi = function (t) {
    var o = parco(t, false);
    o += fontana(300, 760, 0.95, t, { biscione: true });
    // statua in restauro, con il ponteggio
    var r = popT(t, A.restauri - 0.4, 0.4);
    o += statua(720, 760, 1.6, "satiro");
    if (r.o > 0) {
      var S = "";
      for (var i = 0; i < 3; i++) S += '<line x1="' + (620 + i * 100) + '' + '" y1="460" x2="' + (620 + i * 100) + '" y2="770" stroke="#8A8F94" stroke-width="8"/>';
      for (i = 0; i < 4; i++) S += '<line x1="600" y1="' + (480 + i * 90) + '" x2="840" y2="' + (480 + i * 90) + '" stroke="#8A8F94" stroke-width="8"/>';
      S += '<rect x="600" y="470" width="240" height="18" fill="#E8C14A" stroke="' + C.ink + '" stroke-width="3"/>';
      o += '<g opacity="' + r.o + '">' + S + '</g>';
    }
    o += popG(t, A.comune - 0.15, 260, 150, tag("PASSA AL COMUNE", C.card, C.q, 46, 20, -3), 0.35);
    o += popG(t, A.pnrr - 0.15, 700, 150, tag("FONDI PNRR", C.card, AZZURRO, 46, 20, 3), 0.35);
    o += popG(t, A.restauri - 0.15, 490, 255, T(0, 0, "restauri di statue e fontane", { f: "Ser", size: 46, fill: C.qd, anchor: "middle" }), 0.35);
    return o;
  };

  // ---------- 7 · RISPOSTA ----------
  QN.scene.risposta = function (t) {
    var o = '<rect width="490" height="430" fill="#E6DCC4"/><rect x="490" width="490" height="430" fill="#DCE8EA"/>';
    o += '<rect y="330" width="490" height="100" fill="' + SEP + '"/><rect x="490" y="330" width="490" height="100" fill="' + PRATO + '"/>';
    // a sinistra la villa lombarda
    o += '<rect x="90" y="170" width="300" height="170" fill="#E9DFC8" stroke="' + C.ink + '" stroke-width="4"/><path d="M 70 170 L 240 100 L 410 170 Z" fill="#C9B48A" stroke="' + C.ink + '" stroke-width="4"/>';
    for (var i = 0; i < 4; i++) o += '<rect x="' + (115 + i * 70) + '" y="210" width="34" height="60" fill="' + C.ink + '" opacity=".3"/>';
    o += T(240, 395, "LOMBARDIA", { size: 34, anchor: "middle", fill: "#6E5940", ls: 3 });
    // a destra la fontana col biscione
    o += fontana(735, 380, 0.75, t, { biscione: true });
    var ar = eio(P(t, A.lombardia2 - 0.3, 1.0));
    if (ar > 0) o += '<path d="M 380 140 Q 490 ' + lerp(140, 60, ar) + ' ' + lerp(380, 600, ar) + ' 140" fill="none" stroke="' + C.acc + '" stroke-width="6" stroke-dasharray="14 10"/>';
    o += '<line x1="490" y1="0" x2="490" y2="430" stroke="' + C.ink + '" stroke-width="5"/>';
    o += '<rect y="430" width="' + CW + '" height="470" fill="' + C.card + '" opacity=".97"/><line x1="0" y1="430" x2="' + CW + '" y2="430" stroke="' + C.ink + '" stroke-width="5"/>';
    o += popG(t, A.risp - 0.05, 490, 545, QN.marchio(0, 0, 100, { anchor: "middle", maxW: 880 }), 0.35);
    o += popG(t, A.lombardia2 - 0.35, 490, 650, T(0, 0, "un pezzo di Lombardia", { f: "Ser", size: 66, fill: AZZURRO, anchor: "middle" }), 0.35);
    o += popG(t, A.americana - 0.4, 490, 752, T(0, 0, "PORTATO DA DUE AMERICANI", { size: 60, anchor: "middle", ls: 1 }), 0.35);
    o += popG(t, A.tutti - 0.3, 490, 850, T(0, 0, "e lasciato a tutti", { f: "Ser", size: 64, fill: C.q, anchor: "middle" }), 0.35);
    return o;
  };
})();
