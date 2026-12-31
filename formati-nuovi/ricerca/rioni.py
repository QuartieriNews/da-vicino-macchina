"""rioni.py "<testo>" | <file di testo> … : un rione non e' un quartiere (Riccardo, 30/12/2026). Dice dove un testo chiama «quartiere» uno dei 22 rioni di Roma. Lo usa tools/consegna.py."""
import re,sys,os
RIONI=["Monti","Trevi","Colonna","Campo Marzio","Ponte","Parione","Regola","Sant'Eustachio","Pigna","Campitelli","Sant'Angelo","Ripa","Trastevere","Borgo","Esquilino","Ludovisi","Sallustiano","Castro Pretorio","Celio","Testaccio","San Saba","Prati"]
DOPO=r"(?! (?:Tiburtini|Milvio|Mammolo|Galeria|Linari|Molle|Nomentano|Fiscali|di (?:Nona|Pietralata|San Paolo|Creta|Cesano)))"   # Monti Tiburtini, Ponte Milvio, Prati Fiscali… sono altri posti
RX=re.compile(r"\b(?:quartiere|quartieri)\s+(?:di\s+|del\s+|dell['’]\s*)?(?:"+"|".join(r.replace("'","['’]") for r in RIONI)+r")\b"+DOPO,re.I)
DOPPI=[("Trieste","Salario"),("Eur","Torrino"),("Primavalle","Torrevecchia"),("Parioli","Flaminio"),("Fidene","Serpentara"),("San Basilio","Ponte Mammolo"),("Pigneto","Tor ?pignattara"),("Borghesiana","Finocchio"),("Ponte di Nona","Lunghezza"),("Spinaceto","Trigoria"),("Infernetto","(?:Casal )?Palocco"),("Pisana","Casetta Mattei"),("Ottavia","Palmarola"),("Trastevere","Testaccio"),("Nomentano","Bologna")]
R2=re.compile(r"\b(?:quartiere|rione|nel|nella|a|ad|all['’]|al|alla|vicino a)\s*(?:"+"|".join(f"{a}\\s?[-–/ ]\\s?{b}" for a,b in DOPPI)+r")\b(?!\s+da vicino)",re.I)   # due quartieri insieme: «nei quartieri Trieste e Salario» (Riccardo, 31/12/2026)
def errori(t): return [t[max(0,m.start()-25):m.end()+15].replace("\n"," ").strip() for m in R2.finditer(t)]+[t[max(0,m.start()-25):m.end()+15].replace("\n"," ").strip() for m in RX.finditer(t)]
if __name__=="__main__":
    E=[(a,e) for a in sys.argv[1:] for e in errori(open(a,encoding="utf8").read() if os.path.exists(a) else a)]
    print("\n".join(f"NOME DEL POSTO SBAGLIATO: «…{e}…»  ({os.path.basename(a)[:40]})" for a,e in E) or "a posto"); sys.exit(1 if E else 0)
