/* ==========================================================================
   "Perché il castello?" n.5 · PRATI — lo stemma del rione e i prati di Castello
   Cartolina 980 × 900 px, t = secondi del video.
   ========================================================================== */
(function () {
  "use strict";
  var C = QN.C, A = QN.A, CW = QN.CW, CH = QN.CH;
  var clamp = QN.clamp, lerp = QN.lerp, P = QN.P, eo = QN.eo;
  var T = QN.T, G = QN.G, popT = QN.popT, popG = QN.popG, tag = QN.tag;

  QN.periodo = function (t) {
    if (t >= A.torniamo && t < A.ma) return { testo: "1921", colore: C.qd };
    if (t >= A.ma && t < A.fino) return { testo: "PRIMA", colore: C.qd };
    return { testo: "OGGI", colore: C.tree2 };
  };

  var AZZ = "#2F5FA0", AZZ2 = "#244A7E", ARG = "#E6E8EC", ARG2 = "#B9BEC6", MARMO = "#F1EEE6", MARMO2 = "#D8D3C6";
  var FIUME = "#7FA3B6", PRATO = "#A9C47E", PRATO2 = "#8DB06A", ROSSO = C.acc;

  // il castello (Mausoleo di Adriano): tamburo rotondo, merli, angelo in cima
  function castello(x, y, s, col, col2) {
    col = col || ARG; col2 = col2 || ARG2;
    var r = '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')">';
    r += '<rect x="-110" y="-40" width="220" height="40" fill="' + col2 + '" stroke="' + C.ink + '" stroke-width="4"/>';
    r += '<path d="M -80 -40 L -80 -150 L 80 -150 L 80 -40 Z" fill="' + col + '" stroke="' + C.ink + '" stroke-width="4"/>';
    for (var k = -80; k < 80; k += 32) r += '<rect x="' + k + '" y="-166" width="18" height="18" fill="' + col + '" stroke="' + C.ink + '" stroke-width="3"/>';
    r += '<rect x="-30" y="-210" width="60" height="60" fill="' + col + '" stroke="' + C.ink + '" stroke-width="4"/>';
    r += '<path d="M 0 -210 L 0 -250 M -16 -238 L 16 -238" stroke="' + C.ink + '" stroke-width="5"/><path d="M -22 -248 Q 0 -268 22 -248" fill="none" stroke="' + C.ink + '" stroke-width="4"/>';
    r += '<rect x="-14" y="-90" width="28" height="50" rx="12" fill="' + col2 + '" stroke="' + C.ink + '" stroke-width="3"/>';
    return r + '</g>';
  }
  function scudo(x, y, s, fAzz, fArg) {
    var r = '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')">';
    r += '<path d="M -150 -180 L 150 -180 L 150 20 Q 150 150 0 200 Q -150 150 -150 20 Z" fill="' + (fAzz > 0 ? AZZ : "#EDEBE4") + '" stroke="' + C.ink + '" stroke-width="7"/>';
    if (fAzz > 0 && fAzz < 1) r += '<path d="M -150 -180 L 150 -180 L 150 20 Q 150 150 0 200 Q -150 150 -150 20 Z" fill="#EDEBE4" opacity="' + (1 - fAzz) + '"/>';
    if (fArg > 0) r += '<g opacity="' + fArg + '">' + castello(0, 110, 0.9) + '</g>';
    return r + '</g>';
  }
  function targa(x, y, testo) {
    return '<g transform="translate(' + x + ',' + y + ')"><rect x="-300" y="-80" width="600" height="160" rx="6" fill="' + MARMO + '" stroke="' + C.ink + '" stroke-width="5"/>' +
      '<rect x="-284" y="-64" width="568" height="128" fill="none" stroke="' + MARMO2 + '" stroke-width="4"/>' +
      T(0, 22, testo, { f: "Ser", size: 66, anchor: "middle", fill: "#3A3A3A", ls: 4 }) + '</g>';
  }

  // ---------- 1 · GANCIO ----------
  QN.scene.gancio = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="#D9D2C2"/>' + QN.retino(CW, CH, 0.05);
    var sc = popT(t, -0.3, 0.5);
    o += '<g opacity="' + sc.o + '">' + scudo(490, 600, 0.95 * sc.s, 1, 1) + '</g>';
    var q = popT(t, A.nonce - 0.2, 0.4);
    if (q.o > 0) o += '<g opacity="' + q.o + '" transform="translate(760,560) scale(' + q.s + ')"><circle r="62" fill="' + ROSSO + '" stroke="' + C.ink + '" stroke-width="5"/>' + T(0, 30, "?", { size: 90, anchor: "middle", fill: "#fff", weight: 700 }) + '</g>';
    var l1 = popT(t, -1, 0.35), l2 = popT(t, A.stemma1 - 0.4, 0.35), l3 = popT(t, A.nonce - 0.4, 0.4);
    var th = lerp(lerp(118, 200, eo(P(t, A.stemma1 - 0.45, 0.3))), 300, eo(P(t, A.nonce - 0.45, 0.3)));
    o += '<g transform="translate(40,40) rotate(-2)">' +
      '<rect width="900" height="' + th + '" rx="26" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5" opacity="' + l1.o + '"/>' +
      G(T(36, 88, "PERCHÉ NEL QUARTIERE PRATI", { size: 60 }), "", l1.o) +
      G(T(36, 172, "LO STEMMA HA UN CASTELLO", { size: 60 }), "", l2.o) +
      G(T(36, 268, 'che a Prati non c\'è<tspan fill="' + C.acc + '">?</tspan>', { f: "Ser", size: 64, fill: AZZ }), "", l3.o) + "</g>";
    return o;
  };

  // ---------- 2 · LUOGO: lo stemma sulle targhe ----------
  QN.scene.luogo = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="#E9E0CF"/>';
    // muro di mattoni
    for (var r = 0; r < 18; r++) for (var c = 0; c < 9; c++) o += '<rect x="' + (c * 120 - (r % 2) * 60) + '" y="' + (r * 50) + '" width="116" height="46" fill="#D9B89A" opacity=".55"/>';
    var tg = popT(t, A.targhe - 0.3, 0.45);
    if (tg.o > 0) o += '<g opacity="' + tg.o + '" transform="translate(490,160) scale(' + tg.s + ')">' + targa(0, 0, "RIONE PRATI") + '</g>';
    var az = eo(P(t, A.azzurro - 0.2, 0.5)), ar = eo(P(t, A.argento - 0.3, 0.6));
    var sc = popT(t, A.targhe + 1.2, 0.45);
    o += '<g opacity="' + sc.o + '">' + scudo(490, 560, 0.95 * sc.s, Math.max(az, 0.001), ar) + '</g>';
    var m1 = 1 - P(t, A.torniamo - 0.6, 0.3);
    o += '<g opacity="' + m1 + '">' + popG(t, A.mausoleo - 0.2, 490, 830, tag("MAUSOLEO DI ADRIANO", C.card, C.ink, 46, 20, -2), 0.35) + '</g>';
    o += popG(t, A.castel2 - 0.2, 820, 340, T(0, 0, "= Castel", { f: "Ser", size: 46, anchor: "middle", fill: AZZ2 }), 0.35);
    o += popG(t, A.castel2 + 0.1, 820, 395, T(0, 0, "Sant'Angelo", { f: "Ser", size: 46, anchor: "middle", fill: AZZ2 }), 0.35);
    return o;
  };

  // ---------- 3 · 1921: il ventiduesimo rione, fuori dalle mura ----------
  QN.scene.storia = function (t) {
    var o = QN.sfondoEpoca(t, false);
    var nm = 1 - P(t, A.fuori - 0.5, 0.3);
    if (nm > 0) {
      var x = popT(t, A.ventidue - 0.3, 0.45);
      if (x.o > 0) o += '<g opacity="' + Math.min(x.o, nm) + '" transform="translate(490,520) scale(' + x.s + ')">' + T(0, 60, "XXII", { f: "Ser", size: 220, anchor: "middle", fill: AZZ2 }) + '</g>';
      o += '<g opacity="' + nm + '">' + popG(t, A.ultimo - 0.2, 490, 300, tag("L'ULTIMO RIONE", C.card, C.ink, 56, 22, -3), 0.35) + '</g>';
    }
    var mp = P(t, A.fuori - 0.4, 0.4);
    if (mp > 0) {
      var g = '<g opacity="' + mp + '">';
      // le mura della città, a cerchio, e Prati fuori
      g += '<circle cx="560" cy="560" r="220" fill="#E6D3B4" stroke="#8C6A4E" stroke-width="14" stroke-dasharray="26 8"/>';
      g += T(560, 580, "Roma", { f: "Ser", size: 56, anchor: "middle", fill: "#8C6A4E" });
      g += '<path d="M 140 300 Q 220 250 290 320 Q 330 400 260 440 Q 170 460 130 400 Z" fill="' + PRATO + '" stroke="' + C.ink + '" stroke-width="4"/>';
      g += T(210, 385, "Prati", { f: "Ser", size: 46, anchor: "middle", fill: C.ink });
      g += '</g>';
      o += g;
      o += popG(t, A.fuori - 0.1, 250, 210, tag("FUORI DALLE MURA", C.card, ROSSO, 42, 18, -3), 0.35);
    }
    var st = popT(t, A.stemma3 - 0.3, 0.4);
    if (st.o > 0) o += '<g opacity="' + st.o + '" transform="translate(250,700) scale(' + st.s + ')">' + scudo(0, 0, 0.42, 0, 0) + T(0, 30, "?", { size: 90, anchor: "middle", fill: ROSSO, weight: 700 }) + '</g>';
    o += QN.timbroSbatte(t, A.a1921 - 0.1, "", "", "1921", C.qd);
    return o;
  };

  // mappa: Prati in alto a sinistra, Borgo in basso, il Tevere a destra
  function mappa(t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="#EEF0E2"/>' + QN.retino(CW, CH, 0.04);
    o += '<path d="M 700 0 C 640 200 820 340 760 520 C 700 700 860 800 820 900 L 980 900 L 980 0 Z" fill="' + FIUME + '" opacity=".85"/>';
    o += '<path d="M 0 0 L 700 0 C 660 140 740 300 730 420 L 0 470 Z" fill="#E4EDD2" stroke="' + C.ink + '" stroke-width="3"/>';
    o += '<path d="M 0 470 L 730 420 C 720 560 760 680 740 900 L 0 900 Z" fill="#EADBC5" stroke="' + C.ink + '" stroke-width="3"/>';
    return o;
  }

  // ---------- 4 · IL DETTAGLIO: il castello è nel rione Borgo ----------
  QN.scene.dettaglio = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.past + '"/>' + QN.retino(CW, CH, 0.06);
    var a1 = 1 - P(t, A.castello4 - 0.5, 0.3);
    if (a1 > 0) o += '<g opacity="' + a1 + '">' + popG(t, A.dett + 0.05, 490, 450, tag("IL DETTAGLIO", C.card, C.acc, 64, 28, -4), 0.35) + '</g>';
    var mp = P(t, A.castello4 - 0.4, 0.4);
    if (mp > 0) {
      o += '<g opacity="' + mp + '">' + mappa(t);
      // il confine tratteggiato
      var cf = eo(P(t, A.confine - 0.5, 0.8));
      o += '<path d="M 0 470 L 730 420" stroke="' + ROSSO + '" stroke-width="8" stroke-dasharray="' + 20 + ' 12" opacity="' + (0.4 + 0.6 * cf) + '"/>';
      o += T(300, 200, "PRATI", { size: 64, anchor: "middle", fill: C.tree2, weight: 700, ls: 6 });
      o += '</g>';
      var bg = popT(t, A.borgo - 0.3, 0.4);
      if (bg.o > 0) o += '<g opacity="' + bg.o + '">' + T(300, 760, "BORGO", { size: 64, anchor: "middle", fill: "#9C6B4E", weight: 700, ls: 6 }) + '</g>';
      var cs = popT(t, A.castello4 - 0.1, 0.45);
      if (cs.o > 0) o += '<g opacity="' + cs.o + '" transform="translate(560,640) scale(' + cs.s + ')">' + castello(0, 0, 0.75, "#D9CDB8", "#B9AA90") + '</g>';
      var fr = eo(P(t, A.borgo, 0.6));
      if (fr > 0) o += '<path d="M 560 330 L 560 ' + lerp(330, 430, fr) + '" stroke="' + ROSSO + '" stroke-width="8"/>' + (fr > 0.9 ? '<path d="M 540 410 L 560 440 L 580 410" fill="none" stroke="' + ROSSO + '" stroke-width="8"/>' : '');
      o += popG(t, A.confine - 0.3, 330, 330, T(0, 0, "subito oltre il confine", { f: "Ser", size: 46, anchor: "middle", fill: ROSSO }), 0.35);
    }
    return o;
  };

  function calesse(x, y, s) {
    return '<g transform="translate(' + x + ',' + y + ') scale(' + (-s) + ',' + s + ')"><ellipse cx="-120" cy="-62" rx="62" ry="24" fill="#7A5A3E" stroke="' + C.ink + '" stroke-width="3"/>' +
      '<path d="M -170 -74 L -200 -118 L -186 -124 L -150 -84 Z" fill="#7A5A3E" stroke="' + C.ink + '" stroke-width="3"/>' +
      '<ellipse cx="-206" cy="-120" rx="20" ry="11" fill="#7A5A3E" stroke="' + C.ink + '" stroke-width="3"/>' +
      [-160, -144, -96, -80].map(function (lx) { return '<line x1="' + lx + '" y1="-44" x2="' + lx + '" y2="0" stroke="#5A4028" stroke-width="7" stroke-linecap="round"/>'; }).join("") +
      '<line x1="-60" y1="-50" x2="40" y2="-50" stroke="' + C.ink + '" stroke-width="4"/>' +
      '<path d="M 30 -80 L 120 -80 L 120 -20 L 30 -20 Z" fill="#B86A4B" stroke="' + C.ink + '" stroke-width="4"/><path d="M 30 -80 Q 75 -130 120 -80" fill="#6E3B2E" stroke="' + C.ink + '" stroke-width="4"/>' +
      '<circle cx="75" cy="0" r="30" fill="none" stroke="' + C.ink + '" stroke-width="6"/><line x1="45" y1="0" x2="105" y2="0" stroke="' + C.ink + '" stroke-width="3"/><line x1="75" y1="-30" x2="75" y2="30" stroke="' + C.ink + '" stroke-width="3"/></g>';
  }
  function barca(x, y, s) {
    return '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')"><path d="M -90 0 Q 0 40 90 0 L 70 -20 L -70 -20 Z" fill="#7A5A3E" stroke="' + C.ink + '" stroke-width="4"/><line x1="20" y1="-20" x2="-40" y2="-90" stroke="' + C.ink + '" stroke-width="4"/><circle cx="10" cy="-50" r="12" fill="' + C.ink + '"/><line x1="10" y1="-38" x2="10" y2="-20" stroke="' + C.ink + '" stroke-width="7"/></g>';
  }

  // ---------- 5 · PRIMA: i prati di Castello ----------
  QN.scene.campi = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="#DDE7EC"/>';
    o += castello(820, 400, 0.85, "#D9CDB8", "#B9AA90");
    o += '<path d="M 0 430 Q 490 400 980 440 L 980 560 Q 490 520 0 560 Z" fill="' + FIUME + '"/>';
    o += '<rect y="560" width="' + CW + '" height="340" fill="' + PRATO + '"/>';
    for (var i = 0; i < 30; i++) { var x = (i * 97) % 960 + 10, y = 600 + (i * 53) % 280; o += '<path d="M ' + x + ' ' + y + ' q 6 -18 12 0" fill="none" stroke="' + PRATO2 + '" stroke-width="4"/>'; }
    var cl = P(t, A.calesse - 0.4, 3.0);
    if (cl > 0) o += calesse(lerp(-260, 420, eo(cl)), 760, 1.0);
    var bk = P(t, A.barca - 0.4, 3.0);
    if (bk > 0) o += barca(lerp(-100, 380, eo(bk)), 500, 0.9);
    var a1 = 1 - P(t, A.chiamavano - 0.4, 0.3);
    if (a1 > 0) o += '<g opacity="' + a1 + '">' + popG(t, A.campi - 0.2, 400, 180, tag("SOLO CAMPI LUNGO IL FIUME", C.card, C.tree2, 48, 20, -2), 0.35) + '</g>';
    o += popG(t, A.prati2 - 0.2, 400, 180, tag("I PRATI DI CASTELLO", C.card, AZZ2, 60, 24, -3), 0.35);
    o += popG(t, A.accanto - 0.2, 400, 280, T(0, 0, "accanto al castello", { f: "Ser", size: 50, anchor: "middle", fill: C.qd }), 0.35);
    o += popG(t, A.gita - 0.3, 600, 860, T(0, 0, "per una gita", { f: "Ser", size: 48, anchor: "middle", fill: "#3F5A2A" }), 0.35);
    return o;
  };

  // ---------- 6 · OGGI: il nome si accorcia ----------
  QN.scene.oggi = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="#E9E0CF"/>';
    for (var r = 0; r < 18; r++) for (var c = 0; c < 9; c++) o += '<rect x="' + (c * 120 - (r % 2) * 60) + '" y="' + (r * 50) + '" width="116" height="46" fill="#D9B89A" opacity=".55"/>';
    var ac = eo(P(t, A.accorciato - 0.1, 0.7));
    var w = lerp(820, 440, ac);
    o += '<g transform="translate(490,450)"><rect x="' + (-w / 2) + '" y="-110" width="' + w + '" height="220" rx="6" fill="' + MARMO + '" stroke="' + C.ink + '" stroke-width="6"/>';
    o += '<rect x="' + (-w / 2 + 16) + '" y="-94" width="' + (w - 32) + '" height="188" fill="none" stroke="' + MARMO2 + '" stroke-width="4"/>';
    o += T(lerp(-170, 0, ac), 38, "PRATI", { f: "Ser", size: 110, anchor: "middle", fill: "#3A3A3A", ls: 6 });
    o += '<g opacity="' + (1 - ac) + '">' + T(160, 38, "DI CASTELLO", { f: "Ser", size: 70, anchor: "middle", fill: "#3A3A3A", ls: 2 }) + '</g>';
    o += '</g>';
    o += popG(t, A.rimasto - 0.2, 490, 720, T(0, 0, "ed è rimasto Prati", { f: "Ser", size: 58, anchor: "middle", fill: C.qd }), 0.35);
    return o;
  };

  // ---------- 7 · RISPOSTA ----------
  QN.scene.risposta = function (t) {
    var o = '<rect width="' + CW + '" height="430" fill="#D9D2C2"/>' + QN.retino(CW, 430, 0.05);
    o += scudo(260, 220, 0.6, 1, 1) + castello(700, 390, 0.95, "#D9CDB8", "#B9AA90");
    o += '<rect y="430" width="' + CW + '" height="470" fill="' + C.card + '" opacity=".97"/><line x1="0" y1="430" x2="' + CW + '" y2="430" stroke="' + C.ink + '" stroke-width="5"/>';
    o += popG(t, A.risp - 0.05, 490, 545, QN.marchio(0, 0, 100, { anchor: "middle", maxW: 880 }), 0.35);
    var p1 = 1 - P(t, A.nome2 - 0.6, 0.3);
    if (p1 > 0) o += '<g opacity="' + p1 + '">' +
      popG(t, A.ufficiale - 0.3, 490, 670, tag("NESSUNA SPIEGAZIONE UFFICIALE", C.card, C.ink, 44, 18, -2), 0.35) +
      popG(t, A.forse - 0.2, 490, 790, T(0, 0, "forse perché è vicino", { f: "Ser", size: 54, anchor: "middle", fill: C.qd }), 0.35) + '</g>';
    o += popG(t, A.nome2 - 0.3, 490, 690, tag("STA NEL NOME", C.card, AZZ2, 60, 24, -2), 0.35);
    o += popG(t, A.vuol - 0.2, 490, 810, T(0, 0, "Prati = prati di Castello", { f: "Ser", size: 56, anchor: "middle", fill: C.qd }), 0.35);
    return o;
  };
})();
