#!/usr/bin/env python3
"""Costruisce (o ricostruisce) il progetto HyperFrames di una puntata della rubrica "Perché…?".

    python3 strumenti/costruisci.py puntate/centocelle-01

Legge:   puntata.json, parole.json, assets/episodio/scene.js, assets/audio/*
Scrive:  index.html, compositions/*.html, assets/episodio/dati.js,
         assets/kit/* (copia del kit), hyperframes.json, package.json, meta.json

Dopo:    cd puntate/centocelle-01 && npx hyperframes@0.10.15 preview   (anteprima)
         npx hyperframes@0.10.15 render --quality high -o video.mp4      (video)
"""
import html
import json
import os
import re
import shutil
import subprocess
import sys
import wave

import numpy as np

QUI = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.normpath(os.path.join(QUI, "..", "kit"))
HF_VERSIONE = "0.10.15"

# Livello degli effetti identico alla puntata n.1 (mix originale: picco 0.6 / 1.3089 × 0.55)
SFX_BASE = 0.6 / 1.308882 * 0.55

# I 15 account «… da vicino»: colore dell'account (kit degli account, claude/account-da-vicino-kit.md)
# e username Instagram. Si sovrascrivono con "colore" (e "colore_scuro", "colore_chiaro") o "handle" in puntata.json.
QUARTIERI = {
    "prati": {"colore": "#8E3B46", "handle": "@pratidavicino"},
    "triestesalario": {"colore": "#2F5D8A", "handle": "@triestesalariodavicino"},
    "montesacro": {"colore": "#4F6B3A", "handle": "@montesacrodavicino"},
    "pietralata": {"colore": "#A1462F", "handle": "@pietralatadavicino"},
    "centocelle": {"colore": "#6A4C8C", "handle": "@centocelledavicino"},
    "torreangela": {"colore": "#A05520", "handle": "@torreangeladavicino"},
    "cinecitta": {"colore": "#23434F", "handle": "@cinecittadavicino"},
    "garbatella": {"colore": "#84406F", "handle": "@garbatelladavicino"},
    "torrino": {"colore": "#3B7366", "handle": "@torrinodavicino"},
    "ostia": {"colore": "#1F6E9C", "handle": "@ostiadavicino"},
    "marconi": {"colore": "#7E5A2E", "handle": "@marconidavicino"},
    "monteverde": {"colore": "#2F6B45", "handle": "@monteverde.davicino"},
    "aurelio": {"colore": "#7F6219", "handle": "@aureliodavicino"},
    "primavalle": {"colore": "#9C3F5E", "handle": "@primavalledavicino"},
    "cassia": {"colore": "#4B4F7A", "handle": "@cassiadavicino"},
}
DURATA_TEMA = 75.024  # perche-tema-01.mp3
CTA_STANDARD = "Quale vuoi scoprire? Scrivilo nei commenti"


def esci(msg):
    print("ERRORE:", msg)
    sys.exit(1)


def hexrgb(h):
    h = h.lstrip("#")
    return [int(h[i:i + 2], 16) for i in (0, 2, 4)]


def rgbhex(c):
    return "#" + "".join(f"{max(0, min(255, round(x))):02X}" for x in c)


def deriva_colori(colore):
    r = hexrgb(colore)
    return rgbhex([x * 0.68 for x in r]), rgbhex([x * 0.27 + 255 * 0.73 for x in r])


def norm(s):
    return re.sub(r"[^a-zàèéìòù0-9']", "", s.lower())


def trova_parola(parole, tok, dopo=0.0):
    tok = norm(tok)
    for w in parole:
        if w["s"] >= dopo - 0.01 and norm(w["w"]) == tok:
            return w["s"]
    for w in parole:
        if w["s"] >= dopo - 0.01 and norm(w["w"]).startswith(tok):
            return w["s"]
    return None


