/* ==========================================================================
   "Perché le nutrie?" n.5 · MONTESACRO — le nutrie dell'Aniene
   Cartolina 980 × 900 px, t = secondi del video.
   ========================================================================== */
(function () {
  "use strict";
  var C = QN.C, A = QN.A, CW = QN.CW, CH = QN.CH;
  var clamp = QN.clamp, lerp = QN.lerp, P = QN.P, eo = QN.eo;
  var T = QN.T, G = QN.G, popT = QN.popT, popG = QN.popG, tag = QN.tag;

  QN.periodo = function (t) {
    if (t >= A.torniamo && t < A.dett) return { testo: "1928", colore: C.qd };
    if (t >= A.dett && t < A.roma) return { testo: "DOPO", colore: C.qd };
    return { testo: "OGGI", colore: C.tree2 };
  };

  var CIELO = "#DCE8EE", ACQUA = "#7FA3B6", ACQUA2 = "#5E8AA0", RIVA = "#A9C47E", RIVA2 = "#8DB06A", FANGO = "#9C8466";
  var PEL = "#7A5A3E", PEL2 = "#5A4028", MUSO = "#B89A78", ARANCIO = "#F08A24", ROSSO = C.acc;

  // la nutria di profilo (verso destra se dir = 1)
  function nutria(x, y, s, dir) {
    dir = dir || 1;
    var o = '<g transform="translate(' + x + ',' + y + ') scale(' + (s * dir) + ',' + s + ')">';
    o += '<path d="M -70 6 Q -150 20 -210 4" fill="none" stroke="' + PEL2 + '" stroke-width="14" stroke-linecap="round"/>';
    o += '<ellipse cx="0" cy="0" rx="80" ry="46" fill="' + PEL + '" stroke="' + C.ink + '" stroke-width="4"/>';
    o += '<ellipse cx="-30" cy="44" rx="16" ry="8" fill="' + PEL2 + '"/><ellipse cx="40" cy="44" rx="16" ry="8" fill="' + PEL2 + '"/>';
    o += '<circle cx="78" cy="-16" r="36" fill="' + PEL + '" stroke="' + C.ink + '" stroke-width="4"/>';
    o += '<circle cx="62" cy="-46" r="9" fill="' + PEL2 + '" stroke="' + C.ink + '" stroke-width="2"/>';
    o += '<ellipse cx="106" cy="-6" rx="20" ry="16" fill="' + MUSO + '" stroke="' + C.ink + '" stroke-width="3"/>';
    o += '<circle cx="120" cy="-12" r="5" fill="' + C.ink + '"/><circle cx="86" cy="-28" r="5" fill="' + C.ink + '"/>';
    o += '<rect x="102" y="6" width="7" height="14" fill="' + ARANCIO + '" stroke="' + C.ink + '" stroke-width="1.5"/><rect x="110" y="6" width="7" height="14" fill="' + ARANCIO + '" stroke="' + C.ink + '" stroke-width="1.5"/>';
    o += '<path d="M 116 -4 L 150 -14 M 116 0 L 152 2 M 116 4 L 148 16" stroke="' + C.ink + '" stroke-width="2"/>';
    return o + '</g>';
  }
  // nutria che nuota: solo la testa e la scia
  function nuotatrice(x, y, s, t) {
    var o = '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')">';
    o += '<path d="M -10 6 L -120 30 M -10 6 L -120 -14" stroke="#fff" stroke-width="4" opacity=".8"/>';
    o += '<ellipse cx="-20" cy="6" rx="40" ry="10" fill="' + PEL + '"/><circle cx="20" cy="-4" r="22" fill="' + PEL + '" stroke="' + C.ink + '" stroke-width="3"/><ellipse cx="38" cy="2" rx="12" ry="9" fill="' + MUSO + '" stroke="' + C.ink + '" stroke-width="2"/><circle cx="24" cy="-12" r="4" fill="' + C.ink + '"/>';
    return o + '</g>';
  }
  function canne(x0, x1, y, h, t) {
    var o = "";
    for (var x = x0; x < x1; x += 26) { var sw = Math.sin(t * 1.4 + x) * 6, hh = h * (0.7 + ((x * 13) % 30) / 100); o += '<path d="M ' + x + ' ' + y + ' Q ' + (x + sw) + ' ' + (y - hh / 2) + ' ' + (x + sw * 2) + ' ' + (y - hh) + '" fill="none" stroke="#6E8B3D" stroke-width="5"/><ellipse cx="' + (x + sw * 2) + '" cy="' + (y - hh - 12) + '" rx="6" ry="16" fill="#8A5A3B"/>'; }
    return o;
  }
  function onde(y, t, col, x0, x1) {
    x0 = x0 === undefined ? -40 : x0; x1 = x1 === undefined ? 1020 : x1;
    var d = "M " + x0 + " " + y, k = 0, ph = (t * 40) % 80;
    for (var x = x0; x < x1; x += 40, k++) d += " q 20 " + (k % 2 ? 8 : -8) + " 40 0";
    return '<path d="' + d + '" fill="none" stroke="' + col + '" stroke-width="4" transform="translate(' + (-ph / 2) + ',0)"/>';
  }
  function etichetta(t, a, x, y, tx, ty, testo) {
    var p = eo(P(t, a - 0.2, 0.35));
    if (p <= 0) return "";
    return '<g opacity="' + p + '"><line x1="' + x + '" y1="' + y + '" x2="' + lerp(x, tx, p) + '" y2="' + lerp(y, ty, p) + '" stroke="' + C.ink + '" stroke-width="3"/><circle cx="' + tx + '" cy="' + ty + '" r="6" fill="' + C.ink + '"/>' +
      T(x, y + (y < ty ? -10 : 40), testo, { f: "Ser", size: 44, anchor: "middle", fill: C.ink }) + '</g>';
  }

  // ---------- 1 · GANCIO ----------
  QN.scene.gancio = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + CIELO + '"/>';
    o += '<rect y="440" width="' + CW + '" height="460" fill="' + ACQUA + '"/>' + onde(440, t, "#fff") + onde(620, t + 0.5, "#E8F3F8") + onde(800, t + 1, "#E8F3F8");
    o += '<path d="M -20 440 L -20 360 Q 300 330 980 380 L 980 440 Z" fill="' + RIVA + '" stroke="' + C.ink + '" stroke-width="4"/>' + canne(20, 960, 392, 120, t);
    var nt = popT(t, A.nuotano - 0.3, 0.4);
    if (nt.o > 0) o += '<g opacity="' + nt.o + '">' + nuotatrice(lerp(260, 640, P(t, A.nuotano - 0.3, 5)), 640, 1.6 * nt.s, t) + '</g>';
    var q = popT(t, A.castori - 0.2, 0.4);
    if (q.o > 0) o += '<g opacity="' + q.o + '" transform="translate(860,560) scale(' + q.s + ')"><circle r="56" fill="' + ROSSO + '" stroke="' + C.ink + '" stroke-width="5"/>' + T(0, 28, "?", { size: 80, anchor: "middle", fill: "#fff", weight: 700 }) + '</g>';
    var l1 = popT(t, -1, 0.35), l2 = popT(t, A.nuotano - 0.4, 0.35), l3 = popT(t, A.castori - 0.8, 0.35);
    var th = lerp(lerp(118, 200, eo(P(t, A.nuotano - 0.45, 0.3))), 300, eo(P(t, A.castori - 0.85, 0.3)));
    o += '<g transform="translate(40,40) rotate(-2)">' +
      '<rect width="900" height="' + th + '" rx="26" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5" opacity="' + l1.o + '"/>' +
      G(T(36, 88, "PERCHÉ LUNGO L'ANIENE", { size: 60 }), "", l1.o) +
      G(T(36, 172, "NUOTANO ANIMALI", { size: 60, fill: PEL }), "", l2.o) +
      G(T(36, 268, 'che sembrano piccoli castori<tspan fill="' + C.acc + '">?</tspan>', { f: "Ser", size: 54, fill: C.ink }), "", l3.o) + "</g>";
    return o;
  };

  // ---------- 2 · LUOGO: la nutria tra le canne ----------
  QN.scene.luogo = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + CIELO + '"/>';
    o += '<rect y="620" width="' + CW + '" height="280" fill="' + ACQUA + '"/>' + onde(620, t, "#fff");
    o += '<path d="M -20 640 L -20 520 Q 400 480 980 540 L 980 640 Z" fill="' + FANGO + '" stroke="' + C.ink + '" stroke-width="4"/>';
    o += canne(20, 260, 520, 260, t) + canne(760, 960, 540, 240, t);
    var nu = popT(t, A.siamo + 0.2, 0.5);
    if (nu.o > 0) o += '<g opacity="' + nu.o + '">' + nutria(440, 470, 1.45 * nu.s, 1) + '</g>';
    var lb = 1 - P(t, A.castoro - 0.4, 0.3);
    if (lb > 0) o += '<g opacity="' + lb + '">' + etichetta(t, A.baffi, 780, 230, 640, 420, "baffi") + etichetta(t, A.arancioni, 620, 820, 600, 470, "denti arancioni") + etichetta(t, A.coda, 200, 230, 200, 460, "coda lunga") + '</g>';
    var cs = popT(t, A.castoro - 0.2, 0.35);
    var cn = 1 - P(t, A.nutria1 - 0.3, 0.3);
    if (cs.o > 0 && cn > 0) o += '<g opacity="' + Math.min(cs.o, cn) + '" transform="translate(490,170) scale(' + cs.s + ')">' + tag("UN CASTORO?", C.card, C.ink, 56, 24, -2) + '<line x1="-190" y1="10" x2="190" y2="-24" stroke="' + ROSSO + '" stroke-width="10"/></g>';
    o += popG(t, A.nutria1 - 0.3, 490, 170, tag("È UNA NUTRIA", C.card, PEL, 64, 26, -3), 0.35);
    return o;
  };

  // ---------- 3 · 1928: dal Sud America ad Alessandria, il «castorino» ----------
  function cappotto(x, y, s) {
    return '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')"><line x1="0" y1="-230" x2="0" y2="-200" stroke="' + C.ink + '" stroke-width="5"/><path d="M -60 -200 Q 0 -230 60 -200" fill="none" stroke="' + C.ink + '" stroke-width="5"/>' +
      '<path d="M -70 -190 L 70 -190 L 110 120 L -110 120 Z" fill="' + PEL + '" stroke="' + C.ink + '" stroke-width="5"/><path d="M -70 -190 L -130 40 L -100 50 L -60 -100 Z M 70 -190 L 130 40 L 100 50 L 60 -100 Z" fill="' + PEL2 + '" stroke="' + C.ink + '" stroke-width="4"/>' +
      '<path d="M -30 -190 L 0 -120 L 30 -190" fill="' + MUSO + '" stroke="' + C.ink + '" stroke-width="4"/>' +
      [-60, -20, 20, 60].map(function (yy) { return '<circle cx="0" cy="' + yy + '" r="7" fill="' + C.ink + '"/>'; }).join("") + '</g>';
  }
  QN.scene.storia = function (t) {
    var o = QN.sfondoEpoca(t, false);
    var mp = 1 - P(t, A.inganna - 0.9, 0.4);
    if (mp > 0) {
      var g = '<g opacity="' + mp + '"><rect x="40" y="60" width="900" height="780" rx="20" fill="#C9DCE6" opacity=".7"/>';
      g += '<path d="M 160 430 Q 260 400 320 470 Q 350 560 300 650 Q 260 760 220 820 Q 190 760 180 660 Q 120 560 160 430 Z" fill="#C9B98A" stroke="' + C.ink + '" stroke-width="4"/>';
      g += '<path d="M 620 230 L 700 222 L 712 262 L 752 320 L 800 368 L 836 384 L 826 408 L 798 402 L 806 436 L 786 470 L 768 448 L 756 410 L 716 366 L 676 318 L 646 280 Z" fill="#C9B98A" stroke="' + C.ink + '" stroke-width="4"/><path d="M 740 486 L 790 480 L 776 510 Z" fill="#C9B98A" stroke="' + C.ink + '" stroke-width="3"/>' + T(735, 300, "Italia", { f: "Ser", size: 36, anchor: "start", fill: C.qd });
      var ar = eo(P(t, A.sud - 0.1, 1.4));
      if (ar > 0) { var L = 700; g += '<path d="M 300 480 Q 470 250 650 255" fill="none" stroke="' + ROSSO + '" stroke-width="8" stroke-dasharray="20 12" opacity="' + ar + '"/>'; }
      for (var i = 0; i < 3; i++) { var pp = P(t, A.sud + i * 0.3, 1.6); if (pp > 0 && pp < 1) { var tt = eo(pp), bx = (1 - tt) * (1 - tt) * 300 + 2 * (1 - tt) * tt * 470 + tt * tt * 650, by = (1 - tt) * (1 - tt) * 480 + 2 * (1 - tt) * tt * 250 + tt * tt * 255; g += '<circle cx="' + bx + '" cy="' + by + '" r="12" fill="' + PEL + '" stroke="' + C.ink + '" stroke-width="2"/>'; } }
      g += '<circle cx="652" cy="252" r="10" fill="' + ROSSO + '" stroke="' + C.ink + '" stroke-width="3"/>';
      var cg = popT(t, A.conigli - 0.3, 0.4);
      if (cg.o > 0) { g += '<g opacity="' + cg.o + '" transform="translate(840,660) scale(' + (0.7 * cg.s) + ')"><rect x="-120" y="-80" width="240" height="160" fill="#B9A27A" stroke="' + C.ink + '" stroke-width="4"/>'; for (var b = -100; b <= 100; b += 25) g += '<line x1="' + b + '" y1="-70" x2="' + b + '" y2="70" stroke="' + C.ink + '" stroke-width="3"/>'; g += '<path d="M -150 -80 L 0 -140 L 150 -80 Z" fill="#8A5A3B" stroke="' + C.ink + '" stroke-width="4"/></g>'; }
      g += '</g>';
      o += g;
      o += '<g opacity="' + mp + '">' + popG(t, A.sud - 0.2, 240, 360, T(0, 0, "Sud America", { f: "Ser", size: 46, anchor: "middle", fill: C.ink }), 0.35) +
        popG(t, A.alessandria - 0.3, 600, 180, tag("ALESSANDRIA", C.card, C.ink, 44, 18, -2), 0.35) +
        popG(t, A.pelliccia1 - 0.2, 520, 720, tag("PER LA PELLICCIA", C.card, PEL, 44, 18, 2), 0.35) + '</g>';
    }
    var cp = P(t, A.inganna - 0.7, 0.4);
    if (cp > 0) {
      o += '<g opacity="' + cp + '">' + cappotto(430, 560, 1.2) + '</g>';
      var tg = popT(t, A.castorino - 0.3, 0.45);
      if (tg.o > 0) o += '<g opacity="' + tg.o + '" transform="translate(700,330) rotate(8) scale(' + tg.s + ')"><line x1="-160" y1="-20" x2="-250" y2="60" stroke="' + C.ink + '" stroke-width="3"/><path d="M -160 -60 L 150 -60 L 150 40 L -160 40 L -190 -10 Z" fill="#F6F1E6" stroke="' + C.ink + '" stroke-width="4"/><circle cx="-160" cy="-10" r="8" fill="' + C.ink + '"/>' + T(0, 8, "«CASTORINO»", { size: 52, anchor: "middle", fill: ROSSO, weight: 700 }) + '</g>';
      o += popG(t, A.inganna - 0.5, 490, 150, T(0, 0, "un nome che inganna", { f: "Ser", size: 52, anchor: "middle", fill: C.ink }), 0.35);
    }
    o += QN.timbroSbatte(t, A.y1928 - 0.1, "", "", "1928", C.qd);
    return o;
  };

  // ---------- 4 · IL DETTAGLIO: la moda passa, le gabbie si aprono ----------
  QN.scene.dettaglio = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.past + '"/>' + QN.retino(CW, CH, 0.06);
    var a1 = 1 - P(t, A.moda1 - 0.6, 0.3);
    if (a1 > 0) o += '<g opacity="' + a1 + '">' + popG(t, A.dett + 0.05, 490, 450, tag("IL DETTAGLIO", C.card, C.acc, 64, 28, -4), 0.35) + '</g>';
    var sc = P(t, A.moda1 - 0.5, 0.4);
    if (sc > 0) {
      var g = '<g opacity="' + sc + '"><rect y="640" width="' + CW + '" height="260" fill="' + RIVA + '"/>';
      // la gabbia
      g += '<rect x="120" y="380" width="300" height="260" fill="#B9A27A" stroke="' + C.ink + '" stroke-width="5"/>';
      for (var b = 145; b < 420; b += 30) g += '<line x1="' + b + '" y1="390" x2="' + b + '" y2="630" stroke="' + C.ink + '" stroke-width="3"/>';
      var op = eo(P(t, A.scappano - 0.4, 0.6));
      g += '<g transform="translate(420,0) scale(' + (1 - 0.85 * op) + ',1) translate(-420,0)"><rect x="420" y="380" width="120" height="260" fill="#CDB892" fill-opacity=".9" stroke="' + C.ink + '" stroke-width="5"/>';
      for (var d = 440; d < 540; d += 30) g += '<line x1="' + d + '" y1="390" x2="' + d + '" y2="630" stroke="' + C.ink + '" stroke-width="3"/>';
      g += '</g>';
      // la moda che passa: il cappotto sbiadisce
      var cm = 1 - P(t, A.moda1 + 0.4, 0.8);
      if (cm > 0) g += '<g opacity="' + cm + '">' + cappotto(760, 520, 0.8) + '</g>';
      g += '</g>';
      o += g;
      for (var k = 0; k < 4; k++) {
        var start = k < 2 ? A.scappano + k * 0.3 : A.liberate + (k - 2) * 0.3;
        var r = P(t, start - 0.2, 2.6);
        if (r > 0 && r < 1) o += nutria(lerp(320, 1180, eo(r)), 700 + k * 30, 0.6, 1);
      }
      o += '<g opacity="' + (1 - P(t, A.liberate - 0.5, 0.3)) + '">' + popG(t, A.moda1 - 0.2, 490, 160, tag("LA MODA PASSA", C.card, C.ink, 54, 22, -2), 0.35) + '</g>';
      o += popG(t, A.liberate - 0.3, 490, 160, tag("LIBERATE APPOSTA", C.card, ROSSO, 54, 22, 2), 0.35);
      o += popG(t, A.abbattimento - 0.5, 490, 260, T(0, 0, "per non pagare l'abbattimento", { f: "Ser", size: 46, anchor: "middle", fill: C.ink }), 0.35);
    }
    return o;
  };

  // ---------- 5 · ROMA: Tevere e Aniene, le tane negli argini ----------
  QN.scene.roma = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="#EEF0E2"/>' + QN.retino(CW, CH, 0.04);
    var mp = 1 - P(t, A.parti - 0.5, 0.4);
    if (mp > 0) {
      var g = '<g opacity="' + mp + '">';
      var tev = "M 380 60 Q 300 220 420 330 Q 540 430 440 560 Q 340 690 470 860", ani = "M 960 180 Q 780 220 660 260 Q 520 300 430 320";
      g += '<path d="' + tev + '" fill="none" stroke="' + ACQUA + '" stroke-width="30" stroke-linecap="round"/>';
      g += '<path d="' + ani + '" fill="none" stroke="' + ACQUA + '" stroke-width="22" stroke-linecap="round"/>';
      var tv = eo(P(t, A.tevere - 0.3, 1.0)), an = eo(P(t, A.aniene3 - 0.3, 1.0));
      if (tv > 0) g += '<path d="' + tev + '" fill="none" stroke="' + PEL + '" stroke-width="10" stroke-dasharray="4 22" stroke-linecap="round" opacity="' + tv + '"/>';
      if (an > 0) g += '<path d="' + ani + '" fill="none" stroke="' + PEL + '" stroke-width="10" stroke-dasharray="4 22" stroke-linecap="round" opacity="' + an + '"/>';
      g += '</g>';
      o += g + '<g opacity="' + mp + '">' + popG(t, A.roma - 0.1, 200, 120, tag("ROMA", C.card, ROSSO, 56, 22, -3), 0.35) +
        popG(t, A.tevere - 0.2, 230, 560, T(0, 0, "Tevere", { f: "Ser", size: 50, anchor: "middle", fill: ACQUA2 }), 0.35) +
        popG(t, A.aniene3 - 0.2, 760, 160, T(0, 0, "Aniene", { f: "Ser", size: 50, anchor: "middle", fill: ACQUA2 }), 0.35) + '</g>';
    }
    var ar = P(t, A.parti - 0.4, 0.4);
    if (ar > 0) {
      var h = '<g opacity="' + ar + '"><rect width="' + CW + '" height="300" fill="' + CIELO + '"/>';
      h += '<path d="M -20 300 L 520 300 Q 640 320 700 520 L 700 900 L -20 900 Z" fill="' + FANGO + '" stroke="' + C.ink + '" stroke-width="4"/>';
      h += '<path d="M 700 520 Q 760 520 980 520 L 980 900 L 700 900 Z" fill="' + ACQUA + '"/>' + onde(520, t, "#fff", 700, 1020);
      h += '<rect x="-20" y="280" width="560" height="24" fill="' + RIVA + '"/>' + canne(20, 500, 290, 120, t);
      var tn = eo(P(t, A.tane - 0.4, 0.8));
      if (tn > 0) h += '<path d="M 640 470 Q ' + lerp(640, 420, tn) + ' ' + lerp(470, 520, tn) + ' ' + lerp(640, 300, tn) + ' ' + lerp(470, 560, tn) + '" fill="none" stroke="' + PEL2 + '" stroke-width="44" stroke-linecap="round"/>' + (tn > 0.8 ? '<ellipse cx="290" cy="575" rx="80" ry="50" fill="' + PEL2 + '"/>' : '');
      h += '</g>';
      o += h;
      var pc = popT(t, A.parti - 0.2, 0.4);
      if (pc.o > 0) for (var k = 0; k < 3; k++) o += '<g opacity="' + pc.o + '">' + nutria(160 + k * 90, 250, 0.35 * pc.s, 1) + '</g>';
      o += popG(t, A.parti - 0.3, 700, 130, tag("2 PARTI L'ANNO", C.card, PEL, 50, 22, 2), 0.35);
      o += popG(t, A.tane - 0.2, 330, 760, T(0, 0, "tane negli argini", { f: "Ser", size: 52, anchor: "middle", fill: "#fff" }), 0.35);
    }
    return o;
  };

  // ---------- 6 · OGGI: tra aironi e martin pescatori ----------
  function airone(x, y, s) {
    return '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')"><line x1="-10" y1="40" x2="-14" y2="150" stroke="' + C.ink + '" stroke-width="5"/><line x1="10" y1="40" x2="14" y2="150" stroke="' + C.ink + '" stroke-width="5"/>' +
      '<ellipse cx="0" cy="10" rx="56" ry="36" fill="#B9BEC6" stroke="' + C.ink + '" stroke-width="4"/><path d="M 40 -6 Q 70 -60 40 -100 Q 30 -120 50 -130" fill="none" stroke="#B9BEC6" stroke-width="16" stroke-linecap="round"/>' +
      '<circle cx="54" cy="-132" r="16" fill="#D9DDE3" stroke="' + C.ink + '" stroke-width="3"/><path d="M 66 -136 L 116 -128 L 66 -124 Z" fill="#E8B83A" stroke="' + C.ink + '" stroke-width="2"/><circle cx="56" cy="-136" r="3" fill="' + C.ink + '"/></g>';
  }
  function martin(x, y, s) {
    return '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')"><line x1="-80" y1="30" x2="80" y2="40" stroke="#6B4A32" stroke-width="8"/><ellipse cx="0" cy="0" rx="34" ry="24" fill="#2F7FB8" stroke="' + C.ink + '" stroke-width="3"/><ellipse cx="6" cy="10" rx="20" ry="14" fill="' + ARANCIO + '"/>' +
      '<circle cx="28" cy="-18" r="18" fill="#2F7FB8" stroke="' + C.ink + '" stroke-width="3"/><path d="M 42 -20 L 84 -14 L 42 -10 Z" fill="' + C.ink + '"/><circle cx="32" cy="-22" r="3" fill="#fff"/><path d="M -30 0 L -60 14 L -30 12 Z" fill="#2F7FB8" stroke="' + C.ink + '" stroke-width="2"/></g>';
  }
  QN.scene.oggi = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + CIELO + '"/>';
    o += '<rect y="560" width="' + CW + '" height="340" fill="' + ACQUA + '"/>' + onde(560, t, "#fff") + onde(760, t + 0.5, "#E8F3F8");
    o += '<path d="M -20 560 L -20 480 Q 300 450 980 500 L 980 560 Z" fill="' + RIVA + '" stroke="' + C.ink + '" stroke-width="4"/>' + canne(560, 960, 500, 160, t);
    var ar = popT(t, A.aironi - 0.3, 0.45);
    if (ar.o > 0) o += '<g opacity="' + ar.o + '">' + airone(200, 420, 1.2 * ar.s) + '</g>';
    var mt = popT(t, A.martin - 0.3, 0.45);
    if (mt.o > 0) o += '<g opacity="' + mt.o + '">' + martin(700, 280, 1.3 * mt.s) + '</g>';
    var sw = P(t, A.ospite - 0.8, 3);
    if (sw > 0) o += nuotatrice(lerp(-100, 520, eo(sw)), 680, 1.5, t);
    o += popG(t, A.aironi - 0.2, 220, 130, T(0, 0, "airone", { f: "Ser", size: 48, anchor: "middle", fill: C.ink }), 0.35);
    o += popG(t, A.martin - 0.1, 700, 130, T(0, 0, "martin pescatore", { f: "Ser", size: 48, anchor: "middle", fill: C.ink }), 0.35);
    o += popG(t, A.ospite - 0.2, 490, 840, T(0, 0, "l'ospite arrivata da lontano", { f: "Ser", size: 48, anchor: "middle", fill: "#fff" }), 0.35);
    return o;
  };

  // ---------- 7 · RISPOSTA ----------
  QN.scene.risposta = function (t) {
    var o = '<rect width="' + CW + '" height="430" fill="' + CIELO + '"/><rect y="280" width="' + CW + '" height="150" fill="' + ACQUA + '"/>' + onde(280, t, "#fff");
    o += '<path d="M -20 280 L -20 220 Q 300 200 980 240 L 980 280 Z" fill="' + RIVA + '" stroke="' + C.ink + '" stroke-width="4"/>' + canne(20, 300, 236, 110, t) + canne(720, 960, 250, 100, t);
    o += nuotatrice(lerp(300, 620, (t % 8) / 8), 350, 1.2, t);
    o += '<rect y="430" width="' + CW + '" height="470" fill="' + C.card + '" opacity=".97"/><line x1="0" y1="430" x2="' + CW + '" y2="430" stroke="' + C.ink + '" stroke-width="5"/>';
    o += popG(t, A.risp - 0.05, 490, 545, QN.marchio(0, 0, 100, { anchor: "middle", maxW: 880 }), 0.35);
    o += popG(t, A.moda2 - 0.4, 490, 665, tag("LE HA PORTATE UNA MODA", C.card, PEL, 46, 30, -2), 0.35);
    o += popG(t, A.lasciate - 0.3, 490, 770, T(0, 0, "poi le abbiamo lasciate andare", { f: "Ser", size: 48, anchor: "middle", fill: C.ink }), 0.35);
    o += popG(t, A.fiume - 0.3, 490, 852, T(0, 0, "il fiume ha fatto il resto", { f: "Ser", size: 48, anchor: "middle", fill: C.qd }), 0.35);
    return o;
  };
})();
