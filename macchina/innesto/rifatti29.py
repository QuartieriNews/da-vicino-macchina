"""29 novembre 2026 (copia di rifatti27 con più account): i reel di Chi era? rifatti (voce nuova con «quartiere Prati» in apertura o con il fatto corretto)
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
CARTELLA = {"primavalle": "chi-era-14-primavalle", "torre-angela": "chi-era-06-torreangela", "prati": "chi-era-01-prati", "centocelle": "chi-era-05-centocelle", "garbatella": "chi-era-08-garbatella", "monteverde": "chi-era-12-monteverde"}
NOME = {"primavalle": "Primavalle", "torre-angela": "Torre Angela", "prati": "Prati", "centocelle": "Centocelle", "garbatella": "Garbatella", "monteverde": "Monteverde"}
IA = re.compile(r"^.*(con l'IA|realizzat[oaie] con l'IA|intelligenza artificiale).*$\n?", re.M | re.I)


def didascalia_vecchia(acc, n):
    t = open(f"innesto/estratti/{CARTELLA[acc]}/Didascalie - {NOME[acc]}.txt").read()
    m = re.search(rf"=== {NOME[acc]} {n} · (.*?) ===\n(.*?)(?=\n=== |\Z)", t, re.S)
    return m.group(1).strip(), m.group(2).strip()


def uno(slug):
    acc, n = slug.rsplit("_", 1)
    acc = {"torreangela": "torre-angela"}.get(acc, acc)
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
        if os.path.exists(f) and not os.path.exists(f + ".prima29"):
            shutil.copy(f, f + ".prima29")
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
           "rifatto": "29 novembre: voce nuova dopo la nota di Riccardo"}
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
            R.cambia(rid, "in produzione", "rifatto il 29 novembre (voce nuova)")
            R.cambia(rid, "da valutare", "montaggio nuovo pronto")
        if o["esito"] == "coda":
            durata, corr = PC.anteprima(o["file"], m, f"coda/v/{rid}.mp4", f"coda/p/{rid}.jpg")
            it = PC.scheda(o, m, durata, corr)
            vecchio = next((x for x in lista if x["id"] == rid), None)
            it["versione"] = (vecchio or {}).get("versione", 1) + (1 if vecchio else 0)
            it["origine"] = "rifatto il 29 novembre dopo la tua nota: voce nuova"
            lista = [x for x in lista if x["id"] != rid] + [it]
            R.cambia(rid, "materiali", "revisori: in coda"); R.cambia(rid, "da confermare", "in coda")
            for a, v in L.items():
                for g in v["giorni"]:
                    s = g.get("slot") or {}
                    if s.get("id") == rid:
                        s.update(livello="da confermare", stato_reel="da confermare", nota="rifatto il 29 novembre")
                        it["lancio"], it["lancio_ord"] = f"Esce {g['giorno']}", int("2026" + "".join(f"{int(x):02d}" for x in reversed(g["giorno"].split()[1].split("/"))))
        else:
            R.cambia(rid, "da modificare", "revisori dopo il rifacimento del 29 novembre: " + "; ".join(o["motivi"])[:200])
        R.salva()
        json.dump(lista, open("coda/coda.json", "w"), ensure_ascii=False, indent=1)
        json.dump(L, open("coda/lancio.json", "w"), ensure_ascii=False, indent=1)
    print("in coda:", len(lista))
