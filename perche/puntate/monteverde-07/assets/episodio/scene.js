/* ==========================================================================
   "Perché trasloca?" n.7 · MONTEVERDE — il mercato di via Niccolini
   Cartolina 980 × 900 px, t = secondi del video.
   ========================================================================== */
(function () {
  "use strict";
  var C = QN.C, A = QN.A, CW = QN.CW, CH = QN.CH;
  var clamp = QN.clamp, lerp = QN.lerp, P = QN.P, eo = QN.eo;
  var T = QN.T, G = QN.G, popT = QN.popT, popG = QN.popG, tag = QN.tag;

  QN.periodo = function (t) {
    if (t >= A.y1938 - 0.3 && t < A.torniamo) return { testo: "1938", colore: C.qd };
    if (t >= A.torniamo && t < A.vecchiasede) return { testo: "2026", colore: C.qd };
    if (t >= A.vecchiasede && t < A.risp) return { testo: "PROGETTO", colore: C.acc };
    return { testo: "OGGI", colore: C.tree2 };
  };

  var SKY = "#D6E6EE", NOTTE = "#2E2A45", SUOLO = "#CFC6B4", LASTRE = "#E2DACB", LEGNO = "#C98A62", LEGNO2 = "#A86E4B";
  var PELLE = "#E8C3A0", ORO = "#E9C25A", ORO2 = "#C9A23A", GRIGIO = "#9AA3B5", AULA = "#EEE7F3", PANCA = "#C9A27A";
  var MAPPA = "#EFE9DC", ISOLATO = "#E2D8C2";

  function h(i) { var x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); }
  function mix(a, b, p) {
    var pa = [1, 3, 5].map(function (i) { return parseInt(a.substr(i, 2), 16); }), pb = [1, 3, 5].map(function (i) { return parseInt(b.substr(i, 2), 16); });
    return "rgb(" + pa.map(function (v, i) { return Math.round(lerp(v, pb[i], p)); }).join(",") + ")";
  }

  // banco del mercato con tenda a righe; f = frutta (0→1), v = verdura (0→1)
  var TENDE = [C.acc, "#5E8F47", C.q, "#E8843A"];
  function banco(x, y, s, k, f, v) {
    var col = TENDE[k % 4], o = '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')">';
    o += '<rect x="-118" y="-200" width="12" height="200" fill="' + C.ink + '"/><rect x="106" y="-200" width="12" height="200" fill="' + C.ink + '"/>';
    for (var i = 0; i < 6; i++) o += '<rect x="' + (-132 + i * 44) + '" y="-226" width="44" height="46" fill="' + (i % 2 ? "#FBF7EE" : col) + '"/>';
    for (var j = 0; j < 6; j++) o += '<path d="M ' + (-132 + j * 44) + ' -180 a 22 22 0 0 0 44 0 Z" fill="' + (j % 2 ? "#FBF7EE" : col) + '" stroke="' + C.ink + '" stroke-width="3"/>';
    o += '<rect x="-132" y="-226" width="264" height="46" fill="none" stroke="' + C.ink + '" stroke-width="4"/>';
    o += '<rect x="-124" y="-80" width="248" height="80" fill="' + LEGNO + '" stroke="' + C.ink + '" stroke-width="4"/><line x1="-124" y1="-50" x2="124" y2="-50" stroke="' + LEGNO2 + '" stroke-width="4"/>';
    var frutti = ["#E8843A", "#E0533D", "#F2C94C"];
    for (var c = 0; c < 3; c++) {
      var cx = -84 + c * 84;
      o += '<rect x="' + (cx - 34) + '" y="-112" width="68" height="34" fill="' + LEGNO2 + '" stroke="' + C.ink + '" stroke-width="3"/>';
      var isVerd = (c + k) % 3 === 1, p = isVerd ? v : f;
      if (p > 0) {
        if (isVerd) o += '<g opacity="' + clamp(p * 3) + '" transform="translate(' + cx + ',-112) scale(' + QN.bk(p) + ')"><path d="M -26 0 Q -20 -34 -4 -30 Q 0 -44 10 -30 Q 26 -36 26 0 Z" fill="#5E8F47" stroke="' + C.ink + '" stroke-width="3"/><path d="M -6 0 L -2 -22 M 10 0 L 12 -20" stroke="#3E6B33" stroke-width="3"/></g>';
        else for (var b = 0; b < 3; b++) o += '<circle cx="' + (cx - 18 + b * 18) + '" cy="' + (-120 + (b % 2) * -8) + '" r="' + (13 * QN.bk(p)) + '" fill="' + frutti[(c + b + k) % 3] + '" stroke="' + C.ink + '" stroke-width="3" opacity="' + clamp(p * 3) + '"/>';
      }
    }
    return o + '</g>';
  }
  // persona semplice; gr = grembiule (commerciante), mano = braccio alzato (0→1)
  function persona(x, y, s, col, gr, mano) {
    var o = '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')">';
    if (mano > 0) o += '<path d="M 22 -78 L ' + lerp(34, 30, mano) + ' ' + lerp(-40, -150, mano) + '" stroke="' + C.ink + '" stroke-width="12" stroke-linecap="round"/><path d="M 22 -78 L ' + lerp(34, 30, mano) + ' ' + lerp(-40, -150, mano) + '" stroke="' + col + '" stroke-width="6" stroke-linecap="round"/>';
    o += '<path d="M -32 0 L -32 -62 Q -32 -92 0 -92 Q 32 -92 32 -62 L 32 0 Z" fill="' + col + '" stroke="' + C.ink + '" stroke-width="4"/>';
    if (gr) o += '<path d="M -18 -70 L 18 -70 L 22 0 L -22 0 Z" fill="#FBF7EE" stroke="' + C.ink + '" stroke-width="3"/>';
    o += '<circle cx="0" cy="-114" r="22" fill="' + PELLE + '" stroke="' + C.ink + '" stroke-width="4"/>';
    return o + '</g>';
  }
  function fumetto(x, y, s, t, i) {
    var d = "";
    for (var k = 0; k < 3; k++) d += '<circle cx="' + (-22 + k * 22) + '" cy="0" r="6" fill="' + C.ink + '" opacity="' + (0.35 + 0.65 * clamp(Math.sin(t * 6 - k - i) * 0.5 + 0.5)) + '"/>';
    return '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')"><path d="M -60 -34 Q -60 -50 -44 -50 L 44 -50 Q 60 -50 60 -34 L 60 22 Q 60 38 44 38 L -6 38 L -24 60 L -22 38 L -44 38 Q -60 38 -60 22 Z" fill="#FBF7EE" stroke="' + C.ink + '" stroke-width="4"/><g transform="translate(0,-6)">' + d + '</g></g>';
  }
  function moneta(x, y, r, label) {
    return '<g transform="translate(' + x + ',' + y + ')"><circle cx="8" cy="10" r="' + r + '" fill="' + C.ink + '"/><circle r="' + r + '" fill="' + ORO + '" stroke="' + C.ink + '" stroke-width="5"/>' +
      '<circle r="' + r * 0.82 + '" fill="none" stroke="' + ORO2 + '" stroke-width="5"/>' +
      T(0, -r * 0.2, "€", { size: r * 0.42, anchor: "middle", fill: C.ink }) + T(0, r * 0.38, label, { size: r * 0.42, anchor: "middle", fill: C.ink, ls: 1 }) + '</g>';
  }
  function targa(text, size) {
    var w = text.length * size * 0.56 + 90, hh = size * 1.9;
    return '<rect x="' + -w / 2 + '" y="' + -hh / 2 + '" width="' + w + '" height="' + hh + '" rx="6" fill="#EFE6D2" stroke="' + C.ink + '" stroke-width="5"/>' +
      '<rect x="' + (-w / 2 + 12) + '" y="' + (-hh / 2 + 12) + '" width="' + (w - 24) + '" height="' + (hh - 24) + '" fill="none" stroke="#BDB29A" stroke-width="3"/>' +
      T(0, size * 0.36, text, { size: size, anchor: "middle", fill: "#3A3340", ls: 2 });
  }
  function pin(x, y, s, col) {
    return '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')"><path d="M 0 0 Q -44 -54 -44 -84 A 44 44 0 1 1 44 -84 Q 44 -54 0 0 Z" fill="' + col + '" stroke="' + C.ink + '" stroke-width="5"/><circle cx="0" cy="-86" r="16" fill="#FBF7EE" stroke="' + C.ink + '" stroke-width="4"/></g>';
  }
  function panchina(x, y, s) {
    return '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')"><rect x="-70" y="-46" width="140" height="14" rx="4" fill="' + LEGNO + '" stroke="' + C.ink + '" stroke-width="3"/><rect x="-74" y="-22" width="148" height="14" rx="4" fill="' + LEGNO + '" stroke="' + C.ink + '" stroke-width="3"/>' +
      '<rect x="-60" y="-8" width="8" height="30" fill="' + C.ink + '"/><rect x="52" y="-8" width="8" height="30" fill="' + C.ink + '"/></g>';
  }
  function lampione(x, y, s, luce) {
    var o = '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')">';
    if (luce > 0) o += '<circle cx="0" cy="-230" r="70" fill="#F7D774" opacity="' + 0.35 * luce + '"/>';
    return o + '<rect x="-6" y="-220" width="12" height="220" fill="' + C.ink + '"/><path d="M -26 -222 L 26 -222 L 16 -250 L -16 -250 Z" fill="' + mix("#B9B3A6", "#F7D774", luce) + '" stroke="' + C.ink + '" stroke-width="4"/></g>';
  }
  // il vecchio capannone del mercato; ser = serrande abbassate (0→1)
  function capannone(ser) {
    var o = '<path d="M 150 500 L 200 430 L 780 430 L 830 500 Z" fill="#9C8F86" stroke="' + C.ink + '" stroke-width="5"/>';
    for (var i = 0; i < 12; i++) o += '<line x1="' + (215 + i * 48) + '" y1="436" x2="' + (205 + i * 52) + '" y2="496" stroke="#7E726A" stroke-width="4"/>';
    o += '<rect x="170" y="500" width="640" height="200" fill="#D8CDB9" stroke="' + C.ink + '" stroke-width="5"/>';
    for (var b = 0; b < 5; b++) {
      var bx = 190 + b * 124, hh = lerp(70, 172, ser);
      o += '<rect x="' + bx + '" y="514" width="104" height="172" fill="#5C5560" stroke="' + C.ink + '" stroke-width="3"/>';
      o += '<rect x="' + bx + '" y="514" width="104" height="' + hh + '" fill="' + GRIGIO + '" stroke="' + C.ink + '" stroke-width="3"/>';
      for (var l = 1; l * 14 < hh; l++) o += '<line x1="' + (bx + 4) + '" y1="' + (514 + l * 14) + '" x2="' + (bx + 100) + '" y2="' + (514 + l * 14) + '" stroke="#7E8798" stroke-width="2"/>';
    }
    // crepe e macchie: è vecchio
    o += '<path d="M 300 430 L 320 470 L 306 496" fill="none" stroke="' + C.ink + '" stroke-width="3"/><path d="M 720 500 L 740 540 L 728 580" fill="none" stroke="' + C.ink + '" stroke-width="3"/>';
    return o;
  }
  // il nuovo mercato: pensilina, banchi, tavolini; banchi = quanti (0→6), extra = banchi a rotazione, tav = tavolini, luce = sera
  function mercatoNuovo(t, banchi, extra, tav, luce) {
    var o = '<rect x="70" y="420" width="840" height="34" rx="8" fill="#FBF7EE" stroke="' + C.ink + '" stroke-width="5"/>';
    for (var c = 0; c < 5; c++) o += '<rect x="' + (96 + c * 194) + '" y="454" width="14" height="250" fill="' + C.ink + '"/>';
    if (luce > 0) for (var l = 0; l < 14; l++) o += '<circle cx="' + (100 + l * 60) + '" cy="' + (466 + (l % 2) * 8) + '" r="9" fill="#F7D774" stroke="' + C.ink + '" stroke-width="2" opacity="' + luce + '"/>';
    for (var i = 0; i < 6; i++) {
      var k = clamp(banchi - i);
      if (k > 0) o += '<g opacity="' + clamp(k * 3) + '">' + banco(145 + i * 138, 700, 0.5 * QN.bk(k), i, 1, 1) + '</g>';
    }
    for (var e = 0; e < 2; e++) {
      if (extra <= 0) break;
      var on = clamp(Math.sin(t * 2.2 + e * Math.PI) * 1.6 + 0.6) * extra;
      o += '<g opacity="' + (0.25 + 0.75 * on) + '">' + banco(e ? 830 : 150, 880, 0.42, e + 2, 1, 1) + '</g>';
    }
    if (tav > 0) for (var j = 0; j < 3; j++) {
      var tx = 360 + j * 130, kk = clamp(tav * 3 - j);
      if (kk <= 0) continue;
      o += '<g opacity="' + clamp(kk * 2) + '"><rect x="' + (tx - 40) + '" y="812" width="80" height="12" rx="4" fill="#FBF7EE" stroke="' + C.ink + '" stroke-width="3"/><rect x="' + (tx - 4) + '" y="824" width="8" height="56" fill="' + C.ink + '"/>' +
        persona(tx - 56, 884, 0.55, TENDE[(j + 1) % 4], false, 0) + persona(tx + 56, 884, 0.55, TENDE[(j + 2) % 4], false, 0) + '</g>';
    }
    return o;
  }

  // ---------- 1 · GANCIO ----------
  QN.scene.gancio = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + SKY + '"/><rect y="800" width="' + CW + '" height="100" fill="' + SUOLO + '"/>';
    o += banco(170, 830, 0.95, 0, 1, 1) + banco(490, 830, 0.95, 1, 1, 1) + banco(810, 830, 0.95, 2, 1, 1);
    var l1 = popT(t, -1, 0.35), l2 = popT(t, A.monteverde1 - 0.3, 0.35), l3 = popT(t, A.lascia - 0.5, 0.4);
    var th = lerp(lerp(118, 200, eo(P(t, A.monteverde1 - 0.35, 0.3))), 300, eo(P(t, A.lascia - 0.55, 0.3)));
    o += '<g transform="translate(40,70) rotate(-2)">' +
      '<rect width="900" height="' + th + '" rx="26" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5" opacity="' + l1.o + '"/>' +
      G(T(36, 88, "PERCHÉ IL MERCATO", { size: 62 }), "", l1.o) +
      G(T(36, 172, "DI MONTEVERDE VECCHIO", { size: 62 }), "", l2.o) +
      G(T(36, 268, 'lascia via Niccolini<tspan fill="' + C.acc + '">?</tspan>', { f: "Ser", size: 64, fill: C.q }), "", l3.o) + "</g>";
    return o;
  };

  // ---------- 2 · LUOGO: i banchi di via Niccolini, dal 1938 ----------
  QN.scene.luogo = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + SKY + '"/><rect y="790" width="' + CW + '" height="110" fill="' + SUOLO + '"/>';
    var fr = P(t, A.frutta - 0.3, 0.4), vd = P(t, A.verdura - 0.3, 0.4);
    for (var i = 0; i < 3; i++) {
      var b = popT(t, A.siamo - 0.1 + i * 0.12, 0.4);
      if (b.o > 0) o += '<g opacity="' + b.o + '">' + banco(170 + i * 320, 810, 0.95 * (0.7 + 0.3 * b.s), i, fr, vd) + '</g>';
    }
    var ch = popT(t, A.chiacchiere - 0.3, 0.4);
    if (ch.o > 0) {
      o += '<g opacity="' + ch.o + '">' + persona(330, 900, 0.8, C.q, false, 0) + persona(650, 900, 0.8, "#5E8F47", true, 0) + '</g>';
      o += popG(t, A.chiacchiere - 0.2, 300, 520, fumetto(0, 0, 1, t, 0), 0.35) + popG(t, A.chiacchiere + 0.1, 680, 520, fumetto(0, 0, 1, t, 1), 0.35);
    }
    var a = 1 - P(t, A.rionale - 0.6, 0.3);
    if (a > 0) o += '<g opacity="' + a + '">' + popG(t, A.siamo + 0.1, 490, 170, tag("MONTEVERDE VECCHIO", C.card, C.q, 56, 34, -3), 0.35) +
      popG(t, A.niccolini2 - 0.4, 490, 290, T(0, 0, "via Niccolini", { f: "Ser", size: 60, anchor: "middle", fill: C.qd }), 0.35) + '</g>';
    var mr = 1 - P(t, A.frutta - 0.6, 0.3);
    if (mr > 0) o += '<g opacity="' + mr + '">' + popG(t, A.rionale - 0.3, 420, 190, tag("MERCATO RIONALE", C.card, C.ink, 54, 30, -2), 0.35) + '</g>';
    o += popG(t, A.frutta - 0.25, 200, 390, tag("FRUTTA", C.card, "#E8843A", 44, 22, -3), 0.3);
    o += popG(t, A.verdura - 0.25, 470, 340, tag("VERDURA", C.card, "#5E8F47", 44, 22, 2), 0.3);
    o += popG(t, A.chiacchiere - 0.25, 750, 390, tag("CHIACCHIERE", C.card, C.q, 44, 22, -2), 0.3);
    o += QN.timbroSbatte(t, A.y1938 - 0.1, "", "", "1938", C.qd);
    return o;
  };

  // ---------- 3 · GIUGNO 2026: l'Assemblea capitolina, poi la mappa ----------
  QN.scene.storia = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + AULA + '"/>';
    var m = P(t, A.andra - 0.4, 0.4);
    if (m < 1) {
      var g = "";
      var au = P(t, A.assemblea - 0.4, 0.5);
      if (au > 0) {
        var rr = [380, 300, 220], cols = [C.q, "#5E8F47", "#E8843A", "#4F6D8F", C.acc];
        for (var r = 0; r < 3; r++) {
          g += '<path d="M ' + (490 - rr[r] - 20) + ' 920 A ' + (rr[r] + 20) + ' ' + (rr[r] + 20) + ' 0 0 1 ' + (490 + rr[r] + 20) + ' 920" fill="none" stroke="' + PANCA + '" stroke-width="26"/>';
          for (var i = 0; i < 8; i++) {
            var th = Math.PI + ((i + 0.5) / 8) * Math.PI, n = r * 8 + i;
            var x = 490 + rr[r] * Math.cos(th), y = 920 + rr[r] * Math.sin(th);
            var kk = clamp(au * 3 - (n % 8) * 0.2);
            var mano = eo(P(t, A.approva - 0.1 + h(n) * 0.9, 0.3));
            if (kk > 0) g += '<g opacity="' + clamp(kk * 2) + '">' + persona(x, y + 10, 0.5, cols[n % 5], false, mano) + '</g>';
          }
        }
        g = '<g opacity="' + clamp(au * 2) + '">' + g + '</g>';
      }
      var tx = 1 - P(t, A.voti24 - 0.6, 0.3);
      if (tx > 0) g += '<g opacity="' + tx + '">' + popG(t, A.assemblea - 0.2, 450, 200, tag("ASSEMBLEA CAPITOLINA", C.card, C.q, 48, 30, -2), 0.35) + '</g>';
      g += popG(t, A.voti24 - 0.3, 470, 230, tag("24 VOTI A FAVORE", C.card, C.acc, 60, 34, -3), 0.35);
      o += '<g opacity="' + (1 - m) + '">' + g + '</g>';
    }
    if (m > 0) {
      var g2 = '<rect width="' + CW + '" height="' + CH + '" fill="' + MAPPA + '"/>';
      // isolati schematici
      for (var ix = 0; ix < 5; ix++) for (var iy = 0; iy < 5; iy++) g2 += '<rect x="' + (20 + ix * 196 + (iy % 2) * 30) + '" y="' + (360 + iy * 120) + '" width="160" height="90" rx="10" fill="' + ISOLATO + '"/>';
      var pa = popT(t, A.andra - 0.3, 0.4), pb = popT(t, A.poco + 0.5, 0.4);
      var fr = eo(P(t, A.poco - 0.2, 1.0));
      if (fr > 0) g2 += '<path d="M 270 600 Q 470 430 ' + lerp(270, 680, fr) + ' ' + lerp(600, 560, fr) + '" fill="none" stroke="' + C.acc + '" stroke-width="9" stroke-dasharray="18 12" stroke-linecap="round"/>';
      if (pa.o > 0) g2 += '<g opacity="' + pa.o + '">' + pin(270, 640, 0.9 * pa.s, C.qd) + '</g>';
      if (pb.o > 0) g2 += '<g opacity="' + pb.o + '">' + pin(690, 600, 1.0 * pb.s, C.acc) + '</g>';
      var pl = 1 - P(t, A.torre - 0.8, 0.3);
      if (pl > 0) g2 += '<g opacity="' + pl + '">' + popG(t, A.poco - 0.3, 490, 210, T(0, 0, "poco più in là", { f: "Ser", size: 60, anchor: "middle", fill: C.qd }), 0.35) + '</g>';
      g2 += popG(t, A.torre - 0.5, 450, 200, targa("VIA FEDERICO TORRE", 42), 0.4, -1);
      g2 += popG(t, A.mario - 0.5, 450, 310, targa("VIA ALBERTO MARIO", 42), 0.4, 1);
      o += '<g opacity="' + m + '">' + g2 + '</g>';
    }
    o += QN.timbroSbatte(t, A.y2026 - 0.1, "", "GIU", "2026", C.qd);
    return o;
  };

  // ---------- 4 · IL DETTAGLIO: un milione del Giubileo, poi due ----------
  QN.scene.dettaglio = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.past + '"/>' + QN.retino(CW, CH, 0.06);
    var a1 = 1 - P(t, A.progetto + 0.1, 0.3);
    if (a1 > 0) o += '<g opacity="' + a1 + '">' + popG(t, A.dett + 0.05, 490, 450, tag("IL DETTAGLIO", C.card, C.acc, 64, 28, -4), 0.35) + '</g>';
    // monete
    var sp = eo(P(t, A.raddoppiato - 0.2, 0.4)), uni = eo(P(t, A.due - 0.35, 0.35));
    var c1 = popT(t, A.milione - 0.3, 0.4);
    if (c1.o > 0 && uni < 1) o += '<g opacity="' + c1.o * (1 - uni) + '" transform="translate(' + lerp(lerp(490, 370, sp), 490, uni) + ',470) scale(' + c1.s + ')">' + moneta(0, 0, 120, "1 MLN") + '</g>';
    var c2 = popT(t, A.raddoppiato - 0.1, 0.4);
    if (c2.o > 0 && uni < 1) o += '<g opacity="' + c2.o * (1 - uni) + '" transform="translate(' + lerp(610, 490, uni) + ',470) scale(' + c2.s + ')">' + moneta(0, 0, 120, "1 MLN") + '</g>';
    var c3 = popT(t, A.due - 0.1, 0.4);
    if (c3.o > 0) o += '<g opacity="' + c3.o + '" transform="translate(490,470) scale(' + c3.s + ')">' + moneta(0, 0, 150, "2 MLN") + '</g>';
    var gb = 1 - P(t, A.incontri - 0.5, 0.3);
    if (gb > 0) o += '<g opacity="' + gb + '">' + popG(t, A.giubileo - 0.5, 470, 200, tag("FONDI DEL GIUBILEO", C.card, C.q, 48, 30, -2), 0.35) + '</g>';
    // cittadini e commercianti
    var pc = popT(t, A.cittadini - 0.3, 0.4), pm = popT(t, A.commercianti - 0.3, 0.4);
    var colsA = [C.q, "#4F6D8F", "#E8843A"], colsB = ["#5E8F47", C.acc, C.qd];
    if (pc.o > 0) for (var i = 0; i < 3; i++) o += '<g opacity="' + pc.o + '">' + persona(130 + i * 80, 880, 0.78 * (0.8 + 0.2 * pc.s), colsA[i], false, 0) + '</g>';
    if (pm.o > 0) for (var j = 0; j < 3; j++) o += '<g opacity="' + pm.o + '">' + persona(690 + j * 80, 880, 0.78 * (0.8 + 0.2 * pm.s), colsB[j], true, 0) + '</g>';
    if (pm.o > 0) o += popG(t, A.commercianti + 0.2, 490, 790, fumetto(0, 0, 0.9, t, 0), 0.35);
    var gt = 1 - P(t, A.municipio - 0.3, 0.25);
    if (gt > 0) o += '<g opacity="' + gt + '">' + popG(t, A.cittadini - 0.25, 230, 650, tag("CITTADINI", C.card, C.ink, 40, 20, -3), 0.3) +
      popG(t, A.commercianti - 0.25, 760, 650, tag("COMMERCIANTI", C.card, C.ink, 40, 20, 3), 0.3) + '</g>';
    o += popG(t, A.municipio - 0.05, 490, 200, tag("IL MUNICIPIO RADDOPPIA", C.card, C.acc, 48, 30, -2), 0.35);
    return o;
  };

  // ---------- 5 · LA VECCHIA SEDE diventa una piazza ----------
  QN.scene.piazza = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + SKY + '"/><rect y="700" width="' + CW + '" height="200" fill="' + SUOLO + '"/>';
    var tr = eo(P(t, A.piazza - 0.5, 0.7));
    // lastre della piazza
    if (tr > 0) {
      var g = '<rect y="700" width="' + CW + '" height="200" fill="' + LASTRE + '"/>';
      for (var i = 0; i < 12; i++) g += '<line x1="' + (i * 90) + '" y1="700" x2="' + (i * 90 - 60) + '" y2="900" stroke="#CFC6B4" stroke-width="3"/>';
      g += '<line x1="0" y1="770" x2="' + CW + '" y2="770" stroke="#CFC6B4" stroke-width="3"/><line x1="0" y1="840" x2="' + CW + '" y2="840" stroke="#CFC6B4" stroke-width="3"/>';
      o += '<g opacity="' + tr + '">' + g + '</g>';
    }
    if (tr < 1) o += '<g opacity="' + (1 - tr) + '" transform="translate(0,' + tr * 60 + ')">' + capannone(eo(P(t, A.chiude - 0.2, 0.7))) + '</g>';
    // percorsi a piedi
    var pp = eo(P(t, A.passaggi - 0.2, 0.9));
    if (pp > 0) o += '<path d="M -20 880 Q 300 760 490 800 T 1000 730" fill="none" stroke="#FBF7EE" stroke-width="16" stroke-dasharray="' + (1200 * pp) + ' 2000" stroke-linecap="round"/>';
    // alberi
    var ax = [150, 380, 610, 840];
    for (var a = 0; a < 4; a++) {
      var k = popT(t, A.alberi - 0.25 + a * 0.12, 0.4);
      if (k.o > 0) o += '<g opacity="' + k.o + '"><rect x="' + (ax[a] - 9) + '" y="600" width="18" height="110" fill="' + LEGNO2 + '" stroke="' + C.ink + '" stroke-width="3"/>' + QN.albero(ax[a], 560, 80, k.s) + '</g>';
    }
    var bx = [265, 495, 725];
    for (var b = 0; b < 3; b++) {
      var kb = popT(t, A.panchine - 0.25 + b * 0.12, 0.35);
      if (kb.o > 0) o += '<g opacity="' + kb.o + '">' + panchina(bx[b], 760, kb.s) + '</g>';
    }
    var v = 1 - P(t, A.piazza - 0.5, 0.3);
    if (v > 0) o += '<g opacity="' + v + '">' + popG(t, A.vecchiasede + 0.1, 490, 200, tag("LA VECCHIA SEDE", C.card, C.ink, 56, 32, -2), 0.35) + '</g>';
    o += popG(t, A.secondo - 0.3, 490, 320, T(0, 0, "secondo il progetto", { f: "Ser", size: 54, anchor: "middle", fill: C.qd }), 0.35);
    o += popG(t, A.piazza - 0.3, 490, 200, tag("UNA PIAZZA", C.card, C.q, 64, 36, -3), 0.35);
    return o;
  };

  // ---------- 6 · IL NUOVO MERCATO: 24 banchi, altri a rotazione, anche la sera ----------
  QN.scene.nuovo = function (t) {
    var nt = eo(P(t, A.perfino - 0.4, 0.8));
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + mix(SKY, NOTTE, nt) + '"/><rect y="700" width="' + CW + '" height="200" fill="' + mix(LASTRE, "#8E8698", nt) + '"/>';
    if (nt > 0) for (var s = 0; s < 8; s++) o += '<circle cx="' + (60 + h(s) * 860) + '" cy="' + (40 + h(s + 20) * 300) + '" r="3" fill="#FBF7EE" opacity="' + nt * 0.8 + '"/>';
    o += '<g opacity="' + clamp(P(t, A.nuovo2 - 0.2, 0.4) * 2) + '">' + mercatoNuovo(t, P(t, A.banchi24 - 0.4, 1.0) * 6, P(t, A.altri - 0.3, 0.4), P(t, A.spazio - 0.3, 0.8), nt) + '</g>';
    o += lampione(40, 720, 1, nt) + lampione(940, 720, 1, nt);
    var a = 1 - P(t, A.spazio - 0.5, 0.3);
    if (a > 0) o += '<g opacity="' + a + '">' + popG(t, A.banchi24 - 0.3, 490, 190, tag("24 BANCHI FISSI", C.card, C.q, 60, 34, -2), 0.35) +
      popG(t, A.altri - 0.3, 490, 320, T(0, 0, "+ altri a rotazione", { f: "Ser", size: 56, anchor: "middle", fill: C.qd }), 0.35) + '</g>';
    o += popG(t, A.spazio - 0.2, 490, 200, T(0, 0, "uno spazio dove fermarsi", { f: "Ser", size: 56, anchor: "middle", fill: C.qd, stroke: C.card, sw: 10 }), 0.35);
    o += popG(t, A.sera - 0.4, 490, 320, tag("ANCHE LA SERA", C.card, C.acc, 60, 34, 2), 0.35);
    return o;
  };

  // ---------- 7 · RISPOSTA ----------
  QN.scene.risposta = function (t) {
    var o = '<rect width="' + CW + '" height="430" fill="' + SKY + '"/><rect y="360" width="' + CW + '" height="70" fill="' + LASTRE + '"/>';
    o += '<g transform="translate(-40,10) scale(0.5)">' + capannone(1) + '</g>';
    o += '<path d="M 395 300 L 500 300" stroke="' + C.acc + '" stroke-width="10" stroke-dasharray="16 10" stroke-linecap="round"/><path d="M 500 278 L 536 300 L 500 322 Z" fill="' + C.acc + '"/>';
    o += '<g transform="translate(520,24) scale(0.48)">' + mercatoNuovo(t, 6, 0, 0, 0) + '</g>';
    o += '<rect y="430" width="' + CW + '" height="470" fill="' + C.card + '" opacity=".97"/><line x1="0" y1="430" x2="' + CW + '" y2="430" stroke="' + C.ink + '" stroke-width="5"/>';
    o += popG(t, A.risp - 0.05, 490, 545, QN.marchio(0, 0, 100, { anchor: "middle", maxW: 880 }), 0.35);
    var p = 1 - P(t, A.vuole - 0.6, 0.3);
    if (p > 0) o += '<g opacity="' + p + '">' + popG(t, A.inadeguata - 0.3, 490, 700, tag("SEDE INADEGUATA", C.card, C.ink, 58, 40, -2), 0.35) + '</g>';
    o += popG(t, A.vuole - 0.3, 490, 710, T(0, 0, "UN POSTO DOVE STARE", { size: 64, anchor: "middle", ls: 2, fill: C.q }), 0.35);
    return o;
  };
})();
