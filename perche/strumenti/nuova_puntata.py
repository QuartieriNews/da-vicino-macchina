#!/usr/bin/env python3
"""Crea la cartella di una nuova puntata della rubrica "Perché…?" pronta da riempire.

    python3 strumenti/nuova_puntata.py 1 Garbatella            → puntate/garbatella-01, "Perché qui?"
    python3 strumenti/nuova_puntata.py 2 Prati --seguito adesso → puntate/prati-02, "Perché adesso?"
Il numero è quello della puntata nella pagina del quartiere (n.1, n.2…).

Crea puntate/02-garbatella/ con puntata.json, testo.txt e
assets/episodio/scene.js di partenza (scene segnaposto che già funzionano).
"""
import json
import os
import re
import sys

QUI = os.path.dirname(os.path.abspath(__file__))
RADICE = os.path.normpath(os.path.join(QUI, ".."))

TESTO = """Perché a {Q} … ? [la domanda: parte da un dettaglio poco conosciuto, non dal fatto famoso; deve incuriosire anche chi la storia la sa già]
Siamo a … [dove siamo, in una frase]. [il dettaglio che incuriosisce]
Torniamo al … [data]. [com'era il posto allora]
[il fatto storico, in due o tre frasi brevi]
C'è un dettaglio che conoscono in pochi. [la curiosità]
Poi … [cosa è successo dopo, negli anni]
Fino a … [oggi: cosa c'è adesso]
Perché {S}, allora? [la risposta in una frase]
Ogni posto ha un perché. Quale vuoi scoprire? Scrivilo nei commenti.
{Q}… da vicino.
"""

