/* ==========================================================================
   "Perché non più lì?" n.3 · PRATI — il tram 19 e piazza Risorgimento
   Cartolina 980 × 900 px, t = secondi del video.
   ========================================================================== */
(function () {
  "use strict";
  var C = QN.C, A = QN.A, CW = QN.CW, CH = QN.CH;
  var clamp = QN.clamp, lerp = QN.lerp, P = QN.P, eo = QN.eo, eio = QN.eio;
  var T = QN.T, G = QN.G, popT = QN.popT, popG = QN.popG, tag = QN.tag;

  QN.periodo = function (t) {
    if (t >= A.torniamo && t < A.dett) return { testo: "2024", colore: C.qd };
    if (t >= A.dett && t < A.fino) return { testo: "PRIMA", colore: C.qd };
    if (t >= A.fino && t < A.risp) return { testo: "2026", colore: C.qd };
    return { testo: "OGGI", colore: C.tree2 };
  };

  var SKY = "#DCE3EA", TRAM = "#E2B33C", TRAM2 = "#B98A1E", PIAZZA = "#B9C99B", MURA = "#D8C7A0", PAL = "#E7D3B4", PAL2 = "#D9BF98";
  var LINEA = "#E0533D", TERRA = "#B49778", TERRA2 = "#9C7E60";

  function h(i) { var x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); }

  // tram visto di fianco: x,y = centro della base; dir 1 verso destra; bidi = cabina anche dietro
  function tram(x, y, s, dir, bidi, luce) {
    var r = '<g transform="translate(' + x + ',' + y + ') scale(' + s * dir + ',' + s + ')">';
    r += '<rect x="-230" y="-120" width="460" height="100" rx="18" fill="' + TRAM + '" stroke="' + C.ink + '" stroke-width="5"/>';
    r += '<rect x="-230" y="-48" width="460" height="16" fill="' + TRAM2 + '"/>';
    for (var i = 0; i < 6; i++) r += '<rect x="' + (-200 + i * 62) + '" y="-104" width="46" height="44" rx="6" fill="#BFD3DE" stroke="' + C.ink + '" stroke-width="3"/>';
    // cabina davanti
    r += '<path d="M 170 -110 L 222 -110 Q 236 -110 236 -92 L 236 -62 L 170 -62 Z" fill="#9FC1D4" stroke="' + C.ink + '" stroke-width="3"/>';
    if (bidi) r += '<path d="M -170 -110 L -222 -110 Q -236 -110 -236 -92 L -236 -62 L -170 -62 Z" fill="#9FC1D4" stroke="' + C.ink + '" stroke-width="3"/>';
    if (luce) r += '<circle cx="232" cy="-36" r="9" fill="#FFF1A8" stroke="' + C.ink + '" stroke-width="2"/>';
    // pantografo
    r += '<path d="M -20 -120 L 10 -160 L -10 -190 M -30 -190 L 30 -190" fill="none" stroke="' + C.ink + '" stroke-width="4"/>';
    // ruote
    [-160, -110, 110, 160].forEach(function (cx) { r += '<circle cx="' + cx + '" cy="-14" r="14" fill="' + C.ink + '"/>'; });
    // numero 19 (scritta raddrizzata se il tram va a sinistra)
    r += '<g transform="translate(200,-140) scale(' + dir + ',1)"><rect x="-34" y="-24" width="68" height="40" rx="6" fill="' + C.ink + '"/>' + T(0, 9, "19", { size: 30, anchor: "middle", fill: "#FFB347" }) + '</g>';
    return r + '</g>';
  }
  function binari(y, x0, x1, op) {
    return '<g opacity="' + (op === undefined ? 1 : op) + '"><line x1="' + x0 + '" y1="' + y + '" x2="' + x1 + '" y2="' + y + '" stroke="#6B6670" stroke-width="6"/><line x1="' + x0 + '" y1="' + (y + 16) + '" x2="' + x1 + '" y2="' + (y + 16) + '" stroke="#6B6670" stroke-width="6"/></g>';
  }
  function transenna(x, y, w) {
    var r = '<g transform="translate(' + x + ',' + y + ')"><rect x="0" y="-60" width="' + w + '" height="34" fill="#FBF7EE" stroke="' + C.ink + '" stroke-width="3"/>';
    for (var k = 0; k < w; k += 40) r += '<path d="M ' + k + ' -26 L ' + (k + 20) + ' -60 L ' + Math.min(k + 40, w) + ' -60 L ' + Math.min(k + 20, w) + ' -26 Z" fill="' + C.acc + '"/>';
    r += '<rect x="6" y="-26" width="8" height="26" fill="#6B6670"/><rect x="' + (w - 14) + '" y="-26" width="8" height="26" fill="#6B6670"/>';
    return r + '</g>';
  }
  function palazzi(y, op) {
    var r = '<g opacity="' + (op === undefined ? 1 : op) + '">';
    [[0, 220, 260], [220, 250, 300], [470, 240, 280], [710, 270, 250]].forEach(function (b, i) {
      r += '<rect x="' + b[0] + '" y="' + (y - b[2]) + '" width="' + b[1] + '" height="' + b[2] + '" fill="' + (i % 2 ? PAL : PAL2) + '" stroke="' + C.ink + '" stroke-width="4"/>';
      r += '<rect x="' + b[0] + '" y="' + (y - b[2]) + '" width="' + b[1] + '" height="16" fill="#C9AE86" stroke="' + C.ink + '" stroke-width="3"/>';
      for (var fy = y - b[2] + 40; fy < y - 50; fy += 62) for (var fx = b[0] + 26; fx < b[0] + b[1] - 30; fx += 52)
        r += '<rect x="' + fx + '" y="' + fy + '" width="26" height="40" fill="#F6EEDD" stroke="' + C.ink + '" stroke-width="2"/><rect x="' + (fx - 4) + '" y="' + (fy - 8) + '" width="34" height="7" fill="#C9AE86"/>';
    });
    return r + '</g>';
  }
  // la mappa di Prati: piazza Risorgimento, via Ottaviano, via Barletta, viale delle Milizie
  var PERCORSO = "M 1000 200 L 380 200 L 300 360 L 300 560";
  function mappa(t, kLinea, kAnello, op) {
    var o = '<g opacity="' + (op === undefined ? 1 : op) + '"><rect width="' + CW + '" height="' + CH + '" fill="#EEF0E2"/>';
    o += '<path d="M 0 300 L 130 300 L 130 900 L 0 900 Z" fill="' + MURA + '" stroke="' + C.ink + '" stroke-width="4"/>';
    for (var k = 310; k < 900; k += 40) o += '<rect x="122" y="' + k + '" width="16" height="20" fill="' + MURA + '" stroke="' + C.ink + '" stroke-width="2"/>';
    o += '<g transform="translate(64,640) rotate(-90)">' + T(0, 14, "Vaticano", { f: "Ser", size: 44, anchor: "middle", fill: "#6A5A3A" }) + '</g>';
    // strade
    [PERCORSO, "M 300 560 L 300 900", "M 390 640 L 1000 640"].forEach(function (d) { o += '<path d="' + d + '" fill="none" stroke="#FBF7EE" stroke-width="44" stroke-linejoin="round"/>'; });
    o += '<circle cx="300" cy="640" r="105" fill="' + PIAZZA + '" stroke="' + C.ink + '" stroke-width="4"/>';
    if (kLinea > 0) o += '<path d="' + PERCORSO + '" fill="none" stroke="' + LINEA + '" stroke-width="12" stroke-linejoin="round" stroke-dasharray="' + 1100 * kLinea + ' 1200"/>';
    if (kAnello > 0) o += '<circle cx="300" cy="640" r="80" fill="none" stroke="' + LINEA + '" stroke-width="12" stroke-dasharray="' + 503 * kAnello + ' 600" transform="rotate(-90 300 640)"/>';
    return o + '</g>';
  }

  // ---------- 1 · GANCIO ----------
  QN.scene.gancio = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + SKY + '"/>' + palazzi(700) + '<rect y="700" width="' + CW + '" height="200" fill="#A8A39C"/>';
    o += binari(800, 0, 700);
    o += '<rect x="700" y="790" width="280" height="34" fill="#9A958C"/>';
    o += transenna(720, 830, 220);
    var tx = lerp(-300, 380, eo(P(t, A.tram1 - 0.4, 1.4)));
    o += tram(tx, 805, 0.9, 1, false, true);
    var sg = popT(t, A.risorg1 - 0.3, 0.4);
    if (sg.o > 0) o += '<g opacity="' + sg.o + '" transform="translate(830,600) scale(' + sg.s + ')"><rect x="-6" y="0" width="12" height="170" fill="#6B6670"/><rect x="-110" y="-60" width="220" height="70" rx="8" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="4"/>' +
      T(0, -14, "RISORGIMENTO", { size: 32, anchor: "middle", ls: 1 }) + '<line x1="-96" y1="-50" x2="96" y2="0" stroke="' + C.acc + '" stroke-width="8" stroke-linecap="round"/></g>';
    var l1 = popT(t, -1, 0.35), l2 = popT(t, A.tram1 - 0.4, 0.35), l3 = popT(t, A.risorg1 - 1.0, 0.4);
    var th = lerp(lerp(118, 200, eo(P(t, A.tram1 - 0.45, 0.3))), 300, eo(P(t, A.risorg1 - 1.02, 0.3)));
    o += '<g transform="translate(40,40) rotate(-2)">' +
      '<rect width="900" height="' + th + '" rx="26" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5" opacity="' + l1.o + '"/>' +
      G(T(36, 88, "PERCHÉ NEL QUARTIERE PRATI", { size: 60 }), "", l1.o) +
      G(T(36, 172, "IL TRAM 19 TORNERÀ", { size: 64 }), "", l2.o) +
      G(T(36, 268, 'ma non più a Risorgimento<tspan fill="' + C.acc + '">?</tspan>', { f: "Ser", size: 64, fill: C.q }), "", l3.o) + "</g>";
    return o;
  };

  // ---------- 2 · LUOGO: la mappa, poi la linea più lunga ----------
  QN.scene.luogo = function (t) {
    var cut = A.linea - 0.4;
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.card + '"/>';
    var fa = 1 - P(t, cut, 0.3);
    if (fa > 0) {
      o += mappa(t, eo(P(t, A.qui - 0.2, 1.0)), eo(P(t, A.qui + 0.6, 0.8)), fa);
      o += '<g opacity="' + fa + '">' + popG(t, A.siamo + 0.3, 300, 800, tag("PIAZZA RISORGIMENTO", C.card, C.q, 40, 18, -3), 0.35);
      o += popG(t, A.siamo + 1.6, 690, 470, T(0, 0, "Prati", { f: "Ser", size: 80, anchor: "middle", fill: C.qd }), 0.35);
      var b = P(t, A.qui + 0.6, 0.8);
      if (b > 0) { var ang = -Math.PI / 2 + b * Math.PI * 2; o += '<g transform="translate(' + (300 + Math.cos(ang) * 80) + ',' + (640 + Math.sin(ang) * 80) + ')"><circle r="30" fill="' + C.ink + '"/>' + T(0, 10, "19", { size: 28, anchor: "middle", fill: "#FFB347" }) + '</g>'; }
      o += popG(t, A.qui - 0.1, 700, 140, tag("CAPOLINEA DEL 19", C.card, LINEA, 46, 20, 2), 0.35) + '</g>';
    }
    var fb = P(t, cut, 0.3);
    if (fb > 0) {
      var r = '<rect width="' + CW + '" height="' + CH + '" fill="#EEF0E2"/>';
      r += '<path d="M 260 0 C 180 200 330 330 260 470 C 200 600 300 760 240 900" fill="none" stroke="#8FB0C2" stroke-width="40"/>';
      var kl = eo(P(t, A.linea - 0.2, 1.4));
      var d = "M 130 360 C 300 300 420 330 520 420 C 620 520 760 560 880 600";
      r += '<path d="' + d + '" fill="none" stroke="' + LINEA + '" stroke-width="14" stroke-linecap="round" stroke-dasharray="' + 900 * kl + ' 1000"/>';
      r += '<circle cx="130" cy="360" r="16" fill="' + LINEA + '" stroke="' + C.ink + '" stroke-width="3"/>' + (kl > 0.95 ? '<circle cx="880" cy="600" r="16" fill="' + LINEA + '" stroke="' + C.ink + '" stroke-width="3"/>' : "");
      r += T(130, 320, "Prati", { f: "Ser", size: 48, anchor: "middle", fill: C.qd });
      r += '<g opacity="' + clamp(kl * 2 - 1) + '">' + T(860, 670, "Centocelle", { f: "Ser", size: 48, anchor: "middle", fill: C.qd }) + '</g>';
      r += popG(t, A.lunga - 0.2, 520, 170, tag("LA LINEA DI TRAM PIÙ LUNGA DI ROMA", C.card, C.ink, 38, 18, -2), 0.35);
      o += '<g opacity="' + fb + '">' + r + '</g>';
    }
    return o;
  };

  // ---------- 3 · 2021: il tram non arriva più, e il perché sottoterra ----------
  QN.scene.storia = function (t) {
    var o = QN.sfondoEpoca(t, false);
    o += QN.timbroSbatte(t, A.anno2021 - 0.1, "", "", "2024", C.qd);
    var cut = A.motivo - 0.35;
    var fa = P(t, A.arriva - 0.4, 0.4) * (1 - P(t, cut, 0.3));
    if (fa > 0) {
      var a = palazzi(720, 0.9) + '<rect y="720" width="' + CW + '" height="180" fill="#A8A39C"/>';
      a += binari(800, 0, CW);
      var cem = eo(P(t, A.arriva, 0.8));
      a += '<rect x="' + lerp(CW, 380, cem) + '" y="792" width="' + (CW - lerp(CW, 380, cem)) + '" height="32" fill="#C9C4BA" stroke="' + C.ink + '" stroke-width="2"/>';
      a += popG(t, A.arriva + 0.2, 420, 200, tag("IL TRAM NON ARRIVA PIÙ", C.card, C.acc, 46, 20, -3), 0.35);
      var bu = popT(t, A.sindaco - 0.2, 0.4);
      if (bu.o > 0) a += '<g opacity="' + bu.o + '" transform="translate(540,400) scale(' + bu.s + ')"><path d="M -260 -70 Q -260 -90 -240 -90 L 240 -90 Q 260 -90 260 -70 L 260 50 Q 260 70 240 70 L 40 70 L -20 120 L -10 70 L -240 70 Q -260 70 -260 50 Z" fill="#FFFDF7" stroke="' + C.ink + '" stroke-width="5"/>' +
        T(0, -18, "IL SINDACO:", { size: 40, anchor: "middle", ls: 2, fill: C.qd }) + '<g opacity="' + P(t, A.dieci - 0.3, 0.3) + '">' + T(0, 42, "almeno 10 anni", { f: "Ser", size: 52, anchor: "middle", fill: C.q }) + '</g></g>';
      o += '<g opacity="' + fa + '">' + a + '</g>';
    }
    var fb = P(t, cut, 0.3);
    if (fb > 0) {
      var b = '<rect y="380" width="' + CW + '" height="520" fill="' + TERRA + '"/>';
      for (var i = 0; i < 40; i++) b += '<circle cx="' + h(i) * CW + '" cy="' + (400 + h(i + 50) * 480) + '" r="' + (3 + h(i + 9) * 6) + '" fill="' + TERRA2 + '" opacity=".6"/>';
      b += '<rect y="360" width="' + CW + '" height="24" fill="#A8A39C" stroke="' + C.ink + '" stroke-width="3"/>' + binari(366, 0, 380, 0.8);
      b += transenna(400, 360, 300);
      // il pozzo e la galleria della metro C
      var sc = eo(P(t, A.sottoterra - 0.2, 1.0));
      b += '<rect x="430" y="384" width="240" height="' + 360 * sc + '" fill="#6E5E4E" stroke="' + C.ink + '" stroke-width="4"/>';
      var gal = eo(P(t, A.metro1 - 0.3, 0.9));
      if (gal > 0) {
        b += '<rect x="' + lerp(550, 0, gal) + '" y="660" width="' + lerp(0, CW, gal) + '" height="120" fill="#5B4D40" stroke="' + C.ink + '" stroke-width="4"/>';
        b += '<circle cx="' + lerp(550, 110, gal) + '" cy="720" r="58" fill="#8A8590" stroke="' + C.ink + '" stroke-width="5"/>';
      }
      // la gru
      b += '<g opacity="' + sc + '"><rect x="740" y="120" width="16" height="250" fill="' + TRAM + '" stroke="' + C.ink + '" stroke-width="3"/><rect x="600" y="110" width="300" height="16" fill="' + TRAM + '" stroke="' + C.ink + '" stroke-width="3"/><line x1="640" y1="126" x2="640" y2="' + (220 + Math.sin(t * 1.5) * 20) + '" stroke="' + C.ink + '" stroke-width="3"/></g>';
      b += popG(t, A.sottoterra - 0.1, 250, 200, tag("SOTTOTERRA", C.card, C.ink, 54, 22, -3), 0.35);
      b += popG(t, A.metro1 - 0.15, 250, 300, tag("LA METRO C", C.card, "#2E9E4F", 50, 22, 3), 0.35);
      b += popG(t, A.ottaviano - 0.2, 550, 850, tag("STAZIONE OTTAVIANO", C.card, C.q, 44, 20, -2), 0.35);
      o += '<g opacity="' + fb + '">' + b + '</g>';
    }
    return o;
  };

  // ---------- 4 · IL DETTAGLIO: l'anello e la cabina ----------
  QN.scene.dettaglio = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.card + '"/>' + QN.retino(CW, CH, 0.05);
    var a1 = 1 - P(t, A.anello - 1.4, 0.3);
    if (a1 > 0) o += '<g opacity="' + a1 + '">' + popG(t, A.dett + 0.05, 490, 450, tag("IL DETTAGLIO", C.card, C.acc, 64, 28, -4), 0.35) + '</g>';
    var fb = P(t, A.anello - 1.4, 0.35);
    if (fb > 0) {
      var b = "";
      // 1 · l'anello visto dall'alto
      var an = eo(P(t, A.anello - 1.0, 0.8));
      b += '<ellipse cx="300" cy="300" rx="190" ry="110" fill="' + PIAZZA + '" stroke="' + C.ink + '" stroke-width="3" opacity="' + an + '"/>';
      b += '<ellipse cx="300" cy="300" rx="215" ry="135" fill="none" stroke="#6B6670" stroke-width="12" stroke-dasharray="' + 1100 * an + ' 1200"/>';
      b += '<path d="M 515 300 L 980 300" stroke="#6B6670" stroke-width="12" opacity="' + an + '"/>';
      var gp = P(t, A.girava - 0.3, 3.0);
      if (gp > 0) {
        var ang = gp * Math.PI * 2, cx = 300 + Math.cos(ang) * 215, cy = 300 + Math.sin(ang) * 135;
        var tg = Math.atan2(Math.cos(ang) * 135, -Math.sin(ang) * 215) * 180 / Math.PI;
        b += '<g transform="translate(' + cx + ',' + cy + ') rotate(' + (tg + 180) + ')"><rect x="-44" y="-17" width="88" height="34" rx="10" fill="' + TRAM + '" stroke="' + C.ink + '" stroke-width="3"/><path d="M 30 -17 L 44 -10 L 44 10 L 30 17 Z" fill="' + C.acc + '"/></g>';
      }
      b += popG(t, A.anello - 0.15, 300, 300, tag("UN ANELLO", C.card, C.q, 46, 20, -3), 0.35);
      b += popG(t, A.guida - 0.3, 730, 200, '<g>' + tag("GUIDA DA UNA PARTE SOLA", C.card, C.ink, 32, 14, 2) + '</g>', 0.35);
      // 2 · il binario dritto e il tram con due cabine
      var bd = eo(P(t, A.binario - 0.3, 0.6));
      if (bd > 0) {
        b += '<g opacity="' + bd + '">' + binari(800, 80, 900) + '<rect x="70" y="770" width="18" height="70" fill="' + C.acc + '" stroke="' + C.ink + '" stroke-width="3"/>';
        var q = P(t, A.binario, 4.4), xx = q < 0.5 ? lerp(760, 330, eio(q * 2)) : lerp(330, 760, eio(q * 2 - 1));
        b += tram(xx, 802, 0.72, q < 0.5 ? -1 : 1, P(t, A.cabina - 0.3, 0.2) > 0 || q >= 0.5, true) + '</g>';
        b += popG(t, A.indietro - 0.3, 490, 560, T(0, 0, "avanti e indietro", { f: "Ser", size: 52, anchor: "middle", fill: C.qd }), 0.35);
        b += popG(t, A.cabina - 0.2, 490, 650, tag("DUE CABINE, UNA PER PARTE", C.card, C.q, 40, 18, -2), 0.35);
      }
      o += '<g opacity="' + fb + '">' + b + '</g>';
    }
    return o;
  };

  // ---------- 5 · 2026: il capolinea provvisorio in viale delle Milizie ----------
  QN.scene.milizie = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + SKY + '"/>' + palazzi(560);
    o += '<rect y="560" width="' + CW + '" height="60" fill="#D8D2C4" stroke="' + C.ink + '" stroke-width="3"/>';
    o += '<rect y="620" width="' + CW + '" height="280" fill="#A8A39C"/>';
    o += '<line x1="0" y1="820" x2="' + CW + '" y2="820" stroke="#FBF7EE" stroke-width="5" stroke-dasharray="40 30"/>';
    // la nuova sede del tram accanto al marciapiede
    var sd = eo(P(t, A.provvisorio - 0.6, 1.4));
    o += '<rect x="0" y="626" width="' + CW * sd + '" height="96" fill="#B9B3A8" stroke="' + C.ink + '" stroke-width="2"/>';
    if (sd > 0) o += binari(660, 0, CW * sd);
    var cc = 1 - P(t, A.ritorno - 0.2, 0.4);
    if (cc > 0) {
      var c = '<g opacity="' + cc + '">';
      for (var i = 0; i < 6; i++) { var cx = 90 + i * 160; c += '<path d="M ' + (cx - 16) + ' 740 L ' + cx + ' 700 L ' + (cx + 16) + ' 740 Z" fill="' + C.acc + '" stroke="' + C.ink + '" stroke-width="2"/><rect x="' + (cx - 10) + '" y="716" width="20" height="6" fill="#FBF7EE"/>'; }
      o += c + '</g>';
    }
    var tr = P(t, A.anno2027 - 0.5, 2.2);
    if (tr > 0) o += tram(lerp(1250, 520, eo(tr)), 672, 0.75, -1, true, true);
    o += QN.timbroSbatte(t, A.luglio - 0.1, "31", "LUG", "2026", C.acc, 830, 150);
    o += popG(t, A.milizie - 0.2, 360, 140, tag("VIALE DELLE MILIZIE", C.card, C.ink, 46, 20, -3), 0.35);
    o += popG(t, A.provvisorio - 0.3, 360, 250, tag("CAPOLINEA PROVVISORIO", C.card, C.q, 40, 18, 2), 0.35);
    o += '<g opacity="' + (1 - P(t, A.anno2027 - 0.6, 0.3)) + '">' + popG(t, A.marciapiede - 0.2, 490, 870, T(0, 0, "accanto al marciapiede", { f: "Ser", size: 46, anchor: "middle", fill: C.ink }), 0.35) + '</g>';
    o += popG(t, A.anno2027 - 0.3, 490, 860, tag("PRIMI MESI DEL 2027", C.card, C.acc, 46, 20, -2), 0.35);
    return o;
  };

  // ---------- 6 · RISPOSTA ----------
  QN.scene.risposta = function (t) {
    var o = '<rect width="490" height="430" fill="#EEF0E2"/>';
    o += '<circle cx="245" cy="230" r="120" fill="' + PIAZZA + '" stroke="' + C.ink + '" stroke-width="4"/>';
    o += transenna(110, 330, 270);
    o += '<rect x="330" y="60" width="12" height="200" fill="' + TRAM + '" stroke="' + C.ink + '" stroke-width="2"/><rect x="230" y="56" width="200" height="12" fill="' + TRAM + '" stroke="' + C.ink + '" stroke-width="2"/>';
    o += '<g transform="translate(140,80)">' + tag("METRO C", C.card, "#2E9E4F", 36, 14, -4) + '</g>';
    o += '<rect x="490" width="490" height="430" fill="' + SKY + '"/><rect x="490" y="300" width="490" height="130" fill="#A8A39C"/>' + binari(330, 490, 980);
    o += tram(735, 345, 0.55, -1, true, true);
    o += '<g transform="translate(735,80)">' + tag("VIALE DELLE MILIZIE", C.card, C.ink, 32, 14, 3) + '</g>';
    o += '<line x1="490" y1="0" x2="490" y2="430" stroke="' + C.ink + '" stroke-width="5"/>';
    o += '<rect y="430" width="' + CW + '" height="470" fill="' + C.card + '" opacity=".97"/><line x1="0" y1="430" x2="' + CW + '" y2="430" stroke="' + C.ink + '" stroke-width="5"/>';
    o += popG(t, A.risp - 0.05, 490, 545, QN.marchio(0, 0, 100, { anchor: "middle", maxW: 880 }), 0.35);
    o += popG(t, A.resta - 0.45, 490, 652, T(0, 0, "la piazza resta al cantiere", { f: "Ser", size: 60, fill: C.qd, anchor: "middle" }), 0.35);
    o += popG(t, A.ferma - 0.45, 490, 755, T(0, 0, "IL TRAM SI FERMA PRIMA", { size: 56, anchor: "middle", ls: 2 }), 0.35);
    o += popG(t, A.avanti - 0.4, 490, 852, T(0, 0, "avanti e indietro", { f: "Ser", size: 64, fill: C.q, anchor: "middle" }), 0.35);
    return o;
  };
})();
