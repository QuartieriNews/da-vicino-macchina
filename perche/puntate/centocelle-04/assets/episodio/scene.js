/* ==========================================================================
   "Perché non passa più?" n.4 · CENTOCELLE — il trenino giallo della Casilina
   Cartolina 980 × 900 px, t = secondi del video.
   ========================================================================== */
(function () {
  "use strict";
  var C = QN.C, A = QN.A, CW = QN.CW, CH = QN.CH;
  var clamp = QN.clamp, lerp = QN.lerp, P = QN.P, eo = QN.eo;
  var T = QN.T, G = QN.G, popT = QN.popT, popG = QN.popG, tag = QN.tag;

  QN.periodo = function (t) {
    if (t >= A.torniamo && t < A.poi) return { testo: "1916", colore: C.qd };
    if (t >= A.poi && t < A.dett) return { testo: "1984", colore: C.qd };
    return { testo: "OGGI", colore: C.tree2 };
  };

  var SKY = "#DDE6EA", GIALLO = "#F2C230", GIALLO2 = "#C99A16", STRADA = "#8F8C86", BINARIO = "#5A554E", ROSSO = C.acc;
  var CASA = ["#E7CFA8", "#DDB98F", "#E9D9BE", "#D7C3A2"], BLU = "#2F6FA8";

  function h(i) { var x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); }

  // trenino giallo: due vetture strette, x = muso
  function trenino(x, y, s) {
    var r = '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')">';
    for (var k = 0; k < 2; k++) {
      var ox = -k * 230;
      r += '<rect x="' + (ox - 220) + '" y="-110" width="210" height="96" rx="12" fill="' + GIALLO + '" stroke="' + C.ink + '" stroke-width="4"/>';
      r += '<rect x="' + (ox - 224) + '" y="-122" width="218" height="16" rx="6" fill="#6B6458" stroke="' + C.ink + '" stroke-width="3"/>';
      for (var w = 0; w < 4; w++) r += '<rect x="' + (ox - 204 + w * 48) + '" y="-96" width="34" height="34" rx="4" fill="#A9C7D6" stroke="' + C.ink + '" stroke-width="2"/>';
      r += '<rect x="' + (ox - 220) + '" y="-44" width="210" height="10" fill="' + GIALLO2 + '"/>';
      r += '<circle cx="' + (ox - 190) + '" cy="-8" r="11" fill="' + C.ink + '"/><circle cx="' + (ox - 40) + '" cy="-8" r="11" fill="' + C.ink + '"/>';
    }
    r += '<path d="M -120 -122 L -100 -160 L -80 -122" fill="none" stroke="' + C.ink + '" stroke-width="4"/><line x1="-130" y1="-160" x2="-70" y2="-160" stroke="' + C.ink + '" stroke-width="4"/>';
    return r + '</g>';
  }
  function casilina(t, yBin) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + SKY + '"/>';
    for (var i = 0; i < 6; i++) {
      var bx = i * 170 - 20, bh = 220 + h(i) * 160;
      o += '<rect x="' + bx + '" y="' + (yBin - 40 - bh) + '" width="160" height="' + bh + '" fill="' + CASA[i % 4] + '" stroke="' + C.ink + '" stroke-width="4"/>';
      for (var fy = yBin - 40 - bh + 26; fy < yBin - 80; fy += 52) for (var fx = bx + 20; fx < bx + 140; fx += 46)
        o += '<rect x="' + fx + '" y="' + fy + '" width="26" height="32" fill="#F4EAD6" stroke="' + C.ink + '" stroke-width="2"/>';
    }
    o += '<rect y="' + (yBin - 40) + '" width="' + CW + '" height="' + (CH - yBin + 40) + '" fill="' + STRADA + '"/>';
    o += '<line x1="0" y1="' + (yBin - 4) + '" x2="' + CW + '" y2="' + (yBin - 4) + '" stroke="' + BINARIO + '" stroke-width="6"/><line x1="0" y1="' + (yBin + 10) + '" x2="' + CW + '" y2="' + (yBin + 10) + '" stroke="' + BINARIO + '" stroke-width="6"/>';
    for (var x = 0; x < CW; x += 40) o += '<line x1="' + x + '" y1="' + (yBin - 8) + '" x2="' + x + '" y2="' + (yBin + 14) + '" stroke="' + BINARIO + '" stroke-width="4"/>';
    return o;
  }

  // ---------- 1 · GANCIO ----------
  QN.scene.gancio = function (t) {
    var o = casilina(t, 760);
    o += trenino(lerp(-120, 1300, P(t, -0.3, 5.0)), 760, 0.95);
    var l1 = popT(t, -1, 0.35), l2 = popT(t, A.trenino1 - 0.4, 0.35), l3 = popT(t, A.non1 - 0.4, 0.4);
    var th = lerp(lerp(118, 200, eo(P(t, A.trenino1 - 0.45, 0.3))), 300, eo(P(t, A.non1 - 0.45, 0.3)));
    o += '<g transform="translate(40,90) rotate(-2)">' +
      '<rect width="900" height="' + th + '" rx="26" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5" opacity="' + l1.o + '"/>' +
      G(T(36, 88, "PERCHÉ A CENTOCELLE", { size: 64 }), "", l1.o) +
      G(T(36, 172, "IL TRENINO GIALLO", { size: 64 }), "", l2.o) +
      G(T(36, 268, 'non passa più<tspan fill="' + C.acc + '">?</tspan>', { f: "Ser", size: 64, fill: C.q }), "", l3.o) + "</g>";
    return o;
  };

  // ---------- 2 · LUOGO: la Casilina e il trenino tra le case ----------
  QN.scene.luogo = function (t) {
    var o = casilina(t, 700);
    var tx = lerp(1350, 740, eo(P(t, A.siamo - 0.1, 2.2)));
    o += trenino(tx, 700, 1.05);
    o += popG(t, A.casilina - 0.2, 490, 790, tag("VIA CASILINA", C.card, C.ink, 52, 22, -2), 0.35);
    var a1 = 1 - P(t, A.stretto - 0.4, 0.3);
    if (a1 > 0) o += '<g opacity="' + a1 + '">' + popG(t, A.secolo - 0.3, 490, 160, tag("PER PIÙ DI UN SECOLO", C.card, C.q, 50, 22, -3), 0.35) + '</g>';
    // stretto: i binari si avvicinano, frecce
    var st = popT(t, A.stretto - 0.1, 0.4);
    if (st.o > 0 && t < A.trenino2 - 0.3) o += '<g opacity="' + st.o + '" transform="translate(490,170) scale(' + st.s + ')">' + T(0, 0, "stretto e giallo", { f: "Ser", size: 60, anchor: "middle", fill: GIALLO2 }) + '</g>';
    var tr = popT(t, A.trenino2 - 0.2, 0.45);
    if (tr.o > 0) o += '<g opacity="' + tr.o + '" transform="translate(490,170) scale(' + tr.s + ') rotate(-3)">' + tag("IL TRENINO", C.ink, GIALLO, 72, 28, 0) + '</g>';
    return o;
  };

  // la cartina della linea: Roma a sinistra, Frosinone a destra
  var CITTA = [["Roma", 90, 640], ["Centocelle", 200, 600], ["Giardinetti", 300, 560], ["San Cesareo", 450, 500], ["Fiuggi", 660, 380], ["Alatri", 790, 470], ["Frosinone", 880, 600]];
  function mappa(t, spenti, disegno) {
    var o = '';
    for (var i = 0; i < CITTA.length - 1; i++) {
      var a = CITTA[i], b = CITTA[i + 1];
      var on = disegno === undefined ? 1 : clamp(disegno * (CITTA.length - 1) - i);
      if (on <= 0) continue;
      var off = spenti[i] || 0;
      var x2 = lerp(a[1], b[1], on), y2 = lerp(a[2], b[2], on);
      o += '<line x1="' + a[1] + '" y1="' + a[2] + '" x2="' + x2 + '" y2="' + y2 + '" stroke="#C9C2B4" stroke-width="14" stroke-linecap="round"/>';
      o += '<line x1="' + a[1] + '" y1="' + a[2] + '" x2="' + x2 + '" y2="' + y2 + '" stroke="' + GIALLO + '" stroke-width="14" stroke-linecap="round" opacity="' + (1 - off) + '"/>';
      o += '<line x1="' + a[1] + '" y1="' + a[2] + '" x2="' + x2 + '" y2="' + y2 + '" stroke="' + C.ink + '" stroke-width="3" stroke-dasharray="10 10" opacity="' + (0.5 * (1 - off)) + '"/>';
    }
    for (var j = 0; j < CITTA.length; j++) {
      var vis = disegno === undefined ? 1 : clamp(disegno * (CITTA.length - 1) - j + 1);
      if (vis > 0) o += '<circle cx="' + CITTA[j][1] + '" cy="' + CITTA[j][2] + '" r="' + (j === 0 ? 16 : 12) + '" fill="' + (j === 1 ? ROSSO : C.ink) + '" stroke="' + C.card + '" stroke-width="3" opacity="' + vis + '"/>';
    }
    return o;
  }

  // ---------- 3 · 1916: la Roma–Fiuggi–Alatri–Frosinone ----------
  QN.scene.storia = function (t) {
    var o = QN.sfondoEpoca(t, false);
    var dis = eo(P(t, A.a1916 + 0.5, 3.4));
    o += mappa(t, [], dis);
    o += popG(t, A.a1916 + 0.5, 140, 720, T(0, 0, "Roma", { f: "Ser", size: 52, anchor: "middle", fill: C.qd }), 0.35);
    o += popG(t, A.ferrovia + 1.4, 880, 700, T(0, 0, "Frosinone", { f: "Ser", size: 40, anchor: "middle", fill: C.qd }), 0.35);
    o += popG(t, A.ferrovia + 1.2, 735, 545, T(0, 0, "Alatri", { f: "Ser", size: 40, anchor: "middle", fill: C.qd }), 0.35);
    var fg = popT(t, A.fiuggi2 - 0.4, 0.45);
    if (fg.o > 0) {
      o += '<circle cx="660" cy="380" r="' + lerp(80, 34, eo(P(t, A.fiuggi2 - 0.4, 0.5))) + '" fill="none" stroke="' + ROSSO + '" stroke-width="7" opacity="' + fg.o + '"/>';
      o += '<g opacity="' + fg.o + '" transform="translate(600,290) scale(' + fg.s + ') rotate(-3)">' + tag("FINO A FIUGGI", C.card, ROSSO, 56, 22, 0) + '</g>';
    }
    o += QN.timbroSbatte(t, A.dodici - 0.1, "12", "GIU", "1916", C.qd);
    return o;
  };

  // ---------- 4 · LA LINEA SI ACCORCIA ----------
  QN.scene.accorcia = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.past + '"/>' + QN.retino(CW, CH, 0.05);
    var sp = [
      eo(P(t, A.cent3 - 0.2, 0.5)),       // Roma–Centocelle resta
      eo(P(t, A.cent3 - 0.2, 0.5)),       // Centocelle–Giardinetti
      eo(P(t, A.a1984 - 0.1, 0.5)),       // Giardinetti–San Cesareo
      eo(P(t, A.tratto2 - 0.1, 0.5)),     // San Cesareo–Fiuggi
      eo(P(t, A.tratto1 - 0.1, 0.5)),     // Fiuggi–Alatri
      eo(P(t, A.accorcia - 0.1, 0.5))     // Alatri–Frosinone
    ];
    sp[0] = 0;
    o += mappa(t, sp);
    o += T(140, 720, "Roma", { f: "Ser", size: 52, anchor: "middle", fill: C.qd });
    var a1 = 1 - P(t, A.resta - 0.3, 0.3);
    if (a1 > 0) o += '<g opacity="' + a1 + '">' + popG(t, A.a1984 - 0.2, 650, 200, tag("1984", C.card, C.ink, 60, 22, -3), 0.35) +
      popG(t, A.cesareo - 0.4, 470, 430, T(0, 0, "San Cesareo", { f: "Ser", size: 44, anchor: "middle", fill: C.qd }), 0.35) + '</g>';
    o += popG(t, A.resta - 0.1, 490, 200, tag("RESTA UN TRENO DI CITTÀ", C.card, C.q, 48, 20, -2), 0.35);
    var gd = 1 - P(t, A.cent3 - 0.3, 0.3);
    if (gd > 0) o += '<g opacity="' + gd + '">' + popG(t, A.giardinetti - 0.2, 330, 480, T(0, 0, "Giardinetti", { f: "Ser", size: 44, anchor: "middle", fill: C.qd }), 0.35) + '</g>';
    o += popG(t, A.cent3 - 0.1, 250, 520, tag("CENTOCELLE", C.card, ROSSO, 44, 18, -3), 0.35);
    return o;
  };

  // il deposito con le porte
  function deposito(apre) {
    var o = '<rect x="120" y="300" width="740" height="430" fill="#C9B497" stroke="' + C.ink + '" stroke-width="5"/>';
    o += '<path d="M 100 300 L 490 170 L 880 300 Z" fill="#9C6B4E" stroke="' + C.ink + '" stroke-width="5"/>';
    o += '<rect x="250" y="400" width="480" height="330" fill="#3B342D"/>';
    var w = 240 * (1 - 0.85 * apre);
    o += '<rect x="250" y="400" width="' + w + '" height="330" fill="#7E5D44" stroke="' + C.ink + '" stroke-width="4"/>';
    o += '<rect x="' + (730 - w) + '" y="400" width="' + w + '" height="330" fill="#7E5D44" stroke="' + C.ink + '" stroke-width="4"/>';
    return o;
  }
  function trenoStorico(x, y, s) {
    var r = '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')"><rect x="-170" y="-130" width="340" height="120" rx="14" fill="#8E3B2E" stroke="' + C.ink + '" stroke-width="5"/>' +
      '<rect x="-170" y="-60" width="340" height="14" fill="#E6D3A8"/>';
    for (var w = 0; w < 5; w++) r += '<rect x="' + (-150 + w * 62) + '" y="-112" width="42" height="40" rx="6" fill="#E6D3A8" stroke="' + C.ink + '" stroke-width="2"/>';
    r += '<circle cx="-110" cy="-4" r="16" fill="' + C.ink + '"/><circle cx="110" cy="-4" r="16" fill="' + C.ink + '"/>';
    r += '<path d="M -20 -130 L 0 -170 L 20 -130" fill="none" stroke="' + C.ink + '" stroke-width="4"/>';
    return r + '</g>';
  }

  // ---------- 5 · IL DETTAGLIO: il treno storico nel deposito ----------
  QN.scene.dettaglio = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.past + '"/>' + QN.retino(CW, CH, 0.06);
    var a1 = 1 - P(t, A.deposito1 - 0.6, 0.3);
    if (a1 > 0) o += '<g opacity="' + a1 + '">' + popG(t, A.dett + 0.05, 490, 450, tag("IL DETTAGLIO", C.card, C.acc, 64, 28, -4), 0.35) + '</g>';
    var dp = P(t, A.deposito1 - 0.4, 0.4);
    if (dp > 0) {
      var apre = eo(P(t, A.porte - 0.3, 1.0));
      var g = '<g opacity="' + dp + '">' + deposito(Math.max(apre, eo(P(t, A.storico - 0.4, 0.6)) * 0.5));
      var ts = P(t, A.storico - 0.3, 0.5);
      if (ts > 0) g += '<g opacity="' + ts + '">' + trenoStorico(490, 720, lerp(0.8, 1.0, eo(apre))) + '</g>';
      g += '</g>';
      o += g;
      o += popG(t, A.deposito1 - 0.1, 490, 120, T(0, 0, "il deposito di Centocelle", { f: "Ser", size: 48, anchor: "middle", fill: C.qd }), 0.35);
    }
    var t1 = 1 - P(t, A.giugno - 0.4, 0.3);
    if (t1 > 0) o += '<g opacity="' + t1 + '">' + popG(t, A.a1926 - 0.2, 490, 820, tag("IL TRENO STORICO DEL 1926", C.card, "#8E3B2E", 46, 20, -2), 0.35) + '</g>';
    o += popG(t, A.porte - 0.2, 490, 820, tag("GIUGNO 2026: PORTE APERTE", C.card, C.q, 46, 20, 2), 0.35);
    return o;
  };

  function autobus(x, y, s) {
    return '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')"><rect x="-150" y="-110" width="300" height="100" rx="16" fill="#D8433A" stroke="' + C.ink + '" stroke-width="4"/>' +
      [-130, -80, -30, 20, 70].map(function (wx) { return '<rect x="' + wx + '" y="-96" width="40" height="38" rx="4" fill="#A9C7D6" stroke="' + C.ink + '" stroke-width="2"/>'; }).join("") +
      '<circle cx="-90" cy="-6" r="16" fill="' + C.ink + '"/><circle cx="90" cy="-6" r="16" fill="' + C.ink + '"/></g>';
  }
  function metroC(x, y, s) {
    return '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')"><rect x="-60" y="-60" width="120" height="120" rx="16" fill="#2E8B57" stroke="' + C.ink + '" stroke-width="5"/>' +
      T(0, -2, "M", { size: 60, anchor: "middle", fill: "#fff", weight: 700 }) + T(0, 46, "C", { size: 40, anchor: "middle", fill: "#fff", weight: 700 }) + '</g>';
  }

  // ---------- 6 · OGGI: la ferrovia dismessa ----------
  QN.scene.oggi = function (t) {
    var o = casilina(t, 700);
    // erba tra i binari
    var er = P(t, A.dismessa - 0.3, 0.8);
    if (er > 0) for (var i = 0; i < 24; i++) o += '<path d="M ' + (20 + i * 40) + ' 712 q 6 -' + (18 + h(i) * 18) * er + ' 12 0" fill="#7FA35A" opacity="' + er + '"/>';
    var tb = 1 - P(t, A.autobus - 0.4, 0.3);
    if (tb > 0) o += '<g opacity="' + tb + '">' + popG(t, A.ferrovia2 - 0.1, 490, 160, tag("TERMINI–CENTOCELLE", C.card, C.ink, 50, 22, -2), 0.35) + '</g>';
    var ds = popT(t, A.dismessa - 0.1, 0.35);
    if (ds.o > 0 && tb > 0) o += '<g opacity="' + Math.min(ds.o, tb) + '" transform="translate(490,800) rotate(-6) scale(' + lerp(2, 1, eo(P(t, A.dismessa - 0.1, 0.3))) + ')"><rect x="-200" y="-56" width="400" height="100" rx="12" fill="' + C.card + '" opacity=".9"/><rect x="-200" y="-56" width="400" height="100" rx="12" fill="none" stroke="' + ROSSO + '" stroke-width="8"/>' +
      T(0, 22, "DISMESSA", { size: 64, anchor: "middle", fill: ROSSO, weight: 700, ls: 6 }) + '</g>';
    var bu = popT(t, A.autobus - 0.2, 0.45);
    if (bu.o > 0) o += '<g opacity="' + bu.o + '">' + autobus(lerp(-200, 330, eo(P(t, A.autobus - 0.2, 1.0))), 860, 0.9) + '</g>';
    var mc = popT(t, A.metro - 0.2, 0.4);
    if (mc.o > 0) o += '<g opacity="' + mc.o + '" transform="translate(760,200) scale(' + mc.s + ')">' + metroC(0, 0, 1) + '</g>';
    o += popG(t, A.autobus - 0.1, 370, 200, tag("PER ORA: BUS E METRO C", C.card, C.q, 44, 18, -2), 0.35);
    return o;
  };

  // il tram futuro, solo contorno tratteggiato
  function tramFuturo(x, y, s, k) {
    return '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')" opacity="' + k + '"><path d="M -360 -100 L 330 -100 Q 380 -96 390 -40 L 390 -10 L -360 -10 Z" fill="#E8F0F6" stroke="' + BLU + '" stroke-width="5" stroke-dasharray="16 10"/>' +
      [-330, -250, -170, -90, -10, 70, 150, 230].map(function (wx) { return '<rect x="' + wx + '" y="-86" width="56" height="40" rx="6" fill="none" stroke="' + BLU + '" stroke-width="3" stroke-dasharray="8 6"/>'; }).join("") +
      '<path d="M 0 -100 L 20 -140 L 40 -100" fill="none" stroke="' + BLU + '" stroke-width="4"/></g>';
  }

  // ---------- 7 · RISPOSTA ----------
  QN.scene.risposta = function (t) {
    var o = '<rect width="' + CW + '" height="430" fill="' + SKY + '"/>';
    o += '<rect y="330" width="' + CW + '" height="100" fill="' + STRADA + '"/><line x1="0" y1="372" x2="' + CW + '" y2="372" stroke="' + BINARIO + '" stroke-width="5"/><line x1="0" y1="390" x2="' + CW + '" y2="390" stroke="' + BINARIO + '" stroke-width="5"/>';
    o += tramFuturo(lerp(1400, 560, eo(P(t, A.tram - 0.3, 1.8))), 372, 0.7, P(t, A.tram - 0.3, 0.4));
    o += popG(t, A.previsto - 0.1, 220, 120, tag("PREVISTO", C.card, BLU, 44, 18, -4), 0.35);
    o += '<rect y="430" width="' + CW + '" height="470" fill="' + C.card + '" opacity=".97"/><line x1="0" y1="430" x2="' + CW + '" y2="430" stroke="' + C.ink + '" stroke-width="5"/>';
    o += popG(t, A.risp - 0.05, 490, 545, QN.marchio(0, 0, 100, { anchor: "middle", maxW: 880 }), 0.35);
    var p1 = 1 - P(t, A.gara - 0.4, 0.3);
    if (p1 > 0) o += '<g opacity="' + p1 + '">' +
      popG(t, A.tram - 0.2, 490, 670, tag("AL SUO POSTO, UN TRAM", C.card, BLU, 50, 20, -2), 0.35) +
      popG(t, A.vergata - 0.6, 490, 770, T(0, 0, "Termini – Giardinetti – Tor Vergata", { f: "Ser", size: 46, anchor: "middle", fill: C.qd }), 0.35) +
      popG(t, A.deposito2 - 0.2, 490, 850, T(0, 0, "e un nuovo deposito a Centocelle", { f: "Ser", size: 42, anchor: "middle", fill: C.qd }), 0.35) + '</g>';
    o += popG(t, A.gara - 0.1, 490, 690, tag("GARA DA 252 MILIONI", C.card, C.ink, 56, 22, -2), 0.35);
    o += popG(t, A.marzo - 0.2, 490, 800, T(0, 0, "uscita a marzo 2026", { f: "Ser", size: 50, anchor: "middle", fill: C.qd }), 0.35);
    return o;
  };
})();