def risolvi_ancore(spec, parole):
    A = {}
    for nome, v in spec.items():
        if isinstance(v, (int, float)):
            t = float(v)
        elif isinstance(v, str):
            t = trova_parola(parole, v)
            if t is None:
                esci(f'ancora "{nome}": la parola "{v}" non è nella voce')
        else:
            if "da" in v:
                if v["da"] not in A:
                    esci(f'ancora "{nome}": "{v["da"]}" deve essere definita prima')
                t = A[v["da"]]
            else:
                dopo = 0.0
                if "dopo" in v:
                    if v["dopo"] not in A:
                        esci(f'ancora "{nome}": "{v["dopo"]}" deve essere definita prima')
                    dopo = A[v["dopo"]]
                t = trova_parola(parole, v["parola"], dopo)
                if t is None:
                    esci(f'ancora "{nome}": la parola "{v["parola"]}" non è nella voce dopo {dopo:.2f}s')
            t += float(v.get("sposta", 0))
        A[nome] = round(t, 3)
    for obbligatoria in ("chiusura",):
        if obbligatoria not in A:
            esci(f'manca l\'ancora "{obbligatoria}" (la parola con cui inizia la chiusura, di solito "ogni")')
    return A


def leggi_pcm(args):
    out = subprocess.run(["ffmpeg", "-v", "error", *args, "-f", "f32le", "-ac", "1", "-ar", "48000", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(out, np.float32)


def rdp(pts, eps):
    if len(pts) < 3:
        return pts
    (x0, y0), (x1, y1) = pts[0], pts[-1]
    dmax, idx = 0.0, 0
    for i in range(1, len(pts) - 1):
        x, y = pts[i]
        yl = y0 + (y1 - y0) * (x - x0) / (x1 - x0) if x1 != x0 else y0
        d = abs(y - yl)
        if d > dmax:
            dmax, idx = d, i
    if dmax > eps:
        return rdp(pts[: idx + 1], eps)[:-1] + rdp(pts[idx:], eps)
    return [pts[0], pts[-1]]


def curva_musica(voce, musica, velocita, volume, durata):
    """Abbassa la musica sotto la voce come il compressore della puntata n.1 e la
    trascrive come curva di volume HyperFrames (data-automation)."""
    F = "aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo"
    a = leggi_pcm(["-i", musica, "-af", f"{F},atempo={velocita},volume={volume},atrim=0:{durata}"])
    b = leggi_pcm(["-i", voce, "-i", musica, "-filter_complex",
                   f"[0:a]{F},apad=whole_dur={durata}[vsc];[1:a]{F},atempo={velocita},volume={volume}[m];"
                   f"[m][vsc]sidechaincompress=threshold=0.03:ratio=5:attack=40:release=450:makeup=1,atrim=0:{durata}[o]",
                   "-map", "[o]"])
    n = min(len(a), len(b))
    hop = int(0.02 * 48000)
    pts, ultimo = [], 1.0
    for i in range(0, n - hop, hop):
        ra = float(np.sqrt(np.mean(a[i:i + hop] ** 2)))
        rb = float(np.sqrt(np.mean(b[i:i + hop] ** 2)))
        g = min(1.0, rb / ra) if ra > 2e-4 else ultimo
        ultimo = g
        pts.append((i / 48000, 20 * np.log10(max(g, 1e-3))))
    ys = np.array([p[1] for p in pts])
    ys = np.convolve(np.pad(ys, 2, mode="edge"), np.ones(5) / 5, mode="valid")
    pts = [(pts[i][0], float(ys[i])) for i in range(len(pts))]
    eps = 0.6
    out = rdp(pts, eps)
    while len(out) > 400:
        eps *= 1.3
        out = rdp(pts, eps)
    return [(round(t, 3), 10 ** (db / 20)) for t, db in out]


def fattore_mono(p):
    """HyperFrames mette un file mono su entrambi i canali a volume pieno; il mix della n.1
    (ffmpeg) lo metteva al centro a -3 dB per canale. 0.7071 riporta lo stesso equilibrio."""
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=channels",
                          "-of", "csv=p=0", p], capture_output=True, text=True, check=True).stdout.strip()
    return 0.7071 if out == "1" else 1.0


