/* ==========================================================================
   "Perché non cattolica?" n.2 · PRATI — il tempio valdese di piazza Cavour
   Cartolina 980 × 900 px, t = secondi del video.
   ========================================================================== */
(function () {
  "use strict";
  var C = QN.C, A = QN.A, CW = QN.CW, CH = QN.CH;
  var clamp = QN.clamp, lerp = QN.lerp, P = QN.P, eo = QN.eo, eio = QN.eio;
  var T = QN.T, G = QN.G, popT = QN.popT, popG = QN.popG, tag = QN.tag;

  QN.periodo = function (t) {
    if (t >= A.torniamo && t < A.anno1848) return { testo: "1170", colore: C.qd };
    if (t >= A.anno1848 && t < A.porta) return { testo: "1848", colore: C.qd };
    if (t >= A.porta && t < A.anno1910) return { testo: "1870", colore: C.qd };
    if (t >= A.anno1910 && t < A.dett) return { testo: "1910", colore: C.qd };
    if (t >= A.dett && t < A.emblema1) return { testo: "1914", colore: C.qd };
    if (t >= A.emblema1 && t < A.fino) return { testo: "1948", colore: C.qd };
    return { testo: "OGGI", colore: C.tree2 };
  };

  var SKY = "#DCE6EE", PIETRA = "#E6D9C2", PIETRA2 = "#CBB894", PRATO = "#A9C08A", ORO = "#D9A93A", BLU = "#3D6A9C";

  function h(i) { var x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); }

  // il tempio: base al centro (x, y), scala s; o.luce = brillio del mosaico (0..1)
  function tempio(x, y, s, o) {
    o = o || {};
    var r = '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')">';
    // corpo centrale con frontone
    r += '<path d="M -170 0 L -170 -300 L 0 -390 L 170 -300 L 170 0 Z" fill="' + PIETRA + '" stroke="' + C.ink + '" stroke-width="5"/>';
    // due torri cilindriche
    [-1, 1].forEach(function (k) {
      var cx = k * 215;
      r += '<rect x="' + (cx - 55) + '" y="-360" width="110" height="360" fill="' + PIETRA2 + '" stroke="' + C.ink + '" stroke-width="5"/>';
      r += '<path d="M ' + (cx - 55) + ' -360 Q ' + cx + ' -430 ' + (cx + 55) + ' -360 Z" fill="' + C.q + '" stroke="' + C.ink + '" stroke-width="5"/>';
      for (var j = 0; j < 3; j++) r += '<rect x="' + (cx - 12) + '" y="' + (-300 + j * 90) + '" width="24" height="46" rx="12" fill="' + C.ink + '" opacity=".75"/>';
      r += '<line x1="' + (cx - 55) + '" y1="-150" x2="' + (cx + 55) + '" y2="-150" stroke="' + C.ink + '" stroke-width="3" opacity=".4"/>';
    });
    // mosaico nella lunetta
    var lu = o.luce || 0;
    r += '<path d="M -120 -150 L -120 -250 A 120 120 0 0 1 120 -250 L 120 -150 Z" fill="' + ORO + '" stroke="' + C.ink + '" stroke-width="5"/>';
    for (var i = 0; i < 26; i++) {
      var tx = -105 + (i % 9) * 26, ty = -240 + Math.floor(i / 9) * 30;
      if (Math.abs(tx) > 105) continue;
      r += '<rect x="' + tx + '" y="' + ty + '" width="20" height="20" fill="' + [BLU, "#F4E2A8", C.q, "#7FA36B"][i % 4] + '" opacity="' + (0.45 + 0.55 * lu * (0.5 + 0.5 * Math.sin(i * 1.7 + lu * 9))) + '"/>';
    }
    // portale e scalini
    r += '<path d="M -55 0 L -55 -110 A 55 55 0 0 1 55 -110 L 55 0 Z" fill="#5A4636" stroke="' + C.ink + '" stroke-width="5"/>';
    r += '<rect x="-200" y="0" width="400" height="18" fill="' + PIETRA2 + '" stroke="' + C.ink + '" stroke-width="4"/>';
    return r + '</g>';
  }
  function palma(x, y, s) {
    var r = '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')"><path d="M -6 0 Q 4 -90 0 -180 L 10 -180 Q 14 -90 8 0 Z" fill="#8A6A44" stroke="' + C.ink + '" stroke-width="3"/>';
    for (var i = 0; i < 7; i++) { var a = -150 + i * 20; r += '<path d="M 5 -180 Q ' + (5 + Math.cos(a * Math.PI / 180) * 60) + ' ' + (-215 + Math.sin(a * Math.PI / 180) * 10) + ' ' + (5 + Math.cos(a * Math.PI / 180) * 95) + ' ' + (-180 - Math.sin(a * Math.PI / 180) * 45) + '" fill="none" stroke="' + C.tree + '" stroke-width="12" stroke-linecap="round"/>'; }
    return r + '</g>';
  }
  function persona(x, y, s, col) {
    return '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')"><circle cx="0" cy="-62" r="13" fill="' + C.ink + '"/><path d="M -16 0 L -12 -44 Q 0 -52 12 -44 L 16 0 Z" fill="' + (col || C.qd) + '" stroke="' + C.ink + '" stroke-width="3"/></g>';
  }
  function timbroRosso(t, t0, testo, x, y, size, rot) {
    var p = P(t, t0, 0.3);
    if (p <= 0) return "";
    var w = testo.length * size * 0.53 + 80;
    return '<g opacity="' + clamp(p * 4) + '" transform="translate(' + x + ',' + y + ') rotate(' + (rot || -8) + ') scale(' + lerp(2.4, 1, eo(p)) + ')"><rect x="' + -w / 2 + '" y="' + -size * 1.1 + '" width="' + w + '" height="' + size * 1.75 + '" rx="14" fill="' + C.card + '" fill-opacity=".9" stroke="' + C.acc + '" stroke-width="8"/>' +
      T(0, size * 0.2, testo, { size: size, fill: C.acc, anchor: "middle", ls: 2 }) + '</g>';
  }
  // emblema stilizzato: stella, ruota dentata, olivo e quercia (fasi 0..1)
  function emblema(x, y, s, fs, fr, fo, fq) {
    var r = '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')">';
    if (fr > 0) {
      var rr = '<g opacity="' + clamp(fr * 3) + '" transform="rotate(' + (1 - eo(fr)) * -90 + ') scale(' + lerp(0.6, 1, eo(fr)) + ')">';
      for (var i = 0; i < 12; i++) rr += '<rect x="-13" y="-118" width="26" height="30" fill="#9AA3A8" stroke="' + C.ink + '" stroke-width="3" transform="rotate(' + i * 30 + ')"/>';
      rr += '<circle r="96" fill="#9AA3A8" stroke="' + C.ink + '" stroke-width="4"/><circle r="70" fill="#C9CFD2" stroke="' + C.ink + '" stroke-width="3"/>';
      for (i = 0; i < 4; i++) rr += '<line x1="0" y1="0" x2="' + Math.cos(i * Math.PI / 2 + 0.785) * 70 + '" y2="' + Math.sin(i * Math.PI / 2 + 0.785) * 70 + '" stroke="' + C.ink + '" stroke-width="6"/>';
      r += rr + '</g>';
    }
    function ramo(k, f, col, foglia) {
      if (f <= 0) return "";
      var g = '<g opacity="' + clamp(f * 3) + '">';
      var n = Math.round(eo(f) * 7);
      g += '<path d="M ' + k * 40 + ' 150 Q ' + k * 175 + ' 90 ' + k * 150 + ' -110" fill="none" stroke="#6B5A3A" stroke-width="7"/>';
      for (var j = 0; j < n; j++) {
        var u = j / 7, px = k * lerp(60, 155, u) , py = lerp(140, -90, u);
        g += foglia ? '<ellipse cx="' + (px + k * 22) + '" cy="' + py + '" rx="24" ry="10" fill="' + col + '" stroke="' + C.ink + '" stroke-width="2" transform="rotate(' + (k * -35) + ' ' + (px + k * 22) + ' ' + py + ')"/>'
          : '<path d="M ' + px + ' ' + py + ' q ' + k * 18 + ' -14 ' + k * 34 + ' -2 q ' + k * -6 + ' 8 ' + k * 4 + ' 14 q ' + k * -20 + ' 6 ' + k * -38 + ' -4 Z" fill="' + col + '" stroke="' + C.ink + '" stroke-width="2"/>';
      }
      return g + '</g>';
    }
    r += ramo(-1, fo, "#7FA36B", true) + ramo(1, fq, "#4E7A3A", false);
    if (fs > 0) {
      var st = "", k2 = lerp(1.8, 1, eo(fs));
      for (var a = 0; a < 10; a++) { var rad = a % 2 ? 26 : 64, an = -Math.PI / 2 + a * Math.PI / 5; st += (a ? " L " : "M ") + (Math.cos(an) * rad).toFixed(1) + " " + (Math.sin(an) * rad).toFixed(1); }
      r += '<g opacity="' + clamp(fs * 3) + '" transform="scale(' + k2 + ')"><path d="' + st + ' Z" fill="#FFFFFF" stroke="' + C.acc + '" stroke-width="7" stroke-linejoin="round"/></g>';
    }
    return r + '</g>';
  }

  // ---------- 1 · GANCIO ----------
  QN.scene.gancio = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + SKY + '"/><rect y="760" width="' + CW + '" height="140" fill="#D8CFC0"/>';
    o += palma(110, 790, 1.15) + palma(880, 800, 1.05);
    o += tempio(520, 770, 0.92 + 0.02 * Math.sin(t * 0.8), { luce: clamp(t / 4) });
    var q = popT(t, A.cattolica1 - 0.15, 0.4);
    if (q.o > 0) o += '<g opacity="' + q.o + '" transform="translate(800,500) scale(' + q.s + ')"><circle r="54" fill="' + C.card + '" stroke="' + C.acc + '" stroke-width="7"/>' + T(0, 24, "?", { size: 76, anchor: "middle", fill: C.acc }) + '</g>';
    var l1 = popT(t, -1, 0.35), l2 = popT(t, A.cavour1 - 0.25, 0.35), l3 = popT(t, A.cattolica1 - 0.75, 0.4);
    var th = lerp(lerp(118, 200, eo(P(t, A.cavour1 - 0.3, 0.3))), 300, eo(P(t, A.cattolica1 - 0.77, 0.3)));
    o += '<g transform="translate(40,40) rotate(-2)">' +
      '<rect width="900" height="' + th + '" rx="26" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5" opacity="' + l1.o + '"/>' +
      G(T(36, 88, "PERCHÉ NEL QUARTIERE PRATI", { size: 60 }), "", l1.o) +
      G(T(36, 172, "IN PIAZZA CAVOUR", { size: 62 }), "", l2.o) +
      G(T(36, 268, 'una chiesa non cattolica<tspan fill="' + C.acc + '">?</tspan>', { f: "Ser", size: 78, fill: C.q }), "", l3.o) + "</g>";
    return o;
  };

  // ---------- 2 · LUOGO: il tempio ----------
  QN.scene.luogo = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + SKY + '"/><rect y="800" width="' + CW + '" height="100" fill="#D8CFC0"/>';
    var z = lerp(1.0, 1.12, eio(P(t, A.siamo, A.anno1914 - A.siamo)));
    o += tempio(490, 810, z, { luce: eo(P(t, A.mosaico1 - 0.3, 1.2)) });
    var tw = P(t, A.torri - 0.2, 0.4);
    if (tw > 0) [-1, 1].forEach(function (k) {
      var cx = 490 + k * 215 * z;
      o += '<g opacity="' + clamp(tw * 2) * (1 - P(t, A.mosaico1 - 0.2, 0.4)) + '"><rect x="' + (cx - 72 * z) + '" y="' + (810 - 450 * z) + '" width="' + 144 * z + '" height="' + 470 * z + '" rx="18" fill="none" stroke="' + C.acc + '" stroke-width="7" stroke-dasharray="18 10"/></g>';
    });
    o += popG(t, A.siamo + 0.4, 250, 110, tag("PIAZZA CAVOUR", C.card, C.q, 46, 20, -3), 0.35);
    o += popG(t, A.tempio1 - 0.1, 700, 110, tag("TEMPIO VALDESE", C.ink, C.card, 46, 20, 3), 0.35);
    o += popG(t, A.torri - 0.1, 490, 220, tag("DUE TORRI", C.card, C.acc, 40, 18, -2), 0.35);
    var mz = popT(t, A.mosaico1 - 0.15, 0.35);
    if (mz.o > 0 && t < A.anno1914 - 0.3) o += '<g opacity="' + mz.o + '" transform="translate(490,470) scale(' + mz.s + ')">' + tag("IL MOSAICO", C.ink, ORO, 40, 18, 2) + '</g>';
    o += QN.timbroSbatte(t, A.anno1914 - 0.3, "8", "FEB", "1914", C.q, 820, 230);
    return o;
  };

  // ---------- 3 · STORIA: Valdo, le valli, 1848, Porta Pia ----------
  QN.scene.storia = function (t) {
    var o = QN.sfondoEpoca(t);
    var c1 = A.valdesi1 - 0.3, c2 = A.anno1848 - 0.35;
    // a) Lione, Valdo
    var fa = 1 - P(t, c1, 0.35);
    if (fa > 0) {
      var a = popG(t, A.lione - 0.15, 260, 120, tag("LIONE", C.card, C.qd, 56, 24, -3), 0.35);
      a += popG(t, A.anno1170 - 0.2, 650, 120, tag("INTORNO AL 1170", C.ink, C.card, 46, 20, 3), 0.35);
      var m = P(t, A.lione + 0.4, 0.5);
      if (m > 0) {
        a += '<g opacity="' + clamp(m * 3) + '" transform="translate(300,690)">' +
          '<path d="M -70 0 L -50 -210 Q 0 -240 50 -210 L 70 0 Z" fill="' + C.q + '" stroke="' + C.ink + '" stroke-width="5"/>' +
          '<circle cx="0" cy="-262" r="44" fill="#E9C9A6" stroke="' + C.ink + '" stroke-width="5"/>' +
          '<path d="M -52 -282 Q 0 -350 52 -282 Z" fill="' + C.qd + '" stroke="' + C.ink + '" stroke-width="4"/></g>';
        a += popG(t, A.valdo - 0.15, 300, 300, tag("VALDO", C.card, C.ink, 48, 20, -2), 0.35);
        // le monete che vanno via
        var cf = P(t, A.valdo + 0.6, 1.4);
        for (var i = 0; i < 9; i++) {
          var px = lerp(380, 520 + h(i) * 380, eo(cf)), py = lerp(560, 760 - h(i + 3) * 520, eo(cf)) + Math.pow(cf, 2) * 200 * h(i + 7);
          if (cf < 1) a += '<circle cx="' + px + '" cy="' + py + '" r="17" fill="' + ORO + '" stroke="' + C.ink + '" stroke-width="3" opacity="' + (1 - cf * 0.6) + '"/>';
        }
        var lb = popT(t, A.vangelo - 0.25, 0.4);
        if (lb.o > 0) a += '<g opacity="' + lb.o + '" transform="translate(680,520) rotate(-4) scale(' + lb.s + ')"><path d="M -150 -90 Q -75 -120 0 -90 Q 75 -120 150 -90 L 150 90 Q 75 60 0 90 Q -75 60 -150 90 Z" fill="#FBF7EE" stroke="' + C.ink + '" stroke-width="5"/><line x1="0" y1="-90" x2="0" y2="90" stroke="' + C.ink + '" stroke-width="4"/>' +
          [-1, 1].map(function (k) { var s = ""; for (var j = 0; j < 5; j++) s += '<line x1="' + k * 25 + '" y1="' + (-55 + j * 25) + '" x2="' + k * 125 + '" y2="' + (-55 + j * 25) + '" stroke="#9A8A70" stroke-width="5"/>'; return s; }).join("") +
          T(0, 140, "il Vangelo", { f: "Ser", size: 44, anchor: "middle", fill: C.qd }) + '</g>';
        a += timbroRosso(t, A.scomunicato - 0.1, "SCOMUNICATO", 640, 760, 50, -7);
      }
      o += '<g opacity="' + fa + '">' + a + '</g>';
    }
    // b) le valli del Piemonte
    var fb = P(t, c1, 0.35) * (1 - P(t, c2, 0.35));
    if (fb > 0) {
      var b = "";
      b += '<path d="M 0 720 L 160 330 L 300 560 L 470 250 L 640 540 L 790 300 L 980 640 L 980 900 L 0 900 Z" fill="#B9A988" stroke="' + C.ink + '" stroke-width="5"/>';
      b += '<path d="M 0 800 L 230 520 L 420 720 L 600 470 L 820 700 L 980 560 L 980 900 L 0 900 Z" fill="#9C8C6A" stroke="' + C.ink + '" stroke-width="5"/>';
      b += '<path d="M 410 250 L 470 250 L 530 320 L 470 300 Z M 730 300 L 790 300 L 840 360 Z" fill="#FBF7EE" opacity=".9"/>';
      for (i = 0; i < 6; i++) {
        var q = clamp(P(t, A.valdesi1 + 0.2 + i * 0.25, 0.3));
        if (q > 0) b += '<g opacity="' + q + '">' + persona(170 + i * 125 + h(i) * 30, 830 - h(i + 2) * 40, 0.9, C.qd) + '</g>';
      }
      b += popG(t, A.perseguitati - 0.15, 490, 150, tag("PERSEGUITATI PER SECOLI", C.card, C.acc, 46, 20, -2), 0.35);
      b += popG(t, A.piemonte - 0.35, 490, 640, tag("VALLI DEL PIEMONTE", C.ink, C.card, 42, 18, 3), 0.35);
      o += '<g opacity="' + fb + '">' + b + '</g>';
    }
    // c) 1848 e Porta Pia
    var fc = P(t, c2, 0.35);
    if (fc > 0) {
      var c = "";
      var k1 = popT(t, A.anno1848 - 0.3, 0.4);
      if (k1.o > 0) c += '<g opacity="' + k1.o + '" transform="translate(240,250) rotate(-4) scale(' + k1.s + ')"><rect x="-200" y="-120" width="400" height="220" rx="24" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="6"/>' + T(0, 10, "1848", { size: 110, anchor: "middle", fill: C.qd, ls: 4 }) + T(0, 72, "diritti civili", { f: "Ser", size: 44, anchor: "middle", fill: "#6E5940" }) + '</g>';
      var g = P(t, A.roma1 - 0.3, 0.5);
      if (g > 0) {
        c += '<g opacity="' + clamp(g * 2) + '" transform="translate(720,730) scale(0.9)">' +
          '<rect x="-230" y="-330" width="460" height="330" fill="' + PIETRA + '" stroke="' + C.ink + '" stroke-width="5"/>' +
          '<path d="M -80 0 L -80 -170 A 80 80 0 0 1 80 -170 L 80 0 Z" fill="#5A4636" stroke="' + C.ink + '" stroke-width="5"/>' +
          '<path d="M -230 -330 L 230 -330 L 200 -380 L -200 -380 Z" fill="' + PIETRA2 + '" stroke="' + C.ink + '" stroke-width="5"/>';
        var br = eo(P(t, A.porta - 0.1, 0.4));
        if (br > 0) c += '<path d="M 130 -330 L 230 -330 L 230 ' + lerp(-330, -120, br) + ' L 190 ' + lerp(-330, -170, br) + ' L 150 ' + lerp(-330, -240, br) + ' Z" fill="#EADFC8" stroke="' + C.ink + '" stroke-width="4"/>';
        c += '</g>';
        c += popG(t, A.porta - 0.1, 720, 330, tag("PORTA PIA · 1870", C.card, C.acc, 46, 20, 3), 0.35);
      }
      o += '<g opacity="' + fc + '">' + c + '</g>';
    }
    return o;
  };

  // ---------- 4 · PRATI 1910: la scelta e il progetto ----------
  QN.scene.prati = function (t) {
    var cut = A.vogliono - 0.3;
    var o = "";
    var fa = 1 - P(t, cut, 0.35);
    if (fa > 0) {
      var a = '<rect width="' + CW + '" height="' + CH + '" fill="#EEF0E2"/>';
      a += '<path d="M 980 60 C 820 80 760 180 790 310 C 820 440 900 540 860 670 C 830 780 700 840 600 930" fill="none" stroke="' + C.water + '" stroke-width="60" stroke-linecap="round"/>';
      a += T(860, 470, "Tevere", { f: "Ser", size: 40, anchor: "middle", fill: "#3D6A9C" });
      var gr = eo(P(t, A.anno1910 + 0.1, 1.0));
      for (var r = 0; r < 5; r++) for (var c = 0; c < 5; c++) {
        var q = clamp(gr * 25 - (r * 5 + c));
        if (q > 0) a += '<rect x="' + (220 + c * 104) + '" y="' + (170 + r * 104) + '" width="86" height="86" rx="8" fill="#DCDDC8" stroke="#B9BAA4" stroke-width="2" opacity="' + q + '"/>';
      }
      a += '<path d="M 40 900 L 40 760 L 180 720 L 260 900 Z" fill="#CBB894" stroke="' + C.ink + '" stroke-width="3" opacity=".8"/>' + T(120, 840, "Vaticano", { f: "Ser", size: 34, anchor: "middle", fill: C.qd });
      a += popG(t, A.anno1910 - 0.2, 300, 100, tag("1910", C.card, C.q, 64, 26, -3), 0.35);
      a += popG(t, A.scelgono - 0.1, 520, 100, tag("PRATI", C.ink, C.card, 56, 24, 3), 0.35);
      var pin = popT(t, A.scelgono + 0.2, 0.4);
      if (pin.o > 0) a += '<g opacity="' + pin.o + '" transform="translate(586,430) scale(' + pin.s + ')"><path d="M 0 0 C -40 -50 -40 -110 0 -110 C 40 -110 40 -50 0 0 Z" fill="' + C.acc + '" stroke="' + C.ink + '" stroke-width="4"/><circle cx="0" cy="-74" r="14" fill="' + C.card + '"/></g>' + popG(t, A.scelgono + 0.4, 586, 500, T(0, 0, "piazza Cavour", { f: "Ser", size: 42, anchor: "middle", fill: C.qd }), 0.35);
      o += '<g opacity="' + fa + '">' + a + '</g>';
    }
    var fb = P(t, cut, 0.35);
    if (fb > 0) {
      var b = '<rect width="' + CW + '" height="' + CH + '" fill="' + SKY + '"/><rect y="820" width="' + CW + '" height="80" fill="#D8CFC0"/>';
      var big = eio(P(t, A.grande - 0.3, 0.7));
      b += tempio(490, 830, lerp(0.72, 0.98, big), { luce: 0.6 });
      b += popG(t, A.chiesa2 - 0.15, 230, 150, tag("CHIESA? SÌ", C.card, C.tree2, 46, 20, -3), 0.35);
      b += popG(t, A.cattolica2 - 0.15, 740, 150, tag("CATTOLICA? NO", C.card, C.acc, 46, 20, 3), 0.35);
      var pc = P(t, A.piccola - 0.6, 0.6);
      for (var i = 0; i < 5; i++) { var qq = clamp(pc * 5 - i); if (qq > 0) b += '<g opacity="' + qq + '">' + persona(330 + i * 80, 880, 0.85, [C.q, C.qd, "#3D6A9C", C.tree2, C.q][i]) + '</g>'; }
      b += popG(t, A.grande - 0.1, 170, 300, tag("GRANDE", C.card, C.ink, 44, 18, -4), 0.35);
      b += popG(t, A.piccola - 0.3, 780, 300, T(0, 0, "comunità piccola", { f: "Ser", size: 44, anchor: "middle", fill: C.qd }), 0.35);
      o += '<g opacity="' + fb + '">' + b + '</g>';
    }
    return o;
  };

  // ---------- 5 · IL DETTAGLIO: Paschetto e l'emblema ----------
  QN.scene.dettaglio = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.card + '"/>' + QN.retino(CW, CH, 0.05);
    var a1 = 1 - P(t, A.mosaico2 - 0.3, 0.3);
    if (a1 > 0) o += '<g opacity="' + a1 + '">' + popG(t, A.dett + 0.05, 490, 450, tag("IL DETTAGLIO", C.card, C.acc, 64, 28, -4), 0.35) + '</g>';
    // la vetrata
    var vw = P(t, A.mosaico2 - 0.3, 0.5);
    if (vw > 0) {
      var v = '<g opacity="' + clamp(vw * 2) + '" transform="translate(250,560)">';
      v += '<path d="M -130 230 L -130 -150 A 130 130 0 0 1 130 -150 L 130 230 Z" fill="#2E3A4A" stroke="' + C.ink + '" stroke-width="8"/>';
      var cols = [BLU, ORO, C.q, "#7FA36B", "#F4E2A8", "#C9A0C0"], k = 0;
      for (var yy = -230; yy < 220; yy += 58) for (var xx = -120; xx < 120; xx += 60) {
        var inside = yy > -150 || Math.hypot(xx + 30, yy + 29 + 150) < 118;
        if (!inside) { k++; continue; }
        var f = clamp(vw * 3 - h(k) * 1.5);
        v += '<rect x="' + xx + '" y="' + yy + '" width="56" height="54" fill="' + cols[k % 6] + '" opacity="' + (0.25 + 0.75 * f) + '" stroke="#1E2833" stroke-width="4"/>';
        k++;
      }
      v += '</g>';
      o += v;
    }
    o += popG(t, A.vetrate - 0.1, 250, 860, tag("LE VETRATE", C.card, C.q, 40, 18, -2), 0.35);
    var nc = popT(t, A.paschetto - 0.3, 0.4);
    if (nc.o > 0) o += '<g opacity="' + nc.o + '" transform="translate(660,150) rotate(2) scale(' + nc.s + ')"><rect x="-260" y="-80" width="520" height="150" rx="22" fill="#FBF7EE" stroke="' + C.ink + '" stroke-width="5"/>' + T(0, -6, "PAOLO PASCHETTO", { size: 52, anchor: "middle", ls: 2 }) + T(0, 46, "1885 – 1963", { f: "Ser", size: 38, anchor: "middle", fill: C.qd }) + '</g>';
    // l'emblema che si compone
    var fs = P(t, A.stella - 0.2, 0.4), fr = P(t, A.ruota - 0.25, 0.5), fo = P(t, A.olivo - 0.25, 0.6), fq = P(t, A.quercia - 0.25, 0.6);
    var base = P(t, A.emblema1 - 0.2, 0.4);
    if (base > 0) o += '<circle cx="680" cy="560" r="' + lerp(60, 205, eo(base)) + '" fill="#FBF7EE" stroke="' + C.ink + '" stroke-width="4" stroke-dasharray="10 10" opacity="' + clamp(base * 2) * (1 - clamp(fr * 2)) + '"/>';
    o += emblema(680, 560, 1.05, fs, fr, fo, fq);
    o += popG(t, A.emblema1 - 0.1, 680, 830, tag("L'EMBLEMA DELLA REPUBBLICA", C.card, C.ink, 36, 16, 2), 0.35);
    return o;
  };

  // ---------- 6 · OGGI: la mostra ----------
  QN.scene.oggi = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="#EDE6DA"/><rect y="760" width="' + CW + '" height="140" fill="#C9B89A"/>';
    var p = popT(t, A.mostra - 0.6, 0.45);
    if (p.o > 0) {
      o += '<g opacity="' + p.o + '" transform="translate(470,480) scale(' + 0.86 * p.s + ')"><rect x="-260" y="-330" width="520" height="660" fill="#FBF7EE" stroke="' + C.ink + '" stroke-width="8"/>' +
        '<rect x="-230" y="-300" width="460" height="600" fill="none" stroke="' + C.q + '" stroke-width="4"/>' +
        T(0, -230, "SOTTO UNA", { size: 50, anchor: "middle", fill: C.ink, ls: 3 }) + T(0, -175, "BUONA STELLA", { size: 50, anchor: "middle", fill: C.ink, ls: 3 }) +
        emblema(0, 20, 0.7, 1, 1, 1, 1) +
        T(0, 210, "Casina delle Civette", { f: "Ser", size: 38, anchor: "middle", fill: C.qd }) +
        T(0, 262, "27 MAR – 27 SET 2026", { size: 32, anchor: "middle", fill: C.ink, ls: 1 }) + '</g>';
    }
    o += popG(t, A.villa - 0.15, 250, 95, tag("VILLA TORLONIA", C.card, C.q, 46, 20, -3), 0.35);
    var b = popT(t, A.fino + 0.9, 0.4);
    if (b.o > 0) o += '<g opacity="' + b.o + '" transform="translate(855,150) rotate(8) scale(' + 0.85 * b.s + ')"><circle r="92" fill="' + C.acc + '" stroke="' + C.ink + '" stroke-width="5"/>' + T(0, 6, "80", { size: 70, anchor: "middle", fill: C.card }) + T(0, 46, "ANNI", { size: 30, anchor: "middle", fill: C.card, ls: 2 }) + '</g>';
    return o;
  };

  // ---------- 7 · RISPOSTA ----------
  QN.scene.risposta = function (t) {
    // a sinistra le valli nascoste (scuro), a destra il tempio alla luce
    var o = '<rect width="490" height="430" fill="#3A3F4A"/><path d="M 0 330 L 120 170 L 230 300 L 360 140 L 490 290 L 490 430 L 0 430 Z" fill="#555A62" stroke="' + C.ink + '" stroke-width="4"/>';
    var fl = 0.8 + 0.2 * Math.sin(t * 9);
    o += '<rect x="230" y="320" width="16" height="44" fill="#FBF7EE"/><ellipse cx="238" cy="306" rx="' + 9 * fl + '" ry="' + 16 * fl + '" fill="' + ORO + '"/><circle cx="238" cy="320" r="60" fill="' + ORO + '" opacity=".15"/>';
    o += '<rect x="490" width="490" height="430" fill="' + SKY + '"/><rect x="490" y="370" width="490" height="60" fill="#D8CFC0"/>';
    o += tempio(735, 380, 0.68, { luce: 0.7 + 0.3 * Math.sin(t * 2) });
    o += '<line x1="490" y1="0" x2="490" y2="430" stroke="' + C.ink + '" stroke-width="5"/>';
    o += '<rect y="430" width="' + CW + '" height="470" fill="' + C.card + '" opacity=".97"/><line x1="0" y1="430" x2="' + CW + '" y2="430" stroke="' + C.ink + '" stroke-width="5"/>';
    o += popG(t, A.risp - 0.05, 490, 545, QN.marchio(0, 0, 100, { anchor: "middle", maxW: 880 }), 0.35);
    o += popG(t, A.nascosti - 0.4, 490, 652, T(0, 0, "dopo secoli nascosti", { f: "Ser", size: 66, fill: C.qd, anchor: "middle" }), 0.35);
    o += popG(t, A.valdesi3 - 0.4, 490, 755, T(0, 0, "A ROMA, FINALMENTE", { size: 62, anchor: "middle", ls: 2 }), 0.35);
    o += popG(t, A.riconoscere - 0.35, 490, 852, T(0, 0, "si fanno riconoscere", { f: "Ser", size: 64, fill: C.q, anchor: "middle" }), 0.35);
    return o;
  };
})();
