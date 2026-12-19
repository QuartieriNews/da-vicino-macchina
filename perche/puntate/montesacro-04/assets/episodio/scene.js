/* ==========================================================================
   "Perché alla fonte?" n.4 · MONTESACRO — l'Acqua Sacra di via Passo del Furlo
   Cartolina 980 × 900 px, t = secondi del video.
   ========================================================================== */
(function () {
  "use strict";
  var C = QN.C, A = QN.A, CW = QN.CW, CH = QN.CH;
  var clamp = QN.clamp, lerp = QN.lerp, P = QN.P, eo = QN.eo;
  var T = QN.T, G = QN.G, popT = QN.popT, popG = QN.popG, tag = QN.tag;

  QN.periodo = function (t) {
    if (t >= A.torniamo && t < A.dett) return { testo: "1911", colore: C.qd };
    if (t >= A.dett && t < A.nome) return { testo: "1919", colore: C.qd };
    return { testo: "OGGI", colore: C.tree2 };
  };

  var SKY = "#DCE7EE", STRADA = "#B9B2A6", MURO = "#E6D6B8", MURO2 = "#CBB48E", ACQUA = "#7FB6D6", ACQUA2 = "#4F8EB4", VETRO = "#9CC9A5", ROSSO = C.acc;
  var TERRA = "#B89B74", TERRA2 = "#9C7E5A", PRATO = "#A9C47E";

  function h(i) { var x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); }

  // persona con bottiglia (b = 0) o tanica (b = 1)
  function persona(x, y, s, b, col) {
    var r = '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')">';
    r += '<circle cx="0" cy="-118" r="18" fill="' + C.ink + '"/>';
    r += '<path d="M -22 -96 L 22 -96 L 26 -30 L -26 -30 Z" fill="' + col + '" stroke="' + C.ink + '" stroke-width="3"/>';
    r += '<line x1="-12" y1="-30" x2="-14" y2="0" stroke="' + C.ink + '" stroke-width="9" stroke-linecap="round"/><line x1="12" y1="-30" x2="14" y2="0" stroke="' + C.ink + '" stroke-width="9" stroke-linecap="round"/>';
    r += '<line x1="22" y1="-88" x2="34" y2="-52" stroke="' + C.ink + '" stroke-width="7" stroke-linecap="round"/>';
    if (b) r += '<rect x="28" y="-56" width="36" height="44" rx="5" fill="#F2F2EA" stroke="' + C.ink + '" stroke-width="3"/><rect x="40" y="-64" width="12" height="10" fill="#4F8EB4" stroke="' + C.ink + '" stroke-width="2"/>';
    else r += '<rect x="30" y="-54" width="16" height="40" rx="5" fill="' + VETRO + '" stroke="' + C.ink + '" stroke-width="3"/><rect x="34" y="-64" width="8" height="12" fill="' + VETRO + '" stroke="' + C.ink + '" stroke-width="2"/>';
    return r + '</g>';
  }
  function cancello(x, y) {
    var r = '<g transform="translate(' + x + ',' + y + ')"><rect x="-260" y="-300" width="520" height="300" fill="' + MURO + '" stroke="' + C.ink + '" stroke-width="5"/>';
    r += '<path d="M -280 -300 L 0 -380 L 280 -300 Z" fill="#B86A4B" stroke="' + C.ink + '" stroke-width="5"/>';
    r += '<path d="M -110 0 L -110 -170 Q 0 -240 110 -170 L 110 0 Z" fill="#3E4A3A" stroke="' + C.ink + '" stroke-width="4"/>';
    for (var k = -90; k <= 90; k += 30) r += '<line x1="' + k + '" y1="0" x2="' + k + '" y2="' + (-170 - (90 - Math.abs(k)) * 0.6) + '" stroke="#9AA88E" stroke-width="5"/>';
    return r + '</g>';
  }
  function bolle(t, x, y, w, hgt, n, op) {
    var o = '';
    for (var i = 0; i < n; i++) {
      var bx = x + h(i) * w, sp = 40 + h(i + 7) * 60;
      var by = y - ((t * sp + h(i + 3) * hgt) % hgt);
      o += '<circle cx="' + bx + '" cy="' + by + '" r="' + (3 + h(i + 5) * 6) + '" fill="none" stroke="#fff" stroke-width="2.5" opacity="' + (op === undefined ? 0.85 : op) + '"/>';
    }
    return o;
  }

  // ---------- 1 · GANCIO ----------
  QN.scene.gancio = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + SKY + '"/><rect y="760" width="' + CW + '" height="140" fill="' + STRADA + '"/>';
    o += cancello(490, 760);
    for (var i = 0; i < 6; i++) o += persona(140 + i * 140, 840, 0.95, i % 2, ["#C46B5A", "#5E86A8", "#8AA35A"][i % 3]);
    var l1 = popT(t, -1, 0.35), l2 = popT(t, A.bottiglie1 - 0.6, 0.35), l3 = popT(t, A.fonte1 - 0.4, 0.4);
    var th = lerp(lerp(118, 200, eo(P(t, A.bottiglie1 - 0.65, 0.3))), 300, eo(P(t, A.fonte1 - 0.45, 0.3)));
    o += '<g transform="translate(40,60) rotate(-2)">' +
      '<rect width="900" height="' + th + '" rx="26" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5" opacity="' + l1.o + '"/>' +
      G(T(36, 88, "PERCHÉ A MONTESACRO", { size: 64 }), "", l1.o) +
      G(T(36, 172, "SI RIEMPIONO LE BOTTIGLIE", { size: 58 }), "", l2.o) +
      G(T(36, 268, 'alla fonte<tspan fill="' + C.acc + '">?</tspan>', { f: "Ser", size: 64, fill: ACQUA2 }), "", l3.o) + "</g>";
    return o;
  };

  // ---------- 2 · LUOGO: la fila con le bottiglie ----------
  QN.scene.luogo = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + SKY + '"/><rect y="700" width="' + CW + '" height="200" fill="' + STRADA + '"/>';
    o += cancello(490, 700);
    // la fila entra da destra
    var fl = P(t, A.fila - 0.4, 2.0);
    for (var i = 0; i < 6; i++) {
      var k = clamp(fl * 1.6 - i * 0.12);
      if (k <= 0) continue;
      o += '<g opacity="' + clamp(k * 3) + '">' + persona(lerp(1100, 150 + i * 135, eo(k)), 800, 1.0, i % 2, ["#C46B5A", "#5E86A8", "#8AA35A"][i % 3]) + '</g>';
    }
    // dentro: l'acqua
    var sg = P(t, A.sorgente - 0.3, 0.5);
    if (sg > 0) o += '<g opacity="' + sg + '"><path d="M 400 700 L 400 560 Q 490 500 580 560 L 580 700 Z" fill="' + ACQUA + '" opacity=".9"/>' + bolle(t, 410, 700, 160, 150, 12) + '</g>';
    var a1 = 1 - P(t, A.fila - 0.4, 0.3);
    if (a1 > 0) o += '<g opacity="' + a1 + '">' + popG(t, A.passo - 0.2, 490, 160, tag("VIA PASSO DEL FURLO", C.card, C.q, 54, 22, -3), 0.35) + '</g>';
    var a2 = 1 - P(t, A.sorgente - 0.5, 0.3);
    if (a2 > 0) o += '<g opacity="' + a2 + '">' + popG(t, A.taniche1 - 0.2, 490, 170, T(0, 0, "bottiglie vuote e taniche", { f: "Ser", size: 52, anchor: "middle", fill: C.qd }), 0.35, 0) + '</g>';
    o += popG(t, A.minerale1 - 0.3, 490, 160, tag("ACQUA MINERALE", C.card, ACQUA2, 60, 24, -2), 0.35);
    o += popG(t, A.piena - 0.2, 490, 250, T(0, 0, "in piena città", { f: "Ser", size: 52, anchor: "middle", fill: C.qd }), 0.35);
    return o;
  };

  // ---------- 3 · 1911: il pozzo, l'acqua frizzante ----------
  QN.scene.storia = function (t) {
    var o = QN.sfondoEpoca(t, false);
    o += '<rect y="420" width="' + CW + '" height="480" fill="' + TERRA + '" opacity=".75"/><path d="M 0 620 L 980 640" stroke="' + TERRA2 + '" stroke-width="6" opacity=".5"/><path d="M 0 760 L 980 740" stroke="' + TERRA2 + '" stroke-width="6" opacity=".5"/>';
    // la torre di trivellazione
    o += '<g transform="translate(490,420)"><path d="M -90 0 L 0 -260 L 90 0" fill="none" stroke="' + C.ink + '" stroke-width="7"/>';
    for (var k = 1; k < 5; k++) o += '<line x1="' + (-90 + k * 18) + '" y1="' + (-k * 52) + '" x2="' + (90 - k * 18) + '" y2="' + (-k * 52) + '" stroke="' + C.ink + '" stroke-width="4"/>';
    o += '</g>';
    var sc = eo(P(t, A.scava - 0.2, 1.6));
    if (sc > 0) o += '<rect x="480" y="420" width="20" height="' + 420 * sc + '" fill="#4A3A2C"/>';
    var aq = eo(P(t, A.acqua1 - 0.2, 1.2));
    if (aq > 0) {
      o += '<rect x="476" y="' + lerp(840, 380, aq) + '" width="28" height="' + lerp(0, 460, aq) + '" fill="' + ACQUA + '"/>';
      o += '<ellipse cx="490" cy="' + lerp(840, 380, aq) + '" rx="' + 60 * aq + '" ry="' + 20 * aq + '" fill="' + ACQUA + '" opacity=".8"/>';
      o += bolle(t, 420, 420, 140, 220, 16, aq);
    }
    o += popG(t, A.frizzante - 0.4, 760, 560, T(0, 0, "leggermente", { f: "Ser", size: 46, anchor: "middle", fill: C.card }), 0.35);
    o += popG(t, A.frizzante - 0.1, 760, 620, T(0, 0, "frizzante", { f: "Ser", size: 56, anchor: "middle", fill: C.card }), 0.35);
    o += popG(t, A.sacra1 - 0.4, 230, 220, tag("ACQUA SACRA", C.card, ACQUA2, 62, 24, -4), 0.35);
    o += QN.timbroSbatte(t, A.a1911 - 0.1, "", "", "1911", C.qd);
    return o;
  };

  function villino(x, y, s, col) {
    return '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')"><rect x="-70" y="-110" width="140" height="110" fill="' + col + '" stroke="' + C.ink + '" stroke-width="4"/>' +
      '<path d="M -86 -110 L 0 -170 L 86 -110 Z" fill="#B86A4B" stroke="' + C.ink + '" stroke-width="4"/>' +
      '<rect x="-46" y="-86" width="30" height="34" fill="#F4EAD6" stroke="' + C.ink + '" stroke-width="2"/><rect x="16" y="-86" width="30" height="34" fill="#F4EAD6" stroke="' + C.ink + '" stroke-width="2"/>' +
      '<rect x="-14" y="-46" width="28" height="46" fill="#6E5A44"/><circle cx="-100" cy="-20" r="26" fill="' + C.tree + '"/><circle cx="100" cy="-24" r="22" fill="' + C.tree2 + '"/></g>';
  }
  function fonte(x, y, s) {
    return '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')"><rect x="-60" y="-120" width="120" height="120" fill="' + MURO + '" stroke="' + C.ink + '" stroke-width="4"/>' +
      '<path d="M -20 -70 L 20 -70 L 20 -60 L 8 -60 L 8 -50" fill="none" stroke="' + C.ink + '" stroke-width="6"/><line x1="8" y1="-50" x2="8" y2="-6" stroke="' + ACQUA + '" stroke-width="6"/>' +
      '<ellipse cx="8" cy="-4" rx="30" ry="8" fill="' + ACQUA + '"/></g>';
  }

  // ---------- 4 · IL DETTAGLIO: l'acqua prima del quartiere ----------
  QN.scene.dettaglio = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.past + '"/>' + QN.retino(CW, CH, 0.06);
    var a1 = 1 - P(t, A.lacqua - 0.5, 0.3);
    if (a1 > 0) o += '<g opacity="' + a1 + '">' + popG(t, A.dett + 0.05, 490, 450, tag("IL DETTAGLIO", C.card, C.acc, 64, 28, -4), 0.35) + '</g>';
    var sc = P(t, A.lacqua - 0.4, 0.4);
    if (sc > 0) {
      o += '<g opacity="' + sc + '"><rect y="680" width="' + CW + '" height="220" fill="' + PRATO + '"/>';
      o += fonte(180, 690, 1.3) + '</g>';
      o += popG(t, A.lacqua - 0.1, 180, 760, tag("PRIMA L'ACQUA", C.card, ACQUA2, 40, 16, -3), 0.35);
      var vl = P(t, A.quartiere - 0.2, 1.4);
      for (var i = 0; i < 4; i++) {
        var k = popT(t, A.quartiere - 0.2 + i * 0.3, 0.4);
        if (k.o > 0) o += '<g opacity="' + k.o + '" transform="translate(' + (440 + (i % 2) * 260) + ',' + (i < 2 ? 690 : 470) + ') scale(' + k.s + ')">' + villino(0, 0, 0.9, ["#E7CFA8", "#E2B9A0", "#E9D9BE", "#D7C3A2"][i]) + '</g>';
      }
      o += popG(t, A.citta - 0.2, 570, 180, tag("CITTÀ GIARDINO ANIENE", C.card, C.tree2, 50, 20, -2), 0.35);
      o += popG(t, A.dopo2 - 0.2, 570, 270, T(0, 0, "dopo la Prima guerra mondiale", { f: "Ser", size: 46, anchor: "middle", fill: C.qd }), 0.35);
    }
    return o;
  };

  // ---------- 5 · IL NOME: Sacra viene dal Monte Sacro ----------
  QN.scene.nome = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + SKY + '"/>';
    var via = 1 - P(t, A.monte - 0.4, 0.4);
    if (via > 0) {
      var g = '<g opacity="' + via + '">';
      var c1 = popT(t, A.culto - 0.3, 0.4), c2 = popT(t, A.miracolo - 0.3, 0.4);
      if (c1.o > 0) g += '<g opacity="' + c1.o + '" transform="translate(290,420) scale(' + c1.s + ')"><path d="M -90 60 L -90 -40 L 0 -100 L 90 -40 L 90 60 Z" fill="' + MURO + '" stroke="' + C.ink + '" stroke-width="5"/>' +
        '<rect x="-60" y="-30" width="16" height="90" fill="' + MURO2 + '"/><rect x="-8" y="-30" width="16" height="90" fill="' + MURO2 + '"/><rect x="44" y="-30" width="16" height="90" fill="' + MURO2 + '"/>' + T(0, 170, "un culto", { f: "Ser", size: 48, anchor: "middle", fill: C.qd }) + '</g>';
      if (c2.o > 0) g += '<g opacity="' + c2.o + '" transform="translate(690,420) scale(' + c2.s + ')"><circle cx="0" cy="-20" r="70" fill="#F2C94C" opacity=".45"/><circle cx="0" cy="-20" r="40" fill="#F2C94C" stroke="' + C.ink + '" stroke-width="4"/>' +
        '<path d="M 0 -110 L 0 -70 M 0 30 L 0 70 M -90 -20 L -50 -20 M 50 -20 L 90 -20" stroke="#C99A16" stroke-width="6"/>' + T(0, 170, "un miracolo", { f: "Ser", size: 48, anchor: "middle", fill: C.qd }) + '</g>';
      var x1 = P(t, A.culto + 0.3, 0.25), x2 = P(t, A.miracolo + 0.4, 0.25);
      if (x1 > 0) g += '<g opacity="' + x1 + '"><line x1="200" y1="330" x2="380" y2="500" stroke="' + ROSSO + '" stroke-width="12" stroke-linecap="round"/><line x1="380" y1="330" x2="200" y2="500" stroke="' + ROSSO + '" stroke-width="12" stroke-linecap="round"/></g>';
      if (x2 > 0) g += '<g opacity="' + x2 + '"><line x1="600" y1="330" x2="780" y2="500" stroke="' + ROSSO + '" stroke-width="12" stroke-linecap="round"/><line x1="780" y1="330" x2="600" y2="500" stroke="' + ROSSO + '" stroke-width="12" stroke-linecap="round"/></g>';
      g += popG(t, A.nome + 0.05, 490, 170, T(0, 0, "«Sacra» non viene da…", { f: "Ser", size: 56, anchor: "middle", fill: C.qd }), 0.35);
      o += g + '</g>';
    }
    var cl = P(t, A.monte - 0.4, 0.6);
    if (cl > 0) {
      o += '<g opacity="' + cl + '"><path d="M 0 900 L 0 640 Q 250 ' + lerp(700, 420, eo(cl)) + ' 520 ' + lerp(700, 460, eo(cl)) + ' Q 760 ' + lerp(700, 520, eo(cl)) + ' 980 640 L 980 900 Z" fill="' + PRATO + '" stroke="' + C.ink + '" stroke-width="5"/>';
      [[180, 640], [340, 520], [620, 540], [820, 620]].forEach(function (p, i) { o += QN.albero(p[0], p[1], 36, 0.9 + (i % 2) * 0.2); });
      o += '</g>';
      o += popG(t, A.monte - 0.1, 490, 300, tag("MONTE SACRO", C.card, C.ink, 72, 28, -3), 0.35);
      o += popG(t, A.collina - 0.2, 490, 410, T(0, 0, "la collina che dà il nome alla zona", { f: "Ser", size: 44, anchor: "middle", fill: C.qd }), 0.35);
    }
    return o;
  };

  function libro(x, y, s) {
    return '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')"><path d="M 0 -80 Q -70 -100 -140 -80 L -140 80 Q -70 60 0 80 Q 70 60 140 80 L 140 -80 Q 70 -100 0 -80 Z" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5"/>' +
      '<line x1="0" y1="-80" x2="0" y2="80" stroke="' + C.ink + '" stroke-width="4"/>' +
      [-50, -20, 10, 40].map(function (yy) { return '<line x1="-120" y1="' + yy + '" x2="-20" y2="' + (yy - 4) + '" stroke="#B9AE98" stroke-width="4"/><line x1="20" y1="' + (yy - 4) + '" x2="120" y2="' + yy + '" stroke="#B9AE98" stroke-width="4"/>'; }).join("") + '</g>';
  }

  // ---------- 6 · PIÙ DI UN SECOLO ----------
  QN.scene.secolo = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="#EEF3F4"/>' + QN.retino(CW, CH, 0.05);
    var sec = 1 - P(t, A.lodoli - 0.5, 0.3);
    if (sec > 0) {
      var anno = Math.round(lerp(1911, 2026, eo(P(t, A.centanni - 0.3, 2.0))));
      o += '<g opacity="' + sec + '">' + T(490, 470, String(anno), { f: "Ser", size: 200, anchor: "middle", fill: ACQUA2 }) + '</g>';
      o += '<g opacity="' + sec + '">' + popG(t, A.centanni - 0.2, 490, 230, tag("PIÙ DI CENT'ANNI", C.card, C.q, 56, 22, -2), 0.35) +
        popG(t, A.fermata - 0.3, 490, 620, T(0, 0, "la fonte non si è mai fermata", { f: "Ser", size: 50, anchor: "middle", fill: C.qd }), 0.35) + '</g>';
    }
    var lb = popT(t, A.lodoli - 0.3, 0.45);
    if (lb.o > 0) {
      o += '<g opacity="' + lb.o + '" transform="translate(490,330) scale(' + lb.s + ')">' + libro(0, 0, 1.2) + '</g>';
      o += popG(t, A.lodoli - 0.1, 490, 180, tag("MARCO LODOLI", C.card, C.ink, 56, 22, -3), 0.35);
      for (var i = 0; i < 7; i++) {
        var k = popT(t, A.taniche2 - 0.4 + i * 0.12, 0.35);
        if (k.o > 0) o += '<g opacity="' + k.o + '">' + persona(110 + i * 128, 820, 0.85 * k.s, i % 2, ["#C46B5A", "#5E86A8", "#8AA35A"][i % 3]) + '</g>';
      }
      o += popG(t, A.romani1 - 0.3, 490, 600, T(0, 0, "migliaia di romani", { f: "Ser", size: 54, anchor: "middle", fill: C.qd }), 0.35);
    }
    return o;
  };

  function nasone(x, y, s) {
    return '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')"><rect x="-34" y="-150" width="68" height="150" rx="10" fill="#6C6F70" stroke="' + C.ink + '" stroke-width="4"/>' +
      '<path d="M 34 -110 Q 70 -110 70 -80" fill="none" stroke="#6C6F70" stroke-width="12"/><line x1="70" y1="-74" x2="70" y2="-6" stroke="' + ACQUA + '" stroke-width="5"/></g>';
  }

  // ---------- 7 · OGGI: cannelle e vetro, sorgente privata ----------
  QN.scene.oggi = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + SKY + '"/><rect y="720" width="' + CW + '" height="180" fill="' + STRADA + '"/>';
    var p1 = 1 - P(t, A.privata - 0.4, 0.3);
    if (p1 > 0) {
      var g = '<g opacity="' + p1 + '"><rect x="100" y="380" width="460" height="340" fill="' + MURO + '" stroke="' + C.ink + '" stroke-width="5"/>';
      for (var i = 0; i < 3; i++) {
        var cx = 190 + i * 140;
        g += '<path d="M ' + (cx - 20) + ' 480 L ' + (cx + 20) + ' 480 L ' + (cx + 20) + ' 494 L ' + (cx + 6) + ' 494 L ' + (cx + 6) + ' 506" fill="none" stroke="' + C.ink + '" stroke-width="7"/>';
        var fl = P(t, A.cannelle - 0.3 + i * 0.15, 0.3);
        if (fl > 0) g += '<line x1="' + (cx + 6) + '" y1="506" x2="' + (cx + 6) + '" y2="' + lerp(506, 640, fl) + '" stroke="' + ACQUA + '" stroke-width="7"/>';
        g += '<rect x="' + (cx - 8) + '" y="640" width="28" height="70" rx="6" fill="' + VETRO + '" stroke="' + C.ink + '" stroke-width="3" opacity="' + clamp(fl * 2) + '"/>';
      }
      g += '</g>';
      o += g;
      o += '<g opacity="' + p1 + '">' + popG(t, A.cannelle - 0.2, 330, 300, tag("ALLE CANNELLE", C.card, ACQUA2, 50, 20, -3), 0.35) + '</g>';
      var vt = popT(t, A.vetro - 0.4, 0.4);
      if (vt.o > 0) {
        o += '<g opacity="' + Math.min(vt.o, p1) + '" transform="translate(760,560) scale(' + vt.s + ')">';
        for (var b = -1; b <= 1; b++) o += '<g transform="translate(' + b * 62 + ',0)"><rect x="-22" y="-100" width="44" height="140" rx="12" fill="' + VETRO + '" stroke="' + C.ink + '" stroke-width="4"/><rect x="-10" y="-136" width="20" height="40" fill="' + VETRO + '" stroke="' + C.ink + '" stroke-width="3"/></g>';
        o += '</g>';
        o += '<g opacity="' + p1 + '">' + popG(t, A.vetro - 0.2, 760, 300, T(0, 0, "o in vetro", { f: "Ser", size: 54, anchor: "middle", fill: C.qd }), 0.35) + '</g>';
      }
    }
    o += popG(t, A.privata - 0.2, 490, 260, tag("SORGENTE PRIVATA", C.card, C.ink, 60, 24, -2), 0.35);
    var ns = popT(t, A.nasone - 0.5, 0.4);
    if (ns.o > 0) {
      o += '<g opacity="' + ns.o + '" transform="translate(490,700) scale(' + ns.s + ')">' + nasone(0, 0, 1.6) + '</g>';
      var x = P(t, A.nasone + 0.05, 0.25);
      if (x > 0) o += '<g opacity="' + x + '"><line x1="380" y1="430" x2="620" y2="700" stroke="' + ROSSO + '" stroke-width="12" stroke-linecap="round"/><line x1="620" y1="430" x2="380" y2="700" stroke="' + ROSSO + '" stroke-width="12" stroke-linecap="round"/></g>';
      o += popG(t, A.nasone - 0.1, 490, 380, T(0, 0, "non un nasone", { f: "Ser", size: 56, anchor: "middle", fill: ROSSO }), 0.35);
    }
    return o;
  };

  // ---------- 8 · RISPOSTA ----------
  QN.scene.risposta = function (t) {
    var o = '<rect width="' + CW + '" height="170" fill="' + SKY + '"/>';
    for (var i = 0; i < 4; i++) o += villino(130 + i * 240, 170, 0.6, ["#E7CFA8", "#E2B9A0", "#E9D9BE", "#D7C3A2"][i]);
    o += '<rect y="170" width="' + CW + '" height="260" fill="' + TERRA + '"/>';
    o += '<path d="M 0 300 Q 250 270 490 300 T 980 300 L 980 400 Q 740 430 490 400 T 0 400 Z" fill="' + ACQUA + '" stroke="' + ACQUA2 + '" stroke-width="4"/>';
    o += bolle(t, 40, 400, 900, 100, 24);
    o += '<rect y="430" width="' + CW + '" height="470" fill="' + C.card + '" opacity=".97"/><line x1="0" y1="430" x2="' + CW + '" y2="430" stroke="' + C.ink + '" stroke-width="5"/>';
    o += popG(t, A.risp - 0.05, 490, 545, QN.marchio(0, 0, 100, { anchor: "middle", maxW: 880 }), 0.35);
    o += popG(t, A.risp + 2.2, 490, 680, tag("UN'ACQUA MINERALE SOTTO I PIEDI", C.card, ACQUA2, 46, 20, -2), 0.35);
    o += popG(t, A.secolo2 - 0.3, 490, 800, T(0, 0, "da più di un secolo, i romani vengono qui", { f: "Ser", size: 44, anchor: "middle", fill: C.qd }), 0.35);
    return o;
  };
})();
