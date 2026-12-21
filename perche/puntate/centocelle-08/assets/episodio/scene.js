/* ==========================================================================
   "Perché Centocelle?" n.8 · CENTOCELLE — da dove viene il nome
   Cartolina 980 × 900 px, t = secondi del video.
   ========================================================================== */
(function () {
  "use strict";
  var C = QN.C, A = QN.A, CW = QN.CW, CH = QN.CH;
  var clamp = QN.clamp, lerp = QN.lerp, P = QN.P, eo = QN.eo, eio = QN.eio;
  var T = QN.T, G = QN.G, popT = QN.popT, popG = QN.popG, tag = QN.tag;
  function popF(t, a, cx, cy, inner, d, rot, fine) { var f = 1 - P(t, fine, 0.3); if (f <= 0) return ""; return '<g opacity="' + f + '">' + popG(t, a, cx, cy, inner, d, rot) + "</g>"; }

  QN.periodo = function (t) {
    if (t >= A.nome && t < A.ip1) return { testo: "LATINO", colore: C.qd };
    if (t >= A.ip1 && t < A.dett) return { testo: "IPOTESI 1", colore: C.qd };
    if (t >= A.dett && t < A.risp) return { testo: "OTTOCENTO", colore: C.qd };
    if (t >= A.risp && t < A.mist) return { testo: "IPOTESI 2", colore: C.qd };
    return { testo: "OGGI", colore: C.tree2 };
  };

  var SKY = "#DCE6EE", TUFO = "#C9A77E", TUFO2 = "#A8855C", ASF = "#8F8B86", MARC = "#BDB6AA";
  var CASE = ["#E8C9A0", "#D9A27A", "#EFE3C8", "#E2B98E"];
  var SEPIA = "#C8B08A", SEPIA2 = "#A88B62", SEPIA3 = "#8A6E48", ORO = "#D9B44A", ORO2 = "#A8842A";

  function h(i) { var x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); }

  // arcate dell'acquedotto (alzato), da x0, n archi; vis = quanti archi mostrare (anche frazionario)
  function arcate(x0, y, n, w, hh, col, col2, vis) {
    col = col || TUFO; col2 = col2 || TUFO2; vis = vis === undefined ? n : vis;
    var r = "", nv = Math.ceil(vis);
    if (nv <= 0) return "";
    r += '<rect x="' + x0 + '" y="' + (y - hh - 50) + '" width="' + w * Math.min(n, vis) + '" height="50" fill="' + col + '" stroke="' + C.ink + '" stroke-width="4"/>';
    for (var i = 0; i < Math.min(n, nv); i++) {
      var x = x0 + i * w, k = clamp(vis - i);
      var g = '<path d="M ' + x + ' ' + (y - hh) + ' L ' + (x + w) + ' ' + (y - hh) + ' L ' + (x + w) + ' ' + y + ' L ' + (x + w - w * 0.18) + ' ' + y + ' L ' + (x + w - w * 0.18) + ' ' + (y - hh * 0.55) + ' A ' + (w * 0.32) + ' ' + (w * 0.32) + ' 0 0 0 ' + (x + w * 0.18) + ' ' + (y - hh * 0.55) + ' L ' + (x + w * 0.18) + ' ' + y + ' L ' + x + ' ' + y + ' Z" fill="' + col + '" stroke="' + C.ink + '" stroke-width="4"/>';
      for (var j = 0; j < 4; j++) g += '<line x1="' + x + '" y1="' + (y - hh + 20 + j * 18) + '" x2="' + (x + w) + '" y2="' + (y - hh + 20 + j * 18) + '" stroke="' + col2 + '" stroke-width="2" opacity=".5"/>';
      r += '<g opacity="' + k + '" transform="translate(0,' + (1 - eo(k)) * 30 + ')">' + g + "</g>";
    }
    return r;
  }
  // la luce di un arco (stessa forma dell'apertura)
  function luce(x, y, w, hh, fill) {
    return '<path d="M ' + (x + w * 0.18) + ' ' + y + ' L ' + (x + w * 0.18) + ' ' + (y - hh * 0.55) + ' A ' + (w * 0.32) + ' ' + (w * 0.32) + ' 0 0 1 ' + (x + w * 0.82) + ' ' + (y - hh * 0.55) + ' L ' + (x + w * 0.82) + ' ' + y + ' Z" fill="' + fill + '" stroke="' + C.ink + '" stroke-width="4"/>';
  }
  function palazzina(x, y, w, hh, col, k) {
    var r = '<rect x="' + x + '" y="' + (y - hh) + '" width="' + w + '" height="' + hh + '" fill="' + col + '" stroke="' + C.ink + '" stroke-width="4"/>';
    r += '<rect x="' + (x - 6) + '" y="' + (y - hh - 10) + '" width="' + (w + 12) + '" height="12" fill="' + C.ink + '" opacity=".75"/>';
    for (var fy = y - hh + 30; fy < y - 60; fy += 62) {
      for (var fx = x + 22; fx < x + w - 40; fx += 52) {
        var acc = h(fx * 0.7 + fy + k) > 0.7;
        r += '<rect x="' + fx + '" y="' + fy + '" width="30" height="38" rx="3" fill="' + (acc ? "#F4D98A" : "#8FA6B6") + '" stroke="' + C.ink + '" stroke-width="3"/>';
      }
      r += '<line x1="' + (x + 10) + '" y1="' + (fy + 46) + '" x2="' + (x + w - 10) + '" y2="' + (fy + 46) + '" stroke="' + C.ink + '" stroke-width="3" opacity=".35"/>';
    }
    return r;
  }
  // via dei Pioppi: case dietro, marciapiede, strada
  function via(t, traffico) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + SKY + '"/>';
    o += palazzina(-20, 760, 240, 430, CASE[0], 1) + palazzina(230, 760, 200, 350, CASE[1], 2) + palazzina(560, 760, 210, 390, CASE[2], 3) + palazzina(780, 760, 220, 450, CASE[3], 4);
    o += '<rect y="760" width="' + CW + '" height="24" fill="' + MARC + '" stroke="' + C.ink + '" stroke-width="3"/><rect y="784" width="' + CW + '" height="116" fill="' + ASF + '"/>';
    o += '<line x1="0" y1="842" x2="' + CW + '" y2="842" stroke="' + C.line + '" stroke-width="5" stroke-dasharray="40 30"/>';
    if (traffico > 0) {
      var cols = ["#5B6B7A", "#7A4E4E", "#C9A14A", "#4A6B4A"];
      for (var i = 0; i < 3; i++) { var ph = (t * 0.1 + i * 0.34) % 1; o += '<g opacity="' + traffico + '">' + QN.auto(lerp(-90, 1070, ph), 880, 0.95, cols[i], 0) + "</g>"; }
    }
    return o;
  }
  function targa(testo, size) {
    var wd = testo.length * size * 0.56 + 60;
    return '<rect x="' + -wd / 2 + '" y="' + -size * 1.05 + '" width="' + wd + '" height="' + size * 1.6 + '" rx="8" fill="#F1EDE4" stroke="' + C.ink + '" stroke-width="5"/>' +
      '<rect x="' + (-wd / 2 + 10) + '" y="' + (-size * 1.05 + 10) + '" width="' + (wd - 20) + '" height="' + (size * 1.6 - 20) + '" rx="4" fill="none" stroke="' + C.ink + '" stroke-width="2" opacity=".5"/>' +
      T(0, size * 0.3, testo, { size: size, fill: C.ink, anchor: "middle", weight: 500, ls: 3 });
  }

  // ---------- 1 · GANCIO ----------
  QN.scene.gancio = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.lawn + '"/>';
    var l1 = popT(t, -1, 0.35), l2 = popT(t, A.chiama1 - 0.15, 0.35), l3 = popT(t, A.cc1 - 0.1, 0.4);
    var th = lerp(lerp(118, 200, eo(P(t, A.chiama1 - 0.2, 0.3))), 300, eo(P(t, A.cc1 - 0.12, 0.3)));
    o += '<g transform="translate(40,40) rotate(-2)">' +
      '<rect width="900" height="' + th + '" rx="26" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5" opacity="' + l1.o + '"/>' +
      G(T(36, 88, "PERCHÉ IL QUARTIERE", { size: 66 }), "", l1.o) +
      G(T(36, 172, "SI CHIAMA", { size: 66 }), "", l2.o) +
      G(T(36, 272, 'Centocelle<tspan fill="' + C.acc + '">?</tspan>', { f: "Ser", size: 84, fill: C.q }), "", l3.o) + "</g>";
    o += popG(t, 0.2, 460, 600, targa("CENTOCELLE", 92), 0.45, 2);
    o += popG(t, A.cc1 + 0.1, 830, 520, T(0, 80, "?", { size: 260, fill: C.acc, anchor: "middle", stroke: C.card, sw: 10 }), 0.4, 12);
    return o;
  };

  // ---------- 2 · LUOGO: via dei Pioppi e le arcate ----------
  QN.scene.luogo = function (t) {
    var o = via(t, 1);
    var vis = 8 * eo(P(t, A.archi1 - 0.3, 1.1));
    var salto = Math.sin(clamp((t - A.piedi + 0.1) / 0.5) * Math.PI) * 14;
    o += '<g transform="translate(0,' + -salto + ')">' + arcate(36, 760, 8, 114, 300, TUFO, TUFO2, vis) + "</g>";
    o += popF(t, A.pioppi - 0.25, 270, 120, targa("VIA DEI PIOPPI", 52), 0.4, -2, A.tratto - 0.2);
    o += popF(t, A.alessandrino - 0.25, 490, 250, tag("ACQUEDOTTO ALESSANDRINO", C.card, TUFO2, 40, 18, -2), 0.4, 0, A.piedi + 0.6);
    // il tratto più lungo: freccia di misura sopra le arcate
    var m = eo(P(t, A.tratto - 0.2, 0.7));
    if (m > 0) {
      var x1 = lerp(490, 40, m), x2 = lerp(490, 940, m);
      o += '<g><line x1="' + x1 + '" y1="365" x2="' + x2 + '" y2="365" stroke="' + C.acc + '" stroke-width="8"/>' +
        '<path d="M ' + x1 + ' 365 l 24 -16 l 0 32 Z" fill="' + C.acc + '"/><path d="M ' + x2 + ' 365 l -24 -16 l 0 32 Z" fill="' + C.acc + '"/></g>';
    }
    o += popG(t, A.tratto + 0.1, 490, 120, tag("IL TRATTO PIÙ LUNGO", C.card, C.acc, 52, 24, -3), 0.4);
    o += popG(t, A.piedi - 0.15, 490, 845, tag("ANCORA IN PIEDI", C.card, C.tree2, 46, 22, 2), 0.4);
    return o;
  };

  // ---------- 3 · IL NOME: centum cellae ----------
  QN.scene.nome = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="#F3ECDD"/>';
    // lapide in latino
    var k = popT(t, A.latino - 0.15, 0.45), su = eo(P(t, A.ipotesi1 - 0.2, 0.5));
    if (k.o > 0) {
      var ly = lerp(210, 150, su), ls = lerp(1, 0.78, su);
      o += '<g opacity="' + k.o + '" transform="translate(490,' + ly + ') scale(' + k.s * ls + ')"><rect x="-400" y="-130" width="800" height="250" rx="10" fill="#E4DED3" stroke="' + C.ink + '" stroke-width="6"/>' +
        '<rect x="-384" y="-114" width="768" height="218" rx="6" fill="none" stroke="#B9B1A3" stroke-width="4"/>' +
        T(0, -40, "LATINO", { f: "Int", size: 34, weight: 800, fill: "#8C8374", anchor: "middle", ls: 6 }) +
        G(T(0, 70, "CENTVM CELLAE", { size: 104, fill: C.ink, anchor: "middle", weight: 500, ls: 8 }), "", clamp(P(t, A.centum - 0.2, 0.4) * 1.5)) + "</g>";
    }
    // cento celle → cento stanze
    var fq = 1 - P(t, A.cosa - 0.2, 0.3);
    o += G(popG(t, A.cento1 - 0.2, 490, 440, T(0, 0, 'cento celle <tspan fill="' + C.acc + '">=</tspan> cento stanze', { f: "Ser", size: 62, fill: C.q, anchor: "middle" }), 0.4), "", fq);
    // cento stanzette in griglia
    var g = P(t, A.stanze1 - 0.3, 1.2), dim = lerp(1, 0.35, P(t, A.cosa - 0.2, 0.3)) * (1 - P(t, A.ipotesi1 - 0.2, 0.35) * 0.7);
    if (g > 0) {
      var s = "";
      for (var i = 0; i < 100; i++) {
        var c = i % 20, r = Math.floor(i / 20), q = clamp(g * 100 - i * 0.95);
        if (q <= 0) continue;
        var x = 52 + c * 44, y = 520 + r * 46;
        s += '<g opacity="' + q + '"><rect x="' + x + '" y="' + y + '" width="38" height="40" rx="4" fill="' + (h(i) > 0.5 ? "#E7D3B1" : "#DCC39A") + '" stroke="' + C.ink + '" stroke-width="3"/><rect x="' + (x + 13) + '" y="' + (y + 18) + '" width="12" height="22" rx="2" fill="' + C.qd + '"/></g>';
      }
      o += '<g opacity="' + dim + '">' + s + "</g>";
    }
    o += popF(t, A.ambienti - 0.2, 490, 820, tag("CENTO AMBIENTI", C.card, C.qd, 46, 22, -2), 0.4, -3, A.cosa - 0.2);
    // ma di cosa?
    o += popF(t, A.cosa - 0.15, 490, 700, T(0, 90, "?", { size: 300, fill: C.acc, anchor: "middle", stroke: C.card, sw: 12 }), 0.4, -6, A.ipotesi1 - 0.2);
    // le ipotesi sono due
    o += popG(t, A.ipotesi1 - 0.1, 285, 560, '<circle r="150" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="6"/>' + T(0, -22, "IPOTESI", { f: "Int", size: 36, weight: 800, fill: C.q, anchor: "middle", ls: 3 }) + T(0, 108, "1", { size: 110, fill: C.qd, anchor: "middle" }) + T(0, -72, "?", { size: 60, fill: C.acc, anchor: "middle" }), 0.45, -4);
    o += popG(t, A.due - 0.1, 695, 560, '<circle r="150" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="6"/>' + T(0, -22, "IPOTESI", { f: "Int", size: 36, weight: 800, fill: C.q, anchor: "middle", ls: 3 }) + T(0, 108, "2", { size: 110, fill: C.qd, anchor: "middle" }) + T(0, -72, "?", { size: 60, fill: C.acc, anchor: "middle" }), 0.45, 4);
    return o;
  };

  // ---------- 4 · IPOTESI 1: la cittadella militare ----------
  function soldato(x, y) {
    return '<g transform="translate(' + x + ',' + y + ')"><rect x="-13" y="-6" width="26" height="40" rx="5" fill="#B5402F" stroke="' + C.ink + '" stroke-width="3"/>' +
      '<circle cy="-18" r="13" fill="#E8C3A0" stroke="' + C.ink + '" stroke-width="3"/><path d="M -15 -20 A 15 15 0 0 1 15 -20 Z" fill="' + ORO + '" stroke="' + C.ink + '" stroke-width="3"/>' +
      '<rect x="-3" y="-44" width="6" height="12" fill="' + C.acc + '"/><ellipse cx="16" cy="12" rx="9" ry="17" fill="' + C.qd + '" stroke="' + C.ink + '" stroke-width="3"/></g>';
  }
  function merli(x, y, w) { var r = ""; for (var mx = x; mx < x + w - 10; mx += 36) r += '<rect x="' + mx + '" y="' + (y - 22) + '" width="22" height="24" fill="#D9C39C" stroke="' + C.ink + '" stroke-width="3"/>'; return r; }
  QN.scene.prima = function (t) {
    var o = QN.sfondoEpoca(t);
    o += '<rect y="800" width="' + CW + '" height="100" fill="' + C.past2 + '"/>';
    var f = popT(t, A.ip1 + 0.1, 0.5);
    if (f.o > 0) {
      var fo = merli(90, 560, 800) + '<rect x="90" y="560" width="800" height="240" fill="#D9C39C" stroke="' + C.ink + '" stroke-width="5"/>';
      fo += merli(50, 480, 140) + '<rect x="50" y="480" width="140" height="320" fill="#CDB68C" stroke="' + C.ink + '" stroke-width="5"/>';
      fo += merli(790, 480, 140) + '<rect x="790" y="480" width="140" height="320" fill="#CDB68C" stroke="' + C.ink + '" stroke-width="5"/>';
      fo += '<path d="M 445 800 L 445 720 A 45 45 0 0 1 535 720 L 535 800 Z" fill="' + C.ink + '" opacity=".8"/>';
      // spaccato: le stanze dei soldati
      var sp = eo(P(t, A.cittadella - 0.1, 0.6));
      if (sp > 0) {
        for (var i = 0; i < 6; i++) {
          var rx = 210 + i * 98 + (i >= 3 ? 30 : 0) - (i >= 3 ? 0 : 30), q = clamp(sp * 6 - i);
          fo += '<g opacity="' + q + '"><rect x="' + rx + '" y="595" width="84" height="104" fill="#8F7650" stroke="' + C.ink + '" stroke-width="4"/><rect x="' + (rx + 6) + '" y="601" width="72" height="92" fill="#B89B6E"/></g>';
          var sq = popT(t, A.soldati - 0.35 + i * 0.12, 0.35);
          if (sq.o > 0) fo += '<g opacity="' + sq.o + '" transform="translate(' + (rx + 42) + ',655) scale(' + sq.s + ')">' + soldato(0, 0) + "</g>";
        }
      }
      o += '<g opacity="' + f.o + '" transform="translate(490,800) scale(' + lerp(0.6, 1, eo(clamp(f.o))) + ') translate(-490,-800)">' + fo + "</g>";
    }
    o += popG(t, A.ip1 + 0.05, 190, 90, tag("IPOTESI 1", C.card, C.qd, 52, 24, -3), 0.4);
    o += popF(t, A.cittadella - 0.2, 400, 230, tag("UNA CITTADELLA MILITARE", C.card, C.acc, 44, 20, -2), 0.4, 0, A.dice - 0.25);
    o += popG(t, A.dice - 0.15, 280, 250, '<path d="M -200 -60 h 400 a 20 20 0 0 1 20 20 v 80 a 20 20 0 0 1 -20 20 h -260 l -50 50 l 10 -50 h -100 a 20 20 0 0 1 -20 -20 v -80 a 20 20 0 0 1 20 -20 Z" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5"/>' + T(0, 18, "c'è chi dice…", { f: "Ser", size: 56, fill: C.ink, anchor: "middle" }), 0.4, -2);
    // la moneta di Costantino
    var mo = popT(t, A.costantino - 0.3, 0.45);
    if (mo.o > 0) {
      var cn = '<circle r="108" fill="' + ORO + '" stroke="' + C.ink + '" stroke-width="5"/><circle r="90" fill="none" stroke="' + ORO2 + '" stroke-width="4" stroke-dasharray="6 6"/>';
      for (var a = 0; a < 8; a++) {
        [130 + a * 15, -50 + a * 15].forEach(function (deg) {
          var an = deg * Math.PI / 180, lx = Math.cos(an) * 66, ly = -Math.sin(an) * 66;
          cn += '<ellipse cx="' + lx + '" cy="' + ly + '" rx="12" ry="6" fill="' + ORO2 + '" transform="rotate(' + (90 - deg) + ' ' + lx + ' ' + ly + ')"/>';
        });
      }
      cn += T(0, 18, "IMP", { size: 54, fill: "#6E5A1E", anchor: "middle", ls: 4 });
      o += '<g opacity="' + mo.o + '" transform="translate(700,320) rotate(' + lerp(-40, 8, eo(P(t, A.costantino - 0.3, 0.6))) + ') scale(' + mo.s + ')">' + cn + "</g>";
    }
    o += popG(t, A.costantino - 0.05, 700, 455, tag("COSTANTINO", C.card, C.qd, 46, 20, 3), 0.4);
    return o;
  };

  // ---------- 5 · IL DETTAGLIO: la foto di Parker ----------
  function macchina(t) {
    var r = '<g stroke="' + C.ink + '" stroke-width="7" stroke-linecap="round"><line x1="190" y1="560" x2="120" y2="790"/><line x1="190" y1="560" x2="262" y2="790"/><line x1="190" y1="560" x2="196" y2="800"/></g>';
    r += '<path d="M 96 440 L 156 420 L 166 600 L 104 610 Z" fill="' + C.ink + '"/>';
    r += '<rect x="120" y="470" width="110" height="96" rx="6" fill="#8A5A3A" stroke="' + C.ink + '" stroke-width="5"/>';
    r += '<path d="M 230 478 L 290 496 L 290 540 L 230 558 Z" fill="#3B2F2A" stroke="' + C.ink + '" stroke-width="4"/>';
    for (var i = 0; i < 4; i++) r += '<line x1="' + (240 + i * 13) + '" y1="' + (482 + i * 4) + '" x2="' + (240 + i * 13) + '" y2="' + (554 - i * 4) + '" stroke="#6A5A50" stroke-width="3"/>';
    r += '<rect x="290" y="500" width="30" height="36" rx="4" fill="' + ORO + '" stroke="' + C.ink + '" stroke-width="4"/>';
    var fl = P(t, A.fotografo - 0.05, 0.15) * (1 - P(t, A.fotografo + 0.15, 0.5));
    if (fl > 0) {
      var st = "";
      for (var k = 0; k < 12; k++) { var an = k * Math.PI / 6, rr = k % 2 ? 40 : 95; st += (k ? " L " : "M ") + (335 + Math.cos(an) * rr) + " " + (518 + Math.sin(an) * rr); }
      r += '<path d="' + st + ' Z" fill="#FFF8DC" stroke="' + C.ink + '" stroke-width="3" opacity="' + fl + '"/>';
    }
    return r;
  }
  QN.scene.dettaglio = function (t) {
    var o = QN.sfondoEpoca(t);
    o += '<rect y="800" width="' + CW + '" height="100" fill="' + C.past2 + '"/>';
    o += popF(t, A.dett + 0.1, 250, 100, tag("IL DETTAGLIO", C.card, C.acc, 54, 24, -3), 0.4, -2, A.archeologo - 0.2);
    var cam = popT(t, A.dett + 0.4, 0.45);
    if (cam.o > 0) o += '<g opacity="' + cam.o + '" transform="translate(190,800) scale(' + cam.s + ') translate(-190,-800)">' + macchina(t) + "</g>";
    o += popF(t, A.archeologo - 0.15, 250, 330, tag("JOHN HENRY PARKER", C.card, C.qd, 40, 18, -2), 0.4, -1, A.cc - 0.3);
    o += popF(t, A.archeologo + 0.35, 250, 400, T(0, 0, "archeologo inglese", { f: "Ser", size: 44, fill: C.qd, anchor: "middle" }), 0.4, 0, A.cc - 0.3);
    // la foto
    var ph = popT(t, A.fotografo + 0.15, 0.5);
    if (ph.o > 0) {
      var sv = clamp(P(t, A.fotografo + 0.2, 1.2) * 1.0);
      var f = '<rect x="-235" y="-215" width="470" height="430" rx="6" fill="#F4EEDF" stroke="' + C.ink + '" stroke-width="5"/>';
      f += '<rect x="-210" y="-190" width="420" height="290" fill="' + SEPIA + '"/>';
      f += '<g opacity="' + lerp(0.15, 1, sv) + '"><rect x="-210" y="40" width="420" height="60" fill="' + SEPIA2 + '"/>' + arcate(-205, 60, 4, 103, 175, SEPIA2, SEPIA3) + "</g>";
      f += '<rect x="-210" y="-190" width="420" height="290" fill="none" stroke="' + SEPIA3 + '" stroke-width="3"/>';
      var sc = eo(P(t, A.scrisse - 0.1, 1.3));
      f += '<clipPath id="c8mano"><rect x="-220" y="105" width="' + 440 * sc + '" height="100"/></clipPath><g clip-path="url(#c8mano)">' + T(0, 168, "at Cento Celle", { f: "Ser", size: 54, fill: "#3A2E22", anchor: "middle" }) + "</g>";
      o += '<g opacity="' + ph.o + '" transform="translate(690,450) rotate(-3) scale(' + ph.s + ')">' + f + "</g>";
    }
    o += popG(t, A.cc - 0.15, 690, 760, tag("«A CENTO CELLE»", C.card, C.acc, 50, 22, 3), 0.4);
    return o;
  };

  // ---------- 6 · IPOTESI 2: le celle sono gli archi ----------
  QN.scene.risposta = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + SKY + '"/>';
    o += '<rect y="780" width="' + CW + '" height="120" fill="' + C.lawn + '"/>';
    var X0 = 36, W = 114, Y = 780, HH = 300;
    o += arcate(X0, Y, 8, W, HH, TUFO, TUFO2);
    // le luci diventano stanze, una dopo l'altra
    for (var i = 0; i < 8; i++) {
      var q = popT(t, A.uno - 0.15 + i * 0.2, 0.35);
      if (q.o <= 0) continue;
      var x = X0 + i * W;
      var st = '<g opacity="' + q.o + '">' + luce(x, Y, W, HH, C.ql);
      var sr = P(t, A.stanze2 - 0.25 + i * 0.06, 0.35);
      if (sr > 0) st += '<g opacity="' + sr + '"><rect x="' + (x + W * 0.38) + '" y="' + (Y - 70) + '" width="' + W * 0.24 + '" height="70" rx="3" fill="' + C.qd + '"/><rect x="' + (x + W * 0.36) + '" y="' + (Y - 150) + '" width="' + W * 0.28 + '" height="34" rx="3" fill="#F4D98A" stroke="' + C.ink + '" stroke-width="3"/></g>';
      st += "</g>";
      o += st + '<g opacity="' + q.o + '" transform="translate(' + (x + W / 2) + ',' + (Y - HH * 0.55 - 24) + ') scale(' + q.s + ')"><circle r="27" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="4"/>' + T(0, 12, String(i + 1), { size: 36, anchor: "middle", fill: C.qd }) + "</g>";
    }
    o += popF(t, A.perche2 - 0.2, 470, 120, QN.marchio(0, 0, 80, { anchor: "middle", maxW: 660 }), 0.4, -2, A.celle2 - 0.25);
    o += popG(t, A.secondo - 0.05, 190, 250, tag("IPOTESI 2", C.card, C.qd, 52, 24, -3), 0.4);
    o += popF(t, A.solida - 0.2, 590, 280, tag("LA PIÙ SOLIDA", C.card, C.tree2, 46, 22, 3), 0.4, 0, A.celle2 - 0.25);
    o += popG(t, A.archi3 - 0.15, 560, 120, tag("CELLE = ARCHI", C.card, C.acc, 58, 26, -2), 0.4);
    o += popG(t, A.stanze2 - 0.2, 490, 845, tag("COME STANZE IN FILA", C.card, C.qd, 44, 22, 2), 0.4);
    return o;
  };

  // ---------- 7 · IL MISTERO ----------
  QN.scene.mistero = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.card + '"/>';
    o += '<g opacity=".28">' + arcate(36, 900, 8, 114, 240, TUFO, TUFO2) + "</g>";
    o += popG(t, A.prova - 0.15, 470, 190, T(0, 0, "UNA PROVA SICURA", { size: 80, anchor: "middle" }), 0.4, -2);
    var k = popT(t, A.nonce - 0.1, 0.35);
    if (k.o > 0) {
      var s = lerp(1.8, 1, eo(P(t, A.nonce - 0.1, 0.3)));
      o += '<g opacity="' + k.o + '" transform="translate(650,330) rotate(-8) scale(' + s + ')"><rect x="-150" y="-58" width="300" height="104" rx="12" fill="none" stroke="' + C.acc + '" stroke-width="9"/>' + T(0, 24, "NON C'È", { size: 72, anchor: "middle", fill: C.acc, ls: 4 }) + "</g>";
    }
    var lp = popT(t, A.mistero - 0.45, 0.5);
    if (lp.o > 0) {
      var sw = Math.sin(Math.max(0, t - A.mistero) * 2.2) * 6;
      o += '<g opacity="' + lp.o + '" transform="translate(580,560) rotate(' + sw + ') scale(' + lp.s + ')"><line x1="95" y1="95" x2="200" y2="200" stroke="' + C.ink + '" stroke-width="34" stroke-linecap="round"/><line x1="95" y1="95" x2="200" y2="200" stroke="#8A5A3A" stroke-width="22" stroke-linecap="round"/>' +
        '<circle r="135" fill="#E8F0F4" stroke="' + C.ink + '" stroke-width="16"/>' + T(0, 62, "?", { size: 180, anchor: "middle", fill: C.acc }) + "</g>";
    }
    o += popG(t, A.mistero - 0.1, 320, 850, T(0, 0, "un piccolo mistero", { f: "Ser", size: 62, fill: C.q, anchor: "middle", stroke: C.card, sw: 10 }), 0.4, -2);
    return o;
  };
})();
