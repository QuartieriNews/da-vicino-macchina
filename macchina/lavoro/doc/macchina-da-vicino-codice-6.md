# Macchina «da vicino» · codice, parte 6 (27 novembre 2026)

Correzione dei reel fermi delle 5 pagine che partono il 30 novembre. Il resto del codice è nelle parti 1-5 (`claude/macchina-da-vicino-codice.md` … `-codice-5.md`) e, per Chi era?, in `storie/chi-era-codice.md` della macchina (copia del documento `claude/chi-era-codice.md`).

## Come si rimette in piedi il motore di Chi era? (cartella `/home/claude/davicino`)

1. I 44 file di `storie/chi-era-codice.md` più i file v56 dell'artifact 07e3d5ff (cartella `v56/`, con `episodes56.py`).
2. `data/img/credits.json` ricostruito dai cataloghi del magazzino (titolo Commons → file del magazzino, larghezza, altezza, licenza, autore, pagina).
3. `fonts/`: InstrumentSerif-Italic, CrimsonText-SemiBold, BebasNeue-Regular.
4. `music/*.mp3`: collegamenti ai brani del magazzino (antica_1-4 → chi-era-roma-antica-0N; rinasc_1-4 → chi-era-rinascimento-seicento-0N; otto_1-4 → chi-era-ottocento-0N; medievale_b e canossa → canossa-01; medievale_a → canossa-02).
5. `data/sfx/*.wav` dai file mp3 del magazzino, normalizzati a -20 LUFS.
6. `data/maps/`: le mappe `chi-era-mappa-<slug>.png` del magazzino; le altre si fanno con `zone.py` e `streetmap.py` (Nominatim e API di OpenStreetMap con la firma DaVicinoBot; il 27 novembre alle 22:50 Nominatim rispondeva 629: non si è insistito).
7. In `scripts/voice.py` la chiave si legge da `~/.config/davicino/gemini.key` (mai scritta nel codice).
8. In `scripts/build_materials.py`, dopo il blocco di episodes34:

```python
    _sp6 = _ilu.spec_from_file_location("episodes56", f"{ROOT}/v56/episodes56.py")
    _m6 = _ilu.module_from_spec(_sp6); _sp6.loader.exec_module(_m6); EP.update(_m6.make(EP))
    _spf = _ilu.spec_from_file_location("fix27", f"{ROOT}/fix27/fix27.py")
    _mf = _ilu.module_from_spec(_spf); _spf.loader.exec_module(_mf); _mf.apply(EP)
```

Giro: `build_materials --text` → `voice.py` (Gemini 3.1 TTS) → `align.py` (faster-whisper medium; passare array numpy letti con scipy, perché `decode_audio` non va con questa versione di av) → `fit_voice.py` → `render_v3.sh` (materiali, montaggio, controllo del volume). Prima di rigenerare una voce si spostano `voice_raw.wav` e `words_raw.json`, altrimenti `fit_voice.py` rimette la vecchia. Le scene partono su parole: `[parola, n]` è l'n-esima volta che la parola compare; `fix27._remap` ricalcola n quando cambia il testo. Il montaggio si ferma se due scene distano meno di 1,5 s.

## Caroselli: domande nuove

In `caroselli/racconto.py`, prima di `def chi_era`, il dizionario `DOMANDE_NUOVE` (ostia_3, primavalle_4, torrino_3), e dentro `chi_era` la riga `ASK = dict(ASK, **DOMANDE_NUOVE)`.

## `davicino/fix27/fix27.py`

