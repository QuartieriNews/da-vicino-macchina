/* ==========================================================================
   "Perché tre volte?" n.8 · PRATI — la metro C e i tre passaggi sotto il Tevere
   Cartolina 980 × 900 px, t = secondi del video.
   ========================================================================== */
(function () {
  "use strict";
  var C = QN.C, A = QN.A, CW = QN.CW, CH = QN.CH;
  var clamp = QN.clamp, lerp = QN.lerp, P = QN.P, eo = QN.eo, eio = QN.eio;
  var T = QN.T, G = QN.G, popT = QN.popT, popG = QN.popG, tag = QN.tag;
  function popF(t, a, cx, cy, inner, d, rot, fine) { var f = 1 - P(t, fine, 0.3); if (f <= 0) return ""; return '<g opacity="' + f + '">' + popG(t, a, cx, cy, inner, d, rot) + "</g>"; }

  QN.periodo = function (t) {
    if (t >= A.nuovo - 0.3 && t < A.fine - 0.3) return { testo: "PROGETTO", colore: C.qd };
    if (t >= A.fine - 0.3 && t < A.risp) return { testo: "PREVISTO", colore: C.qd };
    return { testo: "OGGI", colore: C.tree2 };
  };

  var SKY = "#DCE3EA", MAPPA = "#EEF0E2", RIVA_S = "#F3E8C8", METRO = "#2E9E4F", METRO2 = "#1F7A3A", LINEA_A = "#D8443A";
  var PAL = "#E7D3B4", PAL2 = "#D9BF98", GIALLO = "#E2B33C", TERRA = "#B49778", TERRA2 = "#9C7E60", ACQUA = C.water, ACQUA2 = "#6F94AA";

  function h(i) { var x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); }

  // ---------- curve: Catmull-Rom → Bézier, con campioni per trovare gli incroci ----------
  function bez(pts) {
    var segs = [];
    for (var i = 0; i < pts.length - 1; i++) {
      var p0 = pts[i - 1] || pts[i], p1 = pts[i], p2 = pts[i + 1], p3 = pts[i + 2] || p2;
      segs.push([p1, [p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6], [p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6], p2]);
    }
    return segs;
  }
  function pathDa(segs) {
    var d = "M " + segs[0][0][0] + " " + segs[0][0][1];
    segs.forEach(function (s) { d += " C " + s[1][0] + " " + s[1][1] + " " + s[2][0] + " " + s[2][1] + " " + s[3][0] + " " + s[3][1]; });
    return d;
  }
  function campioni(segs) {
    var out = [];
    segs.forEach(function (s) {
      for (var k = 0; k < 24; k++) {
        var u = k / 24, v = 1 - u;
        out.push([v * v * v * s[0][0] + 3 * v * v * u * s[1][0] + 3 * v * u * u * s[2][0] + u * u * u * s[3][0],
                  v * v * v * s[0][1] + 3 * v * v * u * s[1][1] + 3 * v * u * u * s[2][1] + u * u * u * s[3][1]]);
      }
    });
    var l = segs[segs.length - 1][3]; out.push([l[0], l[1]]);
    return out;
  }
  function incrocio(cs, a, b) {
    for (var i = 0; i < cs.length - 1; i++) {
      var p = cs[i], q = cs[i + 1];
      var d = (b[0] - a[0]) * (q[1] - p[1]) - (b[1] - a[1]) * (q[0] - p[0]);
      if (Math.abs(d) < 1e-9) continue;
      var s = ((p[0] - a[0]) * (q[1] - p[1]) - (p[1] - a[1]) * (q[0] - p[0])) / d;
      var u = ((p[0] - a[0]) * (b[1] - a[1]) - (p[1] - a[1]) * (b[0] - a[0])) / d;
      if (s >= 0 && s <= 1 && u >= 0 && u <= 1) return [a[0] + s * (b[0] - a[0]), a[1] + s * (b[1] - a[1])];
    }
    return null;
  }
  function dist(a, b) { return Math.sqrt((a[0] - b[0]) * (a[0] - b[0]) + (a[1] - b[1]) * (a[1] - b[1])); }

  // ---------- la mappa: il Tevere e il tracciato ----------
  var FIUME = bez([[470, -30], [520, 90], [600, 170], [660, 240], [690, 330], [650, 420], [560, 470], [510, 540], [560, 620], [650, 690], [720, 780], [770, 930]]);
  var FIUME_D = pathDa(FIUME), FIUME_C = campioni(FIUME);
  var ST = { ve: [900, 850], cn: [820, 720], pp: [420, 680], ot: [300, 560], mz: [380, 380], au: [800, 430], cu: [720, 250], fa: [300, 120] };
  var ROTTA = [ST.ve, ST.cn, ST.pp, ST.ot, ST.mz, ST.au, ST.cu, ST.fa];
  var CUM = [0];
  for (var i = 1; i < ROTTA.length; i++) CUM.push(CUM[i - 1] + dist(ROTTA[i - 1], ROTTA[i]));
  var X1 = incrocio(FIUME_C, ST.cn, ST.pp), X2 = incrocio(FIUME_C, ST.mz, ST.au), X3 = incrocio(FIUME_C, ST.cu, ST.fa);
  function dSu(k, p) { return CUM[k] + dist(ROTTA[k], p); }
  var D = { ve: 0, cn: CUM[1], x1: dSu(1, X1), pp: CUM[2], ot: CUM[3], mz: CUM[4], x2: dSu(4, X2), au: CUM[5], cu: CUM[6], x3: dSu(6, X3), fa: CUM[7] };
  var ROTTA_D = "M " + ROTTA.map(function (p) { return p[0] + " " + p[1]; }).join(" L ");

  // quanta linea è disegnata al tempo t
  function tratto(t) {
    var kf = [
      [A.chiesa - 0.45, D.ve], [A.chiesa + 0.15, D.cn],
      [A.poi1, D.cn], [A.fiume1 - 0.05, D.x1],
      [A.pia - 0.7, D.x1], [A.pia + 0.05, D.pp],
      [A.ottaviano2 - 0.45, D.pp], [A.ottaviano2 + 0.15, D.ot],
      [A.mazzini1 - 0.45, D.ot], [A.mazzini1 + 0.15, D.mz],
      [A.torna - 0.15, D.mz], [A.riva1 - 0.1, D.x2], [A.auditorium + 0.05, D.au],
      [A.poi3 - 0.1, D.au], [A.terza + 0.3, D.x3], [A.farnesina + 0.05, D.fa]
    ];
    if (t <= kf[0][0]) return 0;
    for (var k = 0; k < kf.length - 1; k++) {
      if (t < kf[k + 1][0]) return lerp(kf[k][1], kf[k + 1][1], eio(P(t, kf[k][0], kf[k + 1][0] - kf[k][0])));
    }
    return D.fa;
  }

  function stazione(p, on, col) {
    if (on <= 0) return "";
    var s = 0.6 + 0.4 * QN.bk(clamp(on));
    return '<g transform="translate(' + p[0] + ',' + p[1] + ') scale(' + s + ')"><circle r="19" fill="' + (col || C.card) + '" stroke="' + C.ink + '" stroke-width="6"/><circle r="7" fill="' + METRO2 + '"/></g>';
  }
  function numero(t, a, p, n) {
    var q = popT(t, a, 0.4);
    if (q.o <= 0) return "";
    return '<g opacity="' + q.o + '" transform="translate(' + p[0] + ',' + p[1] + ') scale(' + q.s + ')"><circle r="32" fill="' + C.acc + '" stroke="' + C.ink + '" stroke-width="5"/>' + T(0, 14, String(n), { size: 40, anchor: "middle", fill: C.card }) + '</g>';
  }
  function ponte(x, y, w, k) {
    if (k <= 0) return "";
    return '<g opacity="' + clamp(k * 2) + '"><rect x="' + (x - w / 2) + '" y="' + (y - 9) + '" width="' + w + '" height="18" rx="4" fill="' + PAL + '" stroke="' + C.ink + '" stroke-width="4"/></g>';
  }
  function castello(x, y, s) {
    return '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')"><circle r="40" fill="' + PAL2 + '" stroke="' + C.ink + '" stroke-width="5"/><circle r="22" fill="' + PAL + '" stroke="' + C.ink + '" stroke-width="4"/>' +
      '<rect x="-8" y="-36" width="16" height="18" fill="' + PAL + '" stroke="' + C.ink + '" stroke-width="3"/><path d="M -6 -36 L 0 -46 L 6 -36" fill="' + C.acc + '" stroke="' + C.ink + '" stroke-width="2"/></g>';
  }
  // o: { rive: tinta della riva sinistra, d: lunghezza disegnata, tutte: tutte le stazioni accese, pontiK, castK, aK }
  function mappa(t, o) {
    var d = o.d;
    var r = '<rect width="' + CW + '" height="' + CH + '" fill="' + MAPPA + '"/>';
    if (o.rive) r += '<path d="' + FIUME_D + ' L 1010 930 L 1010 -30 Z" fill="' + RIVA_S + '" opacity="' + o.rive + '"/>';
    // isolati appena accennati
    for (var k = 0; k < 26; k++) {
      var bx = 60 + h(k) * 860, by = 40 + h(k + 40) * 820;
      r += '<rect x="' + bx + '" y="' + by + '" width="' + (40 + h(k + 7) * 40) + '" height="' + (30 + h(k + 3) * 30) + '" rx="6" fill="#E2E3D2"/>';
    }
    r += '<path d="' + FIUME_D + '" fill="none" stroke="' + ACQUA2 + '" stroke-width="62" stroke-linecap="round"/>';
    r += '<path d="' + FIUME_D + '" fill="none" stroke="' + ACQUA + '" stroke-width="52" stroke-linecap="round"/>';
    r += ponte(600, 168, 96, o.pontiK || 0) + ponte(688, 300, 96, o.pontiK || 0);
    if (o.castK > 0) r += '<g opacity="' + clamp(o.castK) + '">' + castello(515, 630, 0.75 + 0.25 * QN.bk(clamp(o.castK))) + '</g>';
    if (d > 0) {
      r += '<path d="' + ROTTA_D + '" fill="none" stroke="' + C.ink + '" stroke-width="22" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="' + (d + 0.01) + ' 9999"/>';
      r += '<path d="' + ROTTA_D + '" fill="none" stroke="' + METRO + '" stroke-width="14" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="' + (d + 0.01) + ' 9999"/>';
    }
    var on = function (dd, a) { return o.tutte ? 1 : (d >= dd - 1 ? P(t, a, 0.35) : 0); };
    r += stazione(ST.ve, o.tutte ? 1 : P(t, A.venezia - 0.3, 0.35));
    r += stazione(ST.cn, on(D.cn, A.chiesa - 0.1));
    r += stazione(ST.pp, on(D.pp, A.pia - 0.1));
    r += stazione(ST.ot, on(D.ot, A.ottaviano2 - 0.1));
    if (o.aK > 0) r += '<g opacity="' + clamp(o.aK * 2) + '" transform="translate(' + (ST.ot[0] - 44) + ',' + (ST.ot[1] + 30) + ')"><rect x="-22" y="-22" width="44" height="44" rx="8" fill="' + LINEA_A + '" stroke="' + C.ink + '" stroke-width="4"/>' + T(0, 13, "A", { size: 36, anchor: "middle", fill: C.card }) + '</g>';
    r += stazione(ST.mz, on(D.mz, A.mazzini1 - 0.1));
    r += stazione(ST.au, on(D.au, A.auditorium - 0.15));
    r += stazione(ST.fa, on(D.fa, A.farnesina - 0.15));
    return r;
  }
  function numeri(t, o) {
    var r = "";
    if (o.tutti) return numero(99, 0, X1, 1) + numero(99, 0, X2, 2) + numero(99, 0, X3, 3);
    r += numero(t, A.fiume1 - 0.1, X1, 1);
    if (o.due) r += numero(t, A.riva1 - 0.15, X2, 2);
    if (o.tre) r += numero(t, A.terza + 0.2, X3, 3);
    return r;
  }

  // ---------- strada e cantiere ----------
  function palazzi(y, op) {
    var r = '<g opacity="' + (op === undefined ? 1 : op) + '">';
    [[0, 220, 280], [220, 250, 320], [470, 240, 300], [710, 270, 270]].forEach(function (b, i) {
      r += '<rect x="' + b[0] + '" y="' + (y - b[2]) + '" width="' + b[1] + '" height="' + b[2] + '" fill="' + (i % 2 ? PAL : PAL2) + '" stroke="' + C.ink + '" stroke-width="4"/>';
      r += '<rect x="' + b[0] + '" y="' + (y - b[2]) + '" width="' + b[1] + '" height="16" fill="#C9AE86" stroke="' + C.ink + '" stroke-width="3"/>';
      for (var fy = y - b[2] + 40; fy < y - 50; fy += 62) for (var fx = b[0] + 26; fx < b[0] + b[1] - 30; fx += 52)
        r += '<rect x="' + fx + '" y="' + fy + '" width="26" height="40" fill="#F6EEDD" stroke="' + C.ink + '" stroke-width="2"/><rect x="' + (fx - 4) + '" y="' + (fy - 8) + '" width="34" height="7" fill="#C9AE86"/>';
    });
    return r + '</g>';
  }
  function transenna(x, y, w) {
    var r = '<g transform="translate(' + x + ',' + y + ')"><rect x="0" y="-60" width="' + w + '" height="34" fill="#FBF7EE" stroke="' + C.ink + '" stroke-width="3"/>';
    for (var k = 0; k < w; k += 40) r += '<path d="M ' + k + ' -26 L ' + (k + 20) + ' -60 L ' + Math.min(k + 40, w) + ' -60 L ' + Math.min(k + 20, w) + ' -26 Z" fill="' + C.acc + '"/>';
    r += '<rect x="6" y="-26" width="8" height="26" fill="#6B6670"/><rect x="' + (w - 14) + '" y="-26" width="8" height="26" fill="#6B6670"/>';
    return r + '</g>';
  }
  function gru(x, y, k, t) {
    return '<g opacity="' + k + '"><rect x="' + (x - 8) + '" y="' + y + '" width="16" height="' + (560 - y) + '" fill="' + GIALLO + '" stroke="' + C.ink + '" stroke-width="3"/><rect x="' + (x - 150) + '" y="' + (y - 10) + '" width="380" height="16" fill="' + GIALLO + '" stroke="' + C.ink + '" stroke-width="3"/>' +
      '<line x1="' + (x + 170) + '" y1="' + (y + 6) + '" x2="' + (x + 170) + '" y2="' + (y + 110 + Math.sin(t * 1.4) * 18) + '" stroke="' + C.ink + '" stroke-width="3"/><rect x="' + (x + 152) + '" y="' + (y + 110 + Math.sin(t * 1.4) * 18) + '" width="36" height="22" fill="#8A8590" stroke="' + C.ink + '" stroke-width="2"/></g>';
  }
  function bollo(x, y, lettera, col, s) {
    return '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')"><rect x="-56" y="-56" width="112" height="112" rx="20" fill="' + col + '" stroke="' + C.ink + '" stroke-width="6"/>' + T(0, 24, lettera, { size: 72, anchor: "middle", fill: C.card }) + '</g>';
  }

  // ---------- 1 · GANCIO: la linea che passa il fiume tre volte ----------
  var G_FIUME = bez([[560, 330], [440, 430], [560, 540], [420, 660], [560, 770], [470, 930]]);
  var G_FIUME_D = pathDa(G_FIUME), G_FIUME_C = campioni(G_FIUME);
  var G_ROTTA = [[90, 420], [890, 470], [90, 610], [890, 760]];
  var G_CUM = [0]; for (var j = 1; j < G_ROTTA.length; j++) G_CUM.push(G_CUM[j - 1] + dist(G_ROTTA[j - 1], G_ROTTA[j]));
  var G_X = [incrocio(G_FIUME_C, G_ROTTA[0], G_ROTTA[1]), incrocio(G_FIUME_C, G_ROTTA[1], G_ROTTA[2]), incrocio(G_FIUME_C, G_ROTTA[2], G_ROTTA[3])];
  QN.scene.gancio = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + MAPPA + '"/>';
    o += '<path d="' + G_FIUME_D + '" fill="none" stroke="' + ACQUA2 + '" stroke-width="72" stroke-linecap="round"/><path d="' + G_FIUME_D + '" fill="none" stroke="' + ACQUA + '" stroke-width="60" stroke-linecap="round"/>';
    var k = eio(P(t, A.metro1 - 0.2, A.tevere1 + 0.3 - A.metro1));
    var dd = k * G_CUM[3];
    var rd = "M " + G_ROTTA.map(function (p) { return p[0] + " " + p[1]; }).join(" L ");
    o += '<path d="' + rd + '" fill="none" stroke="' + C.ink + '" stroke-width="24" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="' + (dd + 0.01) + ' 9999"/>';
    o += '<path d="' + rd + '" fill="none" stroke="' + METRO + '" stroke-width="15" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="' + (dd + 0.01) + ' 9999"/>';
    // il trenino in testa alla linea
    if (dd > 1) {
      var seg = 0; while (seg < 2 && dd > G_CUM[seg + 1]) seg++;
      var a = G_ROTTA[seg], b = G_ROTTA[seg + 1], q = clamp((dd - G_CUM[seg]) / (G_CUM[seg + 1] - G_CUM[seg]));
      var ang = Math.atan2(b[1] - a[1], b[0] - a[0]) * 180 / Math.PI;
      o += '<g transform="translate(' + lerp(a[0], b[0], q) + ',' + lerp(a[1], b[1], q) + ') rotate(' + ang + ')"><rect x="-44" y="-20" width="88" height="40" rx="14" fill="' + METRO + '" stroke="' + C.ink + '" stroke-width="5"/><rect x="18" y="-12" width="18" height="24" rx="4" fill="#CFE6F2" stroke="' + C.ink + '" stroke-width="2"/></g>';
    }
    for (var n = 0; n < 3; n++) {
      var dn = G_CUM[n] + dist(G_ROTTA[n], G_X[n]);
      if (dd >= dn) o += numero(t, A.metro1 - 0.2 + (A.tevere1 + 0.3 - A.metro1) * (dn / G_CUM[3]) - 0.05, G_X[n], n + 1);
    }
    var l1 = popT(t, -1, 0.35), l2 = popT(t, A.metro1 + 0.5, 0.35), l3 = popT(t, A.tre1 - 0.7, 0.4);
    var th = lerp(lerp(118, 200, eo(P(t, A.metro1 + 0.45, 0.3))), 300, eo(P(t, A.tre1 - 0.72, 0.3)));
    o += '<g transform="translate(40,40) rotate(-2)">' +
      '<rect width="900" height="' + th + '" rx="26" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5" opacity="' + l1.o + '"/>' +
      G(T(36, 88, "PERCHÉ LA METRO C", { size: 62 }), "", l1.o) +
      G(T(36, 172, "CHE ARRIVERÀ A PRATI", { size: 62 }), "", l2.o) +
      G(T(36, 268, 'passerà tre volte sotto il Tevere<tspan fill="' + C.acc + '">?</tspan>', { f: "Ser", size: 52, fill: C.q }), "", l3.o) + "</g>";
    return o;
  };

  // ---------- 2 · LUOGO: il cantiere di via Barletta ----------
  QN.scene.luogo = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + SKY + '"/>' + palazzi(640);
    o += '<rect y="640" width="' + CW + '" height="260" fill="#A8A39C"/><line x1="0" y1="860" x2="' + CW + '" y2="860" stroke="#FBF7EE" stroke-width="5" stroke-dasharray="40 30"/>';
    var cn = eo(P(t, A.cantiere - 0.4, 0.8));
    o += gru(200, 150, cn, t);
    if (cn > 0) o += '<g opacity="' + cn + '">' + transenna(60, 790, 860) + '</g>';
    // il cartello della metro
    var mk = popT(t, A.stazione - 0.3, 0.4);
    if (mk.o > 0) o += '<g opacity="' + mk.o + '"><rect x="812" y="600" width="12" height="150" fill="#6B6670" stroke="' + C.ink + '" stroke-width="2"/>' +
      '<g transform="translate(818,560) scale(' + mk.s + ')"><rect x="-50" y="-50" width="100" height="100" rx="10" fill="' + LINEA_A + '" stroke="' + C.ink + '" stroke-width="5"/>' + T(0, 26, "M", { size: 72, anchor: "middle", fill: C.card }) + '</g></g>';
    // le due linee e il cambio
    var bc = popT(t, A.metroc2 - 0.2, 0.4), ba = popT(t, A.lineaA - 0.2, 0.4);
    var fa = 1 - P(t, A.nuovo - 0.5, 0.3);
    if (bc.o > 0) o += '<g opacity="' + bc.o * fa + '">' + bollo(300, 530, "C", METRO, bc.s) + '</g>';
    if (ba.o > 0) o += '<g opacity="' + ba.o * fa + '">' + bollo(600, 530, "A", LINEA_A, ba.s) + '</g>';
    var fr = P(t, A.cambio - 0.2, 0.4) * fa;
    if (fr > 0) o += '<g opacity="' + fr + '" stroke="' + C.ink + '" stroke-width="7" stroke-linecap="round" fill="none"><path d="M 385 512 L 515 512 M 495 494 L 515 512 L 495 530"/><path d="M 515 552 L 385 552 M 405 534 L 385 552 L 405 570"/></g>';
    o += QN.timbroSbatte(t, A.febbraio - 0.1, "", "FEB", "2026", C.acc);
    o += popF(t, A.barletta - 0.35, 470, 330, tag("VIA BARLETTA", C.card, C.ink, 50, 22, -3), 0.35, 0, A.stazione - 0.4);
    o += popG(t, A.ottaviano1 - 0.3, 470, 330, tag("STAZIONE OTTAVIANO", C.card, METRO2, 46, 20, 2), 0.35);
    return o;
  };

  // ---------- 3 · IL PROGETTO: da piazza Venezia a Mazzini, e la galleria sotto il fondo ----------
  QN.scene.storia = function (t) {
    var d = tratto(t);
    var cut1 = A.venti - 0.35, cut2 = A.pia - 0.6;
    var fm = 1 - P(t, cut1, 0.3) + P(t, cut2, 0.3);
    var o = "";
    if (fm > 0) {
      var m = mappa(t, { d: d, castK: P(t, A.castel - 0.3, 0.4), aK: P(t, A.ottaviano2, 0.4) }) + numeri(t, {});
      m += popF(t, A.venezia - 0.3, 790, 800, tag("PIAZZA VENEZIA", C.card, C.ink, 38, 16, -2), 0.35, 0, A.chiesa - 0.2);
      m += popF(t, A.chiesa - 0.25, 820, 640, tag("CHIESA NUOVA", C.card, METRO2, 40, 16, 2), 0.35, 0, A.pia + 0.6);
      m += popF(t, A.storico - 0.4, 800, 570, T(0, 0, "centro storico", { f: "Ser", size: 46, anchor: "middle", fill: C.qd, stroke: MAPPA, sw: 8 }), 0.35, 0, cut1);
      m += popF(t, A.pia - 0.3, 400, 770, tag("PIAZZA PIA", C.card, METRO2, 40, 16, -2), 0.35, 0, A.ottaviano2 + 0.6);
      m += popF(t, A.castel - 0.35, 560, 545, T(0, 0, "Castel Sant'Angelo", { f: "Ser", size: 42, anchor: "middle", fill: C.qd, stroke: MAPPA, sw: 8 }), 0.35, 0, A.ottaviano2 + 0.2);
      m += popF(t, A.ottaviano2 - 0.3, 300, 470, tag("OTTAVIANO", C.card, METRO2, 40, 16, 2), 0.35, 0, A.mazzini1 + 0.6);
      m += popG(t, A.mazzini1 - 0.3, 380, 300, tag("MAZZINI", C.card, METRO2, 40, 16, -2), 0.35);
      o += '<g opacity="' + clamp(fm) + '">' + m + '</g>';
    }
    var fs = P(t, cut1, 0.3) * (1 - P(t, cut2, 0.3));
    if (fs > 0) {
      // sezione: il fiume, il fondo e la galleria
      var s = '<rect width="' + CW + '" height="' + CH + '" fill="' + SKY + '"/>';
      s += '<rect y="250" width="' + CW + '" height="650" fill="' + TERRA + '"/>';
      for (var i = 0; i < 46; i++) s += '<circle cx="' + h(i) * CW + '" cy="' + (440 + h(i + 50) * 450) + '" r="' + (3 + h(i + 9) * 6) + '" fill="' + TERRA2 + '" opacity=".6"/>';
      s += '<path d="M 120 250 C 220 250 230 400 330 410 L 650 410 C 750 400 760 250 860 250 Z" fill="' + ACQUA + '" stroke="' + C.ink + '" stroke-width="4"/>';
      s += '<path d="M 120 250 C 220 250 230 400 330 410 L 650 410 C 750 400 760 250 860 250" fill="none" stroke="#6E5E4E" stroke-width="10"/>';
      for (var w = 0; w < 4; w++) s += '<path d="M ' + (300 + w * 110 + Math.sin(t * 2 + w) * 8) + ' 300 q 20 -12 40 0 t 40 0" fill="none" stroke="#FBF7EE" stroke-width="4" opacity=".8"/>';
      s += '<rect x="0" y="236" width="140" height="18" fill="#C9C4BA" stroke="' + C.ink + '" stroke-width="3"/><rect x="840" y="236" width="140" height="18" fill="#C9C4BA" stroke="' + C.ink + '" stroke-width="3"/>';
      // la galleria scavata dalla fresa, da destra a sinistra
      var gx = lerp(CW + 80, 140, eo(P(t, A.venti - 0.1, 2.0)));
      s += '<rect x="' + gx + '" y="610" width="' + (CW + 100 - gx) + '" height="130" fill="#5B4D40" stroke="' + C.ink + '" stroke-width="4"/>';
      for (var r2 = 0; r2 < 12; r2++) { var rx = gx + 60 + r2 * 90; if (rx < CW) s += '<line x1="' + rx + '" y1="612" x2="' + rx + '" y2="738" stroke="#7A6A5A" stroke-width="5"/>'; }
      var rot = t * 160;
      s += '<g transform="translate(' + gx + ',675)"><rect x="0" y="-62" width="120" height="124" fill="' + METRO + '" stroke="' + C.ink + '" stroke-width="5"/><circle r="66" fill="#8A8590" stroke="' + C.ink + '" stroke-width="5"/>' +
        '<g transform="rotate(' + rot + ')"><line x1="-60" y1="0" x2="60" y2="0" stroke="' + C.ink + '" stroke-width="6"/><line x1="0" y1="-60" x2="0" y2="60" stroke="' + C.ink + '" stroke-width="6"/><line x1="-42" y1="-42" x2="42" y2="42" stroke="' + C.ink + '" stroke-width="4"/><line x1="-42" y1="42" x2="42" y2="-42" stroke="' + C.ink + '" stroke-width="4"/></g><circle r="12" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="3"/></g>';
      // la quota: dal fondo del fiume alla galleria
      var q = eo(P(t, A.venti - 0.2, 0.7));
      if (q > 0) {
        s += '<line x1="490" y1="416" x2="490" y2="' + lerp(416, 604, q) + '" stroke="' + C.card + '" stroke-width="8"/><line x1="490" y1="416" x2="490" y2="' + lerp(416, 604, q) + '" stroke="' + C.acc + '" stroke-width="5" stroke-dasharray="14 8"/>';
        s += '<path d="M 474 432 L 490 414 L 506 432" fill="none" stroke="' + C.acc + '" stroke-width="5"/>' + (q > 0.95 ? '<path d="M 474 588 L 490 606 L 506 588" fill="none" stroke="' + C.acc + '" stroke-width="5"/>' : "");
      }
      s += popG(t, A.venti - 0.15, 730, 500, tag("+20 METRI", C.card, C.acc, 54, 22, -3), 0.35);
      s += popG(t, A.fondo - 0.4, 250, 820, T(0, 0, "sotto il fondo", { f: "Ser", size: 54, anchor: "middle", fill: C.card }), 0.35);
      o += '<g opacity="' + fs + '">' + s + '</g>';
    }
    return o;
  };

  // ---------- 4 · IL DETTAGLIO: Mazzini → Auditorium → Farnesina ----------
  QN.scene.dettaglio = function (t) {
    var cut = A.mazzini2 - 0.5;
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.card + '"/>' + QN.retino(CW, CH, 0.05);
    var a1 = 1 - P(t, cut, 0.3);
    if (a1 > 0) o += '<g opacity="' + a1 + '">' + popG(t, A.dett + 0.05, 490, 450, tag("IL DETTAGLIO", C.card, C.acc, 64, 28, -4), 0.35) + '</g>';
    var fb = P(t, cut, 0.35);
    if (fb > 0) {
      var d = tratto(t);
      var m = mappa(t, { d: d, castK: 1, aK: 1, pontiK: P(t, A.milvio - 0.6, 0.4) }) + numeri(t, { due: true, tre: true });
      m += popF(t, A.mazzini2 - 0.3, 380, 300, tag("MAZZINI", C.card, METRO2, 40, 16, -2), 0.35, 0, A.auditorium + 0.3);
      m += popF(t, A.auditorium - 0.25, 800, 510, tag("AUDITORIUM", C.card, METRO2, 40, 16, 2), 0.35, 0, A.terza + 0.6);
      m += popF(t, A.flaminio - 0.45, 800, 600, T(0, 0, "quartiere Flaminio", { f: "Ser", size: 44, anchor: "middle", fill: C.qd, stroke: MAPPA, sw: 8 }), 0.35, 0, A.terza + 0.6);
      m += popF(t, A.milvio - 0.55, 490, 830, tag("TRA PONTE MILVIO E PONTE DUCA D'AOSTA", C.card, C.ink, 34, 14, -2), 0.35, 0, A.farnesina - 0.25);
      m += popG(t, A.farnesina - 0.25, 270, 200, tag("FARNESINA", C.card, METRO2, 42, 16, -2), 0.35);
      m += popG(t, A.foro - 0.35, 270, 270, T(0, 0, "vicino al Foro Italico", { f: "Ser", size: 40, anchor: "middle", fill: C.qd, stroke: MAPPA, sw: 8 }), 0.35);
      o += '<g opacity="' + fb + '">' + m + '</g>';
    }
    return o;
  };

  // ---------- 5 · PREVISTO: 2037, e il sindaco spera nel 2036 ----------
  QN.scene.oggi = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + SKY + '"/>' + palazzi(640, 0.9);
    o += '<rect y="640" width="' + CW + '" height="260" fill="#A8A39C"/>';
    o += gru(200, 150, 1, t) + transenna(60, 790, 860);
    // il cartellone del cantiere
    o += '<g transform="translate(490,560)"><rect x="-6" y="0" width="12" height="200" fill="#6B6670"/><rect x="-250" y="-150" width="500" height="170" rx="12" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5"/>' +
      '<rect x="-228" y="-128" width="70" height="70" rx="12" fill="' + METRO + '" stroke="' + C.ink + '" stroke-width="4"/>' + T(-193, -76, "C", { size: 52, anchor: "middle", fill: C.card }) +
      '<rect x="-140" y="-118" width="360" height="16" rx="8" fill="' + C.ql + '"/><rect x="-140" y="-86" width="300" height="16" rx="8" fill="' + C.ql + '"/>' +
      '<rect x="-228" y="-38" width="456" height="30" rx="15" fill="#E7E2D6" stroke="' + C.ink + '" stroke-width="3"/><rect x="-228" y="-38" width="' + (456 * lerp(0.08, 0.16, eo(P(t, A.fine, 2)))) + '" height="30" rx="15" fill="' + METRO + '"/></g>';
    o += popF(t, A.fine - 0.3, 490, 300, tag("FINE DEI LAVORI", C.card, C.ink, 50, 22, -3), 0.35, 0, A.sindaco - 0.4);
    o += QN.timbroSbatte(t, A.y2037 - 0.1, "", "", "2037", C.acc);
    var bu = popT(t, A.sindaco - 0.25, 0.4);
    if (bu.o > 0) o += '<g opacity="' + bu.o + '" transform="translate(470,235) scale(' + bu.s + ')"><path d="M -260 -70 Q -260 -90 -240 -90 L 240 -90 Q 260 -90 260 -70 L 260 50 Q 260 70 240 70 L 40 70 L -20 120 L -10 70 L -240 70 Q -260 70 -260 50 Z" fill="#FFFDF7" stroke="' + C.ink + '" stroke-width="5"/>' +
      T(0, -18, "IL SINDACO:", { size: 40, anchor: "middle", ls: 2, fill: C.qd }) + '<g opacity="' + P(t, A.y2036 - 0.35, 0.3) + '">' + T(0, 44, "nel 2036", { f: "Ser", size: 56, anchor: "middle", fill: C.q }) + '</g></g>';
    return o;
  };

  // ---------- 6 · RISPOSTA ----------
  QN.scene.risposta = function (t) {
    var sc = 430 / CH, ox = (CW - CW * sc) / 2;
    var o = '<rect width="' + CW + '" height="430" fill="' + MAPPA + '"/>';
    var rv = P(t, A.riva2 - 0.6, 0.6);
    o += '<g transform="translate(' + ox + ',0) scale(' + sc + ')">' + mappa(t, { d: D.fa, tutte: true, castK: 1, aK: 1, pontiK: 1, rive: rv }) + '</g>';
    // gli incroci, senza numeri: solo il punto rosso
    [X1, X2, X3].forEach(function (p, n) {
      var q = popT(t, A.avanti - 0.4 + n * 0.25, 0.35);
      if (q.o > 0) o += '<circle cx="' + (ox + p[0] * sc) + '" cy="' + (p[1] * sc) + '" r="' + 16 * q.s + '" fill="' + C.acc + '" stroke="' + C.ink + '" stroke-width="4" opacity="' + q.o + '"/>';
    });
    o += '<rect width="' + ox + '" height="430" fill="' + MAPPA + '"/><rect x="' + (CW - ox) + '" width="' + ox + '" height="430" fill="' + MAPPA + '"/>';
    o += '<line x1="' + ox + '" y1="0" x2="' + ox + '" y2="430" stroke="' + C.ink + '" stroke-width="3" stroke-opacity=".3"/><line x1="' + (CW - ox) + '" y1="0" x2="' + (CW - ox) + '" y2="430" stroke="' + C.ink + '" stroke-width="3" stroke-opacity=".3"/>';
    o += '<rect y="430" width="' + CW + '" height="470" fill="' + C.card + '" opacity=".97"/><line x1="0" y1="430" x2="' + CW + '" y2="430" stroke="' + C.ink + '" stroke-width="5"/>';
    o += popG(t, A.risp - 0.05, 490, 545, QN.marchio(0, 0, 100, { anchor: "middle", maxW: 880 }), 0.35);
    o += popG(t, A.riva2 - 0.45, 490, 652, T(0, 0, "fermate su una riva e sull'altra", { f: "Ser", size: 54, fill: C.qd, anchor: "middle" }), 0.35);
    o += popG(t, A.tutte - 0.45, 490, 755, T(0, 0, "PER TOCCARLE TUTTE", { size: 56, anchor: "middle", ls: 2 }), 0.35);
    o += popG(t, A.avanti - 0.4, 490, 852, T(0, 0, "avanti e indietro", { f: "Ser", size: 64, fill: C.q, anchor: "middle" }), 0.35);
    return o;
  };
})();
