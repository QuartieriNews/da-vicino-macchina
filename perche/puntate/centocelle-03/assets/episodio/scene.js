/* ==========================================================================
   "Perché senza fili?" n.3 · CENTOCELLE — il tram sotto l'Acquedotto Alessandrino
   Cartolina 980 × 900 px, t = secondi del video.
   ========================================================================== */
(function () {
  "use strict";
  var C = QN.C, A = QN.A, CW = QN.CW, CH = QN.CH;
  var clamp = QN.clamp, lerp = QN.lerp, P = QN.P, eo = QN.eo, eio = QN.eio;
  var T = QN.T, G = QN.G, popT = QN.popT, popG = QN.popG, tag = QN.tag;

  QN.periodo = function (t) {
    if (t >= A.torniamo && t < A.dett) return { testo: "226 D.C.", colore: C.qd };
    return { testo: "OGGI", colore: C.tree2 };
  };

  var SKY = "#DCE6EE", TUFO = "#C9A77E", TUFO2 = "#A8855C", PRATO = "#A9C08A", ASF = "#8F8B86", TRAM = "#6A4C8C", BATT = "#3FA05A";

  function h(i) { var x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); }

  // arcate dell'acquedotto (alzato), da x0, n archi
  function arcate(x0, y, n, w, hh, col, col2) {
    col = col || TUFO; col2 = col2 || TUFO2;
    var r = '<rect x="' + x0 + '" y="' + (y - hh - 50) + '" width="' + n * w + '" height="50" fill="' + col + '" stroke="' + C.ink + '" stroke-width="4"/>';
    for (var i = 0; i < n; i++) {
      var x = x0 + i * w;
      r += '<path d="M ' + x + ' ' + (y - hh) + ' L ' + (x + w) + ' ' + (y - hh) + ' L ' + (x + w) + ' ' + y + ' L ' + (x + w - w * 0.18) + ' ' + y + ' L ' + (x + w - w * 0.18) + ' ' + (y - hh * 0.55) + ' A ' + (w * 0.32) + ' ' + (w * 0.32) + ' 0 0 0 ' + (x + w * 0.18) + ' ' + (y - hh * 0.55) + ' L ' + (x + w * 0.18) + ' ' + y + ' L ' + x + ' ' + y + ' Z" fill="' + col + '" stroke="' + C.ink + '" stroke-width="4"/>';
      for (var k = 0; k < 4; k++) r += '<line x1="' + x + '" y1="' + (y - hh + 20 + k * 18) + '" x2="' + (x + w) + '" y2="' + (y - hh + 20 + k * 18) + '" stroke="' + col2 + '" stroke-width="2" opacity=".5"/>';
    }
    return r;
  }
  // tram moderno visto di lato
  function tramLato(x, y, s, o) {
    o = o || {};
    var r = '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')">';
    r += '<rect x="-220" y="-110" width="440" height="100" rx="24" fill="' + (o.col || TRAM) + '" stroke="' + C.ink + '" stroke-width="5"/>';
    for (var i = 0; i < 6; i++) r += '<rect x="' + (-195 + i * 66) + '" y="-94" width="50" height="40" rx="6" fill="#E7EEF2" stroke="' + C.ink + '" stroke-width="3"/>';
    r += '<circle cx="-150" cy="-8" r="16" fill="' + C.ink + '"/><circle cx="150" cy="-8" r="16" fill="' + C.ink + '"/>';
    if (o.panto) r += '<path d="M -20 -110 L 10 -150 L -10 -170 M -30 -170 L 30 -170" stroke="' + C.ink + '" stroke-width="5" fill="none"/>';
    if (o.batt) {
      var lv = o.batt;
      r += '<g transform="translate(150,-150)"><rect x="-34" y="-20" width="68" height="40" rx="6" fill="#FBF7EE" stroke="' + C.ink + '" stroke-width="4"/><rect x="34" y="-8" width="8" height="16" fill="' + C.ink + '"/><rect x="-28" y="-14" width="' + 56 * lv + '" height="28" rx="3" fill="' + BATT + '"/></g>';
    }
    return r + '</g>';
  }
  function palo(x, y, hh) {
    return '<line x1="' + x + '" y1="' + y + '" x2="' + x + '" y2="' + (y - hh) + '" stroke="#5A5F66" stroke-width="8"/><line x1="' + x + '" y1="' + (y - hh + 10) + '" x2="' + (x + 60) + '" y2="' + (y - hh + 10) + '" stroke="#5A5F66" stroke-width="5"/>';
  }
  function auto(x, y, s, col) { return QN.auto(x, y, s, col, 0); }

  // la scena di strada: viale, acquedotto, tram, pali fino a un certo punto
  function strada(t, o) {
    o = o || {};
    var ep = !!o.epoca;
    var s = '<rect width="' + CW + '" height="' + CH + '" fill="' + (ep ? "#EADFC8" : SKY) + '"/><rect y="690" width="' + CW + '" height="210" fill="' + (ep ? "#C8B892" : PRATO) + '"/>';
    if (!ep) s += '<rect y="720" width="' + CW + '" height="60" fill="' + ASF + '"/>';
    s += arcate(460, 720, 5, 104, 330, ep ? "#D4B58C" : TUFO, ep ? "#B69468" : TUFO2);
    if (o.binari) s += '<line x1="0" y1="800" x2="' + CW + '" y2="800" stroke="' + C.ink + '" stroke-width="6"/><line x1="0" y1="820" x2="' + CW + '" y2="820" stroke="' + C.ink + '" stroke-width="6"/>';
    if (o.pali) {
      for (var i = 0; i < 3; i++) s += palo(40 + i * 140, 790, 260);
      var wEnd = o.fineFili || 420;
      s += '<line x1="40" y1="550" x2="' + wEnd + '" y2="550" stroke="' + C.ink + '" stroke-width="3"/>';
    }
    return s;
  }

  // ---------- 1 · GANCIO ----------
  QN.scene.gancio = function (t) {
    var o = strada(t, { binari: true, pali: true, fineFili: 400 });
    var tr = (t * 0.06) % 1;
    var tx = lerp(-260, 1240, tr);
    o += tramLato(tx, 810, 0.95, { panto: tx < 420, batt: tx > 420 ? 1 - clamp((tx - 420) / 900) * 0.4 : 0 });
    var q = popT(t, A.fili1 - 0.2, 0.4);
    if (q.o > 0) o += '<g opacity="' + q.o + '" transform="translate(720,450) scale(' + q.s + ')"><circle r="54" fill="' + C.card + '" stroke="' + C.acc + '" stroke-width="7"/>' + T(0, 24, "?", { size: 76, anchor: "middle", fill: C.acc }) + '</g>';
    var l1 = popT(t, -1, 0.35), l2 = popT(t, A.tram1 - 0.15, 0.35), l3 = popT(t, A.fili1 - 0.6, 0.4);
    var th = lerp(lerp(118, 200, eo(P(t, A.tram1 - 0.2, 0.3))), 300, eo(P(t, A.fili1 - 0.62, 0.3)));
    o += '<g transform="translate(40,40) rotate(-2)">' +
      '<rect width="900" height="' + th + '" rx="26" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5" opacity="' + l1.o + '"/>' +
      G(T(36, 88, "PERCHÉ A CENTOCELLE", { size: 64 }), "", l1.o) +
      G(T(36, 172, "IL TRAM SOTTO L'ACQUEDOTTO", { size: 60 }), "", l2.o) +
      G(T(36, 268, 'passerà senza fili<tspan fill="' + C.acc + '">?</tspan>', { f: "Ser", size: 86, fill: C.q }), "", l3.o) + "</g>";
    return o;
  };

  // ---------- 2 · LUOGO: la mappa della tranvia ----------
  QN.scene.luogo = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="#EEF0E2"/>';
    for (var i = 0; i < 18; i++) { var bx = 30 + (i % 6) * 160 + h(i) * 40, by = 60 + Math.floor(i / 6) * 280 + h(i + 5) * 60; o += '<rect x="' + bx + '" y="' + by + '" width="' + (80 + h(i + 2) * 50) + '" height="' + (60 + h(i + 9) * 50) + '" rx="8" fill="#DCDDC8"/>'; }
    var LIN = "M 560 90 C 540 260 520 420 500 520 C 480 640 470 740 440 830";
    o += '<path d="' + LIN + '" fill="none" stroke="' + ASF + '" stroke-width="40" stroke-linecap="round"/>';
    var dr = eo(P(t, A.otto - 0.6, 1.4));
    o += '<path d="' + LIN + '" fill="none" stroke="' + TRAM + '" stroke-width="14" stroke-linecap="round" stroke-dasharray="800" stroke-dashoffset="' + 800 * (1 - dr) + '"/>';
    // l'acquedotto che attraversa
    var aq = eo(P(t, A.alessandrino - 0.5, 0.8));
    o += '<path d="M 120 380 L ' + lerp(120, 900, aq) + ' ' + lerp(380, 620, aq) + '" fill="none" stroke="' + TUFO + '" stroke-width="26" stroke-dasharray="20 8"/>';
    // cantieri
    var ca = P(t, A.cantieri - 0.2, 0.6);
    for (i = 0; i < 6; i++) { var q = clamp(ca * 6 - i); if (q > 0) { var p = 0.15 + i * 0.13, x = lerp(560, 440, p), y = lerp(90, 830, p); o += '<g opacity="' + q + '" transform="translate(' + (x + 40) + ',' + y + ')"><path d="M 0 -26 L 14 10 L -14 10 Z" fill="#E8833A" stroke="' + C.ink + '" stroke-width="3"/><rect x="-10" y="-8" width="20" height="5" fill="#FBF7EE"/></g>'; } }
    o += popG(t, A.mammolo1 - 0.2, 760, 100, tag("PONTE MAMMOLO", C.ink, C.card, 34, 14, 0), 0.35);
    o += popG(t, A.subaugusta - 0.2, 260, 840, tag("SUBAUGUSTA", C.ink, C.card, 34, 14, 0), 0.35);
    o += popG(t, A.viale - 0.1, 250, 200, tag("VIALE TOGLIATTI", C.card, C.q, 40, 18, -3), 0.35);
    o += popG(t, A.alessandrino - 0.2, 720, 720, tag("ACQUEDOTTO ALESSANDRINO", C.card, TUFO2, 32, 14, 3), 0.35);
    o += popG(t, A.otto - 0.1, 760, 420, tag("8 KM", C.card, TRAM, 60, 24, 4), 0.35);
    return o;
  };

  // ---------- 3 · 226 d.C.: l'acquedotto di Alessandro Severo ----------
  QN.scene.storia = function (t) {
    var o = QN.sfondoEpoca(t);
    var k = popT(t, A.anno - 0.25, 0.4), kf = 1 - P(t, A.imperatore - 0.2, 0.35);
    if (k.o > 0 && kf > 0) o += '<g opacity="' + k.o * kf + '" transform="translate(490,380) rotate(-4) scale(' + k.s + ')"><rect x="-260" y="-130" width="520" height="240" rx="26" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="6"/>' + T(0, 40, "226", { size: 170, anchor: "middle", fill: C.qd, ls: 8 }) + T(0, 92, "dopo Cristo", { f: "Ser", size: 40, anchor: "middle", fill: "#6E5940" }) + '</g>';
    var b = P(t, A.imperatore - 0.3, 0.4);
    if (b > 0) {
      var cost = eo(P(t, A.imperatore, 1.8)), n = Math.max(1, Math.round(cost * 7));
      var s = '<rect y="720" width="' + CW + '" height="180" fill="#C8B892"/>' + arcate(80, 720, n, 118, 330, "#D4B58C", "#B69468");
      o += '<g opacity="' + b + '">' + s + '</g>';
      o += popG(t, A.imperatore - 0.1, 490, 130, tag("ALESSANDRO SEVERO", C.card, "#6E5940", 50, 22, -2), 0.35);
      var m = popT(t, A.mille - 0.3, 0.45);
      if (m.o > 0) o += '<g opacity="' + m.o + '" transform="translate(760,250) rotate(5) scale(' + m.s + ')"><circle r="100" fill="' + C.card + '" stroke="' + C.acc + '" stroke-width="7"/>' + T(0, 12, "1800", { size: 64, anchor: "middle", fill: C.acc }) + T(0, 52, "anni dopo", { f: "Ser", size: 32, anchor: "middle", fill: C.acc }) + '</g>';
      var tf = P(t, A.traffico - 0.6, 0.6);
      if (tf > 0) for (var i = 0; i < 4; i++) { var ph = (t * 0.14 + i * 0.25) % 1; o += '<g opacity="' + tf + '">' + auto(lerp(-80, 1060, ph), 860, 1.1, ["#5B6B7A", "#7A4E4E", "#C9A14A", "#4A6B4A"][i]) + '</g>'; }
    }
    return o;
  };

  // ---------- 4 · IL DETTAGLIO: vibrazioni e batterie ----------
  QN.scene.dettaglio = function (t) {
    var cut = A.tram2 - 0.9;
    var o = "";
    var fa = 1 - P(t, cut, 0.35);
    if (fa > 0) {
      var a = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.card + '"/>' + QN.retino(CW, CH, 0.05);
      var a1 = 1 - P(t, A.binari - 0.3, 0.3);
      if (a1 > 0) a += '<g opacity="' + a1 + '">' + popG(t, A.dett + 0.05, 490, 450, tag("IL DETTAGLIO", C.card, C.acc, 64, 28, -4), 0.35) + '</g>';
      var sz = eo(P(t, A.binari - 0.3, 0.6));
      if (sz > 0) {
        // sezione: binari, strato che assorbe, terreno, e l'arco accanto
        a += '<g opacity="' + sz + '"><rect x="60" y="560" width="620" height="240" fill="#C9B48A" stroke="' + C.ink + '" stroke-width="4"/>';
        var ab = eo(P(t, A.vibrazioni - 0.4, 0.6));
        a += '<rect x="60" y="470" width="620" height="90" fill="' + (ab > 0 ? "#E8C14A" : "#C9B48A") + '" opacity="' + (0.3 + 0.7 * ab) + '" stroke="' + C.ink + '" stroke-width="4"/>';
        a += '<rect x="60" y="420" width="620" height="50" fill="#9AA3A8" stroke="' + C.ink + '" stroke-width="4"/><rect x="150" y="400" width="40" height="20" fill="' + C.ink + '"/><rect x="540" y="400" width="40" height="20" fill="' + C.ink + '"/>';
        // onde: forti sopra, smorzate sotto
        var amp1 = 14, amp2 = lerp(14, 1.5, ab);
        var w1 = "M 60 380", w2 = "M 60 640";
        for (var x = 60; x <= 680; x += 20) { w1 += " L " + x + " " + (380 + Math.sin(x * 0.08 + t * 8) * amp1); w2 += " L " + x + " " + (640 + Math.sin(x * 0.08 + t * 8) * amp2); }
        a += '<path d="' + w1 + '" fill="none" stroke="' + C.acc + '" stroke-width="5"/><path d="' + w2 + '" fill="none" stroke="' + C.acc + '" stroke-width="5" opacity=".8"/>';
        a += arcate(720, 800, 2, 110, 330) + '</g>';
      }
      a += popG(t, A.binari - 0.1, 370, 220, tag("SOTTO I BINARI", C.card, C.ink, 46, 20, -2), 0.35);
      a += popG(t, A.vibrazioni - 0.2, 370, 860, tag("ASSORBE LE VIBRAZIONI", C.card, "#B8861A", 40, 18, 2), 0.35);
      o += '<g opacity="' + fa + '">' + a + '</g>';
    }
    var fb = P(t, cut, 0.35);
    if (fb > 0) {
      var b = strada(t, { binari: true, pali: true, fineFili: 420 });
      var mv = P(t, A.tram2 - 0.6, A.capolinea + 1.0 - A.tram2);
      var tx = lerp(120, 1000, eio(mv));
      var lv = tx > 420 ? lerp(1, 0.55, clamp((tx - 420) / 580)) : 1;
      b += tramLato(tx, 810, 0.95, { panto: tx < 420, batt: lv });
      var x2 = eo(P(t, A.testa - 0.3, 0.4));
      if (x2 > 0) b += '<g opacity="' + x2 + '"><line x1="440" y1="540" x2="960" y2="540" stroke="' + C.acc + '" stroke-width="4" stroke-dasharray="14 10"/><path d="M 680 500 L 720 580 M 720 500 L 680 580" stroke="' + C.acc + '" stroke-width="10" stroke-linecap="round"/></g>';
      b += popG(t, A.testa - 0.1, 700, 160, tag("NIENTE FILI", C.card, C.acc, 54, 22, 3), 0.35);
      b += popG(t, A.batterie - 0.2, 280, 160, tag("A BATTERIA", C.card, BATT, 54, 22, -3), 0.35);
      b += popG(t, A.ricaricano - 0.2, 240, 300, T(0, 0, "si ricarica coi fili", { f: "Ser", size: 44, fill: C.qd, anchor: "middle" }), 0.35);
      b += popG(t, A.capolinea - 0.2, 240, 360, T(0, 0, "e ai capolinea", { f: "Ser", size: 44, fill: C.qd, anchor: "middle" }), 0.35);
      o += '<g opacity="' + fb + '">' + b + '</g>';
    }
    return o;
  };

  // ---------- 5 · OGGI: i tempi ----------
  QN.scene.oggi = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.card + '"/>' + QN.retino(CW, CH, 0.05);
    // linea con la prima tratta
    o += '<line x1="120" y1="200" x2="860" y2="200" stroke="' + ASF + '" stroke-width="26" stroke-linecap="round"/>';
    var pt = eo(P(t, A.prima - 0.3, 0.8));
    o += '<line x1="120" y1="200" x2="' + lerp(120, 360, pt) + '" y2="200" stroke="' + TRAM + '" stroke-width="26" stroke-linecap="round"/>';
    o += T(120, 150, "Ponte Mammolo", { f: "Ser", size: 38, anchor: "start", fill: C.ink }) + T(860, 150, "Subaugusta", { f: "Ser", size: 38, anchor: "end", fill: C.ink });
    o += popG(t, A.prima - 0.1, 240, 270, tag("PRIMA TRATTA", C.card, TRAM, 36, 14, -2), 0.35);
    var R = [[A.dicembre, "DICEMBRE 2026", "prevista: fine lavori prima tratta"], [A.primavera, "PRIMAVERA 2027", "previsti i primi passeggeri"], [A.anno2027, "FINE 2027", "prevista la linea intera"]];
    R.forEach(function (r, i) {
      var q = popT(t, r[0] - 0.35, 0.4);
      if (q.o <= 0) return;
      var y = 400 + i * 160;
      o += '<g opacity="' + q.o + '" transform="translate(490,' + y + ') scale(' + q.s + ')"><rect x="-360" y="-60" width="720" height="120" rx="20" fill="#FBF7EE" stroke="' + C.ink + '" stroke-width="5"/><circle cx="-300" cy="0" r="26" fill="' + (i === 2 ? C.acc : TRAM) + '"/>' + T(-250, -8, r[1], { size: 44, anchor: "start", fill: C.ink, ls: 2 }) + T(-250, 38, r[2], { f: "Ser", size: 36, anchor: "start", fill: C.qd }) + '</g>';
    });
    return o;
  };

  // ---------- 6 · RISPOSTA ----------
  QN.scene.risposta = function (t) {
    var o = '<rect width="' + CW + '" height="430" fill="' + SKY + '"/><rect y="330" width="' + CW + '" height="100" fill="' + PRATO + '"/>';
    // a sinistra i pali con i fili, a destra le arcate senza
    o += palo(80, 380, 260) + palo(260, 380, 260) + '<line x1="80" y1="140" x2="460" y2="140" stroke="' + C.ink + '" stroke-width="3"/>';
    o += arcate(560, 380, 3, 120, 250);
    var ph = (t * 0.1) % 1;
    o += tramLato(lerp(140, 900, ph), 400, 0.55, { panto: lerp(140, 900, ph) < 470, batt: lerp(140, 900, ph) > 470 ? 0.8 : 0 });
    o += '<line x1="490" y1="0" x2="490" y2="430" stroke="' + C.ink + '" stroke-width="5" stroke-dasharray="12 10" opacity=".5"/>';
    o += '<rect y="430" width="' + CW + '" height="470" fill="' + C.card + '" opacity=".97"/><line x1="0" y1="430" x2="' + CW + '" y2="430" stroke="' + C.ink + '" stroke-width="5"/>';
    o += popG(t, A.risp - 0.05, 490, 545, QN.marchio(0, 0, 100, { anchor: "middle", maxW: 880 }), 0.35);
    o += popG(t, A.delicati - 0.35, 490, 650, T(0, 0, "nei punti più delicati", { f: "Ser", size: 66, fill: C.qd, anchor: "middle" }), 0.35);
    o += popG(t, A.monumento - 0.3, 490, 752, T(0, 0, "UN MONUMENTO DI 1800 ANNI", { size: 58, anchor: "middle", ls: 1 }), 0.35);
    o += popG(t, A.fili3 - 0.3, 490, 850, T(0, 0, "i fili non si mettono", { f: "Ser", size: 62, fill: C.q, anchor: "middle" }), 0.35);
    return o;
  };
})();