```python
"""Correzioni del 27 novembre 2026 (macchina «da vicino»): reel di Chi era? fermi per la regola dei nomi
(«quartiere Prati» nella prima frase e nella prima scritta) o per un fatto da verificare segnalato dai revisori."""
NARR = {
    "prati_2": [("A Prati c'è la via", "Nel quartiere Prati c'è la via"),
                ("E tu, ne hai mai visto uno, in via Pietro della Valle?", "E tu, la conoscevi la storia di via Pietro della Valle?")],
    "prati_3": [("A Prati c'è la via", "Nel quartiere Prati c'è la via"),
                ("Crescenzio viene catturato e ucciso.", "Crescenzio viene catturato e decapitato sugli spalti: il suo corpo viene appeso a Monte Mario."),
                ("E tu, sei mai salito in cima a Castel Sant'Angelo?", "E tu, passando in via Crescenzio, avevi mai pensato a quell'assedio?")],
    "prati_5": [("A Prati c'è la via", "Nel quartiere Prati c'è la via"),
                ("E tu, da via Federico Cesi, che cosa vorresti guardare da lontano?", "E tu, lo sapevi che via Federico Cesi ricorda la nascita della parola telescopio?")],
    "prati_6": [("A Prati c'è la via", "Nel quartiere Prati c'è la via"),
                ("E tu, in via Muzio Clementi, hai mai sentito suonare un pianoforte da una finestra?", "E tu, sapevi chi era Muzio Clementi, quando passi nella sua via?")],
    "garbatella_3": [("È la più antica scritta che conosciamo in volgare, l'antenato dell'italiano.",
                      "È una delle più antiche scritte in volgare che conosciamo, l'antenato dell'italiano.")],
    "monteverde_4": [("Il 3 giugno 1849 muore sotto il fuoco nemico, sul Gianicolo, quasi nelle stesse ore in cui a Villa Corsini cade un altro varesino, Enrico Dandolo.",
                      "Il 3 giugno 1849 muore sul Gianicolo, nella battaglia per il Casino dei Quattro Venti di Villa Corsini. Quasi nelle stesse ore, lì, cade un altro varesino, Enrico Dandolo."),
                     ("E tu, fino a dove arrivi a piedi, da Monteverde al Gianicolo?", "E tu, sapevi che via Daverio ricorda la battaglia di Villa Corsini, sul Gianicolo?")],
    "centocelle_6": [],
}
CLOSE = {
    "prati_2": ["La conoscevi la storia", "di via Pietro della Valle?"],
    "prati_3": ["Avevi mai pensato", "all'assedio del castello?"],
    "prati_5": ["Sapevi che la via ricorda", "la parola telescopio?"],
    "prati_6": ["Sapevi chi era", "Muzio Clementi?"],
    "monteverde_4": ["Sapevi che via Daverio", "ricorda Villa Corsini?"],
}
ZONE = {"prati_2": "Quartiere Prati", "prati_3": "Quartiere Prati", "prati_5": "Quartiere Prati", "prati_6": "Quartiere Prati"}


import difflib, re, unicodedata


def _norm(w):
    w = unicodedata.normalize("NFKD", w).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9']", "", w)


def _remap(orig, new, ep):
    """Le scene entrano su [parola, n] (n-esima volta, da 1): se il testo cambia, n si ricalcola sul testo nuovo
    seguendo l'allineamento parola per parola fra testo vecchio e nuovo."""
    o = [_norm(w) for w in orig.split()]
    n = [_norm(w) for w in new.split()]
    sm = difflib.SequenceMatcher(None, o, n, autojunk=False)
    pos = {}
    for a, b, size in sm.get_matching_blocks():
        for k in range(size):
            pos[a + k] = b + k

    def fix(c):
        w, k = _norm(c[0]), c[1]
        idx = [i for i, t in enumerate(o) if t == w]
        if k - 1 >= len(idx) or idx[k - 1] not in pos:
            return c
        j = pos[idx[k - 1]]
        return [c[0], sum(1 for t in n[:j + 1] if t == w)]

    def walk(x):
        if isinstance(x, dict):
            for key, v in x.items():
                if key in ("cue", "q_cue", "after", "end") and isinstance(v, (list, tuple)) and len(v) == 2 and isinstance(v[0], str) and isinstance(v[1], int):
                    x[key] = fix(v)
                else:
                    walk(v)
        elif isinstance(x, list):
            for v in x:
                walk(v)
    walk(ep)


def apply(EP):
    for s, subs in NARR.items():
        if s not in EP:
            continue
        orig = EP[s]["narration"]
        for a, b in subs:
            assert a in EP[s]["narration"], (s, a)
            EP[s]["narration"] = EP[s]["narration"].replace(a, b)
        if orig != EP[s]["narration"]:
            _remap(orig, EP[s]["narration"], EP[s])
    for s, q in CLOSE.items():
        if s in EP and isinstance(EP[s].get("closing"), dict):
            EP[s]["closing"]["question"] = q
    for s, z in ZONE.items():
        if s in EP and isinstance(EP[s].get("hook3"), dict):
            EP[s]["hook3"]["zone"] = z
    # prati_6: dopo l'accelerazione del 5% la foto della Hofburg e il cartello «PARITÀ» erano a 1,47 s:
    # la foto parte su «musiche» invece che su «Sono».
    if "prati_6" in EP:
        for sc in EP["prati_6"]["scenes"]:
            if sc.get("type") == "photo" and sc.get("cue") == ["Sono", 1]:
                sc["cue"] = ["musiche", 1]
```

