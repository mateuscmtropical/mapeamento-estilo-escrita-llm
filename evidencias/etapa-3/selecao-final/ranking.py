"""Ranking final da selecao dos 5 estudos (regras do decisoes.md, secao "Selecao final").

Uso: python -I ranking.py

1. Cada modelo ordena os 15 pela nota total (empate no mesmo posto, posto medio).
2. Vale a media dos 4 postos. Desempate pela soma das notas dos 4 modelos.
3. No maximo 3 estudos com o mesmo rotulo principal de Q1 (rotulo mais citado
   entre os modelos, empate marcado). Entram os 5 primeiros.
4. Mostra a concordancia (Spearman) entre cada par de modelos.
"""
import json
import os
import sys
from collections import Counter

sys.stdout.reconfigure(encoding='utf-8')

BASE = os.path.dirname(os.path.abspath(__file__))
SAIDAS = os.path.join(BASE, 'saidas')
IDS = ['ieee-003', 'acm-001', 'ieee-004', 'acm-006', 'ieee-024', 'acm-010', 'ieee-033', 'acm-021',
       'ieee-041', 'acm-027', 'ieee-047', 'acm-029', 'ieee-074', 'ieee-079', 'ieee-085']
MODELOS = ['haiku-max', 'sonnet-xhigh', 'opus-high', 'fable-high']
CAP = 3
N_ESCOLHIDOS = 5

D = {m: {i: json.load(open(os.path.join(SAIDAS, m, i + '.json'), encoding='utf-8')) for i in IDS}
     for m in MODELOS}


def total(m, i):
    return D[m][i]['nota_total']


def postos(m):
    t = {i: total(m, i) for i in IDS}
    return {i: 1 + sum(1 for j in IDS if t[j] > t[i]) + (sum(1 for j in IDS if t[j] == t[i]) - 1) / 2
            for i in IDS}


R = {m: postos(m) for m in MODELOS}


def rotulo(i):
    c = Counter(D[m][i]['rotulo_q1_principal'] for m in MODELOS).most_common()
    empate = len(c) > 1 and c[0][1] == c[1][1]
    return c[0][0], empate, dict(c)


def spearman(a, b):
    n = len(IDS)
    ma, mb = sum(R[a].values()) / n, sum(R[b].values()) / n
    cov = sum((R[a][i] - ma) * (R[b][i] - mb) for i in IDS)
    return cov / (sum((R[a][i] - ma) ** 2 for i in IDS) * sum((R[b][i] - mb) ** 2 for i in IDS)) ** .5


linhas = sorted(((sum(R[m][i] for m in MODELOS) / len(MODELOS), -sum(total(m, i) for m in MODELOS), i)
                 for i in IDS))

print('pos  id        notas H/S/O/F   soma  posto medio  rotulo Q1 (mais citado)        entra')
contagem = Counter()
escolhidos = []
for pos, (pm, ns, i) in enumerate(linhas, 1):
    rot, empate, todos = rotulo(i)
    if len(escolhidos) < N_ESCOLHIDOS and contagem[rot] < CAP:
        contagem[rot] += 1
        escolhidos.append(i)
        status = 'SIM'
    elif len(escolhidos) < N_ESCOLHIDOS:
        status = 'nao (cap de rotulo)'
    else:
        status = ''
    notas = '/'.join(str(total(m, i)) for m in MODELOS)
    print(f"{pos:2}   {i:9} {notas:14} {-ns:4}   {pm:6.2f}       {rot + (' (EMPATE ' + str(todos) + ')' if empate else ''):30} {status}")

print('\nEscolhidos:', escolhidos)
print('Rotulos entre os escolhidos:', dict(contagem))
corte = linhas[N_ESCOLHIDOS - 1], linhas[N_ESCOLHIDOS]
print('5o e 6o na ordem bruta: %s (posto %.2f, soma %d) e %s (posto %.2f, soma %d)' %
      (corte[0][2], corte[0][0], -corte[0][1], corte[1][2], corte[1][0], -corte[1][1]))
print('Empate no 5o lugar (posto medio e soma iguais)?',
      corte[0][0] == corte[1][0] and corte[0][1] == corte[1][1])

print('\nConcordancia (Spearman dos postos):')
for k, a in enumerate(MODELOS):
    for b in MODELOS[k + 1:]:
        print(f'  {a} x {b}: {spearman(a, b):.2f}')

print('\nNotas diferentes entre modelos (de 60 por par):')
for k, a in enumerate(MODELOS):
    for b in MODELOS[k + 1:]:
        dif = sum(1 for i in IDS for q in (1, 2, 3, 4) if D[a][i][f'q{q}_nota'] != D[b][i][f'q{q}_nota'])
        print(f'  {a} x {b}: {dif}')

print('\nFoco em estilo por modelo (H/S/O/F):')
for i in IDS:
    print(' ', i, '/'.join(D[m][i]['foco_em_estilo'] for m in MODELOS))
