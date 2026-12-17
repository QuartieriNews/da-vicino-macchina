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