## `macchina/innesto/sblocca27.py`

```python
"""27 novembre 2026: reel fermi per un «fatto da verificare» che, controllato, è giusto (errore della trascrizione
o del revisore). Si rimettono in coda «da confermare» con la verifica scritta nella scheda; nessun montaggio, nessuna spesa."""
import json, os, sys
sys.path.insert(0, "/home/claude/macchina/codice"); sys.path.insert(0, "/home/claude/macchina/innesto")
os.chdir("/home/claude/macchina")
import prepara_coda as PC
from registro import Registro

VERIFICHE = {
    "quiz-una-e-falsa-centocelle-1": "Verificato il 27 novembre sui fotogrammi: il reel dice e scrive «uno dei 15 forti del 1877-1891», "
        "che è giusto. Il «1867» segnalato veniva dalla trascrizione automatica.",
    "scritto-qui-garbatella-04-il-condominio-degli-amori-segreti": "Verificato il 27 novembre: l'autrice è Livia Ottomani "
        "(Newton Compton, 2016), come dice la scheda del libro nel reel; il revisore l'aveva confusa con Cinzia Giorgio.",
    "scritto-qui-ostia-04-il-compagno": "Verificato il 27 novembre: nel romanzo Pablo «prese il tram» e scese a Ostia "
        "(Il compagno, cap. XIII, p. 412 su Wikisource): il reel segue il libro, non è un errore.",
    "scritto-qui-centocelle-05-daniele-cortis": "Verificato il 27 novembre: nel romanzo la galoppata parte da Porta Maggiore "
        "sulla via Prenestina, verso Tor de' Schiavi; la «tomba quadrata» è raccontata senza dire quale sia, e il reel "
        "non la presenta come un luogo preciso. Il dubbio del revisore riguarda la precisione, non un fatto sbagliato.",
    "chi-era-centocelle-6": "Verificato il 27 novembre ascoltando il reel: la voce dice «via Gabina» (il «gallina» era della "
        "trascrizione automatica) e la domanda finale è completa («che cosa chiederesti?»).",
}

if __name__ == "__main__":
    R = Registro()
    lista = json.load(open("coda/coda.json"))
    ids = {i["id"] for i in lista}
    for rid, nota in VERIFICHE.items():
        if sys.argv[1:] and rid not in sys.argv[1:]:
            continue
        rev = json.load(open(f"innesto/revisioni/{rid}.json"))
        m = json.load(open(f"innesto/misure/{rid}.json"))
        durata, corr = PC.anteprima(rev["file"], m, f"coda/v/{rid}.mp4", f"coda/p/{rid}.jpg")
        it = PC.scheda(rev, m, durata, corr)
        it["origine"] = "fermo per un fatto da verificare, controllato il 27 novembre: era giusto"
        it["motivi_contenuto"] = [nota] + it["motivi_contenuto"]
        lista = [x for x in lista if x["id"] != rid] + [it]
        for st in ("da valutare", "materiali", "da confermare"):
            if R.righe[rid]["stato"] != "da confermare":
                R.cambia(rid, st, "verifica del fatto: era giusto (27 novembre)")
        print(rid, round(durata, 1), "s", flush=True)
    R.salva()
    json.dump(lista, open("coda/coda.json", "w"), ensure_ascii=False, indent=1)
    print("in coda:", len(lista))
```

## `macchina/innesto/rifatti27.py`

