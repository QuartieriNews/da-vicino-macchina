/* ==========================================================================
   "Perché una palude?" n.3 · GARBATELLA — gli ex Mercati Generali all'Ostiense
   Cartolina 980 × 900 px, t = secondi del video.
   ========================================================================== */
(function () {
  "use strict";
  var C = QN.C, A = QN.A, CW = QN.CW, CH = QN.CH;
  var clamp = QN.clamp, lerp = QN.lerp, P = QN.P, eo = QN.eo, eio = QN.eio;
  var T = QN.T, G = QN.G, popT = QN.popT, popG = QN.popG, tag = QN.tag;

  QN.periodo = function (t) {
    if (t >= A.torniamo && t < A.anno2002 - 0.3) return { testo: "1922", colore: C.qd };
    if (t >= A.anno2002 - 0.3 && t < A.dett) return { testo: "2002", colore: C.qd };
    if (t >= A.dett && t < A.nelcant) return { testo: "PRIMA", colore: C.qd };
    if (t >= A.nelcant && t < A.fino) return { testo: "DAL 2002", colore: C.qd };
    if (t >= A.fino && t < A.intanto) return { testo: "2026", colore: C.qd };
    return { testo: "OGGI", colore: C.tree2 };
  };

  var SKY = "#D9DEE4", PRATO = "#A9B68E", MATTONE = "#C27A57", MATTONE2 = "#9E5C3E", TETTO = "#8E8A86";
  var ACQUA = "#7FA7BE", ACQUA2 = "#5F8BA6", CANNA = "#9A8B55", PIOPPO = "#B7C7A2", SALICE = "#7E9C58";

  function h(i) { var x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); }

  // un padiglione del mercato: base al centro (x, y), scala s, v = abbandono 0..1
  function padiglione(x, y, s, v) {
    var r = '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')">';
    r += '<rect x="-200" y="-150" width="400" height="150" fill="' + MATTONE + '" stroke="' + C.ink + '" stroke-width="5"/>';
    r += '<path d="M -216 -150 Q 0 -250 216 -150 Z" fill="' + TETTO + '" stroke="' + C.ink + '" stroke-width="5"/>';
    r += '<path d="M -60 -195 L -60 -160 M 0 -205 L 0 -160 M 60 -195 L 60 -160" stroke="' + C.ink + '" stroke-width="3" opacity=".5"/>';
    for (var k = 0; k < 5; k++) {
      var wx = -170 + k * 72, rot = v > 0.4 && h(k + 3) < 0.45;
      r += '<path d="M ' + wx + ' -30 L ' + wx + ' -96 A 26 26 0 0 1 ' + (wx + 52) + ' -96 L ' + (wx + 52) + ' -30 Z" fill="' + (rot ? "#3A3540" : "#E9E1CC") + '" stroke="' + C.ink + '" stroke-width="3"/>';
      if (!rot) r += '<path d="M ' + (wx + 26) + ' -120 L ' + (wx + 26) + ' -30 M ' + wx + ' -70 L ' + (wx + 52) + ' -70" stroke="' + C.ink + '" stroke-width="2"/>';
    }
    r += '<rect x="-220" y="-10" width="440" height="10" fill="' + MATTONE2 + '" stroke="' + C.ink + '" stroke-width="3"/>';
    if (v > 0) {
      var g = '<g opacity="' + v + '">';
      g += '<path d="M -150 -150 l 10 30 l -8 20 M 120 -140 l -10 22 l 8 18" fill="none" stroke="' + C.ink + '" stroke-width="2.5" opacity=".6"/>';
      [[-200, -60, 40], [200, -40, 46], [-90, -150, 26], [150, -150, 22]].forEach(function (e2, i) {
        g += '<circle cx="' + e2[0] + '" cy="' + e2[1] + '" r="' + e2[2] + '" fill="' + (i % 2 ? C.tree : C.tree2) + '" opacity=".9"/>';
      });
      r += g + '</g>';
    }
    return r + '</g>';
  }
  // il serbatoio dell'acqua
  function serbatoio(x, y, s) {
    return '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')"><rect x="-22" y="-300" width="44" height="300" fill="#B9AE98" stroke="' + C.ink + '" stroke-width="4"/>' +
      '<rect x="-70" y="-390" width="140" height="100" rx="10" fill="#A99D88" stroke="' + C.ink + '" stroke-width="5"/>' +
      '<path d="M -70 -360 L 70 -360 M -70 -330 L 70 -330" stroke="' + C.ink + '" stroke-width="2.5" opacity=".5"/>' +
      '<path d="M -80 -390 L 0 -420 L 80 -390 Z" fill="' + TETTO + '" stroke="' + C.ink + '" stroke-width="4"/></g>';
  }
  // canne palustri: k = quanto sono cresciute 0..1
  function canne(x, y, n, s, t, k) {
    if (k <= 0) return "";
    var r = '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')">';
    for (var i = 0; i < n; i++) {
      var dx = (i - n / 2) * 14 + h(i + x) * 8, hh = (90 + h(i * 3 + x) * 70) * k, sw = Math.sin(t * 1.6 + i) * 6 * k;
      r += '<path d="M ' + dx + ' 0 Q ' + (dx + sw * 0.5) + ' ' + (-hh * 0.5) + ' ' + (dx + sw) + ' ' + (-hh) + '" fill="none" stroke="' + CANNA + '" stroke-width="4" stroke-linecap="round"/>';
      if (k > 0.6) r += '<ellipse cx="' + (dx + sw) + '" cy="' + (-hh - 8) + '" rx="5" ry="13" fill="#7A5A3A"/>';
      r += '<path d="M ' + dx + ' ' + (-hh * 0.35) + ' q 18 -10 26 -34" fill="none" stroke="' + C.tree + '" stroke-width="3" opacity=".8"/>';
    }
    return r + '</g>';
  }
  function salice(x, y, s, t) {
    if (s <= 0) return "";
    var r = '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')"><path d="M -8 0 L -6 -120 L 6 -120 L 8 0 Z" fill="#6E5A44" stroke="' + C.ink + '" stroke-width="3"/>';
    r += '<ellipse cx="0" cy="-150" rx="95" ry="60" fill="' + SALICE + '" stroke="' + C.ink + '" stroke-width="3"/>';
    for (var i = 0; i < 11; i++) {
      var dx = -85 + i * 17, sw = Math.sin(t * 1.3 + i) * 5;
      r += '<path d="M ' + dx + ' -140 Q ' + (dx + sw) + ' -90 ' + (dx + sw * 1.5) + ' ' + (-40 - h(i + 7) * 40) + '" fill="none" stroke="' + C.tree2 + '" stroke-width="5" stroke-linecap="round"/>';
    }
    return r + '</g>';
  }
  function pioppo(x, y, s) {
    if (s <= 0) return "";
    return '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')"><rect x="-7" y="-90" width="14" height="90" fill="#E4E0D4" stroke="' + C.ink + '" stroke-width="3"/>' +
      '<ellipse cx="0" cy="-200" rx="52" ry="130" fill="' + PIOPPO + '" stroke="' + C.ink + '" stroke-width="3"/>' +
      '<path d="M -20 -260 q 10 30 0 60 M 18 -220 q -8 30 0 60" fill="none" stroke="#EEF2E6" stroke-width="5" opacity=".7"/></g>';
  }
  function laghetto(x, y, rx, ry, k, t) {
    if (k <= 0) return "";
    var r = '<g transform="translate(' + x + ',' + y + ') scale(' + k + ',' + k + ')"><ellipse rx="' + rx + '" ry="' + ry + '" fill="' + ACQUA + '" stroke="' + ACQUA2 + '" stroke-width="5"/>';
    for (var i = 0; i < 3; i++) { var ph = (t * 0.3 + i / 3) % 1; r += '<ellipse rx="' + rx * 0.3 * (0.4 + ph) + '" ry="' + ry * 0.3 * (0.4 + ph) + '" cx="' + (-rx * 0.3 + i * rx * 0.3) + '" fill="none" stroke="#E6EEF2" stroke-width="2" opacity="' + (1 - ph) * 0.7 + '"/>'; }
    return r + '</g>';
  }
  function ruspa(x, y, s, braccio) {
    return '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')"><rect x="-110" y="-90" width="170" height="70" rx="8" fill="#E2B33C" stroke="' + C.ink + '" stroke-width="4"/>' +
      '<rect x="-80" y="-145" width="80" height="58" fill="#E2B33C" stroke="' + C.ink + '" stroke-width="4"/><rect x="-70" y="-136" width="60" height="36" fill="#BFD3DE" stroke="' + C.ink + '" stroke-width="3"/>' +
      '<rect x="-120" y="-22" width="190" height="34" rx="17" fill="' + C.ink + '"/>' + [-95, -55, -15, 25, 55].map(function (cx) { return '<circle cx="' + cx + '" cy="-5" r="10" fill="#6B6670"/>'; }).join("") +
      '<g transform="translate(60,-70) rotate(' + braccio + ')"><rect x="0" y="-9" width="110" height="18" fill="#E2B33C" stroke="' + C.ink + '" stroke-width="4"/><path d="M 100 -20 L 150 -10 L 150 50 L 110 30 Z" fill="#8A8590" stroke="' + C.ink + '" stroke-width="4"/></g></g>';
  }
  function cassetta(x, y, s, tipo) {
    var r = '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')"><rect x="-70" y="-40" width="140" height="70" fill="#D7B27A" stroke="' + C.ink + '" stroke-width="4"/><path d="M -70 -5 L 70 -5" stroke="' + C.ink + '" stroke-width="3"/>';
    if (tipo === 0) for (var i = 0; i < 5; i++) r += '<circle cx="' + (-48 + i * 24) + '" cy="-46" r="16" fill="' + (i % 2 ? "#E0533D" : "#E8843A") + '" stroke="' + C.ink + '" stroke-width="3"/>';
    if (tipo === 1) for (var j = 0; j < 4; j++) r += '<path d="M ' + (-50 + j * 32) + ' -40 q -16 -40 6 -60 q 22 20 6 60 Z" fill="' + C.tree + '" stroke="' + C.ink + '" stroke-width="3"/>';
    if (tipo === 2) for (var k = 0; k < 2; k++) r += '<g transform="translate(' + (-28 + k * 56) + ',' + (-50 - k * 6) + ')"><path d="M -34 0 Q 0 -22 30 0 Q 0 22 -34 0 Z M 30 0 L 46 -14 L 46 14 Z" fill="#9FB4C4" stroke="' + C.ink + '" stroke-width="3"/><circle cx="-18" cy="-3" r="3" fill="' + C.ink + '"/></g>';
    return r + '</g>';
  }
  function camion(x, y, s) {
    return '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')"><rect x="-160" y="-110" width="210" height="100" fill="#FBF7EE" stroke="' + C.ink + '" stroke-width="4"/>' +
      '<path d="M 50 -80 L 110 -80 L 140 -40 L 140 -10 L 50 -10 Z" fill="' + C.q + '" stroke="' + C.ink + '" stroke-width="4"/><rect x="66" y="-72" width="44" height="28" fill="#BFD3DE" stroke="' + C.ink + '" stroke-width="3"/>' +
      '<circle cx="-110" cy="-6" r="22" fill="' + C.ink + '"/><circle cx="95" cy="-6" r="22" fill="' + C.ink + '"/>' + cassetta(-90, -60, 0.45, 0) + cassetta(-20, -60, 0.45, 1) + '</g>';
  }
  function cibele(x, y, s) {
    return '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')"><rect x="-90" y="-60" width="180" height="60" fill="#E8E2D4" stroke="' + C.ink + '" stroke-width="4"/>' +
      '<path d="M -60 -60 L -60 -150 L 60 -150 L 60 -60 Z" fill="#DCD4C2" stroke="' + C.ink + '" stroke-width="4"/>' +
      '<path d="M -44 -60 Q -50 -170 0 -190 Q 50 -170 44 -60 Z" fill="#F1ECE0" stroke="' + C.ink + '" stroke-width="4"/>' +
      '<circle cx="0" cy="-215" r="30" fill="#F1ECE0" stroke="' + C.ink + '" stroke-width="4"/>' +
      '<path d="M -30 -238 L -30 -262 L -18 -262 L -18 -252 L -6 -252 L -6 -266 L 6 -266 L 6 -252 L 18 -252 L 18 -262 L 30 -262 L 30 -238 Z" fill="#E6DFCF" stroke="' + C.ink + '" stroke-width="3"/>' +
      '<path d="M -40 -120 Q -10 -110 20 -128" fill="none" stroke="' + C.ink + '" stroke-width="2.5" opacity=".5"/></g>';
  }
  function studentato(x, y, w, hh, k) {
    if (k <= 0) return "";
    var r = '<g transform="translate(' + x + ',' + y + ') scale(1,' + k + ')"><rect x="' + -w / 2 + '" y="' + -hh + '" width="' + w + '" height="' + hh + '" fill="#E8EBEE" stroke="' + C.ink + '" stroke-width="4"/>';
    for (var fy = -hh + 20; fy < -30; fy += 44) for (var fx = -w / 2 + 18; fx < w / 2 - 30; fx += 40) r += '<rect x="' + fx + '" y="' + fy + '" width="24" height="26" fill="#9FB8C8" stroke="' + C.ink + '" stroke-width="2"/>';
    return r + '</g>';
  }
  function recinto(y) {
    var r = '<g opacity=".9">';
    r += '<line x1="0" y1="' + (y - 70) + '" x2="' + CW + '" y2="' + (y - 70) + '" stroke="#6B6670" stroke-width="5"/>';
    for (var x = 20; x < CW; x += 120) r += '<rect x="' + (x - 5) + '" y="' + (y - 80) + '" width="10" height="90" fill="#6B6670"/>';
    for (var d = -100; d < CW + 100; d += 30) r += '<path d="M ' + d + ' ' + (y - 70) + ' l 70 70 M ' + (d + 70) + ' ' + (y - 70) + ' l -70 70" stroke="#8A8590" stroke-width="2" opacity=".7"/>';
    return r + '</g>';
  }

  // il paesaggio della palude: crescita k = 0..1 per ogni elemento; via = x della ruspa (le piante a sinistra spariscono)
  function palude(t, kl, ks, kp, kc, via) {
    via = via === undefined ? -999 : via;
    function vivo(x) { return x > via ? 1 : clamp(1 - (via - x) / 60); }
    var o = laghetto(490, 760, 300, 70, kl, t);
    o += salice(150, 790, ks * vivo(150) * 0.95, t);
    o += pioppo(830, 780, kp * vivo(830)) + pioppo(735, 800, kp * vivo(735) * 0.8);
    [[230, 790, 7], [400, 815, 6], [600, 820, 7], [690, 790, 5], [330, 770, 5]].forEach(function (c) {
      o += canne(c[0], c[1], c[2], 1, t, kc * vivo(c[0]));
    });
    return o;
  }

  // ---------- 1 · GANCIO ----------
  QN.scene.gancio = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + SKY + '"/><rect y="770" width="' + CW + '" height="130" fill="' + PRATO + '"/>';
    o += serbatoio(880, 770, 0.85) + padiglione(250, 760, 0.95, 1) + padiglione(640, 770, 0.8, 1);
    var k = eo(P(t, A.palude - 0.6, 1.0));
    o += palude(t, k, k, k, k);
    o += '<g opacity=".55">' + recinto(905) + '</g>';
    var l1 = popT(t, -1, 0.35), l2 = popT(t, A.mercati - 0.4, 0.35), l3 = popT(t, A.palude - 0.7, 0.4);
    var th = lerp(lerp(118, 200, eo(P(t, A.mercati - 0.45, 0.3))), 300, eo(P(t, A.palude - 0.72, 0.3)));
    o += '<g transform="translate(40,40) rotate(-2)">' +
      '<rect width="900" height="' + th + '" rx="26" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5" opacity="' + l1.o + '"/>' +
      G(T(36, 88, "PERCHÉ ALL'OSTIENSE", { size: 64 }), "", l1.o) +
      G(T(36, 172, "NEGLI EX MERCATI GENERALI", { size: 60 }), "", l2.o) +
      G(T(36, 268, 'era nata una palude<tspan fill="' + C.acc + '">?</tspan>', { f: "Ser", size: 74, fill: C.q }), "", l3.o) + "</g>";
    return o;
  };

  // ---------- 2 · LUOGO: la mappa ----------
  QN.scene.luogo = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="#EEF0E2"/>';
    o += '<path d="M 60 0 C 160 200 40 420 140 620 C 200 760 120 860 160 900" fill="none" stroke="' + ACQUA + '" stroke-width="44"/>';
    o += T(70, 560, "Tevere", { f: "Ser", size: 36, fill: ACQUA2 });
    // la Garbatella, a est
    o += '<path d="M ' + CW + ' 160 C 860 200 820 420 870 640 C 900 720 ' + CW + ' 760 ' + CW + ' 760 Z" fill="' + PRATO + '" opacity=".55"/>';
    o += popG(t, A.garbatella - 0.1, 870, 300, T(0, 0, "Garbatella", { f: "Ser", size: 48, anchor: "middle", fill: C.qd }), 0.35, 4);
    // via Ostiense
    o += '<path d="M 420 -20 C 380 300 360 600 300 920" fill="none" stroke="' + C.asph + '" stroke-width="34"/>';
    o += '<path d="M 420 -20 C 380 300 360 600 300 920" fill="none" stroke="' + C.line + '" stroke-width="3" stroke-dasharray="24 18"/>';
    o += popG(t, A.via - 0.1, 285, 170, tag("VIA OSTIENSE", C.card, C.ink, 40, 18, -6), 0.35);
    // l'area degli ex Mercati Generali
    var ar = eo(P(t, A.siamo, 0.6));
    if (ar > 0) {
      o += '<g opacity="' + ar + '"><path d="M 420 250 L 760 230 L 790 640 L 400 660 Z" fill="#D9CDB8" stroke="' + C.ink + '" stroke-width="4"/>';
      var pd = popT(t, A.padiglioni - 0.3, 0.4);
      if (pd.o > 0) for (var i = 0; i < 6; i++) o += '<rect x="' + (450 + (i % 3) * 105) + '" y="' + (290 + Math.floor(i / 3) * 140) + '" width="80" height="100" rx="6" fill="' + MATTONE + '" stroke="' + C.ink + '" stroke-width="3" opacity="' + pd.o + '"/>';
      o += '</g>';
    }
    var rc = eo(P(t, A.recinzione - 0.3, 0.9));
    if (rc > 0) o += '<path d="M 420 250 L 760 230 L 790 640 L 400 660 Z" fill="none" stroke="' + C.acc + '" stroke-width="7" stroke-dasharray="' + 1500 * rc + ' 1600"/>';
    o += popG(t, A.ettari - 0.15, 595, 600, tag("9 ETTARI", C.card, C.q, 52, 22, -3), 0.35);
    var pin = popT(t, A.siamo + 0.3, 0.4);
    if (pin.o > 0) o += '<g opacity="' + pin.o + '" transform="translate(600,250) scale(' + pin.s + ')"><path d="M 0 0 C -40 -50 -40 -110 0 -110 C 40 -110 40 -50 0 0 Z" fill="' + C.acc + '" stroke="' + C.ink + '" stroke-width="4"/><circle cx="0" cy="-74" r="14" fill="' + C.card + '"/></g>';
    o += popG(t, A.siamo + 0.2, 600, 770, tag("EX MERCATI GENERALI", C.ink, C.card, 42, 18, 2), 0.35);
    return o;
  };

  // ---------- 3 · 1922-2002: il mercato ----------
  QN.scene.storia = function (t) {
    var o = QN.sfondoEpoca(t);
    o += QN.timbroSbatte(t, A.anno1922 - 0.1, "", "", "1922", C.qd);
    var cut = A.anno2002 - 0.4;
    var fa = P(t, A.aprono - 0.5, 0.5) * (1 - P(t, cut, 0.35));
    if (fa > 0) {
      var a = '<rect y="760" width="' + CW + '" height="140" fill="#CBBF9F"/>' + padiglione(490, 760, 1.2, 0);
      a += popG(t, A.aprono - 0.1, 400, 300, tag("I MERCATI GENERALI", C.card, C.qd, 46, 20, -3), 0.35);
      a += popG(t, A.frutta - 0.1, 250, 840, cassetta(0, 0, 1, 0), 0.35);
      a += popG(t, A.verdura - 0.1, 490, 850, cassetta(0, 0, 1, 1), 0.35);
      a += popG(t, A.pesce - 0.1, 730, 840, cassetta(0, 0, 1, 2), 0.35);
      a += popG(t, A.roma - 0.5, 420, 400, T(0, 0, "per tutta Roma", { f: "Ser", size: 50, anchor: "middle", fill: C.qd }), 0.35);
      o += '<g opacity="' + fa + '">' + a + '</g>';
    }
    var fb = P(t, cut, 0.35);
    if (fb > 0) {
      var b = '<rect y="760" width="' + CW + '" height="140" fill="#CBBF9F"/>' + padiglione(490, 760, 1.2, 0.6);
      b += popG(t, A.anno2002 - 0.2, 400, 280, tag("2002 · CHIUDONO", C.card, C.acc, 54, 22, -3), 0.35);
      var cm = P(t, A.traslocano - 0.2, 1.8);
      if (cm > 0 && cm < 1) b += camion(lerp(330, 1150, eio(cm)), 850, 0.9);
      b += popG(t, A.guidonia - 0.1, 700, 400, tag("A GUIDONIA ▸", C.ink, C.card, 46, 20, 3), 0.35);
      o += '<g opacity="' + fb + '">' + b + '</g>';
    }
    return o;
  };

  // ---------- 4 · IL DETTAGLIO: l'Almone ----------
  QN.scene.dettaglio = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.card + '"/>' + QN.retino(CW, CH, 0.05);
    var a1 = 1 - P(t, A.cent - 0.5, 0.3);
    if (a1 > 0) o += '<g opacity="' + a1 + '">' + popG(t, A.dett + 0.05, 490, 450, tag("IL DETTAGLIO", C.card, C.acc, 64, 28, -4), 0.35) + '</g>';
    var fb = P(t, A.cent - 0.5, 0.35);
    if (fb > 0) {
      var b = '<rect width="' + CW + '" height="' + CH + '" fill="#E4E8D6"/>';
      b += '<path d="M 0 0 L ' + CW + ' 0 L ' + CW + ' 900 L 0 900 Z" fill="' + PRATO + '" opacity=".35"/>';
      var d = 1 - P(t, A.deviato - 0.3, 0.5);
      var fl = eo(P(t, A.almone - 0.6, 1.2));
      var path = "M " + CW + " 160 C 760 260 640 220 520 380 C 420 520 300 520 180 640 C 100 720 60 820 -20 900";
      if (fl > 0) {
        b += '<path d="' + path + '" fill="none" stroke="' + ACQUA + '" stroke-width="56" stroke-linecap="round" stroke-dasharray="' + 1400 * fl + ' 1500" opacity="' + (0.25 + 0.75 * d) + '"/>';
        b += '<path d="' + path + '" fill="none" stroke="#E6EEF2" stroke-width="4" stroke-dasharray="20 30" stroke-dashoffset="' + (-t * 40) + '" opacity="' + 0.8 * d * fl + '"/>';
      }
      // il letto vecchio dopo la deviazione
      var dv = P(t, A.deviato - 0.2, 0.5);
      if (dv > 0) b += '<path d="' + path + '" fill="none" stroke="' + ACQUA2 + '" stroke-width="6" stroke-dasharray="18 14" opacity="' + dv + '"/>';
      b += canne(560, 400, 6, 0.8, t, fl) + canne(220, 640, 6, 0.8, t, fl);
      b += popG(t, A.cent - 0.2, 300, 120, tag("PIÙ DI 100 ANNI FA", C.card, C.qd, 44, 20, -3), 0.35);
      b += '<g opacity="' + (1 - P(t, A.deviato - 0.3, 0.3)) + '">' + popG(t, A.almone - 0.1, 470, 560, tag("L'ALMONE", C.card, ACQUA2, 56, 24, -4), 0.35) + '</g>';
      var cb = popT(t, A.statua - 0.3, 0.45);
      if (cb.o > 0) {
        b += '<g opacity="' + cb.o + '" transform="translate(770,620) scale(' + cb.s + ')">' + cibele(0, 0, 0.95);
        var sp = (t - A.statua) % 1.2;
        if (t > A.statua) for (var i = 0; i < 5; i++) { var q = clamp(sp / 1.2); b += '<circle cx="' + (-70 + i * 35) + '" cy="' + lerp(-200, -20, q) + '" r="7" fill="' + ACQUA + '" opacity="' + (1 - q) + '"/>'; }
        b += '</g>';
      }
      b += popG(t, A.sacro - 0.15, 300, 760, T(0, 0, "un fiume sacro", { f: "Ser", size: 54, anchor: "middle", fill: C.qd }), 0.35);
      b += popG(t, A.cibele - 0.1, 770, 690, tag("LA DEA CIBELE", C.card, C.q, 40, 18, 3), 0.35);
      b += popG(t, A.deviato - 0.1, 470, 560, tag("DEVIATO", C.card, C.acc, 56, 24, -4), 0.35);
      o += '<g opacity="' + fb + '">' + b + '</g>';
    }
    return o;
  };

  // ---------- 5 · LA PALUDE nel cantiere abbandonato ----------
  function sfondoArea(t, v) {
    return '<rect width="' + CW + '" height="' + CH + '" fill="' + SKY + '"/><rect y="770" width="' + CW + '" height="130" fill="' + PRATO + '"/>' +
      serbatoio(880, 770, 0.85) + padiglione(250, 760, 0.95, v) + padiglione(640, 770, 0.8, v);
  }
  QN.scene.palude = function (t) {
    var o = sfondoArea(t, 1);
    o += palude(t, eo(P(t, A.laghetto - 0.5, 1.0)), eo(P(t, A.salici - 0.3, 0.6)), eo(P(t, A.pioppi - 0.3, 0.6)), eo(P(t, A.canne - 0.4, 0.8)));
    o += popG(t, A.cantiere - 0.1, 490, 150, tag("NEL CANTIERE ABBANDONATO", C.card, C.ink, 44, 20, -2), 0.35);
    var w = [[A.laghetto, A.salici, "UN LAGHETTO"], [A.salici, A.pioppi, "SALICI"], [A.pioppi, A.canne, "PIOPPI BIANCHI"], [A.canne, A.fino + 2, "CANNE PALUSTRI"]];
    w.forEach(function (x) {
      var f = 1 - P(t, x[1] - 0.25, 0.25);
      if (f > 0) o += '<g opacity="' + f + '">' + popG(t, x[0] - 0.15, 490, 280, tag(x[2], C.card, C.q, 56, 24, 3), 0.3) + '</g>';
    });
    return o;
  };

  // ---------- 6 · GENNAIO 2026: le ruspe ----------
  QN.scene.ruspe = function (t) {
    var o = sfondoArea(t, 1);
    var rx = lerp(-260, 1240, eio(P(t, A.ruspe - 0.4, A.tagliano + 1.6 - A.ruspe)));
    o += palude(t, 1, 1, 1, 1, rx - 60);
    var rv = P(t, A.ruspe - 0.4, 0.1) * (1 - P(t, A.tagliano + 1.6, 0.2));
    if (rv > 0) o += '<g opacity="' + rv + '">' + ruspa(rx, 860, 0.9, -15 + Math.sin(t * 3) * 10) + '</g>';
    var g1 = 1 - P(t, A.wwf - 0.5, 0.3);
    if (g1 > 0) o += '<g opacity="' + g1 + '">' + popG(t, A.gennaio - 0.15, 490, 140, tag("GENNAIO 2026", C.card, C.acc, 58, 24, -3), 0.35) +
      popG(t, A.ruspe, 490, 260, T(0, 0, "le ruspe del Comune", { f: "Ser", size: 50, anchor: "middle", fill: C.qd }), 0.35) + '</g>';
    var c1 = popT(t, A.wwf - 0.3, 0.4);
    if (c1.o > 0) o += '<g opacity="' + c1.o + '" transform="translate(255,250) rotate(-2) scale(' + c1.s + ')"><rect x="-215" y="-110" width="430" height="190" rx="22" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5"/>' +
      T(0, -40, "WWF", { size: 52, anchor: "middle", ls: 3, fill: C.tree2 }) + T(0, 36, "una zona umida", { f: "Ser", size: 48, anchor: "middle", fill: C.qd }) + '</g>';
    var c2 = popT(t, A.comune2 - 0.3, 0.4);
    if (c2.o > 0) o += '<g opacity="' + c2.o + '" transform="translate(725,250) rotate(2) scale(' + c2.s + ')"><rect x="-215" y="-110" width="430" height="190" rx="22" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5"/>' +
      T(0, -40, "IL COMUNE", { size: 52, anchor: "middle", ls: 3, fill: C.q }) + T(0, 36, "solo acqua piovana", { f: "Ser", size: 46, anchor: "middle", fill: C.qd }) + '</g>';
    return o;
  };

  // ---------- 7 · INTANTO: il progetto ----------
  QN.scene.progetto = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + SKY + '"/>';
    var k = eo(P(t, A.studentato - 0.4, 1.2));
    o += studentato(130, 700, 200, 260, k) + studentato(450, 690, 240, 300, clamp(k * 1.2 - 0.1)) + studentato(760, 700, 200, 240, clamp(k * 1.3 - 0.2));
    o += '<rect y="770" width="' + CW + '" height="130" fill="' + PRATO + '"/>' + serbatoio(880, 770, 0.85) + padiglione(250, 760, 0.95, 0.6) + padiglione(640, 770, 0.8, 0.6);
    o += popG(t, A.studentato - 0.1, 490, 140, tag("UNO STUDENTATO", C.card, C.qd, 58, 24, -3), 0.35);
    o += popG(t, A.duemila - 0.2, 490, 250, T(0, 0, "circa 2.000 posti", { f: "Ser", size: 56, anchor: "middle", fill: C.qd }), 0.35);
    o += '<g opacity="' + (1 - P(t, A.comitati - 0.4, 0.3)) + '">' + popG(t, A.americano - 0.5, 490, 360, tag("CON UN FONDO AMERICANO", C.ink, C.card, 40, 18, 2), 0.35) + '</g>';
    var cm = popT(t, A.comitati - 0.3, 0.4);
    if (cm.o > 0) {
      var r = '<g opacity="' + cm.o + '">';
      for (var i = 0; i < 7; i++) {
        var x = 190 + i * 100, bob = Math.sin(t * 3 + i) * 4;
        r += '<g transform="translate(' + x + ',' + (880 + bob) + ')"><circle cy="-92" r="20" fill="' + C.ink + '"/><path d="M -24 0 L -20 -66 Q 0 -78 20 -66 L 24 0 Z" fill="' + C.ink + '"/>';
        if (i % 2 === 0) r += '<line x1="22" y1="-60" x2="30" y2="-150" stroke="' + C.ink + '" stroke-width="5"/><rect x="0" y="-205" width="64" height="58" rx="4" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="4"/>';
        r += '</g>';
      }
      o += r + '</g>';
      o += popG(t, A.contestano - 0.4, 490, 370, tag("I COMITATI LO CONTESTANO", C.card, C.acc, 42, 18, 2), 0.35);
    }
    return o;
  };

  // ---------- 8 · RISPOSTA ----------
  QN.scene.risposta = function (t) {
    var o = '<rect width="490" height="430" fill="#E4E8D6"/>';
    o += '<path d="M 490 80 C 380 140 300 160 240 240 C 180 320 80 330 -10 400" fill="none" stroke="' + ACQUA + '" stroke-width="46" stroke-linecap="round"/>';
    o += canne(120, 300, 6, 0.6, t, 1) + canne(360, 220, 5, 0.6, t, 1);
    o += '<rect x="490" width="490" height="430" fill="' + SKY + '"/><rect x="490" y="360" width="490" height="70" fill="' + PRATO + '"/>';
    o += padiglione(640, 360, 0.5, 1) + serbatoio(900, 360, 0.5);
    o += laghetto(735, 380, 200, 36, 1, t) + canne(600, 390, 5, 0.6, t, 1) + canne(860, 395, 5, 0.6, t, 1);
    o += '<g transform="translate(140,60)">' + tag("L'ALMONE", C.card, ACQUA2, 40, 16, -4) + '</g>';
    o += '<g transform="translate(860,60)">' + tag("OGGI", C.card, C.tree2, 40, 16, 4) + '</g>';
    o += '<line x1="490" y1="0" x2="490" y2="430" stroke="' + C.ink + '" stroke-width="5"/>';
    o += '<rect y="430" width="' + CW + '" height="470" fill="' + C.card + '" opacity=".97"/><line x1="0" y1="430" x2="' + CW + '" y2="430" stroke="' + C.ink + '" stroke-width="5"/>';
    o += popG(t, A.risp - 0.05, 490, 545, QN.marchio(0, 0, 100, { anchor: "middle", maxW: 880 }), 0.35);
    o += popG(t, A.letto - 0.45, 490, 652, T(0, 0, "il letto di un antico fiume", { f: "Ser", size: 62, fill: C.qd, anchor: "middle" }), 0.35);
    o += popG(t, A.abbandono2 - 0.5, 490, 755, T(0, 0, "VENT'ANNI DI ABBANDONO", { size: 56, anchor: "middle", ls: 2 }), 0.35);
    o += popG(t, A.tornate - 0.4, 490, 852, T(0, 0, "e la natura è tornata", { f: "Ser", size: 64, fill: C.q, anchor: "middle" }), 0.35);
    return o;
  };
})();
