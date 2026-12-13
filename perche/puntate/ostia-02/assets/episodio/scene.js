/* ==========================================================================
   "Perché i cancelli?" n.2 · OSTIA — la spiaggia libera di Castelporziano
   Cartolina 980 × 900 px, t = secondi del video.
   ========================================================================== */
(function () {
  "use strict";
  var C = QN.C, A = QN.A, CW = QN.CW, CH = QN.CH;
  var clamp = QN.clamp, lerp = QN.lerp, P = QN.P, eo = QN.eo, eio = QN.eio;
  var T = QN.T, G = QN.G, popT = QN.popT, popG = QN.popG, tag = QN.tag;

  QN.periodo = function (t) {
    if (t >= A.torniamo && t < A.giorno) return { testo: "ANNI '60", colore: C.qd };
    if (t >= A.giorno && t < A.fino) return { testo: "1965", colore: C.qd };
    return { testo: "OGGI", colore: C.tree2 };
  };

  var SKY = "#DCEBF2", MARE = "#3E8DB8", MARE2 = "#2C7299", SABBIA = "#EAD9AE", SABBIA2 = "#DCC690", DUNA = "#9DB27A", DUNA2 = "#7F9A5E", ASF = "#8F8B86";
  var SEPSKY = "#EADFC8", SEPMARE = "#8FA6A0", SEPSAB = "#DCCBA2", SEPDUNA = "#A8A47A";
  var ROSSO = "#B8443A", LEGNO = "#A8774A", LEGNO2 = "#8A5E36", CEM = "#B9B4AA";

  function h(i) { var x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); }

  // il cancello: struttura a portale con numero
  function cancello(x, y, s, num, o) {
    o = o || {};
    var open = o.open || 0, col = o.col || "#4F5A60";
    var r = '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')">';
    r += '<rect x="-80" y="-150" width="16" height="150" fill="' + col + '"/><rect x="64" y="-150" width="16" height="150" fill="' + col + '"/>';
    r += '<rect x="-90" y="-176" width="180" height="34" rx="6" fill="' + (o.epoca ? "#B9A684" : C.card) + '" stroke="' + C.ink + '" stroke-width="4"/>';
    if (num) r += T(0, -150, "CANCELLO " + num, { size: 22, anchor: "middle", fill: C.ink, ls: 1 });
    var w = lerp(64, 10, open);
    for (var k = 0; k < 2; k++) {
      var sx = k ? 64 - w : -64;
      r += '<g><rect x="' + sx + '" y="-130" width="' + w + '" height="120" fill="none" stroke="' + col + '" stroke-width="5"/>';
      for (var b = 1; b < 4; b++) r += '<line x1="' + (sx + (w * b) / 4) + '" y1="-130" x2="' + (sx + (w * b) / 4) + '" y2="-10" stroke="' + col + '" stroke-width="3"/>';
      r += '</g>';
    }
    return r + '</g>';
  }
  function rete(x1, x2, y, hgt, col, op, gap) {
    var r = '<g opacity="' + (op === undefined ? 1 : op) + '"><line x1="' + x1 + '" y1="' + (y - hgt) + '" x2="' + x2 + '" y2="' + (y - hgt) + '" stroke="' + col + '" stroke-width="4"/>';
    for (var x = x1; x <= x2; x += 22) {
      if (gap && x > gap[0] && x < gap[1]) continue;
      r += '<line x1="' + x + '" y1="' + (y - hgt) + '" x2="' + (x + 22) + '" y2="' + y + '" stroke="' + col + '" stroke-width="2" opacity=".7"/><line x1="' + (x + 22) + '" y1="' + (y - hgt) + '" x2="' + x + '" y2="' + y + '" stroke="' + col + '" stroke-width="2" opacity=".7"/>';
    }
    for (x = x1; x <= x2; x += 110) r += '<rect x="' + (x - 4) + '" y="' + (y - hgt - 6) + '" width="8" height="' + (hgt + 6) + '" fill="' + col + '"/>';
    return r + '</g>';
  }
  function ombrellone(x, y, s, col, ep) {
    return '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')"><line x1="0" y1="0" x2="0" y2="-70" stroke="' + C.ink + '" stroke-width="4"/><path d="M -46 -64 Q 0 -104 46 -64 Z" fill="' + col + '" stroke="' + C.ink + '" stroke-width="3"/>' + (ep ? "" : '<path d="M -16 -76 Q 0 -100 16 -76" fill="#FBF7EE" opacity=".5"/>') + '</g>';
  }
  function persona(x, y, s, col) {
    return '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')"><circle cy="-62" r="12" fill="' + C.ink + '"/><path d="M -14 0 L -10 -48 L 10 -48 L 14 0" fill="' + (col || C.ink) + '"/></g>';
  }
  function cesoie(x, y, s, ang) {
    return '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')"><g transform="rotate(' + ang + ')"><path d="M 0 0 L 90 -10 L 96 -2 Z" fill="#9AA3A8" stroke="' + C.ink + '" stroke-width="3"/><circle cx="-30" cy="-12" r="18" fill="none" stroke="' + ROSSO + '" stroke-width="9"/></g><g transform="rotate(' + -ang + ')"><path d="M 0 0 L 90 10 L 96 2 Z" fill="#B7BFC3" stroke="' + C.ink + '" stroke-width="3"/><circle cx="-30" cy="12" r="18" fill="none" stroke="' + ROSSO + '" stroke-width="9"/></g><circle r="6" fill="' + C.ink + '"/></g>';
  }

  // spiaggia vista da terra: cielo, mare, sabbia, dune
  function spiaggia(ep) {
    return '<rect width="' + CW + '" height="' + CH + '" fill="' + (ep ? SEPSKY : SKY) + '"/>' +
      '<rect y="360" width="' + CW + '" height="170" fill="' + (ep ? SEPMARE : MARE) + '"/><path d="M 0 400 Q 120 390 240 400 T 480 400 T 720 400 T 980 400" fill="none" stroke="#FBF7EE" stroke-width="4" opacity=".5"/>' +
      '<rect y="520" width="' + CW + '" height="380" fill="' + (ep ? SEPSAB : SABBIA) + '"/>' +
      '<path d="M 0 760 Q 120 690 240 740 T 480 730 T 720 745 T 980 720 L 980 900 L 0 900 Z" fill="' + (ep ? SEPDUNA : DUNA) + '"/>';
  }

  // ---------- 1 · GANCIO ----------
  QN.scene.gancio = function (t) {
    var o = spiaggia(false);
    for (var i = 0; i < 5; i++) if (i !== 2) o += ombrellone(80 + i * 200 + h(i) * 50, 600 + h(i + 3) * 40, 0.8, i % 2 ? C.q : "#E8C14A");
    o += rete(-20, 1000, 790, 70, "#4F5A60", 0.9, [380, 600]);
    o += cancello(490, 800, 1.25, "1", { open: eio(P(t, 2.5, 1.2)) });
    var l1 = popT(t, -1, 0.35), l2 = popT(t, A.castel - 0.12, 0.35), l3 = popT(t, A.chiamano - 0.25, 0.4);
    var th = lerp(lerp(118, 200, eo(P(t, A.castel - 0.16, 0.3))), 300, eo(P(t, A.chiamano - 0.28, 0.3)));
    o += '<g transform="translate(40,40) rotate(-2)">' +
      '<rect width="900" height="' + th + '" rx="26" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5" opacity="' + l1.o + '"/>' +
      G(T(36, 88, "PERCHÉ LA SPIAGGIA LIBERA", { size: 62 }), "", l1.o) +
      G(T(36, 172, "DI CASTELPORZIANO, A OSTIA,", { size: 60 }), "", l2.o) +
      G(T(36, 268, 'la chiamano «i Cancelli»<tspan fill="' + C.acc + '">?</tspan>', { f: "Ser", size: 82, fill: C.q }), "", l3.o) + "</g>";
    return o;
  };

  // ---------- 2 · LUOGO: la Litoranea, le dune, gli accessi numerati ----------
  QN.scene.luogo = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + DUNA + '"/>';
    // mare in basso, spiaggia, dune, strada in alto
    o += '<rect y="660" width="' + CW + '" height="240" fill="' + MARE + '"/><rect y="580" width="' + CW + '" height="90" fill="' + SABBIA + '"/>';
    for (var i = 0; i < 26; i++) o += '<circle cx="' + (h(i) * 980) + '" cy="' + (330 + h(i + 9) * 220) + '" r="' + (18 + h(i + 4) * 22) + '" fill="' + DUNA2 + '" opacity=".55"/>';
    o += '<rect y="230" width="' + CW + '" height="54" fill="' + ASF + '"/><line x1="0" y1="257" x2="' + CW + '" y2="257" stroke="' + C.line + '" stroke-width="4" stroke-dasharray="24 18"/>';
    // la tenuta, a nord della strada
    o += '<rect width="' + CW + '" height="230" fill="#6F8A55"/>';
    for (i = 0; i < 14; i++) o += QN.albero(30 + i * 72 + h(i) * 20, 120 + h(i + 2) * 70, 34, 1);
    o += popG(t, A.litoranea - 0.15, 640, 257, tag("VIA LITORANEA", C.card, C.ink, 40, 18, 0), 0.35);
    o += popG(t, A.ostia2 - 0.2, 120, 480, tag("← OSTIA", C.card, C.q, 44, 18, -3), 0.35);
    var km = eo(P(t, A.chilometri - 0.3, 0.8));
    if (km > 0) o += '<line x1="80" y1="630" x2="' + lerp(80, 900, km) + '" y2="630" stroke="' + C.ink + '" stroke-width="6"/><line x1="80" y1="610" x2="80" y2="650" stroke="' + C.ink + '" stroke-width="6"/>' + (km > 0.95 ? '<line x1="900" y1="610" x2="900" y2="650" stroke="' + C.ink + '" stroke-width="6"/>' : "");
    o += popG(t, A.chilometri + 0.2, 490, 760, tag("2 KM DI SPIAGGIA LIBERA", C.card, C.q, 46, 22, 2), 0.35);
    // gli accessi numerati, dalla strada al mare
    var X = [200, 490, 780], AN = [A.primo, A.secondo, A.terzo];
    for (i = 0; i < 3; i++) {
      var q = popT(t, AN[i] - 0.25, 0.35);
      if (q.o <= 0) continue;
      o += '<g opacity="' + q.o + '"><rect x="' + (X[i] - 14) + '" y="284" width="28" height="296" fill="' + SABBIA2 + '"/></g>';
      o += '<g opacity="' + q.o + '" transform="translate(' + X[i] + ',350) scale(' + q.s + ')"><circle r="44" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="6"/>' + T(0, 22, String(i + 1), { size: 62, anchor: "middle", fill: C.q }) + '</g>';
    }
    o += popG(t, A.numerati - 0.15, 490, 470, tag("ACCESSI NUMERATI", C.ink, C.card, 40, 18, -2), 0.35);
    return o;
  };

  // ---------- 3 · ANNI '60: Ostia affollata, accanto la spiaggia del Presidente ----------
  QN.scene.storia = function (t) {
    var o = spiaggia(true);
    // a sinistra Ostia: ombrelloni fitti e cabine
    var fo = eo(P(t, A.stabilimenti - 0.4, 0.8));
    for (var i = 0; i < 24; i++) {
      var k = clamp(fo * 24 - i);
      if (k <= 0) continue;
      o += '<g opacity="' + k + '">' + ombrellone(30 + (i % 6) * 72 + h(i) * 14, 560 + Math.floor(i / 6) * 62, 0.62, ["#C9A14A", "#B8443A", "#5E7F94"][i % 3], true) + persona(55 + (i % 6) * 72, 585 + Math.floor(i / 6) * 62, 0.45, "#6E5940") + '</g>';
    }
    for (i = 0; i < 6; i++) o += '<rect x="' + (20 + i * 72) + '" y="470" width="56" height="70" fill="' + (i % 2 ? "#C9B48A" : "#D9C7A0") + '" stroke="' + C.ink + '" stroke-width="3" opacity="' + fo + '"/>';
    // la rete della tenuta
    var re = eo(P(t, A.accanto - 0.3, 0.6));
    if (re > 0) o += '<g opacity="' + re + '">' + rete(480, 500, 880, 420, "#5A5548", 1) + '<rect x="474" y="440" width="12" height="460" fill="#5A5548"/></g>';
    var vu = popT(t, A.vuota - 0.2, 0.4);
    o += popG(t, A.tenuta - 0.2, 740, 620, tag("TENUTA DEL PRESIDENTE", C.card, "#6E5940", 34, 14, 2), 0.35);
    if (vu.o > 0) o += '<g opacity="' + vu.o + '" transform="translate(740,720) scale(' + vu.s + ')">' + T(0, 0, "vuota", { f: "Ser", size: 60, fill: "#6E5940", anchor: "middle" }) + '</g>';
    // le etichette di Ostia
    var k2 = popT(t, A.boom - 0.25, 0.4);
    var cardOp = 1 - P(t, A.stabilimenti + 0.6, 0.4);
    if (k2.o > 0 && cardOp > 0) o += '<g opacity="' + k2.o * cardOp + '" transform="translate(490,200) rotate(-4) scale(' + k2.s + ')"><rect x="-300" y="-100" width="600" height="180" rx="24" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="6"/>' + T(0, 40, "IL BOOM", { size: 130, anchor: "middle", fill: C.qd, ls: 6 }) + '</g>';
    o += popG(t, A.pagamento - 0.2, 230, 140, tag("A PAGAMENTO", C.card, "#6E5940", 44, 20, -3), 0.35);
    o += popG(t, A.turni - 0.2, 230, 250, tag("SI FANNO I TURNI", C.card, ROSSO, 40, 18, 3), 0.35);
    return o;
  };

  // ---------- 4 · IL DETTAGLIO: le cesoie ----------
  QN.scene.dettaglio = function (t) {
    var o = spiaggia(true);
    var gap = P(t, A.tagliando - 0.1, 0.6);
    var g0 = lerp(490, 400, gap), g1 = lerp(490, 580, gap);
    o += rete(-20, 1000, 860, 520, "#5A5548", 1, gap > 0.05 ? [g0, g1] : null);
    var a1 = 1 - P(t, A.romani - 0.2, 0.3);
    if (a1 > 0) o += '<g opacity="' + a1 + '">' + popG(t, A.dett + 0.05, 490, 450, tag("IL DETTAGLIO", C.card, C.acc, 64, 28, -4), 0.35) + '</g>';
    var cs = popT(t, A.cesoie - 0.35, 0.4);
    if (cs.o > 0) {
      var snip = Math.abs(Math.sin(t * 9)) * 16 + 6;
      o += '<g opacity="' + cs.o + '">' + cesoie(lerp(470, 470, gap), lerp(520, 640, gap), 1.6 * cs.s, snip) + '</g>';
    }
    // i romani che passano dal buco
    var ps = P(t, A.tagliando + 0.2, 1.4);
    if (ps > 0) for (var i = 0; i < 4; i++) { var f = clamp(ps * 3 - i * 0.5); if (f > 0) o += '<g opacity="' + clamp(f * 3) + '">' + persona(lerp(380, 640, f) + i * 14, 860, 1.4, ["#6E5940", ROSSO, "#5E7F94", "#C9A14A"][i]) + '</g>'; }
    o += popG(t, A.cesoie - 0.15, 250, 160, tag("CON LE CESOIE", C.card, ROSSO, 54, 24, -4), 0.35);
    o += popG(t, A.rete1 - 0.2, 720, 160, T(0, 0, "tagliando la rete", { f: "Ser", size: 54, fill: "#6E5940", anchor: "middle" }), 0.35);
    return o;
  };

  // ---------- 5 · IL DONO: Saragat, la bonifica, la rete con sette cancelli ----------
  QN.scene.dono = function (t) {
    var cut = A.genio - 0.35;
    var o = "";
    var fa = 1 - P(t, cut, 0.35);
    if (fa > 0) {
      var a = QN.sfondoEpoca(t);
      // il tratto di spiaggia che passa dalla tenuta al Comune
      a += '<rect x="80" y="300" width="380" height="380" rx="20" fill="#C9B48A" stroke="' + C.ink + '" stroke-width="5"/>' + T(270, 360, "TENUTA", { size: 46, anchor: "middle", fill: "#6E5940", ls: 3 }) + T(270, 404, "presidenziale", { f: "Ser", size: 40, anchor: "middle", fill: "#6E5940" });
      a += '<rect x="520" y="300" width="380" height="380" rx="20" fill="#E8DCC2" stroke="' + C.ink + '" stroke-width="5"/>' + T(710, 360, "COMUNE", { size: 46, anchor: "middle", fill: C.qd, ls: 3 }) + T(710, 404, "di Roma", { f: "Ser", size: 40, anchor: "middle", fill: C.qd });
      var mv = eio(P(t, A.saragat + 0.3, 1.4));
      var sx = lerp(270, 710, mv);
      a += '<g transform="translate(' + sx + ',560)"><rect x="-130" y="-70" width="260" height="120" rx="12" fill="' + SEPSAB + '" stroke="' + C.ink + '" stroke-width="5"/><path d="M -130 20 Q -60 0 0 18 T 130 14 L 130 50 L -130 50 Z" fill="' + SEPMARE + '"/>' + T(0, -18, "LA SPIAGGIA", { size: 32, anchor: "middle", fill: C.ink, ls: 2 }) + '</g>';
      a += popG(t, A.saragat - 0.3, 490, 170, tag("IL PRESIDENTE SARAGAT", C.card, C.ink, 46, 20, -3), 0.35);
      a += popG(t, A.comune1 - 0.1, 710, 760, T(0, 0, "la cede al Comune", { f: "Ser", size: 50, fill: C.qd, anchor: "middle" }), 0.35);
      o += '<g opacity="' + fa + '">' + a + '</g>';
    }
    var fb = P(t, cut, 0.35);
    if (fb > 0) {
      var b = spiaggia(true);
      // bonifica: ordigni barrati
      var bo = popT(t, A.ordigni - 0.3, 0.4), bx = 1 - P(t, A.vigili - 0.3, 0.4);
      if (bo.o > 0 && bx > 0) {
        var Bm = "";
        [[300, 640, -14], [520, 700, 8], [720, 630, 18]].forEach(function (p) { Bm += '<g transform="translate(' + p[0] + ',' + p[1] + ') rotate(' + p[2] + ')"><path d="M -22 -60 L 22 -60 L 30 -96 L -30 -96 Z" fill="#6A665A" stroke="' + C.ink + '" stroke-width="4"/><line x1="0" y1="-96" x2="0" y2="-60" stroke="' + C.ink + '" stroke-width="4"/><path d="M -26 -60 Q -30 30 0 52 Q 30 30 26 -60 Z" fill="#5A5548" stroke="' + C.ink + '" stroke-width="4"/><line x1="-24" y1="-30" x2="24" y2="-30" stroke="#C9A14A" stroke-width="6"/></g>'; });
        var x = eo(P(t, A.ordigni + 0.4, 0.4));
        if (x > 0) Bm += '<g opacity="' + x + '"><path d="M 220 560 L 800 760 M 800 560 L 220 760" stroke="' + C.acc + '" stroke-width="16" stroke-linecap="round"/></g>';
        b += '<g opacity="' + bo.o * bx + '">' + Bm + '</g>';
        b += '<g opacity="' + bx + '">' + popG(t, A.genio - 0.1, 490, 170, tag("IL GENIO MILITARE", C.card, "#6E5940", 46, 20, -3), 0.35) + '</g>';
      }
      // la rete dei Vigili del Fuoco, con sette cancelli
      var rv = eo(P(t, A.vigili - 0.2, 0.8));
      if (rv > 0) {
        b += '<g opacity="' + rv + '">' + rete(-20, 1000, 860, 70, ROSSO, 1) + '</g>';
        b += popG(t, A.vigili - 0.1, 490, 170, tag("I VIGILI DEL FUOCO", C.card, ROSSO, 46, 20, 3), 0.35);
        for (var i = 0; i < 7; i++) {
          var q = popT(t, A.sette - 0.2 + i * 0.12, 0.3);
          if (q.o > 0) b += '<g opacity="' + q.o + '">' + cancello(80 + i * 137, 860, 0.62 * q.s, String(i + 1), { col: ROSSO, epoca: true }) + '</g>';
        }
        b += popG(t, A.cancelli1 - 0.2, 490, 300, tag("SETTE GRANDI CANCELLI", C.card, C.q, 50, 22, -2), 0.35);
      }
      b += QN.timbroSbatte(t, A.giorno - 0.05, "7", "AGO", "1965", C.acc, 820, 160);
      o += '<g opacity="' + fb + '">' + b + '</g>';
    }
    return o;
  };

  // ---------- 6 · OGGI: via il cemento, chioschi in legno ----------
  QN.scene.oggi = function (t) {
    var o = spiaggia(false);
    o += rete(-20, 1000, 860, 60, "#4F5A60", 0.8);
    for (var i = 0; i < 7; i++) o += cancello(80 + i * 137, 860, 0.5, String(i + 1));
    // il vecchio chiosco in cemento che crolla
    var ab = P(t, A.cemento + 0.1, 1.0), cr = eio(ab);
    if (cr < 1) {
      var Cc = '<rect x="-150" y="-140" width="300" height="140" fill="' + CEM + '" stroke="' + C.ink + '" stroke-width="5"/><rect x="-170" y="-170" width="340" height="34" fill="#A39E94" stroke="' + C.ink + '" stroke-width="5"/>' + T(0, -60, "CEMENTO", { size: 44, anchor: "middle", fill: "#5A5650", ls: 3 });
      for (var k = 0; k < 4; k++) Cc += '<path d="M ' + (-120 + k * 70) + ' -100 l 20 30 l -14 26" fill="none" stroke="' + C.ink + '" stroke-width="3" opacity="' + clamp(ab * 3) + '"/>';
      o += '<g opacity="' + (1 - cr) + '" transform="translate(300,' + lerp(720, 760, cr) + ') scale(1,' + lerp(1, 0.3, cr) + ')">' + Cc + '</g>';
    }
    // il nuovo chiosco in legno, più vicino al mare
    var lg = popT(t, A.legno - 0.35, 0.45), mv = eio(P(t, A.spiaggia2 - 0.3, 0.9));
    if (lg.o > 0) {
      var L = '<path d="M -170 -150 L 0 -220 L 170 -150 Z" fill="' + LEGNO2 + '" stroke="' + C.ink + '" stroke-width="5"/><rect x="-150" y="-150" width="300" height="150" fill="' + LEGNO + '" stroke="' + C.ink + '" stroke-width="5"/>';
      for (var j = 1; j < 6; j++) L += '<line x1="-150" y1="' + (-150 + j * 25) + '" x2="150" y2="' + (-150 + j * 25) + '" stroke="' + LEGNO2 + '" stroke-width="3"/>';
      L += '<rect x="-110" y="-120" width="220" height="56" fill="#F4E7C8" stroke="' + C.ink + '" stroke-width="4"/>';
      o += '<g opacity="' + lg.o + '" transform="translate(' + lerp(660, 600, mv) + ',' + lerp(740, 610, mv) + ') scale(' + lg.s * lerp(1, 0.85, mv) + ')">' + L + '</g>';
    }
    o += popG(t, A.fino + 0.3, 490, 130, tag("IL PROGETTO DEL COMUNE", C.card, C.q, 46, 20, -2), 0.35);
    o += popG(t, A.legno - 0.15, 760, 250, tag("IN LEGNO", C.card, LEGNO2, 50, 22, 3), 0.35);
    o += popG(t, A.spiaggia2 - 0.2, 300, 250, T(0, 0, "più vicini al mare", { f: "Ser", size: 52, fill: C.qd, anchor: "middle" }), 0.35);
    return o;
  };

  // ---------- 7 · RISPOSTA ----------
  QN.scene.risposta = function (t) {
    var o = '<rect width="490" height="430" fill="' + SEPSKY + '"/><rect x="490" width="490" height="430" fill="' + SKY + '"/>';
    o += '<rect y="300" width="490" height="130" fill="' + SEPSAB + '"/><rect x="490" y="300" width="490" height="130" fill="' + SABBIA + '"/>';
    o += rete(0, 490, 400, 300, "#5A5548", 1, [180, 300]) + cesoie(240, 230, 1.1, 14);
    o += cancello(735, 400, 1.6, "1", { open: 1 });
    for (var i = 0; i < 3; i++) { var f = ((t * 0.25 + i / 3) % 1); o += persona(lerp(735, 735 + (i - 1) * 120, f), lerp(420, 320, f), lerp(1.2, 0.7, f), ["#5E7F94", ROSSO, "#C9A14A"][i]); }
    o += '<line x1="490" y1="0" x2="490" y2="430" stroke="' + C.ink + '" stroke-width="5"/>';
    o += '<rect y="430" width="' + CW + '" height="470" fill="' + C.card + '" opacity=".97"/><line x1="0" y1="430" x2="' + CW + '" y2="430" stroke="' + C.ink + '" stroke-width="5"/>';
    o += popG(t, A.risp - 0.05, 490, 545, QN.marchio(0, 0, 100, { anchor: "middle", maxW: 880 }), 0.35);
    o += popG(t, A.rete2 - 0.3, 490, 650, T(0, 0, "prima la rete tagliata", { f: "Ser", size: 64, fill: "#6E5940", anchor: "middle" }), 0.35);
    o += popG(t, A.cancelli2 - 0.3, 490, 752, T(0, 0, "I CANCELLI: DA LÌ IL NOME", { size: 62, anchor: "middle", ls: 1 }), 0.35);
    o += popG(t, A.entrare - 0.25, 490, 850, T(0, 0, "per far entrare tutti", { f: "Ser", size: 64, fill: C.q, anchor: "middle" }), 0.35);
    return o;
  };
})();
