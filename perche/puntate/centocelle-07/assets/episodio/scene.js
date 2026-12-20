/* ==========================================================================
   "Perché fiori e alberi?" n.7 · CENTOCELLE — i nomi botanici delle strade
   Cartolina 980 × 900 px, t = secondi del video.
   ========================================================================== */
(function () {
  "use strict";
  var C = QN.C, A = QN.A, CW = QN.CW, CH = QN.CH;
  var clamp = QN.clamp, lerp = QN.lerp, P = QN.P, eo = QN.eo;
  var T = QN.T, G = QN.G, popT = QN.popT, popG = QN.popG, tag = QN.tag;
  function popF(t, a, cx, cy, inner, d, rot, fine) { var f = 1 - P(t, fine, 0.3); if (f <= 0) return ""; return '<g opacity="' + f + '">' + popG(t, a, cx, cy, inner, d, rot) + "</g>"; }

  QN.periodo = function (t) {
    if (t >= A.y1924 - 0.3 && t < A.nel25 - 0.2) return { testo: "1924", colore: C.qd };
    if (t >= A.nel25 - 0.2 && t < A.dett) return { testo: "1925", colore: C.qd };
    if (t >= A.dett && t < A.fino) return { testo: "1953", colore: C.qd };
    if (t >= A.y1976 - 0.3 && t < A.viadotto - 0.5) return { testo: "1976", colore: C.qd };
    return { testo: "OGGI", colore: C.tree2 };
  };

  var SKY = "#D6E6EE", MURO = "#E9D9BE", MURO2 = "#D9C4A2", SUOLO = "#CFC6B4", TERRA = "#B98A5E", LEGNO2 = "#8A5A3B";
  var CAMPO1 = "#C9D7A4", CAMPO2 = "#E3D3A0", CAMPO3 = "#B9CC8C", ASFALTO = "#7E7A86", CARTA = "#F4ECDA";
  var ROSA = "#D94F64", GLICINE = "#9B7BC4", MIRTO = "#3E6B33", CASTAGNA = "#8A5A3B";

  function targa(text, size, sub) {
    var w = text.length * size * 0.6 + 90, hh = size * (sub ? 2.5 : 1.9);
    var o = '<rect x="' + -w / 2 + '" y="' + -hh / 2 + '" width="' + w + '" height="' + hh + '" rx="6" fill="#F2EEE4" stroke="' + C.ink + '" stroke-width="5"/>' +
      '<rect x="' + (-w / 2 + 12) + '" y="' + (-hh / 2 + 12) + '" width="' + (w - 24) + '" height="' + (hh - 24) + '" fill="none" stroke="#BDB29A" stroke-width="3"/>';
    o += T(0, sub ? -size * 0.05 : size * 0.36, text, { f: "Ser", size: size, anchor: "middle", fill: "#3A3340", ls: 2 });
    if (sub) o += T(0, size * 0.85, sub, { f: "Ser", size: size * 0.55, anchor: "middle", fill: "#6B6372", ls: 3 });
    return o;
  }
  function cartello(text, size) {
    var w = text.length * size * 0.66 + 70, hh = size * 1.8;
    return '<rect x="' + -w / 2 + '" y="' + -hh / 2 + '" width="' + w + '" height="' + hh + '" rx="12" fill="#1F7A4A" stroke="' + C.ink + '" stroke-width="5"/>' +
      '<rect x="' + (-w / 2 + 8) + '" y="' + (-hh / 2 + 8) + '" width="' + (w - 16) + '" height="' + (hh - 16) + '" rx="8" fill="none" stroke="#FBF7EE" stroke-width="3"/>' +
      T(0, size * 0.36, text, { f: "Int", weight: 800, size: size, anchor: "middle", fill: "#FBF7EE", ls: 1 });
  }
  // piante: castagno, rosa, glicine, mirto (k = 0→1 crescita)
  function castagno(x, y, s, k) {
    if (k <= 0) return "";
    var o = '<g transform="translate(' + x + ',' + y + ') scale(' + s * QN.bk(k) + ')" opacity="' + clamp(k * 3) + '">';
    o += '<rect x="-10" y="-120" width="20" height="120" fill="' + LEGNO2 + '" stroke="' + C.ink + '" stroke-width="3"/>' + QN.albero(0, -150, 72, 1);
    for (var i = 0; i < 4; i++) o += '<circle cx="' + (-36 + i * 24) + '" cy="' + (-150 + (i % 2) * 26 - 10) + '" r="8" fill="' + CASTAGNA + '" stroke="' + C.ink + '" stroke-width="2"/>';
    return o + '</g>';
  }
  function rosa(x, y, s, k) {
    if (k <= 0) return "";
    var o = '<g transform="translate(' + x + ',' + y + ') scale(' + s * QN.bk(k) + ')" opacity="' + clamp(k * 3) + '">';
    o += '<path d="M 0 0 Q -6 -50 0 -100" fill="none" stroke="' + MIRTO + '" stroke-width="6"/><path d="M -2 -50 Q -30 -60 -34 -40 Q -12 -36 -2 -50 Z" fill="' + C.tree + '" stroke="' + C.ink + '" stroke-width="2"/>';
    for (var p = 0; p < 5; p++) { var a = p * 1.2566; o += '<circle cx="' + 16 * Math.cos(a) + '" cy="' + (-110 + 16 * Math.sin(a)) + '" r="16" fill="' + ROSA + '" stroke="' + C.ink + '" stroke-width="3"/>'; }
    return o + '<circle cx="0" cy="-110" r="11" fill="#B23A50" stroke="' + C.ink + '" stroke-width="3"/></g>';
  }
  function glicine(x, y, s, k) {
    if (k <= 0) return "";
    var o = '<g transform="translate(' + x + ',' + y + ') scale(' + s * QN.bk(k) + ')" opacity="' + clamp(k * 3) + '">';
    o += '<path d="M -70 -150 Q 0 -175 70 -150" fill="none" stroke="' + LEGNO2 + '" stroke-width="8"/>';
    for (var g = 0; g < 4; g++) {
      var gx = -54 + g * 36;
      for (var b = 0; b < 5; b++) o += '<circle cx="' + (gx + (b % 2) * 6 - 3) + '" cy="' + (-145 + b * 16) + '" r="' + (11 - b * 1.4) + '" fill="' + GLICINE + '" stroke="' + C.ink + '" stroke-width="2"/>';
    }
    o += '<rect x="-6" y="-150" width="12" height="150" fill="' + LEGNO2 + '" stroke="' + C.ink + '" stroke-width="3"/>';
    return o + '</g>';
  }
  function mirto(x, y, s, k) {
    if (k <= 0) return "";
    var o = '<g transform="translate(' + x + ',' + y + ') scale(' + s * QN.bk(k) + ')" opacity="' + clamp(k * 3) + '">';
    o += '<ellipse cx="0" cy="-50" rx="70" ry="52" fill="' + MIRTO + '" stroke="' + C.ink + '" stroke-width="4"/>';
    for (var f = 0; f < 7; f++) o += '<circle cx="' + (-48 + f * 16) + '" cy="' + (-70 + (f % 3) * 18) + '" r="6" fill="' + (f % 2 ? "#FBF7EE" : "#2C2440") + '"/>';
    return o + '</g>';
  }
  function giardino(t, k0, s, y) {
    // le quattro piante in fila
    return castagno(150, y, s, k0[0]) + rosa(380, y, s * 1.2, k0[1]) + glicine(610, y, s, k0[2]) + mirto(840, y, s, k0[3]);
  }
  function botanico(x, y, s, col, lente) {
    var o = '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')">';
    o += '<path d="M -50 0 L -50 -80 Q -50 -116 0 -116 Q 50 -116 50 -80 L 50 0 Z" fill="' + col + '" stroke="' + C.ink + '" stroke-width="4"/>';
    o += '<circle cx="0" cy="-148" r="32" fill="#E8C3A0" stroke="' + C.ink + '" stroke-width="4"/>';
    o += '<path d="M -26 -132 Q 0 -96 26 -132 Q 14 -118 0 -118 Q -14 -118 -26 -132 Z" fill="#6B6372" stroke="' + C.ink + '" stroke-width="2"/>';
    o += '<circle cx="-11" cy="-152" r="8" fill="none" stroke="' + C.ink + '" stroke-width="3"/><circle cx="11" cy="-152" r="8" fill="none" stroke="' + C.ink + '" stroke-width="3"/>';
    if (lente) o += '<circle cx="64" cy="-70" r="20" fill="#DCEBF2" stroke="' + C.ink + '" stroke-width="4"/><line x1="50" y1="-56" x2="36" y2="-36" stroke="' + C.ink + '" stroke-width="7"/>';
    else o += '<path d="M 50 -60 Q 70 -100 60 -120" fill="none" stroke="' + MIRTO + '" stroke-width="4"/><ellipse cx="66" cy="-104" rx="12" ry="6" fill="' + C.tree + '" stroke="' + C.ink + '" stroke-width="2"/>';
    return o + '</g>';
  }

  // ---------- 1 · GANCIO ----------
  QN.scene.gancio = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + SKY + '"/><rect y="800" width="' + CW + '" height="100" fill="' + TERRA + '"/>';
    o += giardino(t, [1, 1, 1, 1], 1.35, 810);
    var l1 = popT(t, -1, 0.35), l2 = popT(t, A.strade - 0.3, 0.35), l3 = popT(t, A.fiori1 - 0.4, 0.4);
    var th = lerp(lerp(118, 200, eo(P(t, A.strade - 0.35, 0.3))), 300, eo(P(t, A.fiori1 - 0.45, 0.3)));
    o += '<g transform="translate(40,70) rotate(-2)">' +
      '<rect width="900" height="' + th + '" rx="26" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5" opacity="' + l1.o + '"/>' +
      G(T(36, 88, "PERCHÉ A CENTOCELLE", { size: 62 }), "", l1.o) +
      G(T(36, 172, "LE STRADE HANNO I NOMI", { size: 62 }), "", l2.o) +
      G(T(36, 268, 'di fiori e alberi<tspan fill="' + C.acc + '">?</tspan>', { f: "Ser", size: 64, fill: C.q }), "", l3.o) + "</g>";
    return o;
  };

  // ---------- 2 · LUOGO: le targhe ----------
  QN.scene.luogo = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + MURO + '"/>';
    for (var r = 0; r < 9; r++) o += '<line x1="0" y1="' + (60 + r * 50) + '" x2="' + CW + '" y2="' + (60 + r * 50) + '" stroke="' + MURO2 + '" stroke-width="3"/>';
    o += '<rect y="560" width="' + CW + '" height="340" fill="' + SKY + '" opacity="0"/>';
    o += '<rect y="800" width="' + CW + '" height="100" fill="' + TERRA + '"/>';
    o += giardino(t, [P(t, A.castani - 0.3, 0.5), P(t, A.rose - 0.3, 0.5), P(t, A.glicini - 0.3, 0.5), P(t, A.mirti - 0.3, 0.5)], 1.35, 810);
    // una targa alla volta, che cambia nome
    var nomi = [["VIA DEI CASTANI", A.castani], ["VIA DELLE ROSE", A.rose], ["VIA DEI GLICINI", A.glicini], ["PIAZZA DEI MIRTI", A.mirti]];
    var fine = A.giardino - 0.5;
    for (var i = 0; i < 4; i++) {
      var t0 = nomi[i][1] - 0.35, t1 = i < 3 ? nomi[i + 1][1] - 0.35 : fine;
      if (t < t0 - 0.05 || t > t1 + 0.3) continue;
      var a = popT(t, t0, 0.3), via = P(t, t1, 0.25);
      o += '<g opacity="' + a.o * (1 - via) + '" transform="translate(490,' + (300 - via * 30) + ') scale(' + (0.85 + 0.15 * a.s) + ') rotate(' + (i % 2 ? 1.5 : -1.5) + ')">' + targa(nomi[i][0], 54) + '</g>';
    }
    o += popF(t, A.siamo - 0.05, 490, 150, tag("CENTOCELLE", C.card, C.q, 56, 34, -3), 0.35, 0, A.giardino - 0.6);
    o += popG(t, A.giardino - 0.3, 490, 300, T(0, 0, "sembra un giardino", { f: "Ser", size: 64, anchor: "middle", fill: C.qd }), 0.35);
    return o;
  };

  // ---------- 3 · 1924-1925: le prime strade e la delibera ----------
  QN.scene.storia = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.past + '"/>';
    var pa = eo(P(t, A.nel25 - 0.5, 0.5));
    if (pa < 1) {
      var g = '';
      // campi
      var cols = [CAMPO1, CAMPO2, CAMPO3, CAMPO2, CAMPO1, CAMPO3];
      for (var i = 0; i < 12; i++) {
        var cx = (i % 4) * 245, cy = 260 + Math.floor(i / 4) * 215;
        g += '<rect x="' + (cx + 6) + '" y="' + (cy + 6) + '" width="233" height="203" fill="' + cols[i % 6] + '"/>';
        for (var l = 0; l < 5; l++) g += '<line x1="' + (cx + 20) + '" y1="' + (cy + 30 + l * 36) + '" x2="' + (cx + 220) + '" y2="' + (cy + 24 + l * 36) + '" stroke="#A9B97E" stroke-width="3" opacity=".6"/>';
      }
      // via Tor de' Schiavi esistente
      var ts = eo(P(t, A.intorno - 0.3, 0.6));
      if (ts > 0) g += '<path d="M -20 ' + 840 + ' L ' + lerp(-20, 1000, ts) + ' ' + lerp(840, 330, ts) + '" stroke="' + ASFALTO + '" stroke-width="26" stroke-linecap="round"/>';
      // le strade nuove
      var nu = P(t, A.tracciano - 0.2, 1.4);
      for (var s = 0; s < 6; s++) {
        var k = eo(clamp(nu * 6 - s));
        if (k <= 0) continue;
        if (s < 3) { var y0 = 380 + s * 150; g += '<line x1="80" y1="' + y0 + '" x2="' + lerp(80, 900, k) + '" y2="' + y0 + '" stroke="#FBF7EE" stroke-width="14" stroke-dasharray="26 10"/>'; }
        else { var x0 = 200 + (s - 3) * 260; g += '<line x1="' + x0 + '" y1="290" x2="' + x0 + '" y2="' + lerp(290, 860, k) + '" stroke="#FBF7EE" stroke-width="14" stroke-dasharray="26 10"/>'; }
      }
      // cascina in campagna
      var ca = popT(t, A.campagna - 0.3, 0.4);
      if (ca.o > 0) g += '<g opacity="' + ca.o + '" transform="translate(130,330) scale(' + ca.s + ')"><rect x="-40" y="-40" width="80" height="50" fill="#E2C9A0" stroke="' + C.ink + '" stroke-width="3"/><path d="M -48 -40 L 0 -72 L 48 -40 Z" fill="#B5543C" stroke="' + C.ink + '" stroke-width="3"/></g>';
      g += popG(t, A.intorno - 0.2, 430, 200, tag("VIA TOR DE' SCHIAVI", C.card, C.ink, 46, 26, -2), 0.35);
      o += '<g opacity="' + (1 - pa) + '">' + g + '</g>';
    }
    if (pa > 0) {
      var d = '<g opacity="' + pa + '">';
      d += popG(t, A.nel25 - 0.2, 430, 210, tag("LUGLIO 1925", C.card, C.acc, 56, 30, -3), 0.35);
      var fo = popT(t, A.delibera - 0.4, 0.45);
      if (fo.o > 0) {
        d += '<g opacity="' + fo.o + '" transform="translate(490,' + lerp(700, 580, fo.s) + ') rotate(-2)">';
        d += '<rect x="-330" y="-230" width="660" height="470" fill="#6B5B4B" opacity=".35" transform="translate(10,12)"/>';
        d += '<rect x="-330" y="-230" width="660" height="470" fill="' + CARTA + '" stroke="' + C.ink + '" stroke-width="5"/>';
        d += T(0, -160, "DELIBERAZIONE", { f: "Ser", size: 50, anchor: "middle", fill: "#3A3340", ls: 4 });
        for (var r = 0; r < 4; r++) d += '<line x1="-260" y1="' + (-100 + r * 34) + '" x2="' + (r === 3 ? 120 : 260) + '" y2="' + (-100 + r * 34) + '" stroke="#C9BBA0" stroke-width="7" stroke-linecap="round"/>';
        var hl = P(t, A.nomi3 - 0.3, 0.5);
        if (hl > 0) d += '<rect x="-290" y="' + 66 + '" width="' + 580 * eo(hl) + '" height="66" fill="#F7D774" opacity=".7"/>';
        d += G(T(0, 116, "nomi di fiori e di alberi", { f: "Ser", size: 50, anchor: "middle", fill: C.qd }), "", popT(t, A.nomi3 - 0.3, 0.35).o);
        var sg = popT(t, A.regola - 0.2, 0.35);
        if (sg.o > 0) d += '<g opacity="' + sg.o + '" transform="translate(230,190) rotate(-12) scale(' + sg.s + ')"><circle r="34" fill="none" stroke="' + C.acc + '" stroke-width="5"/><circle r="24" fill="none" stroke="' + C.acc + '" stroke-width="3"/></g>';
        d += '</g>';
      }
      o += d + '</g>';
    }
    o += QN.timbroSbatte(t, A.y1924 - 0.1, "", "", "1924", C.qd);
    return o;
  };

  // ---------- 4 · IL DETTAGLIO: arrivano i botanici ----------
  QN.scene.dettaglio = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.past + '"/>' + QN.retino(CW, CH, 0.06);
    o += popF(t, A.dett + 0.05, 490, 450, tag("IL DETTAGLIO", C.card, C.acc, 64, 28, -4), 0.35, 0, A.y1953 - 0.3);
    var b1 = popT(t, A.botanici - 0.3, 0.4), b2 = popT(t, A.botanici, 0.4);
    var vf = 1 - P(t, A.viale1 - 0.5, 0.3);
    if (b1.o > 0) o += '<g opacity="' + b1.o + '">' + botanico(290, 880, 1.25 * (0.8 + 0.2 * b1.s), C.q, true) + '</g>';
    if (b2.o > 0) o += '<g opacity="' + b2.o + '">' + botanico(690, 880, 1.25 * (0.8 + 0.2 * b2.s), "#4F6D8F", false) + '</g>';
    if (vf > 0) o += '<g opacity="' + vf + '">' + popG(t, A.pirotta - 0.4, 300, 330, targa("VIA P. R. PIROTTA", 36), 0.35, -2) +
      popG(t, A.chiovenda - 0.4, 680, 450, targa("VIA E. CHIOVENDA", 36), 0.35, 2) + '</g>';
    // l'erbario: una pianta pressata
    var fl = popT(t, A.flora - 0.3, 0.4);
    if (fl.o > 0 && vf > 0) o += '<g opacity="' + fl.o * vf + '" transform="translate(490,620) rotate(3) scale(' + fl.s + ')"><rect x="-70" y="-90" width="140" height="180" fill="' + CARTA + '" stroke="' + C.ink + '" stroke-width="4"/><path d="M 0 70 Q -6 0 4 -60" fill="none" stroke="' + MIRTO + '" stroke-width="4"/><ellipse cx="-22" cy="20" rx="20" ry="9" fill="' + C.tree + '" stroke="' + C.ink + '" stroke-width="2" transform="rotate(-30,-22,20)"/><ellipse cx="22" cy="-10" rx="20" ry="9" fill="' + C.tree + '" stroke="' + C.ink + '" stroke-width="2" transform="rotate(30,22,-10)"/><circle cx="4" cy="-62" r="10" fill="' + GLICINE + '" stroke="' + C.ink + '" stroke-width="2"/></g>';
    o += popG(t, A.viale1 - 0.3, 490, 330, targa("VIALE DELLA BOTANICA", 48), 0.4, -1);
    o += QN.timbroSbatte(t, A.y1953 - 0.1, "", "", "1953", C.qd);
    return o;
  };

  // ---------- 5 · OGGI: il viale sparisce, il viadotto resta ----------
  QN.scene.oggi = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + SKY + '"/>';
    var vd = eo(P(t, A.viadotto - 0.5, 0.6));
    var a = 1 - vd;
    if (a > 0) {
      var g = '<rect y="640" width="' + CW + '" height="260" fill="' + SUOLO + '"/><rect y="720" width="' + CW + '" height="110" fill="' + ASFALTO + '"/>';
      for (var d = 0; d < 9; d++) g += '<rect x="' + (d * 120 + 20) + '" y="770" width="60" height="10" fill="#FBF7EE"/>';
      // la targa vecchia, poi cancellata
      var tv = popT(t, A.fino - 0.1, 0.35), x = P(t, A.cancellato - 0.1, 0.4);
      var giu = eo(P(t, A.palmiro - 0.6, 0.5));
      g += '<g opacity="' + tv.o + '" transform="translate(440,' + lerp(300, 280, giu) + ') scale(' + lerp(0.85 + 0.15 * tv.s, 0.75, giu) + ')">' + targa("VIALE DELLA BOTANICA", 48);
      if (x > 0) g += '<line x1="-370" y1="-40" x2="' + lerp(-370, 370, eo(x)) + '" y2="' + lerp(-40, 40, eo(x)) + '" stroke="' + C.acc + '" stroke-width="14" stroke-linecap="round"/>';
      g += '</g>';
      g += popG(t, A.palmiro - 0.3, 470, 450, targa("VIALE PALMIRO TOGLIATTI", 44), 0.4, 1);
      o += '<g opacity="' + a + '">' + g + '</g>';
    }
    if (vd > 0) {
      var v = '<rect y="660" width="' + CW + '" height="240" fill="' + SUOLO + '"/><rect y="760" width="' + CW + '" height="90" fill="' + ASFALTO + '"/>';
      // il viadotto dell'autostrada
      for (var p = 0; p < 4; p++) v += '<rect x="' + (110 + p * 250) + '" y="520" width="44" height="' + 240 + '" fill="#B8B2A8" stroke="' + C.ink + '" stroke-width="4"/>';
      v += '<rect x="-20" y="470" width="1020" height="56" fill="#C9C3B8" stroke="' + C.ink + '" stroke-width="5"/><rect x="-20" y="456" width="1020" height="16" fill="#9C978E" stroke="' + C.ink + '" stroke-width="3"/>';
      var cx = lerp(-200, 1100, clamp((t - A.viadotto) / 4));
      v += '<g transform="translate(' + cx + ',430)"><rect x="-60" y="-30" width="120" height="40" rx="10" fill="' + C.q + '" stroke="' + C.ink + '" stroke-width="4"/><circle cx="-34" cy="12" r="11" fill="' + C.ink + '"/><circle cx="34" cy="12" r="11" fill="' + C.ink + '"/></g>';
      v += popG(t, A.viadotto - 0.3, 490, 300, cartello("VIADOTTO DELLA BOTANICA", 44), 0.4);
      o += '<g opacity="' + vd + '">' + v + '</g>';
    }
    o += QN.timbroSbatte(t, A.y1976 - 0.1, "", "", "1976", C.qd);
    return o;
  };

  // ---------- 6 · RISPOSTA ----------
  QN.scene.risposta = function (t) {
    var o = '<rect width="' + CW + '" height="430" fill="' + SKY + '"/><rect y="370" width="' + CW + '" height="60" fill="' + TERRA + '"/>';
    o += giardino(t, [1, 1, 1, 1], 0.72, 390);
    o += '<rect y="430" width="' + CW + '" height="470" fill="' + C.card + '" opacity=".97"/><line x1="0" y1="430" x2="' + CW + '" y2="430" stroke="' + C.ink + '" stroke-width="5"/>';
    o += popG(t, A.risp - 0.05, 490, 545, QN.marchio(0, 0, 100, { anchor: "middle", maxW: 880 }), 0.35);
    o += popF(t, A.semplice - 0.2, 490, 700, tag("L'HA DECISO IL COMUNE NEL 1925", C.card, C.q, 46, 30, -2), 0.35, 0, A.giardino2 - 0.6);
    o += popG(t, A.giardino2 - 0.3, 490, 710, T(0, 0, "un giardino sulle targhe", { f: "Ser", size: 60, anchor: "middle", fill: C.qd }), 0.35);
    return o;
  };
})();
