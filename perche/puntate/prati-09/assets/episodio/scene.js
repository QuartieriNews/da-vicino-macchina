/* ==========================================================================
   "Perché il cavallo?" n.9 · PRATI — la Rai lascia il palazzo di viale Mazzini
   Cartolina 980 × 900 px, t = secondi del video.
   ========================================================================== */
(function () {
  "use strict";
  var C = QN.C, A = QN.A, CW = QN.CW, CH = QN.CH;
  var clamp = QN.clamp, lerp = QN.lerp, P = QN.P, eo = QN.eo, eio = QN.eio;
  var T = QN.T, G = QN.G, popT = QN.popT, popG = QN.popG, tag = QN.tag;
  function popF(t, a, cx, cy, inner, d, rot, fine) { var f = 1 - P(t, fine, 0.3); if (f <= 0) return ""; return '<g opacity="' + f + '">' + popG(t, a, cx, cy, inner, d, rot) + "</g>"; }

  QN.periodo = function (t) {
    if (t >= A.y2025 - 0.3 && t < A.dett) return { testo: "2025", colore: C.qd };
    if (t >= A.dett && t < A.oggi) return { testo: "1966", colore: C.qd };
    return { testo: "OGGI", colore: C.tree2 };
  };

  var SKY = "#DCE6EE", VETRO = "#4E3B2C", MONT = "#9C8A72", LUCE = "#F2D27A", BRONZO = "#8A6A3E", BRONZO2 = "#6E5230", AIUOLA = "#8DB06E";

  // il palazzo di vetro e acciaio: luci = 0..1 (quante finestre accese), stato: 0 normale, 1 cantiere
  function palazzo(t, x0, y0, w, h, luci, cant, nuovo) {
    var o = '<rect x="' + x0 + '" y="' + y0 + '" width="' + w + '" height="' + h + '" fill="' + (nuovo ? lerp(0, 1, nuovo) > 0.5 ? "#5C6E7A" : VETRO : VETRO) + '" stroke="' + C.ink + '" stroke-width="5"/>';
    var cols = Math.floor(w / 40), rows = Math.floor((h - 70) / 48);
    for (var r = 0; r < rows; r++) for (var c = 0; c < cols; c++) {
      var k = (r * 7 + c * 13) % 23 / 23, on = luci > k ? 1 : 0;
      var fx = x0 + 8 + c * 40, fy = y0 + 12 + r * 48;
      o += '<rect x="' + fx + '" y="' + fy + '" width="32" height="38" fill="' + (on ? LUCE : nuovo ? "#9DB9CC" : "#3A2C21") + '" opacity="' + (on ? 0.9 : 0.85) + '"/>';
    }
    for (var c2 = 0; c2 <= cols; c2++) o += '<line x1="' + (x0 + 4 + c2 * 40) + '" y1="' + y0 + '" x2="' + (x0 + 4 + c2 * 40) + '" y2="' + (y0 + h - 64) + '" stroke="' + MONT + '" stroke-width="3"/>';
    for (var r2 = 0; r2 <= rows; r2++) o += '<line x1="' + x0 + '" y1="' + (y0 + 6 + r2 * 48) + '" x2="' + (x0 + w) + '" y2="' + (y0 + 6 + r2 * 48) + '" stroke="' + MONT + '" stroke-width="3"/>';
    // piano terra con i pilastri
    o += '<rect x="' + x0 + '" y="' + (y0 + h - 62) + '" width="' + w + '" height="62" fill="#2E241B"/>';
    for (var p = 0; p < 8; p++) o += '<rect x="' + (x0 + 20 + p * (w - 60) / 7) + '" y="' + (y0 + h - 62) + '" width="18" height="62" fill="' + MONT + '"/>';
    if (cant > 0) {
      // ponteggi e gru
      var g = "";
      for (var s = 0; s < 7; s++) g += '<line x1="' + (x0 - 14 + s * (w + 28) / 6) + '" y1="' + (y0 - 20) + '" x2="' + (x0 - 14 + s * (w + 28) / 6) + '" y2="' + (y0 + h) + '" stroke="#C9A24A" stroke-width="6"/>';
      for (var s2 = 0; s2 < 6; s2++) g += '<line x1="' + (x0 - 18) + '" y1="' + (y0 + s2 * h / 5.4) + '" x2="' + (x0 + w + 18) + '" y2="' + (y0 + s2 * h / 5.4) + '" stroke="#C9A24A" stroke-width="5"/>';
      o += G(g, "", cant);
    }
    return o;
  }
  // cavallo di bronzo generico, che si impenna (origine agli zoccoli posteriori, guarda a destra)
  var CORPO = "M -10 0 L -22 -50 Q -60 -90 -55 -150 Q -48 -190 -5 -205 Q 50 -235 85 -285 Q 100 -330 140 -372 L 150 -394 L 161 -375 Q 186 -366 205 -345 L 224 -322 Q 225 -305 207 -305 Q 186 -309 172 -317 Q 160 -321 151 -305 Q 141 -282 146 -258 Q 166 -250 183 -236 L 201 -212 L 197 -176 L 182 -176 L 185 -205 L 169 -223 Q 149 -231 131 -223 Q 91 -195 56 -170 Q 31 -150 26 -110 L 33 -50 L 40 0 Z";
  var ZAMPA2 = "M 128 -246 Q 158 -266 180 -266 L 208 -252 L 218 -224 L 204 -219 L 197 -238 L 174 -240 Q 152 -238 140 -228 Z";
  var ZAMPA3 = "M -2 -110 Q 8 -70 4 -40 L 14 0 L 0 0 L -10 -38 Q -16 -70 -20 -100 Z";
  function cavallo(x, y, k, coda) {
    // coda: {dx, dy, rot, o} spostamento della coda rispetto al posto
    var cd = coda || { dx: 0, dy: 0, rot: 0, o: 1 };
    var o = '<g transform="translate(' + x + "," + y + ") scale(" + k + ')">';
    if (cd.o > 0) o += '<g opacity="' + cd.o + '" transform="translate(' + cd.dx + "," + cd.dy + ") rotate(" + cd.rot + ' -48 -165)"><path d="M -48 -165 Q -100 -150 -108 -60" fill="none" stroke="' + BRONZO2 + '" stroke-width="20" stroke-linecap="round"/><path d="M -50 -160 Q -94 -146 -102 -68" fill="none" stroke="' + BRONZO + '" stroke-width="8" stroke-linecap="round"/></g>';
    o += '<path d="' + ZAMPA2 + '" fill="' + BRONZO2 + '" stroke="' + C.ink + '" stroke-width="3" stroke-linejoin="round"/><path d="' + ZAMPA3 + '" fill="' + BRONZO2 + '" stroke="' + C.ink + '" stroke-width="3"/>';
    o += '<path d="' + CORPO + '" fill="' + BRONZO + '" stroke="' + C.ink + '" stroke-width="4" stroke-linejoin="round"/>';
    o += '<path d="M 82 -282 Q 104 -330 138 -368" fill="none" stroke="' + BRONZO2 + '" stroke-width="14" stroke-linecap="round"/>';
    o += '<path d="M -30 -170 Q 30 -210 80 -262" fill="none" stroke="#B08A58" stroke-width="7" opacity=".6" stroke-linecap="round"/><circle cx="178" cy="-350" r="5" fill="' + C.ink + '"/><circle cx="216" cy="-316" r="3" fill="' + C.ink + '"/>';
    return o + "</g>";
  }
  function basamento(x, y) {
    return '<ellipse cx="' + x + '" cy="' + (y + 18) + '" rx="190" ry="34" fill="' + AIUOLA + '" stroke="' + C.ink + '" stroke-width="4"/><rect x="' + (x - 110) + '" y="' + (y - 4) + '" width="220" height="26" rx="6" fill="#CFC6B6" stroke="' + C.ink + '" stroke-width="4"/>';
  }
  function scatola(x, y, k) {
    if (k <= 0) return "";
    return '<g transform="translate(' + x + "," + y + ") scale(" + k + ')"><rect x="-40" y="-60" width="80" height="60" fill="#C99A5B" stroke="' + C.ink + '" stroke-width="3"/><line x1="-40" y1="-42" x2="40" y2="-42" stroke="#A97A3E" stroke-width="5"/><line x1="0" y1="-60" x2="0" y2="-42" stroke="' + C.ink + '" stroke-width="2"/></g>';
  }
  function cartelloAmianto(k) {
    return '<g transform="scale(' + k + ')"><path d="M 0 -120 L 120 90 L -120 90 Z" fill="#F2C94C" stroke="' + C.ink + '" stroke-width="8" stroke-linejoin="round"/>' + T(0, 58, "AMIANTO", { size: 40, anchor: "middle", weight: 700 }) + '<rect x="-8" y="-62" width="16" height="64" rx="6" fill="' + C.ink + '"/><circle cx="0" cy="20" r="9" fill="' + C.ink + '"/></g>';
  }

  // ---------- 1 · GANCIO ----------
  QN.scene.gancio = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + SKY + '"/><rect y="820" width="' + CW + '" height="80" fill="#BDB4A2"/>';
    o += palazzo(t, 300, 360, 640, 470, 0);
    o += basamento(220, 840) + cavallo(170, 840, 1.08);
    var l1 = popT(t, -1, 0.35), l2 = popT(t, A.lasciato - 0.4, 0.35), l3 = popT(t, A.cavallo1 - 0.3, 0.4);
    var th = lerp(lerp(104, 190, eo(P(t, A.lasciato - 0.45, 0.3))), 290, eo(P(t, A.cavallo1 - 0.35, 0.3)));
    o += '<g transform="translate(40,40) rotate(-2)">' +
      '<rect width="900" height="' + th + '" rx="26" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5" opacity="' + l1.o + '"/>' +
      G(T(36, 78, "ACCANTO AL QUARTIERE PRATI", { size: 50, fill: C.qd }), "", l1.o) +
      G(T(36, 160, "PERCHÉ LA RAI HA LASCIATO", { size: 60 }), "", l2.o) +
      G(T(36, 258, 'il palazzo del cavallo<tspan fill="' + C.acc + '">?</tspan>', { f: "Ser", size: 76, fill: C.q }), "", l3.o) + "</g>";
    return o;
  };

  // ---------- 2 · LUOGO: viale Mazzini, il cavallo, gli uffici vuoti ----------
  QN.scene.luogo = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + SKY + '"/><rect y="820" width="' + CW + '" height="80" fill="#BDB4A2"/>';
    var luci = 1 - P(t, A.vuoti - 0.6, 1.0);
    o += palazzo(t, 300, 300, 640, 530, luci);
    var zc = eo(P(t, A.cavallo2 - 0.3, 0.6));
    o += basamento(220, 840) + cavallo(170, 840, lerp(1.08, 1.2, zc));
    // misura: quasi cinque metri
    var mq = eo(P(t, A.cinque - 0.3, 0.5)), mv = 1 - P(t, A.simbolo - 0.2, 0.3);
    if (mq > 0 && mv > 0) {
      var top = 840 - 490 * mq;
      o += '<g opacity="' + mv + '"><line x1="60" y1="840" x2="60" y2="' + top + '" stroke="' + C.acc + '" stroke-width="6"/><line x1="40" y1="840" x2="80" y2="840" stroke="' + C.acc + '" stroke-width="6"/><line x1="40" y1="' + top + '" x2="80" y2="' + top + '" stroke="' + C.acc + '" stroke-width="6"/></g>';
    }
    o += popF(t, A.cinque - 0.15, 250, 280, tag("QUASI 5 METRI", C.card, C.acc, 44, 20, -3), 0.4, 0, A.simbolo - 0.2);
    o += popF(t, A.siamo - 0.1, 340, 130, tag("VIALE MAZZINI · DELLA VITTORIA", C.card, C.qd, 40, 20, -2), 0.4, 0, A.cinque - 0.3);
    o += popF(t, A.simbolo - 0.15, 270, 260, tag("IL SIMBOLO DELLA RAI", C.card, C.qd, 44, 20, 2), 0.4, 0, A.ma - 0.1);
    o += popG(t, A.vuoti - 0.2, 600, 262, tag("UFFICI VUOTI", C.card, C.ink, 48, 22, -2), 0.4);
    return o;
  };

  // ---------- 3 · PASSATO: 31 gennaio 2025, l'amianto e il trasloco ----------
  QN.scene.passato = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="#EEE8DC"/>';
    var mapq = eo(P(t, A.traslocano - 0.4, 0.5));
    var pv = 1 - mapq;
    if (pv > 0) {
      var s = '<rect y="820" width="' + CW + '" height="80" fill="#BDB4A2"/>' + palazzo(t, 260, 300, 660, 530, 0);
      // cartello e indicatore dell'amianto
      var aq = popT(t, A.amianto1 - 0.2, 0.4);
      if (aq.o > 0) s += '<g opacity="' + aq.o + '" transform="translate(180,560) scale(' + aq.s + ')">' + cartelloAmianto(1) + "</g>";
      var lq = eo(P(t, A.limiti - 0.3, 0.8));
      if (lq > 0) {
        var an = lerp(-80, 62, lq) + Math.sin(t * 20) * 3 * lq;
        s += '<g transform="translate(150,860)" opacity="' + popT(t, A.limiti - 0.4, 0.3).o + '"><path d="M -110 0 A 110 110 0 0 1 110 0 Z" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5"/><path d="M 40 -102 A 110 110 0 0 1 110 0 L 70 0 A 70 70 0 0 0 26 -65 Z" fill="' + C.acc + '"/><line x1="0" y1="0" x2="' + Math.sin(an * Math.PI / 180) * 96 + '" y2="' + -Math.cos(an * Math.PI / 180) * 96 + '" stroke="' + C.ink + '" stroke-width="7" stroke-linecap="round"/><circle r="10" fill="' + C.ink + '"/></g>';
      }
      // nastro: chiuso
      var cq = eo(P(t, A.chiude - 0.2, 0.4));
      if (cq > 0) s += '<g transform="translate(640,720) rotate(-8)"><rect x="' + -350 * cq + '" y="-34" width="' + 700 * cq + '" height="68" fill="' + C.acc + '" stroke="' + C.ink + '" stroke-width="4"/>' + G(T(0, 18, "SEDE CHIUSA", { size: 52, anchor: "middle", fill: C.card, ls: 4 }), "", P(t, A.chiude, 0.25)) + "</g>";
      o += G(s, "", pv);
    }
    // la mappa del trasloco
    if (mapq > 0) {
      var m = '<rect width="' + CW + '" height="' + CH + '" fill="#E4DDCB"/>';
      m += '<path d="M 330 0 Q 420 200 300 360 Q 200 500 330 640 Q 430 760 360 900" fill="none" stroke="#8DB3CF" stroke-width="46"/>';
      m += '<path d="M 120 120 L 860 160 M 160 520 L 880 470 M 560 0 L 640 900" stroke="#FBF7EE" stroke-width="16" fill="none" opacity=".8"/>';
      var tr = eio(P(t, A.traslocano - 0.1, 2.2));
      var px = lerp(250, 640, tr), py = lerp(180, 760, tr);
      m += '<path d="M 250 180 Q 520 420 640 760" fill="none" stroke="' + C.ink + '" stroke-width="7" stroke-dasharray="4 16" stroke-linecap="round" opacity="' + clamp(tr * 3) + '"/>';
      m += '<circle cx="250" cy="180" r="18" fill="' + C.q + '" stroke="' + C.ink + '" stroke-width="4"/>';
      var sv = popT(t, A.severo - 0.25, 0.4);
      if (sv.o > 0) m += '<g opacity="' + sv.o + '" transform="translate(640,760) scale(' + sv.s + ')"><path d="M 0 0 C -30 -40 -30 -70 0 -80 C 30 -70 30 -40 0 0 Z" fill="' + C.acc + '" stroke="' + C.ink + '" stroke-width="4"/><circle cx="0" cy="-54" r="10" fill="' + C.card + '"/></g>';
      // il furgone con gli scatoloni
      var bez = function (u) { var a = (1 - u) * (1 - u), b = 2 * (1 - u) * u, c = u * u; return [a * 250 + b * 520 + c * 640, a * 180 + b * 420 + c * 760]; };
      var pp = bez(tr);
      m += '<g transform="translate(' + pp[0] + "," + (pp[1] - 30) + ')"><rect x="-60" y="-50" width="90" height="56" rx="6" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="4"/><path d="M 30 -36 L 58 -36 L 70 -14 L 70 6 L 30 6 Z" fill="' + C.q + '" stroke="' + C.ink + '" stroke-width="4"/><circle cx="-36" cy="8" r="11" fill="' + C.ink + '"/><circle cx="46" cy="8" r="11" fill="' + C.ink + '"/>' + scatola(-15, -50, 0.55) + "</g>";
      o += G(m, "", mapq);
      o += popG(t, A.traslocano - 0.1, 330, 110, tag("VIALE MAZZINI", C.card, C.qd, 42, 20, -2), 0.4);
      o += popG(t, A.severo - 0.15, 560, 650, tag("VIA ALESSANDRO SEVERO", C.card, C.acc, 42, 20, 2), 0.4);
      o += popG(t, A.sud - 0.15, 790, 830, tag("ROMA SUD", C.card, C.ink, 40, 18, -3), 0.4);
    }
    o += G(QN.timbroSbatte(t, A.y2025 - 0.1, "31", "GEN", "2025", C.acc), "", 1 - mapq);
    return o;
  };

  // ---------- 4 · IL DETTAGLIO: la coda tagliata per l'autostrada ----------
  QN.scene.dettaglio = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + SKY + '"/>';
    var arr = eo(P(t, A.rimettono - 0.4, 0.8)); // dall'autostrada a viale Mazzini
    var au = 1 - arr;
    if (au > 0) {
      var s = '<rect y="560" width="' + CW + '" height="340" fill="#9A9488"/><rect y="560" width="' + CW + '" height="14" fill="#7E786D"/>';
      for (var i = 0; i < 8; i++) { var xo = ((i * 160 - t * 260) % 1280 + 1280) % 1280 - 160; s += '<rect x="' + xo + '" y="720" width="90" height="12" fill="#F3EEDF"/>'; }
      // il ponte, troppo basso
      var px = lerp(1150, 760, eo(P(t, A.troppo - 0.6, 1.2)));
      s += '<rect x="' + (px - 30) + '" y="240" width="60" height="320" fill="#B7AFA0" stroke="' + C.ink + '" stroke-width="4"/><rect x="' + (px - 60) + '" y="200" width="420" height="56" fill="#CFC6B6" stroke="' + C.ink + '" stroke-width="5"/>';
      // il camion col cavallo
      var bump = Math.sin(t * 9) * 2;
      var cut = P(t, A.tagliano - 0.05, 0.5);
      var coda = { dx: lerp(0, -40, cut), dy: lerp(0, 150, eo(cut)), rot: lerp(0, -70, cut), o: 1 };
      s += '<g transform="translate(0,' + bump + ')"><rect x="150" y="470" width="470" height="70" fill="' + C.q + '" stroke="' + C.ink + '" stroke-width="5"/><path d="M 620 470 L 720 470 L 760 510 L 760 540 L 620 540 Z" fill="' + C.qd + '" stroke="' + C.ink + '" stroke-width="5"/><rect x="650" y="482" width="50" height="26" fill="#BFD3DF"/>' +
        '<circle cx="230" cy="548" r="26" fill="' + C.ink + '"/><circle cx="520" cy="548" r="26" fill="' + C.ink + '"/><circle cx="690" cy="548" r="26" fill="' + C.ink + '"/>' + cavallo(330, 470, 0.72, coda) + "</g>";
      // la sega e la coda nella cassa
      if (cut > 0 && cut < 1) s += '<g transform="translate(300,330) rotate(' + Math.sin(t * 30) * 8 + ')"><rect x="-50" y="-12" width="100" height="24" fill="#CFD6DB" stroke="' + C.ink + '" stroke-width="3"/><path d="M -50 12 l 10 10 l 10 -10 l 10 10 l 10 -10 l 10 10 l 10 -10 l 10 10 l 10 -10 l 10 10 l 10 -10" fill="none" stroke="' + C.ink + '" stroke-width="3"/><rect x="50" y="-16" width="40" height="32" rx="8" fill="' + C.acc + '" stroke="' + C.ink + '" stroke-width="3"/></g>';
      var xq = popT(t, A.ponti - 0.2, 0.3), xv = 1 - P(t, A.tagliano - 0.2, 0.3);
      if (xq.o > 0 && xv > 0) s += '<g opacity="' + xq.o * xv + '" transform="translate(760,485) scale(' + xq.s + ')"><circle r="40" fill="' + C.acc + '" stroke="' + C.ink + '" stroke-width="4"/><path d="M -16 -16 L 16 16 M 16 -16 L -16 16" stroke="' + C.card + '" stroke-width="9" stroke-linecap="round"/></g>';
      o += G(s, "", au);
      o += popF(t, A.milano - 0.2, 300, 120, tag("MILANO → ROMA", C.card, "#3C8D4F", 46, 20, -2), 0.4, 0, A.rimettono - 0.5);
      o += popF(t, A.ponti - 0.15, 620, 390, tag("TROPPO ALTO", C.card, C.acc, 44, 20, 3), 0.4, 0, A.tagliano - 0.2);
    }
    if (arr > 0) {
      var s2 = '<rect y="820" width="' + CW + '" height="80" fill="#BDB4A2"/>' + palazzo(t, 360, 300, 580, 530, 0);
      var back = eo(P(t, A.rimettono - 0.1, 0.9));
      var coda2 = { dx: lerp(-200, 0, back), dy: lerp(-120, 0, back), rot: lerp(-120, 0, back), o: 1 };
      s2 += basamento(260, 840) + cavallo(210, 840, 1.15, coda2);
      var sp = P(t, A.qui - 0.2, 0.6);
      if (sp > 0 && sp < 1) for (var k = 0; k < 8; k++) { var a = k * Math.PI / 4, rr = lerp(10, 70, sp); s2 += '<circle cx="' + (210 - 55 + Math.cos(a) * rr) + '" cy="' + (840 - 190 + Math.sin(a) * rr) + '" r="' + 7 * (1 - sp) + '" fill="' + LUCE + '" stroke="' + C.ink + '" stroke-width="2"/>'; }
      o += G(s2, "", arr);
      o += popG(t, A.qui - 0.15, 640, 272, tag("LA CODA TORNA AL SUO POSTO", C.card, C.qd, 40, 20, -2), 0.4);
    }
    o += popF(t, A.dett + 0.1, 260, 110, tag("IL DETTAGLIO", C.card, C.acc, 54, 24, -3), 0.4, -2, A.milano - 0.3);
    o += QN.timbroSbatte(t, A.y1966 - 0.1, "", "", "1966", C.qd);
    return o;
  };

  // ---------- 5 · OGGI: il cantiere, il prestito europeo, il 2031 ----------
  QN.scene.oggi = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + SKY + '"/><rect y="820" width="' + CW + '" height="80" fill="#BDB4A2"/>';
    var cant = eo(P(t, A.lavori - 0.4, 0.6));
    var fac = eo(P(t, A.facciate - 0.2, 1.2));
    o += palazzo(t, 300, 300, 640, 530, 0, cant, fac);
    // la gru
    var gq = eo(P(t, A.y2026 - 0.2, 0.6));
    if (gq > 0) {
      var ang = Math.sin(t * 0.8) * 8;
      o += '<g opacity="' + gq + '"><rect x="830" y="' + lerp(820, 90, gq) + '" width="22" height="' + (730 * gq) + '" fill="#E0B23C" stroke="' + C.ink + '" stroke-width="3"/><g transform="translate(841,' + lerp(820, 90, gq) + ") rotate(" + ang + ')"><rect x="-420" y="-12" width="520" height="22" fill="#E0B23C" stroke="' + C.ink + '" stroke-width="3"/><line x1="-360" y1="10" x2="-360" y2="140" stroke="' + C.ink + '" stroke-width="3"/><rect x="-380" y="140" width="40" height="30" fill="' + C.qd + '"/></g></g>';
    }
    o += basamento(190, 840) + cavallo(140, 840, 0.95);
    // via l'amianto
    var aq = popT(t, A.amianto2 - 0.25, 0.35), av = 1 - P(t, A.fine - 0.3, 0.3);
    if (aq.o > 0 && av > 0) o += '<g opacity="' + aq.o * av + '" transform="translate(150,330) scale(' + aq.s * 0.6 + ')">' + cartelloAmianto(1) + '<path d="M -130 -130 L 130 110 M 130 -130 L -130 110" stroke="' + C.acc + '" stroke-width="18" stroke-linecap="round"/></g>';
    o += popF(t, A.prestito - 0.15, 390, 140, tag("PRESTITO EUROPEO: 90 MILIONI", C.card, "#2F5DA8", 42, 20, -2), 0.4, 0, A.via2 - 0.2);
    o += popF(t, A.facciate - 0.15, 390, 140, tag("FACCIATE E IMPIANTI NUOVI", C.card, C.qd, 42, 20, 2), 0.4, 0, A.fine - 0.3);
    o += popG(t, A.prevista - 0.15, 400, 140, tag("FINE PREVISTA ENTRO IL 2031", C.card, C.acc, 44, 20, -2), 0.4);
    return o;
  };

  // ---------- 6 · LA RISPOSTA: il palazzo rimesso a nuovo, il cavallo aspetta ----------
  QN.scene.risposta = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + SKY + '"/><rect y="820" width="' + CW + '" height="80" fill="#BDB4A2"/>';
    var nu = eo(P(t, A.nuovo - 0.3, 0.8)), luci = eo(P(t, A.torni - 0.3, 1.0));
    o += palazzo(t, 360, 300, 580, 530, luci, 1 - nu, 1);
    var hq = eo(P(t, A.cavallo4 - 0.3, 0.6));
    o += basamento(250, 840) + cavallo(200, 840, lerp(1.05, 1.18, hq));
    if (hq > 0) {
      var pul = 0.5 + 0.5 * Math.sin(t * 5);
      o += '<ellipse cx="300" cy="640" rx="' + (170 + pul * 8) + '" ry="' + (230 + pul * 8) + '" fill="none" stroke="' + LUCE + '" stroke-width="6" opacity="' + hq * (1 - P(t, A.chiusura - 0.4, 0.3)) * 0.8 + '"/>';
    }
    o += popF(t, A.risp - 0.2, 470, 130, QN.marchio(0, 0, 80, { anchor: "middle", maxW: 640 }), 0.4, -2, A.rimettere - 0.3);
    o += popF(t, A.rimettere - 0.15, 380, 140, tag("PER RIMETTERLO A NUOVO", C.card, C.qd, 44, 20, -2), 0.4, 0, A.resta - 0.3);
    o += popG(t, A.resta - 0.15, 400, 140, tag("IL CAVALLO RESTA AL SUO POSTO", C.card, C.acc, 42, 20, 2), 0.4);
    return o;
  };
})();
