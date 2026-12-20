/* ==========================================================================
   "Perché un regalo?" n.7 · PRATI — San Gioacchino, la chiesa regalata al Papa
   Cartolina 980 × 900 px, t = secondi del video.
   ========================================================================== */
(function () {
  "use strict";
  var C = QN.C, A = QN.A, CW = QN.CW, CH = QN.CH;
  var clamp = QN.clamp, lerp = QN.lerp, P = QN.P, eo = QN.eo;
  var T = QN.T, G = QN.G, popT = QN.popT, popG = QN.popG, tag = QN.tag;
  function popF(t, a, cx, cy, inner, d, rot, fine) { var f = 1 - P(t, fine, 0.3); if (f <= 0) return ""; return '<g opacity="' + f + '">' + popG(t, a, cx, cy, inner, d, rot) + "</g>"; }

  QN.periodo = function (t) {
    if (t >= A.torniamo - 0.3 && t < A.y1891 - 0.3) return { testo: "1888", colore: C.qd };
    if (t >= A.y1891 - 0.3 && t < A.dett) return { testo: "1891", colore: C.qd };
    return { testo: "OGGI", colore: C.tree2 };
  };

  var SKY = "#D8E6EE", STRADA = "#CFC6B4", MARCIA = "#BDB3A0", TRAV = "#EADFC8", TRAV2 = "#D6C7A8", PALAZZO = "#E9D3A8", PALAZZO2 = "#DDBF8C";
  var ALLU = "#C3CAD0", ALLU2 = "#9AA3AB", GRANITO = "#B5737A", GRANITO2 = "#93565E", ORO = "#D9B44A", LEGNO = "#6B4E3A", NOTTE = "#1F3A6B";
  var COLORI = [["#C8102E", "#F4F1E8"], ["#1D4F91", "#F2C14E"], ["#2E7D4F", "#F4F1E8"], ["#F2C14E", "#C8102E"], ["#1D4F91", "#F4F1E8"], ["#7A3B69", "#F2C14E"], ["#2E7D4F", "#C8102E"]];

  function stella(x, y, r, col, op) {
    var d = "M " + x + " " + (y - r) + " L " + (x + r * 0.3) + " " + (y - r * 0.3) + " L " + (x + r) + " " + y + " L " + (x + r * 0.3) + " " + (y + r * 0.3) + " L " + x + " " + (y + r) + " L " + (x - r * 0.3) + " " + (y + r * 0.3) + " L " + (x - r) + " " + y + " L " + (x - r * 0.3) + " " + (y - r * 0.3) + " Z";
    return '<path d="' + d + '" fill="' + col + '" opacity="' + (op === undefined ? 1 : op) + '"/>';
  }

  // la chiesa vista da via Pompeo Magno; origine = centro del gradino a terra
  // o.cresce: 0→1 cantiere; o.col: evidenzia le colonne; o.emblema: chiavi sul mosaico
  function chiesa(t, cx, cy, s, o) {
    o = o || {};
    var k = o.cresce === undefined ? 1 : o.cresce;
    var g = '<g transform="translate(' + cx + ',' + cy + ') scale(' + s + ')">';
    if (k >= 1) {
      // tamburo e cupola dietro la facciata
      g += '<rect x="-120" y="-540" width="240" height="100" fill="' + TRAV2 + '" stroke="' + C.ink + '" stroke-width="5"/>';
      for (var w = 0; w < 4; w++) g += '<rect x="' + (-96 + w * 54) + '" y="-520" width="26" height="48" rx="12" fill="#8C7A64" stroke="' + C.ink + '" stroke-width="3"/>';
      g += '<path d="M -140 -540 Q -140 -660 0 -665 Q 140 -660 140 -540 Z" fill="' + ALLU + '" stroke="' + C.ink + '" stroke-width="5"/>';
      for (var r = -3; r <= 3; r++) g += '<path d="M ' + r * 40 + ' -540 Q ' + r * 30 + ' -620 0 -664" fill="none" stroke="' + ALLU2 + '" stroke-width="3"/>';
      var tw = o.stelle || 0;
      for (var st = 0; st < 7; st++) { var sx = -105 + st * 35, sy = -570 - (st % 2) * 26; g += stella(sx, sy, 8, tw > 0 ? "#FFF4C8" : "#6E7882", 1); }
      g += '<rect x="-22" y="-705" width="44" height="42" fill="' + ALLU + '" stroke="' + C.ink + '" stroke-width="4"/><path d="M -28 -705 L 0 -728 L 28 -705 Z" fill="' + ALLU2 + '" stroke="' + C.ink + '" stroke-width="4"/>';
    }
    // facciata: sale dal basso nel cantiere
    var h = 470 * k;
    g += k < 1 ? '<g><clipPath id="cfcantiere"><rect x="-300" y="' + (-h - 4) + '" width="600" height="' + (h + 30) + '"/></clipPath><g clip-path="url(#cfcantiere)">' : '<g><g>';
    g += '<rect x="-260" y="-380" width="520" height="380" fill="' + TRAV + '" stroke="' + C.ink + '" stroke-width="5"/>';
    g += '<path d="M -285 -380 L 0 -470 L 285 -380 Z" fill="' + TRAV + '" stroke="' + C.ink + '" stroke-width="5"/>';
    g += '<rect x="-285" y="-392" width="570" height="16" fill="' + TRAV2 + '" stroke="' + C.ink + '" stroke-width="4"/>';
    // fascia a mosaico
    g += '<rect x="-200" y="-360" width="400" height="66" fill="' + ORO + '" stroke="' + C.ink + '" stroke-width="4"/>';
    for (var m = 0; m < 9; m++) g += '<rect x="' + (-186 + m * 43) + '" y="-348" width="30" height="42" rx="4" fill="' + (m % 2 ? "#3E6E9E" : "#B34A3C") + '" opacity=".75"/>';
    // portico a tre archi
    var ax = [-170, 0, 170];
    for (var a = 0; a < 3; a++) {
      var wd = a === 1 ? 120 : 96, ht = a === 1 ? 210 : 180;
      g += '<path d="M ' + (ax[a] - wd / 2) + ' 0 L ' + (ax[a] - wd / 2) + ' ' + (-ht + wd / 2) + ' A ' + wd / 2 + ' ' + wd / 2 + ' 0 0 1 ' + (ax[a] + wd / 2) + ' ' + (-ht + wd / 2) + ' L ' + (ax[a] + wd / 2) + ' 0 Z" fill="' + LEGNO + '" stroke="' + C.ink + '" stroke-width="4"/>';
    }
    // le due colonne dello zar
    for (var c = -1; c <= 1; c += 2) {
      var x = c * 86;
      g += '<rect x="' + (x - 17) + '" y="-250" width="34" height="250" fill="' + GRANITO + '" stroke="' + C.ink + '" stroke-width="4"/>';
      g += '<line x1="' + (x - 5) + '" y1="-244" x2="' + (x - 5) + '" y2="-6" stroke="' + GRANITO2 + '" stroke-width="4"/>';
      g += '<rect x="' + (x - 26) + '" y="-268" width="52" height="20" fill="' + TRAV2 + '" stroke="' + C.ink + '" stroke-width="4"/>';
    }
    g += '</g></g>';
    if (o.col > 0) for (var c2 = -1; c2 <= 1; c2 += 2) g += '<rect x="' + (c2 * 86 - 40) + '" y="-290" width="80" height="300" rx="16" fill="none" stroke="' + C.acc + '" stroke-width="9" stroke-dasharray="20 12" opacity="' + o.col + '"/>';
    if (o.emblema > 0) g += '<g opacity="' + clamp(o.emblema * 2) + '"><rect x="-200" y="-360" width="400" height="66" fill="' + ORO + '" stroke="' + C.ink + '" stroke-width="4"/>' + chiavi(0, -327, 0.42 * QN.bk(o.emblema)) + '</g>';
    if (k < 1) {
      // impalcature
      var top = -h;
      g += '<g stroke="' + LEGNO + '" stroke-width="7">';
      for (var p = -2; p <= 2; p++) g += '<line x1="' + p * 140 + '" y1="20" x2="' + p * 140 + '" y2="' + (top - 50) + '"/>';
      for (var l = 0; l * 90 < h + 60; l++) g += '<line x1="-300" y1="' + (-l * 90) + '" x2="300" y2="' + (-l * 90) + '"/>';
      g += '</g>';
    }
    g += '<rect x="-300" y="0" width="600" height="26" fill="' + TRAV2 + '" stroke="' + C.ink + '" stroke-width="4"/>';
    return g + '</g>';
  }

  // chiavi incrociate e tiara (emblema del Papa)
  function chiavi(x, y, s) {
    var o = '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')">';
    function chiave(rot, col) {
      return '<g transform="rotate(' + rot + ')"><rect x="-10" y="-150" width="20" height="270" rx="8" fill="' + col + '" stroke="' + C.ink + '" stroke-width="5"/>' +
        '<circle cx="0" cy="150" r="44" fill="none" stroke="' + C.ink + '" stroke-width="22"/><circle cx="0" cy="150" r="44" fill="none" stroke="' + col + '" stroke-width="13"/>' +
        '<path d="M -10 -150 L -60 -150 L -60 -118 L -36 -118 L -36 -96 L -10 -96" fill="' + col + '" stroke="' + C.ink + '" stroke-width="5"/></g>';
    }
    o += chiave(-36, "#E8E8EA") + chiave(36, ORO);
    // tiara
    o += '<g transform="translate(0,-170)"><path d="M -62 40 Q -70 -40 -30 -80 Q 0 -100 30 -80 Q 70 -40 62 40 Z" fill="#F4F1E8" stroke="' + C.ink + '" stroke-width="5"/>';
    for (var b = 0; b < 3; b++) o += '<rect x="' + (-64 + b * 6) + '" y="' + (22 - b * 38) + '" width="' + (128 - b * 12) + '" height="16" fill="' + ORO + '" stroke="' + C.ink + '" stroke-width="4"/>';
    o += '<circle cx="0" cy="-96" r="12" fill="' + ORO + '" stroke="' + C.ink + '" stroke-width="4"/></g>';
    return o + '</g>';
  }

  function stradaPrati(t, y) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + SKY + '"/>';
    // palazzi umbertini ai lati
    var pz = [[-40, 300, PALAZZO], [790, 320, PALAZZO2]];
    for (var i = 0; i < 2; i++) {
      var px = pz[i][0], top = pz[i][1];
      o += '<rect x="' + px + '" y="' + top + '" width="230" height="' + (y - top) + '" fill="' + pz[i][2] + '" stroke="' + C.ink + '" stroke-width="4"/><rect x="' + (px - 8) + '" y="' + (top - 16) + '" width="246" height="18" fill="#C9A874" stroke="' + C.ink + '" stroke-width="3"/>';
      for (var r = 0; top + 40 + r * 100 < y - 80; r++) for (var c = 0; c < 3; c++) o += '<rect x="' + (px + 30 + c * 66) + '" y="' + (top + 40 + r * 100) + '" width="34" height="56" fill="#8BA6B5" stroke="' + C.ink + '" stroke-width="3"/>';
    }
    o += '<rect y="' + y + '" width="' + CW + '" height="' + (CH - y) + '" fill="' + STRADA + '"/><rect y="' + y + '" width="' + CW + '" height="16" fill="' + MARCIA + '"/>';
    return o;
  }

  // 14 cappelle in due file, ciascuna con il suo stendardo
  function cappelle(t, t0) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="#F1E6CF"/>' + QN.retino(CW, CH, 0.04);
    o += '<rect y="820" width="' + CW + '" height="80" fill="#C9B48C"/>';
    for (var i = 0; i < 14; i++) {
      var row = Math.floor(i / 7), col = i % 7;
      var x = 100 + col * 130, y = row ? 790 : 560;
      var k = popT(t, t0 + i * 0.12, 0.35);
      if (k.o <= 0) continue;
      var cl = COLORI[i % 7], s = 0.8 + 0.2 * k.s;
      o += '<g opacity="' + k.o + '" transform="translate(' + x + ',' + y + ') scale(' + s + ')">';
      o += '<path d="M -52 0 L -52 -130 A 52 52 0 0 1 52 -130 L 52 0 Z" fill="' + TRAV + '" stroke="' + C.ink + '" stroke-width="4"/>';
      o += '<path d="M -36 0 L -36 -118 A 36 36 0 0 1 36 -118 L 36 0 Z" fill="#B8A07C" stroke="' + C.ink + '" stroke-width="3"/>';
      var sw = Math.sin(t * 3 + i) * 4;
      o += '<path d="M -22 -122 L 22 -122 L 22 ' + (-62 + sw) + ' L 0 ' + (-78 + sw) + ' L -22 ' + (-62 + sw) + ' Z" fill="' + cl[0] + '" stroke="' + C.ink + '" stroke-width="3"/>';
      o += '<rect x="-22" y="-104" width="44" height="12" fill="' + cl[1] + '"/>';
      o += '</g>';
    }
    return o;
  }

  function globo(t, cx, cy, r, accese, invii) {
    var o = '<g transform="translate(' + cx + ',' + cy + ')">';
    o += '<circle r="' + r + '" fill="#9CC9DD" stroke="' + C.ink + '" stroke-width="5"/>';
    o += '<clipPath id="gl"><circle r="' + (r - 3) + '"/></clipPath><g clip-path="url(#gl)">';
    o += '<path d="M ' + (-r * 0.75) + ' ' + (-r * 0.45) + ' q 60 -50 130 -20 q 40 40 -10 80 q -40 50 -20 110 q -50 10 -80 -40 q -40 -60 -20 -130 Z" fill="#A9C27E" stroke="' + C.ink + '" stroke-width="3"/>';
    o += '<path d="M ' + (r * 0.05) + ' ' + (-r * 0.7) + ' q 80 -20 150 30 q 20 60 -40 70 q 20 50 -10 120 q -60 40 -70 -30 q -40 -50 -40 -110 q -20 -50 10 -80 Z" fill="#A9C27E" stroke="' + C.ink + '" stroke-width="3"/>';
    o += '<path d="M ' + (r * 0.35) + ' ' + (r * 0.35) + ' q 50 -10 70 30 q -10 40 -60 30 Z" fill="#A9C27E" stroke="' + C.ink + '" stroke-width="3"/>';
    for (var lt = -2; lt <= 2; lt++) o += '<ellipse cx="0" cy="0" rx="' + r + '" ry="' + (r * (0.25 + 0.25 * Math.abs(lt))) + '" fill="none" stroke="#FBF7EE" stroke-width="2" opacity=".5" transform="rotate(90)"/>';
    o += '</g>';
    // 27 punti: le nazioni che rispondono
    for (var i = 0; i < 27; i++) {
      var an = i * 2.399, rr = r * 0.88 * Math.sqrt((i + 0.5) / 27);
      var px = Math.cos(an) * rr, py = Math.sin(an) * rr * 0.9;
      if (invii > 0) { var ki = eo(clamp(invii * 2 - i * 0.035)); if (ki > 0 && ki < 1) o += '<g transform="translate(' + px * ki + ',' + py * ki + ') scale(.55)"><rect x="-22" y="-15" width="44" height="30" fill="#FBF7EE" stroke="' + C.ink + '" stroke-width="4"/><path d="M -22 -15 L 0 4 L 22 -15" fill="none" stroke="' + C.ink + '" stroke-width="4"/></g>'; }
      var ka = clamp(accese * 27 - i);
      if (ka > 0) o += '<circle cx="' + px + '" cy="' + py + '" r="' + (12 * QN.bk(clamp(ka))) + '" fill="' + C.acc + '" stroke="' + C.ink + '" stroke-width="3"/>';
    }
    return o + '</g>';
  }

  // la cupola vista da sotto: alluminio, stelle di cristallo, poi luce e cielo
  function cupolaSotto(t, cx, cy, r, stelle, luce, cielo) {
    var o = '<g transform="translate(' + cx + ',' + cy + ')">';
    o += '<circle r="' + (r + 26) + '" fill="' + TRAV2 + '" stroke="' + C.ink + '" stroke-width="5"/>';
    o += '<circle r="' + r + '" fill="' + ALLU + '" stroke="' + C.ink + '" stroke-width="5"/>';
    if (cielo > 0) o += '<circle r="' + r + '" fill="' + NOTTE + '" opacity="' + (0.85 * cielo) + '"/>';
    for (var k = 0; k < 16; k++) { var a = k * Math.PI / 8; o += '<line x1="' + Math.cos(a) * 52 + '" y1="' + Math.sin(a) * 52 + '" x2="' + Math.cos(a) * r + '" y2="' + Math.sin(a) * r + '" stroke="' + ALLU2 + '" stroke-width="4" opacity="' + (1 - 0.7 * cielo) + '"/>'; }
    for (var c = 1; c <= 2; c++) o += '<circle r="' + r * c / 3 + '" fill="none" stroke="' + ALLU2 + '" stroke-width="3" opacity="' + (1 - 0.7 * cielo) + '"/>';
    o += '<circle r="50" fill="#FFF4C8" stroke="' + C.ink + '" stroke-width="4"/>';
    var n = 0;
    for (var ring = 0; ring < 3; ring++) {
      var rr = r * (0.42 + ring * 0.2), cnt = 8 + ring * 4;
      for (var i = 0; i < cnt; i++, n++) {
        var a2 = (i + ring * 0.5) * 2 * Math.PI / cnt, x = Math.cos(a2) * rr, y = Math.sin(a2) * rr;
        var ks = clamp(stelle * 3 - n * 0.06);
        if (ks <= 0) { o += stella(x, y, 13, "#6E7882", 1); continue; }
        var tw = 0.75 + 0.25 * Math.sin(t * 5 + n * 1.7) * Math.max(luce, cielo);
        if (luce > 0) o += '<circle cx="' + x + '" cy="' + y + '" r="' + (22 * luce) + '" fill="#FFF4C8" opacity="' + (0.35 * luce) + '"/>';
        o += stella(x, y, 15 * QN.bk(ks) * tw + 2, "#FFF4C8", 1);
      }
    }
    o += '</g>';
    if (luce > 0) {
      for (var b = 0; b < 5; b++) {
        var bx = cx - 180 + b * 90;
        o += '<path d="M ' + (bx - 12) + ' ' + (cy + 40) + ' L ' + (bx + 12) + ' ' + (cy + 40) + ' L ' + (bx + 60) + ' 900 L ' + (bx - 60) + ' 900 Z" fill="#FFF4C8" opacity="' + (0.22 * luce * (0.8 + 0.2 * Math.sin(t * 2 + b))) + '"/>';
      }
    }
    return o;
  }

  // ---------- 1 · GANCIO ----------
  QN.scene.gancio = function (t) {
    var o = stradaPrati(t, 820);
    o += chiesa(t, 490, 830, 0.62, {});
    var l1 = popT(t, -1, 0.35), l2 = popT(t, A.regalata - 0.6, 0.35), l3 = popT(t, A.mezzo - 0.4, 0.4);
    var th = lerp(lerp(118, 200, eo(P(t, A.regalata - 0.65, 0.3))), 300, eo(P(t, A.mezzo - 0.45, 0.3)));
    o += '<g transform="translate(40,70) rotate(-2)">' +
      '<rect width="900" height="' + th + '" rx="26" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5" opacity="' + l1.o + '"/>' +
      G(T(36, 88, "PERCHÉ A PRATI C'È", { size: 62 }), "", l1.o) +
      G(T(36, 172, "UNA CHIESA REGALATA AL PAPA", { size: 56 }), "", l2.o) +
      G(T(36, 268, 'da mezzo mondo<tspan fill="' + C.acc + '">?</tspan>', { f: "Ser", size: 60, fill: C.q }), "", l3.o) + "</g>";
    return o;
  };

  // ---------- 2 · LUOGO: via Pompeo Magno, poi le 14 cappelle ----------
  QN.scene.luogo = function (t) {
    var dentro = P(t, A.quattordici - 0.6, 0.4);
    var o = "";
    if (dentro < 1) {
      o += '<g opacity="' + (1 - dentro) + '">' + stradaPrati(t, 840);
      var f = popT(t, A.siamo - 0.1, 0.45);
      if (f.o > 0) o += '<g opacity="' + f.o + '">' + chiesa(t, 490, 850, 0.74 * (0.85 + 0.15 * f.s), {}) + '</g>';
      o += '</g>';
    }
    if (dentro > 0) o += '<g opacity="' + dentro + '">' + cappelle(t, A.quattordici - 0.2) + '</g>';
    o += popF(t, A.siamo, 430, 180, tag("PRATI", C.card, C.q, 56, 32, -3), 0.35, 0, A.pompeo - 0.6);
    o += popF(t, A.pompeo - 0.4, 430, 180, tag("VIA POMPEO MAGNO", C.card, C.q, 52, 32, -2), 0.35, 0, A.gioacchino1 - 0.6);
    o += popF(t, A.gioacchino1 - 0.4, 430, 180, tag("SAN GIOACCHINO", C.card, C.qd, 56, 32, -2), 0.35, 0, A.quattordici - 0.6);
    o += popF(t, A.come - 0.3, 430, 275, T(0, 0, "da fuori, una chiesa come tante", { f: "Ser", size: 46, anchor: "middle", fill: C.qd }), 0.35, 0, A.quattordici - 0.6);
    o += popG(t, A.quattordici - 0.3, 430, 180, tag("14 CAPPELLE", C.card, C.acc, 60, 34, -3), 0.35);
    o += popG(t, A.nazione - 0.4, 430, 290, T(0, 0, "una per nazione", { f: "Ser", size: 58, anchor: "middle", fill: C.qd }), 0.35);
    return o;
  };

  // ---------- 3 · STORIA: il giubileo di Leone XIII ----------
  QN.scene.storia = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.past + '"/>' + QN.retino(CW, CH, 0.05);
    var em = popT(t, A.papa2 - 0.3, 0.45), emv = 1 - P(t, A.francese - 0.7, 0.4);
    if (em.o > 0 && emv > 0) {
      o += '<g opacity="' + em.o * emv + '">' + chiavi(490, 600, 0.95 * (0.85 + 0.15 * em.s));
      var cq = popT(t, A.cinquanta - 0.3, 0.4);
      if (cq.o > 0) o += '<g opacity="' + cq.o + '" transform="translate(490,800) scale(' + (0.8 + 0.2 * cq.s) + ')">' + tag("50 ANNI DA SACERDOTE", C.card, C.acc, 46, 28, -2) + '</g>';
      o += '</g>';
    }
    var gv = popT(t, A.francese - 0.6, 0.45), gout = 1 - P(t, A.lavori - 0.6, 0.4);
    if (gv.o > 0 && gout > 0) o += '<g opacity="' + gv.o * gout + '">' + globo(t, 490, 600, 250 * (0.85 + 0.15 * gv.s), P(t, A.rispondono - 0.2, 1.2), P(t, A.mondo2 - 0.3, 1.6)) + '</g>';
    var cn = popT(t, A.lavori - 0.4, 0.45);
    if (cn.o > 0) o += '<g opacity="' + cn.o + '">' + chiesa(t, 490, 850, 0.72, { cresce: 0.15 + 0.6 * eo(P(t, A.lavori - 0.3, 2.4)) }) + '</g>';
    o += popF(t, A.torniamo, 430, 190, tag("FINE OTTOCENTO", C.card, C.qd, 54, 32, -3), 0.35, 0, A.leone - 0.6);
    o += popF(t, A.leone - 0.3, 430, 190, tag("PAPA LEONE XIII", C.card, C.q, 56, 32, -2), 0.35, 0, A.francese - 0.7);
    o += popF(t, A.pecci - 0.4, 430, 285, T(0, 0, "Gioacchino Pecci", { f: "Ser", size: 56, anchor: "middle", fill: C.qd }), 0.35, 0, A.francese - 0.7);
    o += popF(t, A.francese - 0.4, 430, 190, tag("UN SACERDOTE FRANCESE", C.card, C.q, 48, 30, -2), 0.35, 0, A.appello - 0.6);
    o += popF(t, A.appello - 0.3, 430, 190, tag("UN APPELLO AL MONDO", C.card, C.acc, 50, 30, -2), 0.35, 0, A.rispondono - 0.6);
    o += popF(t, A.costruiamo - 0.2, 430, 285, T(0, 0, "«costruiamo una chiesa»", { f: "Ser", size: 52, anchor: "middle", fill: C.qd }), 0.35, 0, A.rispondono - 0.6);
    var nn = Math.round(27 * eo(P(t, A.rispondono - 0.2, 1.2)));
    o += popF(t, A.rispondono - 0.3, 430, 190, tag(nn + " NAZIONI", C.card, C.acc, 64, 36, -3), 0.35, 0, A.lavori - 0.6);
    o += popG(t, A.lavori - 0.3, 430, 190, tag("COMINCIANO I LAVORI", C.card, C.q, 50, 30, -2), 0.35);
    o += QN.timbroSbatte(t, A.y1891 - 0.1, "", "", "1891", C.qd);
    return o;
  };

  // ---------- 4 · IL DETTAGLIO: le colonne dello zar, la cupola di alluminio ----------
  QN.scene.dettaglio = function (t) {
    var su = P(t, A.cupola - 0.6, 0.4);
    var o = "";
    if (su < 1) {
      o += '<g opacity="' + (1 - su) + '"><rect width="' + CW + '" height="' + CH + '" fill="' + TRAV + '"/>' + QN.retino(CW, CH, 0.05);
      var pr = popT(t, A.colonne - 0.5, 0.45);
      if (pr.o > 0) {
        o += '<g opacity="' + pr.o + '">';
        o += '<path d="M 360 900 L 360 560 A 130 130 0 0 1 620 560 L 620 900 Z" fill="' + LEGNO + '" stroke="' + C.ink + '" stroke-width="6"/><line x1="490" y1="440" x2="490" y2="900" stroke="#4E3828" stroke-width="5"/>';
        for (var c = -1; c <= 1; c += 2) {
          var x = 490 + c * 210, hh = lerp(0, 1, eo(pr.s));
          o += '<rect x="' + (x - 44) + '" y="' + lerp(900, 400, hh) + '" width="88" height="' + 500 * hh + '" fill="' + GRANITO + '" stroke="' + C.ink + '" stroke-width="5"/>';
          o += '<line x1="' + (x - 14) + '" y1="' + lerp(900, 410, hh) + '" x2="' + (x - 14) + '" y2="896" stroke="' + GRANITO2 + '" stroke-width="6"/>';
          o += '<rect x="' + (x - 62) + '" y="' + lerp(900, 360, hh) + '" width="124" height="42" fill="' + TRAV2 + '" stroke="' + C.ink + '" stroke-width="5"/>';
          var hl = P(t, A.zar - 0.3, 0.3);
          if (hl > 0) o += '<rect x="' + (x - 70) + '" y="' + (340 - 6 * Math.sin(t * 6)) + '" width="140" height="580" rx="24" fill="none" stroke="' + C.acc + '" stroke-width="9" stroke-dasharray="22 12" opacity="' + hl + '"/>';
        }
        o += '</g>';
      }
      o += '</g>';
    }
    if (su > 0) {
      var cielo = eo(P(t, A.cielo - 0.5, 0.8));
      o += '<g opacity="' + su + '">';
      o += '<rect width="' + CW + '" height="' + CH + '" fill="#4A4150"/>' + QN.retino(CW, CH, 0.05);
      var cp = popT(t, A.cupola - 0.4, 0.5);
      o += '<g opacity="' + cp.o + '">' + cupolaSotto(t, 490, 630, 260 * (0.85 + 0.15 * cp.s), P(t, A.stelle - 0.4, 1.2), eo(P(t, A.luce - 0.3, 0.8)), cielo) + '</g>';
      o += '</g>';
    }
    o += popF(t, A.dett + 0.05, 490, 450, tag("IL DETTAGLIO", C.card, C.acc, 64, 28, -4), 0.35, 0, A.colonne - 0.6);
    o += popF(t, A.colonne - 0.3, 430, 190, tag("LE DUE COLONNE", C.card, C.q, 56, 32, -2), 0.35, 0, A.cupola - 0.6);
    o += popF(t, A.zar - 0.4, 490, 285, T(0, 0, "dono dello zar di Russia", { f: "Ser", size: 54, anchor: "middle", fill: C.qd }), 0.35, 0, A.cupola - 0.6);
    o += popF(t, A.alluminio - 0.4, 430, 190, tag("CUPOLA DI ALLUMINIO", C.card, C.q, 52, 32, -2), 0.35, 0, A.fino - 0.4);
    o += popF(t, A.stelle - 0.3, 490, 290, T(0, 0, "e stelle di cristallo", { f: "Ser", size: 54, anchor: "middle", fill: "#FBF7EE", stroke: C.ink, sw: 6 }), 0.35, 0, A.luce - 0.4);
    o += popG(t, A.cielo - 0.3, 490, 290, T(0, 0, "sembra un cielo", { f: "Ser", size: 60, anchor: "middle", fill: "#FBF7EE", stroke: C.ink, sw: 6 }), 0.35);
    return o;
  };

  // ---------- 5 · OGGI: parrocchia e chiesa pontificia ----------
  QN.scene.oggi = function (t) {
    var o = stradaPrati(t, 840);
    o += chiesa(t, 490, 850, 0.74, { emblema: P(t, A.appartiene - 0.3, 0.5) });
    o += popF(t, A.fino + 0.1, 430, 190, tag("PARROCCHIA DAL 1905", C.card, C.q, 52, 32, -2), 0.35, 0, A.pontificia - 0.6);
    o += popG(t, A.pontificia - 0.4, 430, 190, tag("CHIESA PONTIFICIA", C.card, C.acc, 56, 32, -3), 0.35);
    o += popG(t, A.appartiene - 0.3, 430, 285, T(0, 0, "appartiene al Papa", { f: "Ser", size: 56, anchor: "middle", fill: C.qd }), 0.35);
    return o;
  };

  // ---------- 6 · RISPOSTA ----------
  QN.scene.risposta = function (t) {
    var o = '<rect width="' + CW + '" height="430" fill="' + SKY + '"/><rect y="390" width="' + CW + '" height="40" fill="' + STRADA + '"/>';
    o += chiesa(t, 490, 400, 0.46, {});
    o += '<rect y="430" width="' + CW + '" height="470" fill="' + C.card + '" opacity=".97"/><line x1="0" y1="430" x2="' + CW + '" y2="430" stroke="' + C.ink + '" stroke-width="5"/>';
    o += popG(t, A.risp - 0.05, 490, 545, QN.marchio(0, 0, 100, { anchor: "middle", maxW: 880 }), 0.35);
    o += popG(t, A.dono - 0.3, 490, 700, tag("IL DONO DEL MONDO AL PAPA", C.card, C.q, 46, 30, -2), 0.35);
    o += popG(t, A.conto - 0.4, 490, 815, T(0, 0, "ma buona parte del conto la pagò lui", { f: "Ser", size: 44, anchor: "middle", fill: C.qd }), 0.35);
    return o;
  };
})();
