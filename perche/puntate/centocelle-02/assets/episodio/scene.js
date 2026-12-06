/* ==========================================================================
   "Perché sottoterra?" n.2 · CENTOCELLE — le ville romane sotto il parco
   Cartolina 980 × 900 px, t = secondi del video, A.<ancora> = tempi delle parole.
   ========================================================================== */
(function () {
  "use strict";
  var C = QN.C, A = QN.A, CW = QN.CW, CH = QN.CH;
  var clamp = QN.clamp, lerp = QN.lerp, P = QN.P, eo = QN.eo, eio = QN.eio, bk = QN.bk;
  var T = QN.T, G = QN.G, popT = QN.popT, popG = QN.popG, tag = QN.tag;

  QN.periodo = function (t) {
    if (t >= A.torniamo && t < A.anno92) return { testo: "1923", colore: C.qd };
    if (t >= A.anno92 && t < A.per2) return { testo: "1992–2000", colore: C.qd };
    return { testo: "OGGI", colore: C.tree2 };
  };

  var SKY = "#E6EEE8", TERRA = "#B59B74", TERRA2 = "#9E845F", TERRA3 = "#C8B08A", PIETRA = "#E9DFC6", MURO = "#D7C29A";
  var ACQUA = "#8FB0C2", SEPPIA = "#8C7356", SEPPIA2 = "#6E5940";

  function h(i) { var x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); }

  // pianta di una villa (stilizzata), centrata in (x, y), scala s. o.vasca disegna la piscina, o.tratto = tratteggiata
  function pianta(x, y, s, o) {
    o = o || {};
    var col = o.col || MURO, sw = o.sw || 6, dash = o.tratto ? ' stroke-dasharray="14 10"' : '';
    var g = '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')" opacity="' + (o.op === undefined ? 1 : o.op) + '">';
    g += '<rect x="-120" y="-80" width="240" height="160" fill="none" stroke="' + col + '" stroke-width="' + sw + '"' + dash + '/>';
    g += '<path d="M -120 -20 L -40 -20 L -40 80 M 40 -80 L 40 30 L 120 30 M -40 30 L 40 30" fill="none" stroke="' + col + '" stroke-width="' + sw + '"' + dash + '/>';
    g += '<rect x="-100" y="-62" width="44" height="30" fill="none" stroke="' + col + '" stroke-width="' + (sw * 0.7) + '"' + dash + '/>';
    if (o.vasca) g += '<rect x="-150" y="100" width="300" height="46" rx="6" fill="' + (o.acqua ? ACQUA : "none") + '" stroke="' + col + '" stroke-width="' + sw + '"' + dash + '/>';
    return g + '</g>';
  }

  // il terreno in sezione: prato in alto a y0, poi strati di terra
  function sezione(t, y0, alberi) {
    var o = '<rect y="' + y0 + '" width="' + CW + '" height="' + (CH - y0) + '" fill="' + TERRA + '"/>';
    for (var i = 0; i < 5; i++) o += '<rect y="' + (y0 + 60 + i * 80) + '" width="' + CW + '" height="3" fill="' + TERRA2 + '" opacity=".5"/>';
    for (i = 0; i < 40; i++) o += '<circle cx="' + h(i) * CW + '" cy="' + (y0 + 30 + h(i + 50) * (CH - y0 - 30)) + '" r="' + (3 + h(i + 90) * 5) + '" fill="' + TERRA2 + '" opacity=".5"/>';
    o += '<rect y="' + (y0 - 14) + '" width="' + CW + '" height="18" fill="' + C.lawn + '"/>';
    if (alberi) alberi.forEach(function (x, k) { o += '<rect x="' + (x - 6) + '" y="' + (y0 - 70) + '" width="12" height="60" fill="' + SEPPIA2 + '"/>' + QN.albero(x, y0 - 86, 44, 1); });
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

  // biplano stilizzato, di lato
  function biplano(x, y, s, col) {
    return '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')"><rect x="-50" y="-26" width="100" height="6" rx="3" fill="' + col + '"/><rect x="-46" y="6" width="92" height="6" rx="3" fill="' + col + '"/>' +
      '<path d="M -60 0 Q -20 -12 40 -6 L 56 0 L 40 6 Q -20 12 -60 0 Z" fill="' + col + '"/><path d="M -56 -2 L -70 -20 L -50 -4 Z" fill="' + col + '"/>' +
      '<line x1="-30" y1="-22" x2="-30" y2="8" stroke="' + col + '" stroke-width="3"/><line x1="30" y1="-22" x2="30" y2="8" stroke="' + col + '" stroke-width="3"/><circle cx="58" cy="0" r="10" fill="none" stroke="' + col + '" stroke-width="3"/></g>';
  }

  // ---------- 1 · GANCIO: il prato e le ville sotto ----------
  QN.scene.gancio = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + SKY + '"/>';
    o += sezione(t, 520, [120, 330, 640, 860]);
    var rv = eo(P(t, A.restano - 0.4, 0.8));
    o += pianta(300, 700, 0.9, { vasca: true, tratto: true, op: 0.35 + 0.65 * rv, col: PIETRA });
    o += pianta(720, 690, 0.7, { tratto: true, op: 0.35 + 0.65 * rv, col: PIETRA });
    var l1 = popT(t, -1, 0.35), l2 = popT(t, A.parco - 0.1, 0.35), l3 = popT(t, A.restano - 0.1, 0.4);
    var th = lerp(lerp(128, 214, eo(P(t, A.parco - 0.14, 0.3))), 318, eo(P(t, A.restano - 0.12, 0.3)));
    o += '<g transform="translate(40,40) rotate(-2)">' +
      '<rect width="900" height="' + th + '" rx="26" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5" opacity="' + l1.o + '"/>' +
      G(T(36, 92, "PERCHÉ LE VILLE ROMANE", { size: 74 }), "", l1.o) +
      G(T(36, 180, "DI CENTOCELLE", { size: 74 }), "", l2.o) +
      G(T(36, 282, 'restano sottoterra<tspan fill="' + C.acc + '">?</tspan>', { f: "Ser", size: 96, fill: C.q }), "", l3.o) + "</g>";
    return o;
  };

  // ---------- 2 · LUOGO: il parco dall'alto, tre ville ----------
  var VILLE = [[260, 560, "piscina", "VILLA DELLA PISCINA"], [690, 470, "terme", "VILLA DELLE TERME"], [480, 300, "duas", "AD DUAS LAUROS"]];
  QN.scene.luogo = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.lawn + '"/>';
    for (var i = 0; i < 30; i++) o += QN.albero(30 + h(i) * 920, 160 + h(i + 30) * 720, 16 + h(i + 60) * 14, 1);
    // la Casilina in alto
    o += '<rect y="0" width="' + CW + '" height="90" fill="' + C.asph + '"/>';
    for (i = 0; i < 9; i++) o += '<rect x="' + (i * 120 - ((t * 30) % 120)) + '" y="42" width="60" height="6" fill="' + C.line + '" opacity=".75"/>';
    o += popG(t, A.casilina - 0.1, 800, 46, tag("VIA CASILINA", C.card, C.ink, 34, 16, 0), 0.35);
    // le tre ville (tratteggiate: sono sotto il prato)
    VILLE.forEach(function (v, k) {
      var q = popT(t, A[v[2]] - 0.25, 0.45);
      if (q.o <= 0) return;
      o += '<g opacity="' + q.o + '"><circle cx="' + v[0] + '" cy="' + v[1] + '" r="' + 130 * q.s + '" fill="' + TERRA3 + '" opacity=".55"/></g>';
      o += '<g opacity="' + q.o + '">' + pianta(v[0], v[1] - 10, 0.55 * q.s, { vasca: k === 0, tratto: true, col: SEPPIA2, sw: 7 }) + '</g>';
      o += popG(t, A[v[2]] - 0.05, v[0], v[1] + 120, tag(v[3], C.card, C.q, 36, 16, k === 1 ? 3 : -3), 0.35);
    });
    // i due allori
    var al = popT(t, A.allori - 0.2, 0.45);
    if (al.o > 0) o += '<g opacity="' + al.o + '" transform="translate(480,190) scale(' + al.s + ')">' + cartellino("ai due allori", 44, C.tree2, 320) +
      '<path d="M -190 -10 q 20 -40 40 0 q -20 40 -40 0 Z M 150 -10 q 20 -40 40 0 q -20 40 -40 0 Z" fill="' + C.tree2 + '"/></g>';
    var a1 = 1 - P(t, A.tre - 0.3, 0.3);
    if (a1 > 0) o += '<g opacity="' + a1 + '">' + popG(t, A.siamo + 0.05, 490, 450, tag("PARCO DI CENTOCELLE", C.card, C.q, 56, 26, -2), 0.35) + '</g>';
    o += popG(t, A.prato - 0.1, 490, 820, cartellino("tre ville, sotto il prato", 46, C.qd, 560), 0.4);
    return o;
  };

  // ---------- 3 · 1923: l'aeroporto e la pista ----------
  QN.scene.aeroporto = function (t) {
    var o = QN.sfondoEpoca(t);
    var k = popT(t, A.anno - 0.25, 0.4), kOff = 1 - P(t, A.affiora - 0.3, 0.3);
    if (k.o > 0 && kOff > 0) o += '<g opacity="' + k.o * kOff + '" transform="translate(490,330) rotate(-4) scale(' + k.s + ')"><rect x="-300" y="-170" width="600" height="300" rx="26" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="6"/>' + T(0, 70, "1923", { size: 230, anchor: "middle", fill: C.qd, ls: 8 }) + '</g>';
    // il biplano che passa
    var bp = P(t, A.aeroporto - 0.4, 3.0);
    if (bp > 0 && bp < 1) o += biplano(lerp(-120, 1100, bp), 200 + Math.sin(bp * 6) * 14, 1.3, SEPPIA2);
    // i resti che affiorano e vengono abbattuti
    var ab = eio(P(t, A.abbattuto - 0.1, 0.9));
    var vis = P(t, A.affiora - 0.4, 0.4);
    if (vis > 0) {
      for (var i = 0; i < 7; i++) {
        var x = 130 + i * 120, hh = (40 + h(i) * 60) * (1 - ab);
        o += '<rect x="' + (x - 28) + '" y="' + (620 - hh) + '" width="56" height="' + hh + '" fill="' + PIETRA + '" stroke="' + SEPPIA2 + '" stroke-width="4" opacity="' + clamp(vis * 2) + '"/>';
        if (ab > 0.2) for (var r = 0; r < 3; r++) o += '<rect x="' + (x - 30 + h(i * 3 + r) * 50) + '" y="' + (612 - h(i + r) * 8) + '" width="12" height="9" fill="' + PIETRA + '" stroke="' + SEPPIA2 + '" stroke-width="2" opacity="' + clamp(vis * 2) + '"/>';
      }
      o += '<rect y="620" width="' + CW + '" height="280" fill="' + C.past2 + '"/>';
    }
    // la pista
    var ps = eo(P(t, A.pista - 0.3, 0.8));
    if (ps > 0) {
      o += '<path d="M ' + lerp(490, 0, ps) + ' 640 L ' + lerp(490, 980, ps) + ' 640 L ' + lerp(490, 980, ps) + ' 760 L ' + lerp(490, 0, ps) + ' 760 Z" fill="' + SEPPIA + '" opacity=".75"/>';
      for (var d = 0; d < 9; d++) { var dx = 30 + d * 110; if (Math.abs(dx - 490) < 490 * ps) o += '<rect x="' + dx + '" y="696" width="60" height="8" fill="' + C.past + '"/>'; }
    }
    o += popG(t, A.affiora - 0.1, 490, 330, cartellino("quello che affiora delle ville…", 50, SEPPIA2, 760), 0.4);
    o += popG(t, A.abbattuto - 0.05, 490, 440, tag("ABBATTUTO", C.card, C.acc, 52, 24, -3), 0.35);
    o += popG(t, A.pista - 0.05, 490, 840, tag("LA PISTA DELL'AEROPORTO", C.card, SEPPIA2, 44, 20, 2), 0.35);
    return o;
  };

  // ---------- 4 · IL DETTAGLIO: la vasca riempita di macerie ----------
  QN.scene.dettaglio = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.ql + '"/>' + QN.retino(CW, CH, 0.06);
    // la foto d'epoca
    var k = popT(t, A.foto - 0.25, 0.5);
    if (k.o > 0) {
      var F = '<rect x="-400" y="-280" width="800" height="560" fill="#F7F1E2" stroke="' + C.ink + '" stroke-width="5"/>';
      F += '<rect x="-370" y="-250" width="740" height="440" fill="' + C.past + '"/>';
      F += '<g transform="translate(0,0)">' + QN.retino(0, 0, 0) + '</g>';
      // la vasca in prospettiva
      F += '<path d="M -300 20 L 300 20 L 340 140 L -340 140 Z" fill="' + C.past2 + '" stroke="' + SEPPIA2 + '" stroke-width="5"/>';
      var fill = eo(P(t, A.macerie - 0.3, 2.2));
      F += '<path d="M -340 140 L 340 140 L ' + lerp(340, 300, fill) + ' ' + lerp(140, 30, fill) + ' L ' + lerp(-340, -300, fill) + ' ' + lerp(140, 30, fill) + ' Z" fill="' + SEPPIA + '" opacity=".85"/>';
      for (var i = 0; i < 18; i++) { var bx = -300 + h(i) * 600, by = lerp(130, 40, fill) + h(i + 9) * 30; if (fill > 0.05) F += '<rect x="' + bx + '" y="' + by + '" width="' + (10 + h(i + 3) * 16) + '" height="' + (8 + h(i + 5) * 10) + '" fill="' + PIETRA + '" stroke="' + SEPPIA2 + '" stroke-width="2"/>'; }
      // operai con le carriole
      var op = P(t, A.operai - 0.3, 0.4);
      if (op > 0) for (var w = 0; w < 3; w++) {
        var wx = -250 + w * 220 + Math.sin(t * 2 + w) * 14;
        F += '<g opacity="' + clamp(op * 2) + '" transform="translate(' + wx + ',-20)"><circle cx="0" cy="-70" r="14" fill="' + SEPPIA2 + '"/><rect x="-12" y="-56" width="24" height="44" rx="8" fill="' + SEPPIA2 + '"/><rect x="-12" y="-14" width="8" height="30" fill="' + SEPPIA2 + '"/><rect x="4" y="-14" width="8" height="30" fill="' + SEPPIA2 + '"/>' +
          '<path d="M 18 -20 L 70 -20 L 62 0 L 26 0 Z" fill="' + SEPPIA + '" stroke="' + SEPPIA2 + '" stroke-width="3"/><circle cx="66" cy="8" r="9" fill="none" stroke="' + SEPPIA2 + '" stroke-width="4"/><line x1="12" y1="-30" x2="22" y2="-20" stroke="' + SEPPIA2 + '" stroke-width="4"/></g>';
      }
      F += T(0, 240, "1923 · la vasca della Villa della Piscina", { f: "Ser", size: 34, anchor: "middle", fill: SEPPIA2 });
      o += '<g opacity="' + k.o + '" transform="translate(490,500) rotate(-2) scale(' + k.s + ')">' + F + '</g>';
    }
    var a1 = 1 - P(t, A.foto - 0.3, 0.25);
    if (a1 > 0) o += '<g opacity="' + a1 + '">' + popG(t, A.dett + 0.05, 490, 450, tag("IL DETTAGLIO", C.card, C.acc, 64, 28, -4), 0.35) + '</g>';
    o += popG(t, A.macerie - 0.15, 490, 110, tag("RIEMPITA DI MACERIE", C.card, C.ink, 54, 26, -2), 0.35);
    return o;
  };

  // ---------- 5 · 1992 IL VINCOLO, POI GLI SCAVI: ma non si visitano ----------
  QN.scene.scavi = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + SKY + '"/>';
    o += sezione(t, 420, [90, 900]);
    // lo scavo che si apre e poi si richiude
    var ap = eo(P(t, A.scavi - 0.3, 1.0)), ch = eo(P(t, A.puo - 0.6, 0.8));
    var open = ap * (1 - ch * 0.85);
    o += pianta(490, 640, 1.1, { vasca: true, tratto: open < 0.5, col: open > 0.5 ? MURO : PIETRA, op: 0.3 + 0.7 * open, acqua: false });
    if (ap > 0 && ch < 1) o += '<path d="M ' + (490 - 340 * ap) + ' 406 L ' + (490 + 340 * ap) + ' 406 L ' + (490 + 300 * ap) + ' 840 L ' + (490 - 300 * ap) + ' 840 Z" fill="none" stroke="' + C.ink + '" stroke-width="4" stroke-dasharray="10 8" opacity="' + 0.7 * (1 - ch) + '"/>';
    // il telo che copre di nuovo
    if (ch > 0) o += '<rect x="130" y="' + (404) + '" width="' + 720 * ch + '" height="28" fill="#7E8E5E" opacity=".9"/>';
    o += timbroRosso(t, A.vincolo - 0.05, "VINCOLO ARCHEOLOGICO", 490, 200, 50, -6);
    var sx = popT(t, A.novanta - 0.2, 0.4), sOff = 1 - P(t, A.visitarle - 0.3, 0.25);
    if (sx.o > 0 && sOff > 0) o += '<g opacity="' + sx.o * sOff + '" transform="translate(490,330) scale(' + sx.s + ')">' + cartellino("fine anni Novanta: gli scavi", 48, C.qd, 640) + '</g>';
    o += popG(t, A.visitarle - 0.1, 490, 330, tag("OGGI NON SI VISITANO", C.card, C.ink, 54, 26, -2), 0.35);
    return o;
  };

  // ---------- 6 · I SOLDI: due milioni, finiti altrove; la lettera al sindaco ----------
  QN.scene.soldi = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.card + '"/>' + QN.retino(CW, CH, 0.05);
    var via = eio(P(t, A.altrove - 0.3, 1.0));
    var lett = P(t, A.novembre - 0.4, 0.4);
    // banconote
    var k = popT(t, A.milioni - 0.3, 0.45);
    if (k.o > 0 && lett < 1) {
      for (var i = 0; i < 8; i++) {
        var bx = 300 + (i % 4) * 26 + via * (500 + i * 40), by = 420 - i * 14 - via * (300 + h(i) * 200), rot = -8 + i * 2 + via * (40 + i * 10);
        o += '<g opacity="' + k.o * (1 - via) * (1 - lett) + '" transform="translate(' + bx + ',' + by + ') rotate(' + rot + ') scale(' + k.s + ')"><rect x="-110" y="-56" width="220" height="112" rx="10" fill="#B8CFA8" stroke="' + C.ink + '" stroke-width="4"/><circle r="30" fill="none" stroke="' + C.tree2 + '" stroke-width="4"/>' + T(0, 12, "€", { size: 40, anchor: "middle", fill: C.tree2 }) + '</g>';
      }
      o += '<g opacity="' + k.o * (1 - lett) + '" transform="translate(720,300) scale(' + k.s + ')">' + T(0, 30, "2 MILIONI", { size: 92, anchor: "middle", fill: C.q }) + T(0, 90, "circa, per mostrarle", { f: "Ser", size: 46, anchor: "middle", fill: C.ink }) + '</g>';
    }
    var a1 = (1 - P(t, A.novembre - 0.5, 0.3));
    if (a1 > 0) {
      o += '<g opacity="' + a1 + '">' + popG(t, A.comitato - 0.2, 490, 700, cartellino("secondo il comitato del parco", 46, C.qd, 660), 0.4) + '</g>';
      o += '<g opacity="' + a1 + '">' + popG(t, A.altrove - 0.2, 490, 820, tag("NEL 2025, FINITI ALTROVE", C.card, C.acc, 48, 22, -2), 0.35) + '</g>';
    }
    // la lettera al sindaco
    if (lett > 0) {
      var kl = popT(t, A.novembre - 0.2, 0.45);
      var L = '<rect x="-300" y="-190" width="600" height="380" rx="10" fill="#FFFDF7" stroke="' + C.ink + '" stroke-width="5"/><path d="M -300 -190 L 0 30 L 300 -190" fill="none" stroke="' + C.ink + '" stroke-width="4" opacity=".5"/>';
      L += T(0, 120, "AL SINDACO", { size: 56, anchor: "middle", fill: C.ink, ls: 4 });
      o += '<g opacity="' + kl.o + '" transform="translate(490,380) rotate(-3) scale(' + kl.s + ')">' + L + '</g>';
      o += popG(t, A.novembre + 0.05, 490, 110, tag("FINE NOVEMBRE · I COMITATI", C.card, C.q, 42, 20, -2), 0.35);
      o += popG(t, A.sindaco + 0.1, 490, 760, cartellino("che fine ha fatto il progetto?", 48, C.qd, 720), 0.4);
    }
    return o;
  };

  // ---------- 7 · RISPOSTA: perché sottoterra? ----------
  QN.scene.risposta = function (t) {
    var o = '<rect width="' + CW + '" height="220" fill="' + SKY + '"/>';
    o += sezione(t, 230, [80, 260, 760, 920]);
    // il playground sulla pista
    o += '<rect x="330" y="200" width="320" height="26" fill="' + C.q + '"/>';
    for (var i = 0; i < 6; i++) o += '<rect x="' + (340 + i * 52) + '" y="206" width="30" height="14" fill="' + ["#E8843A", "#F1EADB", "#4F7A3E"][i % 3] + '"/>';
    for (i = 0; i < 4; i++) { var px = 360 + i * 80 + Math.sin(t * 1.5 + i) * 10; o += '<circle cx="' + px + '" cy="176" r="8" fill="' + C.ink + '"/><rect x="' + (px - 7) + '" y="184" width="14" height="18" rx="5" fill="' + ["#2F7FB0", "#C8553D", "#D9A441", "#3E9A7E"][i] + '"/>'; }
    o += pianta(300, 340, 0.55, { vasca: true, tratto: true, col: PIETRA });
    o += pianta(700, 340, 0.45, { tratto: true, col: PIETRA });
    o += '<rect y="430" width="' + CW + '" height="470" fill="' + C.card + '" opacity=".97"/><line x1="0" y1="430" x2="' + CW + '" y2="430" stroke="' + C.ink + '" stroke-width="5"/>';
    o += popG(t, A.risp - 0.05, 490, 545, QN.marchio(0, 0, 100, { anchor: "middle", maxW: 880 }), 0.35);
    o += popG(t, A.costa - 0.3, 490, 650, T(0, 0, "mostrarle costa", { f: "Ser", size: 70, fill: C.qd, anchor: "middle" }), 0.35);
    o += popG(t, A.soldi - 0.2, 490, 752, T(0, 0, "I SOLDI, PER ORA, NON CI SONO", { size: 58, anchor: "middle", ls: 2 }), 0.35);
    o += popG(t, A.sopra - 0.2, 490, 850, T(0, 0, "sopra, il parco nuovo cresce", { f: "Ser", size: 60, fill: C.tree2, anchor: "middle" }), 0.35);
    return o;
  };
})();
