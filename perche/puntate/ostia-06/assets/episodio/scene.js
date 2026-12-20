/* ==========================================================================
   "Perché adesso?" n.6 · OSTIA — i pini tagliati e la cocciniglia tartaruga
   Cartolina 980 × 900 px, t = secondi del video.
   ========================================================================== */
(function () {
  "use strict";
  var C = QN.C, A = QN.A, CW = QN.CW, CH = QN.CH;
  var clamp = QN.clamp, lerp = QN.lerp, P = QN.P, eo = QN.eo;
  var T = QN.T, G = QN.G, popT = QN.popT, popG = QN.popG, tag = QN.tag;

  QN.periodo = function (t) {
    if (t >= A.torniamo && t < A.dett) return { testo: "2018", colore: C.qd };
    if (t >= A.dett && t < A.fino) return { testo: "DAL 2021", colore: C.qd };
    if (t >= A.fino && t < A.risp) return { testo: "2025", colore: C.qd };
    return { testo: "OGGI", colore: C.tree2 };
  };

  var SKY = "#D7E6EC", PRATO = "#C9D79A", PRATO2 = "#B2C47E", STRADA = "#B9B4AA", PINO = "#4E7A39", PINO2 = "#3D6430", SECCO = "#A0743E", NERO = "#2E2B26";
  var FUSTO = "#8A6A4E", LEGNO = "#C9A271", LEGNO2 = "#A27C4E", INS = "#8B5A2B", INS2 = "#5E3B1A", LIQ = "#7FC4D8";

  function h(i) { var x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); }
  function hex(c) { return [parseInt(c.substr(1, 2), 16), parseInt(c.substr(3, 2), 16), parseInt(c.substr(5, 2), 16)]; }
  function mix(a, b, k) {
    var x = hex(a), y = hex(b), r = [];
    for (var i = 0; i < 3; i++) r.push(Math.round(lerp(x[i], y[i], clamp(k))));
    return "rgb(" + r.join(",") + ")";
  }
  // pino domestico; secco: 0 verde → 1 secco
  function pino(x, y, s, secco, rot) {
    var c1 = mix(PINO, SECCO, secco || 0), c2 = mix(PINO2, "#7E5A30", secco || 0);
    return '<g transform="translate(' + x + ',' + y + ') rotate(' + (rot || 0) + ') scale(' + s + ')">' +
      '<path d="M -8 0 Q -14 -110 4 -210 L 16 -210 Q 6 -110 10 0 Z" fill="' + FUSTO + '" stroke="' + C.ink + '" stroke-width="3"/>' +
      '<ellipse cx="0" cy="-232" rx="130" ry="46" fill="' + c1 + '" stroke="' + C.ink + '" stroke-width="3"/>' +
      '<ellipse cx="-50" cy="-250" rx="70" ry="28" fill="' + c2 + '" opacity=".7"/></g>';
  }
  function ceppo(x, y, s) {
    return '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')">' +
      '<path d="M -26 0 L -22 -40 L 22 -40 L 26 0 Z" fill="' + FUSTO + '" stroke="' + C.ink + '" stroke-width="4"/>' +
      '<ellipse cx="0" cy="-40" rx="23" ry="9" fill="' + LEGNO + '" stroke="' + C.ink + '" stroke-width="3"/>' +
      '<ellipse cx="0" cy="-40" rx="13" ry="5" fill="none" stroke="' + LEGNO2 + '" stroke-width="2"/><ellipse cx="0" cy="-40" rx="5" ry="2" fill="' + LEGNO2 + '"/></g>';
  }
  // la cocciniglia: un piccolo guscio a placche
  function cocciniglia(x, y, s) {
    var r = '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')">';
    for (var i = 0; i < 3; i++) r += '<path d="M ' + (-50 + i * 40) + ' 30 l -14 22 M ' + (-40 + i * 40) + ' 30 l 10 22" stroke="' + C.ink + '" stroke-width="4" stroke-linecap="round"/>';
    r += '<ellipse cx="0" cy="0" rx="90" ry="62" fill="' + INS + '" stroke="' + C.ink + '" stroke-width="5"/>';
    r += '<path d="M -30 -40 L 30 -40 L 52 0 L 30 40 L -30 40 L -52 0 Z" fill="' + INS2 + '" opacity=".55" stroke="' + C.ink + '" stroke-width="3"/>';
    r += '<path d="M -30 -40 L -64 -32 M 30 -40 L 64 -32 M -52 0 L -88 0 M 52 0 L 88 0 M -30 40 L -64 34 M 30 40 L 64 34 M 0 -40 L 0 -60 M 0 40 L 0 60" stroke="' + C.ink + '" stroke-width="3"/>';
    r += '<ellipse cx="-24" cy="-24" rx="20" ry="9" fill="#fff" opacity=".25"/>';
    return r + '</g>';
  }
  // ramo di pino con gli aghi che anneriscono
  function ramo(x, y, s, nero) {
    var c = mix("#5E8F3E", NERO, nero);
    var r = '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')"><path d="M -300 40 Q 0 -10 300 -40" fill="none" stroke="' + FUSTO + '" stroke-width="16" stroke-linecap="round"/>';
    for (var i = 0; i < 22; i++) {
      var px = -280 + i * 26, py = 40 - (px + 300) * 0.13 + Math.pow((px + 0) / 300, 2) * -5;
      r += '<path d="M ' + px + ' ' + py + ' l ' + (-10 + h(i) * 6) + ' -60 M ' + px + ' ' + py + ' l ' + (14 + h(i + 3) * 6) + ' -56 M ' + px + ' ' + py + ' l -6 58 M ' + px + ' ' + py + ' l 14 54" stroke="' + c + '" stroke-width="5" stroke-linecap="round"/>';
    }
    return r + '</g>';
  }
  function strada(t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + SKY + '"/>';
    o += '<rect y="620" width="' + CW + '" height="280" fill="' + PRATO + '"/><path d="M 0 720 L 980 700 L 980 820 L 0 840 Z" fill="' + STRADA + '"/>';
    o += '<path d="M 40 770 L 140 768 M 260 766 L 360 764 M 480 762 L 580 760 M 700 758 L 800 756" stroke="#F4F0E6" stroke-width="6"/>';
    return o;
  }

  // ---------- 1 · GANCIO ----------
  QN.scene.gancio = function (t) {
    var o = strada(t);
    var xs = [100, 270, 440, 610, 780, 920];
    xs.forEach(function (x, i) {
      if (i === 3) { o += ceppo(x, 690, 1.2); return; }
      o += pino(x, 690, 0.9 + h(i) * 0.15, 0);
    });
    var l1 = popT(t, -1, 0.35), l2 = popT(t, A.tagliano - 0.4, 0.35), l3 = popT(t, A.pini1 - 0.5, 0.4);
    var th = lerp(lerp(118, 200, eo(P(t, A.tagliano - 0.45, 0.3))), 300, eo(P(t, A.pini1 - 0.52, 0.3)));
    o += '<g transform="translate(40,120) rotate(-2)">' +
      '<rect width="900" height="' + th + '" rx="26" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5" opacity="' + l1.o + '"/>' +
      G(T(36, 88, "PERCHÉ A OSTIA", { size: 64 }), "", l1.o) +
      G(T(36, 172, "SI TAGLIANO", { size: 64 }), "", l2.o) +
      G(T(36, 268, 'così tanti pini<tspan fill="' + C.acc + '">?</tspan>', { f: "Ser", size: 64, fill: PINO2 }), "", l3.o) + "</g>";
    return o;
  };

  // ---------- 2 · LUOGO: la città dei pini, e i ceppi ----------
  QN.scene.luogo = function (t) {
    var o = strada(t);
    var xs = [100, 270, 440, 610, 780, 920];
    var cp = P(t, A.spesso - 0.2, 0.6);
    xs.forEach(function (x, i) {
      var p = popT(t, A.siamo - 0.3 + i * 0.12, 0.4);
      if (p.o <= 0) return;
      if (i === 2 || i === 4) {
        if (cp < 1) o += '<g opacity="' + (p.o * (1 - cp)) + '">' + pino(x, 690, (0.95 + h(i) * 0.15) * p.s, 0) + '</g>';
        if (cp > 0) o += '<g opacity="' + cp + '">' + ceppo(x, 690, 1.2) + '</g>';
      } else o += '<g opacity="' + p.o + '">' + pino(x, 690, (0.95 + h(i) * 0.15) * p.s, 0) + '</g>';
    });
    var a1 = 1 - P(t, A.pescatori - 0.4, 0.3);
    if (a1 > 0) o += '<g opacity="' + a1 + '">' + popG(t, A.siamo + 0.1, 490, 150, tag("OSTIA", C.card, C.q, 60, 30, -3), 0.35) + '</g>';
    var a2 = 1 - P(t, A.spesso - 0.4, 0.3);
    if (a2 > 0) {
      o += '<g opacity="' + a2 + '">' + popG(t, A.citta - 0.2, 490, 260, T(0, 0, "la città dei pini", { f: "Ser", size: 58, anchor: "middle", fill: C.qd }), 0.35);
      var nomi = [["VIA DEI PESCATORI", A.pescatori, A.parchi], ["NEI PARCHI", A.parchi, A.pineta], ["NELLA PINETA", A.pineta, A.spesso]];
      nomi.forEach(function (n, i) {
        var v = 1 - P(t, n[2] - 0.3, 0.25);
        if (v > 0) o += '<g opacity="' + v + '">' + popG(t, n[1] - 0.2, 490, 150, tag(n[0], C.card, PINO2, 52, 34, i % 2 ? 3 : -3), 0.3) + '</g>';
      });
      o += '</g>';
    }
    o += popG(t, A.ceppo - 0.3, 490, 200, tag("RESTA UN CEPPO", C.card, C.acc, 60, 36, -3), 0.35);
    // cerchi sui ceppi
    var cc = P(t, A.ceppo - 0.1, 0.35);
    if (cc > 0) [440, 780].forEach(function (x) { o += '<circle cx="' + x + '" cy="660" r="' + lerp(110, 60, eo(cc)) + '" fill="none" stroke="' + C.acc + '" stroke-width="7" opacity="' + cc + '"/>'; });
    return o;
  };

  // ---------- 3 · 2018: l'insetto dal Nord America ----------
  QN.scene.storia = function (t) {
    var o = QN.sfondoEpoca(t, false);
    o += QN.timbroSbatte(t, A.y2018 - 0.1, "", "", "2018", C.qd);
    // fase A: dal Nord America a Roma
    var fa = 1 - P(t, A.cocciniglia - 0.5, 0.3);
    if (fa > 0) {
      var g = '<path d="M 0 560 Q 160 500 250 580 Q 300 650 240 900 L 0 900 Z" fill="#E7DDB8" stroke="' + C.ink + '" stroke-width="4"/>';
      g += '<path d="M 980 520 Q 800 520 760 610 Q 720 740 800 900 L 980 900 Z" fill="#E7DDB8" stroke="' + C.ink + '" stroke-width="4"/>';
      var ar = P(t, A.insetto - 0.2, 1.4);
      g += '<path d="M 160 600 Q 490 330 840 590" fill="none" stroke="' + C.ink + '" stroke-width="5" stroke-dasharray="18 14" opacity="' + clamp(P(t, A.roma - 0.3, 0.3)) + '"/>';
      if (ar > 0) g += cocciniglia(lerp(160, 840, eo(ar)), 590 - Math.sin(eo(ar) * Math.PI) * 140 - eo(ar) * 10 - 40, 0.35);
      g += popG(t, A.roma - 0.2, 810, 740, tag("ROMA SUD-EST", C.card, C.acc, 44, 34, 3), 0.35);
      g += popG(t, A.america - 0.4, 210, 740, tag("NORD AMERICA", C.card, C.q, 44, 34, -3), 0.35);
      o += '<g opacity="' + fa + '">' + g + '</g>';
    }
    // fase B: la cocciniglia ingrandita
    var fb = P(t, A.cocciniglia - 0.4, 0.3) * (1 - P(t, A.succhia - 0.5, 0.3));
    if (fb > 0) {
      var c = popT(t, A.cocciniglia - 0.3, 0.45);
      var g2 = '<g transform="translate(490,500) scale(' + (c.s * 2.0) + ')">' + cocciniglia(0, 0, 1) + '</g>';
      var gu = P(t, A.guscio - 0.1, 0.4) * (1 - P(t, A.guscio + 0.9, 0.3));
      if (gu > 0) g2 += '<ellipse cx="490" cy="500" rx="' + lerp(260, 200, eo(gu)) + '" ry="' + lerp(180, 140, eo(gu)) + '" fill="none" stroke="' + C.acc + '" stroke-width="7" opacity="' + gu + '"/>';
      g2 += popG(t, A.cocciniglia - 0.1, 430, 260, tag("COCCINIGLIA TARTARUGA", C.card, INS2, 48, 44, -3), 0.35);
      var mm = popT(t, A.millimetri - 0.4, 0.35);
      if (mm.o > 0) g2 += '<g opacity="' + mm.o + '">' + T(490, 790, "poco più di 4 mm", { f: "Ser", size: 56, anchor: "middle", fill: C.qd }) + '</g>';
      o += '<g opacity="' + fb + '">' + g2 + '</g>';
    }
    // fase C: il ramo che annerisce, l'albero che si secca
    var fc = P(t, A.succhia - 0.5, 0.3);
    if (fc > 0) {
      var nero = eo(P(t, A.neri - 0.3, 0.8));
      var sc = P(t, A.secca - 0.6, 0.4);
      var g3 = "";
      if (sc < 1) {
        g3 += '<g opacity="' + (1 - sc) + '">' + ramo(490, 520, 1.25, nero);
        var lf = P(t, A.linfa - 0.2, 1.2);
        for (var i = 0; i < 5; i++) {
          var gx = 260 + i * 120, u = ((gx - 490) / 1.25 + 300) / 600;
          var gy = 520 + 1.25 * ((1 - u) * (1 - u) * 40 - 20 * (1 - u) * u - 40 * u * u);
          g3 += cocciniglia(gx, gy - 14, 0.22);
          // gocce di linfa che salgono verso la cocciniglia
          if (lf > 0 && lf < 1) { var k = (lf * 2 + i * 0.2) % 1; g3 += '<circle cx="' + (gx + 22) + '" cy="' + lerp(gy + 60, gy, k) + '" r="8" fill="#E8C23A" stroke="' + C.ink + '" stroke-width="2" opacity="' + (1 - k) + '"/>'; }
        }
        g3 += '</g>';
      }
      if (sc > 0) g3 += '<g opacity="' + sc + '">' + pino(490, 880, 1.8, eo(P(t, A.secca - 0.3, 0.6))) + '</g>';
      o += '<g opacity="' + fc + '">' + g3 + '</g>';
      var tx1 = 1 - P(t, A.neri - 0.45, 0.25);
      if (tx1 > 0) o += '<g opacity="' + tx1 + '">' + popG(t, A.succhia - 0.2, 430, 240, tag("SUCCHIA LA LINFA", C.card, INS2, 52, 36, -3), 0.35) + '</g>';
      var tx2 = 1 - P(t, A.secca - 0.45, 0.25);
      if (tx2 > 0) o += '<g opacity="' + tx2 + '">' + popG(t, A.neri - 0.2, 430, 240, tag("RAMI NERI", C.card, NERO, 56, 34, 2), 0.35) + '</g>';
      o += popG(t, A.secca - 0.2, 430, 240, tag("L'ALBERO SI SECCA", C.card, C.acc, 52, 40, -3), 0.35);
    }
    return o;
  };

  // flebo: sacca appesa all'asta, tubo nel tronco
  function flebo(x, y, s, flusso, t) {
    var r = '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')">';
    r += '<path d="M 0 0 L 0 -360 M -40 -360 L 40 -360" stroke="' + C.ink + '" stroke-width="6" stroke-linecap="round"/>';
    r += '<path d="M -36 -350 L 36 -350 L 40 -230 Q 0 -210 -40 -230 Z" fill="#EAF6F9" stroke="' + C.ink + '" stroke-width="4"/>';
    r += '<path d="M -38 ' + (-300 + 40 * (1 - flusso)) + ' L 38 ' + (-300 + 40 * (1 - flusso)) + ' L 40 -230 Q 0 -210 -40 -230 Z" fill="' + LIQ + '"/>';
    r += '<path d="M 0 -218 Q 30 -120 150 -140" fill="none" stroke="' + C.ink + '" stroke-width="5"/>';
    if (flusso > 0) r += '<path d="M 0 -218 Q 30 -120 150 -140" fill="none" stroke="' + LIQ + '" stroke-width="3" stroke-dasharray="10 12" stroke-dashoffset="' + (-t * 60) + '"/>';
    return r + '</g>';
  }

  // ---------- 4 · IL DETTAGLIO: la flebo per i pini, da ripetere ----------
  QN.scene.dettaglio = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.past + '"/>' + QN.retino(CW, CH, 0.06);
    var a1 = 1 - P(t, A.curare - 0.6, 0.3);
    if (a1 > 0) o += '<g opacity="' + a1 + '">' + popG(t, A.dett + 0.05, 490, 450, tag("IL DETTAGLIO", C.card, C.acc, 64, 28, -4), 0.35) + '</g>';
    var tr = P(t, A.curare - 0.5, 0.4);
    if (tr > 0) {
      var g = '<g opacity="' + tr + '">';
      g += '<path d="M 560 900 Q 580 500 600 120 L 700 120 Q 720 500 760 900 Z" fill="' + FUSTO + '" stroke="' + C.ink + '" stroke-width="5"/>';
      for (var i = 0; i < 6; i++) g += '<path d="M ' + (590 + i * 26) + ' ' + (160 + h(i) * 80) + ' q ' + (h(i + 2) * 12 - 6) + ' 220 0 ' + (360 + h(i + 4) * 200) + '" fill="none" stroke="#6E523A" stroke-width="4" opacity=".7"/>';
      g += '</g>';
      o += g;
      var fl = popT(t, A.flebo - 0.3, 0.45);
      var flv = fl.o * (1 - P(t, A.ripetuto - 0.5, 0.3));
      if (flv > 0) o += '<g opacity="' + flv + '">' + flebo(430, 800, fl.s, eo(P(t, A.insetticida - 0.1, 1.5)), t) + '</g>';
      // il foro nel tronco
      var fo = P(t, A.tronco - 0.2, 0.3);
      if (fo > 0) o += '<circle cx="582" cy="660" r="12" fill="#3A2A1F" opacity="' + fo + '"/>';
    }
    var f1 = 1 - P(t, A.ripetuto - 0.5, 0.3);
    if (f1 > 0) o += '<g opacity="' + f1 + '">' +
      popG(t, A.insetticida - 0.2, 310, 190, tag("INSETTICIDA NEL TRONCO", C.card, C.q, 40, 46, -3), 0.35) +
      popG(t, A.parco1 - 0.2, 300, 300, T(0, 0, "a Ostia antica", { f: "Ser", size: 54, anchor: "middle", fill: C.qd }), 0.35) + '</g>';
    if (f1 > 0) o += '<g opacity="' + f1 + '">' + QN.timbroSbatte(t, A.y2021 - 0.1, "DAL", "", "2021", C.qd) + '</g>';
    // va ripetuto: le frecce del giro; Italia Nostra
    var rp = popT(t, A.ripetuto - 0.3, 0.4);
    if (rp.o > 0) o += '<g opacity="' + rp.o + '" transform="translate(300,520) scale(' + rp.s + ')"><path d="M -70 0 A 70 70 0 1 1 0 70" fill="none" stroke="' + C.q + '" stroke-width="14" stroke-linecap="round"/><path d="M -100 -14 L -70 22 L -40 -14 Z" fill="' + C.q + '"/></g>';
    o += popG(t, A.ripetuto - 0.15, 300, 190, tag("VA RIPETUTO", C.card, C.q, 52, 34, -3), 0.35);
    o += popG(t, A.italia - 0.2, 300, 700, tag("ITALIA NOSTRA", C.card, C.ink, 48, 34, 2), 0.35);
    o += popG(t, A.denuncia + 0.1, 300, 800, T(0, 0, "«spesso non succede»", { f: "Ser", size: 46, anchor: "middle", fill: C.acc }), 0.35);
    return o;
  };

  // ---------- 5 · AGOSTO 2025: il parco X Giugno, 14 pini giù ----------
  QN.scene.oggi = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + SKY + '"/><rect y="560" width="' + CW + '" height="340" fill="' + PRATO + '"/>';
    o += '<path d="M 0 600 Q 300 570 620 610 T 980 590 L 980 900 L 0 900 Z" fill="' + PRATO2 + '" opacity=".6"/>';
    o += QN.timbroSbatte(t, A.y2025 - 0.1, "", "AGO", "2025", C.acc);
    for (var i = 0; i < 14; i++) {
      var row = i < 7 ? 0 : 1, col = i % 7;
      var x = 90 + col * 133 + row * 60, y = row ? 830 : 650, s = row ? 0.62 : 0.5;
      var f = eo(P(t, A.quattordici - 0.1 + i * 0.1, 0.5));
      var p = popT(t, A.fino - 0.2 + i * 0.04, 0.35);
      if (p.o <= 0) continue;
      o += '<g opacity="' + p.o + '">';
      if (f > 0) o += ceppo(x, y, s * 1.2);
      o += pino(x, y, s * p.s, 0.25, f * (i % 2 ? 84 : -84));
      o += '</g>';
    }
    var a = 1 - P(t, A.abbattuti - 0.5, 0.3);
    if (a > 0) o += '<g opacity="' + a + '">' + popG(t, A.dieci - 0.3, 470, 200, tag("PARCO X GIUGNO", C.card, PINO2, 56, 36, -3), 0.35) + '</g>';
    o += popG(t, A.abbattuti - 0.3, 470, 190, tag("14 PINI ABBATTUTI", C.card, C.acc, 56, 40, -3), 0.35);
    o += popG(t, A.urgenza - 0.3, 470, 290, T(0, 0, "d'urgenza", { f: "Ser", size: 58, anchor: "middle", fill: C.qd }), 0.35);
    return o;
  };

  // ---------- 6 · RISPOSTA: la bilancia sicurezza / cure ----------
  QN.scene.risposta = function (t) {
    var o = '<rect width="' + CW + '" height="430" fill="' + SKY + '"/><rect y="370" width="' + CW + '" height="60" fill="' + PRATO + '"/>';
    o += pino(110, 400, 0.55, 0) + pino(870, 400, 0.55, 0.6);
    // bilancia
    var tilt = lerp(0, -9, eo(P(t, A.comune - 0.2, 0.6))) + lerp(0, 9, eo(P(t, A.cure - 0.2, 0.6)));
    o += '<path d="M 490 380 L 490 140 M 440 390 L 540 390" stroke="' + C.ink + '" stroke-width="10" stroke-linecap="round"/>';
    o += '<g transform="translate(490,140) rotate(' + tilt + ')"><line x1="-230" y1="0" x2="230" y2="0" stroke="' + C.ink + '" stroke-width="9" stroke-linecap="round"/>';
    [-230, 230].forEach(function (x, i) {
      var py = 120;
      o += '<g transform="translate(' + x + ',0) rotate(' + (-tilt) + ')"><path d="M -60 ' + py + ' L 0 0 L 60 ' + py + '" fill="none" stroke="' + C.ink + '" stroke-width="3"/><path d="M -80 ' + py + ' Q 0 ' + (py + 50) + ' 80 ' + py + ' Z" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="4"/>';
      if (i === 0) o += '<g transform="translate(0,' + (py - 18) + ')"><circle r="30" fill="#C9CCD1" stroke="' + C.ink + '" stroke-width="4"/>' + (function () { var s = ""; for (var k = 0; k < 10; k++) { var a = k / 10 * Math.PI * 2; s += '<path d="M ' + Math.cos(a) * 30 + ' ' + Math.sin(a) * 30 + ' L ' + Math.cos(a + 0.25) * 40 + ' ' + Math.sin(a + 0.25) * 40 + ' L ' + Math.cos(a + 0.5) * 30 + ' ' + Math.sin(a + 0.5) * 30 + '" fill="#C9CCD1" stroke="' + C.ink + '" stroke-width="2"/>'; } return s; })() + '<circle r="7" fill="' + C.ink + '"/></g>';
      else o += '<path d="M 0 ' + (py - 62) + ' Q 30 ' + (py - 20) + ' 0 ' + (py - 6) + ' Q -30 ' + (py - 20) + ' 0 ' + (py - 62) + ' Z" fill="' + LIQ + '" stroke="' + C.ink + '" stroke-width="4"/>';
      o += '</g>';
    });
    o += '</g>';
    o += '<rect y="430" width="' + CW + '" height="470" fill="' + C.card + '" opacity=".97"/><line x1="0" y1="430" x2="' + CW + '" y2="430" stroke="' + C.ink + '" stroke-width="5"/>';
    o += popG(t, A.risp - 0.05, 490, 545, QN.marchio(0, 0, 100, { anchor: "middle", maxW: 880 }), 0.35);
    var m = 1 - P(t, A.comune - 0.45, 0.3);
    if (m > 0) o += '<g opacity="' + m + '">' + popG(t, A.morto - 0.3, 490, 700, T(0, 0, "un pino morto in piedi", { f: "Ser", size: 56, anchor: "middle", fill: C.qd }), 0.35) +
      popG(t, A.cadere - 0.3, 490, 810, T(0, 0, "PUÒ CADERE", { size: 68, anchor: "middle", ls: 1 }), 0.35) + '</g>';
    o += popG(t, A.comune - 0.25, 490, 700, tag("IL COMUNE: SICUREZZA", C.card, C.ink, 46, 44, -2), 0.35);
    o += popG(t, A.associazioni - 0.25, 490, 810, tag("LE ASSOCIAZIONI: PIÙ CURE", C.card, C.q, 46, 50, 2), 0.35);
    return o;
  };
})();
