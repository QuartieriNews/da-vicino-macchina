"""Coda di produzione: persone tenute (Tenere? != No) e confermate nei 4 fogli fatti da Riccardo."""
import json, re, unicodedata
from openpyxl import load_workbook

SHEETS = ["Prati", "Trieste-Salario", "Montesacro", "Ostia"]
ASLUG = {"Prati": "prati", "Trieste-Salario": "trieste", "Montesacro": "montesacro", "Ostia": "ostia"}

def slugify(s):
    s = unicodedata.normalize("NFD", re.sub(r"\(.*?\)|«.*?»", " ", s))
    s = "".join(c for c in s if unicodedata.category(c) != "Mn").lower()
    return "-".join(re.sub(r"[^a-z0-9 ]", " ", s).split())

wb = load_workbook("/home/claude/vip/selection/riccardo.xlsx", data_only=True)
queue, skipped = [], {}
for sh in SHEETS:
    ws = wb[sh]
    head = [c.value for c in ws[4]]
    col = {h: i for i, h in enumerate(head) if h}
    kept = tbc = no = 0
    for row in ws.iter_rows(min_row=5, values_only=True):
        nome = row[col["Nome"]]
        if not nome:
            continue
        ten = (row[col["Tenere?"]] or "").strip()
        aff = (row[col["Affidabilità"]] or "").strip()
        if ten.lower() == "no":
            no += 1; continue
        if aff != "Confermato":
            tbc += 1; continue
        kept += 1
        g = lambda k: (row[col[k]] if k in col and row[col[k]] is not None else "")
        queue.append(dict(area=sh, slug=f"vip-{ASLUG[sh]}-{slugify(nome)}", nome=nome, anni=str(g("Anni")), categoria=g("Categoria"),
                          chi_e=g("Chi è"), zona=g("Zona"), legame=g("Legame col quartiere"), fatto=g("Esordi e fatto curioso"),
                          fonti=[u for u in str(g("Fonti")).split("\n") if u.strip()], citazione=g("Citazione dalla fonte"),
                          trovato=g("Trovato da"), note=g("Note"), tenere=ten))
    skipped[sh] = dict(tenuti_confermati=kept, da_verificare_saltati=tbc, no=no)
json.dump(queue, open("queue.json", "w"), ensure_ascii=False, indent=1)
print(json.dumps(skipped, ensure_ascii=False))
print(len(queue), "in coda")
for q in queue:
    print(f"{q['area'][:8]:8} | {q['nome'][:30]:30} | {q['categoria'][:12]:12} | {q['trovato'][:8]:8} | {q['tenere']}")