```python
"""27 novembre 2026: i reel di Chi era? rifatti (voce nuova con «quartiere Prati» in apertura o con il fatto corretto)
passano dai controlli e dai due revisori; se passano vanno in coda «da confermare» al posto della versione ferma.
  GEMINI_API_KEY=... TETTO_EUR=... python3 innesto/rifatti27.py prati_2 ..."""
import json, os, re, shutil, sys, time
sys.path.insert(0, "/home/claude/macchina/codice"); sys.path.insert(0, "/home/claude/macchina/innesto")
os.chdir("/home/claude/macchina")
import yaml, revisori, regole
import misura as MIS
import prepara_coda as PC
from registro import Registro

ACC = yaml.safe_load(open("dati/account.yaml"))
D = "/home/claude/davicino"
CARTELLA = {"prati": "chi-era-01-prati", "centocelle": "chi-era-05-centocelle", "garbatella": "chi-era-08-garbatella", "monteverde": "chi-era-12-monteverde"}
NOME = {"prati": "Prati", "centocelle": "Centocelle", "garbatella": "Garbatella", "monteverde": "Monteverde"}
IA = re.compile(r"^.*(con l'IA|realizzat[oaie] con l'IA|intelligenza artificiale).*$\n?", re.M | re.I)


def didascalia_vecchia(acc, n):
    t = open(f"innesto/estratti/{CARTELLA[acc]}/Didascalie - {NOME[acc]}.txt").read()
    m = re.search(rf"=== {NOME[acc]} {n} · (.*?) ===\n(.*?)(?=\n=== |\Z)", t, re.S)
    return m.group(1).strip(), m.group(2).strip()


def uno(slug):
    acc, n = slug.rsplit("_", 1)
    rid = f"chi-era-{acc}-{n}"
    mat = json.load(open(f"{D}/material/{slug}.json"))
    via, did = didascalia_vecchia(acc, n)
    domanda = " ".join(mat["closing"]["question"])
    did = re.sub(r"\n\n(.*?\?) Scrivilo nei commenti\.", f"\n\n{domanda} Scrivilo nei commenti.", did, count=1)
    did = IA.sub("", did).strip()
    fonti = re.search(r"Fonti: (.*)", did).group(1)
    src = f"{D}/out/{slug}.mp4"
    dst_dir = f"innesto/rifatti/{rid}"; os.makedirs(dst_dir, exist_ok=True)
    shutil.copy(src, f"{dst_dir}/{rid}.mp4")
    open(f"{dst_dir}/didascalia.txt", "w").write(did)
    r = {"id": rid, "rubrica": "chi-era", "account": acc, "file": os.path.abspath(f"{dst_dir}/{rid}.mp4")}
    for f in (f"innesto/misure/{rid}.json", f"innesto/revisioni/{rid}.json"):
        if os.path.exists(f) and not os.path.exists(f + ".prima27"):
            shutil.copy(f, f + ".prima27")
    m = MIS.misura(r); m["id"] = rid
    json.dump(m, open(f"innesto/misure/{rid}.json", "w"), ensure_ascii=False, indent=1)
    rub = revisori.carica_rubrica("chi-era")
    a = ACC[acc]
    titolo = f"{NOME[acc]} {n} - {via}"
    rc = revisori.rivedi_contenuto(rub, a["nome"], titolo, "", mat["narration"], did, [fonti], a.get("zone"))
    rr = revisori.rivedi_reel(rub, a["nome"], r["file"], m, apertura=a["apertura"] if a.get("con_quartiere") else None)
    blocchi = [] if m["regola_nomi"]["ok"] is not False else [m["regola_nomi"]["perche"]]
    blocchi += regole.blocchi_dai_fatti(rc)
    esito, motivi = regole.esito(rc["voto"], rr["voto"], 0, blocchi)
    out = {"id": rid, "rubrica": "chi-era", "account": acc, "file": r["file"], "titolo": titolo, "contenuto": rc, "reel": rr,
           "blocchi": blocchi, "esito": esito, "motivi": motivi, "avvisi_codice": m["avvisi"], "quando": time.strftime("%Y-%m-%d %H:%M"),
           "rifatto": "27 novembre: voce nuova (apertura «quartiere», fatti corretti, domanda finale nuova)"}
    json.dump(out, open(f"innesto/revisioni/{rid}.json", "w"), ensure_ascii=False, indent=1)
    return out, m


if __name__ == "__main__":
    R = Registro()
    lista = json.load(open("coda/coda.json"))
    L = json.load(open("coda/lancio.json"))
    for slug in sys.argv[1:]:
        o, m = uno(slug)
        rid = o["id"]
        print(f"{rid}: contenuto {o['contenuto']['voto']} reel {o['reel']['voto']} → {o['esito']}"
              f"{' | blocchi: ' + '; '.join(o['blocchi']) if o['blocchi'] else ''}", flush=True)
        for k in ("contenuto", "reel"):
            for x in o[k].get("modifiche", [])[:2]:
                print(f"   {k}: {x.get('cosa', x)}"[:220], flush=True)
        if R.righe[rid]["stato"] == "da modificare":
            R.cambia(rid, "in produzione", "rifatto il 27 novembre (voce nuova)")
            R.cambia(rid, "da valutare", "montaggio nuovo pronto")
        if o["esito"] == "coda":
            durata, corr = PC.anteprima(o["file"], m, f"coda/v/{rid}.mp4", f"coda/p/{rid}.jpg")
            it = PC.scheda(o, m, durata, corr)
            vecchio = next((x for x in lista if x["id"] == rid), None)
            it["versione"] = (vecchio or {}).get("versione", 1) + (1 if vecchio else 0)
            it["origine"] = "rifatto il 27 novembre: voce nuova con «quartiere» in apertura o il fatto corretto"
            lista = [x for x in lista if x["id"] != rid] + [it]
            R.cambia(rid, "materiali", "revisori: in coda"); R.cambia(rid, "da confermare", "in coda")
            for a, v in L.items():
                for g in v["giorni"]:
                    s = g.get("slot") or {}
                    if s.get("id") == rid:
                        s.update(livello="da confermare", stato_reel="da confermare", nota="rifatto il 27 novembre")
                        it["lancio"], it["lancio_ord"] = f"Esce {g['giorno']}", int("2026" + "".join(f"{int(x):02d}" for x in reversed(g["giorno"].split()[1].split("/"))))
        else:
            R.cambia(rid, "da modificare", "revisori dopo il rifacimento del 27 novembre: " + "; ".join(o["motivi"])[:200])
        R.salva()
        json.dump(lista, open("coda/coda.json", "w"), ensure_ascii=False, indent=1)
        json.dump(L, open("coda/lancio.json", "w"), ensure_ascii=False, indent=1)
    print("in coda:", len(lista))
```

