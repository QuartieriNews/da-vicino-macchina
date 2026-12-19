/* ==========================================================================
   "Perché Metromare?" n.4 · OSTIA — dalla Roma-Lido al nuovo nome
   Cartolina 980 × 900 px, t = secondi del video.
   ========================================================================== */
(function () {
  "use strict";
  var C = QN.C, A = QN.A, CW = QN.CW, CH = QN.CH;
  var clamp = QN.clamp, lerp = QN.lerp, P = QN.P, eo = QN.eo;
  var T = QN.T, G = QN.G, popT = QN.popT, popG = QN.popG, tag = QN.tag;

  QN.periodo = function (t) {
    if (t >= A.torniamo && t < A.nel) return { testo: "2021", colore: C.qd };
    if (t >= A.nel && t < A.dett) return { testo: "2022", colore: C.qd };
    return { testo: "OGGI", colore: C.tree2 };
  };

  var SKY = "#D8E7EF", MARE = "#6FA6C4", MARE2 = "#4F87A8", SABBIA = "#E9D7AE", BLU = "#2C5C9A", BLU2 = "#1E4373", BIANCO = "#F5F3EC";
  var PONTE = "#C9C2B4", ROSSO = C.acc, NOTTE = "#2B2F3C";

  function onde(y, t, col, amp) {
    var d = "M 0 " + y;
    for (var x = 0; x <= CW; x += 40) d += " Q " + (x + 20) + " " + (y + Math.sin(t * 2 + x * 0.05) * (amp || 6)) + " " + (x + 40) + " " + y;
    return '<path d="' + d + ' L ' + CW + ' ' + CH + ' L 0 ' + CH + ' Z" fill="' + col + '"/>';
  }
  // treno: due carrozze, bianco con fascia blu; x = muso
  function treno(x, y, s, scritta) {
    var r = '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')">';
    for (var k = 0; k < 2; k++) {
      var ox = -k * 300;
      r += '<rect x="' + (ox - 290) + '" y="-90" width="' + (k === 0 ? 270 : 290) + '" height="90" rx="10" fill="' + BIANCO + '" stroke="' + C.ink + '" stroke-width="4"/>';
      r += '<rect x="' + (ox - 290) + '" y="-34" width="' + (k === 0 ? 270 : 290) + '" height="16" fill="' + BLU + '"/>';
      for (var w = 0; w < 5; w++) r += '<rect x="' + (ox - 270 + w * 52) + '" y="-76" width="38" height="30" rx="4" fill="#9CC3DA" stroke="' + C.ink + '" stroke-width="2"/>';
      r += '<circle cx="' + (ox - 250) + '" cy="4" r="12" fill="' + C.ink + '"/><circle cx="' + (ox - 50) + '" cy="4" r="12" fill="' + C.ink + '"/>';
    }
    // muso
    r += '<path d="M -20 -90 L 10 -90 Q 40 -60 40 -20 L 40 0 L -20 0 Z" fill="' + BLU + '" stroke="' + C.ink + '" stroke-width="4"/>';
    r += '<path d="M -10 -80 L 8 -80 Q 28 -60 30 -44 L -10 -44 Z" fill="#9CC3DA" stroke="' + C.ink + '" stroke-width="2"/>';
    if (scritta) r += T(-150, -46, scritta, { size: 30, anchor: "middle", fill: BLU2, weight: 700, ls: 2 });
    return r + '</g>';
  }
  function viadotto(y) {
    var r = '<rect x="0" y="' + y + '" width="' + CW + '" height="22" fill="' + PONTE + '" stroke="' + C.ink + '" stroke-width="4"/>';
    for (var x = 60; x < CW; x += 180) r += '<rect x="' + (x - 14) + '" y="' + (y + 22) + '" width="28" height="200" fill="' + PONTE + '" stroke="' + C.ink + '" stroke-width="3"/>';
    return r;
  }
  function paesaggio(t, yMare, noSole) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + SKY + '"/>';
    if (!noSole) o += '<circle cx="840" cy="110" r="46" fill="#F2C94C" opacity=".9"/>';
    o += onde(yMare, t, MARE, 6) + '<g opacity=".5">' + onde(yMare + 40, t + 1, MARE2, 4) + '</g>';
    return o;
  }
  function cartello(x, y, testo, size, bg, col) {
    var w = testo.length * size * 0.56 + 60;
    return '<g transform="translate(' + x + ',' + y + ')"><line x1="' + (-w / 2 + 30) + '" y1="-60" x2="' + (-w / 2 + 30) + '" y2="-120" stroke="' + C.ink + '" stroke-width="5"/><line x1="' + (w / 2 - 30) + '" y1="-60" x2="' + (w / 2 - 30) + '" y2="-120" stroke="' + C.ink + '" stroke-width="5"/>' +
      '<rect x="' + (-w / 2) + '" y="-62" width="' + w + '" height="' + (size * 1.6) + '" rx="8" fill="' + bg + '" stroke="' + C.ink + '" stroke-width="5"/>' +
      T(0, -62 + size * 1.15, testo, { size: size, anchor: "middle", fill: col, weight: 700, ls: 2 }) + '</g>';
  }

  // ---------- 1 · GANCIO ----------
  QN.scene.gancio = function (t) {
    var o = paesaggio(t, 760) + viadotto(640);
    o += treno(lerp(-80, 1250, P(t, -0.5, 5.2)), 640, 0.8, "");
    var l1 = popT(t, -1, 0.35), l2 = popT(t, A.chiama - 0.6, 0.35), l3 = popT(t, A.metro1 - 0.4, 0.4);
    var th = lerp(lerp(118, 200, eo(P(t, A.chiama - 0.65, 0.3))), 300, eo(P(t, A.metro1 - 0.45, 0.3)));
    o += '<g transform="translate(40,150) rotate(-2)">' +
      '<rect width="900" height="' + th + '" rx="26" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5" opacity="' + l1.o + '"/>' +
      G(T(36, 88, "PERCHÉ IL TRENO DI OSTIA", { size: 60 }), "", l1.o) +
      G(T(36, 172, "ADESSO SI CHIAMA", { size: 64 }), "", l2.o) +
      G(T(36, 268, 'Metromare<tspan fill="' + C.acc + '">?</tspan>', { f: "Ser", size: 64, fill: BLU }), "", l3.o) + "</g>";
    return o;
  };

  // ---------- 2 · LUOGO: la stazione, la Roma-Lido ----------
  QN.scene.luogo = function (t) {
    var o = paesaggio(t, 800, true);
    o += '<rect y="600" width="' + CW + '" height="200" fill="' + SABBIA + '"/>';
    // banchina e pensilina
    o += '<rect x="0" y="560" width="' + CW + '" height="40" fill="#BDB6A8" stroke="' + C.ink + '" stroke-width="4"/>';
    o += '<rect x="80" y="300" width="820" height="24" fill="' + BLU2 + '" stroke="' + C.ink + '" stroke-width="4"/>';
    [140, 490, 840].forEach(function (x) { o += '<rect x="' + (x - 8) + '" y="324" width="16" height="236" fill="#8C8577" stroke="' + C.ink + '" stroke-width="3"/>'; });
    // il treno arriva in stazione
    o += treno(lerp(1300, 760, eo(P(t, A.siamo - 0.2, 1.6))), 556, 0.82, "");
    o += popG(t, A.stazione - 0.25, 490, 440, cartello(0, 0, "OSTIA", 44, BLU, BIANCO), 0.35);
    var rl = popT(t, A.stata - 0.1, 0.4);
    if (rl.o > 0) o += '<g opacity="' + rl.o + '" transform="translate(300,170) scale(' + rl.s + ') rotate(-3)">' + tag("ROMA-LIDO", C.card, C.ink, 54, 22, 0) + '</g>';
    o += popG(t, A.a1924 - 0.15, 690, 190, tag("DAL 1924", C.card, C.q, 50, 20, 3), 0.35);
    o += popG(t, A.mare - 0.3, 490, 870, T(0, 0, "porta i romani al mare", { f: "Ser", size: 50, anchor: "middle", fill: BLU2 }), 0.35);
    return o;
  };

  // la barca di Caronte
  function barca(x, y, s) {
    return '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')"><path d="M -150 0 Q 0 60 150 0 L 120 -20 L -120 -20 Z" fill="#4A3A2C" stroke="' + C.ink + '" stroke-width="4"/>' +
      '<path d="M 30 -20 L 40 -120 Q 54 -150 74 -120 L 84 -20 Z" fill="#232530"/><circle cx="58" cy="-140" r="18" fill="#232530"/>' +
      '<line x1="10" y1="-150" x2="-60" y2="40" stroke="#6E5A44" stroke-width="7" stroke-linecap="round"/></g>';
  }

  // ---------- 3 · 2021: «da Caronte a Metromare» ----------
  QN.scene.storia = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.past + '"/>' + QN.retino(CW, CH, 0.06);
    // la Regione annuncia
    var rg = 1 - P(t, A.slogan - 0.4, 0.3);
    if (rg > 0) o += '<g opacity="' + rg + '">' + popG(t, A.regione1 - 0.2, 490, 380, tag("LA REGIONE", C.card, BLU, 56, 22, -3), 0.35) +
      popG(t, A.regione1 + 1.0, 490, 490, T(0, 0, "riprende la linea", { f: "Ser", size: 56, anchor: "middle", fill: C.qd }), 0.35) + '</g>';
    // lo slogan
    var sl = popT(t, A.slogan - 0.1, 0.4);
    if (sl.o > 0) {
      o += '<g opacity="' + sl.o + '" transform="translate(490,330) scale(' + sl.s + ') rotate(-2)"><rect x="-420" y="-70" width="840" height="140" rx="20" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5"/>' +
        T(0, -8, '«da <tspan fill="' + NOTTE + '">Caronte</tspan>', { f: "Ser", size: 56, anchor: "middle", fill: C.qd }) +
        T(0, 50, 'a <tspan fill="' + BLU + '">Metromare</tspan>»', { f: "Ser", size: 56, anchor: "middle", fill: C.qd }) + '</g>';
    }
    // acqua scura con la barca, poi il treno
    var ac = P(t, A.caronte1 - 0.4, 0.4);
    if (ac > 0) {
      o += '<g opacity="' + ac + '"><rect x="0" y="560" width="' + CW + '" height="340" fill="' + NOTTE + '"/>' + onde(560, t, "#3A4152", 5) + '</g>';
      var via = eo(P(t, A.metro2 - 0.2, 0.8));
      o += '<g opacity="' + (ac * (1 - via)) + '">' + barca(lerp(380, -200, via), 650, 1.1) + '</g>';
      if (via > 0) o += '<g opacity="' + via + '">' + viadotto(700) + treno(lerp(1300, 820, via), 700, 0.75, "") + '</g>';
    }
    var tg = 1 - P(t, A.peggiore - 0.5, 0.3);
    if (tg > 0) o += '<g opacity="' + tg + '">' + popG(t, A.traghett - 0.2, 490, 480, T(0, 0, "il traghettatore degli inferi", { f: "Ser", size: 46, anchor: "middle", fill: C.qd }), 0.35) + '</g>';
    o += popG(t, A.peggiore - 0.2, 490, 480, tag("LA LINEA PEGGIORE D'ITALIA", C.card, ROSSO, 46, 20, -3), 0.35);
    o += QN.timbroSbatte(t, A.a2021 - 0.1, "", "", "2021", C.qd);
    return o;
  };

  function azienda(x, y, nome, col, s) {
    return '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')"><rect x="-130" y="-56" width="260" height="112" rx="18" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5"/>' +
      T(0, 20, nome, { size: 56, anchor: "middle", fill: col, weight: 700, ls: 3 }) + '</g>';
  }

  // ---------- 4 · 2022: il cambio di gestore e di nome ----------
  QN.scene.gestore = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="#EEF1F3"/>' + QN.retino(CW, CH, 0.05);
    var a = popT(t, A.atac - 0.25, 0.4);
    if (a.o > 0) {
      o += '<g opacity="' + a.o + '">' + azienda(250, 330, "ATAC", C.ink, a.s) + '</g>';
      var x = P(t, A.cotral - 0.4, 0.3);
      if (x > 0) o += '<line x1="140" y1="300" x2="360" y2="360" stroke="' + ROSSO + '" stroke-width="10" stroke-linecap="round" opacity="' + x + '"/>';
      var fr = eo(P(t, A.atac + 0.2, 0.5));
      if (fr > 0) o += '<path d="M 400 330 L ' + lerp(400, 560, fr) + ' 330" stroke="' + C.ink + '" stroke-width="8"/>' + (fr > 0.9 ? '<path d="M 540 312 L 566 330 L 540 348" fill="none" stroke="' + C.ink + '" stroke-width="8" stroke-linejoin="round"/>' : '');
    }
    var c = popT(t, A.cotral - 0.25, 0.4);
    if (c.o > 0) o += '<g opacity="' + c.o + '">' + azienda(730, 250, "COTRAL", BLU, c.s) + '</g>';
    var s = popT(t, A.astral - 0.25, 0.4);
    if (s.o > 0) o += '<g opacity="' + s.o + '">' + azienda(730, 410, "ASTRAL", BLU, s.s) + '</g>';
    o += popG(t, A.cotral + 0.3, 730, 520, T(0, 0, "aziende della Regione", { f: "Ser", size: 42, anchor: "middle", fill: C.qd }), 0.35);
    // il cartello che cambia nome
    var cb = P(t, A.cambia - 0.3, 0.35);
    if (cb > 0) {
      var giro = eo(P(t, A.nome1 - 0.2, 0.5));
      var sx = Math.abs(Math.cos(giro * Math.PI));
      var nuovo = giro > 0.5;
      o += '<g opacity="' + cb + '" transform="translate(490,790) scale(' + Math.max(sx, 0.02) + ',1)">' +
        cartello(0, 0, nuovo ? "METROMARE" : "ROMA-LIDO", 50, nuovo ? BLU : C.card, nuovo ? BIANCO : C.ink) + '</g>';
    }
    o += QN.timbroSbatte(t, A.luglio - 0.1, "", "LUG", "2022", C.qd, 160, 150);
    return o;
  };

  // filobus del Metromare di Rimini
  function filobus(x, y, s) {
    return '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')"><rect x="-130" y="-70" width="260" height="70" rx="14" fill="#E8EEF2" stroke="' + C.ink + '" stroke-width="4"/>' +
      '<rect x="-130" y="-30" width="260" height="12" fill="#3BA3B5"/>' +
      [-110, -60, -10, 40].map(function (wx) { return '<rect x="' + wx + '" y="-60" width="40" height="24" rx="3" fill="#9CC3DA" stroke="' + C.ink + '" stroke-width="2"/>'; }).join("") +
      '<circle cx="-80" cy="4" r="12" fill="' + C.ink + '"/><circle cx="80" cy="4" r="12" fill="' + C.ink + '"/>' +
      '<line x1="-40" y1="-70" x2="20" y2="-120" stroke="' + C.ink + '" stroke-width="4"/><line x1="-20" y1="-70" x2="40" y2="-120" stroke="' + C.ink + '" stroke-width="4"/></g>';
  }

  // ---------- 5 · IL DETTAGLIO: un Metromare c'era già ----------
  QN.scene.dettaglio = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.past + '"/>' + QN.retino(CW, CH, 0.06);
    var a1 = 1 - P(t, A.metro3 - 0.5, 0.3);
    if (a1 > 0) o += '<g opacity="' + a1 + '">' + popG(t, A.dett + 0.05, 490, 450, tag("IL DETTAGLIO", C.card, C.acc, 64, 28, -4), 0.35) + '</g>';
    var mp = P(t, A.metro3 - 0.4, 0.4);
    if (mp > 0) {
      var g = '<g opacity="' + mp + '">';
      // la costa romagnola: mare a destra
      g += '<path d="M 620 0 Q 560 300 640 520 T 700 900 L 980 900 L 980 0 Z" fill="' + MARE + '" opacity=".8"/>';
      g += '<path d="M 500 120 Q 470 360 540 560 T 580 820" fill="none" stroke="' + BLU + '" stroke-width="10" stroke-dasharray="' + 900 * eo(P(t, A.rimini - 0.3, 1.2)) + ' 1000"/>';
      g += '<circle cx="500" cy="120" r="16" fill="' + C.ink + '"/><circle cx="580" cy="820" r="16" fill="' + C.ink + '"/>';
      g += '</g>';
      o += g;
      o += popG(t, A.rimini - 0.2, 330, 130, T(0, 0, "Rimini", { f: "Ser", size: 54, anchor: "middle", fill: C.qd }), 0.35);
      o += popG(t, A.riccione - 0.2, 390, 830, T(0, 0, "Riccione", { f: "Ser", size: 54, anchor: "middle", fill: C.qd }), 0.35);
      var fb = popT(t, A.metro3 - 0.1, 0.4);
      if (fb.o > 0) {
        var u = eo(P(t, A.rimini, 3.0));
        o += '<g opacity="' + fb.o + '">' + filobus(lerp(470, 540, u), lerp(260, 640, u), 0.9 * fb.s) + '</g>';
      }
      var mt = 1 - P(t, A.romagna - 0.4, 0.3);
      if (mt > 0) o += '<g opacity="' + mt + '">' + popG(t, A.metro3, 230, 650, tag("METROMARE", C.card, "#3BA3B5", 50, 20, -3), 0.35) + '</g>';
      // il fumetto della Romagna
      var b = popT(t, A.romagna - 0.1, 0.4);
      if (b.o > 0) {
        o += '<g opacity="' + b.o + '" transform="translate(270,470) scale(' + b.s + ')"><path d="M -230 -90 L 230 -90 L 230 70 L 40 70 L 0 120 L -10 70 L -230 70 Z" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5" stroke-linejoin="round"/>' +
          T(0, -20, "CI HANNO COPIATO…", { size: 44, anchor: "middle", fill: C.ink, weight: 700 }) +
          G(T(0, 44, "ma niente causa", { f: "Ser", size: 44, anchor: "middle", fill: ROSSO }), "", clamp(P(t, A.causa - 0.5, 0.3))) + '</g>';
      }
    }
    return o;
  };

  // orologio a quarti d'ora
  function orologio(t, x, y, r, k0) {
    var scatti = Math.floor(Math.max(0, t - k0) / 0.9);
    var ang = scatti * 90 + 90 * eo(clamp(((t - k0) % 0.9) / 0.25)) * (t > k0 ? 1 : 0);
    var o = '<g transform="translate(' + x + ',' + y + ')"><circle r="' + r + '" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="7"/>';
    for (var q = 0; q < 4; q++) {
      var a = q * Math.PI / 2;
      o += '<path d="M 0 0 L ' + (Math.sin(a) * r * 0.9) + ' ' + (-Math.cos(a) * r * 0.9) + '" stroke="' + BLU + '" stroke-width="5" opacity=".35"/>';
    }
    for (var m = 0; m < 12; m++) {
      var b = m * Math.PI / 6;
      o += '<line x1="' + Math.sin(b) * r * 0.82 + '" y1="' + -Math.cos(b) * r * 0.82 + '" x2="' + Math.sin(b) * r * 0.94 + '" y2="' + -Math.cos(b) * r * 0.94 + '" stroke="' + C.ink + '" stroke-width="' + (m % 3 ? 3 : 7) + '"/>';
    }
    o += '<g transform="rotate(' + ang + ')"><line x1="0" y1="0" x2="0" y2="' + (-r * 0.78) + '" stroke="' + ROSSO + '" stroke-width="8" stroke-linecap="round"/></g>';
    o += '<line x1="0" y1="0" x2="' + (r * 0.35) + '" y2="' + (-r * 0.2) + '" stroke="' + C.ink + '" stroke-width="10" stroke-linecap="round"/><circle r="10" fill="' + C.ink + '"/></g>';
    return o;
  }

  // ---------- 6 · OGGI: l'orario del 9 novembre ----------
  QN.scene.oggi = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="#EEF3F6"/>' + QN.retino(CW, CH, 0.05);
    var ck = popT(t, A.quindici - 0.6, 0.4);
    if (ck.o > 0) o += '<g opacity="' + ck.o + '" transform="translate(300,500) scale(' + ck.s + ')">' + orologio(t, 0, 0, 170, A.quindici) + '</g>';
    var l1 = 1 - P(t, A.tre - 0.5, 0.3);
    if (l1 > 0) o += '<g opacity="' + l1 + '">' + popG(t, A.lunedi - 0.2, 700, 380, tag("DAL LUNEDÌ AL SABATO", C.card, C.ink, 40, 16, -2), 0.35) + '</g>';
    o += popG(t, A.quindici - 0.1, 700, 500, tag("OGNI 15 MINUTI", C.card, BLU, 50, 20, 2), 0.35);
    o += popG(t, A.tre - 0.2, 700, 640, tag("+3 CORSE DA ACILIA", C.card, ROSSO, 44, 18, -2), 0.35);
    o += popG(t, A.acilia + 0.1, 700, 730, T(0, 0, "6:10 · 7:10 · 8:10", { f: "Ser", size: 44, anchor: "middle", fill: C.qd }), 0.35);
    o += QN.timbroSbatte(t, A.nove - 0.1, "9", "NOV", "2026", C.acc, 820, 150);
    return o;
  };

  // ---------- 7 · RISPOSTA ----------
  QN.scene.risposta = function (t) {
    var o = '<rect width="' + CW + '" height="430" fill="' + SKY + '"/><circle cx="840" cy="90" r="40" fill="#F2C94C" opacity=".9"/>';
    o += '<g>' + onde(370, t, MARE, 4) + '</g>' + viadotto(300);
    o += treno(lerp(1300, 700, eo(P(t, A.risp - 0.2, 2.0))), 300, 0.62, "");
    o += '<rect y="430" width="' + CW + '" height="470" fill="' + C.card + '" opacity=".97"/><line x1="0" y1="430" x2="' + CW + '" y2="430" stroke="' + C.ink + '" stroke-width="5"/>';
    o += popG(t, A.risp - 0.05, 490, 545, QN.marchio(0, 0, 100, { anchor: "middle", maxW: 880 }), 0.35);
    var p1 = 1 - P(t, A.nov2 - 0.3, 0.3);
    if (p1 > 0) o += '<g opacity="' + p1 + '">' +
      popG(t, A.nomeN - 0.3, 490, 670, tag("UN NOME NUOVO", C.card, BLU, 56, 22, -2), 0.35) +
      popG(t, A.lasciarsi - 0.2, 490, 790, T(0, 0, "per lasciarsi alle spalle i disagi", { f: "Ser", size: 50, anchor: "middle", fill: C.qd }), 0.35) + '</g>';
    o += popG(t, A.foglio - 0.1, 490, 690, tag("QUASI TORNATA ALLA NORMALITÀ", C.card, C.ink, 44, 18, -2), 0.35);
    o += popG(t, A.foglio + 0.3, 490, 800, T(0, 0, "Il Foglio, novembre 2026", { f: "Ser", size: 44, anchor: "middle", fill: C.qd }), 0.35);
    return o;
  };
})();
