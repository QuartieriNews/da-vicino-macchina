/* ==========================================================================
   "Perché marmi antichi?" n.7 · MONTESACRO — la fontana di piazza Sempione
   Cartolina 980 × 900 px, t = secondi del video.
   ========================================================================== */
(function () {
  "use strict";
  var C = QN.C, A = QN.A, CW = QN.CW, CH = QN.CH;
  var clamp = QN.clamp, lerp = QN.lerp, P = QN.P, eo = QN.eo;
  var T = QN.T, G = QN.G, popT = QN.popT, popG = QN.popG, tag = QN.tag;
  function popF(t, a, cx, cy, inner, d, rot, fine) { var f = 1 - P(t, fine, 0.3); if (f <= 0) return ""; return '<g opacity="' + f + '">' + popG(t, a, cx, cy, inner, d, rot) + "</g>"; }

  QN.periodo = function (t) {
    if (t >= A.y1925 - 0.3 && t < A.fino) return { testo: "1925", colore: C.qd };
    return { testo: "OGGI", colore: C.tree2 };
  };

  var SKY = "#D6E6EE", PRATO = "#A9C27E", PRATO2 = "#93B06B", VIALE = "#E2D6BE", MARMO = "#F2EEE6", MARMO2 = "#D9D2C6", ACQUA = "#8EC3D9", ACQUA2 = "#6FA9C4";
  var MATTONE = "#B9714E", MATTONE2 = "#9A5A3E", SCAFFALE = "#8A5A3B";

  // la fontana: vasca rotonda, tazza poligonale su piede; pezzi = 0→1 (tazza ricomposta), gr = gradino, col = colonnine
  function fontana(t, cx, cy, s, o) {
    o = o || {};
    var g = '<g transform="translate(' + cx + ',' + cy + ') scale(' + s + ')">';
    if (o.gr > 0) g += '<g opacity="' + clamp(o.gr * 2) + '"><ellipse cx="0" cy="30" rx="' + lerp(300, 360, eo(o.gr)) + '" ry="' + lerp(70, 92, eo(o.gr)) + '" fill="' + MARMO2 + '" stroke="' + C.ink + '" stroke-width="4"/></g>';
    g += '<ellipse cx="0" cy="10" rx="300" ry="72" fill="' + MARMO + '" stroke="' + C.ink + '" stroke-width="5"/>';
    g += '<ellipse cx="0" cy="0" rx="270" ry="58" fill="' + ACQUA + '" stroke="' + C.ink + '" stroke-width="4"/>';
    for (var r = 0; r < 3; r++) { var k = (t * 0.6 + r / 3) % 1; g += '<ellipse cx="0" cy="0" rx="' + (60 + k * 190) + '" ry="' + (13 + k * 40) + '" fill="none" stroke="#FBF7EE" stroke-width="3" opacity="' + (0.6 * (1 - k)) + '"/>'; }
    // piede
    g += '<path d="M -34 0 L -24 -110 L 24 -110 L 34 0 Z" fill="' + MARMO + '" stroke="' + C.ink + '" stroke-width="4"/>';
    // tazza poligonale in 6 pezzi
    var pz = o.pezzi === undefined ? 1 : o.pezzi;
    var xs = [-170, -110, -40, 40, 110, 170];
    for (var i = 0; i < 5; i++) {
      var k2 = eo(clamp(pz * 1.6 - i * 0.15));
      var dx = lerp((i - 2) * 105, 0, k2), dy = lerp(-220 - (i % 2) * 80, 0, k2), rot = lerp((i - 2) * 25, 0, k2);
      var x0 = xs[i], x1 = xs[i + 1];
      g += '<g transform="translate(' + dx + ',' + dy + ') rotate(' + rot + ',' + (x0 + x1) / 2 + ',-140)">';
      g += '<path d="M ' + x0 + ' -150 L ' + x1 + ' -150 L ' + x1 * 0.62 + ' -112 L ' + x0 * 0.62 + ' -112 Z" fill="' + (i % 2 ? MARMO : "#EAE4D8") + '" stroke="' + C.ink + '" stroke-width="4"/>';
      if (o.vene) g += '<path d="M ' + (x0 + 8) + ' -142 q 14 10 30 4" fill="none" stroke="#B8B0A2" stroke-width="2"/>';
      g += '</g>';
    }
    g += '<ellipse cx="0" cy="-150" rx="170" ry="22" fill="' + ACQUA + '" stroke="' + C.ink + '" stroke-width="4" opacity="' + clamp(pz * 2 - 1) + '"/>';
    // getto
    if (pz >= 1) {
      g += '<path d="M -4 -150 Q 0 -230 4 -150" stroke="' + ACQUA2 + '" stroke-width="10" fill="none"/>';
      for (var d = 0; d < 6; d++) { var kk = (t * 1.3 + d / 6) % 1; g += '<circle cx="' + ((d % 2 ? 1 : -1) * kk * 60) + '" cy="' + (-230 + kk * 90 + kk * kk * 40) + '" r="5" fill="' + ACQUA2 + '" opacity="' + (1 - kk) + '"/>'; }
    }
    // colonnine
    if (o.col > 0) for (var c = 0; c < 9; c++) {
      var a = Math.PI * (c / 8), kc = clamp(o.col * 3 - c * 0.25);
      if (kc <= 0) continue;
      var px = Math.cos(a) * 340, py = 40 + Math.sin(a) * 86;
      g += '<g opacity="' + clamp(kc * 2) + '"><rect x="' + (px - 10) + '" y="' + (py - 54 * QN.bk(kc)) + '" width="20" height="' + 54 * QN.bk(kc) + '" fill="' + MARMO + '" stroke="' + C.ink + '" stroke-width="3"/></g>';
    }
    return g + '</g>';
  }
  function giardinoFondo(t, y) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + SKY + '"/><rect y="' + y + '" width="' + CW + '" height="' + (CH - y) + '" fill="' + PRATO + '"/>';
    o += '<path d="M 0 ' + (y + 40) + ' Q 490 ' + (y + 10) + ' 980 ' + (y + 40) + ' L 980 900 L 0 900 Z" fill="' + PRATO2 + '" opacity=".5"/>';
    o += '<rect x="-10" y="' + (y - 18) + '" width="1000" height="22" rx="10" fill="#5E8F47" stroke="' + C.ink + '" stroke-width="3"/>';
    o += QN.albero(80, y - 90, 70, 1) + '<rect x="72" y="' + (y - 30) + '" width="16" height="40" fill="' + SCAFFALE + '"/>';
    o += QN.albero(900, y - 100, 76, 1) + '<rect x="892" y="' + (y - 34) + '" width="16" height="44" fill="' + SCAFFALE + '"/>';
    return o;
  }
  function villino(x, y, s, col) {
    return '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')"><rect x="-60" y="-80" width="120" height="80" fill="' + col + '" stroke="' + C.ink + '" stroke-width="4"/><path d="M -72 -80 L 0 -130 L 72 -80 Z" fill="#B5543C" stroke="' + C.ink + '" stroke-width="4"/>' +
      '<rect x="-40" y="-60" width="22" height="26" fill="#DCEBF2" stroke="' + C.ink + '" stroke-width="3"/><rect x="18" y="-60" width="22" height="26" fill="#DCEBF2" stroke="' + C.ink + '" stroke-width="3"/><rect x="-12" y="-36" width="24" height="36" fill="' + SCAFFALE + '" stroke="' + C.ink + '" stroke-width="3"/></g>';
  }
  function partenone(x, y, s) {
    var o = '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')">';
    o += '<rect x="-150" y="-12" width="300" height="12" fill="' + MARMO2 + '" stroke="' + C.ink + '" stroke-width="3"/><rect x="-140" y="-24" width="280" height="12" fill="' + MARMO + '" stroke="' + C.ink + '" stroke-width="3"/>';
    for (var c = 0; c < 8; c++) o += '<rect x="' + (-128 + c * 34) + '" y="-124" width="18" height="100" fill="' + MARMO + '" stroke="' + C.ink + '" stroke-width="3"/>';
    o += '<rect x="-144" y="-142" width="288" height="18" fill="' + MARMO + '" stroke="' + C.ink + '" stroke-width="3"/><path d="M -150 -142 L 0 -190 L 150 -142 Z" fill="' + MARMO + '" stroke="' + C.ink + '" stroke-width="3"/>';
    return o + '</g>';
  }
  function scaffale(t, x, y, k) {
    var o = '<g transform="translate(' + x + ',' + y + ')" opacity="' + clamp(k * 2) + '">';
    o += '<rect x="-300" y="-200" width="600" height="230" fill="#E8DCC6" stroke="' + C.ink + '" stroke-width="4"/>';
    for (var r = 0; r < 2; r++) o += '<rect x="-300" y="' + (-110 + r * 110) + '" width="600" height="14" fill="' + SCAFFALE + '" stroke="' + C.ink + '" stroke-width="3"/>';
    // rocchi di colonna e capitelli
    var pezzi = [[-240, -110, 0], [-150, -110, 1], [-60, -110, 0], [40, -110, 2], [150, -110, 1], [240, -110, 0], [-200, 0, 2], [-90, 0, 0], [20, 0, 1], [130, 0, 2], [240, 0, 1]];
    for (var i = 0; i < pezzi.length; i++) {
      var p = pezzi[i], kk = clamp(k * 3 - i * 0.1);
      if (kk <= 0) continue;
      var sh = p[2] === 0 ? '<rect x="-30" y="-56" width="60" height="56" rx="6" fill="' + MARMO + '" stroke="' + C.ink + '" stroke-width="3"/><line x1="-14" y1="-56" x2="-14" y2="0" stroke="' + MARMO2 + '" stroke-width="3"/><line x1="10" y1="-56" x2="10" y2="0" stroke="' + MARMO2 + '" stroke-width="3"/>'
        : p[2] === 1 ? '<path d="M -40 0 L -30 -30 L 30 -30 L 40 0 Z" fill="' + MARMO + '" stroke="' + C.ink + '" stroke-width="3"/><path d="M -44 -30 Q -50 -50 -30 -52 L 30 -52 Q 50 -50 44 -30 Z" fill="#EAE4D8" stroke="' + C.ink + '" stroke-width="3"/>'
        : '<path d="M -36 0 L -40 -40 L 10 -48 L 38 -20 L 30 0 Z" fill="#EAE4D8" stroke="' + C.ink + '" stroke-width="3"/>';
      o += '<g transform="translate(' + p[0] + ',' + p[1] + ') scale(' + QN.bk(kk) + ')">' + sh + '</g>';
    }
    return o + '</g>';
  }
  function rudere(x, y, s) {
    return '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')"><path d="M -120 0 L -120 -150 L -90 -170 L -50 -150 L -10 -185 L 40 -160 L 80 -175 L 120 -140 L 120 0 Z" fill="' + MATTONE + '" stroke="' + C.ink + '" stroke-width="5"/>' +
      '<path d="M -120 -60 L 120 -60 M -120 -110 L 120 -110" stroke="' + MATTONE2 + '" stroke-width="4"/><path d="M -100 -160 Q -60 -190 -20 -175 Q 20 -200 70 -170" fill="none" stroke="#5E8F47" stroke-width="10" stroke-linecap="round"/></g>';
  }

  // ---------- 1 · GANCIO ----------
  QN.scene.gancio = function (t) {
    var o = giardinoFondo(t, 640);
    o += fontana(t, 490, 800, 0.8, { pezzi: 1 });
    var l1 = popT(t, -1, 0.35), l2 = popT(t, A.fontana1 - 0.3, 0.35), l3 = popT(t, A.pezzi1 - 0.4, 0.4);
    var th = lerp(lerp(118, 200, eo(P(t, A.fontana1 - 0.35, 0.3))), 300, eo(P(t, A.pezzi1 - 0.45, 0.3)));
    o += '<g transform="translate(40,70) rotate(-2)">' +
      '<rect width="900" height="' + th + '" rx="26" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5" opacity="' + l1.o + '"/>' +
      G(T(36, 88, "PERCHÉ IN PIAZZA SEMPIONE", { size: 62 }), "", l1.o) +
      G(T(36, 172, "C'È UNA FONTANA FATTA", { size: 62 }), "", l2.o) +
      G(T(36, 268, 'con pezzi di edifici romani<tspan fill="' + C.acc + '">?</tspan>', { f: "Ser", size: 60, fill: C.q }), "", l3.o) + "</g>";
    return o;
  };

  // ---------- 2 · LUOGO: il giardino di piazza Sempione ----------
  QN.scene.luogo = function (t) {
    var o = giardinoFondo(t, 470);
    var f = popT(t, A.siamo - 0.1, 0.45);
    var hv = P(t, A.vasca - 0.2, 0.3) * (1 - P(t, A.tazza1 - 0.3, 0.3)), ht = P(t, A.tazza1 - 0.2, 0.3) * (1 - P(t, A.come - 0.5, 0.3));
    if (f.o > 0) {
      o += '<g opacity="' + f.o + '">';
      if (hv > 0) o += '<ellipse cx="490" cy="760" rx="' + (330 + 10 * Math.sin(t * 6)) + '" ry="96" fill="none" stroke="' + C.acc + '" stroke-width="8" stroke-dasharray="20 12" opacity="' + hv + '"/>';
      o += fontana(t, 490, 750, 1.0 * (0.85 + 0.15 * f.s), { pezzi: 1 });
      if (ht > 0) o += '<ellipse cx="490" cy="610" rx="' + (200 + 8 * Math.sin(t * 6)) + '" ry="48" fill="none" stroke="' + C.acc + '" stroke-width="8" stroke-dasharray="20 12" opacity="' + ht + '"/>';
      o += '</g>';
    }
    o += popF(t, A.siamo, 490, 160, tag("MONTESACRO", C.card, C.q, 52, 30, -3), 0.35, 0, A.sempione2 - 0.6);
    o += popF(t, A.sempione2 - 0.4, 490, 160, tag("PIAZZA SEMPIONE", C.card, C.q, 56, 34, -2), 0.35, 0, A.come - 0.6);
    o += popG(t, A.come - 0.3, 490, 200, T(0, 0, "una fontana come tante", { f: "Ser", size: 60, anchor: "middle", fill: C.qd }), 0.35);
    return o;
  };

  // ---------- 3 · 21 APRILE 1925 ----------
  QN.scene.storia = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.past + '"/>' + QN.retino(CW, CH, 0.05);
    o += '<rect y="620" width="' + CW + '" height="280" fill="#CFC39E"/>';
    var ax = [110, 340, 640, 870];
    for (var a = 0; a < 4; a++) { var al = popT(t, A.torniamo + 0.2 + a * 0.15, 0.4); if (al.o > 0) o += '<g opacity="' + al.o + '"><rect x="' + (ax[a] - 8) + '" y="470" width="16" height="150" fill="' + SCAFFALE + '"/>' + QN.albero(ax[a], 440, 70 * (0.8 + 0.2 * al.s), 1) + '</g>'; }
    // la città giardino: villini
    var cols = ["#E9D9BE", "#F0E2C8", "#E6CFAE", "#EADBC0"];
    for (var i = 0; i < 4; i++) {
      var v = popT(t, A.citta - 0.3 + i * 0.12, 0.4);
      if (v.o > 0) o += '<g opacity="' + v.o + '">' + villino(130 + i * 240, 640, 0.95 * (0.8 + 0.2 * v.s), cols[i]) + '</g>';
    }
    // il parco e la fontana nuova
    var fo = popT(t, A.inaugura - 0.3, 0.45);
    if (fo.o > 0) {
      o += '<g opacity="' + fo.o + '">' + fontana(t, 490, 820, 0.62 * (0.8 + 0.2 * fo.s), { pezzi: 1 }) + '</g>';
      // nastro tagliato e bandierine
      for (var b = 0; b < 10; b++) o += '<path d="M ' + (120 + b * 76) + ' 560 l 30 0 l -15 24 Z" fill="' + (b % 2 ? C.acc : "#FBF7EE") + '" stroke="' + C.ink + '" stroke-width="2" opacity="' + fo.o + '"/>';
      o += '<path d="M 100 560 Q 490 580 880 560" fill="none" stroke="' + C.ink + '" stroke-width="3" opacity="' + fo.o + '"/>';
    }
    o += popF(t, A.natale - 0.2, 430, 220, tag("NATALE DI ROMA", C.card, C.acc, 54, 32, -3), 0.35, 0, A.citta - 0.5);
    o += popF(t, A.citta - 0.3, 430, 220, T(0, 0, "la città giardino cresce", { f: "Ser", size: 56, anchor: "middle", fill: C.qd }), 0.35, 0, A.raffaele - 0.6);
    o += popG(t, A.raffaele - 0.3, 430, 230, tag("ARCH. RAFFAELE DE VICO", C.card, C.q, 46, 28, -2), 0.35);
    o += QN.timbroSbatte(t, A.y1925 - 0.1, "21", "APR", "1925", C.qd);
    return o;
  };

  // ---------- 4 · IL DETTAGLIO: marmo pentelico, ricomposto ----------
  QN.scene.dettaglio = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.past + '"/>' + QN.retino(CW, CH, 0.06);
    o += popF(t, A.dett + 0.05, 490, 450, tag("IL DETTAGLIO", C.card, C.acc, 64, 28, -4), 0.35, 0, A.tazza2 - 0.5);
    var part = popT(t, A.partenone - 0.4, 0.45), pv = 1 - P(t, A.nessuno - 0.3, 0.4);
    var mg = eo(P(t, A.magazzini - 0.5, 0.5));
    // la tazza: prima intera, poi in pezzi che si ricompongono
    var tz = popT(t, A.tazza2 - 0.3, 0.4);
    var sep = P(t, A.nessuno, 0.4), ric = P(t, A.ricomposta - 0.1, 1.4);
    var pezzi = A.nessuno > t ? 1 : (t < A.ricomposta - 0.1 ? 1 - eo(sep) : ric);
    if (tz.o > 0) o += '<g opacity="' + tz.o * (1 - mg * 0.85) + '">' + fontana(t, 490, lerp(760, 820, mg), 1.05 * (0.85 + 0.15 * tz.s), { pezzi: pezzi, vene: true }) + '</g>';
    if (part.o > 0 && pv > 0) o += '<g opacity="' + part.o * pv + '">' + partenone(760, 470, 0.8 * (0.8 + 0.2 * part.s)) + '</g>';
    if (mg > 0) o += scaffale(t, 490, 560, mg);
    o += popF(t, A.pentelico - 0.3, 400, 200, tag("MARMO PENTELICO", C.card, C.q, 54, 32, -2), 0.35, 0, A.nessuno - 0.4);
    o += popF(t, A.partenone - 0.3, 400, 320, T(0, 0, "lo stesso del Partenone", { f: "Ser", size: 50, anchor: "middle", fill: C.qd }), 0.35, 0, A.nessuno - 0.4);
    o += popG(t, A.ricomposta - 0.2, 490, 200, tag("PEZZI DI EDIFICI ROMANI", C.card, C.acc, 50, 30, -2), 0.35);
    o += popG(t, A.magazzini - 0.3, 490, 300, T(0, 0, "dai magazzini del Comune", { f: "Ser", size: 54, anchor: "middle", fill: C.qd }), 0.35);
    return o;
  };

  // ---------- 5 · OGGI ----------
  QN.scene.oggi = function (t) {
    var o = giardinoFondo(t, 470);
    var mz = popT(t, A.mausoleo - 0.4, 0.5);
    if (mz.o > 0) o += '<g opacity="' + mz.o + '">' + rudere(700, 540, 1.1 * (0.8 + 0.2 * mz.s)) + '</g>';
    o += fontana(t, 470, 740, 0.95, { pezzi: 1, gr: P(t, A.gradino - 0.3, 0.6), col: P(t, A.colonnine - 0.3, 1.0) });
    o += popF(t, A.fino - 0.05, 430, 190, tag("È ANCORA LÌ", C.card, C.q, 56, 32, -3), 0.35, 0, A.mausoleo - 0.6);
    o += popG(t, A.mausoleo - 0.3, 400, 190, tag("MAUSOLEO", C.card, C.ink, 54, 30, -2), 0.35);
    o += popG(t, A.menenio - 0.4, 400, 285, T(0, 0, "detto di Menenio Agrippa", { f: "Ser", size: 50, anchor: "middle", fill: C.qd }), 0.35);
    return o;
  };

  // ---------- 6 · RISPOSTA ----------
  QN.scene.risposta = function (t) {
    var o = '<rect width="' + CW + '" height="430" fill="' + SKY + '"/><rect y="300" width="' + CW + '" height="130" fill="' + PRATO + '"/>';
    o += fontana(t, 490, 380, 0.6, { pezzi: 1 });
    o += '<rect y="430" width="' + CW + '" height="470" fill="' + C.card + '" opacity=".97"/><line x1="0" y1="430" x2="' + CW + '" y2="430" stroke="' + C.ink + '" stroke-width="5"/>';
    o += popG(t, A.risp - 0.05, 490, 545, QN.marchio(0, 0, 100, { anchor: "middle", maxW: 880 }), 0.35);
    o += popG(t, A.comune2 - 0.2, 490, 710, tag("DAL MAGAZZINO ALLA PIAZZA", C.card, C.q, 48, 32, -2), 0.35);
    return o;
  };
})();
