"""Giro dei revisori sui reel corretti il 16/12 (istruzione della regia del 16/12): controlli, volume, i due revisori
(trascrizione automatica dichiarata), regole; il reel va comunque in coda per Riccardo («da confermare») con voti e note,
tranne se finisce nel cestino. Risultati in lavoro/rivedi16.json.
Uso: TETTO_EUR=... python3 codice/rivedi16.py <id> [<id> ...]   (video in innesto/rifatti/<id>/<id>.mp4)"""
import json, os, sys
sys.path.insert(0, "codice")
import controlli, correzioni, registro as reg, regole, revisori
OUT = "lavoro/rivedi16.json"
res = json.load(open(OUT)) if os.path.exists(OUT) else {}
for i in sys.argv[1:]:
    R = reg.Registro(); riga = R.righe[i]
    video = f"innesto/rifatti/{i}/{i}.mp4"
    misure = controlli.controlla(video)
    corr = f"lavoro/giro16/{i}.mp4"; os.makedirs("lavoro/giro16", exist_ok=True)
    correzioni.correggi(video, misure, corr)
    misure = controlli.controlla(corr)
    rub = revisori.carica_rubrica(riga["rubrica"]); acc = revisori.account(riga["account"])
    voce = " ".join(s["t"] for s in misure["voce"]["segmenti"])
    rc = revisori.rivedi_contenuto(rub, acc["nome"], riga.get("titolo", ""), riga.get("sottotitolo", ""), voce,
                                   riga.get("didascalia", ""), None, acc.get("zone"), trascrizione=True)
    rr = revisori.rivedi_reel(rub, acc["nome"], corr, misure, apertura=acc["apertura"] if acc.get("con_quartiere") else None)
    blocchi = []
    ok, perche = regole.nome_in_apertura(misure, acc)
    if ok is False: blocchi.append(perche)
    blocchi += regole.blocchi_dai_fatti(rc)
    esito, motivi = regole.esito(rc["voto"], rr["voto"], 0, blocchi)
    res[i] = {"contenuto": rc["voto"], "reel": rr["voto"], "esito": esito, "motivi": motivi, "nome": perche,
              "fatti_dubbi": rc.get("fatti_dubbi", []), "modifiche": [m["cosa"] for x in (rc, rr) for m in x.get("modifiche", [])],
              "giudizio_contenuto": rc.get("giudizio", ""), "giudizio_reel": rr.get("giudizio", ""), "video": corr}
    json.dump(res, open(OUT, "w"), ensure_ascii=False, indent=1)
    print(i, rc["voto"], rr["voto"], esito, motivi, flush=True)
