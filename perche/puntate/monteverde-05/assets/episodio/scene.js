/* ==========================================================================
   "Perché si chiama così?" n.5 · MONTEVERDE — il nome verde e il tufo giallo
   Cartolina 980 × 900 px, t = secondi del video.
   ========================================================================== */
(function () {
  "use strict";
  var C = QN.C, A = QN.A, CW = QN.CW, CH = QN.CH;
  var clamp = QN.clamp, lerp = QN.lerp, P = QN.P, eo = QN.eo;
  var T = QN.T, G = QN.G, popT = QN.popT, popG = QN.popG, tag = QN.tag;

  QN.periodo = function (t) {
    if (t >= A.torniamo && t < A.dett) return { testo: "a.C.", colore: C.qd };
    if (t >= A.dett && t < A.allora1) return { testo: "1900", colore: C.qd };
    if (t >= A.medioevo - 0.2 && t < A.risp) return { testo: "PRIMA", colore: C.qd };
    return { testo: "OGGI", colore: C.tree2 };
  };

  var TUFO = "#D3A04A", TUFO2 = "#A9762F", TUFO3 = "#E6C37E", LION = "#C8923E";
  var VERDE = "#7FAE5C", VERDE2 = "#4F7F38", ORO = "#E8B83A", ORO2 = "#8A5F10";
  var CIELO = "#DCE8EE", BUIO = "#3A2E25", ROSSO = C.acc;

  // puntini del tufo (deterministici)
  function puntini(x0, y0, w, h, n, col, op) {
    var r = "";
    for (var i = 0; i < n; i++) {
      var x = x0 + ((i * 137) % 997) / 997 * w, y = y0 + ((i * 251) % 991) / 991 * h;
      r += '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="' + (3 + (i % 3) * 2) + '" fill="' + col + '" opacity="' + op + '"/>';
    }
    return r;
  }
  function blocco(x, y, w, h, col) {
    col = col || TUFO;
    return '<rect x="' + (x - w / 2) + '" y="' + (y - h / 2) + '" width="' + w + '" height="' + h + '" rx="4" fill="' + col + '" stroke="' + C.ink + '" stroke-width="4"/>' +
      '<circle cx="' + (x - w * 0.22) + '" cy="' + (y - h * 0.1) + '" r="5" fill="' + TUFO2 + '"/><circle cx="' + (x + w * 0.18) + '" cy="' + (y + h * 0.15) + '" r="4" fill="' + TUFO2 + '"/>';
  }
  function palazzina(x, y, w, h, col) {
    var r = '<rect x="' + x + '" y="' + (y - h) + '" width="' + w + '" height="' + h + '" fill="' + col + '" stroke="' + C.ink + '" stroke-width="4"/>';
    for (var fy = y - h + 22; fy < y - 40; fy += 48) for (var fx = x + 18; fx < x + w - 30; fx += 44) r += '<rect x="' + fx + '" y="' + fy + '" width="24" height="28" fill="#F6F1E6" stroke="' + C.ink + '" stroke-width="2"/>';
    return r + '<rect x="' + (x + w / 2 - 16) + '" y="' + (y - 40) + '" width="32" height="40" fill="' + BUIO + '"/>';
  }
  function chiesa(x, y, s) {
    return '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')">' +
      '<rect x="-90" y="-150" width="180" height="150" fill="#F2E8D2" stroke="' + C.ink + '" stroke-width="4"/>' +
      '<path d="M -104 -150 L 0 -214 L 104 -150 Z" fill="#E7D8B8" stroke="' + C.ink + '" stroke-width="4"/>' +
      '<rect x="-24" y="-70" width="48" height="70" rx="22" fill="' + BUIO + '"/>' +
      '<circle cx="0" cy="-112" r="18" fill="#F6F1E6" stroke="' + C.ink + '" stroke-width="3"/>' +
      '<line x1="-60" y1="-140" x2="-60" y2="-8" stroke="' + C.ink + '" stroke-width="3"/><line x1="60" y1="-140" x2="60" y2="-8" stroke="' + C.ink + '" stroke-width="3"/>' +
      '<path d="M 0 -214 L 0 -248 M -12 -236 L 12 -236" stroke="' + C.ink + '" stroke-width="5"/></g>';
  }

  // ---------- 1 · GANCIO ----------
  QN.scene.gancio = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + CIELO + '"/>';
    o += '<path d="M -20 900 L -20 560 Q 220 420 490 440 Q 760 460 1000 560 L 1000 900 Z" fill="' + VERDE + '" stroke="' + C.ink + '" stroke-width="5"/>';
    var g = eo(P(t, A.tufo1 - 0.2, 0.7));
    if (g > 0) o += '<g opacity="' + g + '"><path d="M -20 900 L -20 620 Q 220 500 490 520 Q 760 540 1000 620 L 1000 900 Z" fill="' + TUFO + '" stroke="' + C.ink + '" stroke-width="4"/>' + puntini(20, 640, 940, 240, 34, TUFO2, 0.7) + '</g>';
    for (var i = 0; i < 5; i++) o += QN.albero(120 + i * 180, 470 + Math.abs(2 - i) * 22, 34, 1);
    var q = popT(t, A.giallo1 - 0.2, 0.4);
    if (q.o > 0) o += '<g opacity="' + q.o + '" transform="translate(760,740) scale(' + q.s + ')"><circle r="62" fill="' + ROSSO + '" stroke="' + C.ink + '" stroke-width="5"/>' + T(0, 30, "?", { size: 90, anchor: "middle", fill: "#fff", weight: 700 }) + '</g>';
    var l1 = popT(t, -1, 0.35), l2 = popT(t, A.monteverde1 - 0.4, 0.35), l3 = popT(t, A.tufo1 - 0.5, 0.35);
    var th = lerp(lerp(118, 200, eo(P(t, A.monteverde1 - 0.45, 0.3))), 300, eo(P(t, A.tufo1 - 0.55, 0.3)));
    o += '<g transform="translate(40,40) rotate(-2)">' +
      '<rect width="900" height="' + th + '" rx="26" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5" opacity="' + l1.o + '"/>' +
      G(T(36, 88, "PERCHÉ SI CHIAMA", { size: 60 }), "", l1.o) +
      G(T(36, 172, "MONTEVERDE", { size: 64, fill: VERDE2 }), "", l2.o) +
      G(T(36, 268, 'se il suo tufo è <tspan fill="' + TUFO2 + '">giallo</tspan><tspan fill="' + C.acc + '">?</tspan>', { f: "Ser", size: 64, fill: C.ink }), "", l3.o) + "</g>";
    return o;
  };

  // ---------- 2 · LUOGO: le gallerie sotto le case ----------
  QN.scene.luogo = function (t) {
    var o = '<rect width="' + CW + '" height="310" fill="' + CIELO + '"/>';
    o += '<rect y="310" width="' + CW + '" height="590" fill="' + TUFO + '"/>' + puntini(10, 340, 960, 540, 60, TUFO2, 0.55);
    o += '<rect y="296" width="' + CW + '" height="22" fill="' + VERDE + '" stroke="' + C.ink + '" stroke-width="4"/>';
    var cs = popT(t, A.siamo - 0.1, 0.45);
    if (cs.o > 0) o += '<g opacity="' + cs.o + '">' + palazzina(60, 298, 200, 200, "#E9C9A6") + palazzina(300, 298, 170, 250, "#D7B3A0") + palazzina(510, 298, 210, 180, "#EAD8B5") + palazzina(760, 298, 170, 230, "#CFA98C") + '</g>';
    // gallerie che si scavano
    var gp = eo(P(t, A.gallerie - 0.3, 1.6));
    if (gp > 0) {
      var L = 1500;
      o += '<path d="M 40 560 Q 160 520 280 580 Q 380 640 500 640 Q 640 640 720 560 Q 790 500 940 540 M 500 640 Q 470 720 380 760" fill="none" stroke="' + BUIO + '" stroke-width="54" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="' + L + '" stroke-dashoffset="' + (L * (1 - gp)) + '"/>';
      var st = eo(P(t, A.gallerie + 0.6, 0.8));
      if (st > 0) o += '<g opacity="' + st + '"><ellipse cx="300" cy="760" rx="110" ry="62" fill="' + BUIO + '"/><ellipse cx="820" cy="560" rx="120" ry="66" fill="' + BUIO + '"/></g>';
    }
    // il cavatore col piccone
    var cv = popT(t, A.cavato - 0.3, 0.4);
    if (cv.o > 0) {
      var sw = Math.sin(t * 9) * 18;
      o += '<g opacity="' + cv.o + '" transform="translate(830,600) scale(1.7)"><circle cx="0" cy="-34" r="12" fill="#F2D6B3" stroke="' + C.ink + '" stroke-width="3"/><line x1="0" y1="-22" x2="0" y2="8" stroke="' + C.ink + '" stroke-width="6"/>' +
        '<g transform="rotate(' + (sw - 20) + ' 0 -14)"><line x1="0" y1="-14" x2="-34" y2="-40" stroke="#7A5A3E" stroke-width="5"/><path d="M -46 -30 Q -36 -52 -20 -50" fill="none" stroke="' + C.ink + '" stroke-width="5"/></g></g>';
    }
    var a1 = 1 - P(t, A.secoli - 0.5, 0.3);
    if (a1 > 0) o += '<g opacity="' + a1 + '">' + popG(t, A.sotto - 0.2, 490, 420, tag("SOTTO LE CASE", C.card, C.ink, 48, 20, -2), 0.35) + '</g>';
    o += popG(t, A.secoli - 0.3, 490, 420, tag("PER SECOLI, CAVE DI TUFO", C.card, TUFO2, 46, 20, -2), 0.35);
    o += popG(t, A.gallerie - 0.2, 490, 850, tag("GALLERIE NELLA ROCCIA", C.card, C.ink, 44, 18, 2), 0.35);
    return o;
  };

  // ---------- 3 · II secolo a.C.: la pietra per costruire Roma ----------
  QN.scene.storia = function (t) {
    var o = QN.sfondoEpoca(t, false);
    o += '<path d="M -20 900 L -20 420 Q 150 330 330 390 Q 420 430 450 560 L 470 900 Z" fill="' + TUFO + '" stroke="' + C.ink + '" stroke-width="5"/>' + puntini(20, 470, 380, 400, 22, TUFO2, 0.6);
    o += '<path d="M 300 560 L 430 560 L 445 700 L 300 700 Z" fill="' + TUFO2 + '" opacity=".55"/>';
    // Roma: un tempio che si costruisce con i blocchi
    var rm = popT(t, A.roma - 0.3, 0.45);
    if (rm.o > 0) {
      var tp = '<g opacity="' + rm.o + '" transform="translate(770,700) scale(' + rm.s + ')">';
      tp += '<path d="M -170 -200 L 0 -270 L 170 -200 Z" fill="' + TUFO3 + '" stroke="' + C.ink + '" stroke-width="4"/><rect x="-170" y="-200" width="340" height="24" fill="' + TUFO3 + '" stroke="' + C.ink + '" stroke-width="4"/>';
      for (var c = 0; c < 4; c++) tp += '<rect x="' + (-150 + c * 92) + '" y="-176" width="34" height="116" fill="' + TUFO3 + '" stroke="' + C.ink + '" stroke-width="3"/>';
      o += tp + '</g>';
    }
    // blocchi che volano dalla collina al cantiere
    for (var i = 0; i < 6; i++) {
      var p = P(t, A.cavare - 0.2 + i * 0.38, 0.9);
      if (p <= 0) continue;
      var e = eo(p), dx = 640 + (i % 3) * 86, dy = 742 - Math.floor(i / 3) * 52;
      var x = lerp(370, dx, e), y = lerp(620, dy, e) - Math.sin(p * Math.PI) * 160;
      o += blocco(x, y, 80, 48);
    }
    o += popG(t, A.collina1 - 0.2, 220, 280, tag("QUESTA COLLINA", C.card, TUFO2, 44, 18, -3), 0.35);
    o += popG(t, A.roma - 0.1, 770, 380, tag("ROMA", C.card, ROSSO, 64, 26, 3), 0.35);
    o += QN.timbroSbatte(t, A.secondo - 0.1, "II SEC.", "", "a.C.", C.qd);
    return o;
  };

  function leone(x, y, s) {
    var r = '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')">';
    for (var k = 0; k < 14; k++) { var a = k / 14 * Math.PI * 2; r += '<circle cx="' + (Math.cos(a) * 104).toFixed(1) + '" cy="' + (Math.sin(a) * 104).toFixed(1) + '" r="40" fill="' + TUFO2 + '" stroke="' + C.ink + '" stroke-width="3"/>'; }
    r += '<circle r="108" fill="' + TUFO2 + '"/><circle r="84" fill="' + LION + '" stroke="' + C.ink + '" stroke-width="4"/>';
    r += '<circle cx="-62" cy="-66" r="20" fill="' + LION + '" stroke="' + C.ink + '" stroke-width="3"/><circle cx="62" cy="-66" r="20" fill="' + LION + '" stroke="' + C.ink + '" stroke-width="3"/>';
    r += '<circle cx="-30" cy="-18" r="9" fill="' + C.ink + '"/><circle cx="30" cy="-18" r="9" fill="' + C.ink + '"/>';
    r += '<ellipse cx="0" cy="28" rx="34" ry="26" fill="' + TUFO3 + '"/><path d="M -14 16 L 14 16 L 0 30 Z" fill="' + C.ink + '"/><path d="M 0 30 L 0 40 M -16 46 Q 0 56 16 46" fill="none" stroke="' + C.ink + '" stroke-width="4"/>';
    return r + '</g>';
  }

  // ---------- 4 · IL DETTAGLIO: l'ultima cava, la mina, il tufo lionato ----------
  QN.scene.dettaglio = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.past + '"/>' + QN.retino(CW, CH, 0.06);
    var a1 = 1 - P(t, A.ultime - 0.5, 0.3);
    if (a1 > 0) o += '<g opacity="' + a1 + '">' + popG(t, A.dett + 0.05, 490, 450, tag("IL DETTAGLIO", C.card, C.acc, 64, 28, -4), 0.35) + '</g>';
    var cv = P(t, A.ultime - 0.4, 0.4) * (1 - P(t, A.lionato - 0.5, 0.35));
    if (cv > 0) {
      var sh = P(t, A.esplosivo - 0.05, 0.5), j = sh > 0 && sh < 1 ? Math.sin(t * 90) * 10 * (1 - sh) : 0;
      var g = '<g opacity="' + cv + '"><rect width="' + CW + '" height="' + CH + '" fill="' + BUIO + '"/><g transform="translate(' + j + ',' + (-j) + ')">';
      g += '<path d="M 70 900 L 70 420 Q 490 150 910 420 L 910 900 Z" fill="#8A6A48" stroke="' + C.ink + '" stroke-width="5"/>';
      for (var r = 0; r < 8; r++) g += '<line x1="80" y1="' + (470 + r * 56) + '" x2="900" y2="' + (470 + r * 56) + '" stroke="#6E5236" stroke-width="3"/>';
      g += puntini(100, 380, 780, 500, 30, "#6E5236", 0.7);
      // binari
      g += '<line x1="120" y1="800" x2="860" y2="800" stroke="' + C.ink + '" stroke-width="6"/><line x1="120" y1="830" x2="860" y2="830" stroke="' + C.ink + '" stroke-width="6"/>';
      for (var k = 0; k < 12; k++) g += '<rect x="' + (130 + k * 62) + '" y="796" width="16" height="40" fill="#5A4028"/>';
      // carrello
      var cx = lerp(160, 420, eo(P(t, A.ultime, 2.6)));
      g += '<g transform="translate(' + cx + ',760)"><path d="M -80 -60 L 80 -60 L 64 20 L -64 20 Z" fill="#6B6F75" stroke="' + C.ink + '" stroke-width="4"/>' + blocco(-30, -74, 64, 40) + blocco(30, -78, 64, 44) + '<circle cx="-42" cy="28" r="16" fill="' + C.ink + '"/><circle cx="42" cy="28" r="16" fill="' + C.ink + '"/></g>';
      // lanterna
      g += '<line x1="490" y1="300" x2="490" y2="360" stroke="' + C.ink + '" stroke-width="4"/><circle cx="490" cy="380" r="22" fill="#FFE08A" stroke="' + C.ink + '" stroke-width="4"/>';
      g += '</g>';
      // lampo della mina
      var fl = P(t, A.esplosivo - 0.08, 0.9);
      if (fl > 0 && fl < 1) {
        var fo = fl < 0.15 ? fl / 0.15 : 1 - (fl - 0.15) / 0.85, fs = lerp(0.4, 1.2, eo(Math.min(1, fl * 2)));
        var st = "";
        for (var q = 0; q < 16; q++) { var an = q / 16 * Math.PI * 2, rr = q % 2 ? 90 : 210; st += (q ? " L " : "M ") + (Math.cos(an) * rr).toFixed(1) + " " + (Math.sin(an) * rr).toFixed(1); }
        g += '<g opacity="' + fo + '" transform="translate(690,560) scale(' + fs + ')"><path d="' + st + ' Z" fill="#FFE08A" stroke="#F5A623" stroke-width="10"/><circle r="70" fill="#FFF7D6"/></g>';
        g += '<rect width="' + CW + '" height="' + CH + '" fill="#FFF7D6" opacity="' + (fl < 0.12 ? 0.5 * (1 - fl / 0.12) : 0) + '"/>';
      }
      var bm = 1 - P(t, A.esplosivo + 1.3, 0.3);
      if (bm > 0) g += '<g opacity="' + bm + '">' + popG(t, A.esplosivo - 0.05, 690, 585, T(0, 0, "BUM!", { size: 72, anchor: "middle", fill: ROSSO, weight: 700 }), 0.3, -8) + '</g>';
      var b1 = 1 - P(t, A.novecento - 0.5, 0.3);
      if (b1 > 0) g += '<g opacity="' + b1 + '">' + popG(t, A.ultime - 0.1, 490, 150, tag("LE ULTIME CAVE", C.card, C.ink, 52, 22, -2), 0.35) + '</g>';
      g += popG(t, A.novecento - 0.3, 490, 150, tag("FINO AI PRIMI DEL '900", C.card, ROSSO, 50, 22, -2), 0.35);
      o += g + '</g>';
    }
    var sw = P(t, A.lionato - 0.4, 0.4);
    if (sw > 0) {
      o += '<g opacity="' + sw + '"><rect width="' + CW + '" height="' + CH + '" fill="#F3EBDD"/>' + QN.retino(CW, CH, 0.04) + '</g>';
      var cz = popT(t, A.lionato - 0.3, 0.45);
      if (cz.o > 0) o += '<g opacity="' + cz.o + '" transform="translate(300,420) scale(' + cz.s + ') rotate(-3)"><rect x="-200" y="-300" width="400" height="560" rx="14" fill="#FFFDF8" stroke="' + C.ink + '" stroke-width="5"/>' +
        '<rect x="-176" y="-276" width="352" height="390" fill="' + LION + '"/>' + puntini(-170, -270, 340, 380, 16, TUFO2, 0.5) +
        T(0, 186, "TUFO LIONATO", { size: 50, anchor: "middle", fill: C.ink, weight: 700 }) + '</g>';
      var ln = popT(t, A.leone - 0.3, 0.45);
      if (ln.o > 0) o += '<g opacity="' + ln.o + '">' + leone(730, 360, 1.05 * ln.s) + '</g>';
      o += popG(t, A.leone - 0.1, 730, 600, T(0, 0, "color leone", { f: "Ser", size: 54, anchor: "middle", fill: TUFO2 }), 0.35);
      o += popG(t, A.giallo2 - 0.2, 730, 690, T(0, 0, "giallo bruno", { f: "Ser", size: 54, anchor: "middle", fill: C.ink }), 0.35);
    }
    return o;
  };

  // ---------- 5 · LE DUE SPIEGAZIONI DEL VERDE ----------
  function piatto(x, y, inner) {
    return '<g transform="translate(' + x + ',' + y + ')"><line x1="-90" y1="0" x2="0" y2="-170" stroke="' + C.ink + '" stroke-width="3"/><line x1="90" y1="0" x2="0" y2="-170" stroke="' + C.ink + '" stroke-width="3"/>' +
      inner + '<path d="M -120 0 Q 0 60 120 0 Z" fill="#B9BEC6" stroke="' + C.ink + '" stroke-width="4"/></g>';
  }
  QN.scene.verde = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="#EEF3E6"/>' + QN.retino(CW, CH, 0.04);
    o += popG(t, A.verde2 - 0.3, 490, 120, tag("E IL VERDE?", C.card, VERDE2, 60, 24, -3), 0.35);
    var bl = popT(t, A.due - 0.3, 0.45);
    if (bl.o > 0) {
      var ang = 5 * eo(P(t, A.alcuni - 0.1, 0.5)) - 10 * eo(P(t, A.altri - 0.1, 0.5)) + 5 * eo(P(t, A.ville, 0.7));
      var rad = ang * Math.PI / 180, L = 270;
      var lx = 490 - Math.cos(rad) * L, ly = 290 - Math.sin(rad) * L, rx = 490 + Math.cos(rad) * L, ry = 290 + Math.sin(rad) * L;
      var g = '<g opacity="' + bl.o + '">';
      g += '<path d="M 420 690 L 560 690 L 520 650 L 460 650 Z" fill="#8C8F95" stroke="' + C.ink + '" stroke-width="4"/><rect x="480" y="290" width="20" height="360" fill="#8C8F95" stroke="' + C.ink + '" stroke-width="4"/>';
      g += '<line x1="' + lx + '" y1="' + ly + '" x2="' + rx + '" y2="' + ry + '" stroke="' + C.ink + '" stroke-width="12" stroke-linecap="round"/><circle cx="490" cy="290" r="16" fill="' + ROSSO + '" stroke="' + C.ink + '" stroke-width="4"/>';
      // piatto 1: il tufo dal riflesso verdastro
      var s1 = popT(t, A.alcuni - 0.2, 0.4), v1 = eo(P(t, A.verdastro - 0.4, 0.6));
      var in1 = s1.o > 0 ? '<g opacity="' + s1.o + '" transform="scale(' + s1.s + ')">' + blocco(0, -34, 150, 70) + '<rect x="-75" y="-69" width="150" height="70" rx="4" fill="' + VERDE + '" opacity="' + (0.45 * v1) + '"/></g>' : "";
      g += piatto(lx, ly + 170, in1);
      // piatto 2: campi, vigne e ville
      var in2 = "";
      var c2 = popT(t, A.campi - 0.2, 0.4);
      if (c2.o > 0) in2 += '<g opacity="' + c2.o + '" transform="scale(' + c2.s + ')"><path d="M -110 -2 Q 0 -70 110 -2 Z" fill="' + VERDE + '" stroke="' + C.ink + '" stroke-width="4"/></g>';
      var v2 = popT(t, A.vigne - 0.2, 0.4);
      if (v2.o > 0) { in2 += '<g opacity="' + v2.o + '" transform="translate(-46,-58) scale(' + v2.s + ')">'; for (var k = 0; k < 6; k++) in2 += '<circle cx="' + ((k % 3) * 14 - 14 + (k > 2 ? 7 : 0)) + '" cy="' + (k > 2 ? 14 : 0) + '" r="9" fill="#6D3F7A" stroke="' + C.ink + '" stroke-width="2"/>'; in2 += '<path d="M 0 -10 Q 10 -24 22 -20" fill="none" stroke="' + VERDE2 + '" stroke-width="4"/></g>'; }
      var w2 = popT(t, A.ville - 0.2, 0.4);
      if (w2.o > 0) in2 += '<g opacity="' + w2.o + '" transform="translate(44,-42) scale(' + w2.s + ')"><rect x="-30" y="-30" width="60" height="38" fill="#F2E2C4" stroke="' + C.ink + '" stroke-width="3"/><path d="M -38 -30 L 0 -56 L 38 -30 Z" fill="#C46A4A" stroke="' + C.ink + '" stroke-width="3"/></g>';
      g += piatto(rx, ry + 170, in2);
      g += '</g>';
      o += g;
      o += popG(t, A.alcuni - 0.2, 220, 610, '<circle r="34" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="4"/>' + T(0, 16, "1", { size: 46, anchor: "middle", weight: 700 }), 0.35);
      o += popG(t, A.altri - 0.2, 760, 610, '<circle r="34" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="4"/>' + T(0, 16, "2", { size: 46, anchor: "middle", weight: 700 }), 0.35);
    }
    o += popG(t, A.riflesso - 0.2, 240, 800, T(0, 0, "riflesso verdastro", { f: "Ser", size: 46, anchor: "middle", fill: VERDE2 }), 0.35);
    o += popG(t, A.campi - 0.1, 740, 800, T(0, 0, "campi, vigne, ville", { f: "Ser", size: 46, anchor: "middle", fill: VERDE2 }), 0.35);
    return o;
  };

  // ---------- 6 · IL VICINO: il Gianicolo era Monte d'Oro ----------
  QN.scene.vicino = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="#E7EEF3"/>';
    var gd = eo(P(t, A.mons - 0.2, 0.9));
    o += '<rect width="' + CW + '" height="' + CH + '" fill="#F6E7C2" opacity="' + (0.8 * gd) + '"/>';
    var ridge = "M -20 900 L -20 560 Q 240 400 520 450 Q 760 500 1000 620 L 1000 900 Z";
    o += '<path d="' + ridge + '" fill="' + VERDE + '" stroke="' + C.ink + '" stroke-width="5"/>';
    if (gd > 0) o += '<path d="' + ridge + '" fill="' + ORO + '" opacity="' + gd + '"/>';
    // sabbia dorata che luccica
    var sb = P(t, A.sabbia - 0.4, 0.5);
    if (sb > 0) for (var i = 0; i < 26; i++) {
      var x = 40 + ((i * 151) % 900), y = 560 + ((i * 89) % 300), tw = 0.5 + 0.5 * Math.sin(t * 6 + i);
      o += '<circle cx="' + x + '" cy="' + y + '" r="' + (4 + (i % 3) * 2) + '" fill="#FFF3C4" opacity="' + (sb * tw) + '"/>';
    }
    var ch = popT(t, A.pietro - 0.4, 0.45);
    if (ch.o > 0) o += '<g opacity="' + ch.o + '">' + chiesa(290, 468, 0.9 * ch.s) + '</g>';
    var a1 = 1 - P(t, A.medioevo - 0.5, 0.3);
    if (a1 > 0) o += '<g opacity="' + a1 + '">' + popG(t, A.vicino - 0.2, 490, 200, tag("E IL VICINO?", C.card, C.ink, 60, 24, -3), 0.35) + '</g>';
    var gl = 1 - P(t, A.pietro - 0.6, 0.3);
    if (gl > 0) o += '<g opacity="' + gl + '">' + popG(t, A.gianicolo - 0.2, 330, 690, tag("GIANICOLO", C.card, C.ink, 50, 20, -3), 0.35) + '</g>';
    o += popG(t, A.mons - 0.2, 490, 140, tag("MONS AUREUS", ORO2, ORO, 60, 24, -2), 0.35);
    o += popG(t, A.oro1 - 0.3, 490, 245, T(0, 0, "= Monte d'Oro", { f: "Ser", size: 56, anchor: "middle", fill: ORO2 }), 0.35);
    o += popG(t, A.pietro - 0.2, 490, 760, T(0, 0, 'San Pietro in <tspan fill="' + ORO2 + '" font-weight="800">Montorio</tspan>', { f: "Ser", size: 54, anchor: "middle", fill: C.ink }), 0.35);
    return o;
  };

  // ---------- 7 · RISPOSTA ----------
  QN.scene.risposta = function (t) {
    var o = '<rect width="' + CW + '" height="430" fill="' + CIELO + '"/>';
    o += '<path d="M -20 430 L -20 250 Q 160 150 320 190 Q 440 220 560 430 Z" fill="' + ORO + '" stroke="' + C.ink + '" stroke-width="5"/>';
    o += '<path d="M 400 430 Q 560 230 760 230 Q 900 240 1000 320 L 1000 430 Z" fill="' + VERDE + '" stroke="' + C.ink + '" stroke-width="5"/>';
    o += chiesa(190, 210, 0.55);
    for (var i = 0; i < 4; i++) o += QN.albero(620 + i * 90, 280 + Math.abs(1.5 - i) * 18, 26, 1);
    o += '<rect y="430" width="' + CW + '" height="470" fill="' + C.card + '" opacity=".97"/><line x1="0" y1="430" x2="' + CW + '" y2="430" stroke="' + C.ink + '" stroke-width="5"/>';
    o += popG(t, A.risp - 0.05, 490, 545, QN.marchio(0, 0, 100, { anchor: "middle", maxW: 880 }), 0.35);
    var p1 = 1 - P(t, A.sicuro - 0.6, 0.3);
    if (p1 > 0) o += '<g opacity="' + p1 + '">' +
      popG(t, A.leggenda - 0.3, 490, 670, tag("LEGGENDA A METÀ", C.card, C.ink, 54, 22, -2), 0.35) +
      popG(t, A.documento - 0.2, 490, 790, T(0, 0, "un documento non c'è", { f: "Ser", size: 54, anchor: "middle", fill: C.qd }), 0.35) + '</g>';
    o += popG(t, A.terra - 0.3, 490, 690, tag("LA STESSA TERRA GIALLA", C.card, TUFO2, 54, 22, -2), 0.35);
    o += popG(t, A.oro2 - 0.4, 490, 810, T(0, 0, "a due passi, un Monte d'Oro", { f: "Ser", size: 54, anchor: "middle", fill: ORO2 }), 0.35);
    return o;
  };
})();
