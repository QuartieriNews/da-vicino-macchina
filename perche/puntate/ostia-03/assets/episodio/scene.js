/* ==========================================================================
   "Perché qui?" n.3 · OSTIA — la sinagoga di Ostia antica
   Cartolina 980 × 900 px, t = secondi del video.
   ========================================================================== */
(function () {
  "use strict";
  var C = QN.C, A = QN.A, CW = QN.CW, CH = QN.CH;
  var clamp = QN.clamp, lerp = QN.lerp, P = QN.P, eo = QN.eo, eio = QN.eio;
  var T = QN.T, G = QN.G, popT = QN.popT, popG = QN.popG, tag = QN.tag;

  QN.periodo = function (t) {
    if (t >= A.torniamo && t < A.dett) return { testo: "1961", colore: C.qd };
    if (t >= A.dett && t < A.anno1969 - 0.3) return { testo: "I SECOLO", colore: C.qd };
    if (t >= A.anno1969 - 0.3 && t < A.fino) return { testo: "1969", colore: C.qd };
    return { testo: "OGGI", colore: C.tree2 };
  };

  var SKY = "#DCE6EE", SABBIA = "#E3D2B0", MATTONE = "#C98E5E", MATTONE2 = "#A86F44", SEA = "#6F9CC2", ASF = "#8F8B86";

  function h(i) { var x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); }

  // rovine della sinagoga: base (x, y), scala s
  function rovine(x, y, s) {
    var r = '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')">';
    // muri bassi in laterizio
    r += '<path d="M -330 0 L -330 -70 L -250 -80 L -250 -40 L -120 -40 L -120 -90 L 120 -90 L 120 -50 L 250 -50 L 250 -75 L 330 -70 L 330 0 Z" fill="' + MATTONE + '" stroke="' + C.ink + '" stroke-width="4"/>';
    for (var k = 0; k < 12; k++) r += '<line x1="-330" y1="' + (-8 - k * 7) + '" x2="330" y2="' + (-8 - k * 7) + '" stroke="' + MATTONE2 + '" stroke-width="2" opacity=".55"/>';
    // l'abside (armadio della Torah) e le colonne
    r += '<path d="M -70 -90 L -70 -190 A 70 70 0 0 1 70 -190 L 70 -90 Z" fill="' + MATTONE + '" stroke="' + C.ink + '" stroke-width="4"/>';
    r += '<path d="M -44 -90 L -44 -180 A 44 44 0 0 1 44 -180 L 44 -90 Z" fill="#8A5A38" stroke="' + C.ink + '" stroke-width="3"/>';
    [-210, -160, 160, 210].forEach(function (cx, i) {
      var hh = [230, 260, 260, 220][i];
      r += '<rect x="' + (cx - 16) + '" y="' + (-hh) + '" width="32" height="' + hh + '" fill="#EDE6D6" stroke="' + C.ink + '" stroke-width="4"/>';
      for (var j = 0; j < 4; j++) r += '<line x1="' + (cx - 8 + j * 5) + '" y1="' + (-hh + 10) + '" x2="' + (cx - 8 + j * 5) + '" y2="-8" stroke="#CFC6B4" stroke-width="2"/>';
      r += '<rect x="' + (cx - 24) + '" y="' + (-hh - 16) + '" width="48" height="16" fill="#EDE6D6" stroke="' + C.ink + '" stroke-width="3"/>';
    });
    return r + '</g>';
  }
  function auto(x, y, s, col) { return QN.auto(x, y, s, col, 0); }
  function aereo(x, y, s) {
    return '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')"><path d="M -90 0 L 80 -6 Q 100 0 80 6 Z" fill="#F2F0EA" stroke="' + C.ink + '" stroke-width="3"/><path d="M -10 -2 L -40 -50 L -20 -50 L 30 -4 Z M -10 2 L -40 50 L -20 50 L 30 4 Z M -80 -2 L -95 -28 L -82 -28 L -66 -3 Z" fill="#C9D2DA" stroke="' + C.ink + '" stroke-width="3"/></g>';
  }
  function nave(x, y, s) {
    return '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')"><path d="M -110 0 Q 0 40 110 0 L 90 -30 L -90 -30 Z" fill="' + MATTONE2 + '" stroke="' + C.ink + '" stroke-width="4"/><line x1="0" y1="-30" x2="0" y2="-170" stroke="' + C.ink + '" stroke-width="5"/><path d="M -70 -160 Q 0 -120 70 -160 L 70 -60 Q 0 -90 -70 -60 Z" fill="#F4E9D2" stroke="' + C.ink + '" stroke-width="4"/></g>';
  }
  function anfora(x, y, s) {
    return '<g transform="translate(' + x + ',' + y + ') scale(' + s + ')"><path d="M -10 -60 L 10 -60 L 12 -48 Q 34 -30 26 10 Q 18 40 0 56 Q -18 40 -26 10 Q -34 -30 -12 -48 Z" fill="' + MATTONE + '" stroke="' + C.ink + '" stroke-width="3"/><path d="M -12 -48 Q -30 -48 -24 -28 M 12 -48 Q 30 -48 24 -28" fill="none" stroke="' + C.ink + '" stroke-width="3"/></g>';
  }

  // ---------- 1 · GANCIO ----------
  QN.scene.gancio = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + SKY + '"/><rect y="700" width="' + CW + '" height="200" fill="' + SABBIA + '"/>';
    o += aereo(lerp(-150, 1150, (t * 0.12) % 1), 360, 0.9);
    // la strada per l'aeroporto, in alto a destra dietro le rovine
    o += '<rect y="610" width="' + CW + '" height="60" fill="' + ASF + '"/><line x1="0" y1="640" x2="' + CW + '" y2="640" stroke="#FBF7EE" stroke-width="4" stroke-dasharray="40 30"/>';
    for (var i = 0; i < 3; i++) { var ph = (t * 0.2 + i * 0.33) % 1; o += auto(lerp(1060, -80, ph), 655, 0.8, ["#5B6B7A", "#7A4E4E", "#C9A14A"][i]); }
    o += rovine(490, 860, 0.95);
    var q = popT(t, A.sinagoga1 - 0.15, 0.4);
    if (q.o > 0) o += '<g opacity="' + q.o + '" transform="translate(860,500) scale(' + q.s + ')"><circle r="54" fill="' + C.card + '" stroke="' + C.acc + '" stroke-width="7"/>' + T(0, 24, "?", { size: 76, anchor: "middle", fill: C.acc }) + '</g>';
    var l1 = popT(t, -1, 0.35), l2 = popT(t, A.aeroporto1 - 0.3, 0.35), l3 = popT(t, A.sinagoga1 - 0.5, 0.4);
    var th = lerp(lerp(118, 200, eo(P(t, A.aeroporto1 - 0.35, 0.3))), 300, eo(P(t, A.sinagoga1 - 0.52, 0.3)));
    o += '<g transform="translate(40,40) rotate(-2)">' +
      '<rect width="900" height="' + th + '" rx="26" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5" opacity="' + l1.o + '"/>' +
      G(T(36, 88, "PERCHÉ A OSTIA", { size: 64 }), "", l1.o) +
      G(T(36, 172, "ACCANTO ALL'AUTOSTRADA", { size: 62 }), "", l2.o) +
      G(T(36, 268, 'una sinagoga così antica<tspan fill="' + C.acc + '">?</tspan>', { f: "Ser", size: 72, fill: C.q }), "", l3.o) + "</g>";
    return o;
  };

  // ---------- 2 · LUOGO: la mappa ----------
  QN.scene.luogo = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="#EEF0E2"/>';
    // mare di oggi (a sinistra) e costa antica tratteggiata
    o += '<path d="M 0 0 L 170 0 C 200 300 150 600 190 900 L 0 900 Z" fill="' + SEA + '" opacity=".8"/>';
    var ca = eo(P(t, A.mare1 - 0.4, 0.8));
    o += '<path d="M 470 0 C 500 300 450 600 500 900" fill="none" stroke="' + SEA + '" stroke-width="6" stroke-dasharray="18 12" opacity="' + ca + '"/>';
    o += popG(t, A.mare1 - 0.1, 380, 820, T(0, 0, "la costa antica", { f: "Ser", size: 36, anchor: "middle", fill: "#3D6A9C" }), 0.35);
    // il Tevere
    o += '<path d="M 980 330 C 820 340 720 380 640 330 C 560 280 520 240 470 250" fill="none" stroke="' + SEA + '" stroke-width="30"/>';
    // gli scavi
    var sc = popT(t, A.scavi1 - 0.2, 0.4);
    if (sc.o > 0) o += '<g opacity="' + sc.o + '"><rect x="520" y="380" width="330" height="250" rx="16" fill="' + SABBIA + '" stroke="' + C.ink + '" stroke-width="3"/>' + T(685, 520, "Ostia antica", { f: "Ser", size: 40, anchor: "middle", fill: C.qd }) + '</g>';
    // via Severiana lungo la costa antica
    var sv = eo(P(t, A.severiana - 0.4, 0.8));
    o += '<path d="M 505 120 C 520 300 490 600 520 880" fill="none" stroke="' + MATTONE2 + '" stroke-width="10" stroke-dasharray="' + 900 * sv + ' 900"/>';
    o += popG(t, A.severiana - 0.1, 650, 180, tag("VIA SEVERIANA", C.card, MATTONE2, 42, 18, -3), 0.35);
    var pin = popT(t, A.siamo + 0.4, 0.4);
    if (pin.o > 0) o += '<g opacity="' + pin.o + '" transform="translate(520,700) scale(' + pin.s + ')"><path d="M 0 0 C -40 -50 -40 -110 0 -110 C 40 -110 40 -50 0 0 Z" fill="' + C.acc + '" stroke="' + C.ink + '" stroke-width="4"/><circle cx="0" cy="-74" r="14" fill="' + C.card + '"/></g>';
    // la strada per Fiumicino
    var st = eo(P(t, A.fiumicino - 1.2, 1.0));
    if (st > 0) {
      o += '<path d="M 980 760 C 800 760 640 740 300 720" fill="none" stroke="' + ASF + '" stroke-width="34" stroke-dasharray="' + 800 * st + ' 900"/>';
      for (var i = 0; i < 3; i++) { var ph = (t * 0.25 + i / 3) % 1; if (st > 0.8) o += '<circle cx="' + lerp(960, 320, ph) + '" cy="' + lerp(760, 722, ph) + '" r="10" fill="' + ["#C9A14A", "#7A4E4E", "#FBF7EE"][i] + '" stroke="' + C.ink + '" stroke-width="2"/>'; }
    }
    o += popG(t, A.fiumicino - 0.1, 760, 850, '<g>' + tag("PER FIUMICINO", C.card, C.ink, 40, 18, 2) + aereo(190, -10, 0.45) + '</g>', 0.35);
    return o;
  };

  // ---------- 3 · 1961: la scoperta ----------
  QN.scene.storia = function (t) {
    var o = QN.sfondoEpoca(t);
    var k = popT(t, A.anno1961 - 0.25, 0.4), kf = 1 - P(t, A.autostrada - 0.2, 0.35);
    if (k.o > 0 && kf > 0) o += '<g opacity="' + k.o * kf + '" transform="translate(490,400) rotate(-4) scale(' + k.s + ')"><rect x="-250" y="-130" width="500" height="240" rx="26" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="6"/>' + T(0, 40, "1961", { size: 160, anchor: "middle", fill: C.qd, ls: 6 }) + '</g>';
    var b = P(t, A.autostrada - 0.3, 0.4);
    if (b > 0) {
      var s = '<rect y="560" width="' + CW + '" height="340" fill="#C8B892"/>';
      // la strada in costruzione
      var cs = eo(P(t, A.autostrada, 2.0));
      s += '<rect x="0" y="560" width="' + CW * cs + '" height="70" fill="#9A958C"/>';
      // ruspa
      var rx = lerp(-160, 330, eo(P(t, A.autostrada + 0.2, 2.4)));
      s += '<g transform="translate(' + rx + ',600)"><rect x="-90" y="-80" width="150" height="70" rx="8" fill="#E2B33C" stroke="' + C.ink + '" stroke-width="4"/><rect x="-60" y="-130" width="70" height="55" fill="#E2B33C" stroke="' + C.ink + '" stroke-width="4"/><circle cx="-60" cy="0" r="22" fill="' + C.ink + '"/><circle cx="40" cy="0" r="22" fill="' + C.ink + '"/><path d="M 60 -70 L 140 -110 L 170 -40 L 130 -30" fill="none" stroke="' + C.ink + '" stroke-width="8"/></g>';
      // i muri che spuntano dalla terra
      var mu = eo(P(t, A.muri - 0.4, 1.0));
      if (mu > 0) s += '<g opacity="' + mu + '"><clipPath id="o3terra"><rect x="0" y="0" width="' + CW + '" height="900"/></clipPath>' + rovine(680, lerp(1000, 900, mu), 0.7) + '</g>';
      o += '<g opacity="' + b + '">' + s + '</g>';
      var au = 1 - P(t, A.aprile - 0.35, 0.3);
      if (au > 0) o += '<g opacity="' + au + '">' + popG(t, A.autostrada - 0.1, 490, 160, tag("L'AUTOSTRADA PER L'AEROPORTO", C.card, C.ink, 42, 18, -2), 0.35) + '</g>';
      o += '<g opacity="' + (1 - P(t, A.anno1977 - 0.6, 0.3)) + '">' + popG(t, A.aprile - 0.15, 230, 130, tag("APRILE 1961", C.card, C.qd, 50, 22, -3), 0.35) + '</g>';
      var nc = popT(t, A.archeologa - 0.2, 0.4);
      if (nc.o > 0) o += '<g opacity="' + nc.o + '" transform="translate(560,250) rotate(2) scale(' + nc.s + ')"><rect x="-330" y="-80" width="660" height="150" rx="22" fill="#FBF7EE" stroke="' + C.ink + '" stroke-width="5"/>' + T(0, -10, "MARIA FLORIANI SQUARCIAPINO", { size: 40, anchor: "middle", ls: 1 }) + T(0, 42, "archeologa", { f: "Ser", size: 38, anchor: "middle", fill: C.qd }) + '</g>';
      o += popG(t, A.sinagoga2 - 0.2, 690, 420, tag("UNA SINAGOGA", C.card, C.q, 50, 22, 3), 0.35);
      o += popG(t, A.anno1977 - 0.4, 690, 530, T(0, 0, "scavi fino al 1977", { f: "Ser", size: 44, anchor: "middle", fill: C.qd }), 0.35);
    }
    return o;
  };

  // ---------- 4 · IL DETTAGLIO: la più antica d'Occidente, e Plozio Fortunato ----------
  QN.scene.dettaglio = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.card + '"/>' + QN.retino(CW, CH, 0.05);
    var a1 = 1 - P(t, A.primo - 0.4, 0.3);
    if (a1 > 0) o += '<g opacity="' + a1 + '">' + popG(t, A.dett + 0.05, 490, 450, tag("IL DETTAGLIO", C.card, C.acc, 64, 28, -4), 0.35) + '</g>';
    var cut = A.anno1969 - 0.4;
    var fa = P(t, A.primo - 0.4, 0.35) * (1 - P(t, cut, 0.35));
    if (fa > 0) {
      var a = rovine(490, 760, 0.9);
      a += popG(t, A.primo - 0.1, 490, 190, tag("I SECOLO DOPO CRISTO", C.card, C.qd, 50, 22, -3), 0.35);
      var oc = popT(t, A.occidente - 0.9, 0.4);
      if (oc.o > 0) a += '<g opacity="' + oc.o + '" transform="translate(490,330) rotate(2) scale(' + oc.s + ')"><rect x="-420" y="-55" width="840" height="100" rx="18" fill="#FBF7EE" stroke="' + C.ink + '" stroke-width="5"/>' + T(0, 15, "CONSIDERATA LA PIÙ ANTICA D'OCCIDENTE", { size: 40, anchor: "middle", ls: 1, fill: C.q }) + '</g>';
      o += '<g opacity="' + fa + '">' + a + '</g>';
    }
    var fb = P(t, cut, 0.35);
    if (fb > 0) {
      var b = "";
      var sl = popT(t, A.iscrizione - 0.3, 0.45);
      if (sl.o > 0) {
        b += '<g opacity="' + sl.o + '" transform="translate(490,520) rotate(-2) scale(' + sl.s + ')"><rect x="-380" y="-170" width="760" height="320" rx="10" fill="#E8E2D4" stroke="' + C.ink + '" stroke-width="6"/>';
        for (var i = 0; i < 9; i++) b += '<path d="M ' + (-370 + h(i) * 700) + ' ' + (-160 + h(i + 3) * 300) + ' l ' + (20 + h(i + 5) * 40) + ' ' + (10 + h(i + 7) * 20) + '" stroke="#BDB4A2" stroke-width="3" fill="none"/>';
        var pz = P(t, A.plozio - 0.3, 0.6);
        b += T(0, -60, "· · · PLOTIVS", { f: "Ser", size: 62, anchor: "middle", fill: "#6E5940", ls: 6 });
        b += '<g opacity="' + (0.35 + 0.65 * pz) + '">' + T(0, 20, "FORTVNATVS", { f: "Ser", size: 62, anchor: "middle", fill: pz > 0 ? C.q : "#6E5940", ls: 6 }) + '</g>';
        b += T(0, 100, "ARCHISYNAG · · ·", { f: "Ser", size: 52, anchor: "middle", fill: "#6E5940", ls: 5 }) + '</g>';
      }
      b += popG(t, A.anno1969 - 0.2, 260, 200, tag("1969", C.card, C.qd, 64, 26, -4), 0.35);
      b += popG(t, A.plozio - 0.1, 600, 790, tag("PLOZIO FORTUNATO, CAPO DELLA COMUNITÀ", C.card, C.ink, 34, 16, 2), 0.35);
      b += popG(t, A.plozio + 0.3, 600, 868, T(0, 0, "su una lapide da una necropoli vicina", { f: "Ser", size: 38, anchor: "middle", fill: C.qd }), 0.35);
      o += '<g opacity="' + fb + '">' + b + '</g>';
    }
    return o;
  };

  // ---------- 5 · OGGI: Arte in Memoria ----------
  QN.scene.oggi = function (t) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + SKY + '"/><rect y="700" width="' + CW + '" height="200" fill="' + SABBIA + '"/>';
    o += rovine(490, 860, 0.95);
    var ar = P(t, A.arte - 0.3, 0.8);
    if (ar > 0) {
      var cols = [C.acc, "#3D6A9C", ORO(), C.tree2];
      for (var i = 0; i < 4; i++) {
        var q = clamp(ar * 2 - i * 0.25);
        if (q <= 0) continue;
        var x = 230 + i * 175, y = 700 - h(i) * 60;
        o += '<g opacity="' + q + '" transform="translate(' + x + ',' + y + ') rotate(' + Math.sin(t + i) * 4 + ') scale(' + lerp(0.4, 1, eo(q)) + ')">' + [
          '<circle r="44" fill="' + cols[i] + '" stroke="' + C.ink + '" stroke-width="4"/>',
          '<rect x="-34" y="-60" width="68" height="120" fill="' + cols[i] + '" stroke="' + C.ink + '" stroke-width="4"/>',
          '<path d="M 0 -60 L 52 40 L -52 40 Z" fill="' + cols[i] + '" stroke="' + C.ink + '" stroke-width="4"/>',
          '<path d="M -50 0 Q 0 -70 50 0 Q 0 70 -50 0 Z" fill="' + cols[i] + '" stroke="' + C.ink + '" stroke-width="4"/>'][i] + '</g>';
      }
    }
    function ORO() { return "#D9A93A"; }
    o += popG(t, A.arte - 0.15, 490, 150, tag("ARTE IN MEMORIA", C.card, C.q, 56, 24, -3), 0.35);
    o += popG(t, A.fino + 0.9, 260, 290, tag("OGNI DUE ANNI", C.ink, C.card, 42, 18, 3), 0.35);
    o += popG(t, A.settembre - 0.6, 700, 290, T(0, 0, "fino al 27 settembre", { f: "Ser", size: 42, anchor: "middle", fill: C.qd }), 0.35);
    return o;
  };

  // ---------- 6 · RISPOSTA ----------
  QN.scene.risposta = function (t) {
    var o = '<rect width="490" height="430" fill="' + SKY + '"/><rect y="300" width="490" height="130" fill="' + SEA + '"/>';
    o += nave(200 + Math.sin(t * 0.8) * 20, 330, 0.75) + anfora(400, 390, 0.7) + anfora(445, 395, 0.6);
    o += '<rect x="490" width="490" height="430" fill="' + SKY + '"/><path d="M 490 320 L 980 320 L 980 430 L 490 430 Z" fill="' + SABBIA + '"/><path d="M 490 330 Q 560 300 600 330 L 600 430 L 490 430 Z" fill="' + SEA + '"/>';
    o += rovine(790, 400, 0.52);
    o += '<line x1="490" y1="0" x2="490" y2="430" stroke="' + C.ink + '" stroke-width="5"/>';
    o += '<rect y="430" width="' + CW + '" height="470" fill="' + C.card + '" opacity=".97"/><line x1="0" y1="430" x2="' + CW + '" y2="430" stroke="' + C.ink + '" stroke-width="5"/>';
    o += popG(t, A.risp - 0.05, 490, 545, QN.marchio(0, 0, 100, { anchor: "middle", maxW: 880 }), 0.35);
    o += popG(t, A.porto - 0.35, 490, 652, T(0, 0, "il porto di Roma", { f: "Ser", size: 68, fill: C.qd, anchor: "middle" }), 0.35);
    o += popG(t, A.ebraica - 0.4, 490, 755, T(0, 0, "UNA COMUNITÀ EBRAICA", { size: 60, anchor: "middle", ls: 2 }), 0.35);
    o += popG(t, A.mare2 - 0.45, 490, 852, T(0, 0, "vicino al mare", { f: "Ser", size: 66, fill: C.q, anchor: "middle" }), 0.35);
    return o;
  };
})();
