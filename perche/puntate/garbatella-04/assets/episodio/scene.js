/* ==========================================================================
   "Perché nove anni?" n.4 · GARBATELLA — il ponte di via Giulio Rocco
   Cartolina 980 × 900 px, t = secondi del video.
   ========================================================================== */
(function () {
  "use strict";
  var C = QN.C, A = QN.A, CW = QN.CW, CH = QN.CH;
  var clamp = QN.clamp, lerp = QN.lerp, P = QN.P, eo = QN.eo;
  var T = QN.T, G = QN.G, popT = QN.popT, popG = QN.popG, tag = QN.tag;

  function annoCalendario(t) { return Math.min(2025, 2017 + Math.floor(Math.max(0, t - A.passano) / 0.55)); }
  QN.periodo = function (t) {
    if (t >= A.torniamo && t < A.passano) return { testo: "2016", colore: C.qd };
    if (t >= A.passano && t < A.dett) return { testo: String(annoCalendario(t)), colore: C.qd };
    if (t >= A.dett && t < A.fino) return { testo: "2025", colore: C.qd };
    return { testo: "OGGI", colore: C.tree2 };
  };

  var SKY = "#DCE5EA", TERRA = "#CDB894", TERRA2 = "#B49C74", MURO = "#C9C2B4", ACC = "#6D7A86", ACC2 = "#4E5A66", ROSSO = C.acc;
  var CASE = ["#E2B9A0", "#D9A68A", "#E8C9AE"];

  // sezione: due sponde, la trincea con i binari; il ponte da xa a xb
  function trincea(t, conTreni) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + SKY + '"/>';
    // case dei due quartieri
    for (var i = 0; i < 3; i++) {
      o += '<rect x="' + (10 + i * 80) + '" y="' + (330 - i * 30) + '" width="72" height="' + (200 + i * 30) + '" fill="' + CASE[i] + '" stroke="' + C.ink + '" stroke-width="3"/>';
      o += '<rect x="' + (740 + i * 80) + '" y="' + (300 + i * 20) + '" width="72" height="' + (230 - i * 20) + '" fill="' + CASE[(i + 1) % 3] + '" stroke="' + C.ink + '" stroke-width="3"/>';
    }
    o += '<path d="M 0 530 L 250 530 L 300 800 L 680 800 L 730 530 L 980 530 L 980 900 L 0 900 Z" fill="' + TERRA + '" stroke="' + C.ink + '" stroke-width="4"/>';
    o += '<path d="M 300 800 L 680 800" stroke="' + TERRA2 + '" stroke-width="8"/>';
    o += '<rect x="300" y="786" width="380" height="10" fill="#6E6559"/>';
    if (conTreni) {
      var a = popT(t, A.metro1 - 0.3, 0.4), b = popT(t, A.treno1 - 0.3, 0.4);
      if (a.o > 0) o += '<g opacity="' + a.o + '" transform="translate(400,786) scale(' + a.s + ')">' + frontale("#2F6FA8", "B") + '</g>';
      if (b.o > 0) o += '<g opacity="' + b.o + '" transform="translate(580,786) scale(' + b.s + ')">' + frontale("#F5F3EC", "") + '</g>';
    }
    return o;
  }
  function frontale(col, lettera) {
    var r = '<rect x="-70" y="-190" width="140" height="190" rx="20" fill="' + col + '" stroke="' + C.ink + '" stroke-width="5"/>' +
      '<rect x="-52" y="-170" width="104" height="70" rx="8" fill="#A9C7D6" stroke="' + C.ink + '" stroke-width="3"/>' +
      '<circle cx="-40" cy="-40" r="10" fill="#F2C94C"/><circle cx="40" cy="-40" r="10" fill="#F2C94C"/>';
    if (lettera) r += '<rect x="-24" y="-92" width="48" height="44" rx="6" fill="#fff" stroke="' + C.ink + '" stroke-width="3"/>' + T(0, -58, lettera, { size: 40, anchor: "middle", fill: "#2F6FA8", weight: 700 });
    return r;
  }
  // il ponte vecchio (muratura) o nuovo (travata d'acciaio)
  function ponteVecchio(op) {
    return '<g opacity="' + op + '"><path d="M 220 500 L 760 500 L 760 540 L 700 540 Q 490 640 280 540 L 220 540 Z" fill="' + MURO + '" stroke="' + C.ink + '" stroke-width="5"/>' +
      '<line x1="220" y1="500" x2="760" y2="500" stroke="' + C.ink + '" stroke-width="5"/></g>';
  }
  function travata(x, y, w, op) {
    var r = '<g opacity="' + (op === undefined ? 1 : op) + '" transform="translate(' + x + ',' + y + ')"><rect x="' + (-w / 2) + '" y="-14" width="' + w + '" height="20" fill="' + ACC2 + '" stroke="' + C.ink + '" stroke-width="4"/>' +
      '<rect x="' + (-w / 2) + '" y="-80" width="' + w + '" height="12" fill="' + ACC + '" stroke="' + C.ink + '" stroke-width="4"/>';
    for (var k = 0; k <= 10; k++) {
      var xx = -w / 2 + k * w / 10;
      r += '<line x1="' + xx + '" y1="-68" x2="' + xx + '" y2="-14" stroke="' + ACC2 + '" stroke-width="5"/>';
      if (k < 10) r += '<line x1="' + xx + '" y1="' + (k % 2 ? -68 : -14) + '" x2="' + (xx + w / 10) + '" y2="' + (k % 2 ? -14 : -68) + '" stroke="' + ACC + '" stroke-width="5"/>';
    }
    return r + '</g>';
  }

  // ---------- 1 · GANCIO ----------
  QN.scene.gancio = function (t) {
    var o = trincea(t, false) + ponteVecchio(1);
    // transenna rossa e bianca sul ponte
    var tr = P(t, A.chiuso1 - 0.2, 0.4);
    if (tr > 0) for (var i = 0; i < 6; i++) o += '<rect x="' + (300 + i * 66) + '" y="460" width="66" height="26" fill="' + (i % 2 ? "#fff" : ROSSO) + '" stroke="' + C.ink + '" stroke-width="3" opacity="' + tr + '"/>';
    var l1 = popT(t, -1, 0.35), l2 = popT(t, A.chiuso1 - 0.5, 0.35), l3 = popT(t, A.nove1 - 0.4, 0.4);
    var th = lerp(lerp(118, 200, eo(P(t, A.chiuso1 - 0.55, 0.3))), 300, eo(P(t, A.nove1 - 0.45, 0.3)));
    o += '<g transform="translate(40,60) rotate(-2)">' +
      '<rect width="900" height="' + th + '" rx="26" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5" opacity="' + l1.o + '"/>' +
      G(T(36, 88, "PERCHÉ IL PONTE", { size: 64 }), "", l1.o) +
      G(T(36, 172, "È RIMASTO CHIUSO", { size: 64 }), "", l2.o) +
      G(T(36, 268, 'nove anni<tspan fill="' + C.acc + '">?</tspan>', { f: "Ser", size: 64, fill: C.q }), "", l3.o) + "</g>";
    return o;
  };

  // ---------- 2 · LUOGO: il ponte sopra metro e treno ----------
  QN.scene.luogo = function (t) {
    var o = trincea(t, true) + travata(490, 520, 600, 1);
    var a1 = 1 - P(t, A.unisce - 0.4, 0.3);
    if (a1 > 0) o += '<g opacity="' + a1 + '">' + popG(t, A.giulio - 0.2, 490, 160, tag("VIA GIULIO ROCCO", C.card, C.q, 56, 22, -3), 0.35) + '</g>';
    o += popG(t, A.treno1 + 0.3, 490, 870, tag("METRO B E TRENO PER OSTIA", C.card, C.ink, 40, 16, 2), 0.35);
    o += popG(t, A.unisce - 0.1, 160, 200, T(0, 0, "Garbatella", { f: "Ser", size: 54, anchor: "middle", fill: C.qd }), 0.35);
    o += popG(t, A.unisce + 0.3, 830, 200, T(0, 0, "Ostiense", { f: "Ser", size: 54, anchor: "middle", fill: C.qd }), 0.35);
    var fr = eo(P(t, A.unisce, 0.8));
    if (fr > 0) o += '<path d="M 250 240 Q 490 ' + lerp(240, 150, fr) + ' ' + lerp(250, 730, fr) + ' 240" fill="none" stroke="' + ROSSO + '" stroke-width="7" stroke-dasharray="14 10"/>';
    return o;
  };

  // ---------- 3 · 2016: il terremoto, il ponte chiuso ----------
  QN.scene.storia = function (t) {
    var o = QN.sfondoEpoca(t, false);
    o += '<g transform="translate(0,40)">' + '<path d="M 0 530 L 250 530 L 300 800 L 680 800 L 730 530 L 980 530 L 980 900 L 0 900 Z" fill="' + TERRA + '" opacity=".8" stroke="' + C.ink + '" stroke-width="4"/>' + ponteVecchio(1);
    // la crepa
    var cr = eo(P(t, A.terremoto - 0.1, 0.8));
    if (cr > 0) o += '<path d="M 470 500 L 490 530 L 476 560 L 500 590 L 488 610" fill="none" stroke="' + C.ink + '" stroke-width="6" stroke-dasharray="' + 140 * cr + ' 200"/>';
    // transenna
    var tr = popT(t, A.chiuso2 - 0.1, 0.4);
    if (tr.o > 0) {
      o += '<g opacity="' + tr.o + '" transform="translate(490,440) scale(' + tr.s + ')">';
      for (var i = -3; i < 3; i++) o += '<rect x="' + (i * 70) + '" y="-30" width="70" height="34" fill="' + (i % 2 ? "#fff" : ROSSO) + '" stroke="' + C.ink + '" stroke-width="3"/>';
      o += '<line x1="-200" y1="4" x2="-200" y2="60" stroke="' + C.ink + '" stroke-width="6"/><line x1="200" y1="4" x2="200" y2="60" stroke="' + C.ink + '" stroke-width="6"/>' +
        T(0, -50, "CHIUSO", { size: 56, anchor: "middle", fill: ROSSO, weight: 700, ls: 4 }) + '</g>';
    }
    o += '</g>';
    var a1 = 1 - P(t, A.chiuso2 - 0.4, 0.3);
    if (a1 > 0) o += '<g opacity="' + a1 + '">' + popG(t, A.a1921 - 0.2, 490, 340, tag("IL VECCHIO PONTE DEL 1921", C.card, C.ink, 46, 20, -2), 0.35) + '</g>';
    // il giro
    var gi = eo(P(t, A.giro - 0.6, 1.0));
    if (gi > 0) {
      o += '<path d="M 140 560 Q 140 260 490 250 Q 840 260 840 560" fill="none" stroke="' + C.q + '" stroke-width="8" stroke-dasharray="' + 1100 * gi + ' 1200"/>';
      o += popG(t, A.giro - 0.2, 490, 200, T(0, 0, "bisogna fare il giro", { f: "Ser", size: 50, anchor: "middle", fill: C.q }), 0.35);
    }
    o += QN.timbroSbatte(t, A.a2016 - 0.1, "", "", "2016", C.qd);
    return o;
  };

  // ---------- 4 · GLI ANNI PASSANO ----------
  QN.scene.anni = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.past + '"/>' + QN.retino(CW, CH, 0.05);
    var y = annoCalendario(t);
    var fl = ((t - A.passano) / 0.55) % 1;
    var cal = '<g transform="translate(300,430)"><rect x="-150" y="-150" width="300" height="320" rx="16" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="6"/>' +
      '<rect x="-150" y="-150" width="300" height="70" rx="16" fill="' + ROSSO + '" stroke="' + C.ink + '" stroke-width="6"/>' +
      '<circle cx="-80" cy="-160" r="12" fill="' + C.ink + '"/><circle cx="80" cy="-160" r="12" fill="' + C.ink + '"/>' +
      T(0, 60, String(y), { size: 110, anchor: "middle", fill: C.ink, weight: 700 });
    if (y < 2025 && fl < 0.3) cal += '<rect x="-150" y="-80" width="300" height="' + (250 * (1 - fl / 0.3)) + '" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="3" opacity=".9"/>';
    o += cal + '</g>';
    o += popG(t, A.fermi1 - 0.2, 700, 330, tag("LAVORI FERMI", C.card, ROSSO, 56, 22, 3), 0.35);
    var q = popT(t, A.vicenda - 0.3, 0.45);
    if (q.o > 0) o += '<g opacity="' + q.o + '" transform="translate(490,720) scale(' + q.s + ') rotate(-2)"><rect x="-420" y="-80" width="840" height="170" rx="20" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5"/>' +
      T(0, -12, "«una vicenda lunga", { f: "Ser", size: 54, anchor: "middle", fill: C.qd }) + T(0, 52, "e travagliata»", { f: "Ser", size: 54, anchor: "middle", fill: C.qd }) + '</g>';
    o += popG(t, A.comune - 0.2, 700, 470, T(0, 0, "dice il Comune", { f: "Ser", size: 46, anchor: "middle", fill: C.qd }), 0.35);
    return o;
  };

  // gru con il braccio a traliccio
  function gru(x, y, hook) {
    var r = '<g transform="translate(' + x + ',' + y + ')"><rect x="-60" y="-40" width="160" height="60" fill="#F2C230" stroke="' + C.ink + '" stroke-width="4"/>' +
      '<circle cx="-30" cy="24" r="16" fill="' + C.ink + '"/><circle cx="70" cy="24" r="16" fill="' + C.ink + '"/>';
    r += '<path d="M 0 -40 L 260 -560 L 280 -550 L 30 -40 Z" fill="none" stroke="#C99A16" stroke-width="8"/>';
    for (var k = 1; k < 9; k++) r += '<line x1="' + (k * 30) + '" y1="' + (-40 - k * 58) + '" x2="' + (k * 30 + 22) + '" y2="' + (-40 - k * 58 + 8) + '" stroke="#C99A16" stroke-width="5"/>';
    r += '<line x1="270" y1="-555" x2="270" y2="' + hook + '" stroke="' + C.ink + '" stroke-width="3"/>';
    return r + '</g>';
  }

  // ---------- 5 · IL DETTAGLIO: il ponte arriva già fatto ----------
  QN.scene.dettaglio = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + SKY + '"/>';
    var a1 = 1 - P(t, A.nuovo1 - 0.4, 0.3);
    if (a1 > 0) o += '<g opacity="' + a1 + '"><rect width="' + CW + '" height="' + CH + '" fill="' + C.past + '"/>' + QN.retino(CW, CH, 0.06) + popG(t, A.dett + 0.05, 490, 450, tag("IL DETTAGLIO", C.card, C.acc, 64, 28, -4), 0.35) + '</g>';
    var sc = P(t, A.nuovo1 - 0.4, 0.4);
    if (sc > 0) {
      var g = '<g opacity="' + sc + '">' + '<path d="M 0 600 L 250 600 L 300 860 L 680 860 L 730 600 L 980 600 L 980 900 L 0 900 Z" fill="' + TERRA + '" stroke="' + C.ink + '" stroke-width="4"/>';
      var cala = eo(P(t, A.calato - 0.4, 1.6));
      var yT = lerp(300, 610, cala);
      g += gru(40, 580, -555 + 0) ; // braccio
      g += '<line x1="310" y1="25" x2="310" y2="' + (yT - 80) + '" stroke="' + C.ink + '" stroke-width="4"/>';
      g += '<line x1="310" y1="' + (yT - 80) + '" x2="250" y2="' + (yT - 80) + '" stroke="' + C.ink + '" stroke-width="3"/><line x1="310" y1="' + (yT - 80) + '" x2="730" y2="' + (yT - 80) + '" stroke="' + C.ink + '" stroke-width="3"/>';
      g += travata(490, yT, 520, 1);
      o += g + '</g>';
    }
    var a2 = 1 - P(t, A.sette - 0.4, 0.3);
    if (a2 > 0) o += '<g opacity="' + a2 + '">' + popG(t, A.acciaio - 0.2, 720, 420, tag("ACCIAIO", C.card, "#4E5A66", 56, 22, -3), 0.35) +
      popG(t, A.ton - 0.2, 720, 520, T(0, 0, "370 tonnellate", { f: "Ser", size: 56, anchor: "middle", fill: C.qd }), 0.35) + '</g>';
    o += popG(t, A.gru - 0.2, 540, 220, tag("UNA GRU GIGANTE", C.card, "#C99A16", 48, 20, -2), 0.35);
    o += popG(t, A.treni - 0.2, 490, 760, tag("TRENI FERMI SOLO POCHI GIORNI", C.card, C.q, 42, 18, 2), 0.35);
    o += QN.timbroSbatte(t, A.sette - 0.1, "7", "SET", "2025", C.qd, 830, 150);
    return o;
  };

  // ---------- 6 · GENNAIO 2026: il ponte riapre, più largo ----------
  QN.scene.oggi = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="#EEF2EC"/>' + QN.retino(CW, CH, 0.05);
    var lw = 1 - P(t, A.costo - 0.4, 0.3);
    if (lw > 0) {
      var g = '<g opacity="' + lw + '">';
      // due carreggiate viste dall'alto: vecchia (8,40) e nuova (13,40)
      var sV = 26, nuovo = eo(P(t, A.largo - 0.2, 0.8));
      var hV = 8.4 * sV, hN = lerp(8.4, 13.4, nuovo) * sV;
      g += '<rect x="120" y="' + (520 - hN / 2) + '" width="740" height="' + hN + '" fill="#9A9690" stroke="' + C.ink + '" stroke-width="5"/>';
      var mk = eo(P(t, A.marciapiedi - 0.2, 0.6));
      var mw = lerp(1.2, 2.4, mk) * sV;
      g += '<rect x="120" y="' + (520 - hN / 2) + '" width="740" height="' + mw + '" fill="#D8D2C6" stroke="' + C.ink + '" stroke-width="3"/><rect x="120" y="' + (520 + hN / 2 - mw) + '" width="740" height="' + mw + '" fill="#D8D2C6" stroke="' + C.ink + '" stroke-width="3"/>';
      g += '<rect x="120" y="' + (520 - hV / 2) + '" width="740" height="' + hV + '" fill="none" stroke="' + ROSSO + '" stroke-width="5" stroke-dasharray="16 10" opacity="' + nuovo + '"/>';
      g += '<line x1="900" y1="' + (520 - hN / 2) + '" x2="900" y2="' + (520 + hN / 2) + '" stroke="' + C.ink + '" stroke-width="5"/>';
      g += '</g>';
      o += g;
      o += '<g opacity="' + lw + '">' + popG(t, A.largo - 0.1, 430, 160, tag("LARGO 13,40 METRI", C.card, C.q, 54, 22, -2), 0.35) +
        popG(t, A.cinque - 0.2, 490, 860, T(0, 0, "cinque metri più di prima (8,40)", { f: "Ser", size: 44, anchor: "middle", fill: ROSSO }), 0.35) + '</g>';
      if (t > A.marciapiedi - 0.2) o += '<g opacity="' + lw + '">' + popG(t, A.marciapiedi - 0.1, 430, 260, T(0, 0, "marciapiedi raddoppiati", { f: "Ser", size: 46, anchor: "middle", fill: C.qd }), 0.35) + '</g>';
    }
    o += popG(t, A.costo - 0.1, 490, 450, tag("COSTO: 4,8 MILIONI", C.card, C.ink, 60, 24, -2), 0.35);
    o += popG(t, A.meta - 0.2, 490, 580, T(0, 0, "metà dalla Regione", { f: "Ser", size: 56, anchor: "middle", fill: C.qd }), 0.35);
    o += QN.timbroSbatte(t, A.gennaio - 0.1, "", "GEN", "2026", C.acc, 830, 150);
    return o;
  };

  // ---------- 7 · RISPOSTA ----------
  QN.scene.risposta = function (t) {
    var o = '<rect width="' + CW + '" height="430" fill="' + SKY + '"/>';
    o += '<path d="M 0 300 L 250 300 L 290 430 L 690 430 L 730 300 L 980 300 L 980 430 L 0 430 Z" fill="' + TERRA + '" stroke="' + C.ink + '" stroke-width="4"/>';
    o += travata(490, 300, 560, 1);
    // gente che attraversa
    var px = lerp(230, 750, ((t - A.risp) / 6) % 1);
    o += '<g transform="translate(' + px + ',210)"><circle cx="0" cy="-42" r="10" fill="' + C.ink + '"/><line x1="0" y1="-32" x2="0" y2="0" stroke="' + C.ink + '" stroke-width="7" stroke-linecap="round"/></g>';
    o += '<rect y="430" width="' + CW + '" height="470" fill="' + C.card + '" opacity=".97"/><line x1="0" y1="430" x2="' + CW + '" y2="430" stroke="' + C.ink + '" stroke-width="5"/>';
    o += popG(t, A.risp - 0.05, 490, 545, QN.marchio(0, 0, 100, { anchor: "middle", maxW: 880 }), 0.35);
    var p1 = 1 - P(t, A.alla - 0.3, 0.3);
    if (p1 > 0) o += '<g opacity="' + p1 + '">' +
      popG(t, A.ferrovia - 0.4, 490, 670, tag("SOPRA METRO E FERROVIA", C.card, C.q, 50, 20, -2), 0.35) +
      popG(t, A.fermo - 0.4, 490, 790, T(0, 0, "e un cantiere fermo per anni", { f: "Ser", size: 50, anchor: "middle", fill: ROSSO }), 0.35) + '</g>';
    o += popG(t, A.nuovo2 - 0.5, 490, 720, tag("ALLA FINE, UN PONTE NUOVO", C.card, C.ink, 52, 22, -2), 0.35);
    return o;
  };
})();
