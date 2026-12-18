import sys, csv
sys.path.insert(0, '.')
from assegna import account
righe = []
for r in csv.reader(open('fb/coord.tsv'), delimiter='\t'):
    if len(r) < 6 or not r[1]:
        continue
    acc, zona, d = account(float(r[1]), float(r[2]), soglia=1.6)
    righe.append((acc or '-', zona, d, r[3], r[4], r[5], r[0]))
righe.sort(key=lambda x: (x[0], x[3]))
for x in righe:
    if x[0] != '-':
        print('\t'.join(map(str, x)))
print('--- fuori soglia:', sum(1 for x in righe if x[0]=='-'))
