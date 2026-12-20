/* ==========================================================================
   "Perché di Plinio?" n.7 · OSTIA — la villa «di Plinio» a Castel Fusano
   Cartolina 980 × 900 px, t = secondi del video.
   ========================================================================== */
(function () {
  "use strict";
  var C = QN.C, A = QN.A, CW = QN.CW, CH = QN.CH;
  var clamp = QN.clamp, lerp = QN.lerp, P = QN.P, eo = QN.eo;
  var T = QN.T, G = QN.G, popT = QN.popT, popG = QN.popG, tag = QN.tag;

  QN.periodo = function (t) {
    if (t >= A.torniamo && t < A.y1713 - 0.3) return { testo: "I SEC.", colore: C.qd };
    if (t >= A.y1713 - 0.3 && t < A.dett) return { testo: "1713", colore: C.qd };
    if (t >= A.dett && t < A.poi) return { testo: "1800", colore: C.qd };
    if (t >= A.poi && t < A.fino) return { testo: "1984", colore: C.qd };
    return { testo: "OGGI", colore: C.tree2 };
  };

  var SKY = "#D6E6EE", SABBIA = "#E9D7A8", PRATO = "#A9C27E", PRATO2 = "#93AE6A", FUSTO = "#7A5A42", CHIOMA = "#4F7A3E", CHIOMA2 = "#5E8F47";
  var PIETRA = "#E4D9C2", PIETRA2 = "#C9BC9F", MATTONE = "#C98A62", MARE = "#8FB0C2", CARTA = "#F3E6C4";

  function h(i) { var x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); }

  // pino domestico: tronco alto e chioma a ombrello
  function pino(x, y, s, k) {
    var r = '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')">';
    r += '<path d="M -6 0 Q -10 -120 ' + (8 + k * 6) + ' -230 L ' + (20 + k * 6) + ' -228 Q 4 -120 8 0 Z" fill="' + FUSTO + '" stroke="' + C.ink + '" stroke-width="3"/>';
    r += '<path d="M ' + (-90 + k * 6) + ' -232 Q ' + (-60 + k * 6) + ' -300 ' + (14 + k * 6) + ' -296 Q ' + (100 + k * 6) + ' -300 ' + (116 + k * 6) + ' -236 Q ' + (14 + k * 6) + ' -210 ' + (-90 + k * 6) + ' -232 Z" fill="' + (k % 2 ? CHIOMA2 : CHIOMA) + '" stroke="' + C.ink + '" stroke-width="3"/>';
    return r + '</g>';
  }
  function pineta(y, s) {
    var o = "";
    for (var i = 0; i < 6; i++) o += pino(60 + i * 175 + (h(i) - 0.5) * 40, y, s * (0.85 + h(i + 9) * 0.3), i);
    return o;
  }
  function colonna(x, y, hh, rotta) {
    var o = '<rect x="' + (x - 16) + '" y="' + (y - hh) + '" width="32" height="' + hh + '" fill="' + PIETRA + '" stroke="' + C.ink + '" stroke-width="3"/>';
    o += '<path d="M ' + (x - 8) + ' ' + (y - hh + 6) + ' L ' + (x - 8) + ' ' + (y - 6) + ' M ' + (x + 8) + ' ' + (y - hh + 6) + ' L ' + (x + 8) + ' ' + (y - 6) + '" stroke="' + PIETRA2 + '" stroke-width="3"/>';
    if (!rotta) o += '<rect x="' + (x - 24) + '" y="' + (y - hh - 14) + '" width="48" height="14" fill="' + PIETRA2 + '" stroke="' + C.ink + '" stroke-width="3"/>';
    else o += '<path d="M ' + (x - 16) + ' ' + (y - hh) + ' L ' + (x - 4) + ' ' + (y - hh - 12) + ' L ' + (x + 6) + ' ' + (y - hh + 2) + ' L ' + (x + 16) + ' ' + (y - hh - 8) + '" fill="none" stroke="' + C.ink + '" stroke-width="3"/>';
    return o + '<rect x="' + (x - 24) + '" y="' + (y - 10) + '" width="48" height="10" fill="' + PIETRA2 + '" stroke="' + C.ink + '" stroke-width="3"/>';
  }
  // i resti della villa: muretti di mattoni e il cortile a colonne
  function rovine(x, y, s, col) {
    var o = '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')">';
    o += '<path d="M -300 0 L -300 -60 L -250 -60 L -250 -30 L -180 -30 L -180 0 Z" fill="' + MATTONE + '" stroke="' + C.ink + '" stroke-width="3"/>';
    o += '<path d="M 190 0 L 190 -80 L 230 -80 L 230 -50 L 300 -50 L 300 0 Z" fill="' + MATTONE + '" stroke="' + C.ink + '" stroke-width="3"/>';
    if (col > 0) for (var i = 0; i < 5; i++) { var c = clamp(col * 5 - i); if (c > 0) o += '<g opacity="' + c + '">' + colonna(-120 + i * 60, 0, 120 + (i % 2) * 30 - (i === 3 ? 60 : 0), i === 3) + '</g>'; }
    return o + '</g>';
  }
  function rotolo(s) {
    return '<g transform="scale(' + s + ')"><rect x="-160" y="-110" width="320" height="220" fill="' + CARTA + '" stroke="' + C.ink + '" stroke-width="4"/>' +
      '<rect x="-180" y="-126" width="30" height="252" rx="14" fill="' + PIETRA2 + '" stroke="' + C.ink + '" stroke-width="4"/><rect x="150" y="-126" width="30" height="252" rx="14" fill="' + PIETRA2 + '" stroke="' + C.ink + '" stroke-width="4"/>' +
      (function () { var r = ""; for (var i = 0; i < 7; i++) r += '<line x1="-120" y1="' + (-80 + i * 26) + '" x2="' + (100 - (i % 3) * 30) + '" y2="' + (-80 + i * 26) + '" stroke="#8C7B5A" stroke-width="5" stroke-linecap="round"/>'; return r; })() + '</g>';
  }
  function colomba(x, y, s, t, i) {
    var f = Math.sin(t * 12 + i * 2) * 18;
    return '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')"><ellipse cx="0" cy="0" rx="30" ry="16" fill="#9AA3B5" stroke="' + C.ink + '" stroke-width="3"/>' +
      '<circle cx="28" cy="-8" r="11" fill="#9AA3B5" stroke="' + C.ink + '" stroke-width="3"/><path d="M 38 -8 L 48 -4 L 38 -2 Z" fill="' + MATTONE + '"/>' +
      '<path d="M -10 -6 Q -4 ' + (-40 - f) + ' 18 ' + (-44 - f) + ' Q 10 -20 10 -6 Z" fill="#B8BFCC" stroke="' + C.ink + '" stroke-width="3"/>' +
      '<path d="M -30 0 L -50 -8 L -48 10 Z" fill="#9AA3B5" stroke="' + C.ink + '" stroke-width="3"/></g>';
  }
  function targa(text, size) {
    var w = text.length * size * 0.56 + 90, hh = size * 1.9;
    return '<rect x="' + -w / 2 + '" y="' + -hh / 2 + '" width="' + w + '" height="' + hh + '" rx="6" fill="#EFE6D2" stroke="' + C.ink + '" stroke-width="5"/>' +
      '<rect x="' + (-w / 2 + 12) + '" y="' + (-hh / 2 + 12) + '" width="' + (w - 24) + '" height="' + (hh - 24) + '" fill="none" stroke="#BDB29A" stroke-width="3"/>' +
      T(0, size * 0.36, text, { size: size, anchor: "middle", fill: "#3A3340", ls: 2 });
  }

  // ---------- 1 · GANCIO ----------
  QN.scene.gancio = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + SKY + '"/><rect y="720" width="' + CW + '" height="180" fill="' + PRATO + '"/>';
    o += rovine(490, 820, 1, 1) + pineta(760, 0.95);
    var l1 = popT(t, -1, 0.35), l2 = popT(t, A.castel - 0.3, 0.35), l3 = popT(t, A.plinio1 - 0.6, 0.4);
    var th = lerp(lerp(118, 200, eo(P(t, A.castel - 0.35, 0.3))), 300, eo(P(t, A.plinio1 - 0.65, 0.3)));
    o += '<g transform="translate(40,70) rotate(-2)">' +
      '<rect width="900" height="' + th + '" rx="26" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5" opacity="' + l1.o + '"/>' +
      G(T(36, 88, "PERCHÉ NELLA PINETA", { size: 62 }), "", l1.o) +
      G(T(36, 172, "DI CASTEL FUSANO", { size: 62 }), "", l2.o) +
      G(T(36, 268, 'la villa di Plinio<tspan fill="' + C.acc + '">?</tspan>', { f: "Ser", size: 64, fill: C.q }), "", l3.o) + "</g>";
    return o;
  };

  // ---------- 2 · LUOGO: la pineta e i resti ----------
  QN.scene.luogo = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + SKY + '"/><rect y="720" width="' + CW + '" height="180" fill="' + PRATO + '"/>';
    var pn = popT(t, A.pini - 0.3, 0.5);
    if (pn.o > 0) o += '<g opacity="' + pn.o + '">' + pineta(760, 0.95 * (0.6 + 0.4 * pn.s)) + '</g>';
    var rs = P(t, A.resti - 0.3, 0.5);
    if (rs > 0) o += '<g opacity="' + clamp(rs * 2) + '">' + rovine(490, 840, 1.05, P(t, A.cortile - 0.3, 1.0)) + '</g>';
    var a = 1 - P(t, A.resti - 0.5, 0.3);
    if (a > 0) o += '<g opacity="' + a + '">' + popG(t, A.siamo + 0.1, 490, 170, tag("CASTEL FUSANO", C.card, C.q, 66, 34, -3), 0.35) +
      popG(t, A.ostia1 - 0.4, 490, 290, T(0, 0, "accanto a Ostia", { f: "Ser", size: 56, anchor: "middle", fill: C.qd }), 0.35) + '</g>';
    var b = P(t, A.resti - 0.3, 0.3) * (1 - P(t, A.tutti - 0.5, 0.3));
    if (b > 0) o += '<g opacity="' + b + '">' + popG(t, A.resti - 0.2, 490, 170, tag("UNA VILLA ROMANA", C.card, C.ink, 58, 34, -2), 0.35) + '</g>';
    o += popG(t, A.tutti - 0.3, 490, 170, T(0, 0, "per tutti è", { f: "Ser", size: 54, anchor: "middle", fill: C.qd }), 0.35);
    o += popG(t, A.tutti + 0.4, 490, 280, tag("LA VILLA DI PLINIO", C.card, C.q, 62, 38, -3), 0.35);
    return o;
  };

  // ---------- 3 · I SECOLO e 1713: la lettera, i ruderi, nessuna prova ----------
  QN.scene.storia = function (t) {
    var o = QN.sfondoEpoca(t, false);
    var fa = 1 - P(t, A.y1713 - 0.5, 0.35);
    if (fa > 0) {
      var g = "";
      g += popG(t, A.giovane - 0.4, 400, 230, tag("PLINIO IL GIOVANE", C.card, C.q, 52, 36, -2), 0.35);
      g += popG(t, A.senatore - 0.3, 400, 330, T(0, 0, "scrittore e senatore", { f: "Ser", size: 50, anchor: "middle", fill: C.qd }), 0.35);
      var mr = popT(t, A.mare - 0.4, 0.5);
      if (mr.o > 0 && P(t, A.lettera - 0.4, 0.3) < 1) g += '<g opacity="' + (mr.o * (1 - P(t, A.lettera - 0.4, 0.3))) + '"><rect y="640" width="' + CW + '" height="260" fill="' + MARE + '"/>' +
        (function () { var r = ""; for (var i = 0; i < 4; i++) r += '<path d="M ' + (60 + i * 240 + Math.sin(t * 2 + i) * 20) + ' 720 q 30 -24 60 0 t 60 0" fill="none" stroke="#fff" stroke-width="5"/>'; return r; })() +
        '<path d="M 0 640 L ' + CW + ' 640" stroke="' + C.ink + '" stroke-width="4"/></g>';
      var lt = popT(t, A.lettera - 0.3, 0.45);
      if (lt.o > 0) g += '<g opacity="' + lt.o + '" transform="translate(490,640) scale(' + lt.s + ')">' + rotolo(1.15) + '</g>';
      var parti = [["LE STANZE", A.stanze], ["IL PORTICO", A.portico], ["LE ONDE", A.onde]];
      for (var i = 0; i < 3; i++) {
        var pp = popT(t, parti[i][1] - 0.25, 0.3);
        if (pp.o > 0) g += '<g opacity="' + pp.o + '" transform="translate(' + (220 + i * 270) + ',830) scale(' + pp.s + ')">' + tag(parti[i][0], C.card, C.ink, 40, 18, i - 1) + '</g>';
      }
      o += '<g opacity="' + fa + '">' + g + '</g>';
    }
    var fb = P(t, A.y1713 - 0.5, 0.35);
    if (fb > 0) {
      var g2 = '<rect y="700" width="' + CW + '" height="200" fill="' + C.past2 + '"/>' + rovine(490, 790, 1.0, P(t, A.ruderi - 0.4, 1.0));
      // la vanga
      var vg = popT(t, A.ruderi - 0.3, 0.4);
      if (vg.o > 0) g2 += '<g opacity="' + vg.o + '" transform="translate(820,700) rotate(' + (20 + Math.sin(t * 5) * 4) + ') scale(' + vg.s + ')"><rect x="-6" y="-200" width="12" height="180" fill="' + FUSTO + '" stroke="' + C.ink + '" stroke-width="3"/><path d="M -30 -20 L 30 -20 L 24 40 Q 0 56 -24 40 Z" fill="#9AA3B5" stroke="' + C.ink + '" stroke-width="3"/></g>';
      var sq = 1 - P(t, A.iscrizione - 0.5, 0.3);
      if (sq > 0) g2 += '<g opacity="' + sq + '">' + popG(t, A.decide - 0.2, 400, 330, T(0, 0, "«sono proprio quelli»", { f: "Ser", size: 54, anchor: "middle", fill: C.qd }), 0.35) + '</g>';
      var np = P(t, A.posizione - 0.3, 0.3);
      if (np > 0) {
        g2 += popG(t, A.iscrizione - 0.3, 330, 460, tag("NESSUNA ISCRIZIONE", C.card, C.ink, 44, 30, -2), 0.35);
        g2 += popG(t, A.prova - 0.3, 650, 560, tag("NESSUNA PROVA", C.card, C.acc, 50, 30, 3), 0.35);
      }
      o += '<g opacity="' + fb + '">' + g2 + '</g>';
    }
    if (t < A.y1713 - 0.15) o += QN.timbroSbatte(t, A.secolo - 0.2, "", "", "I SEC.", C.qd);
    else o += QN.timbroSbatte(t, A.y1713 - 0.1, "", "", "1713", C.qd);
    return o;
  };

  // ---------- 4 · IL DETTAGLIO: la Palombara e i palombi ----------
  QN.scene.dettaglio = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.past + '"/>' + QN.retino(CW, CH, 0.06);
    var a1 = 1 - P(t, A.palombara - 0.9, 0.3);
    if (a1 > 0) o += '<g opacity="' + a1 + '">' + popG(t, A.dett + 0.05, 490, 450, tag("IL DETTAGLIO", C.card, C.acc, 64, 28, -4), 0.35) + '</g>';
    var fb = P(t, A.palombara - 0.8, 0.35);
    if (fb > 0) {
      var g = '<rect y="720" width="' + CW + '" height="180" fill="' + PRATO2 + '"/>' + pineta(780, 0.9);
      // il grande leccio con i colombi che si alzano in volo
      var vol = P(t, A.caccia - 0.3, 3.0);
      for (var i = 0; i < 6; i++) {
        var px = 120 + i * 150 + Math.sin(i * 3) * 40, py = 600 - (i % 3) * 50 - vol * (90 + i * 15);
        var cp = popT(t, A.palombi - 0.6 + i * 0.12, 0.35);
        if (cp.o > 0) g += '<g opacity="' + cp.o + '">' + colomba(px + vol * 60, py, 0.9 * cp.s, t, i) + '</g>';
      }
      g += popG(t, A.palombara - 0.5, 490, 170, tag("VILLA DELLA PALOMBARA", C.card, C.q, 54, 40, -2), 0.35);
      g += popG(t, A.piccioni - 0.3, 490, 290, T(0, 0, "dai palombi, i piccioni selvatici", { f: "Ser", size: 46, anchor: "middle", fill: C.qd }), 0.35);
      o += '<g opacity="' + fb + '">' + g + '</g>';
    }
    return o;
  };

  // ---------- 5 · 1984: la lettera confrontata con gli scavi ----------
  QN.scene.studio = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.past + '"/>' + QN.retino(CW, CH, 0.06);
    // costa vista dall'alto: mare a sinistra, Castel Fusano in alto, Castelporziano più a sud
    var mp = P(t, A.scavi - 0.4, 0.4);
    if (mp > 0) {
      var g = '<path d="M 0 0 L 330 0 Q 360 300 400 520 Q 440 760 470 900 L 0 900 Z" fill="' + MARE + '" stroke="' + C.ink + '" stroke-width="4"/>';
      g += '<path d="M 330 0 Q 360 300 400 520 Q 440 760 470 900 L 520 900 Q 490 760 450 520 Q 410 300 380 0 Z" fill="' + SABBIA + '"/>';
      g += '<circle cx="520" cy="320" r="16" fill="' + C.ink + '"/><circle cx="560" cy="700" r="16" fill="' + C.acc + '" stroke="' + C.ink + '" stroke-width="3"/>';
      var fr = eo(P(t, A.altra - 0.2, 0.8));
      if (fr > 0) g += '<path d="M 540 340 Q 620 520 ' + lerp(540, 570, fr) + ' ' + lerp(340, 676, fr) + '" fill="none" stroke="' + C.acc + '" stroke-width="8" stroke-dasharray="16 10" stroke-linecap="round"/>';
      var cf = 1 - P(t, A.castelporziano - 0.6, 0.3);
      if (cf > 0) g += '<g opacity="' + cf + '">' + popG(t, A.scavi - 0.2, 720, 330, tag("CASTEL FUSANO", C.card, C.ink, 46, 28, -2), 0.35) + '</g>';
      g += popG(t, A.castelporziano - 0.4, 730, 800, tag("CASTELPORZIANO", C.card, C.acc, 46, 30, 2), 0.35);
      o += '<g opacity="' + mp + '">' + g + '</g>';
    }
    var lt = 1 - P(t, A.scavi - 0.5, 0.3);
    if (lt > 0) {
      var r = popT(t, A.archeologa - 0.3, 0.45);
      if (r.o > 0) o += '<g opacity="' + (r.o * lt) + '" transform="translate(490,560) scale(' + r.s + ')">' + rotolo(1.0) + '</g>';
      o += '<g opacity="' + lt + '">' + popG(t, A.archeologa - 0.1, 400, 300, T(0, 0, "un'archeologa confronta", { f: "Ser", size: 50, anchor: "middle", fill: C.qd }), 0.35) + '</g>';
    }
    o += popG(t, A.altra - 0.3, 400, 120, tag("È UN'ALTRA", C.card, C.q, 56, 30, -3), 0.35);
    o += QN.timbroSbatte(t, A.y1984 - 0.1, "", "", "1984", C.qd);
    return o;
  };

  // ---------- 6 · OGGI: chiusa per lavori, il nome resta sulla strada ----------
  QN.scene.oggi = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + SKY + '"/><rect y="700" width="' + CW + '" height="200" fill="' + PRATO + '"/>';
    o += pineta(720, 0.85);
    // il cancello chiuso con il cartello dei lavori
    var cg = popT(t, A.chiusa - 0.3, 0.45);
    if (cg.o > 0) {
      var g = '<rect x="250" y="520" width="16" height="230" fill="' + C.ink + '"/><rect x="714" y="520" width="16" height="230" fill="' + C.ink + '"/><rect x="266" y="540" width="448" height="10" fill="' + C.ink + '"/>';
      for (var i = 0; i < 15; i++) g += '<rect x="' + (276 + i * 29) + '" y="540" width="6" height="210" fill="' + C.ink + '"/>';
      var lv = popT(t, A.lavori - 0.3, 0.35);
      if (lv.o > 0) g += '<g opacity="' + lv.o + '" transform="translate(490,640) scale(' + lv.s + ')"><path d="M 0 -80 L 80 60 L -80 60 Z" fill="#F2C94C" stroke="' + C.ink + '" stroke-width="5" stroke-linejoin="round"/><rect x="-6" y="-30" width="12" height="50" fill="' + C.ink + '"/><circle cx="0" cy="38" r="7" fill="' + C.ink + '"/></g>';
      o += '<g opacity="' + cg.o + '">' + g + '</g>';
    }
    var a = 1 - P(t, A.strada - 0.5, 0.3);
    if (a > 0) o += '<g opacity="' + a + '">' + popG(t, A.chiusa - 0.2, 490, 200, tag("CHIUSA PER RESTAURO", C.card, C.ink, 56, 40, -2), 0.35) + '</g>';
    var tg = popT(t, A.viale - 0.6, 0.45);
    if (tg.o > 0) o += '<g opacity="' + tg.o + '" transform="translate(490,330) rotate(-1) scale(' + tg.s + ')">' + targa("VIALE DELLA VILLA DI PLINIO", 46) + '</g>';
    o += popG(t, A.strada - 0.2, 490, 200, T(0, 0, "la strada si chiama ancora", { f: "Ser", size: 50, anchor: "middle", fill: C.qd }), 0.35);
    return o;
  };

  // ---------- 7 · RISPOSTA ----------
  QN.scene.risposta = function (t) {
    var o = '<rect width="' + CW + '" height="430" fill="' + SKY + '"/><rect y="370" width="' + CW + '" height="60" fill="' + PRATO + '"/>';
    o += '<g transform="translate(0,-360)">' + pineta(760, 0.8) + '</g>' + rovine(490, 410, 0.7, 1);
    o += '<rect y="430" width="' + CW + '" height="470" fill="' + C.card + '" opacity=".97"/><line x1="0" y1="430" x2="' + CW + '" y2="430" stroke="' + C.ink + '" stroke-width="5"/>';
    o += popG(t, A.risp - 0.05, 490, 545, QN.marchio(0, 0, 100, { anchor: "middle", maxW: 880 }), 0.35);
    var p = 1 - P(t, A.laveva - 0.5, 0.3);
    if (p > 0) o += '<g opacity="' + p + '">' + popG(t, A.leggenda - 0.3, 490, 700, tag("LEGGENDA A METÀ", C.card, C.q, 58, 40, -2), 0.35) + '</g>';
    var q = 1 - P(t, A.nome - 0.5, 0.3);
    if (q > 0) o += '<g opacity="' + q + '">' + popG(t, A.laveva - 0.3, 490, 690, T(0, 0, "una villa sì, ma non questa", { f: "Ser", size: 52, anchor: "middle", fill: C.qd }), 0.35) + '</g>';
    o += popG(t, A.nome - 0.3, 490, 700, T(0, 0, "IL NOME È RIMASTO", { size: 64, anchor: "middle", ls: 2 }), 0.35);
    return o;
  };
})();
