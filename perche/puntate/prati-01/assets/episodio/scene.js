/* ==========================================================================
   "Perché così?" n.1 · PRATI — il Cupolone che dalle strade non si vede
   Leggenda o verità. Cartolina 980 × 900 px, t = secondi del video.
   ========================================================================== */
(function () {
  "use strict";
  var C = QN.C, A = QN.A, CW = QN.CW, CH = QN.CH;
  var clamp = QN.clamp, lerp = QN.lerp, P = QN.P, eo = QN.eo, eio = QN.eio, bk = QN.bk;
  var T = QN.T, G = QN.G, popT = QN.popT, popG = QN.popG, tag = QN.tag;

  QN.periodo = function (t) {
    if (t >= A.torniamo && t < A.racconta) return { testo: "1873", colore: C.qd };
    return { testo: "OGGI", colore: C.tree2 };
  };

  var SKY = "#E3EAF0", FAC = "#E6CFA8", FAC2 = "#D9BD92", FAC3 = "#C9A97A", STRADA = "#BDB7AB", CUPOLA = "#9FB1BE", CUPOLA2 = "#7F95A5";
  var MAPPA = "#F3EEE2", ISOL = "#E3D6BE";

  function h(i) { var x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); }

  // la cupola di San Pietro, stilizzata: base del tamburo in (x, y), scala s
  function cupola(x, y, s, col) {
    col = col || CUPOLA;
    var o = '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')">';
    o += '<rect x="-110" y="-60" width="220" height="60" fill="' + FAC2 + '" stroke="' + C.ink + '" stroke-width="4"/>';
    for (var i = 0; i < 8; i++) o += '<rect x="' + (-100 + i * 27) + '" y="-50" width="12" height="40" rx="5" fill="' + C.ink + '" opacity=".4"/>';
    o += '<path d="M -100 -60 C -100 -200 100 -200 100 -60 Z" fill="' + col + '" stroke="' + C.ink + '" stroke-width="4"/>';
    for (i = -2; i <= 2; i++) o += '<path d="M ' + i * 38 + ' -62 Q ' + i * 26 + ' -150 0 -165" fill="none" stroke="' + CUPOLA2 + '" stroke-width="4"/>';
    o += '<rect x="-16" y="-198" width="32" height="34" fill="' + FAC2 + '" stroke="' + C.ink + '" stroke-width="3"/><path d="M -14 -198 Q 0 -222 14 -198 Z" fill="' + col + '" stroke="' + C.ink + '" stroke-width="3"/>';
    o += '<line x1="0" y1="-222" x2="0" y2="-246" stroke="' + C.ink + '" stroke-width="4"/><line x1="-8" y1="-238" x2="8" y2="-238" stroke="' + C.ink + '" stroke-width="4"/>';
    return o + '</g>';
  }

  // una strada di Prati in prospettiva (punto di fuga vx, vy)
  function canyon(t, vx, vy, col) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + SKY + '"/>';
    var lt = 200, lb = 900, rt = 200, rb = 900, near = 0, far = vx - 90, far2 = vx + 90;
    o += '<path d="M 0 ' + lt + ' L ' + far + ' ' + (vy - 60) + ' L ' + far + ' ' + (vy + 70) + ' L 0 ' + lb + ' Z" fill="' + FAC + '" stroke="' + C.ink + '" stroke-width="4"/>';
    o += '<path d="M ' + CW + ' ' + rt + ' L ' + far2 + ' ' + (vy - 60) + ' L ' + far2 + ' ' + (vy + 70) + ' L ' + CW + ' ' + rb + ' Z" fill="' + FAC2 + '" stroke="' + C.ink + '" stroke-width="4"/>';
    o += '<path d="M 0 ' + lb + ' L ' + far + ' ' + (vy + 70) + ' L ' + far2 + ' ' + (vy + 70) + ' L ' + CW + ' ' + rb + ' Z" fill="' + STRADA + '"/>';
    // finestre in prospettiva
    for (var c = 0; c < 6; c++) {
      var u = 0.08 + c * 0.14, w = (1 - u) * 34 + 6;
      for (var r = 0; r < 4; r++) {
        var yl = lerp(lt + 70 + r * 140, vy - 30 + r * 18, u), hh = (1 - u) * 70 + 12;
        o += '<rect x="' + (lerp(0, far, u) + 4) + '" y="' + yl + '" width="' + w + '" height="' + hh + '" fill="' + C.ink + '" opacity=".35"/>';
        o += '<rect x="' + (CW - lerp(0, CW - far2, u) - w - 4) + '" y="' + yl + '" width="' + w + '" height="' + hh + '" fill="' + C.ink + '" opacity=".35"/>';
      }
    }
    // linee della strada
    for (var k = 0; k < 6; k++) { var f = ((k / 6 + t * 0.12) % 1); var yy = lerp(vy + 70, 900, f * f), ww = lerp(2, 18, f * f); o += '<rect x="' + (vx - ww / 2) + '" y="' + yy + '" width="' + ww + '" height="' + lerp(3, 40, f * f) + '" fill="' + C.line + '"/>'; }
    return o;
  }

  function cartellino(testo, size, col, w) {
    w = w || testo.length * size * 0.46 + 70;
    return '<rect x="' + -w / 2 + '" y="' + -size * 1.05 + '" width="' + w + '" height="' + size * 1.5 + '" rx="22" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="4"/>' +
      T(0, size * 0.12, testo, { f: "Ser", size: size, fill: col || C.qd, anchor: "middle" });
  }
  function timbroRosso(t, t0, testo, x, y, size, rot) {
    var p = P(t, t0, 0.3);
    if (p <= 0) return "";
    var w = testo.length * size * 0.53 + 80;
    return '<g opacity="' + clamp(p * 4) + '" transform="translate(' + x + ',' + y + ') rotate(' + (rot || -8) + ') scale(' + lerp(2.4, 1, eo(p)) + ')"><rect x="' + -w / 2 + '" y="' + -size * 1.1 + '" width="' + w + '" height="' + size * 1.75 + '" rx="14" fill="' + C.card + '" fill-opacity=".88" stroke="' + C.acc + '" stroke-width="8"/>' +
      T(0, size * 0.2, testo, { size: size, fill: C.acc, anchor: "middle", ls: 2 }) + '</g>';
  }

  // ---------- mappa di Prati (scene 2, 3, 5) ----------
  // Tevere a destra con l'ansa, mura vaticane a sinistra in basso, basilica a sud-ovest
  var FIUME = "M 980 40 C 820 60 760 160 790 290 C 820 420 900 520 860 650 C 830 760 700 820 600 930";
  function mappa(t, o) {
    o = o || {};
    var s = '<rect width="' + CW + '" height="' + CH + '" fill="' + (o.epoca ? C.past : MAPPA) + '"/>';
    s += '<path d="' + FIUME + '" fill="none" stroke="' + C.water + '" stroke-width="58" stroke-linecap="round"/>';
    // mura vaticane e basilica
    s += '<path d="M -10 700 L 170 640 L 230 760 L 200 930" fill="none" stroke="' + (o.epoca ? "#B8A27F" : C.ink) + '" stroke-opacity=".5" stroke-width="16" stroke-dasharray="26 10"/>';
    if (o.basilica !== false) s += '<g opacity="' + (o.basilicaOp === undefined ? 1 : o.basilicaOp) + '">' + cupola(110, 860, 0.55, o.epoca ? "#B9AB92" : CUPOLA) + '</g>';
    // la griglia delle strade (orientata come l'ansa)
    var g = o.griglia || 0;
    if (g > 0) {
      var ang = -18, cx = 520, cy = 420;
      var r = '<g transform="rotate(' + ang + ' ' + cx + ' ' + cy + ')">';
      for (var i = 0; i < 7; i++) { var x = 260 + i * 80, len = 560 * clamp(g * 1.4 - i * 0.06); r += '<line x1="' + x + '" y1="140" x2="' + x + '" y2="' + (140 + len) + '" stroke="' + (o.epoca ? "#8C7356" : C.q) + '" stroke-width="10" stroke-linecap="round" opacity=".75"/>'; }
      for (i = 0; i < 7; i++) { var y = 170 + i * 80, l2 = 520 * clamp(g * 1.4 - i * 0.06); r += '<line x1="230" y1="' + y + '" x2="' + (230 + l2) + '" y2="' + y + '" stroke="' + (o.epoca ? "#8C7356" : C.q) + '" stroke-width="10" stroke-linecap="round" opacity=".75"/>'; }
      s += r + '</g>';
    }
    // i ponti
    if (o.ponti) {
      [[800, 300, 4], [860, 620, -10]].forEach(function (pp, k) {
        var q = P(t, o.ponti + k * 0.25, 0.4);
        if (q > 0) s += '<g opacity="' + clamp(q * 3) + '" transform="translate(' + pp[0] + ',' + pp[1] + ') rotate(' + pp[2] + ')"><rect x="-70" y="-12" width="140" height="24" rx="6" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="4"/></g>';
      });
    }
    return s;
  }

  // ---------- 1 · GANCIO: la strada dritta, la cupola di lato ----------
  QN.scene.gancio = function (t) {
    var o = canyon(t, 490, 560);
    // la cupola che spunta di lato, dietro i palazzi di destra
    o = o.replace('<path d="M ' + CW, cupola(650, 520, 0.9) + '<path d="M ' + CW);
    var l1 = popT(t, -1, 0.35), l2 = popT(t, A.strade - 0.12, 0.35), l3 = popT(t, A.cupolone - 0.1, 0.4);
    var th = lerp(lerp(128, 214, eo(P(t, A.strade - 0.16, 0.3))), 318, eo(P(t, A.cupolone - 0.12, 0.3)));
    o += '<g transform="translate(40,40) rotate(-2)">' +
      '<rect width="900" height="' + th + '" rx="26" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5" opacity="' + l1.o + '"/>' +
      G(T(36, 92, "PERCHÉ NEL QUARTIERE PRATI", { size: 66 }), "", l1.o) +
      G(T(36, 180, "LE STRADE NON GUARDANO", { size: 66 }), "", l2.o) +
      G(T(36, 282, 'il Cupolone<tspan fill="' + C.acc + '">?</tspan>', { f: "Ser", size: 100, fill: C.q }), "", l3.o) + "</g>";
    return o;
  };

  // ---------- 2 · LUOGO: la mappa, le strade dritte, la cupola fuori asse ----------
  QN.scene.luogo = function (t) {
    var o = mappa(t, { griglia: eo(P(t, A.dritte - 0.5, 1.2)) });
    o += popG(t, A.siamo + 0.05, 500, 90, tag("QUARTIERE PRATI", C.card, C.q, 56, 26, -2), 0.35);
    o += popG(t, A.vaticano - 0.1, 160, 600, tag("VATICANO", C.ink, C.card, 40, 18, 3), 0.35);
    // una strada guarda dritta… e la cupola non c'è
    var sl = eo(P(t, A.cupola - 0.2, 0.8));
    if (sl > 0) {
      o += '<g transform="rotate(-18 520 420)"><line x1="420" y1="700" x2="420" y2="' + lerp(700, 120, sl) + '" stroke="' + C.acc + '" stroke-width="8" stroke-dasharray="18 12"/></g>';
      var q = popT(t, A.davanti - 0.3, 0.4);
      if (q.o > 0) o += '<g opacity="' + q.o + '" transform="translate(270,740) scale(' + q.s + ')"><circle r="40" fill="' + C.card + '" stroke="' + C.acc + '" stroke-width="6"/><path d="M -18 -18 L 18 18 M 18 -18 L -18 18" stroke="' + C.acc + '" stroke-width="8" stroke-linecap="round"/></g>';
    }
    o += popG(t, A.dritte - 0.1, 560, 860, cartellino("strade dritte, e la cupola mai davanti", 42, C.qd, 760), 0.4);
    return o;
  };

  // ---------- 3 · 1873: Roma italiana, il Papa, il quartiere nuovo ----------
  QN.scene.storia = function (t) {
    var o = QN.sfondoEpoca(t);
    var fa = 1 - P(t, A.prati2 - 0.4, 0.35);
    if (fa > 0) {
      var a = "";
      var k = popT(t, A.anno - 0.25, 0.4);
      a += '<g opacity="' + k.o + '" transform="translate(490,300) rotate(-4) scale(' + k.s + ')"><rect x="-300" y="-170" width="600" height="300" rx="26" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="6"/>' + T(0, 70, "1873", { size: 230, anchor: "middle", fill: C.qd, ls: 8 }) + '</g>';
      var d = eo(P(t, A.papa - 0.3, 0.6));
      if (d > 0) {
        a += '<g opacity="' + d + '"><line x1="490" y1="' + lerp(640, 540, d) + '" x2="490" y2="' + lerp(640, 820, d) + '" stroke="' + C.acc + '" stroke-width="6" stroke-dasharray="14 10"/></g>';
        a += popG(t, A.papa - 0.25, 260, 680, tag("REGNO D'ITALIA", C.card, "#6E5940", 40, 18, -3), 0.35);
        a += popG(t, A.papa + 0.05, 720, 680, tag("SANTA SEDE", C.card, "#6E5940", 40, 18, 3), 0.35);
        a += popG(t, A.stato - 0.3, 490, 800, cartellino("il Papa non riconosce il nuovo Stato", 40, "#6E5940", 760), 0.4);
      }
      o += '<g opacity="' + fa + '">' + a + '</g>';
    }
    var fb = P(t, A.prati2 - 0.4, 0.35);
    if (fb > 0) {
      o += '<g opacity="' + fb + '">' + mappa(t, { epoca: true, griglia: eo(P(t, A.nasce - 0.2, 1.2)), basilicaOp: 0.8 }) + '</g>';
      o += popG(t, A.nasce - 0.1, 490, 90, tag("UN QUARTIERE NUOVO", C.card, "#6E5940", 50, 24, -2), 0.35);
    }
    return o;
  };

  // ---------- 4 · SI RACCONTA: la Giunta l'avrebbe voluto apposta ----------
  QN.scene.leggenda = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.ql + '"/>' + QN.retino(CW, CH, 0.06);
    // la "delibera" della leggenda
    var k = popT(t, A.giunta - 0.3, 0.45);
    if (k.o > 0) {
      var L = '<rect x="-230" y="-290" width="460" height="580" rx="10" fill="#FFFDF7" stroke="' + C.ink + '" stroke-width="5"/>';
      L += T(0, -220, "LA GIUNTA", { size: 44, anchor: "middle", fill: C.ink, ls: 3 });
      L += T(0, -172, "delibera…", { f: "Ser", size: 40, anchor: "middle", fill: C.qd });
      for (var i = 0; i < 5; i++) L += '<rect x="-180" y="' + (-120 + i * 40) + '" width="' + (360 - (i === 4 ? 140 : 0)) + '" height="14" rx="7" fill="' + C.ink + '" opacity=".16"/>';
      // piccola mappa: strade storte, cupola fuori asse
      var mm = eo(P(t, A.tracciate - 0.3, 0.8));
      L += '<g transform="translate(0,150)"><rect x="-180" y="-80" width="360" height="160" fill="' + MAPPA + '" stroke="' + C.ink + '" stroke-width="3"/>';
      for (i = 0; i < 4; i++) L += '<line x1="' + (-150 + i * 80) + '" y1="-70" x2="' + (-120 + i * 80) + '" y2="' + lerp(-70, 70, mm) + '" stroke="' + C.q + '" stroke-width="6"/>';
      L += '<g opacity="' + mm + '">' + cupola(150, 70, 0.22) + '</g></g>';
      o += '<g opacity="' + k.o + '" transform="translate(360,470) rotate(-3) scale(' + k.s + ')">' + L + '</g>';
    }
    o += timbroRosso(t, A.racconta - 0.05, "SI RACCONTA", 700, 170, 60, 8);
    o += popG(t, A.tracciate - 0.1, 740, 470, cartellino("per non inquadrare la cupola", 38, C.qd, 440), 0.4);
    o += popG(t, A.touring - 0.2, 700, 780, tag("LO SCRIVE IL TOURING CLUB", C.card, C.ink, 36, 18, -3), 0.35);
    return o;
  };

  // ---------- 5 · IL DETTAGLIO: il documento non c'è; l'ansa e i ponti ----------
  QN.scene.dettaglio = function (t) {
    var cut = A.ansa - 0.5;
    var o = "";
    var fa = 1 - P(t, cut, 0.35);
    if (fa > 0) {
      var a = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.card + '"/>' + QN.retino(CW, CH, 0.05);
      [[300, A.delibera, "DELIBERA"], [680, A.verbale, "VERBALE"]].forEach(function (d, k) {
        var q = popT(t, d[1] - 0.35, 0.4);
        if (q.o <= 0) return;
        var D = '<rect x="-150" y="-200" width="300" height="400" rx="8" fill="#FFFDF7" stroke="' + C.ink + '" stroke-width="5" stroke-dasharray="16 10"/>' + T(0, -130, d[2], { size: 44, anchor: "middle", fill: C.ink, ls: 2 });
        for (var i = 0; i < 4; i++) D += '<rect x="-110" y="' + (-80 + i * 40) + '" width="220" height="12" rx="6" fill="' + C.ink + '" opacity=".12"/>';
        var x = eo(P(t, d[1] + 0.15, 0.35));
        if (x > 0) D += '<g opacity="' + x + '"><path d="M -120 -120 L 120 120 M 120 -120 L -120 120" stroke="' + C.acc + '" stroke-width="16" stroke-linecap="round"/></g>';
        a += '<g opacity="' + q.o + '" transform="translate(' + d[0] + ',480) rotate(' + (k ? 3 : -3) + ') scale(' + q.s + ')">' + D + '</g>';
      });
      var a1 = 1 - P(t, A.documento - 0.2, 0.25);
      if (a1 > 0) a += '<g opacity="' + a1 + '">' + popG(t, A.dett + 0.05, 490, 450, tag("IL DETTAGLIO", C.card, C.acc, 64, 28, -4), 0.35) + '</g>';
      a += popG(t, A.documento - 0.1, 490, 130, cartellino("nessuno l'ha mai mostrato", 52, C.qd, 660), 0.4);
      o += '<g opacity="' + fa + '">' + a + '</g>';
    }
    var fb = P(t, cut, 0.35);
    if (fb > 0) {
      var b = mappa(t, { griglia: 1, ponti: A.ponti - 0.3 });
      // la linea verso la basilica: di sbieco
      var sb = eo(P(t, A.sbieco - 0.4, 0.8));
      if (sb > 0) b += '<line x1="520" y1="420" x2="' + lerp(520, 150, sb) + '" y2="' + lerp(420, 760, sb) + '" stroke="' + C.acc + '" stroke-width="8" stroke-dasharray="18 12"/>';
      b += popG(t, A.ansa - 0.1, 780, 110, tag("L'ANSA DEL TEVERE", C.card, "#2F6A8A", 40, 18, 3), 0.35);
      b += popG(t, A.ponti + 0.2, 640, 640, tag("I PONTI", C.ink, C.card, 36, 16, -3), 0.35);
      b += popG(t, A.sbieco - 0.1, 330, 520, tag("DI SBIECO", C.card, C.acc, 44, 20, -8), 0.35);
      o += '<g opacity="' + fb + '">' + b + '</g>';
    }
    return o;
  };

  // ---------- 6 · L'ECCEZIONE: via Ottaviano, piazza del Risorgimento ----------
  QN.scene.eccezione = function (t) {
    var sp = eio(P(t, A.spunta - 0.6, 1.2));
    var o = canyon(t, 490, 560);
    var dome = cupola(490, lerp(780, 490, sp), lerp(0.7, 1.15, sp));
    o = o.replace('<path d="M 0 200', dome + '<path d="M 0 200');
    o += popG(t, A.eccezione + 0.1, 490, 110, tag("L'ECCEZIONE", C.card, C.acc, 56, 26, -3), 0.35);
    o += popG(t, A.ottaviano - 0.1, 250, 250, tag("VIA OTTAVIANO", C.card, C.q, 40, 18, -6), 0.35);
    o += popG(t, A.risorgimento - 0.2, 760, 300, tag("P.ZA DEL RISORGIMENTO", C.ink, C.card, 34, 16, 6), 0.35);
    o += popG(t, A.spunta + 0.1, 490, 840, cartellino("eccolo, tutto intero", 50, C.qd, 520), 0.4);
    return o;
  };

  // ---------- 7 · RISPOSTA: leggenda a metà ----------
  QN.scene.risposta = function (t) {
    var o = '<rect width="' + CW + '" height="430" fill="' + SKY + '"/>';
    // a sinistra la strada senza cupola, a destra la cupola
    o += '<path d="M 0 80 L 200 220 L 200 300 L 0 430 Z" fill="' + FAC + '" stroke="' + C.ink + '" stroke-width="3"/><path d="M 470 80 L 290 220 L 290 300 L 470 430 Z" fill="' + FAC2 + '" stroke="' + C.ink + '" stroke-width="3"/><path d="M 0 430 L 200 300 L 290 300 L 470 430 Z" fill="' + STRADA + '"/>';
    o += '<g transform="translate(245,230)"><circle r="26" fill="' + C.card + '" stroke="' + C.acc + '" stroke-width="4"/>' + T(0, 12, "?", { size: 36, anchor: "middle", fill: C.acc }) + '</g>';
    o += cupola(735, 400, 1.05);
    o += '<line x1="490" y1="0" x2="490" y2="430" stroke="' + C.ink + '" stroke-width="5"/>';
    o += '<rect y="430" width="' + CW + '" height="470" fill="' + C.card + '" opacity=".97"/><line x1="0" y1="430" x2="' + CW + '" y2="430" stroke="' + C.ink + '" stroke-width="5"/>';
    o += popG(t, A.risp - 0.05, 490, 545, QN.marchio(0, 0, 100, { anchor: "middle", maxW: 880 }), 0.35);
    o += popG(t, A.leggenda - 0.15, 490, 650, T(0, 0, "leggenda a metà", { f: "Ser", size: 72, fill: C.qd, anchor: "middle" }), 0.35);
    o += popG(t, A.quasi2 - 0.3, 490, 752, T(0, 0, "LA CUPOLA? QUASI MAI", { size: 72, anchor: "middle", ls: 2 }), 0.35);
    o += popG(t, A.apposta2 - 0.3, 490, 850, T(0, 0, "ma «apposta» nessuno l'ha provato", { f: "Ser", size: 54, fill: C.tree2, anchor: "middle" }), 0.35);
    return o;
  };
})();
