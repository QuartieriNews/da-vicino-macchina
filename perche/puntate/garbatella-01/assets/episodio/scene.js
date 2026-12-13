/* ==========================================================================
   "Perché alle 11:25?" n.1 · GARBATELLA — l'orologio dell'Albergo Rosso
   Tono sobrio (decisione di Riccardo del 5/12): niente esplosioni, niente scene cruente.
   Cartolina 980 × 900 px, t = secondi del video, A.<ancora> = tempi delle parole.
   ========================================================================== */
(function () {
  "use strict";
  var C = QN.C, A = QN.A, CW = QN.CW, CH = QN.CH;
  var clamp = QN.clamp, lerp = QN.lerp, P = QN.P, eo = QN.eo, eio = QN.eio, bk = QN.bk;
  var T = QN.T, G = QN.G, popT = QN.popT, popG = QN.popG, tag = QN.tag;

  QN.periodo = function (t) {
    if (t >= A.torniamo && t < A.torre2) return { testo: "1944", colore: C.qd };
    if (t >= A.torre2 && t < A.anno2020 - 0.3) return { testo: "1944–2000", colore: C.qd };
    if (t >= A.anno2020 - 0.3 && t < A.risp) return { testo: "2020", colore: C.qd };
    return { testo: "OGGI", colore: C.tree2 };
  };

  // colori della puntata, smorzati
  var ROSSO = "#A9553F", ROSSO2 = "#8C4433", ROSSO3 = "#C77A62", BIANCO = "#ECE6D8", BIANCO2 = "#D3CBB8";
  var CIELO = "#E4E2DC", SERA = "#3B3546", SERA2 = "#544B60", PIAZZA = "#D9D1C1";
  var SEPPIA = "#8C7356", SEPPIA2 = "#6E5940", SEPPIA3 = "#B8A27F";
  var LUCE = "#F6D98B";

  function h(i) { var x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); }

  // quadrante dell'orologio: centro (cx, cy), raggio r, ore e minuti
  function orologio(cx, cy, r, hh, mm, o) {
    o = o || {};
    var s = '<g transform="translate(' + cx + ',' + cy + ')">';
    if (o.luce) s += '<circle r="' + r * 1.55 + '" fill="' + LUCE + '" opacity="' + 0.35 * o.luce + '"/><circle r="' + r * 1.25 + '" fill="' + LUCE + '" opacity="' + 0.4 * o.luce + '"/>';
    s += '<circle r="' + r * 1.1 + '" fill="' + (o.bordo || C.ink) + '"/>';
    s += '<circle r="' + r + '" fill="' + (o.luce ? lerpCol(o.faccia || "#F3EEDF", "#FFF6D6", o.luce) : (o.faccia || "#F3EEDF")) + '"/>';
    for (var i = 0; i < 12; i++) {
      var a = i * Math.PI / 6, l = i % 3 ? 0.1 : 0.18;
      s += '<line x1="' + Math.sin(a) * r * (1 - l) + '" y1="' + -Math.cos(a) * r * (1 - l) + '" x2="' + Math.sin(a) * r * 0.94 + '" y2="' + -Math.cos(a) * r * 0.94 + '" stroke="' + C.ink + '" stroke-width="' + Math.max(2, r * (i % 3 ? 0.03 : 0.05)) + '" stroke-linecap="round"/>';
    }
    var ah = ((hh % 12) + mm / 60) * 30, am = mm * 6;
    s += '<line x1="0" y1="0" x2="' + Math.sin(ah * Math.PI / 180) * r * 0.52 + '" y2="' + -Math.cos(ah * Math.PI / 180) * r * 0.52 + '" stroke="' + C.ink + '" stroke-width="' + r * 0.08 + '" stroke-linecap="round"/>';
    s += '<line x1="0" y1="0" x2="' + Math.sin(am * Math.PI / 180) * r * 0.8 + '" y2="' + -Math.cos(am * Math.PI / 180) * r * 0.8 + '" stroke="' + C.ink + '" stroke-width="' + r * 0.05 + '" stroke-linecap="round"/>';
    s += '<circle r="' + r * 0.07 + '" fill="' + C.ink + '"/>';
    return s + '</g>';
  }
  function lerpCol(a, b, p) {
    var pa = [1, 3, 5].map(function (i) { return parseInt(a.substr(i, 2), 16); }), pb = [1, 3, 5].map(function (i) { return parseInt(b.substr(i, 2), 16); });
    return "rgb(" + pa.map(function (v, i) { return Math.round(lerp(v, pb[i], p)); }).join(",") + ")";
  }

  // la torre dell'Albergo Rosso: base al centro in (x, base), larga w, alta hh
  function torre(x, base, w, hh, col, clock) {
    var s = '<g>';
    s += '<rect x="' + (x - w / 2) + '" y="' + (base - hh) + '" width="' + w + '" height="' + hh + '" fill="' + col + '" stroke="' + C.ink + '" stroke-width="4"/>';
    s += '<rect x="' + (x - w / 2 - 12) + '" y="' + (base - hh - 18) + '" width="' + (w + 24) + '" height="22" fill="' + ROSSO2 + '" stroke="' + C.ink + '" stroke-width="4"/>';
    s += '<rect x="' + (x - w * 0.3) + '" y="' + (base - hh - 60) + '" width="' + w * 0.6 + '" height="44" fill="' + col + '" stroke="' + C.ink + '" stroke-width="4"/>';
    s += '<path d="M ' + (x - w * 0.36) + ' ' + (base - hh - 60) + ' L ' + x + ' ' + (base - hh - 96) + ' L ' + (x + w * 0.36) + ' ' + (base - hh - 60) + ' Z" fill="' + ROSSO2 + '" stroke="' + C.ink + '" stroke-width="4" stroke-linejoin="round"/>';
    for (var i = 0; i < 4; i++) s += '<rect x="' + (x - w * 0.18) + '" y="' + (base - hh * 0.55 + i * 56) + '" width="' + w * 0.36 + '" height="34" rx="4" fill="' + C.ink + '" opacity=".55"/>';
    if (clock) s += clock(x, base - hh + w * 0.42, w * 0.32);
    return s + '</g>';
  }

  // un palazzo (facciata) con finestre
  function palazzo(x0, base, w, hh, col, op) {
    var s = '<g opacity="' + (op === undefined ? 1 : op) + '"><rect x="' + x0 + '" y="' + (base - hh) + '" width="' + w + '" height="' + hh + '" fill="' + col + '" stroke="' + C.ink + '" stroke-width="4"/>';
    var nc = Math.floor((w - 30) / 56), nr = Math.floor((hh - 40) / 70);
    for (var r = 0; r < nr; r++) for (var c = 0; c < nc; c++)
      s += '<rect x="' + (x0 + 24 + c * 56) + '" y="' + (base - hh + 28 + r * 70) + '" width="28" height="40" rx="3" fill="' + C.ink + '" opacity=".45"/>';
    return s + '</g>';
  }

  function cartellino(testo, size, col, w) {
    w = w || testo.length * size * 0.46 + 70;
    return '<rect x="' + -w / 2 + '" y="' + -size * 1.05 + '" width="' + w + '" height="' + size * 1.5 + '" rx="22" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="4"/>' +
      T(0, size * 0.12, testo, { f: "Ser", size: size, fill: col || C.qd, anchor: "middle" });
  }

  // ---------- 1 · GANCIO: la torre con le lancette sulle 11:25 ----------
  QN.scene.gancio = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + CIELO + '"/>';
    o += palazzo(20, 900, 300, 330, ROSSO3, 0.9) + palazzo(660, 900, 300, 300, ROSSO3, 0.9);
    o += torre(490, 900, 240, 520, ROSSO, function (x, y, r) { return orologio(x, y, r, 11, 25); });
    var l1 = popT(t, -1, 0.35), l2 = popT(t, A.albergo - 0.12, 0.35), l3 = popT(t, A.fermo - 0.1, 0.4);
    var th = lerp(lerp(128, 214, eo(P(t, A.albergo - 0.16, 0.3))), 318, eo(P(t, A.fermo - 0.12, 0.3)));
    o += '<g transform="translate(40,40) rotate(-2)">' +
      '<rect width="900" height="' + th + '" rx="26" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5" opacity="' + l1.o + '"/>' +
      G(T(36, 92, "PERCHÉ L'OROLOGIO", { size: 74 }), "", l1.o) +
      G(T(36, 180, "DELL'ALBERGO ROSSO", { size: 74 }), "", l2.o) +
      G(T(36, 280, 'segnava le 11:25<tspan fill="' + C.acc + '">?</tspan>', { f: "Ser", size: 90, fill: C.q }), "", l3.o) + "</g>";
    return o;
  };

  // ---------- 2 · LUOGO: piazza Biffi, gli alberghi suburbani ----------
  QN.scene.luogo = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + CIELO + '"/>';
    // l'Albergo Bianco, accanto
    o += palazzo(560, 700, 400, 330, BIANCO, 1);
    // l'Albergo Rosso con la torre
    o += palazzo(30, 700, 470, 360, ROSSO3, 1);
    o += torre(330, 700, 170, 470, ROSSO, function (x, y, r) { return orologio(x, y, r, 11, 25); });
    o += '<rect y="700" width="' + CW + '" height="200" fill="' + PIAZZA + '"/>';
    [140, 470, 820].forEach(function (x, i) { o += '<rect x="' + (x - 6) + '" y="740" width="12" height="70" fill="' + SEPPIA2 + '"/>' + QN.albero(x, 730, 54, 1); });
    // testi
    var a1 = 1 - P(t, A.torre - 0.2, 0.25);
    if (a1 > 0) o += '<g opacity="' + a1 + '">' + popG(t, A.biffi - 0.3, 490, 820, tag("PIAZZA EUGENIO BIFFI", C.card, C.q, 46, 22, -2), 0.35) + '</g>';
    o += popG(t, A.rosso2 - 0.15, 330, 110, tag("ALBERGO ROSSO", C.card, ROSSO2, 48, 22, -3), 0.35);
    o += popG(t, A.costruito - 0.05, 760, 120, tag("1927–1929", C.ink, C.card, 42, 18, 3), 0.35);
    o += popG(t, A.famiglie - 0.15, 490, 830, cartellino("per le famiglie sfrattate dal centro", 44, C.qd, 760), 0.4);
    return o;
  };

  // ---------- 3 · GUERRA: 7 marzo 1944, lo scalo dell'Ostiense (sobria) ----------
  QN.scene.guerra = function (t) {
    var o = QN.sfondoEpoca(t);
    // la città, sagome in seppia (sempre visibili)
    var sk = "M 0 600 L 0 470 L 60 470 L 60 430 L 120 430 L 120 480 L 180 480 L 180 440 L 230 440 L 230 400 L 300 400 L 300 460 L 360 460 L 360 420 L 440 420 L 440 470 L 520 470 L 520 430 L 600 430 L 600 480 L 680 480 L 680 410 L 760 410 L 760 460 L 840 460 L 840 430 L 900 430 L 900 470 L 980 470 L 980 600 Z";
    o += '<path d="' + sk + '" fill="' + SEPPIA3 + '" opacity=".55"/>';
    o += '<path d="M 300 400 A 40 40 0 0 1 380 400 Z" fill="' + SEPPIA3 + '" opacity=".55"/>';
    // binari dello scalo, in basso
    var sc = eo(P(t, A.scalo - 0.4, 0.8));
    if (sc > 0) {
      for (var i = 0; i < 5; i++) {
        var y = 640 + i * 34;
        o += '<line x1="40" y1="' + y + '" x2="' + lerp(40, 940, sc) + '" y2="' + y + '" stroke="' + SEPPIA2 + '" stroke-width="5"/>';
        for (var k = 0; k < 24; k++) if (40 + k * 38 < lerp(40, 940, sc)) o += '<line x1="' + (52 + k * 38) + '" y1="' + (y - 9) + '" x2="' + (52 + k * 38) + '" y2="' + (y + 9) + '" stroke="' + SEPPIA2 + '" stroke-width="3" opacity=".6"/>';
      }
      o += popG(t, A.scalo + 0.1, 330, 600, tag("LO SCALO DELL'OSTIENSE", C.card, SEPPIA2, 40, 18, -2), 0.35);
    }
    // le case, accanto ai binari
    var cs = P(t, A.case - 0.6, 0.6);
    if (cs > 0) {
      [[620, 560, 120, 110], [760, 540, 150, 130], [520, 575, 80, 90]].forEach(function (c, j) {
        o += '<g opacity="' + clamp(cs * 2) + '">' + palazzo(c[0], c[1], c[2], c[3], SEPPIA3, 1) + '</g>';
      });
      // un velo grigio sulle case, senza fiamme
      o += '<rect x="500" y="380" width="460" height="200" fill="' + SEPPIA2 + '" opacity="' + 0.25 * eo(P(t, A.case, 0.8)) + '"/>';
    }
    // aerei in formazione, piccoli e lontani
    var ap = P(t, A.aerei - 0.3, 4.5);
    if (ap > 0 && ap < 1) {
      for (var a = 0; a < 6; a++) {
        var ax = lerp(-120, 1080, ap) - (a % 3) * 70, ay = 330 + Math.floor(a / 3) * 50 + (a % 3) * 18;
        o += '<g transform="translate(' + ax + ',' + ay + ')" opacity=".75"><path d="M -34 0 Q -12 -7 26 -4 Q 34 -2 34 0 Q 34 2 26 4 Q -12 7 -34 0 Z" fill="' + SEPPIA2 + '"/><path d="M -30 -1 L -38 -14 L -26 -3 Z" fill="' + SEPPIA2 + '"/><ellipse cx="2" cy="1" rx="12" ry="3" fill="' + SEPPIA + '"/></g>';
      }
    }
    o += QN.timbroSbatte(t, A.marzo + 0.05, "7", "MAR", "1944", SEPPIA2, 820, 150);
    o += popG(t, A.occupata - 0.2, 330, 140, tag("ROMA OCCUPATA", C.card, C.ink, 48, 22, -2), 0.35);
    o += popG(t, A.case - 0.3, 470, 315, cartellino("molte bombe cadono sulle case", 50, SEPPIA2, 760), 0.4);
    return o;
  };

  // ---------- 4 · IL DETTAGLIO: la seconda ondata, l'Albergo Bianco e la maternità ----------
  QN.scene.dettaglio = function (t) {
    var o = QN.sfondoEpoca(t, false);
    // l'orologio che va verso le undici
    var cf = 1 - P(t, A.bianco - 0.4, 0.4);
    if (cf > 0) {
      var mm = lerp(0, 5, clamp(P(t, A.ondata, 2.0)));
      o += '<g opacity="' + cf + '">' + orologio(490, 470, 210, 11, mm, { faccia: "#EFE5CF", bordo: SEPPIA2 }) + '</g>';
      o += '<g opacity="' + cf + '">' + popG(t, A.undici2 - 0.2, 490, 790, cartellino("la seconda ondata, poco dopo le undici", 44, SEPPIA2, 820), 0.4) + '</g>';
    }
    // l'Albergo Bianco, con una piccola culla (la maternità)
    var bb = P(t, A.bianco - 0.4, 0.5);
    if (bb > 0) {
      o += '<g opacity="' + clamp(bb * 2) + '">' + palazzo(250, 700, 480, 400, BIANCO2, 1) + '</g>';
      o += popG(t, A.bianco + 0.05, 490, 230, tag("ALBERGO BIANCO", C.card, SEPPIA2, 48, 22, -2), 0.35);
      var cu = popT(t, A.maternita - 0.2, 0.45);
      if (cu.o > 0) o += '<g opacity="' + cu.o + '" transform="translate(490,600) scale(' + cu.s + ')"><circle r="62" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="4"/><path d="M -34 -4 Q 0 34 34 -4" fill="none" stroke="' + SEPPIA2 + '" stroke-width="7" stroke-linecap="round"/><path d="M -26 14 L -32 30 M 26 14 L 32 30" stroke="' + SEPPIA2 + '" stroke-width="6" stroke-linecap="round"/></g>';
      o += popG(t, A.maternita + 0.05, 490, 740, T(0, 0, "la maternità", { f: "Ser", size: 56, fill: SEPPIA2, anchor: "middle" }), 0.35);
    }
    var a1 = 1 - P(t, A.ondata - 0.3, 0.25);
    if (a1 > 0) o += '<g opacity="' + a1 + '">' + popG(t, A.dett + 0.05, 250, 110, tag("IL DETTAGLIO", C.card, C.acc, 50, 24, -4), 0.35) + '</g>';
    o += popG(t, A.cinquantina - 0.2, 490, 840, cartellino("circa cinquanta vittime", 48, C.ink, 560), 0.45);
    return o;
  };

  // ---------- 5 · LE LANCETTE: ferme sulle 11:25 per 56 anni ----------
  QN.scene.lancette = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + CIELO + '"/>' + QN.retino(CW, CH, 0.05);
    o += torre(300, 980, 300, 700, ROSSO, function (x, y, r) { return orologio(x, y, r * 1.0, 11, 25); });
    // il contatore degli anni
    var yp = eio(P(t, A.cinquantasei - 0.8, 1.6));
    var k = popT(t, A.venticinque2 - 0.2, 0.4);
    if (k.o > 0) o += '<g opacity="' + k.o + '" transform="translate(730,330) rotate(-3) scale(' + k.s + ')"><rect x="-210" y="-110" width="420" height="190" rx="24" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5"/>' + T(0, 40, "11:25", { size: 150, anchor: "middle", fill: ROSSO2, ls: 4 }) + '</g>';
    var k2 = popT(t, A.cinquantasei - 0.9, 0.4);
    if (k2.o > 0) o += '<g opacity="' + k2.o + '" transform="translate(730,600) scale(' + k2.s + ')">' + T(0, 0, String(Math.round(lerp(1944, 2000, yp))), { size: 110, anchor: "middle", fill: C.ink, ls: 3 }) + T(0, 70, "per 56 anni", { f: "Ser", size: 54, anchor: "middle", fill: C.qd }) + '</g>';
    o += popG(t, A.racconta - 0.1, 730, 790, cartellino("racconta il quartiere", 44, C.qd, 470), 0.4);
    return o;
  };

  // ---------- 6 · OGGI: il restauro, i cento anni, la targa ----------
  QN.scene.oggi = function (t) {
    var notte = eo(P(t, A.anno2020 - 0.4, 1.2));
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + lerpCol(CIELO, SERA, notte) + '"/>';
    for (var s = 0; s < 14; s++) if (notte > 0.5) o += '<circle cx="' + h(s) * CW + '" cy="' + h(s + 40) * 320 + '" r="' + (2 + h(s + 80) * 2) + '" fill="#FFF6D6" opacity="' + (notte - 0.5) * (0.6 + 0.4 * Math.sin(t * 2 + s)) + '"/>';
    // le lancette ripartono col restauro
    var run = P(t, A.restaurato - 0.2, 0.01) > 0 ? (t - (A.restaurato - 0.2)) : 0;
    var mm = 25 + run * 40, hh = 11 + Math.floor(mm / 60);
    var luce = eo(P(t, A.riaccende - 0.3, 0.8));
    o += torre(300, 980, 300, 700, lerpCol(ROSSO, ROSSO2, notte * 0.6), function (x, y, r) { return orologio(x, y, r, hh, mm % 60, { luce: luce }); });
    o += popG(t, A.restaurato - 0.1, 730, 200, tag("RESTAURATO", C.card, C.ink, 50, 24, -3), 0.35);
    var a1 = 1 - P(t, A.targa - 0.4, 0.25);
    if (a1 > 0) o += '<g opacity="' + a1 + '">' + popG(t, A.cento - 0.2, 730, 360, '<rect x="-190" y="-90" width="380" height="170" rx="22" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5"/>' + T(0, 10, "100 ANNI", { size: 76, anchor: "middle", fill: C.q, ls: 3 }) + T(0, 60, "della Garbatella", { f: "Ser", size: 40, anchor: "middle", fill: C.qd }), 0.4) + '</g>';
    // la targa: solo la forma, senza inventare il testo
    var tg = popT(t, A.targa - 0.2, 0.45);
    if (tg.o > 0) {
      var L = '<rect x="-180" y="-110" width="360" height="220" rx="10" fill="#EFEDE6" stroke="' + C.ink + '" stroke-width="5"/>';
      for (var i = 0; i < 5; i++) L += '<rect x="' + (-130 + (i === 0 ? 40 : 0)) + '" y="' + (-70 + i * 32) + '" width="' + (i === 0 ? 180 : 260) + '" height="12" rx="6" fill="' + C.ink + '" opacity=".25"/>';
      o += '<g opacity="' + tg.o + '" transform="translate(730,420) scale(' + tg.s + ')">' + L + '</g>';
    }
    o += popG(t, A.targa + 0.1, 730, 640, cartellino("la targa in piazza Biffi", 44, C.qd, 470), 0.4);
    o += popG(t, A.vittime - 0.2, 730, 760, T(0, 0, "7 MARZO 2020", { size: 46, anchor: "middle", fill: notte > 0.5 ? C.card : C.ink, ls: 4 }), 0.35);
    return o;
  };

  // ---------- 7 · RISPOSTA: perché alle 11:25? ----------
  QN.scene.risposta = function (t) {
    var o = '<rect width="' + CW + '" height="440" fill="' + SERA2 + '"/>';
    o += palazzo(20, 470, 260, 260, ROSSO3, 0.7) + palazzo(700, 470, 260, 240, BIANCO2, 0.7);
    o += torre(490, 470, 170, 300, ROSSO, function (x, y, r) { return orologio(x, y, r, 11, 25, { luce: 0.8 }); });
    o += '<rect y="430" width="' + CW + '" height="470" fill="' + C.card + '" opacity=".97"/><line x1="0" y1="430" x2="' + CW + '" y2="430" stroke="' + C.ink + '" stroke-width="5"/>';
    o += popG(t, A.risp - 0.05, 490, 545, QN.marchio(0, 0, 96, { anchor: "middle", maxW: 900 }), 0.35);
    o += popG(t, A.guerra2 - 0.4, 490, 650, T(0, 0, "l'ora in cui la guerra", { f: "Ser", size: 62, fill: C.qd, anchor: "middle" }), 0.35);
    o += popG(t, A.guerra2 + 0.3, 490, 750, T(0, 0, "È ENTRATA NELLA GARBATELLA", { size: 60, anchor: "middle", ls: 2 }), 0.35);
    o += popG(t, A.secolo - 0.2, 490, 850, T(0, 0, "e l'orologio l'ha ricordata", { f: "Ser", size: 60, fill: C.q, anchor: "middle" }), 0.35);
    return o;
  };
})();
