/* ==========================================================================
   "Perché a Jonio?" n.8 · MONTESACRO — la metro B1 che si ferma a Jonio
   Cartolina 980 × 900 px, t = secondi del video.
   ========================================================================== */
(function () {
  "use strict";
  var C = QN.C, A = QN.A, CW = QN.CW, CH = QN.CH;
  var clamp = QN.clamp, lerp = QN.lerp, P = QN.P, eo = QN.eo, eio = QN.eio;
  var T = QN.T, G = QN.G, popT = QN.popT, popG = QN.popG, tag = QN.tag;
  function popF(t, a, cx, cy, inner, d, rot, fine) { var f = 1 - P(t, fine, 0.3); if (f <= 0) return ""; return '<g opacity="' + f + '">' + popG(t, a, cx, cy, inner, d, rot) + "</g>"; }

  QN.periodo = function (t) {
    if (t >= A.inizio && t < A.y2007) return { testo: "PRIMO PROGETTO", colore: C.qd };
    if (t >= A.y2007 && t < A.jonio3) return { testo: "2007", colore: C.qd };
    if (t >= A.jonio3 && t < A.poi) return { testo: "2015", colore: C.qd };
    if (t >= A.poi && t < A.risp) return { testo: "PROGETTI", colore: C.qd };
    return { testo: "OGGI", colore: C.tree2 };
  };

  var BLU = "#2F6DB5", ROSSA = "#E2552B", VERDE = "#3E9B4F", GRIGIO = "#9A958C", FIUME = "#A9CBE0", CARTA = "#F4EEDF";
  // stazioni della B1 (alzato schematico, da piazza Bologna verso nord-est)
  var S = { BOL: [110, 790], NOM: [165, 740], SAG: [230, 680], LIB: [320, 600], CDO: [420, 520], JON: [520, 450], BUF: [690, 345] };
  var ORD = ["BOL", "SAG", "LIB", "CDO"];

  function seg(a, b, k, col, w, dash) {
    if (k <= 0) return "";
    var x2 = lerp(a[0], b[0], k), y2 = lerp(a[1], b[1], k);
    return '<line x1="' + a[0] + '" y1="' + a[1] + '" x2="' + x2 + '" y2="' + y2 + '" stroke="' + col + '" stroke-width="' + w + '" stroke-linecap="round"' + (dash ? ' stroke-dasharray="' + dash + '"' : "") + "/>";
  }
  function dot(p, r, fill, o) { return '<circle cx="' + p[0] + '" cy="' + p[1] + '" r="' + r + '" fill="' + fill + '" stroke="' + C.ink + '" stroke-width="5" opacity="' + (o === undefined ? 1 : o) + '"/>'; }
  // respingente di fine binario, appena oltre il punto p, lungo la direzione da q a p
  function respingente(p, q, o) {
    var ang = Math.atan2(p[1] - q[1], p[0] - q[0]), dx = Math.cos(ang) * 36, dy = Math.sin(ang) * 36;
    return '<g opacity="' + o + '" transform="translate(' + (p[0] + dx) + ',' + (p[1] + dy) + ') rotate(' + ang * 180 / Math.PI + ')"><rect x="-8" y="-30" width="16" height="60" rx="3" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="4"/>' +
      '<rect x="-8" y="-30" width="16" height="15" fill="' + C.acc + '"/><rect x="-8" y="0" width="16" height="15" fill="' + C.acc + '"/></g>';
  }
  function fondoMappa() {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.lawn + '"/>';
    o += '<path d="M -30 430 Q 220 480 370 560 T 1010 760" fill="none" stroke="' + FIUME + '" stroke-width="34" stroke-linecap="round"/>';
    return o;
  }
  // il GRA come arco di un anello
  function gra(k) {
    if (k <= 0) return "";
    var cx = 330, cy = 700, r = 520, a0 = 22 * Math.PI / 180, a1 = lerp(22, 80, k) * Math.PI / 180;
    var x0 = cx + r * Math.cos(a0), y0 = cy - r * Math.sin(a0), x1 = cx + r * Math.cos(a1), y1 = cy - r * Math.sin(a1);
    var d = "M " + x0 + " " + y0 + " A " + r + " " + r + " 0 0 0 " + x1 + " " + y1;
    return '<path d="' + d + '" fill="none" stroke="' + C.ink + '" stroke-width="30" stroke-linecap="round" opacity=".85"/><path d="' + d + '" fill="none" stroke="#D8D2C4" stroke-width="20" stroke-linecap="round"/><path d="' + d + '" fill="none" stroke="' + C.card + '" stroke-width="3" stroke-dasharray="14 14"/>';
  }
  function bandiera(x, y, col) {
    return '<g transform="translate(' + x + ',' + y + ')"><line x1="0" y1="0" x2="0" y2="-64" stroke="' + C.ink + '" stroke-width="6"/><path d="M 0 -64 L 46 -50 L 0 -36 Z" fill="' + col + '" stroke="' + C.ink + '" stroke-width="4"/></g>';
  }

  // ---------- 1 · GANCIO: i binari finiscono ----------
  function binari(t, o) {
    var r = '<g opacity="' + o + '">';
    r += '<path d="M 230 900 L 430 560 L 550 560 L 750 900 Z" fill="#B9B2A4"/>';
    for (var i = 0; i < 9; i++) {
      var k = i / 8, y = lerp(900, 570, Math.pow(k, 0.8)), w = lerp(560, 150, Math.pow(k, 0.8));
      r += '<rect x="' + (490 - w / 2) + '" y="' + (y - lerp(16, 6, k)) + '" width="' + w + '" height="' + lerp(16, 6, k) + '" fill="#7A5A3A" stroke="' + C.ink + '" stroke-width="2"/>';
    }
    r += '<line x1="330" y1="900" x2="455" y2="565" stroke="' + C.ink + '" stroke-width="9"/><line x1="650" y1="900" x2="525" y2="565" stroke="' + C.ink + '" stroke-width="9"/>';
    // respingente
    r += '<rect x="420" y="470" width="140" height="80" rx="8" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5"/>';
    for (var j = 0; j < 4; j++) r += '<rect x="' + (420 + j * 35) + '" y="470" width="18" height="80" fill="' + C.acc + '"/>';
    r += '<rect x="420" y="470" width="140" height="80" rx="8" fill="none" stroke="' + C.ink + '" stroke-width="5"/>';
    r += '<line x1="440" y1="550" x2="440" y2="590" stroke="' + C.ink + '" stroke-width="8"/><line x1="540" y1="550" x2="540" y2="590" stroke="' + C.ink + '" stroke-width="8"/>';
    return r + "</g>";
  }
  QN.scene.gancio = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.lawn + '"/>';
    o += binari(t, 1);
    var l1 = popT(t, -1, 0.35), l2 = popT(t, A.ferma1 - 0.25, 0.35), l3 = popT(t, A.jonio1 - 0.1, 0.4);
    var th = lerp(lerp(118, 200, eo(P(t, A.ferma1 - 0.3, 0.3))), 300, eo(P(t, A.jonio1 - 0.12, 0.3)));
    o += '<g transform="translate(40,40) rotate(-2)">' +
      '<rect width="900" height="' + th + '" rx="26" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5" opacity="' + l1.o + '"/>' +
      G(T(36, 88, "PERCHÉ LA METRO B1", { size: 66 }), "", l1.o) +
      G(T(36, 172, "SI FERMA", { size: 66 }), "", l2.o) +
      G(T(36, 272, 'a Jonio<tspan fill="' + C.acc + '">?</tspan>', { f: "Ser", size: 84, fill: C.q }), "", l3.o) + "</g>";
    return o;
  };

  // ---------- 2 · LUOGO: la mappa della B1 ----------
  function linea(t, finoA, kJon) {
    var o = "";
    for (var i = 0; i < ORD.length - 1; i++) o += seg(S[ORD[i]], S[ORD[i + 1]], 1, BLU, 22);
    if (kJon > 0) o += seg(S.CDO, S.JON, kJon, BLU, 22);
    return o;
  }
  QN.scene.luogo = function (t) {
    var o = fondoMappa();
    o += gra(eo(P(t, A.raccordo - 0.3, 0.9)));
    o += linea(t, "JON", 1);
    // il tratto mai fatto, a puntini
    var kf = eo(P(t, A.lontano - 0.4, 1.4));
    o += seg(S.JON, S.BUF, kf, BLU, 12, "4 22");
    ORD.forEach(function (k) { o += dot(S[k], 16, C.card); });
    var pj = 1 + Math.sin(Math.max(0, t - A.siamo) * 5) * 0.12 * (1 - P(t, A.programmi, 0.4));
    o += '<g transform="translate(' + S.JON[0] + ',' + S.JON[1] + ') scale(' + pj + ')"><circle r="24" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="7"/><circle r="10" fill="' + BLU + '"/></g>';
    o += respingente(S.JON, S.CDO, P(t, A.finisce - 0.15, 0.25));
    o += popG(t, A.siamo + 0.1, 640, 500, T(0, 0, "JONIO", { size: 64, anchor: "middle" }), 0.4, -2);
    o += popF(t, A.capolinea - 0.2, 300, 330, tag("CAPOLINEA", C.card, BLU, 52, 24, -4), 0.4, 0, A.programmi - 0.1);
    var bq = popT(t, A.bufalotta - 0.25, 0.4);
    if (bq.o > 0) o += '<g opacity="' + bq.o + '" transform="translate(' + S.BUF[0] + ',' + S.BUF[1] + ') scale(' + bq.s + ') translate(' + -S.BUF[0] + ',' + -S.BUF[1] + ')">' + dot(S.BUF, 18, C.card) + bandiera(S.BUF[0] + 6, S.BUF[1] - 14, C.acc) + "</g>";
    o += popG(t, A.bufalotta - 0.1, 500, 362, T(0, 0, "BUFALOTTA", { size: 56, anchor: "middle" }), 0.4, -3);
    o += popG(t, A.raccordo - 0.1, 400, 130, tag("GRANDE RACCORDO ANULARE", C.card, C.ink, 40, 18, -2), 0.4);
    return o;
  };

  // ---------- 3 · IL DETTAGLIO: Jonio non era nel progetto ----------
  QN.scene.dettaglio = function (t) {
    var o = fondoMappa();
    var kJ = eio(P(t, A.allunga - 0.1, 1.0));
    o += linea(t, "CDO", kJ);
    // la fermata Nomentana del primo progetto, poi tolta
    var nom = popT(t, A.inizio - 0.2, 0.35), x = eo(P(t, A.nomentana - 0.05, 0.35));
    if (nom.o > 0) {
      o += dot(S.NOM, 14, C.card, nom.o * lerp(1, 0.6, x));
      if (x > 0) o += '<g opacity="' + x + '" transform="translate(' + S.NOM[0] + ',' + S.NOM[1] + ') scale(' + lerp(1.8, 1, x) + ')"><line x1="-26" y1="-26" x2="26" y2="26" stroke="' + C.acc + '" stroke-width="10" stroke-linecap="round"/><line x1="26" y1="-26" x2="-26" y2="26" stroke="' + C.acc + '" stroke-width="10" stroke-linecap="round"/></g>';
    }
    ORD.forEach(function (k) { o += dot(S[k], 16, C.card); });
    // Jonio: prima un punto vuoto, poi la stazione
    var jg = P(t, A.inizio - 0.2, 0.4) * (1 - P(t, A.qui - 0.2, 0.3));
    if (jg > 0) o += '<circle cx="' + S.JON[0] + '" cy="' + S.JON[1] + '" r="24" fill="none" stroke="' + C.ink + '" stroke-width="4" stroke-dasharray="8 8" opacity="' + jg + '"/>' + G(T(S.JON[0], S.JON[1] + 22, "?", { size: 60, anchor: "middle", fill: C.acc }), "", jg);
    var js = popT(t, A.qui - 0.2, 0.35);
    if (js.o > 0) o += '<g opacity="' + js.o + '" transform="translate(' + S.JON[0] + ',' + S.JON[1] + ') scale(' + js.s + ')"><circle r="24" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="7"/><circle r="10" fill="' + BLU + '"/></g>';
    // il capolinea: prima a Conca d'Oro, poi a Jonio
    var rc = P(t, A.conca - 0.1, 0.3) * (1 - P(t, A.allunga - 0.1, 0.3));
    o += respingente(S.CDO, S.LIB, rc);
    o += respingente(S.JON, S.CDO, P(t, A.qui - 0.1, 0.3));
    o += popF(t, A.dett + 0.1, 250, 100, tag("IL DETTAGLIO", C.card, C.acc, 54, 24, -3), 0.4, -2, A.inizio - 0.2);
    o += popG(t, A.inizio + 0.1, 640, 500, T(0, 0, "JONIO", { size: 64, anchor: "middle", fill: C.q }), 0.4, -2);
    o += popG(t, A.conca - 0.15, 240, 470, T(0, 0, "CONCA D'ORO", { size: 54, anchor: "middle" }), 0.4, -2);
    o += popF(t, A.nomentana - 0.1, 360, 840, T(0, 0, "NOMENTANA", { size: 50, anchor: "middle", fill: C.acc }), 0.4, 2, A.jonio3 - 0.3);
    // i due timbri: aprile 2007, 21 aprile 2015
    o += G(QN.timbroSbatte(t, A.y2007 - 0.1, "", "APR", "2007", C.acc), "", 1 - P(t, A.jonio3 - 0.1, 0.3));
    o += QN.timbroSbatte(t, A.jonio3 - 0.05, "21", "APR", "2015", C.qd);
    o += popG(t, A.natale - 0.2, 380, 840, tag("NATALE DI ROMA", C.card, C.qd, 48, 22, 2), 0.4);
    return o;
  };

  // ---------- 4 · I PROGETTI oltre Jonio ----------
  function riga(t, a, y, n, fune) {
    var q = popT(t, a, 0.45);
    if (q.o <= 0) return "";
    var x0 = 150, x1 = 830, r = "";
    if (!fune) {
      r += '<line x1="' + x0 + '" y1="' + y + '" x2="' + x1 + '" y2="' + y + '" stroke="' + BLU + '" stroke-width="14" stroke-dasharray="4 18" stroke-linecap="round"/>';
      for (var i = 1; i <= n; i++) {
        var k = popT(t, a + 0.1 + i * 0.07, 0.25);
        r += '<circle cx="' + lerp(x0, x1, i / (n + 1)) + '" cy="' + y + '" r="' + 13 * k.s + '" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="4" opacity="' + k.o + '"/>';
      }
    } else {
      r += '<path d="M ' + x0 + ' ' + (y - 50) + ' L ' + x0 + ' ' + (y + 30) + ' M ' + x1 + ' ' + (y - 50) + ' L ' + x1 + ' ' + (y + 30) + '" stroke="' + C.ink + '" stroke-width="10"/>';
      r += '<path d="M ' + x0 + ' ' + (y - 50) + ' Q 490 ' + (y - 5) + ' ' + x1 + ' ' + (y - 50) + '" fill="none" stroke="' + C.ink + '" stroke-width="4"/>';
      var u = 0.15 + 0.7 * ((Math.max(0, t - a) * 0.22) % 1), gx = lerp(x0, x1, u), gy = (y - 50) * (1 - u) * (1 - u) + 2 * (1 - u) * u * (y - 5) + u * u * (y - 50);
      r += '<g transform="translate(' + gx + ',' + gy + ')"><line x1="0" y1="0" x2="0" y2="22" stroke="' + C.ink + '" stroke-width="4"/><rect x="-34" y="22" width="68" height="50" rx="10" fill="' + C.acc + '" stroke="' + C.ink + '" stroke-width="4"/><rect x="-24" y="30" width="20" height="18" rx="3" fill="' + C.card + '"/><rect x="4" y="30" width="20" height="18" rx="3" fill="' + C.card + '"/></g>';
    }
    r += '<circle cx="' + x0 + '" cy="' + y + '" r="30" fill="' + BLU + '" stroke="' + C.ink + '" stroke-width="5"/>' + T(x0, y + 12, "B1", { size: 34, anchor: "middle", fill: C.card });
    r += bandiera(x1 + 8, y + 26, C.acc);
    return '<g opacity="' + q.o + '" transform="translate(0,' + (1 - eo(clamp(q.o))) * 30 + ')">' + r + "</g>";
  }
  QN.scene.progetti = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.card + '"/>';
    o += popF(t, A.poi + 0.1, 290, 110, tag("OLTRE JONIO", C.card, BLU, 56, 26, -3), 0.4, -2, A.fune - 0.5);
    o += riga(t, A.tre - 0.25, 330, 3, false) + popG(t, A.tre - 0.15, 330, 270, T(0, 0, "3 FERMATE", { size: 50, anchor: "middle", fill: C.qd }), 0.4);
    o += riga(t, A.sette - 0.25, 540, 7, false) + popG(t, A.sette - 0.15, 330, 480, T(0, 0, "7 FERMATE", { size: 50, anchor: "middle", fill: C.qd }), 0.4);
    o += riga(t, A.fune - 0.9, 780, 0, true) + popG(t, A.fune - 0.3, 490, 660, T(0, 0, "UN IMPIANTO A FUNE", { size: 50, anchor: "middle", fill: C.acc }), 0.4, -2);
    return o;
  };

  // ---------- 5 · LA RISPOSTA: rimasto sulla carta ----------
  function badge(t, a, y, lettera, col, testo) {
    var q = popT(t, a, 0.4);
    if (q.o <= 0) return "";
    return '<g opacity="' + q.o + '" transform="translate(0,' + (1 - eo(clamp(q.o))) * 24 + ')"><circle cx="190" cy="' + y + '" r="56" fill="' + col + '" stroke="' + C.ink + '" stroke-width="6"/>' +
      T(190, y + 26, lettera, { size: 76, anchor: "middle", fill: C.card }) + T(280, y + 18, testo, { size: 52 }) + "</g>";
  }
  QN.scene.risposta = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.lawn + '"/>';
    var dimB = lerp(1, 0.25, P(t, A.resto - 0.2, 0.4)) * lerp(1, 0.3, P(t, A.oggi - 0.2, 0.5));
    o += '<g opacity="' + dimB + '">' + binari(t, 1) + "</g>";
    o += popF(t, A.risp + 0.3, 430, 300, QN.marchio(0, 0, 90, { anchor: "middle", maxW: 640 }), 0.4, -2, A.resto - 0.25);
    // il foglio del progetto
    var f = popT(t, A.resto - 0.15, 0.45);
    if (f.o > 0) {
      var giu = eio(P(t, A.oggi - 0.2, 0.6)), fx = lerp(490, 720, giu), fy = lerp(470, 770, giu), fs = lerp(1, 0.42, giu), fo = lerp(1, 0.75, giu);
      var g = '<rect x="-330" y="-230" width="660" height="440" rx="8" fill="' + CARTA + '" stroke="' + C.ink + '" stroke-width="5"/>';
      for (var i = 0; i < 9; i++) g += '<line x1="-310" y1="' + (-200 + i * 48) + '" x2="310" y2="' + (-200 + i * 48) + '" stroke="#C9D8E4" stroke-width="2"/>';
      for (var j = 0; j < 13; j++) g += '<line x1="' + (-300 + j * 50) + '" y1="-215" x2="' + (-300 + j * 50) + '" y2="195" stroke="#C9D8E4" stroke-width="2"/>';
      var kp = eo(P(t, A.resto, 1.4));
      g += seg([-240, 120], [-240 + 460 * kp, 120 - 230 * kp], 1, GRIGIO, 12, "4 20");
      g += '<circle cx="-240" cy="120" r="28" fill="' + BLU + '" stroke="' + C.ink + '" stroke-width="5"/>' + T(-240, 132, "B1", { size: 34, anchor: "middle", fill: C.card });
      g += G(bandiera(228, -96, C.acc), "", P(t, A.resto + 1.2, 0.3));
      o += '<g opacity="' + f.o * fo + '" transform="translate(' + fx + ',' + fy + ') rotate(' + lerp(-3, 4, giu) + ') scale(' + f.s * fs + ')">' + g + "</g>";
    }
    o += popF(t, A.carta - 0.15, 490, 150, tag("SOLO SULLA CARTA", C.card, C.ink, 54, 24, -3), 0.4, 0, A.oggi - 0.25);
    var np = popT(t, A.piani - 0.1, 0.3);
    if (np.o > 0) {
      var s = lerp(1.8, 1, eo(P(t, A.piani - 0.1, 0.3))) * (1 - P(t, A.oggi - 0.25, 0.3));
      o += '<g opacity="' + np.o * (1 - P(t, A.oggi - 0.25, 0.3)) + '" transform="translate(640,430) rotate(-10) scale(' + s + ')"><rect x="-150" y="-52" width="300" height="96" rx="12" fill="none" stroke="' + C.tree2 + '" stroke-width="9"/>' + T(0, 22, "NEI PIANI", { size: 62, anchor: "middle", fill: C.tree2, ls: 3 }) + "</g>";
    }
    o += badge(t, A.battistini - 0.35, 300, "A", ROSSA, "OLTRE BATTISTINI");
    o += badge(t, A.rebibbia - 0.35, 460, "B", BLU, "OLTRE REBIBBIA");
    o += badge(t, A.nuova - 0.25, 620, "D", VERDE, "LA NUOVA LINEA");
    return o;
  };
})();
