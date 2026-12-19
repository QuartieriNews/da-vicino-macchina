/* ==========================================================================
   "Perché sott'acqua?" n.5 · OSTIA — la scogliera sommersa e la spiaggia sospesa
   Cartolina 980 × 900 px, t = secondi del video.
   ========================================================================== */
(function () {
  "use strict";
  var C = QN.C, A = QN.A, CW = QN.CW, CH = QN.CH;
  var clamp = QN.clamp, lerp = QN.lerp, P = QN.P, eo = QN.eo;
  var T = QN.T, G = QN.G, popT = QN.popT, popG = QN.popG, tag = QN.tag;

  QN.periodo = function (t) {
    if (t >= A.torniamo && t < A.gia) return { testo: "1970", colore: C.qd };
    if (t >= A.gia && t < A.dett) return { testo: "1957", colore: C.qd };
    if (t >= A.dett && t < A.fino) return { testo: "1990", colore: C.qd };
    return { testo: "OGGI", colore: C.tree2 };
  };

  var MARE = "#6FA8C8", MARE2 = "#3F7898", SAB = "#E9D3A1", SAB2 = "#D4B57A", SABN = "#F2DFAE";
  var ROC = "#8C8F95", ROC2 = "#5E6268", CIELO = "#DCE8EE", ROSSO = C.acc;

  // un sasso della scogliera (deterministico)
  function sasso(x, y, r, col, op) {
    return '<path d="M ' + (x - r) + ' ' + y + ' Q ' + (x - r) + ' ' + (y - r * 0.9) + ' ' + x + ' ' + (y - r) + ' Q ' + (x + r) + ' ' + (y - r * 0.8) + ' ' + (x + r) + ' ' + y + ' Z" fill="' + col + '" stroke="' + C.ink + '" stroke-width="3" opacity="' + op + '"/>';
  }
  // fila di sassi da x0 a x1, visibile fino alla frazione p
  function fila(x0, x1, y, r, p, col, op) {
    var o = "", n = Math.round((x1 - x0) / (r * 1.5));
    for (var i = 0; i <= n; i++) {
      if (i / n > p + 1e-6) break;
      o += sasso(x0 + (x1 - x0) * i / n, y + ((i * 7) % 3) * 3, r * (0.85 + ((i * 5) % 3) * 0.1), col, op);
    }
    return o;
  }
  // onde del pelo dell'acqua
  function onde(y, t, col, x0, x1) {
    x0 = x0 === undefined ? -40 : x0; x1 = x1 === undefined ? 1020 : x1;
    var d = "M " + x0 + " " + y, k = 0, ph = (t * 40) % 80;
    for (var x = x0; x < x1; x += 40, k++) d += " q 20 " + (k % 2 ? 10 : -10) + " 40 0";
    return '<path d="' + d + '" fill="none" stroke="' + col + '" stroke-width="5" transform="translate(' + (-ph / 2) + ',0)"/>';
  }
  function ombrellone(x, y, s, col) {
    return '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')"><line x1="0" y1="0" x2="0" y2="-90" stroke="' + C.ink + '" stroke-width="5"/><path d="M -70 -80 Q 0 -140 70 -80 Z" fill="' + col + '" stroke="' + C.ink + '" stroke-width="4"/></g>';
  }
  // mappa vista dall'alto: lungomare in alto, spiaggia, mare sotto
  function mappa(riva, pontX, canX) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + MARE + '"/>' + QN.retino(CW, CH, 0.04);
    o += '<rect width="' + CW + '" height="' + riva + '" fill="' + SAB + '"/><line x1="0" y1="' + riva + '" x2="' + CW + '" y2="' + riva + '" stroke="' + C.ink + '" stroke-width="4"/>';
    o += '<rect width="' + CW + '" height="64" fill="#B9B4AA"/><line x1="0" y1="64" x2="' + CW + '" y2="64" stroke="' + C.ink + '" stroke-width="3"/>';
    for (var i = 0; i < 9; i++) o += ombrellone(60 + i * 110, riva - 40, 0.45, i % 2 ? "#E07A5F" : "#F2CC8F");
    if (pontX !== null) o += '<rect x="' + (pontX - 16) + '" y="' + (riva - 70) + '" width="32" height="250" fill="#CBB79A" stroke="' + C.ink + '" stroke-width="4"/><rect x="' + (pontX - 50) + '" y="' + (riva + 160) + '" width="100" height="44" fill="#CBB79A" stroke="' + C.ink + '" stroke-width="4"/>';
    if (canX !== null) o += '<rect x="' + (canX - 22) + '" y="64" width="44" height="' + (riva - 64) + '" fill="' + MARE + '" stroke="' + C.ink + '" stroke-width="3"/>' +
      '<rect x="' + (canX - 40) + '" y="' + (riva - 10) + '" width="18" height="110" fill="' + ROC + '" stroke="' + C.ink + '" stroke-width="3"/><rect x="' + (canX + 22) + '" y="' + (riva - 10) + '" width="18" height="110" fill="' + ROC + '" stroke="' + C.ink + '" stroke-width="3"/>';
    return o;
  }

  // ---------- 1 · GANCIO: la spiaggia di lato, la scogliera sotto ----------
  QN.scene.gancio = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + CIELO + '"/>';
    o += '<rect y="520" width="' + CW + '" height="380" fill="' + MARE + '"/>';
    o += '<path d="M -20 900 L -20 480 L 240 480 Q 420 600 1000 880 L 1000 900 Z" fill="' + SAB + '" stroke="' + C.ink + '" stroke-width="5"/>';
    o += ombrellone(120, 480, 0.9, "#E07A5F");
    var sc = eo(P(t, A.scogliera1 - 0.3, 0.6));
    if (sc > 0) o += fila(560, 760, 712, 34, 1, ROC, 0.9 * sc);
    o += onde(520, t, "#fff");
    o += '<rect y="522" width="' + CW + '" height="378" fill="' + MARE + '" opacity=".18"/>';
    var q = popT(t, A.nascosta - 0.2, 0.4);
    if (q.o > 0) o += '<g opacity="' + q.o + '" transform="translate(860,640) scale(' + q.s + ')"><circle r="58" fill="' + ROSSO + '" stroke="' + C.ink + '" stroke-width="5"/>' + T(0, 28, "?", { size: 84, anchor: "middle", fill: "#fff", weight: 700 }) + '</g>';
    var l1 = popT(t, -1, 0.35), l2 = popT(t, A.scogliera1 - 0.5, 0.35), l3 = popT(t, A.nascosta - 0.5, 0.35);
    var th = lerp(lerp(118, 200, eo(P(t, A.scogliera1 - 0.55, 0.3))), 300, eo(P(t, A.nascosta - 0.55, 0.3)));
    o += '<g transform="translate(40,40) rotate(-2)">' +
      '<rect width="900" height="' + th + '" rx="26" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5" opacity="' + l1.o + '"/>' +
      G(T(36, 88, "PERCHÉ DAVANTI A OSTIA", { size: 60 }), "", l1.o) +
      G(T(36, 172, "C'È UNA SCOGLIERA", { size: 60, fill: MARE2 }), "", l2.o) +
      G(T(36, 268, 'nascosta sott\'acqua<tspan fill="' + C.acc + '">?</tspan>', { f: "Ser", size: 64, fill: C.ink }), "", l3.o) + "</g>";
    return o;
  };

  // ---------- 2 · LUOGO: dal Pontile al Canale, tre chilometri sotto il pelo dell'acqua ----------
  QN.scene.luogo = function (t) {
    var o = mappa(300, 160, 880);
    o += onde(420, t, "#E8F3F8", 220, 840) + onde(760, t + 0.5, "#E8F3F8");
    var b = eo(P(t, A.superficie - 0.2, 2.2));
    if (b > 0) o += fila(190, 850, 560, 30, b, ROC2, 0.55) + '<rect x="170" y="510" width="' + (700 * b) + '" height="70" fill="' + MARE + '" opacity=".35"/>';
    var tr = eo(P(t, A.tre - 0.3, 0.6));
    if (tr > 0) {
      o += '<g opacity="' + tr + '"><line x1="190" y1="660" x2="850" y2="660" stroke="' + C.ink + '" stroke-width="5"/><path d="M 210 645 L 186 660 L 210 675 M 830 645 L 854 660 L 830 675" fill="none" stroke="' + C.ink + '" stroke-width="5"/></g>';
      o += popG(t, A.tre - 0.2, 520, 660, tag("CIRCA 3 KM", C.card, C.ink, 50, 22, -2), 0.35);
    }
    o += popG(t, A.pontile - 0.2, 190, 200, tag("PONTILE", C.card, C.ink, 42, 18, -2), 0.35);
    o += popG(t, A.canale - 0.2, 620, 200, tag("CANALE DEI PESCATORI", C.card, MARE2, 38, 16, -2), 0.35);
    var lb = 1 - P(t, A.superficie - 0.3, 0.3);
    if (lb > 0) o += '<g opacity="' + lb + '">' + popG(t, A.libero - 0.2, 520, 840, T(0, 0, "il mare sembra libero", { f: "Ser", size: 52, anchor: "middle", fill: "#fff" }), 0.35) + '</g>';
    return o;
  };

  // ---------- 3 · ANNI '70: il Tevere porta meno sabbia ----------
  QN.scene.storia = function (t) {
    var o = QN.sfondoEpoca(t, false);
    // in alto: il fiume che arriva al mare
    o += '<rect x="700" y="120" width="280" height="330" fill="' + MARE + '"/>';
    o += '<path d="M -20 250 Q 200 220 400 260 Q 560 290 720 260 L 720 340 Q 560 370 400 340 Q 200 300 -20 330 Z" fill="#7FA3B6" stroke="' + C.ink + '" stroke-width="4"/>';
    var dg = popT(t, A.dighe - 0.3, 0.4);
    if (dg.o > 0) o += '<g opacity="' + dg.o + '" transform="translate(300,290) scale(' + dg.s + ')"><rect x="-22" y="-80" width="44" height="160" fill="' + ROC + '" stroke="' + C.ink + '" stroke-width="4"/><line x1="-22" y1="-40" x2="22" y2="-40" stroke="' + C.ink + '" stroke-width="3"/><line x1="-22" y1="0" x2="22" y2="0" stroke="' + C.ink + '" stroke-width="3"/><line x1="-22" y1="40" x2="22" y2="40" stroke="' + C.ink + '" stroke-width="3"/></g>';
    var meno = P(t, A.dighe, 1.2);
    for (var i = 0; i < 16; i++) {
      var x = (t * 110 + i * 55) % 880 - 20;
      if (x > 330 && i % 4 !== 0 && meno > ((i * 37) % 100) / 100) continue;
      var y = 290 + Math.sin(x / 70 + i) * 14, op = x > 720 ? clamp(1 - (x - 720) / 120) : 1;
      o += '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="8" fill="' + SAB2 + '" stroke="' + C.ink + '" stroke-width="2" opacity="' + op + '"/>';
    }
    // in basso: la riva che si ritira
    o += '<line x1="0" y1="490" x2="' + CW + '" y2="490" stroke="' + C.ink + '" stroke-width="3" stroke-dasharray="12 10" opacity=".4"/>';
    o += '<rect y="600" width="' + CW + '" height="300" fill="' + MARE + '"/>';
    var xs = lerp(640, 380, eo(P(t, A.ritirarsi - 0.6, 1.4)));
    o += '<path d="M -20 900 L -20 590 L ' + xs + ' 590 Q ' + (xs + 90) + ' 640 ' + (xs + 200) + ' 900 Z" fill="' + SAB + '" stroke="' + C.ink + '" stroke-width="4"/>';
    o += ombrellone(140, 590, 0.7, "#E07A5F");
    o += onde(600, t, "#fff", xs + 40, 1020);
    var fr = eo(P(t, A.ritirarsi - 0.4, 0.5));
    if (fr > 0) o += '<path d="M ' + (xs + 60) + ' 540 L ' + (xs + 200) + ' 540 M ' + (xs + 86) + ' 520 L ' + (xs + 60) + ' 540 L ' + (xs + 86) + ' 560" fill="none" stroke="' + ROSSO + '" stroke-width="8" opacity="' + fr + '"/>';
    o += popG(t, A.tevere - 0.2, 170, 180, tag("TEVERE", C.card, C.ink, 46, 18, -3), 0.35);
    o += popG(t, A.meno - 0.3, 500, 430, tag("SEMPRE MENO SABBIA", C.card, ROSSO, 44, 18, -2), 0.35);
    o += popG(t, A.ritirarsi - 0.3, 260, 780, T(0, 0, "la spiaggia si ritira", { f: "Ser", size: 48, anchor: "middle", fill: C.ink }), 0.35);
    o += QN.timbroSbatte(t, A.settanta - 0.1, "ANNI", "", "'70", C.qd);
    return o;
  };

  // ---------- 4 · 1957: scogliere fuori dall'acqua a Ponente, l'erosione va a Levante ----------
  QN.scene.prove = function (t) {
    var o = mappa(300, null, null);
    // l'erosione mangia la riva a Levante
    var er = eo(P(t, A.erosione - 0.2, 1.6));
    if (er > 0) o += '<path d="M 520 300 Q 700 ' + (300 - 70 * er) + ' 980 ' + (300 - 110 * er) + ' L 980 302 Z" fill="' + MARE + '" stroke="' + C.ink + '" stroke-width="3"/>';
    o += onde(560, t, "#E8F3F8") + onde(800, t + 0.4, "#E8F3F8");
    for (var k = 0; k < 4; k++) {
      var s = popT(t, A.scogliere2 - 0.2 + k * 0.2, 0.35);
      if (s.o > 0) o += '<g opacity="' + s.o + '" transform="translate(' + (90 + k * 100) + ',430) scale(' + s.s + ')">' + fila(-36, 36, 0, 22, 1, ROC, 1) + '</g>';
    }
    var ar = eo(P(t, A.erosione - 0.1, 1.0));
    if (ar > 0) { var xe = lerp(480, 900, ar); o += '<path d="M 480 360 L ' + xe + ' 360 M ' + (xe - 26) + ' 342 L ' + xe + ' 360 L ' + (xe - 26) + ' 378" fill="none" stroke="' + ROSSO + '" stroke-width="9"/>'; }
    o += popG(t, A.fuori - 0.2, 260, 540, tag("FUORI DALL'ACQUA", C.card, C.ink, 44, 18, -2), 0.35);
    o += popG(t, A.ponente - 0.2, 200, 200, tag("PONENTE", C.card, MARE2, 44, 18, -3), 0.35);
    o += popG(t, A.levante1 - 0.3, 640, 210, tag("LEVANTE", C.card, ROSSO, 44, 18, 3), 0.35);
    o += QN.timbroSbatte(t, A.y1957 - 0.1, "", "", "1957", C.qd);
    return o;
  };

  // ---------- 5 · IL DETTAGLIO: la spiaggia sospesa del 1990 ----------
  QN.scene.dettaglio = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.past + '"/>' + QN.retino(CW, CH, 0.06);
    var a1 = 1 - P(t, A.y1990 - 0.5, 0.3);
    if (a1 > 0) o += '<g opacity="' + a1 + '">' + popG(t, A.dett + 0.05, 490, 450, tag("IL DETTAGLIO", C.card, C.acc, 64, 28, -4), 0.35) + '</g>';
    var sz = P(t, A.y1990 - 0.4, 0.4);
    if (sz > 0) {
      var g = '<g opacity="' + sz + '"><rect width="' + CW + '" height="' + CH + '" fill="' + CIELO + '"/>';
      g += '<rect y="380" width="' + CW + '" height="520" fill="' + MARE + '"/>';
      g += '<path d="M -20 900 L -20 360 L 180 360 Q 300 420 980 820 L 980 900 Z" fill="' + SAB + '" stroke="' + C.ink + '" stroke-width="5"/>';
      // la sabbia nuova, versata dalla nave e trattenuta dalla scogliera
      var vs = eo(P(t, A.versata - 0.2, 2.4));
      if (vs > 0) {
        var xs = lerp(180, 340, vs), yb = lerp(620, 556, vs);
        g += '<path d="M 180 360 L ' + xs + ' 360 Q ' + (xs + 140) + ' 410 612 ' + yb + ' L 640 623 Q 266 403 180 360 Z" fill="' + SABN + '" stroke="' + C.ink + '" stroke-width="3"/>';
      }
      var sm = eo(P(t, A.trattenuta - 0.4, 0.6));
      if (sm > 0) g += fila(610, 700, 622, 28, 1, ROC2, sm);
      g += onde(380, t, "#fff", 200, 1020);
      g += '<rect y="382" width="' + CW + '" height="518" fill="' + MARE + '" opacity=".15"/>';
      // la nave
      var nv = P(t, A.nave - 0.6, 1.0);
      if (nv > 0) {
        var nx = lerp(1100, 800, eo(nv));
        g += '<g transform="translate(' + nx + ',380)"><path d="M -110 -10 L 110 -10 L 86 30 L -90 30 Z" fill="#B84A3A" stroke="' + C.ink + '" stroke-width="4"/><rect x="-60" y="-60" width="70" height="50" fill="#F3EEE4" stroke="' + C.ink + '" stroke-width="4"/><rect x="30" y="-46" width="16" height="36" fill="' + C.ink + '"/></g>';
        var tb = eo(P(t, A.versata - 0.3, 0.6));
        if (tb > 0) {
          var tx = lerp(nx - 100, 300, tb);
          g += '<path d="M ' + (nx - 100) + ' 372 Q ' + ((nx - 100 + tx) / 2) + ' 300 ' + tx + ' 340" fill="none" stroke="' + C.ink + '" stroke-width="9"/>';
          if (tb >= 1) for (var i = 0; i < 6; i++) { var f = ((t * 2 + i / 6) % 1); g += '<circle cx="' + (300 - f * 60) + '" cy="' + (340 + f * 14) + '" r="7" fill="' + SAB2 + '" opacity="' + (1 - f) + '"/>'; }
        }
      }
      g += '</g>';
      o += g;
      o += popG(t, A.sospesa - 0.3, 330, 130, tag("SPIAGGIA SOSPESA", C.card, MARE2, 52, 22, -3), 0.35);
      var lg = 1 - P(t, A.vede - 0.4, 0.3);
      if (lg > 0) o += '<g opacity="' + lg + '">' + popG(t, A.largo - 0.2, 560, 250, T(0, 0, "sabbia dal largo", { f: "Ser", size: 48, anchor: "middle", fill: C.ink }), 0.35) + '</g>';
      var fz = eo(P(t, A.sommersa - 0.1, 0.4));
      if (fz > 0) o += '<path d="M 500 690 Q 560 680 ' + lerp(500, 596, fz) + ' ' + lerp(690, 630, fz) + '" fill="none" stroke="' + C.ink + '" stroke-width="4" stroke-dasharray="8 6"/>';
      o += popG(t, A.sommersa - 0.3, 380, 720, T(0, 0, "scogliera sommersa", { f: "Ser", size: 44, anchor: "middle", fill: C.ink }), 0.35);
      o += popG(t, A.vede - 0.2, 560, 250, T(0, 0, "non si vede, ma lavora", { f: "Ser", size: 48, anchor: "middle", fill: MARE2 }), 0.35);
      o += QN.timbroSbatte(t, A.y1990 - 0.1, "", "", "1990", C.qd);
    }
    return o;
  };

  // ---------- 6 · OGGI: la barriera rimessa a posto, la sabbia a Levante ----------
  QN.scene.oggi = function (t) {
    var o = mappa(300, 110, 560);
    var lv = eo(P(t, A.levante2 - 0.2, 1.0)), qn = eo(P(t, A.quattro - 0.3, 1.2));
    var y2 = 300 + 26 * lv + 34 * qn;
    if (y2 > 300) o += '<path d="M 590 298 L 980 298 L 980 ' + y2 + ' Q 780 ' + (y2 + 10) + ' 590 300 Z" fill="' + SABN + '" stroke="' + C.ink + '" stroke-width="3"/>';
    o += onde(430, t, "#E8F3F8", 130, 540);
    o += fila(130, 530, 520, 26, 1, ROC2, 0.5);
    var rm = P(t, A.rimessa - 0.3, 1.2);
    if (rm > 0) {
      o += fila(130, 530, 520, 26, eo(rm), ROC, 0.95);
      var sp = P(t, A.rimessa - 0.1, 1.6);
      if (sp > 0 && sp < 1) for (var i = 0; i < 6; i++) { var x = 150 + i * 70; o += '<path d="M ' + x + ' 470 l 6 14 l 14 6 l -14 6 l -6 14 l -6 -14 l -14 -6 l 14 -6 Z" fill="#FFF3C4" stroke="' + C.ink + '" stroke-width="2" opacity="' + (1 - sp) + '"/>'; }
    }
    var a1 = 1 - P(t, A.levante2 - 0.5, 0.3);
    if (a1 > 0) o += '<g opacity="' + a1 + '">' + popG(t, A.trent - 0.2, 330, 640, tag("DOPO 30 ANNI", C.card, C.ink, 50, 22, -2), 0.35) + '</g>';
    o += popG(t, A.levante2 - 0.2, 780, 200, tag("LEVANTE", C.card, ROSSO, 46, 18, 3), 0.35);
    o += popG(t, A.progetto - 0.2, 490, 660, tag("NUOVO RIPASCIMENTO IN PROGETTO", C.card, MARE2, 38, 16, -2), 0.35);
    o += popG(t, A.quattro - 0.3, 490, 790, '<rect x="-250" y="-58" width="500" height="88" rx="20" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="4"/>' + T(0, 4, 'quasi 400.000 m<tspan font-size="34" dy="-18">3</tspan>', { f: "Ser", size: 56, anchor: "middle", fill: C.ink }), 0.35);
    return o;
  };

  // ---------- 7 · RISPOSTA ----------
  QN.scene.risposta = function (t) {
    var o = '<rect width="' + CW + '" height="430" fill="' + CIELO + '"/>';
    o += '<rect y="210" width="' + CW + '" height="220" fill="' + MARE + '"/>';
    o += '<path d="M -20 430 L -20 200 L 200 200 Q 300 250 560 340 L 980 400 L 980 430 Z" fill="' + SABN + '" stroke="' + C.ink + '" stroke-width="4"/>';
    o += fila(600, 690, 352, 22, 1, ROC2, 0.9);
    o += onde(210, t, "#fff", 220, 1020);
    o += '<rect y="212" width="' + CW + '" height="218" fill="' + MARE + '" opacity=".15"/>';
    // le onde che si rompono sopra la barriera
    for (var k = 0; k < 2; k++) {
      var f = (t * 0.6 + k * 0.5) % 1, x = lerp(900, 620, f), a = f < 0.7 ? 1 : clamp((1 - f) / 0.3);
      o += '<path d="M ' + (x - 40) + ' 212 Q ' + x + ' ' + (190 - 20 * f) + ' ' + (x + 40) + ' 212" fill="none" stroke="#fff" stroke-width="7" opacity="' + a + '"/>';
    }
    o += ombrellone(120, 200, 0.8, "#E07A5F");
    o += '<g transform="translate(220,200)"><circle cx="0" cy="-62" r="13" fill="#F2D6B3" stroke="' + C.ink + '" stroke-width="3"/><line x1="0" y1="-48" x2="0" y2="-14" stroke="' + C.ink + '" stroke-width="6"/><line x1="0" y1="-14" x2="-10" y2="0" stroke="' + C.ink + '" stroke-width="5"/><line x1="0" y1="-14" x2="10" y2="0" stroke="' + C.ink + '" stroke-width="5"/></g>';
    o += '<rect y="430" width="' + CW + '" height="470" fill="' + C.card + '" opacity=".97"/><line x1="0" y1="430" x2="' + CW + '" y2="430" stroke="' + C.ink + '" stroke-width="5"/>';
    o += popG(t, A.risp - 0.05, 490, 545, QN.marchio(0, 0, 100, { anchor: "middle", maxW: 880 }), 0.35);
    o += popG(t, A.trattiene - 0.3, 490, 665, tag("TRATTIENE LA SABBIA", C.card, MARE2, 48, 20, -2), 0.35);
    o += popG(t, A.frena - 0.2, 490, 765, tag("FRENA LE ONDE", C.card, C.ink, 48, 20, 2), 0.35);
    o += popG(t, A.vista - 0.4, 490, 852, T(0, 0, "e il mare resta in vista", { f: "Ser", size: 50, anchor: "middle", fill: C.qd }), 0.35);
    return o;
  };
})();
