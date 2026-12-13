/* ==========================================================================
   "Perché in piazza?" n.2 · GARBATELLA — dai bagni pubblici alla biblioteca Moby Dick
   Cartolina 980 × 900 px, t = secondi del video.
   ========================================================================== */
(function () {
  "use strict";
  var C = QN.C, A = QN.A, CW = QN.CW, CH = QN.CH;
  var clamp = QN.clamp, lerp = QN.lerp, P = QN.P, eo = QN.eo, eio = QN.eio;
  var T = QN.T, G = QN.G, popT = QN.popT, popG = QN.popG, tag = QN.tag;

  QN.periodo = function (t) {
    if (t >= A.torniamo && t < A.poi) return { testo: "ANNI '20", colore: C.qd };
    if (t >= A.poi && t < A.anno2014) return { testo: "ANNI '60", colore: C.qd };
    if (t >= A.anno2014 && t < A.fino) return { testo: "2014", colore: C.qd };
    return { testo: "OGGI", colore: C.tree2 };
  };

  var MATT = "#B8614A", MATT2 = "#9E4E3A", INT = "#EFE4CF", SKY = "#DCE8EE", MOSA = "#4F7FA0", ACQUA = "#7DB3CF", LEGNO = "#A8774A", LEGNO2 = "#8A5E36";

  function h(i) { var x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); }

  // la facciata dei bagni (stilizzata): piano terra in mattoni, finestre ad arco, balconata
  function facciata(x, y, s, o) {
    o = o || {};
    var ep = !!o.epoca, col = ep ? "#C9A27E" : MATT, col2 = ep ? "#A8805E" : MATT2;
    var r = '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')">';
    r += '<rect x="-260" y="-520" width="520" height="520" fill="' + (ep ? "#E3D2B4" : "#E9D6B8") + '" stroke="' + C.ink + '" stroke-width="5"/>';
    r += '<rect x="-260" y="-150" width="520" height="150" fill="' + col + '" stroke="' + C.ink + '" stroke-width="5"/>';
    for (var k = 0; k < 18; k++) r += '<line x1="-260" y1="' + (-150 + k * 8.5) + '" x2="260" y2="' + (-150 + k * 8.5) + '" stroke="' + col2 + '" stroke-width="2" opacity=".6"/>';
    r += '<rect x="-50" y="-120" width="100" height="120" rx="50" fill="' + C.ink + '" opacity=".75"/>';
    for (k = 0; k < 7; k++) r += '<path d="M ' + (-235 + k * 72) + ' -220 L ' + (-235 + k * 72) + ' -250 A 20 20 0 0 1 ' + (-195 + k * 72) + ' -250 L ' + (-195 + k * 72) + ' -220 Z" fill="' + C.ink + '" opacity=".5"/>';
    r += '<path d="M -280 -300 L 280 -300 L 270 -276 Q 0 -250 -270 -276 Z" fill="' + col + '" stroke="' + C.ink + '" stroke-width="4"/>';
    for (k = 0; k < 6; k++) r += '<rect x="' + (-220 + k * 84) + '" y="-400" width="34" height="70" fill="' + C.ink + '" opacity=".4"/><rect x="' + (-220 + k * 84) + '" y="-490" width="34" height="60" fill="' + C.ink + '" opacity=".4"/>';
    if (o.insegna) r += '<rect x="-180" y="-196" width="360" height="40" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="4"/>' + T(0, -166, o.insegna, { size: 30, anchor: "middle", fill: o.insegnaCol || C.ink, ls: 3 });
    return r + '</g>';
  }
  function doccia(x, y, s, t, on) {
    var r = '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')"><path d="M 0 0 L 0 -90 Q 0 -110 30 -110 L 60 -110" fill="none" stroke="#7A8086" stroke-width="10" stroke-linecap="round"/><path d="M 40 -116 L 90 -116 L 80 -96 L 50 -96 Z" fill="#9AA3A8" stroke="' + C.ink + '" stroke-width="4"/>';
    if (on) for (var k = 0; k < 7; k++) { var ph = (t * 1.8 + k / 7) % 1; r += '<line x1="' + (52 + k * 5) + '" y1="' + (-90 + ph * 80) + '" x2="' + (50 + k * 5) + '" y2="' + (-78 + ph * 80) + '" stroke="' + ACQUA + '" stroke-width="4" stroke-linecap="round" opacity="' + (1 - ph) + '"/>'; }
    return r + '</g>';
  }
  function persona(x, y, s, col, asciugamano) {
    var r = '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')"><circle cy="-62" r="12" fill="' + C.ink + '"/><path d="M -14 0 L -10 -48 L 10 -48 L 14 0" fill="' + (col || C.ink) + '"/>';
    if (asciugamano) r += '<rect x="8" y="-46" width="16" height="30" rx="3" fill="#F4F1E8" stroke="' + C.ink + '" stroke-width="2"/>';
    return r + '</g>';
  }
  function balena(x, y, s, col) {
    return '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')"><path d="M -60 0 Q -60 -40 0 -40 Q 50 -40 60 -10 L 80 -30 L 84 0 L 80 26 L 60 6 Q 40 30 0 30 Q -60 30 -60 0 Z" fill="' + (col || C.q) + '"/><circle cx="-34" cy="-10" r="4" fill="#FBF7EE"/><path d="M -20 -40 Q -24 -60 -12 -66 M -20 -40 Q -16 -62 -2 -62" stroke="' + (col || C.q) + '" stroke-width="5" fill="none"/></g>';
  }
  function libri(x, y, s) {
    var r = '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')"><rect x="-150" y="-200" width="300" height="200" fill="' + LEGNO + '" stroke="' + C.ink + '" stroke-width="5"/>';
    for (var row = 0; row < 3; row++) {
      r += '<line x1="-150" y1="' + (-200 + (row + 1) * 66) + '" x2="150" y2="' + (-200 + (row + 1) * 66) + '" stroke="' + LEGNO2 + '" stroke-width="6"/>';
      for (var k = 0; k < 11; k++) r += '<rect x="' + (-140 + k * 26) + '" y="' + (-196 + row * 66 + h(k + row * 11) * 10) + '" width="20" height="' + (56 - h(k + row * 11) * 10) + '" fill="' + ["#2F6B45", "#84406F", "#C9A14A", "#1F6E9C", "#B8443A"][(k + row) % 5] + '"/>';
    }
    return r + '</g>';
  }
  function archi(t, cover) {
    // interno: archi e pavimento a mosaico
    var r = '<rect width="' + CW + '" height="' + CH + '" fill="' + INT + '"/>';
    for (var k = 0; k < 4; k++) r += '<path d="M ' + (40 + k * 240) + ' 620 L ' + (40 + k * 240) + ' 300 A 100 100 0 0 1 ' + (240 + k * 240) + ' 300 L ' + (240 + k * 240) + ' 620" fill="#E6D6B8" stroke="' + C.ink + '" stroke-width="5"/>';
    r += '<rect y="620" width="' + CW + '" height="280" fill="#E9E2D2"/>';
    for (var i = 0; i < 14; i++) for (var j = 0; j < 5; j++) if ((i + j) % 2 === 0) r += '<rect x="' + (i * 72 + 4) + '" y="' + (630 + j * 56) + '" width="62" height="46" fill="' + (j % 2 ? MOSA : "#C9A14A") + '" opacity=".75"/>';
    return r;
  }
  function mobile(x, y, s, tipo) {
    var r = '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')">';
    if (tipo === 0) r += '<rect x="-80" y="-200" width="160" height="200" fill="' + LEGNO + '" stroke="' + C.ink + '" stroke-width="4"/><line x1="0" y1="-200" x2="0" y2="0" stroke="' + C.ink + '" stroke-width="3"/><circle cx="-10" cy="-100" r="5" fill="' + C.ink + '"/><circle cx="10" cy="-100" r="5" fill="' + C.ink + '"/>';
    else if (tipo === 1) r += '<rect x="-110" y="-70" width="220" height="70" rx="16" fill="#8E5A6A" stroke="' + C.ink + '" stroke-width="4"/><rect x="-110" y="-110" width="220" height="50" rx="16" fill="#9E6A7A" stroke="' + C.ink + '" stroke-width="4"/>';
    else r += '<rect x="-70" y="-80" width="140" height="16" fill="' + LEGNO2 + '" stroke="' + C.ink + '" stroke-width="3"/><rect x="-60" y="-64" width="10" height="64" fill="' + LEGNO2 + '"/><rect x="50" y="-64" width="10" height="64" fill="' + LEGNO2 + '"/><rect x="-60" y="-160" width="10" height="80" fill="' + LEGNO2 + '"/><rect x="-60" y="-160" width="60" height="12" fill="' + LEGNO2 + '"/>';
    return r + '</g>';
  }

  // ---------- 1 · GANCIO ----------
  QN.scene.gancio = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + SKY + '"/><rect y="780" width="' + CW + '" height="120" fill="#CFC6B4"/>';
    o += facciata(640, 790, 0.9, { insegna: "BAGNI PUBBLICI" });
    var w = P(t, 0.4, 3.6);
    o += persona(lerp(80, 400, w), 810, 2.0, "#5E7F94", true) + persona(lerp(20, 330, w), 810, 1.8, "#B8443A", true);
    var d = popT(t, A.doccia - 0.2, 0.4);
    if (d.o > 0) o += '<g opacity="' + d.o + '">' + doccia(180, 560, 1.4 * d.s, t, true) + '</g>';
    var l1 = popT(t, -1, 0.35), l2 = popT(t, A.doccia - 0.25, 0.35), l3 = popT(t, A.andava - 0.25, 0.4);
    var th = lerp(lerp(118, 200, eo(P(t, A.doccia - 0.28, 0.3))), 300, eo(P(t, A.andava - 0.28, 0.3)));
    o += '<g transform="translate(40,40) rotate(-2)">' +
      '<rect width="900" height="' + th + '" rx="26" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5" opacity="' + l1.o + '"/>' +
      G(T(36, 88, "PERCHÉ ALLA GARBATELLA,", { size: 64 }), "", l1.o) +
      G(T(36, 172, "PER FARSI LA DOCCIA,", { size: 64 }), "", l2.o) +
      G(T(36, 268, 'si andava in piazza<tspan fill="' + C.acc + '">?</tspan>', { f: "Ser", size: 86, fill: C.q }), "", l3.o) + "</g>";
    return o;
  };

  // ---------- 2 · LUOGO: piazza Bartolomeo Romano, il Palladium, la biblioteca ----------
  QN.scene.luogo = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + SKY + '"/><rect y="780" width="' + CW + '" height="120" fill="#CFC6B4"/>';
    // il Palladium accanto, a sinistra
    var pa = popT(t, A.palladium - 0.3, 0.4);
    o += '<g opacity="' + (0.35 + 0.65 * pa.o) + '"><rect x="20" y="420" width="250" height="360" fill="#E3CBA8" stroke="' + C.ink + '" stroke-width="5"/><path d="M 20 420 L 145 360 L 270 420 Z" fill="' + MATT + '" stroke="' + C.ink + '" stroke-width="5"/><rect x="110" y="660" width="70" height="120" rx="35" fill="' + C.ink + '" opacity=".7"/></g>';
    o += facciata(620, 790, 0.82, { insegna: t > A.biblioteca - 0.2 ? "BIBLIOTECA" : null, insegnaCol: C.q });
    var m = popT(t, A.moby - 0.3, 0.45);
    if (m.o > 0) o += '<g opacity="' + m.o + '" transform="translate(620,300) scale(' + m.s + ')"><rect x="-170" y="-60" width="340" height="110" rx="20" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5"/>' + balena(-110, -4, 0.55, C.q) + T(40, 16, "Moby Dick", { f: "Ser", size: 56, anchor: "middle", fill: C.q }) + '</g>';
    o += popG(t, A.piazza2 - 0.1, 490, 110, tag("P.ZA BARTOLOMEO ROMANO", C.card, C.q, 44, 20, -2), 0.35);
    o += popG(t, A.palladium - 0.2, 145, 320, tag("PALLADIUM", C.ink, C.card, 36, 16, -4), 0.35);
    o += popG(t, A.mattoni - 0.15, 880, 440, tag("MATTONI", C.card, MATT2, 34, 14, 5), 0.35);
    return o;
  };

  // ---------- 3 · ANNI '20: i bagni pubblici di Sabbatini ----------
  QN.scene.storia = function (t) {
    var o = QN.sfondoEpoca(t);
    var k = popT(t, A.venti - 0.3, 0.4), kf = 1 - P(t, A.sabbatini - 0.3, 0.35);
    if (k.o > 0 && kf > 0) o += '<g opacity="' + k.o * kf + '" transform="translate(490,420) rotate(-4) scale(' + k.s + ')"><rect x="-260" y="-120" width="520" height="220" rx="26" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="6"/>' + T(0, 50, "ANNI '20", { size: 150, anchor: "middle", fill: C.qd, ls: 6 }) + '</g>';
    var f = P(t, A.sabbatini - 0.4, 0.4), ff = 1 - P(t, A.famiglie - 0.4, 0.35);
    if (f > 0 && ff > 0) {
      var b = eo(P(t, A.sabbatini - 0.2, 1.4));
      o += '<g opacity="' + f * ff + '"><g transform="translate(0,' + lerp(80, 0, b) + ')">' + facciata(490, 830, 0.95, { epoca: true, insegna: t > A.bagni - 0.15 ? "BAGNI PUBBLICI" : null, insegnaCol: C.qd }) + '</g></g>';
      o += '<g opacity="' + ff + '">' + popG(t, A.sabbatini - 0.2, 490, 130, tag("INNOCENZO SABBATINI", C.card, "#6E5940", 44, 20, -2), 0.35) + '</g>';
    }
    var c = P(t, A.famiglie - 0.4, 0.35);
    if (c > 0) {
      var H = '<path d="M 300 500 L 490 360 L 680 500 Z" fill="#C9A27E" stroke="' + C.ink + '" stroke-width="5"/><rect x="320" y="500" width="340" height="300" fill="#E3D2B4" stroke="' + C.ink + '" stroke-width="5"/>';
      for (var i = 0; i < 7; i++) { var q = clamp((t - A.famiglie) * 6 - i); if (q > 0) H += '<g opacity="' + q + '">' + persona(350 + i * 46, 780, 1.1 + (i % 3 === 0 ? 0.3 : 0), ["#6E5940", "#8E5A6A", "#5E7F94"][i % 3]) + '</g>'; }
      o += '<g opacity="' + c + '">' + H + '</g>';
      o += popG(t, A.famiglie - 0.1, 490, 160, tag("FAMIGLIE NUMEROSE", C.card, "#6E5940", 46, 20, -2), 0.35);
      var dq = popT(t, A.doccia2 - 0.3, 0.4);
      if (dq.o > 0) o += '<g opacity="' + dq.o + '" transform="translate(800,520) scale(' + dq.s + ')">' + doccia(-40, 60, 1.0, t, false) + '<path d="M -70 -90 L 70 50 M 70 -90 L -70 50" stroke="' + C.acc + '" stroke-width="12" stroke-linecap="round" opacity="' + eo(P(t, A.nessuno - 0.2, 0.3)) + '"/></g>';
      o += popG(t, A.nessuno - 0.1, 800, 300, T(0, 0, "in casa? quasi mai", { f: "Ser", size: 46, fill: C.acc, anchor: "middle" }), 0.35);
    }
    return o;
  };

  // ---------- 4 · IL DETTAGLIO: la sala rotonda come le terme ----------
  QN.scene.dettaglio = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.card + '"/>' + QN.retino(CW, CH, 0.05);
    var a1 = 1 - P(t, A.rotonda - 1.0, 0.3);
    if (a1 > 0) o += '<g opacity="' + a1 + '">' + popG(t, A.dett + 0.05, 490, 450, tag("IL DETTAGLIO", C.card, C.acc, 64, 28, -4), 0.35) + '</g>';
    // pianta: sala rotonda con colonne e docce nel giro
    var pr = eo(P(t, A.rotonda - 0.5, 0.8));
    if (pr > 0) {
      var cx = 490, cy = 470, R = 250 * pr;
      o += '<circle cx="' + cx + '" cy="' + cy + '" r="' + (R + 40) + '" fill="#F1E8D4" stroke="' + C.ink + '" stroke-width="6"/><circle cx="' + cx + '" cy="' + cy + '" r="' + (R * 0.62) + '" fill="#EAE0CA" stroke="' + C.ink + '" stroke-width="3" stroke-dasharray="10 8"/>';
      var col = eo(P(t, A.colonne - 0.3, 0.6));
      for (var k = 0; k < 10; k++) { var an = k / 10 * Math.PI * 2; o += '<circle cx="' + (cx + Math.cos(an) * R * 0.62) + '" cy="' + (cy + Math.sin(an) * R * 0.62) + '" r="' + 16 * col + '" fill="#C9C2B2" stroke="' + C.ink + '" stroke-width="3"/>'; }
      for (k = 0; k < 10; k++) {
        var an2 = (k + 0.5) / 10 * Math.PI * 2, x = cx + Math.cos(an2) * (R + 10), y = cy + Math.sin(an2) * (R + 10);
        o += '<g opacity="' + pr + '"><circle cx="' + x + '" cy="' + y + '" r="16" fill="' + ACQUA + '" stroke="' + C.ink + '" stroke-width="3"/>';
        for (var d = 0; d < 3; d++) { var ph = (t * 1.5 + d / 3 + k * 0.1) % 1; o += '<circle cx="' + (x + (d - 1) * 6) + '" cy="' + (y - 6 + ph * 12) + '" r="2.5" fill="#FBF7EE" opacity="' + (1 - ph) + '"/>'; }
        o += '</g>';
      }
    }
    // le vasche lungo i corridoi
    var vs = eo(P(t, A.vasche - 0.3, 0.6));
    if (vs > 0) {
      o += '<g opacity="' + vs + '"><rect x="30" y="120" width="110" height="700" fill="#EFE4CF" stroke="' + C.ink + '" stroke-width="4"/><rect x="840" y="120" width="110" height="700" fill="#EFE4CF" stroke="' + C.ink + '" stroke-width="4"/>';
      for (k = 0; k < 5; k++) o += '<rect x="48" y="' + (150 + k * 130) + '" width="74" height="96" rx="30" fill="#FBF7EE" stroke="' + C.ink + '" stroke-width="3"/><rect x="858" y="' + (150 + k * 130) + '" width="74" height="96" rx="30" fill="#FBF7EE" stroke="' + C.ink + '" stroke-width="3"/>';
      o += '</g>';
    }
    o += popG(t, A.rotonda - 0.15, 490, 80, tag("UNA SALA ROTONDA", C.card, C.q, 48, 20, -2), 0.35);
    o += popG(t, A.terme - 0.2, 490, 860, tag("COME NELLE TERME", C.card, C.acc, 48, 20, 2), 0.35);
    o += popG(t, A.vasche - 0.1, 115, 870, tag("LE VASCHE", C.ink, C.card, 36, 14, -3), 0.35);
    return o;
  };

  // ---------- 5 · ANNI '60: il mobilificio che copre tutto ----------
  QN.scene.mobili = function (t) {
    var o = archi(t);
    var cov = P(t, A.mobilificio - 0.3, A.nascosti + 0.6 - A.mobilificio);
    var N = 16;
    for (var i = 0; i < N; i++) {
      var q = clamp(cov * N - i);
      if (q <= 0) continue;
      var x = 60 + (i % 8) * 122 + h(i) * 30, y = 900 - Math.floor(i / 8) * 150 - h(i + 3) * 20;
      o += '<g opacity="' + clamp(q * 2) + '" transform="translate(0,' + lerp(-60, 0, eo(q)) + ')">' + mobile(x, y, 1.1, i % 3) + '</g>';
    }
    // la facciata in alto con l'insegna
    o += popG(t, A.mobilificio - 0.1, 490, 110, tag("MOBILIFICIO PROIETTI", C.card, LEGNO2, 54, 24, -2), 0.35);
    var y40 = popT(t, A.quarant - 0.3, 0.4);
    if (y40.o > 0) o += '<g opacity="' + y40.o + '" transform="translate(790,230) rotate(6) scale(' + y40.s + ')"><circle r="86" fill="' + C.card + '" stroke="' + C.acc + '" stroke-width="7"/>' + T(0, 14, "40+", { size: 64, anchor: "middle", fill: C.acc }) + T(0, 52, "anni", { f: "Ser", size: 30, anchor: "middle", fill: C.acc }) + '</g>';
    o += popG(t, A.mosaici - 0.2, 250, 230, tag("archi e mosaici", C.qd, C.card, 44, 18, -2, "Ser"), 0.35);
    o += popG(t, A.nascosti - 0.2, 490, 330, tag("NASCOSTI", C.card, C.ink, 52, 22, 3), 0.35);
    return o;
  };

  // ---------- 6 · 2014: rischio vendita, l'occupazione ----------
  QN.scene.occupazione = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + SKY + '"/><rect y="780" width="' + CW + '" height="120" fill="#CFC6B4"/>';
    o += facciata(490, 790, 0.9, {});
    var k = popT(t, A.anno2014 - 0.2, 0.4), kf = 1 - P(t, A.venduto - 0.3, 0.3);
    if (k.o > 0 && kf > 0) o += '<g opacity="' + k.o * kf + '" transform="translate(490,250) rotate(-4) scale(' + k.s + ')"><rect x="-200" y="-100" width="400" height="180" rx="24" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="6"/>' + T(0, 44, "2014", { size: 130, anchor: "middle", fill: C.qd, ls: 6 }) + '</g>';
    var v = popT(t, A.venduto - 0.3, 0.4);
    if (v.o > 0) {
      o += '<g opacity="' + v.o + '" transform="translate(490,250) rotate(-6) scale(' + v.s + ')"><rect x="-170" y="-60" width="340" height="110" fill="#FFFDF7" stroke="' + C.acc + '" stroke-width="8"/>' + T(0, 22, "VENDESI", { size: 66, anchor: "middle", fill: C.acc, ls: 5 }) + '</g>';
      var x = eo(P(t, A.occupa - 0.1, 0.35));
      if (x > 0) o += '<g opacity="' + x + '"><path d="M 300 180 L 680 320 M 680 180 L 300 320" stroke="' + C.ink + '" stroke-width="14" stroke-linecap="round"/></g>';
    }
    var oc = P(t, A.occupa - 0.3, 0.8);
    if (oc > 0) {
      for (var i = 0; i < 8; i++) { var q = clamp(oc * 8 - i); if (q > 0) o += '<g opacity="' + q + '">' + persona(140 + i * 100, 860, 1.6, ["#5E7F94", "#B8443A", "#C9A14A", "#2F6B45"][i % 4]) + '</g>'; }
      var bn = eo(P(t, A.biblioteca2 - 0.4, 0.5));
      o += '<g opacity="' + bn + '"><rect x="230" y="' + lerp(420, 440, 1 - bn) + '" width="520" height="70" fill="#FFFDF7" stroke="' + C.ink + '" stroke-width="4"/>' + T(490, lerp(468, 488, 1 - bn), "VOGLIAMO UNA BIBLIOTECA", { size: 40, anchor: "middle", fill: C.q, ls: 2 }) + '</g>';
    }
    return o;
  };

  // ---------- 7 · OGGI: la biblioteca Moby Dick ----------
  QN.scene.oggi = function (t) {
    var o = archi(t);
    var lb = eo(P(t, A.fino + 0.4, 1.2));
    for (var i = 0; i < 3; i++) o += '<g opacity="' + clamp(lb * 3 - i) + '">' + libri(160 + i * 330, 600, 0.9) + '</g>';
    for (i = 0; i < 4; i++) o += '<g opacity="' + lb + '">' + persona(120 + i * 240, 860, 1.4, ["#5E7F94", "#B8443A", "#2F6B45", "#C9A14A"][i]) + '</g>';
    o += QN.timbroSbatte(t, A.novembre - 0.35, "8", "NOV", "2016", C.acc, 820, 160);
    var m = popT(t, A.moby2 - 0.3, 0.45);
    if (m.o > 0) o += '<g opacity="' + m.o + '" transform="translate(380,160) scale(' + m.s + ')"><rect x="-260" y="-70" width="520" height="130" rx="24" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5"/>' + balena(-180, -4, 0.7, C.q) + T(60, 22, "Moby Dick apre", { f: "Ser", size: 62, anchor: "middle", fill: C.q }) + '</g>';
    return o;
  };

  // ---------- 8 · RISPOSTA ----------
  QN.scene.risposta = function (t) {
    var o = '<rect width="490" height="430" fill="#E6DCC4"/><rect x="490" width="490" height="430" fill="' + INT + '"/>';
    o += doccia(170, 330, 1.6, t, true) + persona(300, 410, 1.6, "#6E5940", true);
    o += libri(735, 380, 0.95);
    o += '<line x1="490" y1="0" x2="490" y2="430" stroke="' + C.ink + '" stroke-width="5"/>';
    o += '<rect y="430" width="' + CW + '" height="470" fill="' + C.card + '" opacity=".97"/><line x1="0" y1="430" x2="' + CW + '" y2="430" stroke="' + C.ink + '" stroke-width="5"/>';
    o += popG(t, A.risp - 0.05, 490, 545, QN.marchio(0, 0, 100, { anchor: "middle", maxW: 880 }), 0.35);
    o += popG(t, A.tutti - 0.4, 490, 650, T(0, 0, "la doccia era di tutti", { f: "Ser", size: 66, fill: C.qd, anchor: "middle" }), 0.35);
    o += popG(t, A.stesso - 0.3, 490, 752, T(0, 0, "NELLO STESSO POSTO", { size: 70, anchor: "middle", ls: 2 }), 0.35);
    o += popG(t, A.libri - 0.3, 490, 850, T(0, 0, "oggi i libri", { f: "Ser", size: 66, fill: C.q, anchor: "middle" }), 0.35);
    return o;
  };
})();
