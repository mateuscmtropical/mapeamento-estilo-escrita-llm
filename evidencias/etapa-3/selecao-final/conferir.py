"""Confere as saidas da selecao final (uma pasta de modelo por vez).

Uso: python -I conferir.py <pasta-do-modelo>   (ex.: haiku-max)

Para cada artigo: JSON valido, 19 chaves, 'arquivo' igual ao nome, notas 0 a 2,
soma igual a nota_total, rotulo e foco validos, evidencia copiada literalmente do
texto e na pagina indicada, ultima pagina lida.
"""
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

BASE = os.path.dirname(os.path.abspath(__file__))
TEXTOS = os.path.join(BASE, '..', '..', 'etapa-2', 'extracao', 'texto')
IDS = ['ieee-003', 'acm-001', 'ieee-004', 'acm-006', 'ieee-024', 'acm-010', 'ieee-033', 'acm-021',
       'ieee-041', 'acm-027', 'ieee-047', 'acm-029', 'ieee-074', 'ieee-079', 'ieee-085']
ROTULOS = {'prompting', 'ajuste fino', 'recuperação', 'transferência de estilo', 'agente',
           'treino do zero', 'outra'}
FOCOS = {'central', 'parte', 'lateral'}
CHAVES = ['arquivo', 'rotulo_q1_principal', 'foco_em_estilo',
          'q1_nota', 'q1_evidencia', 'q1_pagina', 'q2_nota', 'q2_evidencia', 'q2_pagina',
          'q3_nota', 'q3_evidencia', 'q3_pagina', 'q4_nota', 'q4_evidencia', 'q4_pagina',
          'nota_total', 'ultima_pagina_lida', 'modelo_id', 'observacao']


def norm(s):
    for a, b in (('“', '"'), ('”', '"'), ('‘', "'"), ('’', "'"), ('­', ''),
                 ('ﬁ', 'fi'), ('ﬂ', 'fl'), ('–', '-'), ('—', '-'), (' ', ' ')):
        s = s.replace(a, b)
    return re.sub(r'\s+', '', s)


def paginas(id_):
    raw = open(os.path.join(TEXTOS, id_ + '.txt'), encoding='utf-8', errors='replace').read()
    partes = re.split(r'\[\[página (\d+)\]\]', raw)
    return {int(partes[i]): norm(partes[i + 1]) for i in range(1, len(partes), 2)}


def main(pasta):
    saidas = os.path.join(BASE, 'saidas', pasta)
    print('pasta:', pasta)
    print('id        total q1 q2 q3 q4  rotulo                   foco     ult/max  problemas')
    for id_ in IDS:
        caminho = os.path.join(saidas, id_ + '.json')
        if not os.path.exists(caminho):
            print(f'{id_:9} FALTA o arquivo')
            continue
        probs = []
        try:
            d = json.load(open(caminho, encoding='utf-8'))
        except Exception as e:
            print(f'{id_:9} JSON INVALIDO: {e}')
            continue
        pg = paginas(id_)
        maxpg = max(pg) if pg else 0
        if set(d) != set(CHAVES):
            probs.append(f'chaves: faltam {sorted(set(CHAVES) - set(d))}, sobram {sorted(set(d) - set(CHAVES))}')
        if d.get('arquivo') != id_:
            probs.append(f"arquivo={d.get('arquivo')!r}")
        notas = []
        for q in (1, 2, 3, 4):
            n = d.get(f'q{q}_nota')
            ev = d.get(f'q{q}_evidencia') or ''
            p = d.get(f'q{q}_pagina')
            notas.append(n)
            if n not in (0, 1, 2) or isinstance(n, bool):
                probs.append(f'q{q} nota invalida {n!r}')
                continue
            if n == 0:
                if ev or p not in (0, None):
                    probs.append(f'q{q} nota 0 com evidencia ou pagina')
                continue
            if not ev:
                probs.append(f'q{q} sem evidencia')
                continue
            if len(ev.split()) > 40:
                probs.append(f'q{q} evidencia com mais de 40 palavras')
            ne = norm(ev)
            onde = sorted(k for k, v in pg.items() if ne in v)
            if not onde:
                probs.append(f'q{q} TRECHO NAO EXISTE no texto')
            elif p not in onde:
                probs.append(f'q{q} pagina {p} mas o trecho esta em {onde}')
        if all(isinstance(n, int) for n in notas) and sum(notas) != d.get('nota_total'):
            probs.append(f"soma {sum(notas)} != nota_total {d.get('nota_total')}")
        if d.get('rotulo_q1_principal') not in ROTULOS:
            probs.append(f"rotulo {d.get('rotulo_q1_principal')!r}")
        if d.get('foco_em_estilo') not in FOCOS:
            probs.append(f"foco {d.get('foco_em_estilo')!r}")
        ult = d.get('ultima_pagina_lida')
        if not isinstance(ult, int) or ult < maxpg - 1:
            probs.append(f'leu ate {ult}, o texto vai ate {maxpg}')
        print(f"{id_:9} {d.get('nota_total')!s:5} " + ' '.join(f'{n!s:2}' for n in notas) +
              f"  {str(d.get('rotulo_q1_principal')):24} {str(d.get('foco_em_estilo')):8} {ult!s:>3}/{maxpg:<3}  " +
              ('; '.join(probs) if probs else 'ok'))


if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
