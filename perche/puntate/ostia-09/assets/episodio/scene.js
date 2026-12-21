/* ==========================================================================
   "Perché il Kursaal?" n.9 · OSTIA — il Kursaal chiuso e il suo trampolino
   Cartolina 980 × 900 px, t = secondi del video.
   ========================================================================== */
(function () {
  "use strict";
  var C = QN.C, A = QN.A, CW = QN.CW, CH = QN.CH;
  var clamp = QN.clamp, lerp = QN.lerp, P = QN.P, eo = QN.eo, eio = QN.eio;
  var T = QN.T, G = QN.G, popT = QN.popT, popG = QN.popG, tag = QN.tag;
  function popF(t, a, cx, cy, inner, d, rot, fine) { var f = 1 - P(t, fine, 0.3); if (f <= 0) return ""; return '<g opacity="' + f + '">' + popG(t, a, cx, cy, inner, d, rot) + "</g>"; }

  QN.periodo = function (t) {
    if (t >= A.y1950 - 0.3 && t < A.dett) return { testo: "1950", colore: C.qd };
    if (t >= A.dett && t < A.oggi) return { testo: "30 ANNI FA", colore: C.qd };
    if (t >= A.y2023 - 0.3 && t < A.risp) return { testo: "DAL 2023", colore: C.qd };
    return { testo: "OGGI", colore: C.tree2 };
  };

  var SKY = "#DCE6EE", MARE = "#7FB3D1", MARE2 = "#5E97BE", SABBIA = "#EADBB6", CEM = "#D9D3C7", CEM2 = "#B9B1A2", PISC = "#9ED3E6", KROSSO = "#C8423A";

  // fondo: cielo, mare (linea superiore yM), spiaggia
  function fondo(t, yM) {
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + SKY + '"/>';
    o += '<rect y="' + yM + '" width="' + CW + '" height="' + (CH - yM) + '" fill="' + MARE + '"/>';
    for (var i = 0; i < 4; i++) { var y = yM + 18 + i * 22, dx = Math.sin(t * 1.5 + i) * 14; o += '<path d="M ' + (-20 + dx) + " " + y + " q 40 -10 80 0 t 80 0 t 80 0 t 80 0 t 80 0 t 80 0 t 80 0 t 80 0 t 80 0 t 80 0 t 80 0 t 80 0 t 80 0" + '" fill="none" stroke="#FFFFFF" stroke-width="3" opacity=".45"/>'; }
    return o;
  }
  function spiaggia(yS) { return '<path d="M 0 ' + yS + " Q 490 " + (yS - 16) + " 980 " + yS + ' L 980 900 L 0 900 Z" fill="' + SABBIA + '"/>'; }
  // il trampolino: origine alla base, alto circa 520 a k = 1
  function trampolino(x, y, k, opt) {
    opt = opt || {};
    var cem = opt.vecchio ? "#A79F90" : CEM;
    var o = '<g transform="translate(' + x + "," + y + ") scale(" + k + ')">';
    o += '<path d="M -48 0 L -16 -430 L 16 -430 L 48 0 Z" fill="' + cem + '" stroke="' + C.ink + '" stroke-width="5" stroke-linejoin="round"/>';
    o += '<line x1="0" y1="-20" x2="0" y2="-420" stroke="' + CEM2 + '" stroke-width="6"/>';
    // scaletta
    for (var r = 0; r < 14; r++) o += '<line x1="' + (-54 + r * 1.1) + '" y1="' + (-20 - r * 28) + '" x2="' + (-34 + r * 1.3) + '" y2="' + (-20 - r * 28) + '" stroke="' + C.ink + '" stroke-width="3"/>';
    o += '<line x1="-56" y1="0" x2="-38" y2="-400" stroke="' + C.ink + '" stroke-width="3"/>';
    // le piattaforme verso la piscina
    var pl = [[-150, 150], [-270, 120], [-380, 95]];
    for (var i = 0; i < pl.length; i++) {
      o += '<rect x="10" y="' + pl[i][0] + '" width="' + pl[i][1] + '" height="14" fill="' + cem + '" stroke="' + C.ink + '" stroke-width="4"/>';
      o += '<path d="M 16 ' + (pl[i][0] - 2) + " L 16 " + (pl[i][0] - 26) + " L " + (pl[i][1] - 30) + " " + (pl[i][0] - 26) + '" fill="none" stroke="' + C.ink + '" stroke-width="3"/>';
    }
    // la K in cima
    var kl = opt.luce || 0;
    o += '<rect x="-58" y="-540" width="116" height="112" rx="8" fill="' + (kl > 0 ? "#FFF4C8" : "#F4F1EA") + '" stroke="' + C.ink + '" stroke-width="5"/>';
    if (kl > 0) o += '<rect x="-74" y="-556" width="148" height="144" rx="16" fill="#F2D27A" opacity="' + 0.35 * kl + '"/>';
    o += T(0, -448, "K", { size: 104, anchor: "middle", fill: KROSSO, weight: 700 });
    if (opt.crepe) o += '<path d="M -30 -120 l 12 18 l -8 20 l 14 22 M 20 -300 l -10 16 l 8 18" fill="none" stroke="' + C.ink + '" stroke-width="3" opacity="' + opt.crepe + '"/>';
    return o + "</g>";
  }
  function piscina(x, y, w) { var o = '<rect x="' + x + '" y="' + y + '" width="' + w + '" height="56" rx="6" fill="' + PISC + '" stroke="' + C.ink + '" stroke-width="4"/>'; for (var i = 1; i < 6; i++) o += '<line x1="' + (x + i * w / 6) + '" y1="' + (y + 6) + '" x2="' + (x + i * w / 6) + '" y2="' + (y + 50) + '" stroke="#FFFFFF" stroke-width="2" opacity=".6"/>'; return o; }
  function cabina(x, y, col, rot, op) {
    if (op <= 0) return "";
    var o = '<g opacity="' + op + '" transform="translate(' + x + "," + y + ") rotate(" + rot + ')"><rect x="-26" y="-70" width="52" height="70" fill="#FBF7EE" stroke="' + C.ink + '" stroke-width="3"/>';
    for (var s = 0; s < 3; s++) o += '<rect x="' + (-26 + s * 18) + '" y="-70" width="9" height="70" fill="' + col + '"/>';
    return o + '<path d="M -32 -70 L 0 -92 L 32 -70 Z" fill="' + col + '" stroke="' + C.ink + '" stroke-width="3"/></g>';
  }
  function cancello(t, chiuso) {
    if (chiuso <= 0) return "";
    var w = 430 * chiuso, o = "";
    var anta = function (x0, dir) {
      var g = '<rect x="' + x0 + '" y="560" width="' + w + '" height="18" fill="#5C5A57" stroke="' + C.ink + '" stroke-width="3"/><rect x="' + x0 + '" y="860" width="' + w + '" height="18" fill="#5C5A57" stroke="' + C.ink + '" stroke-width="3"/>';
      for (var b = 0; b * 34 < w; b++) { var bx = dir > 0 ? x0 + b * 34 + 6 : x0 + w - b * 34 - 14; g += '<rect x="' + bx + '" y="566" width="8" height="306" fill="#6E6B66" stroke="' + C.ink + '" stroke-width="2"/>'; }
      return g;
    };
    o += anta(60 - 430 * (1 - chiuso), 1) + anta(490 + 430 * (1 - chiuso), -1);
    return o;
  }
  function lucchetto(x, y, k) {
    if (k <= 0) return "";
    return '<g transform="translate(' + x + "," + y + ") scale(" + k + ')"><path d="M -40 -30 Q -60 0 -40 30 M 40 -30 Q 60 0 40 30" fill="none" stroke="#8C8A86" stroke-width="10"/><path d="M -22 -10 L -22 -34 Q 0 -60 22 -34 L 22 -10" fill="none" stroke="' + C.ink + '" stroke-width="9"/><rect x="-34" y="-12" width="68" height="56" rx="8" fill="#E0B23C" stroke="' + C.ink + '" stroke-width="4"/><circle cy="12" r="7" fill="' + C.ink + '"/></g>';
  }

  // ---------- 1 · GANCIO ----------
  QN.scene.gancio = function (t) {
    var o = fondo(t, 560) + spiaggia(650);
    o += piscina(620, 790, 300) + trampolino(560, 820, 0.86);
    var CB = ["#4F7AA8", "#C8423A", "#E3A857", "#3C8D4F"];
    for (var i = 0; i < 5; i++) o += cabina(90 + i * 74, 760, CB[i % 4], 0, 1);
    var l1 = popT(t, -1, 0.35), l2 = popT(t, A.trampolino1 - 0.35, 0.35), l3 = popT(t, A.chiuso1 - 0.3, 0.4);
    var th = lerp(lerp(104, 168, eo(P(t, A.trampolino1 - 0.4, 0.3))), 262, eo(P(t, A.chiuso1 - 0.35, 0.3)));
    o += '<g transform="translate(40,40) rotate(-2)">' +
      '<rect width="900" height="' + th + '" rx="26" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5" opacity="' + l1.o + '"/>' +
      G(T(36, 82, "PERCHÉ A OSTIA IL KURSAAL,", { size: 60 }), "", l1.o) +
      G(T(36, 146, "QUELLO DEL TRAMPOLINO DEI FILM,", { size: 42, fill: C.qd }), "", l2.o) +
      G(T(36, 236, 'è chiuso<tspan fill="' + C.acc + '">?</tspan>', { f: "Ser", size: 84, fill: C.q }), "", l3.o) + "</g>";
    return o;
  };

  // ---------- 2 · LUOGO: il lungomare, dieci metri, la K, i cancelli chiusi ----------
  QN.scene.luogo = function (t) {
    var o = fondo(t, 520) + spiaggia(620);
    // la Colombo che arriva al mare
    var cq = eo(P(t, A.colombo - 0.3, 0.6));
    if (cq > 0) o += '<path d="M -20 900 L 260 620" stroke="#8C8A86" stroke-width="' + 70 * cq + '" fill="none"/><path d="M -20 900 L 260 620" stroke="#F3EEDF" stroke-width="4" stroke-dasharray="20 18" fill="none" opacity="' + cq + '"/>';
    o += piscina(600, 770, 320);
    var kl = P(t, A.k - 0.2, 0.3) * (1 - P(t, A.kursaal2, 0.6));
    o += trampolino(560, 800, 0.95, { luce: kl });
    // la misura: dieci metri
    var mq = eo(P(t, A.dieci - 0.35, 0.5)), mv = 1 - P(t, A.k - 0.1, 0.3);
    if (mq > 0 && mv > 0) {
      var top = 800 - 500 * mq;
      o += '<g opacity="' + mv + '"><line x1="440" y1="800" x2="440" y2="' + top + '" stroke="' + C.acc + '" stroke-width="6"/><line x1="420" y1="800" x2="460" y2="800" stroke="' + C.acc + '" stroke-width="6"/><line x1="420" y1="' + top + '" x2="460" y2="' + top + '" stroke="' + C.acc + '" stroke-width="6"/></g>';
    }
    o += popF(t, A.dieci - 0.15, 300, 420, tag("10 METRI", C.card, C.acc, 48, 22, -3), 0.4, 0, A.k - 0.1);
    o += popF(t, A.siamo - 0.1, 310, 130, tag("LUNGOMARE DI OSTIA", C.card, C.qd, 44, 20, -2), 0.4, 0, A.dieci - 0.3);
    o += popF(t, A.colombo - 0.15, 260, 230, tag("DOVE FINISCE LA COLOMBO", C.card, C.ink, 40, 18, 2), 0.4, 0, A.dieci - 0.3);
    // i cancelli chiusi
    var ch = eo(P(t, A.cancelli - 0.2, 0.7));
    o += cancello(t, ch);
    o += lucchetto(490, 700, popT(t, A.chiusi - 0.2, 0.4).s * (ch >= 1 ? 1 : 0));
    o += popG(t, A.chiusi - 0.15, 330, 140, tag("CHIUSO", C.card, KROSSO, 56, 24, -3), 0.4);
    return o;
  };

  // ---------- 3 · PASSATO: 15 giugno 1950, Lapadula e Nervi, i film ----------
  QN.scene.passato = function (t) {
    var o = QN.sfondoEpoca(t);
    o += '<rect y="560" width="' + CW + '" height="90" fill="#B9C9C9" opacity=".8"/><path d="M 0 650 Q 490 634 980 650 L 980 900 L 0 900 Z" fill="#E3D6B6"/>';
    // il salone con la volta a nervature di Nervi
    var vq = eo(P(t, A.apre - 0.3, 0.7));
    if (vq > 0) {
      var nv = eo(P(t, A.nervi - 0.3, 1.0));
      var v = '<defs><clipPath id="o9volta"><path d="M 70 602 Q 245 470 420 602 Z"/></clipPath></defs>';
      v += '<path d="M 70 602 Q 245 470 420 602 Z" fill="#F4EEDD" stroke="' + C.ink + '" stroke-width="5"/>';
      var lat = "";
      for (var i = -8; i <= 8; i++) {
        var x0 = 245 + i * 32;
        lat += '<line x1="' + (x0 - 70) + '" y1="602" x2="' + (x0 + 70) + '" y2="480" stroke="' + C.qd + '" stroke-width="3"/><line x1="' + (x0 + 70) + '" y1="602" x2="' + (x0 - 70) + '" y2="480" stroke="' + C.qd + '" stroke-width="3"/>';
      }
      v += '<g clip-path="url(#o9volta)" opacity="' + nv + '">' + lat + "</g>";
      v += '<rect x="70" y="600" width="350" height="160" fill="#F4EEDD" stroke="' + C.ink + '" stroke-width="5"/>';
      for (var w = 0; w < 6; w++) v += '<rect x="' + (88 + w * 55) + '" y="630" width="38" height="96" fill="#BFD3DF" stroke="' + C.ink + '" stroke-width="2"/>';
      o += '<g opacity="' + vq + '">' + v + "</g>";
    }
    o += piscina(560, 790, 360) + trampolino(540, 820, 0.82);
    // un tuffo
    var tf = P(t, A.piscina - 0.2, 1.4);
    if (tf > 0 && tf < 1) { var tx = lerp(640, 760, tf), ty = 820 - 0.82 * 380 + (lerp(0, 0.82 * 380 + 10, tf * tf)) - 140 * Math.sin(tf * Math.PI) * 0.3; o += '<g transform="translate(' + tx + "," + ty + ") rotate(" + lerp(-20, 160, tf) + ')"><rect x="-8" y="-30" width="16" height="44" rx="8" fill="' + KROSSO + '" stroke="' + C.ink + '" stroke-width="2"/><circle cy="-40" r="10" fill="#E8C3A0" stroke="' + C.ink + '" stroke-width="2"/></g>'; }
    // pellicola dei film
    var fq = eo(P(t, A.film2 - 0.3, 0.5));
    if (fq > 0) {
      var f = '<rect x="0" y="0" width="' + CW + '" height="54" fill="' + C.ink + '"/><rect x="0" y="' + (CH - 54) + '" width="' + CW + '" height="54" fill="' + C.ink + '"/>';
      var sh = (t * 120) % 70;
      for (var b = -1; b < 15; b++) { f += '<rect x="' + (b * 70 + 18 + sh) + '" y="14" width="34" height="26" rx="4" fill="#F4F1EA"/><rect x="' + (b * 70 + 18 - sh) + '" y="' + (CH - 40) + '" width="34" height="26" rx="4" fill="#F4F1EA"/>'; }
      o += G(f, "", fq);
    }
    o += popF(t, A.lapadula - 0.15, 250, 300, tag("ATTILIO LAPADULA", C.card, C.qd, 44, 20, -2), 0.4, 0, A.piscina - 0.2);
    o += popF(t, A.nervi - 0.15, 250, 392, tag("CON PIER LUIGI NERVI", C.card, C.ink, 40, 18, 2), 0.4, 0, A.piscina - 0.2);
    o += popG(t, A.film2 - 0.15, 330, 190, tag("SET DEI FILM ANNI '50", C.card, KROSSO, 44, 20, -2), 0.4);
    o += G(QN.timbroSbatte(t, A.y1950 - 0.1, "15", "GIU", "1950", C.acc), "", 1 - P(t, A.film2 - 0.5, 0.3));
    return o;
  };

  // ---------- 4 · IL DETTAGLIO: il trampolino rifatto, pagato dalla Regione ----------
  QN.scene.dettaglio = function (t) {
    var o = fondo(t, 540) + spiaggia(640) + piscina(600, 790, 320);
    var rc = eo(P(t, A.ricostruito - 0.3, 1.2));
    // il vecchio trampolino, crepato, che va giù
    if (rc < 1) o += '<g opacity="' + (1 - rc) + '" transform="translate(0,' + 60 * rc + ')">' + trampolino(560, 820, 0.88, { vecchio: true, crepe: P(t, A.trampolino3 - 0.2, 0.5) }) + "</g>";
    // quello nuovo che sale
    if (rc > 0) o += '<g transform="translate(560,820) scale(1,' + rc + ') translate(-560,-820)">' + trampolino(560, 820, 0.88) + "</g>";
    // i ponteggi
    var pq = P(t, A.ricostruito - 0.4, 0.4) * (1 - P(t, A.regione - 0.3, 0.6));
    if (pq > 0) { var s = ""; for (var i = 0; i < 5; i++) s += '<line x1="' + (470 + i * 45) + '" y1="820" x2="' + (470 + i * 45) + '" y2="320" stroke="#C9A24A" stroke-width="6"/>'; for (var j = 0; j < 9; j++) s += '<line x1="460" y1="' + (800 - j * 56) + '" x2="660" y2="' + (800 - j * 56) + '" stroke="#C9A24A" stroke-width="5"/>'; o += G(s, "", pq); }
    // le monete della Regione
    var mq = P(t, A.regione - 0.2, 1.4);
    if (mq > 0) {
      var c = "";
      for (var k = 0; k < 7; k++) { var u = clamp(mq * 1.6 - k * 0.1); if (u <= 0) continue; var cy = lerp(300, 760 - (k % 3) * 18, eo(u)), cx = 170 + (k % 4) * 38; c += '<g transform="translate(' + cx + "," + cy + ')"><circle r="26" fill="#E0B23C" stroke="' + C.ink + '" stroke-width="3"/>' + T(0, 12, "€", { size: 34, anchor: "middle", fill: C.ink, weight: 700 }) + "</g>"; }
      o += c;
    }
    o += popF(t, A.dett + 0.1, 250, 110, tag("IL DETTAGLIO", C.card, C.acc, 54, 24, -3), 0.4, -2, A.trampolino3 + 0.6);
    o += popG(t, A.trent - 0.15, 300, 130, tag("RIFATTO CIRCA 30 ANNI FA", C.card, C.qd, 42, 20, -2), 0.4);
    o += popG(t, A.regione - 0.1, 270, 240, tag("PAGA LA REGIONE LAZIO", C.card, "#3C8D4F", 42, 20, 2), 0.4);
    return o;
  };

  // ---------- 5 · OGGI: dal 2023 chiuso, le mareggiate, lavori da milioni ----------
  QN.scene.oggi = function (t) {
    var mg = eo(P(t, A.mareggiate - 0.3, 1.6));
    var o = fondo(t, lerp(540, 600, mg)) + spiaggia(lerp(640, 760, mg));
    o += piscina(620, 790, 300) + trampolino(560, 820, 0.86, { crepe: 0.6 });
    // le onde grandi
    if (mg > 0) {
      var wv = "";
      for (var i = 0; i < 3; i++) { var ph = (t * 0.9 + i * 0.33) % 1, wx = lerp(-120, 980, ph); wv += '<path d="M ' + (wx - 160) + ' 700 Q ' + (wx - 60) + " " + (640 - 40 * Math.sin(ph * Math.PI)) + " " + wx + ' 690 Q ' + (wx + 40) + " 720 " + (wx + 100) + ' 700 Z" fill="' + MARE2 + '" stroke="' + C.ink + '" stroke-width="3" opacity="' + mg * 0.9 + '"/>'; }
      o += wv;
    }
    // le prime cabine portate via
    var CB = ["#4F7AA8", "#C8423A", "#E3A857", "#3C8D4F", "#4F7AA8"];
    for (var c = 0; c < 5; c++) {
      var u = eo(P(t, A.cabine - 0.4 + c * 0.12, 1.0));
      o += cabina(80 + c * 76 + u * 30, 790 + u * 40, CB[c], u * (c % 2 ? 50 : -60), 1 - u * 0.85);
    }
    // il cancello e il lucchetto
    var ch = eo(P(t, A.riapre - 0.3, 0.6)) * (1 - P(t, A.mareggiate - 0.5, 0.4));
    if (ch > 0) o += G(cancello(t, 1) + lucchetto(490, 700, 1), "", ch);
    // chi se ne va
    var gq = P(t, A.gestirlo - 0.2, 2.2);
    if (gq > 0) {
      var gx = lerp(520, 1060, eio(gq)), pas = Math.sin(t * 14) * 6;
      o += '<g transform="translate(' + gx + ',600)"><line x1="0" y1="-30" x2="' + (-10 + pas) + '" y2="20" stroke="' + C.ink + '" stroke-width="8" stroke-linecap="round"/><line x1="0" y1="-30" x2="' + (10 - pas) + '" y2="20" stroke="' + C.ink + '" stroke-width="8" stroke-linecap="round"/><rect x="-18" y="-90" width="36" height="64" rx="12" fill="' + C.qd + '" stroke="' + C.ink + '" stroke-width="3"/><circle cy="-108" r="18" fill="#E8C3A0" stroke="' + C.ink + '" stroke-width="3"/></g>';
    }
    o += popF(t, A.mareggiate - 0.15, 300, 300, tag("LE MAREGGIATE", C.card, MARE2, 46, 20, -2), 0.4, 0, A.gestirlo - 0.3);
    o += popG(t, A.milioni - 0.2, 330, 230, tag("LAVORI DA MILIONI", C.card, KROSSO, 50, 22, -3), 0.4);
    o += G(QN.timbroSbatte(t, A.y2023 - 0.1, "", "", "2023", C.acc), "", 1);
    return o;
  };

  // ---------- 6 · LA RISPOSTA: costa tanto, nessun gestore, bando previsto ----------
  QN.scene.risposta = function (t) {
    var o = fondo(t, 560) + spiaggia(680) + piscina(620, 790, 300);
    var luce = P(t, A.riaprirlo - 0.2, 0.6) * (0.75 + 0.25 * Math.sin(t * 6));
    o += trampolino(560, 820, 0.86, { luce: luce });
    var gc = 1 - eo(P(t, A.riaprirlo - 0.2, 0.8));
    o += cancello(t, gc) + lucchetto(490, 700, gc >= 1 ? 1 : 0);
    o += popF(t, A.risp - 0.2, 470, 130, QN.marchio(0, 0, 80, { anchor: "middle", maxW: 640 }), 0.4, -2, A.costa - 0.3);
    o += popF(t, A.costa - 0.15, 300, 150, tag("COSTA TANTO", C.card, KROSSO, 50, 22, -3), 0.4, 0, A.comune - 0.3);
    o += popF(t, A.nessuno - 0.15, 300, 250, tag("NESSUN GESTORE", C.card, C.ink, 46, 20, 2), 0.4, 0, A.comune - 0.3);
    o += popG(t, A.comune - 0.15, 330, 150, tag("IL COMUNE VUOLE RIAPRIRLO", C.card, C.qd, 42, 20, -2), 0.4);
    // il calendario delle previsioni
    var cq = popT(t, A.previsioni - 0.2, 0.4);
    if (cq.o > 0) {
      var g = '<rect x="-120" y="-100" width="240" height="210" rx="16" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5"/><rect x="-120" y="-100" width="240" height="54" rx="16" fill="' + C.qd + '"/><rect x="-120" y="-66" width="240" height="20" fill="' + C.qd + '"/>';
      g += T(0, -62, "PREVISTO", { size: 36, anchor: "middle", fill: C.card, ls: 2 });
      g += G(T(0, 12, "2027", { size: 56, anchor: "middle" }), "", P(t, A.y2027 - 0.15, 0.25)) + G(T(0, 86, "O 2028", { size: 50, anchor: "middle", fill: C.acc }), "", P(t, A.y2028 - 0.15, 0.25));
      o += '<g opacity="' + cq.o + '" transform="translate(250,470) rotate(-3) scale(' + cq.s + ')">' + g + "</g>";
    }
    return o;
  };
})();
