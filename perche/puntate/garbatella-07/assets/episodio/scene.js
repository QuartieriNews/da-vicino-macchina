/* ==========================================================================
   "Perché un terminal?" n.7 · GARBATELLA — l'Air Terminal dell'Ostiense
   Cartolina 980 × 900 px, t = secondi del video.
   ========================================================================== */
(function () {
  "use strict";
  var C = QN.C, A = QN.A, CW = QN.CW, CH = QN.CH;
  var clamp = QN.clamp, lerp = QN.lerp, P = QN.P, eo = QN.eo;
  var T = QN.T, G = QN.G, popT = QN.popT, popG = QN.popG, tag = QN.tag;
  function popF(t, a, cx, cy, inner, d, rot, fine) { var f = 1 - P(t, fine, 0.3); if (f <= 0) return ""; return '<g opacity="' + f + '">' + popG(t, a, cx, cy, inner, d, rot) + "</g>"; }

  QN.periodo = function (t) {
    if (t >= A.torniamo - 0.3 && t < A.y2012 - 0.3) return { testo: "1990", colore: C.qd };
    if (t >= A.y2012 - 0.3 && t < A.risp) return { testo: "2012", colore: C.qd };
    return { testo: "OGGI", colore: C.tree2 };
  };

  var SKY = "#D8E6EE", STRADA = "#CFC6B4", CONC = "#ECE6DA", CONC2 = "#D9D2C4", VETRO = "#A9C8D8", VETRO2 = "#7FA7BC", BLU = "#2E5E9E", MARE = "#9CC9DD", CARTA = "#2F5D8A";

  // l'Air Terminal: una fila di grandi archi; origine = centro a terra
  function terminal(t, cx, cy, s, o) {
    o = o || {};
    var g = '<g transform="translate(' + cx + ',' + cy + ') scale(' + s + ')">';
    g += '<rect x="-395" y="-352" width="790" height="26" fill="' + CONC2 + '" stroke="' + C.ink + '" stroke-width="5"/>';
    g += '<rect x="-380" y="-328" width="760" height="290" fill="' + CONC + '" stroke="' + C.ink + '" stroke-width="5"/>';
    for (var i = 0; i < 6; i++) {
      var x = -312.5 + i * 125;
      g += '<path d="M ' + (x - 52) + ' -38 L ' + (x - 52) + ' -250 A 52 52 0 0 1 ' + (x + 52) + ' -250 L ' + (x + 52) + ' -38 Z" fill="' + VETRO + '" stroke="' + C.ink + '" stroke-width="5"/>';
      g += '<line x1="' + x + '" y1="-300" x2="' + x + '" y2="-38" stroke="' + VETRO2 + '" stroke-width="4"/><line x1="' + (x - 52) + '" y1="-160" x2="' + (x + 52) + '" y2="-160" stroke="' + VETRO2 + '" stroke-width="4"/>';
    }
    g += '<rect x="-400" y="-40" width="800" height="40" fill="' + CONC2 + '" stroke="' + C.ink + '" stroke-width="5"/>';
    if (o.grigio > 0) {
      g += '<rect x="-400" y="-352" width="800" height="352" fill="#6E6A64" opacity="' + (0.45 * o.grigio) + '"/>';
      for (var k = 0; k < 6; k++) g += '<path d="M ' + (-300 + k * 120) + ' -' + (60 + (k % 3) * 40) + ' l 18 -30 l -10 -22 l 20 -26" fill="none" stroke="#4A4640" stroke-width="4" opacity="' + o.grigio + '"/>';
    }
    if (o.hl > 0) g += '<rect x="-380" y="-318" width="760" height="290" rx="20" fill="none" stroke="' + C.acc + '" stroke-width="9" stroke-dasharray="22 12" opacity="' + o.hl + '"/>';
    return g + '</g>';
  }

  function binari(y) {
    var o = '<rect y="' + y + '" width="' + CW + '" height="' + (CH - y) + '" fill="#B9B0A0"/>';
    for (var x = 10; x < CW; x += 46) o += '<rect x="' + x + '" y="' + (y + 18) + '" width="22" height="44" fill="#8C7A64"/>';
    o += '<line x1="0" y1="' + (y + 28) + '" x2="' + CW + '" y2="' + (y + 28) + '" stroke="' + C.ink + '" stroke-width="6"/><line x1="0" y1="' + (y + 52) + '" x2="' + CW + '" y2="' + (y + 52) + '" stroke="' + C.ink + '" stroke-width="6"/>';
    return o;
  }

  function treno(x, y, s) {
    var o = '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')">';
    o += '<path d="M -170 -70 L 140 -70 Q 175 -68 182 -30 L 186 0 L -170 0 Z" fill="#F2F0EA" stroke="' + C.ink + '" stroke-width="5"/>';
    o += '<rect x="-170" y="-26" width="352" height="12" fill="' + BLU + '"/>';
    for (var i = 0; i < 6; i++) o += '<rect x="' + (-155 + i * 48) + '" y="-58" width="34" height="24" rx="4" fill="' + VETRO + '" stroke="' + C.ink + '" stroke-width="3"/>';
    o += '<path d="M 150 -58 L 172 -58 Q 178 -48 179 -36 L 150 -36 Z" fill="' + VETRO + '" stroke="' + C.ink + '" stroke-width="3"/>';
    o += '<circle cx="-120" cy="2" r="9" fill="' + C.ink + '"/><circle cx="130" cy="2" r="9" fill="' + C.ink + '"/>';
    return o + '</g>';
  }

  function aereo(x, y, s, rot) {
    return '<g transform="translate(' + x + ',' + y + ') rotate(' + (rot || 0) + ') scale(' + s + ')">' +
      '<path d="M -60 -8 L 50 -8 Q 72 -6 76 0 Q 72 6 50 8 L -60 8 Q -66 0 -60 -8 Z" fill="#FBF7EE" stroke="' + C.ink + '" stroke-width="4"/>' +
      '<path d="M 0 -6 L -26 -52 L -12 -52 L 22 -6 Z M 0 6 L -26 52 L -12 52 L 22 6 Z" fill="' + BLU + '" stroke="' + C.ink + '" stroke-width="4"/>' +
      '<path d="M -50 -6 L -66 -28 L -56 -28 L -40 -6 Z" fill="' + BLU + '" stroke="' + C.ink + '" stroke-width="3"/></g>';
  }

  function valigia(x, y, s, col) {
    return '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')"><path d="M -18 -52 L -18 -66 L 18 -66 L 18 -52" fill="none" stroke="' + C.ink + '" stroke-width="6"/>' +
      '<rect x="-44" y="-54" width="88" height="70" rx="10" fill="' + (col || C.q) + '" stroke="' + C.ink + '" stroke-width="5"/><line x1="-20" y1="-54" x2="-20" y2="16" stroke="' + C.ink + '" stroke-width="3"/><line x1="20" y1="-54" x2="20" y2="16" stroke="' + C.ink + '" stroke-width="3"/>' +
      '<circle cx="-30" cy="22" r="6" fill="' + C.ink + '"/><circle cx="30" cy="22" r="6" fill="' + C.ink + '"/></g>';
  }

  function carrello(x, y, s) {
    return '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')">' +
      '<rect x="-30" y="-92" width="26" height="40" rx="4" fill="#F2C14E" stroke="' + C.ink + '" stroke-width="3"/><rect x="2" y="-108" width="14" height="56" rx="5" fill="#3E6E4A" stroke="' + C.ink + '" stroke-width="3"/><ellipse cx="32" cy="-66" rx="20" ry="14" fill="#D9A066" stroke="' + C.ink + '" stroke-width="3"/>' +
      '<path d="M -80 -84 L -62 -84 L -44 -10 L 52 -10 L 64 -60 L -52 -60" fill="none" stroke="' + C.ink + '" stroke-width="6" stroke-linejoin="round"/>' +
      '<line x1="-48" y1="-36" x2="58" y2="-36" stroke="' + C.ink + '" stroke-width="3"/><circle cx="-34" cy="6" r="9" fill="' + C.ink + '"/><circle cx="42" cy="6" r="9" fill="' + C.ink + '"/></g>';
  }

  function taxi(x, y, s) {
    return '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')">' +
      '<path d="M -80 0 L -80 -34 L -50 -38 L -30 -66 L 34 -66 L 56 -38 L 82 -34 L 82 0 Z" fill="#FBF7EE" stroke="' + C.ink + '" stroke-width="5"/>' +
      '<path d="M -24 -60 L 28 -60 L 46 -38 L -40 -38 Z" fill="' + VETRO + '" stroke="' + C.ink + '" stroke-width="3"/><rect x="-18" y="-86" width="36" height="18" rx="4" fill="#F2C14E" stroke="' + C.ink + '" stroke-width="3"/>' +
      '<circle cx="-46" cy="2" r="14" fill="' + C.ink + '"/><circle cx="50" cy="2" r="14" fill="' + C.ink + '"/></g>';
  }

  function scaffali(t, t0, t1) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="#F3E9D6"/>' + QN.retino(CW, CH, 0.04);
    o += '<path d="M 340 700 L 340 470 A 150 150 0 0 1 640 470 L 640 700 Z" fill="' + VETRO + '" stroke="' + C.ink + '" stroke-width="6" opacity=".7"/>';
    o += '<rect y="700" width="' + CW + '" height="200" fill="#C9B48C"/>';
    var a = popT(t, t0, 0.4);
    if (a.o > 0) {
      o += '<g opacity="' + a.o + '">';
      for (var r = 0; r < 3; r++) {
        o += '<rect x="40" y="' + (420 + r * 100) + '" width="250" height="12" fill="#8C6A48" stroke="' + C.ink + '" stroke-width="3"/>';
        for (var k = 0; k < 5; k++) o += '<rect x="' + (52 + k * 46) + '" y="' + (370 + r * 100) + '" width="36" height="50" rx="4" fill="' + (k % 2 ? BLU : "#F2C14E") + '" stroke="' + C.ink + '" stroke-width="3"/>';
      }
      o += '</g>';
    }
    var b = popT(t, t0 + 0.5, 0.4);
    if (b.o > 0) {
      o += '<g opacity="' + b.o + '">';
      for (var r2 = 0; r2 < 3; r2++) {
        o += '<rect x="690" y="' + (420 + r2 * 100) + '" width="250" height="12" fill="#8C6A48" stroke="' + C.ink + '" stroke-width="3"/>';
        for (var k2 = 0; k2 < 6; k2++) o += '<rect x="' + (704 + k2 * 38) + '" y="' + (360 + r2 * 100) + '" width="22" height="60" rx="8" fill="' + (k2 % 3 === 1 ? "#7A2E3A" : "#3E6E4A") + '" stroke="' + C.ink + '" stroke-width="3"/><rect x="' + (710 + k2 * 38) + '" y="' + (346 + r2 * 100) + '" width="10" height="16" fill="' + C.ink + '"/>';
      }
      o += '</g>';
    }
    for (var m = 0; m < 4; m++) {
      var c = popT(t, t1 + m * 0.15, 0.35);
      if (c.o <= 0) continue;
      var mx = 170 + m * 213;
      o += '<g opacity="' + c.o + '" transform="translate(' + mx + ',790) scale(' + (0.8 + 0.2 * c.s) + ')"><ellipse cx="0" cy="0" rx="70" ry="22" fill="#FBF7EE" stroke="' + C.ink + '" stroke-width="4"/><rect x="-6" y="0" width="12" height="60" fill="' + C.ink + '"/><rect x="-96" y="-30" width="22" height="70" rx="6" fill="' + C.q + '" stroke="' + C.ink + '" stroke-width="3"/><rect x="74" y="-30" width="22" height="70" rx="6" fill="' + C.q + '" stroke="' + C.ink + '" stroke-width="3"/></g>';
    }
    return o;
  }

  // mappa schematica: aeroporto, Ostiense, (Termini)
  function mappa(t, linea, trenoK, conTermini, lineaT) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.past + '"/>' + QN.retino(CW, CH, 0.05);
    o += '<path d="M 0 360 Q 60 600 40 900 L 0 900 Z" fill="' + MARE + '" stroke="' + C.ink + '" stroke-width="4"/>';
    var F = [170, 760], O = [600, 600], Tm = [820, 430];
    var d = "M " + F[0] + " " + F[1] + " C 330 760 420 560 " + O[0] + " " + O[1];
    if (linea > 0) o += '<path d="' + d + '" fill="none" stroke="' + C.ink + '" stroke-width="12" stroke-dasharray="1400" stroke-dashoffset="' + (1400 * (1 - linea)) + '"/><path d="' + d + '" fill="none" stroke="#FBF7EE" stroke-width="5" stroke-dasharray="18 14" opacity="' + linea + '"/>';
    if (conTermini && lineaT > 0) {
      var d2 = "M " + O[0] + " " + O[1] + " Q 760 560 " + Tm[0] + " " + Tm[1];
      o += '<path d="' + d2 + '" fill="none" stroke="' + C.ink + '" stroke-width="12" stroke-dasharray="500" stroke-dashoffset="' + (500 * (1 - lineaT)) + '"/>';
      o += '<g opacity="' + clamp(lineaT * 2) + '"><circle cx="' + Tm[0] + '" cy="' + Tm[1] + '" r="22" fill="' + C.acc + '" stroke="' + C.ink + '" stroke-width="5"/>' + T(Tm[0], Tm[1] - 40, "TERMINI", { size: 40, anchor: "middle" }) + '</g>';
    }
    o += aereo(F[0], F[1] - 70, 0.9, -20) + '<circle cx="' + F[0] + '" cy="' + F[1] + '" r="22" fill="' + C.q + '" stroke="' + C.ink + '" stroke-width="5"/>';
    if (!conTermini) o += T(F[0], F[1] + 64, "FIUMICINO", { size: 40, anchor: "middle" });
    o += '<circle cx="' + O[0] + '" cy="' + O[1] + '" r="22" fill="' + C.q + '" stroke="' + C.ink + '" stroke-width="5"/>' + T(O[0] - 10, O[1] + 66, "OSTIENSE", { size: 40, anchor: "middle" });
    if (trenoK >= 0 && trenoK <= 1.2) {
      var k = eo(clamp(trenoK)), x, y;
      if (!conTermini || trenoK <= 0.6) {
        var u = conTermini ? clamp(trenoK / 0.6) : k;
        var bx = Math.pow(1 - u, 3) * F[0] + 3 * Math.pow(1 - u, 2) * u * 330 + 3 * (1 - u) * u * u * 420 + u * u * u * O[0];
        var by = Math.pow(1 - u, 3) * F[1] + 3 * Math.pow(1 - u, 2) * u * 760 + 3 * (1 - u) * u * u * 560 + u * u * u * O[1];
        x = bx; y = by;
      } else {
        var v = clamp((trenoK - 0.6) / 0.4);
        x = (1 - v) * (1 - v) * O[0] + 2 * (1 - v) * v * 760 + v * v * Tm[0];
        y = (1 - v) * (1 - v) * O[1] + 2 * (1 - v) * v * 560 + v * v * Tm[1];
      }
      o += treno(x, y + 18, 0.32);
    }
    return o;
  }

  // ---------- 1 · GANCIO ----------
  QN.scene.gancio = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + SKY + '"/>' + binari(820);
    o += terminal(t, 490, 822, 0.8, {});
    var ap = popT(t, A.terminal1 - 0.2, 0.4);
    if (ap.o > 0) o += '<g opacity="' + ap.o + '">' + aereo(lerp(980, 780, eo(P(t, A.terminal1 - 0.2, 1.4))), 470, 0.9, -8) + '</g>';
    var l1 = popT(t, -1, 0.35), l2 = popT(t, A.terminal1 - 0.5, 0.35), l3 = popT(t, A.spesa - 0.6, 0.4);
    var th = lerp(lerp(118, 200, eo(P(t, A.terminal1 - 0.55, 0.3))), 300, eo(P(t, A.spesa - 0.65, 0.3)));
    o += '<g transform="translate(40,70) rotate(-2)">' +
      '<rect width="900" height="' + th + '" rx="26" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5" opacity="' + l1.o + '"/>' +
      G(T(36, 88, "PERCHÉ ALL'OSTIENSE C'È", { size: 60 }), "", l1.o) +
      G(T(36, 172, "UN TERMINAL PER GLI AEREI", { size: 56 }), "", l2.o) +
      G(T(36, 268, 'dove si fa la spesa<tspan fill="' + C.acc + '">?</tspan>', { f: "Ser", size: 60, fill: C.q }), "", l3.o) + "</g>";
    return o;
  };

  // ---------- 2 · LUOGO: l'edificio degli archi, poi dentro ----------
  QN.scene.luogo = function (t) {
    var dentro = P(t, A.dentro - 0.5, 0.4);
    var o = "";
    if (dentro < 1) {
      o += '<g opacity="' + (1 - dentro) + '"><rect width="' + CW + '" height="' + CH + '" fill="' + SKY + '"/>' + binari(810);
      var f = popT(t, A.siamo - 0.1, 0.45);
      o += '<g opacity="' + f.o + '">' + terminal(t, 490, 812, 0.88 * (0.88 + 0.12 * f.s), { hl: P(t, A.archi - 0.3, 0.3) * (1 - P(t, A.binari + 0.4, 0.3)) }) + '</g>';
      var tr = P(t, A.binari - 0.6, 2.2);
      if (tr > 0 && tr < 1) o += treno(lerp(-260, 1240, tr), 838, 0.9);
      o += '</g>';
    }
    if (dentro > 0) o += '<g opacity="' + dentro + '">' + scaffali(t, A.pasta - 0.4, A.ristoranti - 0.3) + '</g>';
    o += popF(t, A.siamo, 430, 180, tag("OSTIENSE", C.card, C.q, 60, 34, -3), 0.35, 0, A.dentro - 0.6);
    o += popF(t, A.garbatella - 0.3, 430, 275, T(0, 0, "a due passi dalla Garbatella", { f: "Ser", size: 52, anchor: "middle", fill: C.qd }), 0.35, 0, A.edificio - 0.3);
    o += popF(t, A.archi - 0.3, 430, 275, T(0, 0, "grandi archi sui binari", { f: "Ser", size: 52, anchor: "middle", fill: C.qd }), 0.35, 0, A.dentro - 0.6);
    o += popG(t, A.pasta - 0.3, 430, 180, tag("PASTA E VINO", C.card, C.acc, 58, 32, -3), 0.35);
    o += popG(t, A.ristoranti - 0.4, 430, 275, T(0, 0, "e più di venti ristoranti", { f: "Ser", size: 52, anchor: "middle", fill: C.qd }), 0.35);
    return o;
  };

  // ---------- 3 · STORIA: i Mondiali del 1990 e il treno per Fiumicino ----------
  QN.scene.storia = function (t) {
    var mapK = 1 - P(t, A.architetto - 0.6, 0.4);
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.past + '"/>' + QN.retino(CW, CH, 0.05);
    var pal = popT(t, A.mondiali - 0.3, 0.45), palOut = 1 - P(t, A.fiumicino - 0.8, 0.4);
    if (pal.o > 0 && palOut > 0) {
      var r = 150 * (0.8 + 0.2 * pal.s), rot = t * 40;
      o += '<g opacity="' + pal.o * palOut + '" transform="translate(490,590)"><circle r="' + r + '" fill="#FBF7EE" stroke="' + C.ink + '" stroke-width="6"/><g transform="rotate(' + rot + ') scale(' + r / 150 + ')">';
      o += '<path d="M 0 -42 L 40 -13 L 25 34 L -25 34 L -40 -13 Z" fill="' + C.ink + '"/>';
      for (var k = 0; k < 5; k++) { var a = k * 72 * Math.PI / 180 - Math.PI / 2; o += '<path d="M ' + Math.cos(a) * 42 + ' ' + Math.sin(a) * 42 + ' L ' + Math.cos(a) * 110 + ' ' + Math.sin(a) * 110 + '" stroke="' + C.ink + '" stroke-width="5"/><circle cx="' + Math.cos(a) * 128 + '" cy="' + Math.sin(a) * 128 + '" r="20" fill="' + C.ink + '"/>'; }
      o += '</g></g>';
    }
    var mp = P(t, A.fiumicino - 0.6, 0.4);
    if (mp > 0 && mapK > 0) o += '<g opacity="' + mp * mapK + '">' + mappa(t, P(t, A.fiumicino - 0.3, 1.2), P(t, A.treni - 0.2, 2.6), false, 0) + '</g>';
    var bp = popT(t, A.architetto - 0.4, 0.45);
    if (bp.o > 0) {
      o += '<g opacity="' + bp.o + '" transform="translate(490,600) scale(' + (0.85 + 0.15 * bp.s) + ')"><rect x="-340" y="-230" width="680" height="440" fill="' + CARTA + '" stroke="' + C.ink + '" stroke-width="6"/>';
      for (var gx = -320; gx <= 320; gx += 40) o += '<line x1="' + gx + '" y1="-220" x2="' + gx + '" y2="200" stroke="#FBF7EE" stroke-width="1" opacity=".25"/>';
      var dr = P(t, A.architetto - 0.2, 1.6);
      for (var i = 0; i < 5; i++) {
        var x = -240 + i * 120, kk = clamp(dr * 5 - i);
        if (kk <= 0) continue;
        o += '<path d="M ' + (x - 48) + ' 150 L ' + (x - 48) + ' -40 A 48 48 0 0 1 ' + (x + 48) + ' -40 L ' + (x + 48) + ' 150" fill="none" stroke="#FBF7EE" stroke-width="5" stroke-dasharray="520" stroke-dashoffset="' + (520 * (1 - kk)) + '"/>';
      }
      o += '<line x1="-300" y1="152" x2="300" y2="152" stroke="#FBF7EE" stroke-width="5"/><line x1="-300" y1="-120" x2="300" y2="-120" stroke="#FBF7EE" stroke-width="5" opacity="' + clamp(dr * 2) + '"/>';
      o += '<g transform="translate(250,-170) rotate(35)"><rect x="-8" y="-70" width="16" height="120" fill="#F2C14E" stroke="' + C.ink + '" stroke-width="3"/><path d="M -8 50 L 0 70 L 8 50 Z" fill="#E8D0A8" stroke="' + C.ink + '" stroke-width="3"/></g></g>';
    }
    o += popF(t, A.mondiali - 0.3, 430, 190, tag("MONDIALI DI CALCIO", C.card, C.q, 54, 32, -3), 0.35, 0, A.fiumicino - 0.6);
    o += popF(t, A.fiumicino - 0.3, 430, 190, tag("TRENI PER FIUMICINO", C.card, C.qd, 52, 32, -2), 0.35, 0, A.mezzora - 0.6);
    o += popF(t, A.mezzora - 0.3, 430, 190, tag("MENO DI MEZZ'ORA", C.card, C.acc, 56, 32, -3), 0.35, 0, A.architetto - 0.6);
    o += popG(t, A.lafuente - 0.5, 430, 190, tag("JULIO LAFUENTE", C.card, C.q, 56, 32, -2), 0.35);
    o += popG(t, A.architetto - 0.2, 430, 285, T(0, 0, "architetto spagnolo", { f: "Ser", size: 52, anchor: "middle", fill: C.qd }), 0.35);
    o += QN.timbroSbatte(t, A.maggio - 0.15, "27", "MAG", "1990", C.qd);
    return o;
  };

  // ---------- 4 · IL DETTAGLIO: prima stava a Termini; qui piace poco ----------
  QN.scene.dettaglio = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.past + '"/>' + QN.retino(CW, CH, 0.05);
    var sp = popT(t, A.termini1 - 0.6, 0.45), spOut = 1 - P(t, A.piace - 0.5, 0.4);
    if (sp.o > 0 && spOut > 0) {
      o += '<g opacity="' + sp.o * spOut + '">';
      o += '<rect x="90" y="470" width="300" height="150" rx="18" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5"/>' + T(240, 560, "TERMINI", { size: 46, anchor: "middle" });
      o += '<rect x="590" y="470" width="300" height="150" rx="18" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5"/>' + T(740, 560, "OSTIENSE", { size: 46, anchor: "middle" });
      var mv = eo(P(t, A.termini1 + 0.2, 1.0));
      o += '<path d="M 410 545 L 570 545" stroke="' + C.ink + '" stroke-width="8" stroke-dasharray="14 10" opacity="' + mv + '"/><path d="M 556 528 L 576 545 L 556 562" fill="none" stroke="' + C.ink + '" stroke-width="8" opacity="' + mv + '"/>';
      o += aereo(lerp(240, 740, mv), 410, 0.9, 0);
      o += '</g>';
    }
    var pa = popT(t, A.piace - 0.4, 0.45);
    if (pa.o > 0) {
      o += '<g opacity="' + pa.o + '">';
      o += '<rect x="0" y="700" width="' + CW + '" height="200" fill="#CFC6B4"/>';
      var tx = popT(t, A.taxi - 0.3, 0.4);
      if (tx.o > 0) o += '<g opacity="' + tx.o + '">' + taxi(170, 520, 0.95) + T(170, 420, "?", { size: 90, anchor: "middle", fill: C.acc }) + '</g>';
      var sc = popT(t, A.scale - 0.4, 0.4);
      if (sc.o > 0) {
        o += '<g opacity="' + sc.o + '"><path d="M 330 560 L 400 560 L 600 760 L 640 760" fill="none" stroke="' + C.ink + '" stroke-width="10"/>';
        for (var s2 = 0; s2 < 9; s2++) o += '<line x1="' + (400 + s2 * 22) + '" y1="' + (560 + s2 * 22) + '" x2="' + (400 + s2 * 22 + 22) + '" y2="' + (560 + s2 * 22) + '" stroke="' + C.ink + '" stroke-width="5"/>';
        o += '<path d="M 330 520 L 400 520 L 600 720 L 640 720" fill="none" stroke="#8C7A64" stroke-width="8"/></g>';
      }
      var tu = popT(t, A.sottopasso - 0.4, 0.4);
      if (tu.o > 0) o += '<g opacity="' + tu.o + '"><path d="M 640 860 L 640 740 A 70 70 0 0 1 780 740 L 780 860 Z" fill="#3B3346" stroke="' + C.ink + '" stroke-width="6"/><rect x="800" y="610" width="96" height="96" rx="10" fill="#C8102E" stroke="' + C.ink + '" stroke-width="5"/>' + T(848, 682, "M", { size: 76, anchor: "middle", fill: "#FBF7EE" }) + '</g>';
      var vk = P(t, A.valigie - 0.3, A.sottopasso + 0.9 - A.valigie);
      if (vk > 0) {
        var vx, vy;
        if (vk < 0.35) { vx = lerp(260, 400, vk / 0.35); vy = 540; }
        else if (vk < 0.8) { var q = (vk - 0.35) / 0.45; vx = lerp(400, 600, q); vy = lerp(540, 740, q); }
        else { var q2 = (vk - 0.8) / 0.2; vx = lerp(600, 700, q2); vy = 740; }
        o += valigia(vx, vy, 0.8, C.q);
      }
      o += '</g>';
    }
    o += popF(t, A.dett + 0.05, 490, 450, tag("IL DETTAGLIO", C.card, C.acc, 64, 28, -4), 0.35, 0, A.termini1 - 0.6);
    o += popF(t, A.termini1 - 0.4, 430, 190, tag("PRIMA STAVA A TERMINI", C.card, C.q, 50, 30, -2), 0.35, 0, A.piace - 0.5);
    o += popG(t, A.piace - 0.3, 430, 190, tag("QUI PIACE POCO", C.card, C.acc, 58, 32, -3), 0.35);
    o += popF(t, A.taxi - 0.3, 430, 285, T(0, 0, "pochi taxi", { f: "Ser", size: 54, anchor: "middle", fill: C.qd }), 0.35, 0, A.scale - 0.5);
    o += popG(t, A.scale - 0.4, 430, 285, T(0, 0, "scale mobili e un lungo sottopasso", { f: "Ser", size: 46, anchor: "middle", fill: C.qd }), 0.35);
    return o;
  };

  // ---------- 5 · POI e FINO AL 2012 ----------
  QN.scene.oggi = function (t) {
    var mapOut = 1 - P(t, A.vuoto - 0.6, 0.4);
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.past + '"/>' + QN.retino(CW, CH, 0.05);
    if (mapOut > 0) o += '<g opacity="' + mapOut + '">' + mappa(t, 1, P(t, A.poi + 0.2, 2.4), true, P(t, A.termini2 - 0.8, 0.8)) + '</g>';
    var tb = popT(t, A.vuoto - 0.5, 0.45);
    if (tb.o > 0) {
      var grigio = 1 - eo(P(t, A.restaurato - 0.3, 0.9));
      o += '<g opacity="' + tb.o + '"><rect width="' + CW + '" height="' + CH + '" fill="' + SKY + '"/>' + binari(830) + terminal(t, 490, 832, 0.85, { grigio: grigio }) + '</g>';
      var cr = popT(t, A.eataly - 0.2, 0.4);
      if (cr.o > 0) o += '<g opacity="' + cr.o + '">' + carrello(105, 830, 0.75 * (0.8 + 0.2 * cr.s)) + carrello(880, 830, 0.75 * (0.8 + 0.2 * cr.s)) + '</g>';
    }
    o += popF(t, A.poi + 0.1, 430, 190, tag("TRENI FINO A TERMINI", C.card, C.qd, 50, 30, -2), 0.35, 0, A.vuoto - 0.6);
    o += popF(t, A.vuoto - 0.4, 430, 190, tag("QUASI VUOTO", C.card, C.qd, 58, 32, -3), 0.35, 0, A.y2012 - 0.4);
    o += popF(t, A.ventina - 0.3, 430, 285, T(0, 0, "per una ventina d'anni", { f: "Ser", size: 52, anchor: "middle", fill: C.qd }), 0.35, 0, A.y2012 - 0.4);
    o += popF(t, A.restaurato - 0.3, 430, 285, T(0, 0, "restaurato", { f: "Ser", size: 56, anchor: "middle", fill: C.qd }), 0.35, 0, A.eataly - 0.4);
    o += popG(t, A.eataly - 0.3, 430, 190, tag("APRE EATALY", C.card, C.acc, 58, 32, -3), 0.35);
    o += QN.timbroSbatte(t, A.y2012 - 0.1, "21", "GIU", "2012", C.acc);
    return o;
  };

  // ---------- 6 · RISPOSTA ----------
  QN.scene.risposta = function (t) {
    var o = '<rect width="' + CW + '" height="430" fill="' + SKY + '"/><rect y="395" width="' + CW + '" height="35" fill="#B9B0A0"/>';
    o += terminal(t, 490, 396, 0.45, {});
    var va = 1 - P(t, A.carrelli - 0.6, 0.4);
    if (va > 0) o += '<g opacity="' + va + '">' + valigia(150, 360, 0.9, C.q) + aereo(820, 300, 0.8, -12) + '</g>';
    var ca = popT(t, A.carrelli - 0.4, 0.4);
    if (ca.o > 0) o += '<g opacity="' + ca.o + '">' + carrello(150, 380, 0.9 * (0.8 + 0.2 * ca.s)) + carrello(830, 380, 0.9 * (0.8 + 0.2 * ca.s)) + '</g>';
    o += '<rect y="430" width="' + CW + '" height="470" fill="' + C.card + '" opacity=".97"/><line x1="0" y1="430" x2="' + CW + '" y2="430" stroke="' + C.ink + '" stroke-width="5"/>';
    o += popG(t, A.risp - 0.05, 490, 545, QN.marchio(0, 0, 100, { anchor: "middle", maxW: 880 }), 0.35);
    o += popG(t, A.porta - 0.3, 490, 700, tag("LA PORTA DI ROMA PER I MONDIALI", C.card, C.q, 42, 28, -2), 0.35);
    o += popG(t, A.carrelli - 0.5, 490, 815, T(0, 0, "oggi, al posto delle valigie, i carrelli", { f: "Ser", size: 44, anchor: "middle", fill: C.qd }), 0.35);
    return o;
  };
})();
