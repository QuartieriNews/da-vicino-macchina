/* ==========================================================================
   "Perché adesso?" n.1 · OSTIA — le cabine smontate e il lungomuro
   Illustrazioni della puntata. Cartolina 980 × 900 px, t = secondi del video,
   A.<ancora> = tempi delle parole (puntata.json → "ancore").
   ========================================================================== */
(function () {
  "use strict";
  var C = QN.C, A = QN.A, CW = QN.CW, CH = QN.CH;
  var clamp = QN.clamp, lerp = QN.lerp, P = QN.P, eo = QN.eo, eio = QN.eio, bk = QN.bk;
  var T = QN.T, G = QN.G, popT = QN.popT, popG = QN.popG, tag = QN.tag;

  QN.periodo = function (t) {
    if (t >= A.giugno && t < A.dett) return { testo: "GIU 2026", colore: C.qd };
    if (t >= A.ottobre && t < A.novembre) return { testo: "OTT 2026", colore: C.qd };
    if (t >= A.novembre && t < A.quelle) return { testo: "NOV 2026", colore: C.qd };
    return { testo: "OGGI", colore: C.tree2 };
  };

  // colori della puntata
  var SKY = "#E3EEF2", SEA = "#5FA2C4", SEA2 = "#4A8DB3", SEA3 = "#9CCBE0";
  var SAND = "#EBDDB5", SAND2 = "#DCC896", WALK = "#D8CDB8", WALK2 = "#C5B9A2", CREMA = "#F4EEDF";
  var CAB = ["#2F7FB0", "#3E9A7E", "#D9A441", "#C8553D", "#2F7FB0", "#7A5C9E"];
  var DUSK = "#F2B27A";

  // numeri pseudo-casuali deterministici
  function h(i) { var x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); }

  // il mare di lato, tra y0 e y1, con le onde che scorrono
  function mare(t, y0, y1) {
    var o = '<rect y="' + y0 + '" width="' + CW + '" height="' + (y1 - y0) + '" fill="' + SEA + '"/>';
    o += '<rect y="' + y0 + '" width="' + CW + '" height="8" fill="' + SEA2 + '"/>';
    for (var r = 0; r < 3; r++) {
      var y = y0 + 22 + r * (y1 - y0 - 30) / 3, off = (t * (18 + r * 8) + r * 40) % 120;
      for (var i = -1; i < 10; i++) o += '<path d="M ' + (i * 120 + off) + ' ' + y + ' q 15 -8 30 0 q 15 8 30 0" fill="none" stroke="' + SEA3 + '" stroke-width="4" stroke-linecap="round" opacity=".8"/>';
    }
    return o;
  }

  // una cabina vista di fronte: base al centro in (x, base), larga w, alta hh
  function cabina(x, base, w, hh, col, o) {
    o = o || {};
    var x0 = x - w / 2, y0 = base - hh, s = '<g>';
    s += '<rect x="' + x0 + '" y="' + y0 + '" width="' + w + '" height="' + hh + '" fill="' + CREMA + '"/>';
    for (var i = 0; i < 6; i += 2) s += '<rect x="' + (x0 + i * w / 6) + '" y="' + y0 + '" width="' + w / 6 + '" height="' + hh + '" fill="' + col + '"/>';
    s += '<rect x="' + (x - w * 0.2) + '" y="' + (base - hh * 0.66) + '" width="' + w * 0.4 + '" height="' + hh * 0.66 + '" fill="' + C.ink + '" opacity=".18"/>';
    s += '<rect x="' + x0 + '" y="' + y0 + '" width="' + w + '" height="' + hh + '" fill="none" stroke="' + C.ink + '" stroke-width="3"/>';
    s += '<path d="M ' + (x0 - 6) + ' ' + y0 + ' L ' + x + ' ' + (y0 - hh * 0.16) + ' L ' + (x0 + w + 6) + ' ' + y0 + ' Z" fill="' + col + '" stroke="' + C.ink + '" stroke-width="3" stroke-linejoin="round"/>';
    if (o.num) s += T(x, y0 + hh * 0.22, o.num, { f: "Int", size: Math.max(16, w * 0.18), fill: C.ink, anchor: "middle", weight: 800 });
    return s + '</g>';
  }

  // un pannello verticale a strisce (per la cabina che si smonta)
  function pannello(x0, y0, w, hh, col, k) {
    var s = '<rect x="' + x0 + '" y="' + y0 + '" width="' + w + '" height="' + hh + '" fill="' + (k % 2 ? CREMA : col) + '" stroke="' + C.ink + '" stroke-width="3"/>';
    return s + '<line x1="' + (x0 + w / 2) + '" y1="' + (y0 + 10) + '" x2="' + (x0 + w / 2) + '" y2="' + (y0 + hh - 10) + '" stroke="' + C.ink + '" stroke-opacity=".15" stroke-width="3"/>';
  }

  // rete metallica tra due x, dal suolo fino a hh
  function rete(xa, xb, base, hh, op) {
    var s = '<g opacity="' + op + '">';
    for (var x = xa; x < xb; x += 26) {
      s += '<line x1="' + x + '" y1="' + base + '" x2="' + Math.min(xb, x + hh) + '" y2="' + (base - Math.min(hh, xb - x)) + '" stroke="#7C8A93" stroke-width="2.5"/>';
      s += '<line x1="' + Math.min(xb, x + 26) + '" y1="' + base + '" x2="' + Math.max(xa, x + 26 - hh) + '" y2="' + (base - Math.min(hh, x + 26 - xa)) + '" stroke="#7C8A93" stroke-width="2.5"/>';
    }
    s += '<line x1="' + xa + '" y1="' + (base - hh) + '" x2="' + xb + '" y2="' + (base - hh) + '" stroke="#5E6A72" stroke-width="5"/>';
    for (x = xa; x <= xb; x += 120) s += '<rect x="' + (x - 4) + '" y="' + (base - hh - 6) + '" width="8" height="' + (hh + 6) + '" fill="#5E6A72"/>';
    return s + '</g>';
  }

  // cancello chiuso (centro x, base), largo w, alto hh, k 0..1 = quanto è chiuso
  function cancello(x, base, w, hh, k) {
    var s = '<g>', half = w / 2 * k;
    [-1, 1].forEach(function (d) {
      var xa = d < 0 ? x - w / 2 : x + w / 2 - half;
      s += '<rect x="' + xa + '" y="' + (base - hh) + '" width="' + half + '" height="' + hh + '" fill="none" stroke="' + C.ink + '" stroke-width="5"/>';
      for (var i = 1; i < 6; i++) s += '<line x1="' + (xa + i * half / 6) + '" y1="' + (base - hh) + '" x2="' + (xa + i * half / 6) + '" y2="' + base + '" stroke="' + C.ink + '" stroke-width="4"/>';
    });
    s += '<rect x="' + (x - w / 2 - 10) + '" y="' + (base - hh - 14) + '" width="10" height="' + (hh + 14) + '" fill="' + C.ink + '"/><rect x="' + (x + w / 2) + '" y="' + (base - hh - 14) + '" width="10" height="' + (hh + 14) + '" fill="' + C.ink + '"/>';
    return s + '</g>';
  }

  // una persona vista di lato, in piedi su (x, base), alta hh
  function persona(x, base, hh, op) {
    var r = hh * 0.1;
    return '<g opacity="' + op + '"><circle cx="' + x + '" cy="' + (base - hh + r) + '" r="' + r + '" fill="' + C.ink + '"/>' +
      '<path d="M ' + (x - hh * 0.12) + ' ' + (base - hh * 0.38) + ' L ' + (x - hh * 0.11) + ' ' + (base - hh * 0.74) + ' Q ' + x + ' ' + (base - hh * 0.8) + ' ' + (x + hh * 0.11) + ' ' + (base - hh * 0.74) +
      ' L ' + (x + hh * 0.12) + ' ' + (base - hh * 0.38) + ' Z" fill="' + C.ink + '"/>' +
      '<rect x="' + (x - hh * 0.09) + '" y="' + (base - hh * 0.4) + '" width="' + hh * 0.07 + '" height="' + hh * 0.4 + '" fill="' + C.ink + '"/><rect x="' + (x + hh * 0.02) + '" y="' + (base - hh * 0.4) + '" width="' + hh * 0.07 + '" height="' + hh * 0.4 + '" fill="' + C.ink + '"/></g>';
  }

  // strada vista di lato, con le strisce che scorrono
  function strada(t, y0) {
    var o = '<rect y="' + y0 + '" width="' + CW + '" height="' + (CH - y0) + '" fill="' + C.asph + '"/>';
    for (var i = 0; i < 9; i++) o += '<rect x="' + (i * 130 - ((t * 40) % 130)) + '" y="' + (y0 + (CH - y0) * 0.5) + '" width="70" height="10" fill="' + C.line + '" opacity=".8"/>';
    return o;
  }

  // targhetta con testo in corsivo su cartoncino (centrata in 0,0)
  function cartellino(testo, size, col, w) {
    w = w || testo.length * size * 0.46 + 70;
    return '<rect x="' + -w / 2 + '" y="' + -size * 1.05 + '" width="' + w + '" height="' + size * 1.5 + '" rx="22" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="4"/>' +
      T(0, size * 0.12, testo, { f: "Ser", size: size, fill: col || C.qd, anchor: "middle" });
  }

  // ---------- la costa vista dall'alto (scene 3 e 6) ----------
  var VARCHI = [130, 370, 610, 850];
  // tratti di spiaggia tra un varco e l'altro: [da, a, libero col piano]
  var TRATTI = [[0, 130, false], [130, 370, true], [370, 610, false], [610, 850, true], [850, 980, true]];
  // stabilimenti (dentro i tratti in concessione): [da, a, colore]
  var LIDI = [[12, 118, 0], [140, 245, 1], [255, 360, 2], [382, 490, 3], [500, 598, 1], [622, 730, 5], [740, 840, 0], [862, 970, 2]];
  var SH = 330, RD = 520; // battigia, inizio del lungomare

  function costa(t, o) {
    o = o || {};
    var s = '<rect width="' + CW + '" height="' + SH + '" fill="' + SEA + '"/>';
    for (var r = 0; r < 4; r++) for (var i = -1; i < 9; i++) {
      var x = i * 130 + ((t * 14 + r * 47) % 130), y = 50 + r * 72;
      s += '<path d="M ' + x + ' ' + y + ' q 16 -9 32 0 q 16 9 32 0" fill="none" stroke="' + SEA3 + '" stroke-width="4" stroke-linecap="round" opacity=".75"/>';
    }
    s += '<path d="M 0 ' + SH + ' ' + Array.apply(null, { length: 25 }).map(function (_, k) { return 'Q ' + (k * 40 + 20) + ' ' + (SH - 10 + Math.sin(t * 2 + k) * 4) + ' ' + (k * 40 + 40) + ' ' + SH; }).join(' ') + ' L 980 ' + (SH + 14) + ' L 0 ' + (SH + 14) + ' Z" fill="#F6F1E4"/>';
    s += '<rect y="' + (SH + 10) + '" width="' + CW + '" height="' + (RD - SH - 10) + '" fill="' + SAND + '"/>';
    // città
    s += '<rect y="' + RD + '" width="' + CW + '" height="' + (CH - RD) + '" fill="' + C.past2 + '"/>';
    s += '<rect y="' + RD + '" width="' + CW + '" height="70" fill="' + C.asph + '"/>';
    for (i = 0; i < 9; i++) s += '<rect x="' + (i * 120 - ((t * 30) % 120)) + '" y="' + (RD + 32) + '" width="60" height="6" fill="' + C.line + '" opacity=".75"/>';
    for (i = 0; i < 6; i++) for (var j = 0; j < 3; j++) s += '<rect x="' + (20 + i * 165) + '" y="' + (RD + 92 + j * 100) + '" width="140" height="78" rx="8" fill="' + C.past + '" stroke="' + C.ink + '" stroke-opacity=".12" stroke-width="3"/>';
    // spiaggia libera (col piano)
    var lib = o.libera || 0;
    TRATTI.forEach(function (tr) {
      if (!tr[2] || lib <= 0) return;
      s += '<rect x="' + tr[0] + '" y="' + (SH + 14) + '" width="' + (tr[1] - tr[0]) + '" height="' + (RD - SH - 14) + '" fill="#F3E9C7" opacity="' + lib + '"/>';
      for (var k = 0; k < 5; k++) {
        var tx = tr[0] + 20 + h(tr[0] + k) * (tr[1] - tr[0] - 60), ty = SH + 40 + h(tr[0] + k + 9) * 110;
        s += '<rect x="' + tx + '" y="' + ty + '" width="34" height="18" rx="4" fill="' + CAB[k % 6] + '" opacity="' + lib + '" transform="rotate(' + (h(k + tr[0]) * 40 - 20) + ' ' + tx + ' ' + ty + ')"/>';
      }
    });
    // stabilimenti: righe di ombrelloni e, verso la strada, le cabine
    LIDI.forEach(function (L, n) {
      var libero = TRATTI.some(function (tr) { return tr[2] && L[0] >= tr[0] && L[1] <= tr[1]; });
      var op = libero ? 1 - lib : 1;
      if (op <= 0) return;
      var g = '<g opacity="' + op + '">';
      g += '<rect x="' + L[0] + '" y="' + (SH + 16) + '" width="' + (L[1] - L[0]) + '" height="' + (RD - SH - 18) + '" fill="' + SAND2 + '" opacity=".55"/>';
      for (var a = 0; a < 3; a++) for (var b = 0; b < Math.floor((L[1] - L[0]) / 32); b++)
        g += '<circle cx="' + (L[0] + 18 + b * 32) + '" cy="' + (SH + 38 + a * 34) + '" r="11" fill="' + CAB[(n + a) % 6] + '" opacity=".85"/>';
      // cabine (quadratini). o.via = quali stabilimenti le hanno già tolte
      var tolte = o.via ? o.via(n) : 0;
      for (b = 0; b < Math.floor((L[1] - L[0] - 6) / 18); b++) {
        var cx = L[0] + 4 + b * 18, cy = RD - 34;
        if (tolte >= 1) g += '<rect x="' + cx + '" y="' + cy + '" width="14" height="26" fill="none" stroke="' + C.ink + '" stroke-opacity=".3" stroke-width="2" stroke-dasharray="4 3"/>';
        else g += '<rect x="' + cx + '" y="' + (cy - 30 * tolte) + '" width="14" height="26" fill="' + CAB[n % 6] + '" stroke="' + C.ink + '" stroke-width="2" opacity="' + (1 - tolte) + '"/>';
      }
      s += g + '</g>';
    });
    // varchi
    var vv = o.varchi || [];
    VARCHI.forEach(function (x, k) {
      var v = vv[k] || 0;
      if (v <= 0) return;
      var hh = (RD - SH) * eo(v);
      s += '<rect x="' + (x - 14) + '" y="' + (RD - hh) + '" width="28" height="' + hh + '" fill="' + C.card + '" stroke="' + C.q + '" stroke-width="4"/>';
      s += '<path d="M ' + x + ' ' + (RD - hh + 6) + ' l -9 16 h 18 z" fill="' + C.q + '"/>';
      s += '<circle cx="' + x + '" cy="' + (RD + 35) + '" r="' + 16 * clamp(v * 2) + '" fill="' + C.q + '" stroke="' + C.ink + '" stroke-width="3"/>';
    });
    return s;
  }

  // ---------- 1 · GANCIO: il muro di cabine e la domanda ----------
  QN.scene.gancio = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + SKY + '"/>';
    o += mare(t, 430, 530) + '<rect y="530" width="' + CW + '" height="170" fill="' + SAND + '"/>';
    var up = eio(P(t, A.smontando - 0.05, 1.1));
    for (var i = 0; i < 8; i++) {
      var x = 61 + i * 122, lift = (i === 3 || i === 4) ? up : 0;
      if (lift >= 1) continue;
      o += '<g transform="translate(0,' + (-620 * lift) + ')" opacity="' + (1 - lift) + '">' + cabina(x, 690, 116, 230, CAB[i % 6]) + '</g>';
      if (lift > 0) o += '<line x1="' + x + '" y1="0" x2="' + x + '" y2="' + (690 - 230 * 1.16 - 620 * lift) + '" stroke="' + C.ink + '" stroke-width="3"/>';
    }
    o += '<rect y="690" width="' + CW + '" height="70" fill="' + WALK + '"/><rect y="690" width="' + CW + '" height="8" fill="' + WALK2 + '"/>';
    o += strada(t, 760);
    var l1 = popT(t, -1, 0.35), l2 = popT(t, A.smontando - 0.12, 0.35), l3 = popT(t, A.cabine - 0.1, 0.4);
    var th = lerp(lerp(128, 214, eo(P(t, A.smontando - 0.16, 0.3))), 318, eo(P(t, A.cabine - 0.12, 0.3)));
    o += '<g transform="translate(40,40) rotate(-2)">' +
      '<rect width="900" height="' + th + '" rx="26" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5" opacity="' + l1.o + '"/>' +
      G(T(36, 92, "PERCHÉ A OSTIA", { size: 74 }), "", l1.o) +
      G(T(36, 180, "STANNO SMONTANDO", { size: 74 }), "", l2.o) +
      G(T(36, 282, 'le cabine<tspan fill="' + C.acc + '">?</tspan>', { f: "Ser", size: 100, fill: C.q }), "", l3.o) + "</g>";
    return o;
  };

  // ---------- 2 · LUOGO: il lungomare e il lungomuro ----------
  QN.scene.luogo = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + SKY + '"/>';
    o += '<circle cx="800" cy="210" r="58" fill="#F4D27A" opacity=".9"/>';
    o += mare(t, 290, 400) + '<rect y="400" width="' + CW + '" height="200" fill="' + SAND + '"/>';
    // le cabine arrivano una dopo l'altra
    for (var i = 0; i < 8; i++) {
      var k = P(t, A.fila - 0.15 + i * 0.09, 0.35);
      if (k <= 0) continue;
      var sy = bk(k);
      o += '<g transform="translate(0,600) scale(1,' + sy + ') translate(0,-600)" opacity="' + clamp(k * 3) + '">' + cabina(61 + i * 122, 600, 104, 250, CAB[(i + 2) % 6]) + '</g>';
    }
    // reti davanti
    var rp = eo(P(t, A.reti - 0.1, 0.6));
    if (rp > 0) o += '<g clip-path="none">' + rete(0, CW * rp, 600, 120, 1) + '</g>';
    // cancelli
    [245, 735].forEach(function (x, j) {
      var c = P(t, A.cancelli - 0.1 + j * 0.15, 0.5);
      if (c > 0) o += '<g opacity="' + clamp(c * 3) + '">' + cancello(x, 600, 110, 160, eo(c)) + '</g>';
    });
    o += '<rect y="600" width="' + CW + '" height="80" fill="' + WALK + '"/><rect y="600" width="' + CW + '" height="8" fill="' + WALK2 + '"/>';
    o += strada(t, 680);
    o += QN.auto(lerp(1100, -120, ((t - A.siamo) / 7) % 1), 790, 1.4, CAB[0]);
    // la persona sul marciapiede che cerca il mare
    var pp = P(t, A.mare - 0.4, 0.4);
    if (pp > 0) {
      o += persona(170, 660, 170, clamp(pp * 2));
      var q = popT(t, A.mare - 0.1, 0.4);
      if (q.o > 0) o += '<g opacity="' + q.o + '" transform="translate(240,430) scale(' + q.s + ')"><circle r="44" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="4"/><circle cx="-34" cy="54" r="9" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="3"/>' + T(0, 22, "?", { size: 64, fill: C.acc, anchor: "middle" }) + '</g>';
    }
    // testi in alto, uno alla volta
    var a1 = 1 - P(t, A.decenni - 0.2, 0.25);
    if (a1 > 0) o += '<g opacity="' + a1 + '">' + popG(t, A.siamo + 0.1, 400, 120, tag("IL LUNGOMARE DI OSTIA", C.card, C.q, 50, 24, -2), 0.35) + '</g>';
    var a2 = 1 - P(t, A.lungomuro - 0.2, 0.25);
    if (a2 > 0) o += '<g opacity="' + a2 + '">' + popG(t, A.decenni - 0.1, 400, 120, tag("PER DECENNI", C.card, C.ink, 54, 26, 2), 0.35) + '</g>';
    var lm = popT(t, A.lungomuro - 0.08, 0.32);
    if (lm.o > 0) o += '<g opacity="' + lm.o + '" transform="translate(400,125) rotate(-3) scale(' + lerp(1.8, 1, eo(P(t, A.lungomuro - 0.08, 0.32))) + ')">' + tag("IL LUNGOMURO", C.card, C.acc, 76, 30, 0) + '</g>';
    o += popG(t, A.vede - 0.6, 600, 800, cartellino("il mare quasi non si vede", 52, C.qd, 680), 0.4);
    return o;
  };

  // ---------- 3 · IL PIANO: varchi ogni 300 metri, più di metà libera ----------
  QN.scene.piano = function (t) {
    var vv = VARCHI.map(function (x, k) { return P(t, A.varco - 0.1 + k * 0.22, 0.45); });
    var o = costa(t, { varchi: vv, libera: eo(P(t, A.meta - 0.1, 0.7)) });
    // la misura dei 300 metri tra due varchi
    var m = eo(P(t, A.trecento - 0.2, 0.5));
    if (m > 0) {
      var xa = 370, xb = lerp(370, 610, m), y = 268;
      o += '<line x1="' + xa + '" y1="' + y + '" x2="' + xb + '" y2="' + y + '" stroke="' + C.card + '" stroke-width="6"/>';
      o += '<line x1="' + xa + '" y1="' + (y - 18) + '" x2="' + xa + '" y2="' + (y + 18) + '" stroke="' + C.card + '" stroke-width="6"/>';
      if (m > 0.95) o += '<line x1="610" y1="' + (y - 18) + '" x2="610" y2="' + (y + 18) + '" stroke="' + C.card + '" stroke-width="6"/>';
    }
    o += popG(t, A.trecento + 0.05, 490, 214, tag("300 METRI", C.ink, C.card, 46, 22, 0), 0.35);
    o += QN.timbroSbatte(t, A.giugno + 0.08, "16", "GIU", "2026", C.acc, 830, 140);
    var a1 = 1 - P(t, A.meta - 0.25, 0.25);
    if (a1 > 0) o += '<g opacity="' + a1 + '">' + popG(t, A.arenili - 0.25, 490, 770, tag("IL PIANO DEGLI ARENILI", C.card, C.q, 56, 26, -2), 0.4) + '</g>';
    var a2 = 1 - P(t, A.trecento - 0.3, 0.25);
    if (a2 > 0) o += '<g opacity="' + a2 + '">' + popG(t, A.varco + 0.1, 490, 214, tag("VARCHI PUBBLICI", C.ink, C.card, 46, 22, 0), 0.35) + '</g>';
    o += popG(t, A.meta + 0.05, 490, 770, tag("PIÙ DI METÀ LIBERA", C.card, C.ink, 62, 28, -2), 0.4);
    return o;
  };

  // ---------- 4 · IL DETTAGLIO: le cabine sono stagionali ----------
  QN.scene.stagionali = function (t) {
    var dusk = eo(P(t, A.estate - 0.3, 1.2));
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + SKY + '"/><rect width="' + CW + '" height="' + CH + '" fill="' + DUSK + '" opacity="' + dusk * 0.55 + '"/>';
    var sy = lerp(190, 470, dusk);
    o += '<circle cx="770" cy="' + sy + '" r="62" fill="' + (dusk > 0.5 ? "#F09A5B" : "#F4D27A") + '"/>';
    o += mare(t, 400, 480) + '<rect y="480" width="' + CW + '" height="420" fill="' + SAND + '"/>';
    o += '<rect y="480" width="' + CW + '" height="420" fill="' + DUSK + '" opacity="' + dusk * 0.18 + '"/>';
    // migliaia di cabine, sullo sfondo
    for (var i = 0; i < 14; i++) {
      var k = P(t, A.migliaia - 0.15 + i * 0.05, 0.3);
      if (k <= 0) continue;
      var x = 40 + i * 69, row = i % 2;
      o += '<g opacity="' + clamp(k * 3) * (1 - P(t, A.smontate + 0.6, 0.6)) + '" transform="translate(0,' + (lerp(30, 0, eo(k))) + ')">' + cabina(x, 560 + row * 40, 52, 70, CAB[i % 6]) + '</g>';
    }
    // la cabina grande che si smonta: 4 pannelli che si abbattono, il tetto che scende
    var x0 = 340, base = 830, w = 300, hh = 330, pw = w / 4;
    var sm = [0, 1, 2, 3].map(function (j) { return eio(P(t, A.smontate - 0.15 + [0.25, 0, 0.12, 0.37][j], 0.55)); });
    var tetto = eio(P(t, A.smontate + 0.1, 0.6));
    for (var j = 0; j < 4; j++) {
      var px = x0 + j * pw, dir = j < 2 ? -1 : 1, pivot = j < 2 ? px : px + pw;
      o += '<g transform="rotate(' + (dir * 90 * sm[j]) + ' ' + pivot + ' ' + base + ')">' + pannello(px, base - hh, pw, hh, CAB[3], j) + '</g>';
    }
    var ty = lerp(base - hh, base - 30, tetto);
    o += '<path d="M ' + (x0 - 8) + ' ' + ty + ' L ' + (x0 + w / 2) + ' ' + (ty - hh * 0.16 * (1 - tetto)) + ' L ' + (x0 + w + 8) + ' ' + ty + ' Z" fill="' + CAB[3] + '" stroke="' + C.ink + '" stroke-width="4" stroke-linejoin="round"/>';
    // testi
    var a1 = 1 - P(t, A.migliaia - 0.2, 0.25);
    if (a1 > 0) o += '<g opacity="' + a1 + '">' + popG(t, A.dett + 0.05, 250, 110, tag("IL DETTAGLIO", C.card, C.acc, 52, 24, -4), 0.35) + '</g>';
    var a2 = 1 - P(t, A.stagionali - 0.2, 0.25);
    if (a2 > 0) o += '<g opacity="' + a2 + '">' + popG(t, A.migliaia - 0.05, 330, 110, tag("MIGLIAIA DI CABINE", C.card, C.q, 52, 24, -3), 0.35) + '</g>';
    o += popG(t, A.stagionali - 0.05, 300, 110, tag("STAGIONALI", C.card, C.q, 62, 28, -3), 0.4);
    o += popG(t, A.estate - 0.3, 360, 238, cartellino("a fine estate…", 58, C.qd, 470), 0.35);
    o += popG(t, A.smontate - 0.1, 490, 360, tag("VANNO SMONTATE", C.acc, C.card, 52, 24, 2), 0.35);
    return o;
  };

  // ---------- 5 · LA LETTERA DEL COMUNE: rinnovo a rischio ----------
  QN.scene.lettera = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.ql + '"/>' + QN.retino(CW, CH, 0.06);
    var k = popT(t, A.ottobre - 0.25, 0.45);
    if (k.o <= 0) return o;
    var L = '<rect x="-330" y="-380" width="660" height="760" rx="10" fill="#FFFDF7" stroke="' + C.ink + '" stroke-width="5"/>';
    L += '<circle cx="-250" cy="-300" r="40" fill="none" stroke="' + C.qd + '" stroke-width="5"/>' + T(-250, -288, "RC", { size: 34, fill: C.qd, anchor: "middle" });
    L += T(-190, -300, "ROMA CAPITALE", { size: 46, fill: C.ink });
    L += T(-190, -252, "Dipartimento Patrimonio", { f: "Ser", size: 40, fill: C.qd });
    L += '<line x1="-290" y1="-215" x2="290" y2="-215" stroke="' + C.ink + '" stroke-opacity=".3" stroke-width="3"/>';
    L += T(290, -160, "20 ottobre 2026", { f: "Int", size: 36, fill: C.ink, anchor: "end", weight: 700 });
    var c = P(t, A.concessionari - 0.25, 0.4);
    L += T(-290, -88, "Ai concessionari", { f: "Ser", size: 50, fill: C.q, op: clamp(c * 2) });
    for (var i = 0; i < 6; i++) {
      var wl = [540, 500, 560, 470, 530, 320][i] * eo(P(t, A.ottobre + 0.3 + i * 0.25, 0.5));
      if (wl > 0) L += '<rect x="-290" y="' + (-30 + i * 52) + '" width="' + wl + '" height="16" rx="8" fill="' + C.ink + '" opacity=".16"/>';
    }
    o += '<g opacity="' + k.o + '" transform="translate(490,470) rotate(-2) scale(' + k.s + ')">' + L + '</g>';
    // il timbro rosso
    var st = P(t, A.rischia - 0.05, 0.3);
    if (st > 0) {
      var sc = lerp(2.4, 1, eo(st));
      o += '<g opacity="' + clamp(st * 4) + '" transform="translate(500,650) rotate(-10) scale(' + sc + ')"><rect x="-300" y="-82" width="600" height="150" rx="16" fill="' + C.card + '" fill-opacity=".85" stroke="' + C.acc + '" stroke-width="9"/><rect x="-286" y="-68" width="572" height="122" rx="10" fill="none" stroke="' + C.acc + '" stroke-width="3"/>' +
        T(0, 10, "RINNOVO A RISCHIO", { size: 66, fill: C.acc, anchor: "middle", ls: 3 }) + '</g>';
    }
    return o;
  };

  // ---------- 6 · NOVEMBRE: i controlli, due stabilimenti ----------
  var SEGNALATI = [0, 4]; // due stabilimenti con le cabine ancora in piedi (posizioni indicative)
  QN.scene.controlli = function (t) {
    var o = costa(t, {
      varchi: [1, 1, 1, 1], libera: 1,
      via: function (n) { return SEGNALATI.indexOf(n) >= 0 ? 0 : 1; }
    });
    // la lente che passa lungo la spiaggia
    var lp = eio(P(t, A.controlli - 0.2, 1.6)), lx = lerp(900, 80, lp), ly = 445;
    var lo = 1 - P(t, A.piedi + 0.2, 0.4);
    if (P(t, A.controlli - 0.3, 0.3) > 0 && lo > 0) o += '<g opacity="' + Math.min(lo, P(t, A.controlli - 0.3, 0.3)) + '" transform="translate(' + lx + ',' + ly + ')"><circle r="78" fill="' + C.card + '" fill-opacity=".2" stroke="' + C.ink + '" stroke-width="10"/><line x1="56" y1="56" x2="110" y2="110" stroke="' + C.ink + '" stroke-width="18" stroke-linecap="round"/></g>';
    // i due cerchi rossi
    SEGNALATI.forEach(function (n, j) {
      var L = LIDI[n], q = popT(t, A.due + 0.05 + j * 0.25, 0.4);
      if (q.o > 0) o += '<g opacity="' + q.o + '" transform="translate(' + (L[0] + L[1]) / 2 + ',' + (RD - 22) + ') scale(' + q.s + ')"><ellipse rx="' + ((L[1] - L[0]) / 2 + 18) + '" ry="44" fill="none" stroke="' + C.acc + '" stroke-width="8"/></g>';
    });
    o += popG(t, A.due + 0.05, 330, 214, tag("2 STABILIMENTI", C.card, C.acc, 52, 24, -3), 0.35);
    var a1 = 1 - P(t, A.piedi - 0.3, 0.25);
    if (a1 > 0) o += '<g opacity="' + a1 + '">' + popG(t, A.novembre + 0.05, 490, 770, tag("I CONTROLLI", C.card, C.q, 62, 28, -2), 0.4) + '</g>';
    var a2 = 1 - P(t, A.procura - 0.3, 0.25);
    if (a2 > 0) o += '<g opacity="' + a2 + '">' + popG(t, A.piedi - 0.25, 490, 770, cartellino("cabine ancora in piedi", 54, C.qd, 650), 0.4) + '</g>';
    var pr = P(t, A.procura - 0.1, 0.3);
    if (pr > 0) o += '<g opacity="' + clamp(pr * 4) + '" transform="translate(490,770) rotate(-3) scale(' + lerp(1.8, 1, eo(pr)) + ')">' + tag("SEGNALATI ALLA PROCURA", C.card, C.ink, 52, 26, 0) + '</g>';
    return o;
  };

  // ---------- 7 · LE REGOLE: cabine in regola, recinzioni basse, metà fronte libera ----------
  QN.scene.regole = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + SKY + '"/>';
    o += mare(t, 250, 380) + '<rect y="380" width="' + CW + '" height="310" fill="' + SAND + '"/>';
    // la metà aperta sul mare: un luccichio
    var mt = eo(P(t, A.meta2 - 0.1, 0.6));
    if (mt > 0) for (var s = 0; s < 6; s++) {
      var sx = 540 + s * 70, sh = 0.5 + 0.5 * Math.sin(t * 5 + s * 1.7);
      o += '<path d="M ' + sx + ' 300 l 6 -14 l 6 14 l 14 6 l -14 6 l -6 14 l -6 -14 l -14 -6 z" fill="#FFFFFF" opacity="' + mt * sh + '"/>';
    }
    // le cabine in regola tornano (metà sinistra)
    [95, 210, 325, 440].forEach(function (x, i) {
      var k = P(t, A.tornare - 0.45 + i * 0.12, 0.45);
      if (k <= 0) return;
      o += '<g transform="translate(0,' + lerp(-520, 0, bk(k)) + ')" opacity="' + clamp(k * 3) + '">' + cabina(x, 610, 104, 170, CAB[i % 6]) + '</g>';
      var ck = popT(t, A.tornare - 0.2 + i * 0.12, 0.35);
      if (ck.o > 0 && t < A.piano2) o += '<g opacity="' + ck.o * (1 - P(t, A.piano2 - 0.3, 0.3)) + '" transform="translate(' + x + ',412) scale(' + ck.s + ')"><circle r="26" fill="' + C.tree2 + '" stroke="' + C.ink + '" stroke-width="3"/><path d="M -12 0 l 8 9 l 16 -18" fill="none" stroke="' + C.card + '" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></g>';
    });
    // la recinzione bassa
    var rp = eo(P(t, A.recinzioni - 0.2, 0.7));
    if (rp > 0) o += rete(0, CW * rp, 690, 163, 1);
    o += '<rect y="690" width="' + CW + '" height="70" fill="' + WALK + '"/><rect y="690" width="' + CW + '" height="8" fill="' + WALK2 + '"/>';
    o += strada(t, 760);
    // la persona che guarda il mare oltre la recinzione
    o += persona(880, 740, 280, clamp(P(t, A.recinzioni, 0.4) * 2));
    // il metro: 1,10 m
    var mm = eo(P(t, A.metro - 0.25, 0.5));
    if (mm > 0) {
      var y1 = lerp(690, 527, mm);
      o += '<rect x="722" y="' + y1 + '" width="22" height="' + (690 - y1) + '" fill="#F4D27A" stroke="' + C.ink + '" stroke-width="3"/>';
      for (var i = 1; i < 11; i++) { var ty = 690 - i * 16.3; if (ty >= y1) o += '<line x1="722" y1="' + ty + '" x2="' + (i % 5 ? 732 : 740) + '" y2="' + ty + '" stroke="' + C.ink + '" stroke-width="2"/>'; }
    }
    o += popG(t, A.metro + 0.05, 630, 470, tag("1,10 m", C.card, C.ink, 50, 22, -3), 0.35);
    // il fronte diviso a metà
    var br = eo(P(t, A.meta2 - 0.15, 0.5));
    if (br > 0) {
      o += '<path d="M 40 226 L 40 210 L ' + lerp(40, 478, br) + ' 210" fill="none" stroke="' + C.ink + '" stroke-width="5"/>';
      o += '<path d="M 502 226 L 502 210 L ' + lerp(502, 940, br) + ' 210" fill="none" stroke="' + C.q + '" stroke-width="6"/>';
    }
    var a1 = 1 - P(t, A.piano2 - 0.25, 0.25);
    if (a1 > 0) o += '<g opacity="' + a1 + '">' + popG(t, A.quelle + 0.05, 490, 110, tag("IN REGOLA? TORNANO", C.card, C.tree2, 54, 26, -2), 0.35) + '</g>';
    var a2 = 1 - P(t, A.meta2 - 0.3, 0.25);
    if (a2 > 0) o += '<g opacity="' + a2 + '">' + popG(t, A.piano2 - 0.1, 490, 110, tag("COL NUOVO PIANO", C.card, C.q, 56, 26, 2), 0.35) + '</g>';
    o += popG(t, A.meta2 + 0.05, 490, 110, cartellino("metà fronte aperta sul mare", 50, C.q, 720), 0.4);
    return o;
  };

  // ---------- 8 · RISPOSTA: perché adesso? ----------
  QN.scene.risposta = function (t) {
    var o = '<rect width="' + CW + '" height="440" fill="' + SKY + '"/>';
    o += '<circle cx="820" cy="80" r="44" fill="#F4D27A"/>';
    o += mare(t, 150, 250) + '<rect y="250" width="' + CW + '" height="130" fill="' + SAND + '"/>';
    // il lungomuro scende e il mare si rivede
    var gi = eio(P(t, A.mare4 - 0.4, 1.0));
    for (var i = 0; i < 8; i++) {
      var d = clamp(gi * 1.4 - i * 0.05);
      if (d >= 1) continue;
      o += '<g transform="translate(0,' + 260 * d + ')" opacity="' + (1 - d) + '">' + cabina(61 + i * 122, 380, 112, 190, CAB[(i + 1) % 6]) + '</g>';
    }
    if (gi > 0) for (var s = 0; s < 7; s++) {
      var sx = 70 + s * 140, sh = 0.5 + 0.5 * Math.sin(t * 5 + s * 1.3);
      o += '<path d="M ' + sx + ' 190 l 6 -14 l 6 14 l 14 6 l -14 6 l -6 14 l -6 -14 l -14 -6 z" fill="#FFFFFF" opacity="' + gi * sh + '"/>';
    }
    o += '<rect y="380" width="' + CW + '" height="60" fill="' + WALK + '"/>';
    o += '<rect y="430" width="' + CW + '" height="470" fill="' + C.card + '" opacity=".97"/><line x1="0" y1="430" x2="' + CW + '" y2="430" stroke="' + C.ink + '" stroke-width="5"/>';
    o += popG(t, A.risp - 0.05, 490, 545, QN.marchio(0, 0, 100, { anchor: "middle", maxW: 880 }), 0.35);
    o += popG(t, A.regola2 - 0.25, 490, 652, T(0, 0, "la regola c'era già", { f: "Ser", size: 72, fill: C.q, anchor: "middle" }), 0.35);
    o += popG(t, A.aspetta - 0.25, 490, 752, T(0, 0, "IL PIANO ASPETTA", { size: 76, anchor: "middle", ls: 3 }), 0.35);
    o += popG(t, A.mare4 - 0.2, 490, 850, T(0, 0, "e il mare si rivede", { f: "Ser", size: 66, fill: C.tree2, anchor: "middle" }), 0.35);
    return o;
  };
})();
