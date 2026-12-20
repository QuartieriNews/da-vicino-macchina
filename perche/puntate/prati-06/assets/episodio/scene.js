/* ==========================================================================
   "Perché le battaglie?" n.6 · PRATI (zona vicina: Della Vittoria)
   Cartolina 980 × 900 px, t = secondi del video.
   ========================================================================== */
(function () {
  "use strict";
  var C = QN.C, A = QN.A, CW = QN.CW, CH = QN.CH;
  var clamp = QN.clamp, lerp = QN.lerp, P = QN.P, eo = QN.eo;
  var T = QN.T, G = QN.G, popT = QN.popT, popG = QN.popG, tag = QN.tag;

  QN.periodo = function (t) {
    if (t >= A.torniamo && t < A.y1911 - 0.3) return { testo: "PRIMA", colore: C.qd };
    if (t >= A.y1911 - 0.3 && t < A.dett) return { testo: "1911", colore: C.qd };
    if (t >= A.dett && t < A.y1935 - 0.3) return { testo: "1921", colore: C.qd };
    if (t >= A.y1935 - 0.3 && t < A.fino) return { testo: "1935", colore: C.qd };
    return { testo: "OGGI", colore: C.tree2 };
  };

  var MARMO = "#F1EEE6", MARMO2 = "#D8D3C6", CIELO = "#DCE8EE", ERBA = "#C9C08A", VERDE = "#4F7F38", ROSSO = C.acc, MONTE = "#9AA08A";

  function targa(x, y, testo, w, rot) {
    w = w || 520;
    return '<g transform="translate(' + x + ',' + y + ') rotate(' + (rot || 0) + ')"><rect x="' + (-w / 2) + '" y="-60" width="' + w + '" height="120" rx="6" fill="' + MARMO + '" stroke="' + C.ink + '" stroke-width="5"/>' +
      '<rect x="' + (-w / 2 + 14) + '" y="-46" width="' + (w - 28) + '" height="92" fill="none" stroke="' + MARMO2 + '" stroke-width="4"/>' +
      T(0, 18, testo, { f: "Ser", size: 50, anchor: "middle", fill: "#3A3A3A", ls: 3 }) + '</g>';
  }
  function soldato(x, y, s) {
    return '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')"><circle cx="0" cy="-62" r="11" fill="#F2D6B3" stroke="' + C.ink + '" stroke-width="2"/><rect x="-12" y="-78" width="24" height="9" fill="#4A5A3A"/><rect x="-14" y="-50" width="28" height="40" rx="5" fill="#5E6B4A" stroke="' + C.ink + '" stroke-width="2"/><line x1="-6" y1="-10" x2="-6" y2="14" stroke="' + C.ink + '" stroke-width="5"/><line x1="6" y1="-10" x2="6" y2="14" stroke="' + C.ink + '" stroke-width="5"/><line x1="16" y1="-70" x2="16" y2="-14" stroke="#6B4A32" stroke-width="3"/></g>';
  }
  function padiglione(x, y, w, h, col) {
    var o = '<rect x="' + (x - w / 2) + '" y="' + (y - h) + '" width="' + w + '" height="' + h + '" fill="' + col + '" stroke="' + C.ink + '" stroke-width="4"/>';
    o += '<path d="M ' + (x - w * 0.28) + ' ' + (y - h) + ' Q ' + x + ' ' + (y - h - w * 0.45) + ' ' + (x + w * 0.28) + ' ' + (y - h) + ' Z" fill="' + col + '" stroke="' + C.ink + '" stroke-width="4"/>';
    for (var k = -1; k <= 1; k++) o += '<rect x="' + (x + k * w * 0.28 - 10) + '" y="' + (y - h * 0.7) + '" width="20" height="' + (h * 0.7) + '" fill="#E8E1D2" stroke="' + C.ink + '" stroke-width="2"/>';
    o += '<line x1="' + x + '" y1="' + (y - h - w * 0.34) + '" x2="' + x + '" y2="' + (y - h - w * 0.34 - 50) + '" stroke="' + C.ink + '" stroke-width="3"/><path d="M ' + x + ' ' + (y - h - w * 0.34 - 50) + ' l 34 8 l -34 8 Z" fill="' + ROSSO + '" stroke="' + C.ink + '" stroke-width="2"/>';
    return o;
  }

  // ---------- 1 · GANCIO: le targhe che cadono ----------
  QN.scene.gancio = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="#E9E0CF"/>';
    for (var r = 0; r < 18; r++) for (var c = 0; c < 9; c++) o += '<rect x="' + (c * 120 - (r % 2) * 60) + '" y="' + (r * 50) + '" width="116" height="46" fill="#D9B89A" opacity=".45"/>';
    var nomi = ["VIA SABOTINO", "VIA MONTE NERO", "VIA PODGORA"];
    for (var i = 0; i < 3; i++) {
      var p = P(t, A.strade1 - 0.4 + i * 0.4, 0.5);
      if (p <= 0) continue;
      var y = lerp(-120, 450 + i * 150, eo(p)) + Math.sin(P(t, A.strade1 + i * 0.4, 0.5) * Math.PI) * -12;
      o += targa(i % 2 ? 560 : 420, y, nomi[i], 520, i % 2 ? 3 : -3);
    }
    var l1 = popT(t, -1, 0.35), l2 = popT(t, A.strade1 - 0.4, 0.35), l3 = popT(t, A.battaglie - 0.6, 0.35);
    var th = lerp(lerp(118, 200, eo(P(t, A.strade1 - 0.45, 0.3))), 300, eo(P(t, A.battaglie - 0.65, 0.3)));
    o += '<g transform="translate(40,40) rotate(-2)">' +
      '<rect width="900" height="' + th + '" rx="26" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5" opacity="' + l1.o + '"/>' +
      G(T(36, 88, "PERCHÉ ACCANTO A PRATI", { size: 60 }), "", l1.o) +
      G(T(36, 172, "LE STRADE PORTANO", { size: 60, fill: VERDE }), "", l2.o) +
      G(T(36, 268, 'nomi di battaglie<tspan fill="' + C.acc + '">?</tspan>', { f: "Ser", size: 64, fill: C.ink }), "", l3.o) + "</g>";
    return o;
  };

  // ---------- 2 · LUOGO: Della Vittoria, i monti e i fiumi del fronte ----------
  QN.scene.luogo = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + CIELO + '"/>';
    var mn = eo(P(t, A.monti - 0.3, 0.6));
    if (mn > 0) {
      o += '<g opacity="' + mn + '"><path d="M -20 760 L 160 470 L 300 640 L 470 400 L 640 620 L 800 450 L 1000 760 Z" fill="' + MONTE + '" stroke="' + C.ink + '" stroke-width="5"/>';
      o += '<path d="M 470 400 L 430 465 L 470 450 L 510 465 Z M 160 470 L 130 520 L 165 505 L 195 520 Z M 800 450 L 770 500 L 800 490 L 830 500 Z" fill="#fff"/>';
      [[160, 470], [470, 400], [800, 450]].forEach(function (pt) { o += '<line x1="' + pt[0] + '" y1="' + pt[1] + '" x2="' + pt[0] + '" y2="' + (pt[1] - 60) + '" stroke="' + C.ink + '" stroke-width="3"/><path d="M ' + pt[0] + ' ' + (pt[1] - 60) + ' l 30 8 l -30 8 Z" fill="' + ROSSO + '"/>'; });
      o += '</g>';
    }
    var fm = eo(P(t, A.fiumi - 0.3, 0.8));
    if (fm > 0) o += '<rect y="760" width="' + CW + '" height="140" fill="' + ERBA + '"/><path d="M -20 840 Q 240 790 490 840 Q 740 890 1000 830" fill="none" stroke="#5E8AA0" stroke-width="' + (26 * fm) + '" stroke-linecap="round"/>';
    var a1 = 1 - P(t, A.sabotino - 0.5, 0.3);
    if (a1 > 0) o += '<g opacity="' + a1 + '">' + popG(t, A.vittoria1 - 0.3, 490, 300, tag("QUARTIERE DELLA VITTORIA", C.card, VERDE, 50, 24, -2), 0.35) + '<g opacity="' + eo(P(t, A.vittoria1 + 0.4, 0.4)) + '">' + T(490, 400, "a due passi da Prati", { f: "Ser", size: 50, anchor: "middle", fill: C.qd }) + '</g></g>';
    var tg = 1 - P(t, A.guerra1 + 0.6, 0.4) * 0;
    o += popG(t, A.sabotino - 0.3, 300, 130, targa(0, 0, "VIA SABOTINO", 430, -2), 0.35);
    o += popG(t, A.monte - 0.3, 690, 230, targa(0, 0, "VIA MONTE NERO", 460, 2), 0.35);
    o += popG(t, A.guerra1 - 0.3, 490, 360, tag("PRIMA GUERRA MONDIALE", C.card, ROSSO, 48, 22, -2), 0.35);
    return o;
  };

  // ---------- 3 · LA PIAZZA D'ARMI, poi l'Esposizione del 1911 ----------
  QN.scene.storia = function (t) {
    var o = QN.sfondoEpoca(t, false);
    o += '<rect y="560" width="' + CW + '" height="340" fill="' + ERBA + '" opacity=".85"/><line x1="0" y1="560" x2="' + CW + '" y2="560" stroke="' + C.ink + '" stroke-width="3"/>';
    var ex = P(t, A.y1911 - 0.4, 0.4);
    if (ex < 1) {
      var g = '<g opacity="' + (1 - ex) + '">';
      for (var r = 0; r < 3; r++) for (var c = 0; c < 8; c++) {
        var sp = P(t, A.spianata - 0.2 + r * 0.2, 0.4);
        if (sp <= 0) continue;
        var mx = (t * 30) % 60;
        g += '<g opacity="' + sp + '">' + soldato(140 + c * 95 + mx * (A.esercitazioni <= t ? 1 : 0), 680 + r * 70, 0.9) + '</g>';
      }
      g += '</g>';
      o += g;
      o += '<g opacity="' + (1 - ex) + '">' + popG(t, A.armi - 0.3, 490, 420, tag("PIAZZA D'ARMI", C.card, C.ink, 60, 26, -3), 0.35) + '</g>';
      o += '<g opacity="' + (1 - ex) + '">' + QN.timbroSbatte(t, A.torniamo + 0.3, "FINE", "", "'800", C.qd) + '</g>';
    }
    if (ex > 0) {
      var pv = [[200, 640, 220, 170, "#F4EFE3"], [490, 620, 260, 210, "#EDE4D0"], [780, 640, 220, 170, "#F4EFE3"]];
      for (var k = 0; k < 3; k++) { var pp = popT(t, A.padiglioni - 0.4 + k * 0.2, 0.45); if (pp.o > 0) o += '<g opacity="' + pp.o + '" transform="translate(' + pv[k][0] + ',' + pv[k][1] + ') scale(' + pp.s + ') translate(' + (-pv[k][0]) + ',' + (-pv[k][1]) + ')">' + padiglione(pv[k][0], pv[k][1], pv[k][2], pv[k][3], pv[k][4]) + '</g>'; }
      for (var h = 0; h < 6; h++) { var hc = popT(t, A["case"] - 0.3 + h * 0.08, 0.35); if (hc.o > 0) o += '<g opacity="' + hc.o + '"><rect x="' + (40 + h * 160) + '" y="' + 770 + '" width="90" height="70" fill="#E8B27A" stroke="' + C.ink + '" stroke-width="3"/><path d="M ' + (34 + h * 160) + ' 770 L ' + (85 + h * 160) + ' 735 L ' + (136 + h * 160) + ' 770 Z" fill="#B5583E" stroke="' + C.ink + '" stroke-width="3"/></g>'; }
      o += popG(t, A.cinquant - 0.3, 430, 190, tag("50 ANNI DI ITALIA UNITA", C.card, VERDE, 44, 24, -2), 0.35);
      o += popG(t, A.padiglioni - 0.2, 250, 290, T(0, 0, "l'Esposizione", { f: "Ser", size: 52, anchor: "middle", fill: C.qd }), 0.35);
      o += QN.timbroSbatte(t, A.y1911 - 0.1, "", "", "1911", C.qd);
    }
    return o;
  };

  // ---------- 4 · IL DETTAGLIO: si chiamava Milvio ----------
  function ponte(x, y, s) {
    var o = '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')"><rect x="-260" y="-40" width="520" height="40" fill="#D9CDB8" stroke="' + C.ink + '" stroke-width="4"/>';
    for (var k = -2; k <= 2; k++) o += '<path d="M ' + (k * 100 - 40) + ' 0 Q ' + (k * 100) + ' -36 ' + (k * 100 + 40) + ' 0 Z" fill="#7FA3B6" stroke="' + C.ink + '" stroke-width="3"/>';
    o += '<rect x="-40" y="-120" width="80" height="80" fill="#D9CDB8" stroke="' + C.ink + '" stroke-width="4"/><path d="M -50 -120 L 0 -150 L 50 -120 Z" fill="#B5583E" stroke="' + C.ink + '" stroke-width="3"/>';
    return o + '<rect x="-300" y="0" width="600" height="40" fill="#7FA3B6"/></g>';
  }
  QN.scene.dettaglio = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.past + '"/>' + QN.retino(CW, CH, 0.06);
    var a1 = 1 - P(t, A.istituito - 0.4, 0.3);
    if (a1 > 0) o += '<g opacity="' + a1 + '">' + popG(t, A.dett + 0.05, 490, 450, tag("IL DETTAGLIO", C.card, C.acc, 64, 28, -4), 0.35) + '</g>';
    var cs = popT(t, A.istituito - 0.3, 0.45);
    if (cs.o > 0) {
      var fl = eo(P(t, A.y1935 - 0.4, 0.6));
      var sy = Math.abs(Math.cos(fl * Math.PI));
      var testo = fl < 0.5 ? "QUARTIERE MILVIO" : "DELLA VITTORIA";
      o += '<g opacity="' + cs.o + '" transform="translate(490,330) scale(' + cs.s + ',' + (cs.s * Math.max(0.02, sy)) + ')"><rect x="-360" y="-90" width="720" height="180" rx="10" fill="' + (fl < 0.5 ? "#F4EFE3" : "#EAF1E3") + '" stroke="' + C.ink + '" stroke-width="6"/>' +
        '<rect x="-340" y="-70" width="680" height="140" fill="none" stroke="' + (fl < 0.5 ? MARMO2 : VERDE) + '" stroke-width="4"/>' +
        T(0, 24, testo, { size: 76, anchor: "middle", fill: fl < 0.5 ? "#3A3A3A" : VERDE, weight: 700, ls: 3 }) + '</g>';
      o += '<line x1="490" y1="420" x2="490" y2="560" stroke="' + C.ink + '" stroke-width="10" opacity="' + cs.o + '"/>';
    }
    var pn = popT(t, A.ponte - 0.3, 0.45);
    var pf = 1 - P(t, A.y1935 - 0.6, 0.3);
    if (pn.o > 0 && pf > 0) o += '<g opacity="' + Math.min(pn.o, pf) + '">' + ponte(490, 760, 1.0 * pn.s) + T(490, 860, "come il ponte Milvio", { f: "Ser", size: 46, anchor: "middle", fill: C.ink }) + '</g>';
    var t1 = 1 - P(t, A.y1935 - 0.4, 0.3);
    if (t1 > 0) o += '<g opacity="' + t1 + '">' + QN.timbroSbatte(t, A.y1921 - 0.1, "", "", "1921", C.qd, 830, 150) + '</g>';
    o += QN.timbroSbatte(t, A.y1935 - 0.1, "", "", "1935", VERDE, 830, 150);
    return o;
  };

  // ---------- 5 · OGGI: piazza Mazzini e le strade a raggiera ----------
  QN.scene.oggi = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="#EEF0E2"/>' + QN.retino(CW, CH, 0.04);
    var cx = 490, cy = 470, rg = eo(P(t, A.raggiera - 0.6, 1.0));
    for (var k = 0; k < 8; k++) {
      var a = k / 8 * Math.PI * 2 + 0.2, L = lerp(140, 520, Math.max(rg, 0.25));
      o += '<line x1="' + (cx + Math.cos(a) * 120) + '" y1="' + (cy + Math.sin(a) * 120) + '" x2="' + (cx + Math.cos(a) * L) + '" y2="' + (cy + Math.sin(a) * L) + '" stroke="#C9C3B6" stroke-width="44" stroke-linecap="round"/>';
      var fr = popT(t, A.fronte2 - 0.3 + k * 0.06, 0.35);
      if (fr.o > 0) { var fx = cx + Math.cos(a) * 330, fy = cy + Math.sin(a) * 330; o += '<g opacity="' + fr.o + '" transform="translate(' + fx + ',' + fy + ') scale(' + fr.s + ')"><path d="M -26 16 L 0 -24 L 26 16 Z" fill="' + MONTE + '" stroke="' + C.ink + '" stroke-width="3"/><line x1="0" y1="-24" x2="0" y2="-56" stroke="' + C.ink + '" stroke-width="3"/><path d="M 0 -56 l 22 6 l -22 6 Z" fill="' + ROSSO + '"/></g>'; }
    }
    o += '<circle cx="' + cx + '" cy="' + cy + '" r="120" fill="#A9C47E" stroke="' + C.ink + '" stroke-width="5"/><circle cx="' + cx + '" cy="' + cy + '" r="40" fill="#9EC3D6" stroke="' + C.ink + '" stroke-width="4"/>';
    o += popG(t, A.mazzini2 - 0.3, 490, 100, tag("PIAZZA MAZZINI", C.card, C.ink, 56, 24, -2), 0.35);
    var r1 = 1 - P(t, A.fronte2 - 0.5, 0.3);
    var bx = eo(P(t, A.raggiera - 0.4, 0.3));
    if (bx > 0) o += '<rect x="170" y="800" width="640" height="76" rx="18" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="4" opacity="' + bx + '"/>';
    if (r1 > 0) o += '<g opacity="' + r1 + '">' + popG(t, A.raggiera - 0.3, 490, 850, T(0, 0, "strade a raggiera", { f: "Ser", size: 52, anchor: "middle", fill: C.ink }), 0.35) + '</g>';
    o += popG(t, A.fronte2 - 0.3, 490, 850, T(0, 0, "con i luoghi del fronte", { f: "Ser", size: 52, anchor: "middle", fill: ROSSO }), 0.35);
    return o;
  };

  // ---------- 6 · RISPOSTA ----------
  QN.scene.risposta = function (t) {
    var o = '<rect width="' + CW + '" height="430" fill="#E9E0CF"/>';
    for (var r = 0; r < 9; r++) for (var c = 0; c < 9; c++) o += '<rect x="' + (c * 120 - (r % 2) * 60) + '" y="' + (r * 50) + '" width="116" height="46" fill="#D9B89A" opacity=".45"/>';
    o += targa(260, 150, "VIA SABOTINO", 420, -3) + targa(720, 290, "VIA MONTE NERO", 450, 2);
    o += '<rect y="430" width="' + CW + '" height="470" fill="' + C.card + '" opacity=".97"/><line x1="0" y1="430" x2="' + CW + '" y2="430" stroke="' + C.ink + '" stroke-width="5"/>';
    o += popG(t, A.risp - 0.05, 490, 545, QN.marchio(0, 0, 100, { anchor: "middle", maxW: 880 }), 0.35);
    o += popG(t, A.campo - 0.4, 490, 665, tag("SUL VECCHIO CAMPO DEI SOLDATI", C.card, C.ink, 42, 30, -2), 0.35);
    o += popG(t, A.vinta - 0.4, 490, 770, T(0, 0, "il ricordo della guerra vinta", { f: "Ser", size: 48, anchor: "middle", fill: VERDE }), 0.35);
    o += popG(t, A.nomi2 - 0.3, 490, 852, T(0, 0, "nelle strade e nel quartiere", { f: "Ser", size: 48, anchor: "middle", fill: C.qd }), 0.35);
    return o;
  };
})();