## `macchina/innesto/caroselli27.py`

```python
"""Caroselli di Chi era? rifatti il 27 novembre dopo le note di Riccardo nella coda: nuova striscia, scheda
(versione + 1, didascalia, nota in testa ai motivi), registro da modificare → da confermare.
Uso: python3 innesto/caroselli27.py"""
import json, os, sys
os.chdir("/home/claude/macchina")
sys.path.insert(0, "codice"); sys.path.insert(0, "innesto")
import registro as reg
from racconti_in_coda import striscia

NOTE = {
    "chi-era-garbatella-4-carosello": "Rifatto il 27 novembre dopo la tua nota («immagine al contrario, slide 4»): la foto della Garbatella era girata di 90 gradi anche nel magazzino; raddrizzata lì.",
    "chi-era-ostia-3-carosello": "Rifatto il 27 novembre dopo la tua nota: domanda nuova, «Secondo te, Roma è diventata una città di mare?» (prima: il trenino per Ostia).",
    "chi-era-primavalle-4-carosello": "Rifatto il 27 novembre dopo la tua nota: domanda nuova, «Qual è il tuo angolo preferito della Pineta Sacchetti?» (prima: che cosa ci faresti in una villa sulla collina).",
    "chi-era-torrino-3-carosello": "Rifatto il 27 novembre dopo la tua nota: domanda nuova, «Ti piace l'obelisco di Marconi, o l'avresti abbattuto?» (prima: che cosa vedi passando sotto l'obelisco).",
}
C = json.load(open("coda/coda.json")); R = reg.Registro()
for cid, nota in NOTE.items():
    d = "caroselli/out/racconti/" + cid[: -len("-carosello")]
    n = striscia(d, cid)
    it = next(x for x in C if x["id"] == cid)
    it["versione"] = it.get("versione", 1) + 1
    it["didascalia"] = open(f"{d}/didascalia.txt").read()
    it["schede"] = n; it["sottotitolo"] = f"Carosello · {n} schede"
    it["motivi_contenuto"] = [nota] + [m for m in it.get("motivi_contenuto", []) if not m.startswith("Rifatto il 27 novembre")]
    if R.righe[cid]["stato"] == "da modificare":
        R.cambia(cid, "da valutare", "rifatto il 27 novembre dopo la nota di Riccardo")
        R.cambia(cid, "materiali", "carosello rifatto in codice"); R.cambia(cid, "da confermare", "in coda, versione nuova")
    print(cid, n, "schede, versione", it["versione"], R.righe[cid]["stato"])
R.salva()
json.dump(C, open("coda/coda.json", "w"), ensure_ascii=False, indent=1)
```

