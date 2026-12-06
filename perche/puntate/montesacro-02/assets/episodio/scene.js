/* ==========================================================================
   "Perché senza tram?" n.2 · MONTESACRO — il Viadotto dei Presidenti
   Cartolina 980 × 900 px, t = secondi del video.
   ========================================================================== */
(function () {
  "use strict";
  var C = QN.C, A = QN.A, CW = QN.CW, CH = QN.CH;
  var clamp = QN.clamp, lerp = QN.lerp, P = QN.P, eo = QN.eo, eio = QN.eio;
  var T = QN.T, G = QN.G, popT = QN.popT, popG = QN.popG, tag = QN.tag;

  QN.periodo = function (t) {
    if (t >= A.torniamo && t < A.dett) return { testo: "ANNI '90", colore: C.qd };
    if (t >= A.dett && t < A.fino) return { testo: "2013", colore: C.qd };
    return { testo: "OGGI", colore: C.tree2 };
  };

  var SKY = "#E2EAEE", CEM = "#C9C4BA", CEM2 = "#B3AEA4", ASF = "#8F8B86", PAL = "#D8C9AE", PAL2 = "#C7B596";
  var SEP = "#B9A684", SEP2 = "#9E8A68", SEPSKY = "#EADFC8";
  var BICI = "#4F7F5B", PISTA = "#C4553A", PEDON = "#DCD3C2";

  function h(i) { var x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); }

  // ---------- il viadotto visto dal centro della corsia (prospettiva) ----------
  var VX = 490, VY = 470, HN = 440, HF = 44;
  function px(u, f) { return VX + u * lerp(HF, HN, f); }
  function py(f) { return lerp(VY, CH, f); }
  function quad(u1, u2, f1, f2, fill, extra) {
    return '<path d="M ' + px(u1, f1) + ' ' + py(f1) + ' L ' + px(u2, f1) + ' ' + py(f1) + ' L ' + px(u2, f2) + ' ' + py(f2) + ' L ' + px(u1, f2) + ' ' + py(f2) + ' Z" fill="' + fill + '"' + (extra || "") + '/>';
  }
  function bici(x, y, s, col) {
    col = col || C.ink;
    return '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')" fill="none" stroke="' + col + '" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"><circle cx="-34" cy="0" r="22"/><circle cx="34" cy="0" r="22"/><path d="M -34 0 L -10 -36 L 22 -36 L 34 0 M -10 -36 L 4 0 L 22 -36 M -16 -48 L -2 -48 M 22 -36 L 18 -50 L 30 -52"/></g>';
  }
  function corridore(x, y, s, col, ph) {
    col = col || C.ink; var a = Math.sin(ph) * 26;
    return '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')" stroke="' + col + '" stroke-width="9" stroke-linecap="round" fill="none"><circle cx="0" cy="-92" r="13" fill="' + col + '" stroke="none"/><path d="M 0 -76 L -4 -34"/><path d="M -4 -34 L ' + (-14 + a * 0.4) + ' -8 L ' + (-10 + a) + ' 18"/><path d="M -4 -34 L ' + (12 - a * 0.4) + ' -10 L ' + (6 - a) + ' 16"/><path d="M -2 -66 L ' + (-20 - a * 0.5) + ' -48"/><path d="M -2 -66 L ' + (18 + a * 0.5) + ' -52"/></g>';
  }
  function tram(x, y, s, o) {
    o = o || {};
    var col = o.col || "#C9A14A", lin = o.dash ? ' stroke-dasharray="14 10"' : "";
    var r = '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')" opacity="' + (o.op === undefined ? 1 : o.op) + '">';
    r += '<line x1="0" y1="-190" x2="-40" y2="-250" stroke="' + C.ink + '" stroke-width="6"/><line x1="-60" y1="-250" x2="20" y2="-250" stroke="' + C.ink + '" stroke-width="6"/>';
    r += '<rect x="-110" y="-190" width="220" height="200" rx="34" fill="' + (o.dash ? "none" : col) + '" stroke="' + C.ink + '" stroke-width="6"' + lin + '/>';
    r += '<rect x="-84" y="-160" width="168" height="80" rx="12" fill="' + (o.dash ? "none" : "#EEF3F4") + '" stroke="' + C.ink + '" stroke-width="5"' + lin + '/>';
    r += '<circle cx="-62" cy="-30" r="12" fill="' + (o.dash ? "none" : "#FFF3C4") + '" stroke="' + C.ink + '" stroke-width="4"/><circle cx="62" cy="-30" r="12" fill="' + (o.dash ? "none" : "#FFF3C4") + '" stroke="' + C.ink + '" stroke-width="4"/>';
    return r + '</g>';
  }
  function erbacce(f, u, k, i) {
    var x = px(u, f), y = py(f), s = lerp(0.25, 1.2, f) * k;
    return '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')"><path d="M 0 0 Q -10 -40 -26 -58 M 0 0 Q 2 -50 8 -70 M 0 0 Q 12 -36 30 -50" fill="none" stroke="' + (i % 2 ? C.tree2 : C.tree) + '" stroke-width="7" stroke-linecap="round"/></g>';
  }
  function sacco(f, u, k) {
    var x = px(u, f), y = py(f), s = lerp(0.25, 1.1, f) * k;
    return '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')"><path d="M -26 0 Q -32 -40 -6 -48 L 0 -60 L 6 -48 Q 32 -40 26 0 Z" fill="#4A4A50" stroke="' + C.ink + '" stroke-width="4"/></g>';
  }

  // o.epoca: seppia · o.centro: "vuota" | "erba" | "nuova" · o.auto: auto in movimento
  function viadotto(t, o) {
    o = o || {};
    var ep = !!o.epoca;
    var s = '<rect width="' + CW + '" height="' + CH + '" fill="' + (ep ? SEPSKY : SKY) + '"/>';
    // palazzine all'orizzonte
    for (var i = 0; i < 14; i++) {
      var bx = -20 + i * 74 + h(i) * 20, bw = 60 + h(i + 3) * 30, bh = 60 + h(i + 7) * 110;
      s += '<rect x="' + bx + '" y="' + (VY - bh) + '" width="' + bw + '" height="' + bh + '" fill="' + (ep ? SEP : (i % 2 ? PAL : PAL2)) + '" stroke="' + C.ink + '" stroke-opacity=".35" stroke-width="2"/>';
      for (var r = 0; r < Math.floor(bh / 34); r++) s += '<rect x="' + (bx + 10) + '" y="' + (VY - bh + 12 + r * 34) + '" width="' + (bw - 20) + '" height="8" fill="' + C.ink + '" opacity=".18"/>';
    }
    // chiome sotto il viadotto, ai lati
    s += '<rect y="' + VY + '" width="' + CW + '" height="' + (CH - VY) + '" fill="' + (ep ? "#C8B892" : "#B9C9A0") + '"/>';
    for (i = 0; i < 9; i++) {
      var lx = h(i + 20) * 160 - 20, ly = 560 + i * 45, rx2 = CW - h(i + 40) * 160 + 20;
      s += QN.albero(lx, ly, 50, 0.7 + h(i) * 0.6) + QN.albero(rx2, ly + 20, 50, 0.7 + h(i + 9) * 0.6);
    }
    // impalcato
    s += quad(-1.08, 1.08, 0, 1, ep ? SEP2 : CEM2);
    s += quad(-1, 1, 0, 1, ep ? SEP : ASF);
    // corsia centrale
    var cen = o.centro || "vuota";
    if (cen === "nuova") {
      s += quad(-0.28, -0.06, 0, 1, BICI) + quad(-0.06, 0.08, 0, 1, PEDON) + quad(0.08, 0.28, 0, 1, PISTA);
      for (var k = 0; k < 3; k++) { var uu = 0.13 + k * 0.05; s += '<line x1="' + px(uu, 0) + '" y1="' + py(0) + '" x2="' + px(uu, 1) + '" y2="' + py(1) + '" stroke="#FBF7EE" stroke-width="3" opacity=".8"/>'; }
      // segnaletica bici
      [0.45, 0.8].forEach(function (f) { s += bici(px(-0.17, f), py(f) - 4, lerp(0.25, 0.75, f), "#FBF7EE"); });
    } else {
      s += quad(-0.28, 0.28, 0, 1, ep ? "#A8946E" : CEM);
    }
    // muretti di separazione
    s += quad(-0.31, -0.28, 0, 1, ep ? "#E0D3B8" : "#ECE7DD", ' stroke="' + C.ink + '" stroke-width="2"') + quad(0.28, 0.31, 0, 1, ep ? "#E0D3B8" : "#ECE7DD", ' stroke="' + C.ink + '" stroke-width="2"');
    // linee delle corsie auto
    for (var m = 0; m < 7; m++) {
      var ff = ((m / 7 + t * 0.09) % 1), f1 = ff * ff, f2 = Math.min(1, (ff + 0.05) * (ff + 0.05));
      [-0.66, 0.66].forEach(function (u) { s += '<path d="M ' + px(u - 0.01, f1) + ' ' + py(f1) + ' L ' + px(u + 0.01, f1) + ' ' + py(f1) + ' L ' + px(u + 0.01, f2) + ' ' + py(f2) + ' L ' + px(u - 0.01, f2) + ' ' + py(f2) + ' Z" fill="' + C.line + '"/>'; });
    }
    // parapetti
    s += '<line x1="' + px(-1.08, 0) + '" y1="' + (py(0) - 6) + '" x2="' + px(-1.08, 1) + '" y2="' + (py(1) - 50) + '" stroke="' + C.ink + '" stroke-width="5"/><line x1="' + px(1.08, 0) + '" y1="' + (py(0) - 6) + '" x2="' + px(1.08, 1) + '" y2="' + (py(1) - 50) + '" stroke="' + C.ink + '" stroke-width="5"/>';
    // auto
    if (o.auto) {
      for (var c = 0; c < 4; c++) {
        var side = c % 2 ? 1 : -1, ph = (t * 0.16 + c * 0.27) % 1, fz = side < 0 ? ph * ph : (1 - ph) * (1 - ph);
        var au = side * (0.5 + 0.2 * (c > 1 ? 1 : 0));
        s += QN.auto(px(au, fz), py(fz), lerp(0.18, 1.3, fz), c % 3 ? "#5B6B7A" : "#7A4E4E", 0);
      }
    }
    return s;
  }

  // ---------- 1 · GANCIO ----------
  QN.scene.gancio = function (t) {
    var o = viadotto(t, { auto: true });
    var q = popT(t, A.tram1 + 0.2, 0.4);
    if (q.o > 0) o += '<g opacity="' + q.o + '" transform="translate(' + VX + ',640) scale(' + q.s + ')"><circle r="54" fill="' + C.card + '" stroke="' + C.acc + '" stroke-width="7"/>' + T(0, 24, "?", { size: 76, anchor: "middle", fill: C.acc }) + '</g>';
    var l1 = popT(t, -1, 0.35), l2 = popT(t, A.viadotto - 0.12, 0.35), l3 = popT(t, A.tram1 - 0.25, 0.4);
    var th = lerp(lerp(118, 200, eo(P(t, A.viadotto - 0.16, 0.3))), 300, eo(P(t, A.tram1 - 0.28, 0.3)));
    o += '<g transform="translate(40,40) rotate(-2)">' +
      '<rect width="900" height="' + th + '" rx="26" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5" opacity="' + l1.o + '"/>' +
      G(T(36, 88, "PERCHÉ A MONTESACRO", { size: 64 }), "", l1.o) +
      G(T(36, 172, "SUL VIADOTTO DEI PRESIDENTI", { size: 60 }), "", l2.o) +
      G(T(36, 268, 'il tram non è mai passato<tspan fill="' + C.acc + '">?</tspan>', { f: "Ser", size: 80, fill: C.q }), "", l3.o) + "</g>";
    return o;
  };

  // ---------- 2 · LUOGO: i quartieri, i due viadotti, la corsia vuota ----------
  var BANDA = "M 80 720 C 260 700 330 560 470 470 C 610 380 700 330 910 200";
  QN.scene.luogo = function (t) {
    var cut = A.auto - 0.35;
    var o = "";
    var fa = 1 - P(t, cut, 0.35);
    if (fa > 0) {
      var a = '<rect width="' + CW + '" height="' + CH + '" fill="#EEF0E2"/>';
      for (var i = 0; i < 16; i++) { var bx = 40 + (i % 4) * 240 + h(i) * 60, by = 60 + Math.floor(i / 4) * 210 + h(i + 5) * 50; a += '<rect x="' + bx + '" y="' + by + '" width="' + (90 + h(i + 2) * 60) + '" height="' + (60 + h(i + 9) * 50) + '" rx="8" fill="#DCDDC8"/>'; }
      var dr = eo(P(t, A.viadotti - 0.3, 1.0));
      a += '<path d="' + BANDA + '" fill="none" stroke="' + C.ink + '" stroke-width="86" stroke-linecap="round" stroke-dasharray="1400" stroke-dashoffset="' + 1400 * (1 - dr) + '" opacity=".85"/>';
      a += '<path d="' + BANDA + '" fill="none" stroke="' + CEM2 + '" stroke-width="72" stroke-linecap="round" stroke-dasharray="1400" stroke-dashoffset="' + 1400 * (1 - dr) + '"/>';
      a += '<path d="' + BANDA + '" fill="none" stroke="' + C.ql + '" stroke-width="22" stroke-dasharray="1400" stroke-dashoffset="' + 1400 * (1 - dr) + '"/>';
      a += popG(t, A.talenti - 0.1, 740, 600, tag("TALENTI", C.card, C.q, 46, 20, 3), 0.35);
      a += popG(t, A.tufello - 0.1, 250, 860 - 40, tag("TUFELLO", C.card, C.q, 46, 20, -3), 0.35);
      a += popG(t, A.vigne - 0.1, 620, 140, tag("VIGNE NUOVE", C.card, C.q, 46, 20, -2), 0.35);
      a += popG(t, A.serpentara - 0.1, 230, 360, tag("SERPENTARA", C.card, C.q, 46, 20, 3), 0.35);
      a += popG(t, A.gronchi - 0.15, 330, 560, tag("VIADOTTO GRONCHI", C.ink, C.card, 34, 14, -26), 0.35);
      a += popG(t, A.saragat - 0.15, 720, 330, tag("VIADOTTO SARAGAT", C.ink, C.card, 34, 14, -26), 0.35);
      o += '<g opacity="' + fa + '">' + a + '</g>';
    }
    var fb = P(t, cut, 0.35);
    if (fb > 0) {
      // sezione del viadotto: auto ai lati, la corsia di mezzo vuota
      var b = '<rect width="' + CW + '" height="' + CH + '" fill="' + SKY + '"/><rect y="640" width="' + CW + '" height="260" fill="#B9C9A0"/>';
      for (i = 0; i < 6; i++) b += QN.albero(60 + i * 180, 700 + h(i) * 40, 60, 0.9);
      b += '<rect x="60" y="430" width="860" height="56" fill="' + CEM2 + '" stroke="' + C.ink + '" stroke-width="5"/>';
      [180, 490, 800].forEach(function (x) { b += '<rect x="' + (x - 30) + '" y="486" width="60" height="320" fill="' + CEM + '" stroke="' + C.ink + '" stroke-width="5"/>'; });
      b += '<rect x="352" y="404" width="12" height="26" fill="' + C.ink + '"/><rect x="616" y="404" width="12" height="26" fill="' + C.ink + '"/>';
      var ca = P(t, A.auto - 0.1, 0.5);
      b += '<g opacity="' + clamp(ca * 3) + '">' + QN.auto(lerp(-80, 200, eo(ca)), 430, 1.3, "#5B6B7A") + QN.auto(lerp(1060, 780, eo(ca)), 430, 1.3, "#7A4E4E") + '</g>';
      var vz = eo(P(t, A.mezzo - 0.2, 0.5));
      if (vz > 0) b += '<rect x="380" y="' + (430 - 110 * vz) + '" width="220" height="' + 110 * vz + '" fill="none" stroke="' + C.acc + '" stroke-width="6" stroke-dasharray="16 10"/>';
      b += popG(t, A.auto - 0.05, 490, 140, tag("AUTO AI LATI", C.card, C.ink, 48, 22, -3), 0.35);
      b += popG(t, A.vuota - 0.15, 490, 250, tag("IN MEZZO? VUOTO", C.card, C.acc, 50, 22, 3), 0.35);
      o += '<g opacity="' + fb + '">' + b + '</g>';
    }
    return o;
  };

  // ---------- 3 · ANNI '90: il tram che doveva passare ----------
  var ANELLO = "M 520 150 C 700 160 820 300 830 470 C 840 640 720 780 560 820";
  QN.scene.storia = function (t) {
    var c1 = A.girava - 0.35, c2 = A.quassu - 0.3;
    var o = QN.sfondoEpoca(t);
    var fa = 1 - P(t, c1, 0.35);
    if (fa > 0) {
      var a = viadotto(t, { epoca: true, centro: "vuota" });
      var tr = eo(P(t, A.tram2 - 0.4, 1.2));
      if (tr > 0) a += tram(VX, lerp(560, 860, tr), lerp(0.35, 1.25, tr), { col: "#D7B05A", op: clamp(tr * 2) });
      var k = popT(t, A.novanta - 0.25, 0.4);
      a += '<g opacity="' + k.o + '" transform="translate(490,200) rotate(-4) scale(' + k.s + ')"><rect x="-250" y="-110" width="500" height="200" rx="24" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="6"/>' + T(0, 50, "ANNI '90", { size: 140, anchor: "middle", fill: C.qd, ls: 4 }) + '</g>';
      o += '<g opacity="' + fa + '">' + a + '</g>';
    }
    var fb = P(t, c1, 0.35) * (1 - P(t, c2, 0.35));
    if (fb > 0) {
      var b = '<circle cx="470" cy="480" r="330" fill="#E3D4B4" stroke="' + SEP2 + '" stroke-width="6" stroke-dasharray="4 14"/>' + T(470, 500, "ROMA", { size: 70, anchor: "middle", fill: SEP2, ls: 12 });
      var an = eo(P(t, A.girava - 0.1, 1.6));
      b += '<path d="' + ANELLO + '" fill="none" stroke="' + C.qd + '" stroke-width="14" stroke-linecap="round" stroke-dasharray="900" stroke-dashoffset="' + 900 * (1 - an) + '"/>';
      b += '<circle cx="520" cy="150" r="20" fill="' + C.acc + '" stroke="' + C.ink + '" stroke-width="4"/>';
      b += popG(t, A.girava - 0.2, 340, 120, tag("VIADOTTO", C.card, C.q, 40, 18, -3), 0.35);
      b += popG(t, A.togliatti1 - 0.25, 700, 650, tag("VIALE TOGLIATTI", C.card, "#6E5940", 40, 18, 4), 0.35);
      b += popG(t, A.girava + 0.3, 490, 860, T(0, 0, "un tram intorno alla città", { f: "Ser", size: 50, fill: "#6E5940", anchor: "middle" }), 0.4);
      o += '<g opacity="' + fb + '">' + b + '</g>';
    }
    var fc = P(t, c2, 0.35);
    if (fc > 0) {
      var c = viadotto(t, { epoca: true, centro: "vuota" });
      var w = eo(P(t, A.erbacce - 0.4, 1.0));
      for (var i = 0; i < 12; i++) { var f = 0.15 + h(i + 50) * 0.8, u = -0.22 + h(i + 70) * 0.44; if (w * 12 > i) c += erbacce(f, u, 0.8 + h(i) * 0.6, i); }
      var rr = eo(P(t, A.erbacce + 0.4, 0.6));
      if (rr > 0) [[0.55, -0.1], [0.8, 0.12], [0.35, 0.05]].forEach(function (p, j) { if (rr * 3 > j) c += sacco(p[0], p[1], 1); });
      c += popG(t, A.binari - 0.1, 490, 200, tag("BINARI?", C.card, C.ink, 70, 30, -3), 0.35);
      var x = eo(P(t, A.arrivati - 0.15, 0.35));
      if (x > 0) c += '<g opacity="' + x + '" transform="translate(490,200)"><path d="M -150 -70 L 150 70 M 150 -70 L -150 70" stroke="' + C.acc + '" stroke-width="16" stroke-linecap="round"/></g>';
      c += popG(t, A.trentanni - 0.1, 490, 360, tag("PER TRENT'ANNI", C.card, "#6E5940", 50, 22, 3), 0.35);
      o += '<g opacity="' + fc + '">' + c + '</g>';
    }
    return o;
  };

  // ---------- 4 · IL DETTAGLIO: l'idea nasce da una tesi ----------
  QN.scene.dettaglio = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.card + '"/>' + QN.retino(CW, CH, 0.05);
    var a1 = 1 - P(t, A.idea - 0.2, 0.3);
    if (a1 > 0) o += '<g opacity="' + a1 + '">' + popG(t, A.dett + 0.05, 490, 450, tag("IL DETTAGLIO", C.card, C.acc, 64, 28, -4), 0.35) + '</g>';
    // il Comune, barrato
    var cm = popT(t, A.comune - 0.4, 0.4);
    if (cm.o > 0) {
      var dim = lerp(1, 0.45, P(t, A.tesi, 0.4));
      var B = '<path d="M -150 -90 L 0 -170 L 150 -90 Z" fill="' + PAL + '" stroke="' + C.ink + '" stroke-width="5"/><rect x="-150" y="-90" width="300" height="190" fill="#EFE6D4" stroke="' + C.ink + '" stroke-width="5"/>';
      for (var i = 0; i < 5; i++) B += '<rect x="' + (-125 + i * 56) + '" y="-70" width="24" height="150" fill="' + PAL2 + '" stroke="' + C.ink + '" stroke-width="3"/>';
      B += T(0, -112, "COMUNE", { size: 34, anchor: "middle", fill: C.ink, ls: 3 });
      var x = eo(P(t, A.comune + 0.1, 0.3));
      if (x > 0) B += '<g opacity="' + x + '"><path d="M -170 -170 L 170 110 M 170 -170 L -170 110" stroke="' + C.acc + '" stroke-width="16" stroke-linecap="round"/></g>';
      o += '<g opacity="' + cm.o * dim + '" transform="translate(250,400) scale(' + cm.s + ')">' + B + '</g>';
    }
    // la tesi di laurea
    var ts = popT(t, A.tesi - 0.35, 0.45);
    if (ts.o > 0) {
      var L = '<rect x="-170" y="-220" width="340" height="440" rx="10" fill="' + C.q + '" stroke="' + C.ink + '" stroke-width="5"/><rect x="-150" y="-200" width="300" height="400" rx="6" fill="none" stroke="#FBF7EE" stroke-width="3" opacity=".6"/>';
      L += T(0, -140, "TESI", { size: 60, anchor: "middle", fill: "#FBF7EE", ls: 6 }) + T(0, -88, "di laurea", { f: "Ser", size: 46, anchor: "middle", fill: "#FBF7EE" });
      // schizzo: il viadotto con la bici
      var sk = eo(P(t, A.tesi + 0.2, 0.8));
      L += '<g opacity="' + sk + '"><rect x="-120" y="-30" width="240" height="200" fill="#FBF7EE"/><line x1="-110" y1="60" x2="110" y2="60" stroke="' + C.ink + '" stroke-width="6"/>';
      [-70, 0, 70].forEach(function (px2) { L += '<line x1="' + px2 + '" y1="60" x2="' + px2 + '" y2="150" stroke="' + C.ink + '" stroke-width="5"/>'; });
      L += bici(0, 36, 0.55, C.q) + QN.albero(-90, 140, 22, 1) + QN.albero(90, 140, 22, 1) + '</g>';
      o += '<g opacity="' + ts.o + '" transform="translate(680,410) rotate(4) scale(' + ts.s + ')">' + L + '</g>';
    }
    // due giovani architetti
    var ar = popT(t, A.architetti - 0.4, 0.4);
    if (ar.o > 0) {
      var R = "";
      [-60, 60].forEach(function (dx, k) { R += '<g transform="translate(' + dx + ',0)"><circle cy="-80" r="30" fill="' + (k ? "#8E6B4F" : "#C49A76") + '" stroke="' + C.ink + '" stroke-width="4"/><path d="M -46 40 Q -46 -40 0 -40 Q 46 -40 46 40 Z" fill="' + (k ? C.qd : C.q) + '" stroke="' + C.ink + '" stroke-width="4"/></g>'; });
      R += '<g transform="translate(110,-10) rotate(30)"><rect x="-8" y="-60" width="16" height="90" fill="#E8C14A" stroke="' + C.ink + '" stroke-width="3"/><path d="M -8 30 L 0 48 L 8 30 Z" fill="' + C.ink + '"/></g>';
      o += '<g opacity="' + ar.o + '" transform="translate(200,760) scale(' + ar.s + ')">' + R + '</g>';
      o += popG(t, A.architetti - 0.2, 600, 790, tag("DUE GIOVANI ARCHITETTI", C.card, C.ink, 36, 16, -2), 0.35);
    }
    o += popG(t, A.dieci - 0.3, 490, 110, tag("PIÙ DI DIECI ANNI", C.card, C.acc, 50, 22, 3), 0.35);
    return o;
  };

  // ---------- 5 · OGGI: la ciclabile ----------
  QN.scene.oggi = function (t) {
    var o = viadotto(t, { centro: "nuova", auto: true });
    // chi pedala e chi corre
    var pb = (t * 0.11) % 1, fb = pb * pb, pr = (t * 0.07 + 0.5) % 1, fr = 1 - pr * pr;
    o += bici(px(-0.17, fb), py(fb) - lerp(10, 50, fb), lerp(0.3, 1.5, fb), C.ink);
    o += corridore(px(0.19, fr), py(fr), lerp(0.25, 1.2, fr), C.ink, t * 9);
    o += QN.timbroSbatte(t, A.giorno - 0.05, "26", "OTT", "2026", C.acc, 160, 150);
    var km = popT(t, A.chilometri - 0.3, 0.4);
    if (km.o > 0) o += '<g opacity="' + km.o + '" transform="translate(640,160) rotate(3) scale(' + km.s + ')"><rect x="-190" y="-90" width="380" height="170" rx="24" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="6"/>' + T(0, 44, '2,7 <tspan font-size="70">km</tspan>', { size: 120, anchor: "middle", fill: C.q }) + '</g>';
    o += popG(t, A.ciclabile2 - 0.15, 200, 430, tag("PISTA CICLABILE", C.card, BICI, 38, 16, -3), 0.35);
    o += popG(t, A.pedonale - 0.15, 490, 330, tag("PERCORSO PEDONALE", C.ink, C.card, 36, 16, 2), 0.35);
    o += popG(t, A.atletica - 0.15, 780, 430, tag("PISTA DI ATLETICA", C.card, PISTA, 36, 16, 3), 0.35);
    return o;
  };

  // ---------- 6 · E IL TRAM? viale Togliatti sì, il viadotto no ----------
  QN.scene.tram = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="#EEF0E2"/>';
    for (var i = 0; i < 18; i++) { var bx = 30 + (i % 6) * 160 + h(i) * 40, by = 60 + Math.floor(i / 6) * 280 + h(i + 5) * 60; o += '<rect x="' + bx + '" y="' + by + '" width="' + (80 + h(i + 2) * 50) + '" height="' + (60 + h(i + 9) * 50) + '" rx="8" fill="#DCDDC8"/>'; }
    var PM = [600, 300], SUB = [520, 820], FID = [190, 150];
    // la tranvia Togliatti, in costruzione
    var tg = eo(P(t, A.pezzo - 0.2, 1.4));
    var TOG = "M " + PM[0] + " " + PM[1] + " C 680 450 690 640 " + SUB[0] + " " + SUB[1];
    o += '<path d="' + TOG + '" fill="none" stroke="' + C.ink + '" stroke-width="22" stroke-linecap="round" stroke-dasharray="700" stroke-dashoffset="' + 700 * (1 - tg) + '"/>';
    o += '<path d="' + TOG + '" fill="none" stroke="#FBF7EE" stroke-width="8" stroke-dasharray="14 14" opacity="' + tg + '"/>';
    // verso Fidene: un filobus, tratteggiato
    var fl = eo(P(t, A.fidene - 0.3, 0.9));
    var FIL = "M " + PM[0] + " " + PM[1] + " C 470 250 330 170 " + FID[0] + " " + FID[1];
    o += '<path d="' + FIL + '" fill="none" stroke="' + C.q + '" stroke-width="12" stroke-linecap="round" stroke-dasharray="22 16" opacity="' + fl + '"/>';
    // il viadotto, vicino a Fidene, con la bici
    o += '<path d="M 90 260 C 150 220 220 200 300 210" fill="none" stroke="' + CEM2 + '" stroke-width="34" stroke-linecap="round"/><path d="M 90 260 C 150 220 220 200 300 210" fill="none" stroke="' + BICI + '" stroke-width="10" stroke-linecap="round"/>';
    o += bici(200, 300, 0.7, BICI);
    [[PM, "PONTE MAMMOLO", A.mammolo, 790, 300], [SUB, "SUBAUGUSTA", A.togliatti2, 760, 830], [FID, "FIDENE", A.fidene, 190, 80]].forEach(function (n) {
      var q = popT(t, n[2] - 0.3, 0.35);
      if (q.o > 0) o += '<g opacity="' + q.o + '"><circle cx="' + n[0][0] + '" cy="' + n[0][1] + '" r="' + 16 * q.s + '" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5"/></g>' + popG(t, n[2] - 0.3, n[3], n[4], tag(n[1], C.ink, C.card, 34, 14, 0), 0.35);
    });
    o += popG(t, A.adesso - 0.2, 820, 560, tag("IN COSTRUZIONE", C.card, C.acc, 38, 16, 4), 0.35);
    o += popG(t, A.togliatti2 - 0.2, 830, 640, T(0, 0, "viale Togliatti", { f: "Ser", size: 44, fill: C.ink, anchor: "middle" }), 0.35);
    o += popG(t, A.filobus - 0.2, 380, 400, tag("FILOBUS", C.card, C.q, 50, 22, -4), 0.35);
    return o;
  };

  // ---------- 7 · RISPOSTA ----------
  QN.scene.risposta = function (t) {
    var o = '<rect width="' + CW + '" height="430" fill="' + SEPSKY + '"/><rect x="490" width="490" height="430" fill="' + SKY + '"/>';
    // a sinistra: binari che finiscono, il tram fantasma
    o += '<rect y="330" width="490" height="100" fill="' + SEP + '"/><line x1="40" y1="360" x2="300" y2="360" stroke="' + C.ink + '" stroke-width="6"/><line x1="40" y1="400" x2="300" y2="400" stroke="' + C.ink + '" stroke-width="6"/>';
    for (var i = 0; i < 7; i++) o += '<rect x="' + (50 + i * 38) + '" y="352" width="14" height="56" fill="' + SEP2 + '"/>';
    o += '<rect x="300" y="330" width="22" height="80" fill="' + C.acc + '" stroke="' + C.ink + '" stroke-width="4"/><rect x="280" y="330" width="62" height="18" fill="' + C.acc + '" stroke="' + C.ink + '" stroke-width="4"/>';
    o += tram(170, 340, 0.85, { dash: true, op: 0.75 });
    // a destra: la ciclabile
    o += '<rect x="490" y="330" width="490" height="100" fill="' + BICI + '"/>' + bici(735, 320, 1.6, C.ink);
    o += '<line x1="490" y1="0" x2="490" y2="430" stroke="' + C.ink + '" stroke-width="5"/>';
    o += '<rect y="430" width="' + CW + '" height="470" fill="' + C.card + '" opacity=".97"/><line x1="0" y1="430" x2="' + CW + '" y2="430" stroke="' + C.ink + '" stroke-width="5"/>';
    o += popG(t, A.risp - 0.05, 490, 545, QN.marchio(0, 0, 100, { anchor: "middle", maxW: 880 }), 0.35);
    o += popG(t, A.meta - 0.35, 490, 650, T(0, 0, "una linea ferma a metà", { f: "Ser", size: 66, fill: C.qd, anchor: "middle" }), 0.35);
    o += popG(t, A.binari2 - 0.3, 490, 752, T(0, 0, "AL POSTO DEI BINARI", { size: 70, anchor: "middle", ls: 2 }), 0.35);
    o += popG(t, A.pedala - 0.25, 490, 850, T(0, 0, "si pedala", { f: "Ser", size: 66, fill: C.tree2, anchor: "middle" }), 0.35);
    return o;
  };
})();
