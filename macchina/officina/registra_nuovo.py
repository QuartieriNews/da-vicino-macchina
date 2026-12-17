"""Officina: mette nel registro un reel nuovo appena montato e prepara i file come per i reel rifatti.

  python3 registra_nuovo.py <id> <account> <rubrica> "<titolo>" <video.mp4> <soggetto> <didascalia.txt>

Copia il video in /home/claude/macchina/innesto/rifatti/<id>/<id>.mp4 (pacco.py lo prende da lì), scrive accanto
didascalia.txt e porta il registro da «soggetto verificato» a «da valutare».
"""
import os, shutil, sys
sys.path.insert(0, "/home/claude/macchina/codice")
CWD = os.getcwd()
os.chdir("/home/claude/macchina")
import registro as reg

def main(i, acc, rub, tit, mp4, sog, dida):
    mp4, dida = os.path.join(CWD, mp4), os.path.join(CWD, dida)
    d = f"/home/claude/macchina/innesto/rifatti/{i}"; os.makedirs(d, exist_ok=True)
    shutil.copy(mp4, f"{d}/{i}.mp4"); shutil.copy(dida, f"{d}/didascalia.txt")
    R = reg.Registro()
    if i not in R.righe:
        R.aggiungi({"id": i, "account": acc, "rubrica": rub, "formato": "reel", "titolo": tit, "stato": "soggetto verificato",
                    "origine": "officina, puntata nuova", "soggetto": sog, "file": {"originale": f"{d}/{i}.mp4"}})
        R.cambia(i, "in produzione", "officina: copione, voce, immagini")
        R.cambia(i, "da valutare", "officina: montaggio pronto")
        R.salva()
    print("registrato", i, R.righe[i]["stato"])

if __name__ == "__main__":
    main(*sys.argv[1:8])
