"""Nomi leggibili delle squadre, etichette delle categorie e vie dei campi (prima scritti per Montesacro, poi usati per tutti i quartieri)."""
import json
import os
import re

import config
from lnd import squadra

alias = json.load(open(os.path.join(config.DATI_FISSI, 'club.json')))['alias']
BASE = ('PULCINI', 'PRIMI CALCI', 'ESORDIENTI', 'PICCOLI')

def club(n):
    k, _ = squadra(n); return alias.get(k, k)

# --- nomi leggibili
NOMI = {'FIDENE': 'Fidene', 'ACTIVE NETWORK FUTSAL': 'Active Network Futsal', 'DON BOSCO NUOVO SALARIO': 'Don Bosco Nuovo Salario', 'ASD ACTIVE NETWORK FUTSAL': 'Active Network Futsal', 'DON BOSCO NUOVO SALAR': 'Don Bosco Nuovo Salario',
        'T-CALCIO': 'T-Calcio', 'TOR DI QUINTO USD': 'Tor di Quinto', 'ACADEMY T.T.T. PRO': 'Academy TTT Pro',
        'C.S.V. BREDA S.S.D.R.L': 'CSV Breda', 'C.S.V. BREDA': 'CSV Breda', 'CAMPUS EUR 1960': 'Campus EUR 1960', 'FB5 TEAM ROME': 'FB5 Team Rome', '1983 ROMA 3Z HISTORY': '1983 Roma 3Z History',
        'LONGARINA TSS 1944': 'Longarina TSS 1944', 'S. FRANCESCA CABRINI 98': 'Santa Francesca Cabrini 98', 'ACCADEMIA ATL. LODIGIANI': 'Accademia Atletico Lodigiani',
        'ACR FOOTBALL CLUB': 'ACR Football Club', 'VJS VELLETRI': 'VJS Velletri', 'AUTENTICA ROMA A RL': 'Autentica Roma', 'CINQUESTELLESPORT AR.L': 'Cinquestellesport',
        'CINQUESTELLESPORT': 'Cinquestellesport', 'ALBALONGA SSD A R.L': 'Albalonga', 'CITTA DI FIANO': 'Città di Fiano'}
LOCALI_NOTI = {'FIDENE', 'ASD ACTIVE NETWORK FUTSAL', 'DON BOSCO NUOVO SALAR', 'T-CALCIO'}
PICCOLE = {'di', 'de', 'del', 'della', 'dei', 'a', 'e', 'in'}
def bello(n):
    k = squadra(n)[0]
    k = re.sub(r'^(A\.?S\.?D\.?|ASD)\s+', '', k)
    if k in NOMI: return NOMI[k]
    if club(n) in NOMI and club(n) in LOCALI_NOTI: return NOMI[club(n)]
    k2 = re.sub(r'\s+(A\s*R\.?L\.?|AR\.?L\.?|USD|S\.?S\.?D\.?R\.?L\.?)$', '', k).strip()
    if k2 in NOMI: return NOMI[k2]
    out = []
    for i, w in enumerate(k2.split()):
        if re.fullmatch(r'[0-9]+', w) or re.fullmatch(r'[A-Z]*\d+[A-Z]*', w): out.append(w)
        elif '.' in w and len(w) <= 6: out.append(w)
        elif i and w.lower() in PICCOLE: out.append(w.lower())
        else: out.append(w.capitalize())
    s = ' '.join(out).replace('Citta ', 'Città ')
    return s

# --- categorie
def categoria(nome):
    n = nome.upper().replace('"', '')
    FISSE = {'ECCELLENZA': ('Eccellenza', 0), 'PROMOZIONE': ('Promozione', 1), 'PRIMA CATEGORIA': ('Prima categoria', 2),
             'SECONDA CATEGORIA': ('Seconda categoria', 3), 'TERZA CATEGORIA ROMA': ('Terza categoria', 4),
             'C5 MASC SERIE C1': ('Calcio a 5 · Serie C1', 5), 'C5 MASC SERIE C2': ('Calcio a 5 · Serie C2', 6),
             'CALCIO A 5 SERIE D ROMA': ('Calcio a 5 · Serie D', 7), 'ECCELLENZA FEMMINILE': ('Eccellenza femminile', 8),
             'PROMOZIONE FEMMINILE': ('Promozione femminile', 9), 'C5 FEMMINILE SERIE C': ('Calcio a 5 femminile · Serie C', 10),
             'CALCIO A 5 FEMM. SERIE D ROMA': ('Calcio a 5 femminile · Serie D', 11)}
    n1 = re.sub(r'\s+', ' ', n).strip()
    if n1 in FISSE: return FISSE[n1]
    if n1.startswith('COPPA') or n1.startswith('PRELIM'): return (nome.title(), 15)
    eta = int(re.search(r'UNDER (\d\d)', n1).group(1)) if re.search(r'UNDER (\d\d)', n1) else 19
    c5 = 'C5' in n1 or 'CALCIO A 5' in n1
    fem = 'FEMM' in n1
    if 'ECCELLENZA' in n1: liv, lr = 'regionale Eccellenza', 0
    elif 'PROV' in n1: liv, lr = 'provinciale', 2
    else: liv, lr = 'regionale', 1
    b = ' B' if ('FASCIA B' in n1 or 'UNDER 19 B' in n1) else ''
    if c5:
        lab = f"Calcio a 5{' femminile' if fem else ''} · " + ('Juniores' + b if 'JUNIORES' in n1 else f'Under {eta}' + (' Eccellenza' if lr == 0 else ''))
        if 'JUNIORES' in n1: eta = 19
    elif fem:
        lab = f'Under {eta} femminile'
    else:
        lab = f'Under {eta} {liv}{b}'
    rank = 20 + (21 - eta) * 10 + (5 if c5 else 0) + (7 if fem else 0) + lr + (0.5 if b else 0)
    return (lab, rank)

def via(a):
    s = a.split(',')[0].strip()
    s = re.sub(r'\s+(\d+\w*(/\d+)?|SNC)$', '', s)
    w = s.split()
    t = ' '.join([w[0].lower()] + [x.lower() if x.lower() in PICCOLE else x.capitalize() for x in w[1:]])
    return t.replace("Dell'ateneo", "dell'Ateneo").replace('Attily', 'Attilj')