def durata_wav(p):
    with wave.open(p) as w:
        return w.getnframes() / w.getframerate()


def sostituisci(testo, valori):
    for k, v in valori.items():
        testo = testo.replace("{{" + k + "}}", str(v))
    resto = re.findall(r"\{\{[A-Z_]+\}\}", testo)
    if resto:
        esci("segnaposto non sostituiti: " + ", ".join(sorted(set(resto))))
    return testo


def modello(nome):
    with open(os.path.join(KIT, "modelli", nome), encoding="utf-8") as f:
        return f.read()


def scrivi(path, testo):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(testo)


def n3(x):
    return f"{x:.3f}".rstrip("0").rstrip(".")


def main():
    if len(sys.argv) < 2:
        esci("uso: python3 strumenti/costruisci.py <cartella della puntata>")
    P = os.path.abspath(sys.argv[1])
    with open(os.path.join(P, "puntata.json"), encoding="utf-8") as f:
        pt = json.load(f)
    with open(os.path.join(P, "parole.json"), encoding="utf-8") as f:
        pj = json.load(f)
    parole = pj["parole"]
    durata = float(pt.get("durata") or pj.get("durata"))
    A = risolvi_ancore(pt["ancore"], parole)

    # ---- invito a seguire (dal 1/1/2027): "segui" in puntata.json = secondi o nome di un'ancora; false = niente ----
    seg = pt.get("segui", "auto")
    if seg is not False:
        if isinstance(seg, (int, float)):
            t_seg = float(seg)
        elif isinstance(seg, str) and seg != "auto":
            if seg not in A:
                esci(f'"segui": l\'ancora "{seg}" non esiste')
            t_seg = A[seg] + 0.3
        else:  # auto: un cambio di scena tra 8 e 13 s (lo spettatore ha già avuto qualcosa), altrimenti 10,5 s
            inizi = sorted((A[s_["da"]] if isinstance(s_["da"], str) else float(s_["da"])) for s_ in pt["scene"])
            t_seg = next((x + 0.6 for x in inizi if 8.0 <= x <= 13.0), 10.5)
        if t_seg < 6.0 or t_seg + 4.6 > A["chiusura"] - 8.0:
            esci(f"invito a seguire a {t_seg:.1f} s: troppo presto o troppo vicino alla chiusura ({A['chiusura']:.1f} s)")
        A["segui"] = round(t_seg, 3)

    # ---- variabili (Studio → Variables) ----
    qkey = re.sub(r"[^a-z]", "", norm(pt["quartiere"]).replace("à", "a"))
    pre = QUARTIERI.get(qkey, {})
    colore = pt.get("colore") or pre.get("colore") or "#6A4C8C"
    scuro, chiaro = deriva_colori(colore)
    scuro, chiaro = pt.get("colore_scuro", scuro), pt.get("colore_chiaro", chiaro)
    seguito = str(pt.get("seguito", "qui")).strip()
    var = [
        {"id": "seguito", "type": "string", "label": "Rubrica: cosa segue «Perché» (qui, adesso…)", "default": seguito},
        {"id": "quartiere", "type": "string", "label": "Quartiere (badge e timbri)", "default": pt["quartiere"].upper()},
        {"id": "handle", "type": "string", "label": "Account social", "default": pt.get("handle") or pre.get("handle", "@quartierinews")},
        {"id": "numero", "type": "string", "label": "Numero della puntata", "default": str(pt["numero"])},
        {"id": "colore", "type": "color", "label": "Colore del quartiere", "default": colore},
        {"id": "colore_scuro", "type": "color", "label": "Colore del quartiere, scuro", "default": scuro},
        {"id": "colore_chiaro", "type": "color", "label": "Colore del quartiere, chiaro", "default": chiaro},
        {"id": "cta", "type": "string", "label": "Invito finale", "default": pt.get("cta", CTA_STANDARD)},
    ]
    var_attr = json.dumps(var, ensure_ascii=False).replace("'", "&#39;")

    # ---- copia del kit ----
    dst_kit = os.path.join(P, "assets", "kit")
    if os.path.isdir(dst_kit):
        shutil.rmtree(dst_kit)
    shutil.copytree(KIT, dst_kit, ignore=shutil.ignore_patterns("modelli", "suoni.json"))

    # ---- dati per le scene ----
    dati = {"durata": durata, "ancore": A, "parole": [{"w": w["w"], "s": w["s"], "e": w["e"]} for w in parole]}
    scrivi(os.path.join(P, "assets", "episodio", "dati.js"),
           "/* generato da costruisci.py: tempi delle parole e ancore della puntata */\nwindow.QN_DATI = " +
           json.dumps(dati, ensure_ascii=False) + ";\n")

    # ---- scene ----
    scenejs = open(os.path.join(P, "assets", "episodio", "scene.js"), encoding="utf-8").read()
    definite = set(re.findall(r"QN\.scene\.(\w+)\s*=", scenejs))
    comp = os.path.join(P, "compositions")
    if os.path.isdir(comp):
        shutil.rmtree(comp)
    host, tabella = [], []
    sc = pt["scene"]
    for i, s in enumerate(sc):
        if s["nome"] not in definite:
            print(f'ATTENZIONE: la scena "{s["nome"]}" non è definita in scene.js (QN.scene.{s["nome"]})')
        a = A[s["da"]] if isinstance(s["da"], str) else float(s["da"])
        fine = s.get("a") or (sc[i + 1]["da"] if i + 1 < len(sc) else "chiusura")
        b = A[fine] if isinstance(fine, str) else float(fine)
        dur = b + 0.3 - a
        sid = f"s{i + 1:02d}"
        scrivi(os.path.join(comp, f"{sid}-{s['nome']}.html"), sostituisci(modello("scena.html"), {
            "ID": sid, "NOME": s["nome"], "INIZIO": n3(a), "FINE": n3(b), "DURATA": n3(dur), "PRIMA": "true" if i == 0 else "false"}))
        host.append(f'''      <div
        id="{sid}"
        data-composition-id="{sid}"
        data-composition-src="compositions/{sid}-{s['nome']}.html"
        data-start="{n3(a)}"
        data-duration="{n3(dur)}"
        data-track-index="{1 + i % 2}"
        data-width="1080"
        data-height="1920"
        style="z-index: {10 + i}"
      ></div>''')
        tabella.append(f"  {sid}  {s['nome']:<12} {a:6.2f} → {b:6.2f} s")

    # ---- cornice e chiusura ----
    scrivi(os.path.join(comp, "cornice.html"), sostituisci(modello("cornice.html"), {"DURATA": n3(durata)}))
    ini_ch = A["chiusura"] - 0.25
    dur_ch = durata - ini_ch
    scrivi(os.path.join(comp, "chiusura.html"), sostituisci(modello("chiusura.html"), {"INIZIO": n3(ini_ch), "DURATA": n3(dur_ch)}))

    host_segui = ""
    if "segui" in A:
        scrivi(os.path.join(comp, "segui.html"), sostituisci(modello("segui.html"), {"INIZIO": n3(A["segui"]), "DURATA": "4.6"}))
        host_segui = f'''      <!-- KIT · invito a seguire -->
      <div
        id="segui"
        data-composition-id="segui"
        data-composition-src="compositions/segui.html"
        data-start="{n3(A["segui"])}"
        data-duration="4.6"
        data-track-index="5"
        data-width="1080"
        data-height="1920"
        style="z-index: 55"
      ></div>
'''

    # ---- didascalie ----
    fine_did = ini_ch
    frasi = pj["frasi"]
    gruppi_html, gruppi_dati = [], []
    for i, fr in enumerate(frasi):
        g0 = max(0.0, fr["s"] - 0.05)
        if g0 >= fine_did:
            break
        g1 = fr["e"] + 0.25
        if i + 1 < len(frasi):
            g1 = min(g1, frasi[i + 1]["s"] - 0.05)
        g1 = min(g1, fine_did)
        gi = len(gruppi_dati)
        spans, accensioni = [], []
        for wi, w in enumerate(fr["parole"]):
            wid = f"qn-g{gi}w{wi}"
            spans.append(f'<span class="w fut" id="{wid}">{html.escape(w["w"], quote=False)}</span>')
            accensioni.append([wid, round(max(g0, w["s"] - 0.03), 3)])
        gruppi_html.append(f'    <div class="qn-g" id="qn-g{gi}">' + " ".join(spans) + "</div>")
        gruppi_dati.append([round(g0, 3), round(g1, 3), accensioni])
    scrivi(os.path.join(comp, "didascalie.html"), sostituisci(modello("didascalie.html"), {
        "DURATA": n3(fine_did), "GRUPPI": "\n".join(gruppi_html), "DATI": json.dumps(gruppi_dati, ensure_ascii=False)}))

    # ---- audio ----
    au = pt["audio"]
    guad = 10 ** (float(au.get("guadagno_db", 0)) / 20)
    voce = os.path.join(P, au["voce"])
    vol_voce = guad * fattore_mono(voce)
    righe = [f'      <audio id="voce" class="clip" src="{au["voce"]}" data-start="0" data-track-index="10" data-volume="{vol_voce:.3f}"></audio>']
    if au.get("musica"):
        vel = au.get("velocita_musica", "auto")
        vel = round(DURATA_TEMA / durata, 4) if vel == "auto" else float(vel)
        if not 0.85 <= vel <= 1.15:
            print(f"ATTENZIONE: musica a velocità {vel}: la puntata è troppo lunga o troppo corta per il tema (60–85 s)")
        vol = float(au.get("volume_musica", 0.42))
        print("calcolo la curva della musica sotto la voce…")
        curva = curva_musica(voce, os.path.join(P, au["musica"]), vel, vol, durata)
        # "abbassa_musica": [[da, a, fattore], ...] abbassa ancora la musica dove una parola si capisce male
        for da, a_, f in au.get("abbassa_musica", []):
            def gi(t, c=curva):
                for (t0, g0), (t1, g1) in zip(c, c[1:]):
                    if t0 <= t <= t1:
                        return g0 + (g1 - g0) * (t - t0) / max(t1 - t0, 1e-6)
                return c[-1][1]
            fuori = [(t, g) for t, g in curva if t < da - 0.2 or t > a_ + 0.2]
            dentro = [(t, g * f) for t, g in curva if da <= t <= a_]
            bordi = [(da - 0.2, gi(da - 0.2)), (da, gi(da) * f), (a_, gi(a_) * f), (a_ + 0.2, gi(a_ + 0.2))]
            curva = sorted(fuori + dentro + bordi)
        mm = guad * fattore_mono(os.path.join(P, au["musica"]))
        auto = {"version": 1, "lanes": [{"target": "volume", "points": [{"t": t, "v": round(vol * mm * g, 4)} for t, g in curva]}]}
        righe.append(f'''      <audio
        id="musica"
        class="clip"
        src="{au["musica"]}"
        data-start="0"
        data-duration="{n3(durata)}"
        data-track-index="11"
        data-volume="1"
        data-playback-rate="{vel}"
        data-fade-in="0.4"
        data-fade-out="2.2"
        data-automation='{json.dumps(auto, separators=(",", ":"))}'
      ></audio>''')
    picchi = json.load(open(os.path.join(KIT, "sfx", "suoni.json")))
    corsie, giro_whoosh = [], 0
    effetti = list(pt.get("effetti", []))
    if "segui" in A and pt.get("segui_suono", True):
        effetti.append({"suono": "pop-820", "su": "segui", "vol": 0.22})
    for k, fx in enumerate(sorted(effetti, key=lambda e: A[e["su"]] + e.get("sposta", 0))):
        nome = fx["suono"]
        if nome == "whoosh":
            nome = "whoosh-" + "abc"[giro_whoosh % 3]
            giro_whoosh += 1
        f = os.path.join(KIT, "sfx", nome + ".wav")
        if not os.path.exists(f):
            esci(f'effetto "{fx["suono"]}" non presente in kit/sfx')
        t0 = max(0.0, A[fx["su"]] + float(fx.get("sposta", 0)))
        extra = ""
        if "fino_a" in fx:
            d = A[fx["fino_a"]] + float(fx.get("fino_sposta", 0)) - t0
            extra = f' data-duration="{n3(d)}"'
            if fx.get("dissolvenza"):
                extra += f' data-fade-out="{fx["dissolvenza"]}"'
        else:
            d = durata_wav(f)
            extra = f' data-duration="{n3(d)}"'
        t1 = t0 + d
        corsia = next((c for c, fine in enumerate(corsie) if fine <= t0), None)
        if corsia is None:
            corsie.append(t1)
            corsia = len(corsie) - 1
        else:
            corsie[corsia] = t1
        v = float(fx.get("vol", 0.32)) * SFX_BASE * guad * picchi[nome] * fattore_mono(f)
        righe.append(f'      <audio id="fx-{k + 1:02d}-{nome}" class="clip" src="assets/kit/sfx/{nome}.wav" data-start="{n3(t0)}"{extra} data-track-index="{12 + corsia}" data-volume="{v:.4f}"></audio>')

    # ---- radice ----
    titolo = f'Perché{" " + seguito if seguito else ""}? n.{pt["numero"]} · {pt["quartiere"]}'
    scrivi(os.path.join(P, "index.html"), sostituisci(modello("radice.html"), {
        "NUMERO": pt["numero"], "QUARTIERE_NOME": pt["quartiere"], "VARIABILI": var_attr, "TITOLO": html.escape(titolo),
        "DURATA": n3(durata), "SCENE": "\n".join(host), "FINE_DIDASCALIE": n3(fine_did),
        "INIZIO_CHIUSURA": n3(ini_ch), "DURATA_CHIUSURA": n3(dur_ch), "AUDIO": "\n".join(righe), "SEGUI": host_segui}))

    # ---- file di progetto HyperFrames ----
    nome_prog = os.path.basename(P)
    if not os.path.exists(os.path.join(P, "hyperframes.json")):
        scrivi(os.path.join(P, "hyperframes.json"), json.dumps({
            "$schema": "https://hyperframes.heygen.com/schema/hyperframes.json",
            "registry": "https://raw.githubusercontent.com/heygen-com/hyperframes/main/registry",
            "paths": {"blocks": "compositions", "components": "compositions/components", "assets": "assets"},
            "media": {"autoProxy": True}}, indent=2) + "\n")
    scrivi(os.path.join(P, "package.json"), json.dumps({
        "name": nome_prog, "private": True, "type": "module",
        "scripts": {
            "dev": f"npx --yes hyperframes@{HF_VERSIONE} preview",
            "check": f"npx --yes hyperframes@{HF_VERSIONE} check",
            "render": f"npx --yes hyperframes@{HF_VERSIONE} render --quality high -o video.mp4"}}, indent=2) + "\n")
    if not os.path.exists(os.path.join(P, "meta.json")):
        scrivi(os.path.join(P, "meta.json"), json.dumps({"id": nome_prog, "name": titolo}, ensure_ascii=False, indent=2) + "\n")

    print(f"\n{titolo} · {durata:.1f} s · colore {colore}")
    print("\n".join(tabella))
    if "segui" in A:
        print(f"  invito a seguire {A['segui']:6.2f} → {A['segui'] + 4.6:6.2f} s")
    print(f"  chiusura      {ini_ch:6.2f} → {durata:6.2f} s  ·  variante della chiusura {pt.get('variante_chiusura', 'A')}")
    print(f"  didascalie: {len(gruppi_dati)} gruppi · effetti: {len(pt.get('effetti', []))} su {len(corsie)} corsie")
    print("fatto.")


if __name__ == "__main__":
    main()