SCENE_JS = """/* "Perché {S}?" n.{N} · {QU} — illustrazioni della puntata
   Ogni scena: QN.scene.<nome> = function (t) {{ return "<svg…>"; }}
   Cartolina 980 × 900 px. t = secondi del video. A.<ancora> = tempi delle parole
   (puntata.json → "ancore"). Strumenti del kit: QN.T, QN.tag, QN.popG, QN.timbroSbatte,
   QN.timbro, QN.sfondoEpoca, QN.retino, QN.albero, QN.auto, QN.C (colori) … vedi kit/qn-kit.js */
(function () {{
  "use strict";
  var C = QN.C, A = QN.A, CW = QN.CW, CH = QN.CH;
  var P = QN.P, eo = QN.eo, T = QN.T, popG = QN.popG, tag = QN.tag;

  // etichetta accanto al badge: "OGGI" o l'anno del racconto
  QN.periodo = function (t) {{
    if (t >= A.passato && t < A.oggi) return {{ testo: "1900", colore: C.qd }};
    return {{ testo: "OGGI", colore: C.tree2 }};
  }};

  QN.scene.gancio = function (t) {{
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.lawn + '"/>';
    o += '<g transform="translate(40,40) rotate(-2)"><rect width="900" height="330" rx="26" fill="' + C.card + '" stroke="' + C.ink + '" stroke-width="5"/>' +
      T(36, 100, "PERCHÉ A {QU}", {{ size: 84 }}) + T(36, 190, "SUCCEDE QUESTO", {{ size: 84 }}) +
      T(36, 292, 'qui<tspan fill="' + C.acc + '">?</tspan>', {{ f: "Ser", size: 104, fill: C.q }}) + "</g>";
    return o;
  }};

  QN.scene.passato = function (t) {{
    var o = QN.sfondoEpoca(t);
    o += QN.timbroSbatte(t, A.passato + 0.05, "1", "GEN", "1900", C.qd);
    o += popG(t, A.passato + 1.2, 490, 640, T(0, 0, "com'era allora", {{ f: "Ser", size: 84, fill: C.qd, anchor: "middle" }}), 0.45, -3);
    return o;
  }};

  QN.scene.oggi = function (t) {{
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.lawn + '"/>';
    o += QN.timbroSbatte(t, A.oggi + 0.03, "1", "GEN", "2027", C.acc);
    o += popG(t, A.oggi + 1.2, 490, 470, tag("COSA C'È OGGI", C.card, C.ink, 58, 26, -4), 0.4);
    return o;
  }};

  QN.scene.risposta = function (t) {{
    var o = '<rect width="' + CW + '" height="' + CH + '" fill="' + C.card + '"/>';
    o += popG(t, A.risposta - 0.05, 490, 420, QN.marchio(0, 0, 100, {{ anchor: "middle", maxW: 900 }}), 0.35);
    o += popG(t, A.risposta + 0.8, 490, 540, T(0, 0, "la risposta in breve", {{ f: "Ser", size: 72, fill: C.q, anchor: "middle" }}), 0.35);
    return o;
  }};
}})();
"""


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)
    args = sys.argv[1:]
    seguito = "qui"
    if "--seguito" in args:
        i = args.index("--seguito")
        seguito = args[i + 1].strip()
        del args[i:i + 2]
    num = int(args[0])
    quart = " ".join(args[1:]).strip()
    slug = re.sub(r"[^a-z0-9]+", "-", quart.lower()).strip("-")
    P = os.path.join(RADICE, "puntate", f"{slug}-{num:02d}")
    if os.path.exists(P):
        print("esiste già:", P)
        sys.exit(1)
    os.makedirs(os.path.join(P, "assets", "audio"))
    tema = "/home/claude/da-vicino-materiali/musica/perche-tema-01.mp3"
    if os.path.exists(tema):
        import shutil
        shutil.copy(tema, os.path.join(P, "assets", "audio", "musica.mp3"))
    os.makedirs(os.path.join(P, "assets", "episodio"))
    pt = {
        "numero": num,
        "seguito": seguito,
        "quartiere": quart,
        "titolo": f"Perché a {quart} …?",
        "durata": None,
        "audio": {
            "voce": "assets/audio/voce.mp3",
            "musica": "assets/audio/musica.mp3",
            "velocita_musica": "auto",
            "volume_musica": 0.42,
            "guadagno_db": 3.0,
            "voce_gemini": "Umbriel",
            "glossario_trascrizione": f"{quart}, Quartieri News."
        },
        "ancore": {
            "inizio": 0,
            "luogo": "siamo",
            "passato": "torniamo",
            "oggi": "fino",
            "risposta": {"parola": "perché", "dopo": "oggi"},
            "chiusura": "ogni",
            "cta": {"parola": "quale", "dopo": "chiusura"}
        },
        "scene": [
            {"nome": "gancio", "da": "inizio"},
            {"nome": "passato", "da": "passato"},
            {"nome": "oggi", "da": "oggi"},
            {"nome": "risposta", "da": "risposta"}
        ],
        "effetti": [
            {"suono": "whoosh", "su": "passato", "sposta": -0.25, "vol": 0.35},
            {"suono": "colpo", "su": "passato", "sposta": 0.12, "vol": 0.9},
            {"suono": "whoosh", "su": "oggi", "sposta": -0.25, "vol": 0.35},
            {"suono": "colpo", "su": "oggi", "sposta": 0.10, "vol": 0.9},
            {"suono": "whoosh", "su": "risposta", "sposta": -0.25, "vol": 0.35},
            {"suono": "whoosh-breve", "su": "chiusura", "sposta": -0.3, "vol": 0.3},
            {"suono": "colpo", "su": "chiusura", "sposta": 0.05, "vol": 0.55},
            {"suono": "pop-760", "su": "cta", "sposta": -0.05, "vol": 0.32}
        ]
    }
    json.dump(pt, open(os.path.join(P, "puntata.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    open(os.path.join(P, "testo.txt"), "w", encoding="utf-8").write(TESTO.format(Q=quart, S=seguito))
    open(os.path.join(P, "assets", "episodio", "scene.js"), "w", encoding="utf-8").write(
        SCENE_JS.format(N=num, QU=quart.upper(), S=seguito))
    rel = os.path.relpath(P, RADICE)
    print(f"creata {rel}/")
    print("1. scrivi il copione in testo.txt")
    print("2. metti la voce in assets/audio/voce.mp3 e la musica in assets/audio/musica.mp3")
    print(f"3. python3 strumenti/allinea.py {rel}")
    print("4. sistema ancore e scene in puntata.json, disegna le scene in assets/episodio/scene.js")
    print(f"5. python3 strumenti/costruisci.py {rel}")


if __name__ == "__main__":
    main()
