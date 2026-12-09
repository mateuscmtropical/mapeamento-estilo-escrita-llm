# Seleção final dos estudos (16/11/2026)

Objetivo: selecionar cerca de 5 dos 15 estudos incluídos para a análise aprofundada, em razão do volume e do prazo da disciplina. Decisão metodológica registrada no `decisoes.md` (seção "Seleção final dos estudos").

- Entrada: os 15 textos em `../../etapa-2/extracao/texto/<id>.txt`, um agente por artigo e por modelo.
- Prompt literal: `prompt-avaliacao.md` (os campos `{TEXTO}`, `{ARQUIVO}` e `{SAIDA}` mudam por execução). Cada agente lê só o prompt e o texto do artigo.
- Escala: nota 0, 1 ou 2 para cada uma das 4 perguntas (soma de 0 a 8), com trecho literal e página. O campo `foco_em_estilo` (central, parte ou lateral) não entra na nota.
- Painel (exceção definida à regra de subagente em Sonnet): Haiku 5.5 em `max`, Sonnet 5.5 em `xhigh`, Opus 5.5 e Fable 5.2 em `high`. Agentes do Claude Code, em lotes de 3. Esforços escolhidos pelo índice do Artificial Analysis (`../../etapa-2/teste-resumo-modelos/artificial-analysis.md`).
- Saídas: `saidas/<modelo>/<id>.json`.
- Conferência por script: o trecho existe no texto, a página bate, o JSON é válido, o `arquivo` bate com o nome e a soma das notas bate com `nota_total`.
- Escolha: cada modelo ordena os 15, vale a média dos postos, empate pela soma das notas, no máximo 3 estudos com o mesmo rótulo principal de Q1, entram os 5 primeiros. Segunda rodada só se o empate cair no 5º lugar. A concordância entre os modelos (correlação dos postos) é reportada. Em caso limítrofe no top 5 (`ieee-003` ou `ieee-079`), a decisão cabe ao pesquisador.
- Regra: o prompt não muda depois de ver as notas. Se a saída vier quebrada, repete só aquele agente.

## Limites

- Os agentes não confirmam o próprio esforço.
- Uma execução por modelo e por artigo.
- A escala mede a completude da informação no artigo, não a qualidade da pesquisa.
- O texto é o extraído do PDF, e tabelas podem sair embaralhadas.

## Execuções

- Haiku 5.5 `max`, em 2 levas (por limitação de hardware): leva 1 com 8 artigos, disparada em 16/11/2026 às 22:55 (conferida: 8 de 8 sem problema), e leva 2 com 7, disparada às 23:03 (conferida: 15 de 15 sem problema). Saídas em `saidas/haiku-max/`. O agente do `ieee-047` consultou o advisor duas vezes, o que não foi proibido, e os demais não consultaram. Conferência com `python -I conferir.py haiku-max`.
- Sonnet 5.5 `xhigh`, em 2 levas: leva 1 com 8 artigos, disparada em 16/11/2026 às 23:13, e leva 2 com 7, depois que a 1 terminar. A ordem de cada agente proíbe o advisor (o prompt não mudou). Saídas em `saidas/sonnet-xhigh/`. Leva 1 conferida (7 de 8 sem problema). O `acm-021` veio com a página da Q4 errada, então a 1ª tentativa ficou em `acm-021-1a-tentativa.json` e o agente foi repetido. A leva 2 (7 artigos mais essa repetição) foi disparada às 23:15 e terminou, conferida (15 de 15 sem problema).
- Opus 5.5 `high`, em 2 levas: leva 1 com 8 artigos, disparada em 16/11/2026 às 23:18, e leva 2 com 7, depois que a 1 terminar. Mesma ordem do Sonnet (sem advisor, prompt sem mudança). Saídas em `saidas/opus-high/`. Leva 1 conferida (8 de 8 sem problema). Leva 2 disparada às 23:20, terminou e foi conferida (15 de 15 sem problema).
- Fable 5.2 `high`, em 2 levas: leva 1 com 8 artigos, disparada em 16/11/2026 às 23:22, e leva 2 com 7, depois que a 1 terminar. Mesma ordem do Sonnet e do Opus (sem advisor, prompt sem mudança). Saídas em `saidas/fable-high/`. Leva 1 conferida (8 de 8 sem problema). Leva 2 disparada às 23:24, terminou e foi conferida (15 de 15 sem problema).

## Resultado

- Ranking bruto com `python -I ranking.py` (média dos postos dos 4 modelos, desempate pela soma, no máximo 3 por rótulo de Q1): `ieee-004`, `ieee-024`, `ieee-033`, `ieee-085` e `acm-021`, com `acm-010` em 6º (mesma soma de 31, posto médio 4,88 contra 4,75).
- Decisão final (18/11/2026): durante a leitura inicial, o `ieee-085` foi considerado de baixa qualidade e sem aderência ao tema (chatbot espiritual, `foco_em_estilo = parte` em 3 de 4 modelos). Optou-se por substituí-lo pelo 6º colocado, `acm-010` (pastiche literário de autores reais, `foco_em_estilo = central` nos 4 modelos e mais aderente ao objetivo). Os 5 selecionados finais são `ieee-004`, `ieee-024`, `ieee-033`, `acm-021` e `acm-010` (3 de prompting e 2 de ajuste fino), com PDFs copiados em `../artigos/`. Detalhes e limites constam no `diario.md` (16/11 e 18/11/2026).
- Arquivos extras: `conferir.py` (confere cada saída), `ranking.py` (calcula o ranking) e `saidas/sonnet-xhigh/acm-021-1a-tentativa.json` (1ª tentativa do Sonnet no `acm-021`, com a página da Q4 errada, substituída por nova execução).
