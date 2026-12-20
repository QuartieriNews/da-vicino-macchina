/* ==========================================================================
   "Perché senza aerei?" n.5 · CENTOCELLE — l'aeroporto Francesco Baracca
   Cartolina 980 × 900 px, t = secondi del video.
   ========================================================================== */
(function () {
  "use strict";
  var C = QN.C, A = QN.A, CW = QN.CW, CH = QN.CH;
  var clamp = QN.clamp, lerp = QN.lerp, P = QN.P, eo = QN.eo;
  var T = QN.T, G = QN.G, popT = QN.popT, popG = QN.popG, tag = QN.tag;

  QN.periodo = function (t) {
    if (t >= A.torniamo && t < A.decenni) return { testo: "1923", colore: C.qd };
    if (t >= A.decenni && t < A.dett) return { testo: "1950", colore: C.qd };
    return { testo: "OGGI", colore: C.tree2 };
  };

  var CIELO = "#DCE8EE", ERBA = "#A9C47E", ERBA2 = "#8DB06A", PISTA = "#9A9DA3", GRIGIO = "#B9BCC2";
  var VERDE_I = "#2E8B57", ROSSO_I = "#C8102E", MURO = "#E4DCCB", ROSSO = C.acc;

  function aereo(x, y, s, col, op, rot) {
    return '<g opacity="' + (op === undefined ? 1 : op) + '" transform="translate(' + x + ',' + y + ') rotate(' + (rot || 0) + ') scale(' + s + ')">' +
      '<path d="M -90 0 Q -90 -14 -70 -14 L 70 -10 Q 96 -6 96 0 Q 96 6 70 10 L -70 14 Q -90 14 -90 0 Z" fill="' + col + '" stroke="' + C.ink + '" stroke-width="4"/>' +
      '<path d="M -10 -10 L -40 -70 L -16 -70 L 30 -10 Z" fill="' + col + '" stroke="' + C.ink + '" stroke-width="4"/>' +
      '<path d="M -10 10 L -40 70 L -16 70 L 30 10 Z" fill="' + col + '" stroke="' + C.ink + '" stroke-width="4"/>' +
      '<path d="M -80 -8 L -96 -36 L -82 -36 L -64 -8 Z" fill="' + col + '" stroke="' + C.ink + '" stroke-width="3"/></g>';
  }
  function aereoTratteggio(x, y, s, op) {
    return '<g opacity="' + op + '" transform="translate(' + x + ',' + y + ') scale(' + s + ')"><path d="M -90 0 Q -90 -14 -70 -14 L 70 -10 Q 96 -6 96 0 Q 96 6 70 10 L -70 14 Q -90 14 -90 0 Z M -10 -10 L -40 -70 L -16 -70 L 30 -10 M -10 10 L -40 70 L -16 70 L 30 10" fill="none" stroke="' + C.ink + '" stroke-width="5" stroke-dasharray="12 10"/></g>';
  }
  function biplano(x, y, s) {
    return '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')">' +
      '<rect x="-70" y="-10" width="140" height="22" rx="10" fill="#B9A27A" stroke="' + C.ink + '" stroke-width="4"/>' +
      '<rect x="-120" y="-44" width="240" height="14" rx="6" fill="#D8C6A0" stroke="' + C.ink + '" stroke-width="4"/>' +
      '<rect x="-120" y="16" width="240" height="14" rx="6" fill="#D8C6A0" stroke="' + C.ink + '" stroke-width="4"/>' +
      '<line x1="-90" y1="-30" x2="-90" y2="16" stroke="' + C.ink + '" stroke-width="4"/><line x1="90" y1="-30" x2="90" y2="16" stroke="' + C.ink + '" stroke-width="4"/>' +
      '<circle cx="76" cy="1" r="9" fill="' + C.ink + '"/><line x1="80" y1="-26" x2="80" y2="28" stroke="' + C.ink + '" stroke-width="5"/>' +
      '<circle cx="-20" cy="22" r="0"/></g>';
  }
  function recinzione(y, h, x0, x1) {
    var o = '<line x1="' + x0 + '" y1="' + (y - h) + '" x2="' + x1 + '" y2="' + (y - h) + '" stroke="' + C.ink + '" stroke-width="4"/>';
    for (var x = x0; x <= x1; x += 70) o += '<line x1="' + x + '" y1="' + y + '" x2="' + x + '" y2="' + (y - h - 14) + '" stroke="' + C.ink + '" stroke-width="5"/>';
    for (var k = x0; k < x1; k += 22) o += '<line x1="' + k + '" y1="' + y + '" x2="' + (k + 22) + '" y2="' + (y - h) + '" stroke="' + C.ink + '" stroke-width="1.5" opacity=".45"/><line x1="' + (k + 22) + '" y1="' + y + '" x2="' + k + '" y2="' + (y - h) + '" stroke="' + C.ink + '" stroke-width="1.5" opacity=".45"/>';
    return o;
  }
  function hangar(x, y, w, h, col) {
    return '<path d="M ' + x + ' ' + y + ' L ' + x + ' ' + (y - h * 0.55) + ' Q ' + (x + w / 2) + ' ' + (y - h * 1.25) + ' ' + (x + w) + ' ' + (y - h * 0.55) + ' L ' + (x + w) + ' ' + y + ' Z" fill="' + col + '" stroke="' + C.ink + '" stroke-width="4"/>' +
      '<rect x="' + (x + w * 0.2) + '" y="' + (y - h * 0.5) + '" width="' + (w * 0.6) + '" height="' + (h * 0.5) + '" fill="#7E828A" stroke="' + C.ink + '" stroke-width="3"/>';
  }
  function coccarda(x, y, r) {
    return '<circle cx="' + x + '" cy="' + y + '" r="' + r + '" fill="' + VERDE_I + '" stroke="' + C.ink + '" stroke-width="3"/><circle cx="' + x + '" cy="' + y + '" r="' + (r * 0.66) + '" fill="#fff"/><circle cx="' + x + '" cy="' + y + '" r="' + (r * 0.33) + '" fill="' + ROSSO_I + '"/>';
  }
  function edificio(x, y, w, h, col) {
    var o = '<rect x="' + x + '" y="' + (y - h) + '" width="' + w + '" height="' + h + '" fill="' + col + '" stroke="' + C.ink + '" stroke-width="4"/>';
    for (var fy = y - h + 24; fy < y - 30; fy += 46) for (var fx = x + 20; fx < x + w - 30; fx += 46) o += '<rect x="' + fx + '" y="' + fy + '" width="26" height="24" fill="#F6F1E6" stroke="' + C.ink + '" stroke-width="2"/>';
    return o;
  }

  // ---------- 1 · GANCIO ----------
  QN.scene.gancio = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + CIELO + '"/>';
    o += '<rect y="560" width="' + CW + '" height="340" fill="' + ERBA + '"/>';
    o += '<path d="M 400 560 L 580 560 L 900 900 L 80 900 Z" fill="' + PISTA + '" stroke="' + C.ink + '" stroke-width="4"/>';
    for (var k = 0; k < 5; k++) { var y0 = 580 + k * 64, y1 = y0 + 30; o += '<rect x="' + (486 - (y0 - 560) * 0.02) + '" y="' + y0 + '" width="' + (8 + (y0 - 560) * 0.04) + '" height="' + (y1 - y0) + '" fill="#fff"/>'; }
    // torre di controllo
    o += '<rect x="130" y="420" width="50" height="140" fill="' + MURO + '" stroke="' + C.ink + '" stroke-width="4"/><rect x="104" y="380" width="102" height="46" fill="#9EC3D6" stroke="' + C.ink + '" stroke-width="4"/><rect x="100" y="368" width="110" height="14" fill="' + C.ink + '"/>';
    // manica a vento
    o += '<line x1="820" y1="560" x2="820" y2="440" stroke="' + C.ink + '" stroke-width="5"/><path d="M 820 444 L 900 456 L 900 474 L 820 480 Z" fill="#F07F3C" stroke="' + C.ink + '" stroke-width="3"/>';
    var ae = popT(t, A.aereo1 - 0.2, 0.4);
    if (ae.o > 0) o += aereoTratteggio(490, 470, 0.9 * ae.s, ae.o);
    var no = popT(t, A.decolla - 0.15, 0.4);
    if (no.o > 0) o += '<g opacity="' + no.o + '" transform="translate(490,470) scale(' + no.s + ')"><circle r="120" fill="none" stroke="' + ROSSO + '" stroke-width="16"/><line x1="-85" y1="85" x2="85" y2="-85" stroke="' + ROSSO + '" stroke-width="16"/></g>';
    var l1 = popT(t, -1, 0.35), l2 = popT(t, A.aeroporto1 - 0.5, 0.35), l3 = popT(t, A.aereo1 - 0.6, 0.35);
    var th = lerp(lerp(118, 200, eo(P(t, A.aeroporto1 - 0.55, 0.3))), 300, eo(P(t, A.aereo1 - 0.65, 0.3)));
    o += '<g transform="translate(40,40) rotate(-2)">' +
      '<rect width="900" height="' + th + '" rx="26" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5" opacity="' + l1.o + '"/>' +
      G(T(36, 88, "PERCHÉ A CENTOCELLE", { size: 60 }), "", l1.o) +
      G(T(36, 172, "C'È UN AEROPORTO", { size: 60, fill: "#4A6B8A" }), "", l2.o) +
      G(T(36, 268, 'ma nessun aereo decolla<tspan fill="' + C.acc + '">?</tspan>', { f: "Ser", size: 60, fill: C.ink }), "", l3.o) + "</g>";
    return o;
  };

  // ---------- 2 · LUOGO: la recinzione di via di Centocelle ----------
  QN.scene.luogo = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + CIELO + '"/>';
    o += '<rect y="600" width="' + CW + '" height="300" fill="' + ERBA + '"/>';
    o += hangar(80, 600, 260, 200, GRIGIO) + hangar(620, 600, 300, 230, GRIGIO);
    o += '<line x1="470" y1="600" x2="470" y2="340" stroke="' + C.ink + '" stroke-width="5"/><path d="M 470 344 L 560 344 L 560 404 L 470 404 Z" fill="#fff" stroke="' + C.ink + '" stroke-width="3"/><rect x="470" y="344" width="30" height="60" fill="' + VERDE_I + '"/><rect x="530" y="344" width="30" height="60" fill="' + ROSSO_I + '"/>';
    o += '<rect y="740" width="' + CW + '" height="160" fill="#C9C3B6"/><line x1="0" y1="740" x2="' + CW + '" y2="740" stroke="' + C.ink + '" stroke-width="3"/>';
    var rc = eo(P(t, A.recinzione - 0.3, 0.8));
    if (rc > 0) o += '<g opacity="' + rc + '">' + recinzione(740, 150, 0, CW) + '</g>';
    var cs = popT(t, A.militare - 0.3, 0.45);
    if (cs.o > 0) o += '<g opacity="' + cs.o + '" transform="translate(300,560) scale(' + cs.s + ') rotate(-2)"><rect x="-190" y="-70" width="380" height="140" fill="#fff" stroke="' + ROSSO + '" stroke-width="10"/>' +
      T(0, -6, "ZONA MILITARE", { size: 50, anchor: "middle", fill: ROSSO, weight: 700 }) + T(0, 48, "LIMITE INVALICABILE", { size: 36, anchor: "middle", fill: C.ink, weight: 700 }) + '</g>';
    var pt = popT(t, A.partenza - 0.3, 0.45);
    if (pt.o > 0) o += aereoTratteggio(760, 170, 0.75 * pt.s, pt.o) + '<g opacity="' + pt.o + '">' + T(880, 120, "?", { size: 80, anchor: "middle", fill: ROSSO, weight: 700 }) + '</g>';
    var a1 = 1 - P(t, A.baracca - 0.6, 0.3);
    if (a1 > 0) o += '<g opacity="' + a1 + '">' + popG(t, A.via - 0.2, 490, 830, tag("VIA DI CENTOCELLE", C.card, C.ink, 48, 20, -2), 0.35) + '</g>';
    o += popG(t, A.baracca - 0.6, 490, 830, tag("AEROPORTO FRANCESCO BARACCA", C.card, "#4A6B8A", 38, 50, -2), 0.35);
    return o;
  };

  // ---------- 3 · 4 NOVEMBRE 1923: sfila la Regia Aeronautica ----------
  QN.scene.storia = function (t) {
    var o = QN.sfondoEpoca(t, false);
    o += '<rect y="600" width="' + CW + '" height="300" fill="#C9BC9A" opacity=".8"/><line x1="0" y1="600" x2="' + CW + '" y2="600" stroke="' + C.ink + '" stroke-width="3"/>';
    for (var i = 0; i < 3; i++) {
      var p = P(t, A.sfila - 0.4 + i * 0.35, 3.2);
      if (p <= 0) continue;
      var x = lerp(-180, 1180, p), y = 500 - i * 120 - Math.sin(p * 3) * 10;
      o += biplano(x - i * 60, y, 0.7);
    }
    // folla
    for (var k = 0; k < 14; k++) { var fx = 40 + k * 68; o += '<circle cx="' + fx + '" cy="' + (650 + (k % 2) * 10) + '" r="16" fill="#6B5A48"/><rect x="' + (fx - 18) + '" y="' + (668 + (k % 2) * 10) + '" width="36" height="40" rx="10" fill="#6B5A48"/>'; }
    o += popG(t, A.primo - 0.3, 490, 770, tag("PRIMO AEROPORTO D'ITALIA", C.card, C.ink, 46, 20, -2), 0.35);
    o += popG(t, A.regia - 0.3, 490, 860, T(0, 0, "sfila la Regia Aeronautica", { f: "Ser", size: 50, anchor: "middle", fill: C.ink }), 0.35);
    o += QN.timbroSbatte(t, A.novembre - 0.3, "4 NOV", "", "1923", C.qd);
    return o;
  };

  // ---------- 4 · I MOTORI, POI LA CHIUSURA ----------
  QN.scene.decenni = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.past + '"/>' + QN.retino(CW, CH, 0.06);
    var st = eo(P(t, A.dismesso - 1.2, 1.6));
    var ang = (t * 900) * (1 - st) + 900 * (A.dismesso - 1.2) * st;
    o += '<g transform="translate(490,430)">';
    var rm = clamp(P(t, A.motori - 0.6, 0.4)) * (1 - P(t, A.cinquanta, 0.6));
    for (var r = 0; r < 3; r++) { var rr = 230 + r * 40 + ((t * 120) % 40); o += '<circle r="' + rr + '" fill="none" stroke="' + C.qd + '" stroke-width="5" opacity="' + (0.5 * rm * (1 - r / 3)) + '" stroke-dasharray="30 20"/>'; }
    o += '<g transform="rotate(' + (ang % 360).toFixed(1) + ')"><path d="M -18 0 Q -30 -110 0 -200 Q 30 -110 18 0 Z" fill="#8A6A48" stroke="' + C.ink + '" stroke-width="4"/><path d="M -18 0 Q -30 110 0 200 Q 30 110 18 0 Z" fill="#8A6A48" stroke="' + C.ink + '" stroke-width="4"/></g>';
    o += '<circle r="34" fill="#6B6F75" stroke="' + C.ink + '" stroke-width="5"/></g>';
    var pd = 1 - P(t, A.cinquanta - 0.5, 0.3);
    if (pd > 0) o += '<g opacity="' + pd + '">' + popG(t, A.decenni - 0.1, 490, 150, tag("PER DECENNI", C.card, C.ink, 52, 22, -2), 0.35) + '</g>';
    var rmo = 1 - P(t, A.cinquanta - 0.4, 0.3);
    if (rmo > 0) o += '<g opacity="' + rmo + '">' + popG(t, A.motori - 0.3, 490, 760, T(0, 0, "il rumore dei motori", { f: "Ser", size: 52, anchor: "middle", fill: C.ink }), 0.35, 0) + '</g>';
    var tm = popT(t, A.dismesso - 0.2, 0.3);
    if (tm.o > 0) o += '<g opacity="' + tm.o + '" transform="translate(490,440) rotate(-12) scale(' + lerp(1.8, 1, eo(P(t, A.dismesso - 0.2, 0.3))) + ')"><rect x="-230" y="-60" width="460" height="120" rx="10" fill="' + C.past + '" fill-opacity=".92" stroke="' + ROSSO + '" stroke-width="10"/>' + T(0, 26, "DISMESSO", { size: 80, anchor: "middle", fill: ROSSO, weight: 700, ls: 6 }) + '</g>';
    o += popG(t, A.cinquanta - 0.3, 490, 150, tag("FINE ANNI '50", C.card, ROSSO, 52, 22, 2), 0.35);
    return o;
  };

  // ---------- 5 · IL DETTAGLIO: il COVI e il comando dell'Aeronautica ----------
  QN.scene.dettaglio = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.past + '"/>' + QN.retino(CW, CH, 0.06);
    var a1 = 1 - P(t, A.dentro - 0.5, 0.3);
    if (a1 > 0) o += '<g opacity="' + a1 + '">' + popG(t, A.dett + 0.05, 490, 450, tag("IL DETTAGLIO", C.card, C.acc, 64, 28, -4), 0.35) + '</g>';
    var sc = P(t, A.dentro - 0.4, 0.4);
    if (sc > 0) {
      var g = '<g opacity="' + sc + '"><rect width="' + CW + '" height="' + CH + '" fill="' + CIELO + '"/><rect y="600" width="' + CW + '" height="300" fill="' + ERBA + '"/>';
      g += edificio(120, 600, 330, 260, MURO);
      // antenne del comando
      g += '<line x1="200" y1="340" x2="200" y2="250" stroke="' + C.ink + '" stroke-width="5"/><line x1="180" y1="270" x2="220" y2="270" stroke="' + C.ink + '" stroke-width="4"/><path d="M 340 340 L 340 300 M 310 296 Q 340 260 370 296" fill="none" stroke="' + C.ink + '" stroke-width="5"/>';
      var ac = popT(t, A.accanto - 0.3, 0.45);
      if (ac.o > 0) g += '<g opacity="' + ac.o + '">' + edificio(560, 600, 320, 220, "#D9D2C2") + coccarda(720, 330, 40) + '</g>';
      g += recinzione(700, 90, 0, CW);
      g += '</g>';
      o += g;
      o += popG(t, A.covi - 0.2, 285, 230, tag("COVI", C.card, C.ink, 72, 26, -3), 0.35);
      var b1 = 1 - P(t, A.accanto - 0.5, 0.3);
      if (b1 > 0) {
        var cp = popT(t, A.capo - 0.2, 0.4);
        if (cp.o > 0) { var s4 = '<g opacity="' + (cp.o * b1) + '" transform="translate(680,260) scale(' + cp.s + ')"><rect x="-140" y="-44" width="280" height="88" rx="10" fill="#2F3A4A" stroke="' + C.ink + '" stroke-width="4"/>'; for (var k = 0; k < 4; k++) s4 += '<path d="M ' + (-96 + k * 64) + ' -22 l 7 14 l 15 2 l -11 10 l 3 15 l -14 -7 l -14 7 l 3 -15 l -11 -10 l 15 -2 Z" fill="#E8C35A"/>'; o += s4 + '</g>'; }
        o += '<g opacity="' + b1 + '">' + popG(t, A.operazioni - 0.3, 490, 810, T(0, 0, "guida le operazioni militari", { f: "Ser", size: 50, anchor: "middle", fill: C.ink }), 0.35) + '</g>';
      }
      o += popG(t, A.aeronautica2 - 0.3, 650, 810, tag("COMANDO AERONAUTICA ROMA", C.card, "#4A6B8A", 36, 44, 2), 0.35);
    }
    return o;
  };

  // ---------- 6 · OGGI: metà parco, metà militare ----------
  QN.scene.oggi = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="#EEF0E2"/>' + QN.retino(CW, CH, 0.04);
    var pk = eo(P(t, A.parco - 0.4, 0.7)), ml = eo(P(t, A.militare2 - 0.4, 0.7));
    o += '<path d="M 40 120 L 520 120 L 470 800 L 40 800 Z" fill="' + ERBA + '" opacity="' + (0.35 + 0.65 * pk) + '" stroke="' + C.ink + '" stroke-width="4"/>';
    o += '<path d="M 520 120 L 940 120 L 940 800 L 470 800 Z" fill="' + GRIGIO + '" opacity="' + (0.35 + 0.65 * ml) + '" stroke="' + C.ink + '" stroke-width="4"/>';
    // la vecchia pista che attraversa tutto
    o += '<path d="M 80 640 L 900 300 L 920 350 L 100 690 Z" fill="' + PISTA + '" opacity=".55"/>';
    if (pk > 0) for (var i = 0; i < 9; i++) o += '<g opacity="' + pk + '">' + QN.albero(110 + (i % 3) * 120, 220 + Math.floor(i / 3) * 140 + (i % 2) * 20, 34, 1) + '</g>';
    if (ml > 0) o += '<g opacity="' + ml + '">' + hangar(600, 330, 170, 120, "#9EA2A8") + hangar(770, 560, 150, 110, "#9EA2A8") + coccarda(860, 200, 34) + '</g>';
    var dv = eo(P(t, A.militare2 - 0.2, 0.6));
    if (dv > 0) o += '<path d="M 520 120 L ' + lerp(520, 470, dv) + ' ' + lerp(120, 800, dv) + '" stroke="' + ROSSO + '" stroke-width="8" stroke-dasharray="20 12"/>';
    o += popG(t, A.fino - 0.1, 490, 860, T(0, 0, "un solo aeroporto, due vite", { f: "Ser", size: 50, anchor: "middle", fill: C.qd }), 0.35);
    o += popG(t, A.parco - 0.3, 250, 560, tag("PARCO", C.card, C.tree2, 60, 24, -3), 0.35);
    o += popG(t, A.militare2 - 0.3, 720, 470, tag("MILITARE", C.card, C.ink, 56, 22, 3), 0.35);
    return o;
  };

  // ---------- 7 · RISPOSTA ----------
  QN.scene.risposta = function (t) {
    var o = '<rect width="' + CW + '" height="430" fill="' + CIELO + '"/>';
    o += '<rect y="330" width="' + CW + '" height="100" fill="' + ERBA + '"/>';
    o += hangar(60, 330, 200, 130, GRIGIO) + edificio(300, 330, 200, 140, MURO);
    o += '<line x1="560" y1="330" x2="560" y2="170" stroke="' + C.ink + '" stroke-width="4"/><rect x="560" y="172" width="78" height="44" fill="#fff" stroke="' + C.ink + '" stroke-width="3"/><rect x="560" y="172" width="26" height="44" fill="' + VERDE_I + '"/><rect x="612" y="172" width="26" height="44" fill="' + ROSSO_I + '"/>';
    o += recinzione(430, 70, 0, CW);
    var va = P(t, A.andati - 0.6, 2.2);
    if (va > 0 && va < 1) o += aereo(lerp(700, 1150, eo(va)), lerp(220, 90, eo(va)), 0.55, "#C9CDD3", 1, -10);
    o += '<rect y="430" width="' + CW + '" height="470" fill="' + C.card + '" opacity=".97"/><line x1="0" y1="430" x2="' + CW + '" y2="430" stroke="' + C.ink + '" stroke-width="5"/>';
    o += popG(t, A.risp - 0.05, 490, 545, QN.marchio(0, 0, 100, { anchor: "middle", maxW: 880 }), 0.35);
    o += popG(t, A.andati - 0.3, 490, 665, tag("GLI AEREI SE NE SONO ANDATI", C.card, "#4A6B8A", 44, 36, -2), 0.35);
    o += popG(t, A.militari - 0.2, 490, 765, tag("I MILITARI NO", C.card, C.ink, 50, 20, 2), 0.35);
    o += popG(t, A.nome - 0.2, 490, 855, T(0, 0, "restano il nome e i comandi", { f: "Ser", size: 50, anchor: "middle", fill: C.qd }), 0.35);
    return o;
  };
})();
