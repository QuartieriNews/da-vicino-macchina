/* ==========================================================================
   "Perché un architetto?" n.5 · GARBATELLA — le case modello del lotto 24
   Cartolina 980 × 900 px, t = secondi del video.
   ========================================================================== */
(function () {
  "use strict";
  var C = QN.C, A = QN.A, CW = QN.CW, CH = QN.CH;
  var clamp = QN.clamp, lerp = QN.lerp, P = QN.P, eo = QN.eo;
  var T = QN.T, G = QN.G, popT = QN.popT, popG = QN.popG, tag = QN.tag;

  QN.periodo = function (t) {
    if (t >= A.torniamo && t < A.risp) return { testo: "1929", colore: C.qd };
    return { testo: "OGGI", colore: C.tree2 };
  };

  var CIELO = "#DCE8EE", COLORI = ["#E8B27A", "#E7A08E", "#EBCB8B", "#D98C6A", "#F0C9A0", "#CFA07A", "#E9B9A0"];
  var TARGA = "#F6F1E6", ROSSO = C.acc, OCRA = "#B8772F";

  // palazzina in barocchetto: k cambia il tetto
  function casa(x, y, w, h, col, k, targa) {
    var o = '<rect x="' + x + '" y="' + (y - h) + '" width="' + w + '" height="' + h + '" fill="' + col + '" stroke="' + C.ink + '" stroke-width="4"/>';
    var cx = x + w / 2, top = y - h;
    if (k % 3 === 0) o += '<path d="M ' + (cx - w * 0.3) + ' ' + top + ' Q ' + (cx - w * 0.28) + ' ' + (top - w * 0.12) + ' ' + (cx - w * 0.12) + ' ' + (top - w * 0.14) + ' Q ' + cx + ' ' + (top - w * 0.3) + ' ' + (cx + w * 0.12) + ' ' + (top - w * 0.14) + ' Q ' + (cx + w * 0.28) + ' ' + (top - w * 0.12) + ' ' + (cx + w * 0.3) + ' ' + top + ' Z" fill="' + col + '" stroke="' + C.ink + '" stroke-width="4"/><circle cx="' + cx + '" cy="' + (top - w * 0.13) + '" r="' + (w * 0.05) + '" fill="' + TARGA + '" stroke="' + C.ink + '" stroke-width="2"/>';
    else if (k % 3 === 1) o += '<path d="M ' + (x - 8) + ' ' + top + ' L ' + cx + ' ' + (top - w * 0.28) + ' L ' + (x + w + 8) + ' ' + top + ' Z" fill="#B5583E" stroke="' + C.ink + '" stroke-width="4"/>';
    else { o += '<rect x="' + (x - 6) + '" y="' + (top - 16) + '" width="' + (w + 12) + '" height="16" fill="' + col + '" stroke="' + C.ink + '" stroke-width="3"/>'; for (var b = x + 10; b < x + w - 6; b += 20) o += '<rect x="' + b + '" y="' + (top - 34) + '" width="8" height="18" fill="' + col + '" stroke="' + C.ink + '" stroke-width="2"/>'; o += '<rect x="' + (x - 6) + '" y="' + (top - 40) + '" width="' + (w + 12) + '" height="8" fill="' + col + '" stroke="' + C.ink + '" stroke-width="3"/>'; }
    var fl = Math.max(1, Math.floor((h - 70) / 56));
    for (var r = 0; r < fl; r++) for (var c = 0; c < 2; c++) {
      var fx = x + w * (c ? 0.68 : 0.18), fy = top + 18 + r * 56;
      o += '<path d="M ' + fx + ' ' + (fy + 36) + ' L ' + fx + ' ' + (fy + 10) + ' Q ' + (fx + w * 0.07) + ' ' + fy + ' ' + (fx + w * 0.14) + ' ' + (fy + 10) + ' L ' + (fx + w * 0.14) + ' ' + (fy + 36) + ' Z" fill="#7FA3B6" stroke="' + C.ink + '" stroke-width="2"/>';
    }
    o += '<path d="M ' + (cx - w * 0.12) + ' ' + y + ' L ' + (cx - w * 0.12) + ' ' + (y - 44) + ' Q ' + cx + ' ' + (y - 66) + ' ' + (cx + w * 0.12) + ' ' + (y - 44) + ' L ' + (cx + w * 0.12) + ' ' + y + ' Z" fill="#6B4A32" stroke="' + C.ink + '" stroke-width="3"/>';
    if (targa) o += '<rect x="' + (cx + w * 0.16) + '" y="' + (y - 50) + '" width="' + (w * 0.2) + '" height="' + (w * 0.12) + '" fill="' + TARGA + '" stroke="' + C.ink + '" stroke-width="2"/>';
    return o;
  }
  function persona(x, y, s, col, valigia) {
    var o = '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')"><circle cx="0" cy="-70" r="14" fill="#F2D6B3" stroke="' + C.ink + '" stroke-width="3"/><rect x="-14" y="-90" width="28" height="8" fill="' + C.ink + '"/><rect x="-18" y="-56" width="36" height="50" rx="8" fill="' + col + '" stroke="' + C.ink + '" stroke-width="3"/><line x1="-8" y1="-6" x2="-10" y2="20" stroke="' + C.ink + '" stroke-width="6"/><line x1="8" y1="-6" x2="10" y2="20" stroke="' + C.ink + '" stroke-width="6"/>';
    if (valigia) o += '<rect x="20" y="-24" width="26" height="20" rx="3" fill="#8A5A3B" stroke="' + C.ink + '" stroke-width="2"/>';
    return o + '</g>';
  }

  // ---------- 1 · GANCIO ----------
  QN.scene.gancio = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + CIELO + '"/><rect y="800" width="' + CW + '" height="100" fill="#CFC6B2"/>';
    for (var i = 0; i < 4; i++) o += casa(30 + i * 240, 800, 200, 280 + (i % 2) * 40, COLORI[i], i, true);
    var hl = popT(t, A.nome1 - 0.2, 0.4);
    if (hl.o > 0) for (var k = 0; k < 4; k++) { var cx = 30 + k * 240 + 100 + 200 * 0.26; o += '<circle cx="' + cx + '" cy="' + (800 - 38) + '" r="' + (34 * hl.s) + '" fill="none" stroke="' + ROSSO + '" stroke-width="6" opacity="' + hl.o + '"/>'; }
    var q = popT(t, A.architetto1 - 0.2, 0.4);
    if (q.o > 0) o += '<g opacity="' + q.o + '" transform="translate(860,450) scale(' + q.s + ')"><circle r="56" fill="' + ROSSO + '" stroke="' + C.ink + '" stroke-width="5"/>' + T(0, 28, "?", { size: 80, anchor: "middle", fill: "#fff", weight: 700 }) + '</g>';
    var l1 = popT(t, -1, 0.35), l2 = popT(t, A.casa1 - 0.5, 0.35), l3 = popT(t, A.architetto1 - 0.6, 0.35);
    var th = lerp(lerp(118, 200, eo(P(t, A.casa1 - 0.55, 0.3))), 300, eo(P(t, A.architetto1 - 0.65, 0.3)));
    o += '<g transform="translate(40,40) rotate(-2)">' +
      '<rect width="900" height="' + th + '" rx="26" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5" opacity="' + l1.o + '"/>' +
      G(T(36, 88, "PERCHÉ ALLA GARBATELLA", { size: 60 }), "", l1.o) +
      G(T(36, 172, "OGNI CASA PORTA IL NOME", { size: 60, fill: OCRA }), "", l2.o) +
      G(T(36, 268, 'del suo architetto<tspan fill="' + C.acc + '">?</tspan>', { f: "Ser", size: 64, fill: C.ink }), "", l3.o) + "</g>";
    return o;
  };

  // ---------- 2 · LUOGO: tredici palazzine, tutte diverse ----------
  QN.scene.luogo = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + CIELO + '"/>';
    var zm = eo(P(t, A.ingresso - 0.4, 0.6));
    if (zm < 1) {
      var g = '<g opacity="' + (1 - zm) + '">';
      g += '<rect y="520" width="' + CW + '" height="12" fill="#CFC6B2"/><rect y="800" width="' + CW + '" height="12" fill="#CFC6B2"/>';
      for (var i = 0; i < 13; i++) {
        var s = popT(t, A.tredici - 0.3 + i * 0.12, 0.3);
        if (s.o <= 0) continue;
        var row = i < 7 ? 0 : 1, col = row ? i - 7 : i, w = 112, x = (row ? 90 : 30) + col * 136, y = row ? 800 : 520;
        g += '<g opacity="' + s.o + '">' + casa(x, y, w, 150 + ((i * 37) % 3) * 22, COLORI[i % 7], i, false) + '</g>';
      }
      g += '</g>';
      o += g;
      var a1 = 1 - P(t, A.tredici - 0.5, 0.3);
      if (a1 > 0) o += '<g opacity="' + a1 + '">' + popG(t, A.siamo, 490, 170, tag("LOTTO 24", C.card, C.ink, 64, 26, -3), 0.35) + '</g>';
      var a2 = 1 - zm;
      if (a2 > 0) o += '<g opacity="' + a2 + '">' + popG(t, A.tredici - 0.2, 300, 140, tag("13 PALAZZINE", C.card, OCRA, 52, 22, -3), 0.35) + popG(t, A.barocchetto - 0.4, 700, 150, tag("BAROCCHETTO", C.card, C.ink, 46, 20, 3), 0.35) + '</g>';
    }
    if (zm > 0) {
      o += '<g opacity="' + zm + '">' + '<rect x="0" y="0" width="' + CW + '" height="' + CH + '" fill="' + COLORI[2] + '"/>' +
        '<path d="M 330 900 L 330 420 Q 490 260 650 420 L 650 900 Z" fill="#6B4A32" stroke="' + C.ink + '" stroke-width="6"/>' +
        '<rect x="700" y="420" width="240" height="150" fill="' + TARGA + '" stroke="' + C.ink + '" stroke-width="5"/>' +
        T(820, 480, "ARCH.", { f: "Ser", size: 40, anchor: "middle", fill: C.ink }) + '<line x1="730" y1="530" x2="910" y2="530" stroke="' + C.ink + '" stroke-width="4" stroke-dasharray="10 8"/></g>';
      var rc = eo(P(t, A.ingresso + 0.3, 0.5));
      if (rc > 0) o += '<circle cx="820" cy="495" r="' + (110 + 10 * Math.sin(t * 5)) + '" fill="none" stroke="' + ROSSO + '" stroke-width="8" opacity="' + rc + '"/>';
      o += popG(t, A.disegnata - 0.6, 490, 160, T(0, 0, "il nome di chi l'ha disegnata", { f: "Ser", size: 50, anchor: "middle", fill: C.ink }), 0.35);
    }
    return o;
  };

  // ---------- 3 · SETTEMBRE 1929: il congresso, arrivano da tutto il mondo ----------
  QN.scene.storia = function (t) {
    var o = QN.sfondoEpoca(t, false);
    var gl = popT(t, A.arrivano - 0.6, 0.5);
    if (gl.o > 0) {
      o += '<g opacity="' + gl.o + '" transform="translate(490,500) scale(' + gl.s + ')"><circle r="170" fill="#A9C7D6" stroke="' + C.ink + '" stroke-width="5"/>' +
        '<ellipse rx="70" ry="170" fill="none" stroke="' + C.ink + '" stroke-width="3" opacity=".5"/><ellipse rx="140" ry="170" fill="none" stroke="' + C.ink + '" stroke-width="3" opacity=".5"/>' +
        '<line x1="-170" y1="0" x2="170" y2="0" stroke="' + C.ink + '" stroke-width="3" opacity=".5"/><line x1="-150" y1="-80" x2="150" y2="-80" stroke="' + C.ink + '" stroke-width="3" opacity=".5"/><line x1="-150" y1="80" x2="150" y2="80" stroke="' + C.ink + '" stroke-width="3" opacity=".5"/>' +
        '<circle cx="20" cy="-40" r="16" fill="' + ROSSO + '" stroke="' + C.ink + '" stroke-width="3"/></g>';
      var ar = eo(P(t, A.arrivano, 1.4));
      var src = [[-360, -170], [380, -20], [-350, 220], [350, 230]];
      for (var k = 0; k < 4; k++) { var sx = 490 + src[k][0], sy = 500 + src[k][1], tx = lerp(sx, 510, ar * 0.8), ty = lerp(sy, 460, ar * 0.8); o += '<path d="M ' + sx + ' ' + sy + ' L ' + tx + ' ' + ty + '" stroke="' + C.qd + '" stroke-width="7" stroke-linecap="round" opacity="' + gl.o + '"/>'; }
    }
    for (var i = 0; i < 6; i++) {
      var pp = P(t, A.arrivano + 0.2 + i * 0.25, 2.4);
      if (pp <= 0) continue;
      var left = i % 2 === 0, x = left ? lerp(-60, 220 + i * 18, eo(pp)) : lerp(1040, 760 - i * 18, eo(pp));
      o += persona(x, 860, 1.0, ["#4A5A7A", "#6B5A48", "#3F5A3A"][i % 3], true);
    }
    o += popG(t, A.congresso - 0.3, 490, 150, tag("CONGRESSO INTERNAZIONALE", C.card, C.ink, 46, 30, -2), 0.35);
    o += popG(t, A.congresso + 0.6, 490, 235, T(0, 0, "dell'abitazione e dei piani regolatori", { f: "Ser", size: 40, anchor: "middle", fill: C.qd }), 0.35);
    o += QN.timbroSbatte(t, A.settembre - 0.1, "SET", "", "1929", C.qd, 840, 340);
    return o;
  };

  // ---------- 4 · LA VETRINA dell'Istituto Case Popolari ----------
  QN.scene.vetrina = function (t) {
    var o = QN.sfondoEpoca(t, false);
    o += '<rect x="140" y="260" width="700" height="500" fill="#F4EFE3" stroke="' + C.ink + '" stroke-width="8"/>';
    o += '<rect x="170" y="290" width="640" height="440" fill="#E7EEF2" stroke="' + C.ink + '" stroke-width="4"/>';
    var md = popT(t, A.mostrare1 - 0.2, 0.45);
    if (md.o > 0) o += '<g opacity="' + md.o + '" transform="translate(490,640) scale(' + md.s + ')"><rect x="-150" y="0" width="300" height="60" fill="#B9A27A" stroke="' + C.ink + '" stroke-width="4"/>' + casa(-90, 0, 180, 230, COLORI[0], 0, true) + '</g>';
    var cu = eo(P(t, A.vetrina1 - 0.5, 0.9));
    var cw = lerp(320, 30, cu);
    o += '<rect x="170" y="290" width="' + cw + '" height="440" fill="#9C3D3D" stroke="' + C.ink + '" stroke-width="3"/><rect x="' + (810 - cw) + '" y="290" width="' + cw + '" height="440" fill="#9C3D3D" stroke="' + C.ink + '" stroke-width="3"/>';
    for (var k = 1; k < 5; k++) { o += '<line x1="' + (170 + cw * k / 5) + '" y1="290" x2="' + (170 + cw * k / 5) + '" y2="730" stroke="#6E2828" stroke-width="3"/><line x1="' + (810 - cw * k / 5) + '" y1="290" x2="' + (810 - cw * k / 5) + '" y2="730" stroke="#6E2828" stroke-width="3"/>'; }
    o += popG(t, A.istituto - 0.2, 490, 140, tag("ISTITUTO CASE POPOLARI", C.card, C.ink, 46, 30, -2), 0.35);
    o += popG(t, A.mostrare1 - 0.1, 490, 830, T(0, 0, "come si costruisce una casa popolare", { f: "Ser", size: 44, anchor: "middle", fill: C.ink }), 0.35);
    o += popG(t, A.vetrina1 - 0.3, 490, 240, tag("LA VETRINA", ROSSO, C.card, 46, 20, 2), 0.35);
    return o;
  };

  // ---------- 5 · IL DETTAGLIO: 13 case, 4 mesi, 6 architetti ----------
  function targaNome(x, y, nome) {
    return '<g transform="translate(' + x + ',' + y + ')"><rect x="-200" y="-50" width="400" height="100" rx="8" fill="' + TARGA + '" stroke="' + C.ink + '" stroke-width="5"/><rect x="-188" y="-38" width="376" height="76" rx="4" fill="none" stroke="#C9BFA9" stroke-width="3"/>' +
      T(0, -10, "ARCH.", { f: "Ser", size: 34, anchor: "middle", fill: C.qd }) + T(0, 30, nome, { f: "Ser", size: 40, anchor: "middle", fill: C.ink }) + '</g>';
  }
  QN.scene.dettaglio = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.past + '"/>' + QN.retino(CW, CH, 0.06);
    var a1 = 1 - P(t, A.tredici2 - 0.5, 0.3);
    if (a1 > 0) o += '<g opacity="' + a1 + '">' + popG(t, A.dett + 0.05, 490, 450, tag("IL DETTAGLIO", C.card, C.acc, 64, 28, -4), 0.35) + '</g>';
    var nm = P(t, A.derenzi - 0.7, 0.3);
    var b = 1 - nm;
    if (b > 0) {
      o += '<g opacity="' + b + '">' + popG(t, A.tredici2 - 0.2, 490, 140, tag("13 CASE MODELLO", C.card, OCRA, 56, 24, -3), 0.35) + '</g>';
      var cl = popT(t, A.quattro - 0.3, 0.4);
      if (cl.o > 0) {
        var pg = Math.min(4, Math.floor(P(t, A.quattro - 0.1, 1.2) * 4) + 1);
        o += '<g opacity="' + (cl.o * b) + '" transform="translate(270,470) scale(' + cl.s + ')"><rect x="-130" y="-140" width="260" height="280" rx="14" fill="#fff" stroke="' + C.ink + '" stroke-width="5"/><rect x="-130" y="-140" width="260" height="70" rx="14" fill="' + ROSSO + '" stroke="' + C.ink + '" stroke-width="5"/>' +
          T(0, 50, String(pg), { size: 140, anchor: "middle", fill: C.ink, weight: 700 }) + T(0, 120, "MESI", { size: 40, anchor: "middle", fill: C.qd, weight: 700 }) + '</g>';
      }
      var pc = popT(t, A.sei - 0.3, 0.4);
      if (pc.o > 0) {
        var g = '<g opacity="' + (pc.o * b) + '" transform="translate(710,470) scale(' + pc.s + ')">';
        for (var k = 0; k < 6; k++) g += '<g transform="translate(' + (-125 + k * 50) + ',0) rotate(' + (-8 + k * 3) + ')"><rect x="-12" y="-120" width="24" height="200" fill="' + COLORI[k] + '" stroke="' + C.ink + '" stroke-width="3"/><path d="M -12 80 L 0 120 L 12 80 Z" fill="#F2D6B3" stroke="' + C.ink + '" stroke-width="3"/><path d="M -4 108 L 0 120 L 4 108 Z" fill="' + C.ink + '"/></g>';
        o += g + T(0, 190, "6 ARCHITETTI", { size: 44, anchor: "middle", fill: C.ink, weight: 700 }) + '</g>';
      }
    }
    var nomi = [["M. De Renzi", A.derenzi], ["P. Marconi", A.marconi], ["M. Marchi", A.marchi], ["G. Cancellotti", A.cancellotti]];
    for (var n = 0; n < 4; n++) o += popG(t, nomi[n][1] - 0.25, n % 2 ? 710 : 270, n < 2 ? 330 : 560, targaNome(0, 0, nomi[n][0]), 0.35, n % 2 ? 2 : -2);
    return o;
  };

  // ---------- 6 · LA MOSTRA, poi le famiglie ----------
  QN.scene.mostra = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + CIELO + '"/><rect y="640" width="' + CW + '" height="260" fill="#CFC6B2"/>';
    for (var i = 0; i < 3; i++) o += casa(60 + i * 310, 640, 240, 330 + (i % 2) * 40, COLORI[i + 3], i + 1, true);
    var fm = eo(P(t, A.famiglie - 0.4, 0.6));
    if (fm > 0) for (var j = 0; j < 3; j++) { var hx = 60 + j * 310; o += '<line x1="' + (hx + 30) + '" y1="' + 440 + '" x2="' + (hx + 210) + '" y2="' + 440 + '" stroke="' + C.ink + '" stroke-width="2" opacity="' + fm + '"/>'; for (var c = 0; c < 4; c++) o += '<rect x="' + (hx + 46 + c * 40) + '" y="442" width="24" height="30" fill="' + ["#fff", "#7FA3B6", ROSSO, "#EBCB8B"][c] + '" stroke="' + C.ink + '" stroke-width="2" opacity="' + fm + '"/>'; }
    // cordoni da museo
    var cd = 1 - P(t, A.visita, 0.6);
    if (cd > 0) { var g = '<g opacity="' + cd + '">'; for (var p = 0; p < 6; p++) g += '<rect x="' + (40 + p * 180) + '" y="660" width="10" height="70" fill="#C9A227" stroke="' + C.ink + '" stroke-width="2"/>'; for (var q = 0; q < 5; q++) g += '<path d="M ' + (45 + q * 180) + ' 668 Q ' + (135 + q * 180) + ' 700 ' + (225 + q * 180) + ' 668" fill="none" stroke="#9C3D3D" stroke-width="6"/>'; o += g + '</g>'; }
    // delegati che passano, poi escono
    for (var d = 0; d < 4; d++) {
      var pin = P(t, A.delegati - 0.3 + d * 0.2, 1.6), pout = P(t, A.visita + d * 0.15, 1.4);
      if (pin <= 0 || pout >= 1) continue;
      var x = lerp(-80, 220 + d * 160, eo(pin)) + lerp(0, 1100, eo(pout));
      o += persona(x, 830, 1.1, ["#4A5A7A", "#6B5A48", "#3F5A3A", "#5A4A6A"][d], false);
    }
    // le famiglie
    for (var f = 0; f < 3; f++) { var fp = popT(t, A.famiglie - 0.2 + f * 0.15, 0.4); if (fp.o > 0) o += '<g opacity="' + fp.o + '">' + persona(180 + f * 310, 830, 0.9 * fp.s, ["#C46A4A", "#7FA65A", "#4A6B8A"][f], false) + persona(225 + f * 310, 830, 0.6 * fp.s, "#E8B83A", false) + '</g>'; }
    var a1 = 1 - P(t, A.visita - 0.3, 0.3);
    if (a1 > 0) o += '<g opacity="' + a1 + '">' + popG(t, A.mostra - 0.4, 490, 120, tag("COME IN UNA MOSTRA", C.card, C.ink, 50, 22, -2), 0.35) + '</g>';
    o += popG(t, A.restano - 0.2, 490, 120, tag("LE CASE RESTANO", C.card, OCRA, 50, 22, 2), 0.35);
    return o;
  };

  // ---------- 7 · RISPOSTA ----------
  QN.scene.risposta = function (t) {
    var o = '<rect width="' + CW + '" height="430" fill="' + CIELO + '"/><rect y="400" width="' + CW + '" height="30" fill="#CFC6B2"/>';
    for (var i = 0; i < 5; i++) o += casa(20 + i * 192, 400, 160, 230 + (i % 2) * 30, COLORI[i], i, true);
    o += '<rect y="430" width="' + CW + '" height="470" fill="' + C.card + '" opacity=".97"/><line x1="0" y1="430" x2="' + CW + '" y2="430" stroke="' + C.ink + '" stroke-width="5"/>';
    o += popG(t, A.risp - 0.05, 490, 545, QN.marchio(0, 0, 100, { anchor: "middle", maxW: 880 }), 0.35);
    o += popG(t, A.vetrina2 - 0.4, 490, 665, tag("NATE COME UNA VETRINA", C.card, OCRA, 48, 28, -2), 0.35);
    o += popG(t, A.firmato - 0.4, 490, 770, T(0, 0, "ogni casa, un modello firmato", { f: "Ser", size: 50, anchor: "middle", fill: C.ink }), 0.35);
    o += popG(t, A.mondo2 - 0.5, 490, 850, T(0, 0, "da mostrare al mondo", { f: "Ser", size: 50, anchor: "middle", fill: C.qd }), 0.35);
    return o;
  };
})();
