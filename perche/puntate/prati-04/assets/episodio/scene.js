/* ==========================================================================
   "Perché i muraglioni?" n.4 · PRATI — la piena del 1870 e i muri del Tevere
   Cartolina 980 × 900 px, t = secondi del video.
   ========================================================================== */
(function () {
  "use strict";
  var C = QN.C, A = QN.A, CW = QN.CW, CH = QN.CH;
  var clamp = QN.clamp, lerp = QN.lerp, P = QN.P, eo = QN.eo, eio = QN.eio;
  var T = QN.T, G = QN.G, popT = QN.popT, popG = QN.popG, tag = QN.tag;

  QN.periodo = function (t) {
    if (t >= A.torniamo && t < A.poi) return { testo: "1870", colore: C.qd };
    if (t >= A.poi && t < A.risp) return { testo: "1926", colore: C.qd };
    return { testo: "OGGI", colore: C.tree2 };
  };

  var SKY = "#DCE3EA", TRAV = "#E4D9BF", TRAV2 = "#CDBE9C", RIV = "#7FA3B6", RIV2 = "#5F879C", PAL = "#E7D3B4", PAL2 = "#D9BF98";
  var TETTO = "#B86A4B", ROSSO = C.acc;

  function h(i) { var x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); }

  function onde(y, t, col, amp) {
    var d = "M 0 " + y;
    for (var x = 0; x <= CW; x += 40) d += " Q " + (x + 20) + " " + (y + Math.sin(t * 2 + x * 0.05) * (amp || 6)) + " " + (x + 40) + " " + y;
    return '<path d="' + d + ' L ' + CW + ' ' + CH + ' L 0 ' + CH + ' Z" fill="' + col + '"/>';
  }
  function palazzi(y, op) {
    var r = '<g opacity="' + (op === undefined ? 1 : op) + '">';
    [[0, 230, 150], [230, 260, 190], [490, 230, 160], [720, 260, 200]].forEach(function (b, i) {
      r += '<rect x="' + b[0] + '" y="' + (y - b[2]) + '" width="' + b[1] + '" height="' + b[2] + '" fill="' + (i % 2 ? PAL : PAL2) + '" stroke="' + C.ink + '" stroke-width="4"/>';
      for (var fy = y - b[2] + 30; fy < y - 30; fy += 50) for (var fx = b[0] + 24; fx < b[0] + b[1] - 30; fx += 50)
        r += '<rect x="' + fx + '" y="' + fy + '" width="24" height="32" fill="#F6EEDD" stroke="' + C.ink + '" stroke-width="2"/>';
    });
    return r + '</g>';
  }
  function platano(x, y, s) {
    return '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')"><rect x="-8" y="-90" width="16" height="90" fill="#9C8A6E" stroke="' + C.ink + '" stroke-width="3"/>' +
      '<circle cx="0" cy="-120" r="62" fill="' + C.tree + '"/><circle cx="-30" cy="-100" r="40" fill="' + C.tree2 + '" opacity=".6"/><circle cx="24" cy="-140" r="26" fill="#8DB06E" opacity=".7"/></g>';
  }
  // la parete del muraglione vista dal fiume: da yTop a yBot
  function muro(yTop, yBot, x0, x1) {
    x0 = x0 || 0; x1 = x1 === undefined ? CW : x1;
    var r = '<rect x="' + x0 + '" y="' + yTop + '" width="' + (x1 - x0) + '" height="' + (yBot - yTop) + '" fill="' + TRAV + '" stroke="' + C.ink + '" stroke-width="4"/>';
    var riga = 0;
    for (var y = yTop + 44; y < yBot; y += 44, riga++) {
      r += '<line x1="' + x0 + '" y1="' + y + '" x2="' + x1 + '" y2="' + y + '" stroke="' + TRAV2 + '" stroke-width="3"/>';
      for (var x = x0 + (riga % 2 ? 70 : 0); x < x1; x += 140) r += '<line x1="' + x + '" y1="' + (y - 44) + '" x2="' + x + '" y2="' + y + '" stroke="' + TRAV2 + '" stroke-width="3"/>';
    }
    r += '<rect x="' + x0 + '" y="' + (yTop - 26) + '" width="' + (x1 - x0) + '" height="26" fill="' + TRAV2 + '" stroke="' + C.ink + '" stroke-width="4"/>';
    return r;
  }
  function omino(x, y, s, sporto) {
    var r = '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')">';
    r += '<line x1="0" y1="0" x2="' + (sporto * 18) + '" y2="-60" stroke="' + C.ink + '" stroke-width="10" stroke-linecap="round"/>';
    r += '<circle cx="' + (sporto * 30) + '" cy="-80" r="16" fill="' + C.ink + '"/>';
    return r + '</g>';
  }
  function corona(x, y, s) {
    return '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')"><path d="M -50 20 L -60 -30 L -28 -5 L 0 -45 L 28 -5 L 60 -30 L 50 20 Z" fill="#E6B43C" stroke="' + C.ink + '" stroke-width="5" stroke-linejoin="round"/>' +
      '<rect x="-52" y="18" width="104" height="18" fill="#C9962A" stroke="' + C.ink + '" stroke-width="4"/><circle cx="0" cy="-45" r="7" fill="' + ROSSO + '"/></g>';
  }
  function treno(x, y, s, rot) {
    var r = '<g transform="translate(' + x + ',' + y + ') rotate(' + (rot || 0) + ') scale(' + s + ')">';
    r += '<rect x="-60" y="-22" width="70" height="40" rx="6" fill="#3F4A5A" stroke="' + C.ink + '" stroke-width="3"/><rect x="10" y="-30" width="40" height="48" rx="6" fill="#55606F" stroke="' + C.ink + '" stroke-width="3"/>';
    r += '<rect x="20" y="-44" width="12" height="16" fill="#3F4A5A"/><circle cx="-40" cy="22" r="9" fill="' + C.ink + '"/><circle cx="-6" cy="22" r="9" fill="' + C.ink + '"/><circle cx="34" cy="22" r="9" fill="' + C.ink + '"/>';
    return r + '</g>';
  }

  // la vista dal fiume: Prati in alto, il muraglione, l'acqua
  function vista(t, kAlt) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + SKY + '"/>' + palazzi(250, 0.95);
    [90, 330, 570, 810].forEach(function (x) { o += platano(x, 272, 0.75); });
    o += muro(272, 790);
    o += onde(780, t, RIV, 6) + '<g opacity=".5">' + onde(820, t + 1, RIV2, 4) + '</g>';
    if (kAlt > 0) {
      var yA = lerp(780, 272, eo(kAlt));
      o += '<line x1="880" y1="780" x2="880" y2="' + yA + '" stroke="' + ROSSO + '" stroke-width="8"/>';
      o += '<path d="M 862 ' + (yA + 26) + ' L 880 ' + yA + ' L 898 ' + (yA + 26) + '" fill="none" stroke="' + ROSSO + '" stroke-width="8" stroke-linejoin="round"/>';
      o += '<path d="M 862 754 L 880 780 L 898 754" fill="none" stroke="' + ROSSO + '" stroke-width="8" stroke-linejoin="round"/>';
    }
    return o;
  }

  // ---------- 1 · GANCIO ----------
  QN.scene.gancio = function (t) {
    var o = vista(t, P(t, A.muri1 - 0.2, 0.9));
    var l1 = popT(t, -1, 0.35), l2 = popT(t, A.tevere1 - 0.4, 0.35), l3 = popT(t, A.muri1 - 0.5, 0.4);
    var th = lerp(lerp(118, 200, eo(P(t, A.tevere1 - 0.45, 0.3))), 300, eo(P(t, A.muri1 - 0.52, 0.3)));
    o += '<g transform="translate(40,330) rotate(-2)">' +
      '<rect width="900" height="' + th + '" rx="26" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5" opacity="' + l1.o + '"/>' +
      G(T(36, 88, "PERCHÉ NEL QUARTIERE PRATI", { size: 60 }), "", l1.o) +
      G(T(36, 172, "IL TEVERE SCORRE", { size: 64 }), "", l2.o) +
      G(T(36, 268, 'tra muri così alti<tspan fill="' + C.acc + '">?</tspan>', { f: "Ser", size: 64, fill: C.q }), "", l3.o) + "</g>";
    return o;
  };

  // ---------- 2 · LUOGO: il lungotevere, l'acqua giù ----------
  QN.scene.luogo = function (t) {
    var o = vista(t, 0);
    var sp = eo(P(t, A.affacciarti - 0.3, 0.6));
    o += omino(lerp(300, 300, sp), 272, 1.1, lerp(0, 1.4, sp));
    var fr = P(t, A.acqua1 - 0.2, 0.9);
    if (fr > 0) {
      var yy = lerp(300, 740, eo(fr));
      o += '<line x1="340" y1="300" x2="340" y2="' + yy + '" stroke="' + C.q + '" stroke-width="6" stroke-dasharray="14 12"/>';
      o += '<path d="M 322 ' + (yy - 20) + ' L 340 ' + yy + ' L 358 ' + (yy - 20) + '" fill="none" stroke="' + C.q + '" stroke-width="6"/>';
    }
    o += popG(t, A.lungo - 0.2, 600, 380, tag("LUNGOTEVERE PRATI", C.card, C.q, 44, 20, -2), 0.35);
    o += popG(t, A.acqua1 + 0.1, 640, 860, tag("L'ACQUA SCORRE GIÙ", C.card, RIV2, 40, 18, 2), 0.35);
    o += popG(t, A.muragl1 - 0.2, 600, 510, tag("MURAGLIONI", C.card, C.ink, 58, 24, -3), 0.35);
    o += popG(t, A.travertino - 0.2, 600, 620, T(0, 0, "di travertino", { f: "Ser", size: 60, anchor: "middle", fill: C.qd }), 0.35);
    return o;
  };

  // ---------- 3 · 1870: la piena ----------
  QN.scene.storia = function (t) {
    var o = QN.sfondoEpoca(t, false);
    // la città bassa lungo il fiume, senza muri
    var case_ = '';
    [[40, 170, 190], [210, 150, 150], [360, 190, 210], [550, 160, 170], [710, 210, 230]].forEach(function (b, i) {
      case_ += '<rect x="' + b[0] + '" y="' + (640 - b[2]) + '" width="' + b[1] + '" height="' + b[2] + '" fill="' + (i % 2 ? "#E2D3B4" : "#D6C29C") + '" stroke="' + C.ink + '" stroke-width="4"/>';
      case_ += '<path d="M ' + (b[0] - 10) + ' ' + (640 - b[2]) + ' L ' + (b[0] + b[1] / 2) + ' ' + (600 - b[2]) + ' L ' + (b[0] + b[1] + 10) + ' ' + (640 - b[2]) + ' Z" fill="' + TETTO + '" stroke="' + C.ink + '" stroke-width="4"/>';
      for (var fy = 640 - b[2] + 30; fy < 600; fy += 54) for (var fx = b[0] + 22; fx < b[0] + b[1] - 26; fx += 46)
        case_ += '<rect x="' + fx + '" y="' + fy + '" width="22" height="30" fill="#5C5248" opacity=".75"/>';
    });
    o += case_ + '<rect y="640" width="' + CW + '" height="40" fill="#BFA57E" stroke="' + C.ink + '" stroke-width="3"/>';
    // l'acqua sale dopo «rompe»
    var su = eo(P(t, A.rompe - 0.2, 2.2));
    var yAcq = lerp(720, 470, su);
    o += '<g opacity=".88">' + onde(yAcq, t, RIV, 7) + '</g>';
    // orologio delle 22
    var ck = popT(t, A.dieci - 0.3, 0.4);
    if (ck.o > 0 && t < A.ripetta - 0.6) o += '<g opacity="' + ck.o + '" transform="translate(170,190) scale(' + ck.s + ')"><circle r="72" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="6"/>' +
      '<line x1="0" y1="0" x2="-34" y2="-20" stroke="' + C.ink + '" stroke-width="8" stroke-linecap="round"/><line x1="0" y1="0" x2="0" y2="-54" stroke="' + C.ink + '" stroke-width="6" stroke-linecap="round"/>' + T(0, 110, "ORE 22", { size: 40, anchor: "middle", fill: C.qd }) + '</g>';
    o += '<g opacity="' + (1 - P(t, A.ripetta - 0.6, 0.3)) + '">' + popG(t, A.roma - 0.2, 600, 300, tag("ROMA ITALIANA DA 3 MESI", C.card, C.ink, 36, 16, 2), 0.35) +
      popG(t, A.allaga - 0.2, 540, 420, tag("IL TEVERE ROMPE GLI ARGINI", C.card, ROSSO, 40, 18, -3), 0.35) + '</g>';
    // l'idrometro di Ripetta
    var id = P(t, A.ripetta - 0.4, 0.4);
    if (id > 0) {
      var g = '<g opacity="' + id + '"><rect x="0" y="0" width="' + CW + '" height="' + CH + '" fill="' + C.past + '" opacity=".97"/>';
      g += '<rect x="420" y="190" width="70" height="560" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5"/>';
      for (var m = 0; m <= 18; m++) {
        var yy = 740 - m * 29;
        g += '<line x1="420" y1="' + yy + '" x2="' + (m % 5 === 0 ? 470 : 445) + '" y2="' + yy + '" stroke="' + C.ink + '" stroke-width="3"/>';
        if (m % 5 === 0) g += T(510, yy + 12, m + " m", { size: 34, fill: C.ink });
      }
      var lv = eo(P(t, A.ripetta, 2.0)) * 17.2;
      var yl = 740 - lv * 29;
      g += '<rect x="424" y="' + yl + '" width="62" height="' + (744 - yl) + '" fill="' + RIV + '" opacity=".85"/>';
      g += '<line x1="300" y1="' + yl + '" x2="600" y2="' + yl + '" stroke="' + ROSSO + '" stroke-width="6" stroke-dasharray="16 10"/>';
      g += T(210, 330, "IDROMETRO", { size: 42, anchor: "middle", fill: C.qd }) + T(210, 384, "di Ripetta", { f: "Ser", size: 46, anchor: "middle", fill: C.qd });
      g += '</g>';
      o += g;
      o += popG(t, A.diciassette - 0.15, 770, 525, tag("OLTRE 17 METRI", C.card, ROSSO, 50, 22, -4), 0.35);
    }
    o += QN.timbroSbatte(t, A.data - 0.1, "28", "DIC", "1870", C.qd);
    return o;
  };

  // ---------- 4 · IL DETTAGLIO: il re a Roma per la prima volta ----------
  QN.scene.dettaglio = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.past + '"/>' + QN.retino(CW, CH, 0.06);
    var a1 = 1 - P(t, A.re - 0.7, 0.3);
    if (a1 > 0) o += '<g opacity="' + a1 + '">' + popG(t, A.dett + 0.05, 490, 450, tag("IL DETTAGLIO", C.card, C.acc, 64, 28, -4), 0.35) + '</g>';
    var fb = P(t, A.re - 0.7, 0.35);
    if (fb > 0) {
      var b = '';
      // Firenze in alto, Roma in basso, la ferrovia
      var FX = 640, FY = 170, RX = 640, RY = 720;
      b += '<path d="M ' + FX + ' ' + FY + ' C 520 330 760 520 ' + RX + ' ' + RY + '" fill="none" stroke="#6B6670" stroke-width="8" stroke-dasharray="20 12"/>';
      b += '<circle cx="' + FX + '" cy="' + FY + '" r="18" fill="' + C.ink + '"/>' + T(FX + 40, FY + 14, "Firenze", { f: "Ser", size: 52, fill: C.qd });
      b += '<circle cx="' + RX + '" cy="' + RY + '" r="22" fill="' + ROSSO + '" stroke="' + C.ink + '" stroke-width="4"/>' + T(RX - 44, RY + 16, "Roma", { f: "Ser", size: 60, fill: C.qd, anchor: "end" });
      // il re
      var kr = popT(t, A.re - 0.2, 0.45);
      if (kr.o > 0) b += '<g opacity="' + kr.o + '" transform="translate(220,330) scale(' + kr.s + ')">' + corona(0, 0, 1.4) + '</g>';
      b += popG(t, A.re + 0.3, 230, 470, tag("VITTORIO EMANUELE II", C.card, C.q, 34, 14, -3), 0.35);
      b += popG(t, A.prima - 0.3, 230, 560, T(0, 0, "la prima volta a Roma", { f: "Ser", size: 44, anchor: "middle", fill: C.qd }), 0.35);
      // il treno: giù fino a Roma, poi su la sera stessa
      var andata = eo(P(t, A.arriva - 0.2, 1.4)), ritorno = eo(P(t, A.riparte - 0.2, 1.4));
      var k = andata - ritorno;
      if (andata > 0) {
        var u = clamp(k), x = (1 - u) * (1 - u) * (1 - u) * FX + 3 * (1 - u) * (1 - u) * u * 520 + 3 * (1 - u) * u * u * 760 + u * u * u * RX;
        var y = (1 - u) * (1 - u) * (1 - u) * FY + 3 * (1 - u) * (1 - u) * u * 330 + 3 * (1 - u) * u * u * 520 + u * u * u * RY;
        b += '<g transform="translate(' + x + ',' + y + ') scale(' + (ritorno > 0 ? -1 : 1) + ',1)">' + treno(0, 0, 1.0, 0) + '</g>';
      }
      b += QN.timbroSbatte(t, A.d31 - 0.1, "31", "DIC", "1870", C.qd, 830, 300);
      var lp = popT(t, A.lampo - 0.3, 0.35);
      if (lp.o > 0) b += '<g opacity="' + lp.o + '" transform="translate(860,560) scale(' + lp.s + ')"><path d="M 10 -70 L -30 10 L 0 10 L -14 70 L 34 -14 L 4 -14 L 22 -70 Z" fill="#F2C94C" stroke="' + C.ink + '" stroke-width="5" stroke-linejoin="round"/></g>';
      b += popG(t, A.lampo - 0.1, 300, 690, tag("UNA VISITA LAMPO", C.card, ROSSO, 44, 20, 3), 0.35);
      b += popG(t, A.riparte - 0.1, 300, 790, T(0, 0, "la sera stessa riparte", { f: "Ser", size: 44, anchor: "middle", fill: C.qd }), 0.35);
      o += '<g opacity="' + fb + '">' + b + '</g>';
    }
    return o;
  };

  // ---------- 5 · IL RIMEDIO: il canale di Garibaldi, i muri di Canevari ----------
  QN.scene.rimedio = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="#EEF0E2"/>' + QN.retino(CW, CH, 0.05);
    var FIUME = "M 420 0 C 300 160 560 260 470 420 C 400 540 560 680 470 900";
    var muri = eo(P(t, A.vince - 0.1, 1.6));
    // gli argini che diventano muri
    o += '<path d="' + FIUME + '" fill="none" stroke="' + RIV + '" stroke-width="70" stroke-linecap="round"/>';
    if (muri > 0) {
      o += '<g transform="translate(-44,0)"><path d="' + FIUME + '" fill="none" stroke="' + TRAV2 + '" stroke-width="16" stroke-dasharray="' + 1100 * muri + ' 1200"/></g>';
      o += '<g transform="translate(44,0)"><path d="' + FIUME + '" fill="none" stroke="' + TRAV2 + '" stroke-width="16" stroke-dasharray="' + 1100 * muri + ' 1200"/></g>';
    }
    o += T(560, 820, "Tevere", { f: "Ser", size: 50, fill: RIV2 });
    o += '<rect x="170" y="380" width="140" height="110" fill="#E2D3B4" stroke="' + C.ink + '" stroke-width="3" opacity=".8"/>' + T(240, 530, "Roma", { f: "Ser", size: 44, anchor: "middle", fill: C.qd });
    // il canale di Garibaldi: compare, poi si cancella
    var cn = eo(P(t, A.canale - 0.4, 1.0)), via = P(t, A.vince - 0.3, 0.5);
    if (cn > 0) {
      o += '<g opacity="' + (1 - via * 0.75) + '"><path d="M 380 90 C 700 120 900 400 760 860" fill="none" stroke="' + C.q + '" stroke-width="12" stroke-dasharray="26 16" stroke-dashoffset="' + (-t * 30) + '" opacity="' + cn + '"/></g>';
      if (via > 0) o += '<line x1="700" y1="300" x2="900" y2="560" stroke="' + ROSSO + '" stroke-width="12" stroke-linecap="round" opacity="' + via + '"/><line x1="900" y1="300" x2="700" y2="560" stroke="' + ROSSO + '" stroke-width="12" stroke-linecap="round" opacity="' + via + '"/>';
    }
    var g1 = 1 - P(t, A.vince - 0.3, 0.4);
    if (g1 > 0) o += '<g opacity="' + g1 + '">' + popG(t, A.garibaldi - 0.2, 760, 160, tag("GARIBALDI: UN CANALE", C.card, C.q, 40, 18, -3), 0.35) + '</g>';
    o += popG(t, A.canevari - 0.3, 250, 170, tag("RAFFAELE CANEVARI", C.card, C.ink, 40, 18, -3), 0.35);
    o += popG(t, A.alti2 - 0.3, 250, 270, T(0, 0, "alti muri lungo il fiume", { f: "Ser", size: 44, anchor: "middle", fill: C.qd }), 0.35);
    o += QN.timbroSbatte(t, A.anno1926 - 0.1, "", "", "1926", C.qd, 220, 760);
    return o;
  };

  // ---------- 6 · RISPOSTA ----------
  QN.scene.risposta = function (t) {
    var o = '<rect width="' + CW + '" height="430" fill="' + SKY + '"/>';
    [140, 470, 800].forEach(function (x) { o += platano(x, 90, 0.42); });
    o += muro(90, 400);
    o += onde(390, t, RIV, 4);
    // il segno della piena del 1870, vicino al bordo
    o += '<line x1="40" y1="140" x2="940" y2="140" stroke="' + ROSSO + '" stroke-width="6" stroke-dasharray="18 10"/>';
    o += '<g transform="translate(760,186)">' + tag("PIENA DEL 1870", C.card, ROSSO, 36, 14, -2) + '</g>';
    o += '<rect y="430" width="' + CW + '" height="470" fill="' + C.card + '" opacity=".97"/><line x1="0" y1="430" x2="' + CW + '" y2="430" stroke="' + C.ink + '" stroke-width="5"/>';
    o += popG(t, A.risp - 0.05, 490, 545, QN.marchio(0, 0, 100, { anchor: "middle", maxW: 880 }), 0.35);
    o += popG(t, A.reggere - 0.4, 490, 660, T(0, 0, "per reggere una piena", { f: "Ser", size: 60, fill: C.qd, anchor: "middle" }), 0.35);
    o += popG(t, A.reggere + 0.6, 490, 745, T(0, 0, "come quella del 1870", { f: "Ser", size: 60, fill: C.qd, anchor: "middle" }), 0.35);
    o += popG(t, A.muragl2 - 0.3, 490, 850, T(0, 0, "FINE DELLE GRANDI INONDAZIONI", { size: 50, anchor: "middle", ls: 1 }), 0.35);
    return o;
  };
})();
