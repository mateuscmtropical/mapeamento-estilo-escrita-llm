## Começando com as questões do artigo:

1. Quais abordagens são usadas para reproduzir o estilo de escrita de uma pessoa ou grupo com modelos de linguagem?
2. Quantos textos da pessoa ou do grupo são usados para o modelo aprender o estilo?
3. Quais modelos de linguagem são usados?
4. Como a fidelidade ao estilo é avaliada?

## Foram considerados buscas iniciais com os seguintes critérios:
- Artigos/papers publicados a partir de 2023.
- Língua inglesa e portuguesa.
- Considerando apenas conference papers e journals, e artigos completos.
- Fontes de coleta: IEEE Xplore e ACM Digital Library.

## String de busca:
Todas consideraram publicações a partir de 2023, em conferences e journals.

### 1ª variação:
- Bloco 1: 
```sh
"language model" OR "language models" OR "LLM" OR "LLMs" OR "SLM" OR "AI" OR "Artificial Intelligence"
```
- Bloco 2: 
```sh
"writing style" OR "author style" OR "authorial style"
OR "personalized text generation" OR "personalized generation"
OR "style imitation" OR "author imitation" OR "personal style"
OR "linguistic style"
```

Bloco 1 retornou:
- IEEE Xplore: 312.359 resultados (15/10/2026, campo All Metadata, filtros Conferences, Journals e 2023 a 2027)

Bloco 2 retornou:
- IEEE Xplore: 293 resultados (15/10/2026, campo All Metadata, filtros Conferences, Journals e 2023 a 2027)

Blocos 1 e 2 combinados (bloco 1 AND bloco 2) retornaram:
- IEEE Xplore: 171 resultados (15/10/2026, campo All Metadata, filtros Conferences, Journals e 2023 a 2027)

### 2ª variação (sinônimos de imitar estilo):
- Bloco 1: igual ao da 1ª variação
- Bloco 2: 
```sh
"stylistic imitation" OR "imitate writing style" OR "mimic writing style"
OR "mimicking style" OR "author style transfer" OR "style-controlled generation"
OR "writing voice" OR "ghostwriting"
```

Bloco 2 retornou:
- IEEE Xplore: 14 resultados (15/10/2026, campo All Metadata, filtros Conferences, Journals e 2023 a 2027)

Blocos 1 e 2 combinados retornaram:
- IEEE Xplore: 10 resultados (15/10/2026, campo All Metadata, filtros Conferences, Journals e 2023 a 2027)

### 3ª variação (personalização pelo usuário):
- Bloco 1: igual ao da 1ª variação
- Bloco 2: 
```sh
"personalized language model" OR "personalized LLM" OR "personalized text"
OR "user writing style" OR "user-specific style" OR "writing assistant"
OR "persona-based generation" OR "author-specific"
```

Bloco 2 retornou:
- IEEE Xplore: 85 resultados (15/10/2026, campo All Metadata, filtros Conferences, Journals e 2023 a 2027)

Blocos 1 e 2 combinados retornaram:
- IEEE Xplore: 52 resultados (15/10/2026, campo All Metadata, filtros Conferences, Journals e 2023 a 2027)

### Resumo das variações na IEEE Xplore (15/10/2026)

Cada variação foi buscada separadamente (bloco 1 AND bloco 2):

| Variação | Resultados |
|---|---|
| 1ª | 171 |
| 2ª | 10 |
| 3ª | 52 |

## Ajuste do bloco 1 (16/10/2026)

Por orientação de Ivanilton, o bloco 1 passou a conter apenas termos específicos de modelos de linguagem, removendo `"AI"` e `"Artificial Intelligence"`, por serem genéricos e retornarem artigos de moda, imagem e escrita à mão. Incluiu-se `"SLMs"`. A 2ª variação foi abandonada, mantendo-se o bloco 2 apenas nas variações 1 e 3. A busca permaneceu como bloco 1 AND bloco 2.

### 1ª variação (bloco 1 novo):
- Bloco 1: 
```sh
"language model" OR "language models" OR "LLM" OR "LLMs" OR "SLM" OR "SLMs"
```
- Bloco 2 (igual ao da 1ª variação acima): 
```sh
"writing style" OR "author style" OR "authorial style"
OR "personalized text generation" OR "personalized generation"
OR "style imitation" OR "author imitation" OR "personal style"
OR "linguistic style"
```

Bloco 1 novo retornou:
- IEEE Xplore: 56.261 resultados (16/10/2026, campo All Metadata, filtros Conferences, Journals e 2023 a 2027)

Bloco 2 retornou:
- IEEE Xplore: 294 resultados (16/10/2026, campo All Metadata, filtros Conferences, Journals e 2023 a 2027)

Blocos 1 e 2 combinados (bloco 1 novo AND bloco 2) retornaram:
- IEEE Xplore: 90 resultados (16/10/2026, campo All Metadata, filtros Conferences, Journals e 2023 a 2027)

### 3ª variação (bloco 1 novo):
- Bloco 1: 
```sh
"language model" OR "language models" OR "LLM" OR "LLMs" OR "SLM" OR "SLMs"
```
- Bloco 2 (igual ao da 3ª variação acima): 
```sh
"personalized language model" OR "personalized LLM" OR "personalized text"
OR "user writing style" OR "user-specific style" OR "writing assistant"
OR "persona-based generation" OR "author-specific"
```

Bloco 1 novo retornou:
- IEEE Xplore: 56.261 resultados (16/10/2026, campo All Metadata, filtros Conferences, Journals e 2023 a 2027)

Bloco 2 retornou:
- IEEE Xplore: 85 resultados (16/10/2026, campo All Metadata, filtros Conferences, Journals e 2023 a 2027)

Blocos 1 e 2 combinados (bloco 1 novo AND bloco 2) retornaram:
- IEEE Xplore: 32 resultados (16/10/2026, campo All Metadata, filtros Conferences, Journals e 2023 a 2027)

### Resumo (IEEE Xplore, 16/10/2026)

Blocos 1 e 2 combinados:

| Variação | Bloco 1 antigo | Bloco 1 novo |
|---|---|---|
| 1ª | 171 | 90 |
| 3ª | 52 | 32 |

- Os 82 (1ª) e 20 (3ª) que deixam de aparecer estão em `evidencias/etapa-1/ieee/teste-bloco-1-reduzido/perdidos.md`. Pelo título, quase todos tratam de outros assuntos.

## ACM Digital Library (21/10/2026)

Utilizou-se apenas a 1ª variação (bloco 1 novo AND bloco 2, conforme blocos acima). A 3ª foi abandonada.

Primeira busca, no campo All da ACM (que analisa o texto completo), filtro Since 2023 (E-Publication Date) e Journals e Proceedings buscados separados (marcados juntos retornam 0, pois a ACM combina filtros com AND):
- Bloco 1 novo: 40.416 (Journals 7.091 e Proceedings 33.325)
- Bloco 2: 1.938 (Journals 377 e Proceedings 1.561)
- Blocos 1 e 2 combinados: 1.384 (Journals 230 e Proceedings 1.154)

Como o resultado ficou muito acima do obtido na IEEE (90), a busca foi refeita no mesmo escopo da IEEE (título, resumo e palavras-chave), sem filtro de tipo.

### 1ª variação (bloco 1 novo), ACM em Title, Abstract e Keyword:
Consulta: `(Title:(bloco) OR Abstract:(bloco) OR Keyword:(bloco))` para cada bloco, ligados por AND.

Bloco 1 novo retornou:
- ACM: 20.095 resultados (21/10/2026, Title, Abstract e Keyword, Since 2023)

Bloco 2 retornou:
- ACM: 89 resultados (21/10/2026, Title, Abstract e Keyword, Since 2023)

Blocos 1 e 2 combinados (bloco 1 novo AND bloco 2) retornaram:
- ACM: 38 resultados (21/10/2026, Title, Abstract e Keyword, Since 2023): 34 Proceedings e 4 Journals

### Resumo (1ª variação, bloco 1 novo, 21/10/2026)

| Base | Resultados |
|---|---|
| IEEE Xplore | 90 |
| ACM | 38 |
| Total | 128 |

- Capturas em `evidencias/etapa-1/acm/bloco-1-reduzido/`.

## Decisões de 21/10/2026

- Apenas a 1ª variação (bloco 1 novo AND bloco 2). A 3ª foi abandonada.
- Early Access foi mantido fora dos filtros da IEEE.
- IEEE e ACM no mesmo escopo (IEEE em All Metadata, ACM em título, resumo e palavras-chave), sem corte por número de artigos ou citações: os 128 resultados entram na triagem.
- Ordem de cada lista: IEEE por Relevance, ACM pela ordem padrão da página (rótulo "Recency", que não é cronológica). A ACM não possui ordenação por relevância.
- Lista de trabalhos em `evidencias/etapa-1/lista-trabalhos.csv` (título, autores, venue, ano, tipo, DOI e resumo completo, extraídos da página de cada artigo). Identificou-se um trabalho repetido entre as bases (`ieee-038` e `acm-011`), resultando em 127 trabalhos únicos.
- PDFs baixados em `evidencias/etapa-1/artigos/`, nome `base-posição-sobrenome-ano.pdf`, pelo acesso da UTFPR no navegador. Foram obtidos 128 de 128 (ACM 38 e IEEE 90). A IEEE passou a retornar erro 502 a partir do `ieee-051`, e o restante foi baixado posteriormente, em lotes de 10 com pausa de 25 s.

## Triagem (etapa 1, título e resumo)

Dois juízes de IA (Sonnet), independentes, decidem cada trabalho com o mesmo critério:
- Incluir: usa modelo de linguagem para gerar, imitar ou reproduzir o estilo de escrita de uma pessoa ou grupo.
- Excluir: E1 sem geração de texto (só estilometria, atribuição ou detecção), E2 estilo que não é de escrita (imagem, moda, fala, música, escrita à mão), E3 não é artigo completo (resumo estendido, pôster, trabalho em andamento), E4 idioma fora de inglês e português, E5 fora do tema.
- Talvez: T1 personalização por histórico ou perfil do usuário sem citar estilo, T2 resumo insuficiente.
- Cada decisão guarda o código e o motivo.

Configuração da IA:
- Juízes A e B: Claude Sonnet 5.5 (`claude-sonnet-5-5`), esforço `high`, subagentes do Claude Code (harness) versão 2.1.306, sem acesso à internet, mesmo prompt, sem ver o resultado um do outro. Ambos registraram a decisão de cada trabalho, sem utilizar regras por palavra-chave.
- Arbitragem das divergências: Claude Sonnet 5.5 (`claude-sonnet-5-5`), na sessão principal do Claude Code 2.1.306.
- Prompt (texto literal) e saídas em `evidencias/etapa-1/triagem/` (`prompt.md`, `judgeA.json` e `judgeB.json`).

Resultado (21/10/2026, 127 trabalhos únicos):
- Concordância entre os juízes: 117 de 127 (92,1%), kappa 0,82.
- As 10 divergências foram arbitradas pelo Claude Sonnet 5.5, mediante leitura do resumo, ficando marcadas como "arbitrado" na planilha.
- Final: 16 incluídos, 19 talvez e 92 excluídos (mais 1 repetido). Planilha em `evidencias/etapa-1/triagem-etapa-1.csv`.
- Incluídos na ordem da listagem, intercalando as bases: `ieee-004`, `acm-006`, `ieee-020`, `acm-010`, `ieee-024`, `acm-021`, `ieee-027`, `acm-027`, `ieee-033`, `ieee-041`, `ieee-047`, `ieee-072`, `ieee-074`, `ieee-079`, `ieee-084` e `ieee-085`.
- Apenas 16 trabalhos foram incluídos, abaixo dos 20 previstos. Os 16 incluídos e os 19 "talvez" (35 artigos) passaram para a leitura do texto completo.

Repetição com Opus (21/10/2026, não substitui o resultado acima):
- Juízes A e B: Claude Opus 5.5 (`claude-opus-5-5`), esforço `high`, subagentes do Claude Code 2.1.306, mesmo prompt dos juízes Sonnet e mesmas regras (`evidencias/etapa-1/triagem-opus/prompt-etapa-1.md`, `judgeA.json` e `judgeB.json`). Arbitragem das divergências por um 3º agente Opus, no lugar do Claude Sonnet da sessão principal.
- Concordância entre os juízes: 121 de 127 (95,3%), kappa 0,88. 6 divergências arbitradas.
- Final: 19 incluídos, 12 talvez e 96 excluídos, contra 16, 19 e 92 do Sonnet. Passam 31, contra 35. Das decisões finais, 116 de 127 são iguais (planilha em `evidencias/etapa-1/triagem-opus/triagem-etapa-1-opus.csv`). O Opus cortou o `acm-029` nesta etapa.

## Leitura do texto completo (etapa 2, agy)

- Os 35 artigos são lidos por inteiro pelo Gemini no `agy` (modelo `gemini-3.8-flash-high`, `agy` 1.4.4), um agente para cada 2 artigos, 6 agentes ao mesmo tempo.
- Mesmo prompt para todos (`evidencias/etapa-1/triagem-agy/prompt.txt`). O prompt não informa a decisão da etapa 1 e deixa explícito que o agente só lê os PDFs e devolve a resposta, sem alterar nada.
- Os agentes trabalham sobre cópias dos PDFs, numa pasta separada.
- O prompt resolve o caso T1: personalização que usa textos escritos pelo próprio usuário para imitar a escrita conta. Personalização só por preferência, nota ou histórico de interação não conta.
- A execução ocorreu sem `--dangerously-skip-permissions`, em 14 rodadas, todas com JSON válido.

Resultado (21/10/2026, 35 artigos lidos, 18 execuções do agy):
- Dos 16 incluídos da etapa 1, o agy confirmou 12 e excluiu 4 (`ieee-020`, `ieee-027`, `ieee-072` e `ieee-084`).
- Dos 19 "talvez", incluiu 5 e excluiu 14.
- Incluídos depois da leitura (17): `ieee-003`, `ieee-004`, `ieee-017`, `ieee-024`, `ieee-033`, `ieee-041`, `ieee-047`, `ieee-074`, `ieee-079`, `ieee-085`, `acm-001`, `acm-006`, `acm-008`, `acm-010`, `acm-021`, `acm-027` e `acm-029`.
- Os 7 que estavam sem PDF foram lidos depois, em 4 execuções. Na do `ieee-088` (um só artigo) o prompt levou "(nenhum)" no lugar do segundo arquivo, e a resposta trouxe um objeto extra para "(nenhum)", que foi ignorado.

Conferência de 7 incluídos limítrofes (21/10/2026): o Claude realizou a leitura da introdução e da conclusão dos PDFs.
- Encaixam: `acm-021` (expande notas no estilo de escrita do usuário e mede a consistência do estilo), `ieee-041` (imitação de autor, com algoritmo de ruído para o teste) e `acm-001` (personalização com um módulo explícito de estilo de escrita).
- Limítrofes: `ieee-079` (imita o autor apenas para aumentar dados na verificação de autoria, resultado inconclusivo) e `ieee-003` (o "estilo" são palavras-chave do perfil do usuário).
- Não encaixam: `ieee-017` (compressão de memória) e `acm-008` (recuperação para personalização no LaMP), que apenas citam estilo de passagem.
- Decisão do pesquisador: excluir `ieee-017` e `acm-008` (E5) e manter **15 incluídos**, sem snowballing nesta etapa. Os dois limítrofes (`ieee-079` e `ieee-003`) foram mantidos.

Repetição com Opus (21/10/2026, não substitui o resultado acima):
- 19 agentes Claude Opus 5.5 (`claude-opus-5-5`, esforço `high`, Claude Code 2.1.306), um para cada 2 artigos, leram o texto extraído do PDF de 37 trabalhos: os 35 do agy mais `ieee-034` e `ieee-056`, que o Opus havia deixado passar na etapa 1. Prompt do agy com três trocas (texto no lugar do PDF, saída gravada em arquivo, pedido do ID do modelo) em `evidencias/etapa-1/triagem-opus/prompt-etapa-2.md`.
- Incluídos: 24, contra 17 do Gemini. Nos 35 em comum, concordância de 26 em 35, kappa 0,52. O Opus incluiu os 17 do Gemini e mais 7 (`acm-002`, `acm-013`, `acm-022`, `ieee-005`, `ieee-027`, `ieee-072` e `ieee-084`). Os 15 finais foram todos incluídos pelo Opus.
- Avaliação manual (Claude Sonnet 5.5) dos 9 estudos que o Opus incluiu fora dos 15, os 7 acima mais `acm-008` e `ieee-017`: incluir `ieee-005` e `ieee-084`, limítrofes `ieee-027`, `acm-013` e `ieee-072`, excluir `acm-002`, `acm-022`, `acm-008` e `ieee-017`. Foram lidos o resumo, a introdução e as menções a estilo, não os artigos inteiros (`evidencias/etapa-1/triagem-opus/avaliacao-manual.md`).
- Decisão do pesquisador sobre ampliar os 15: pendente. A diferença decorre do critério T1 (personalização com textos do próprio usuário), que ainda não foi discutido com o orientador.
- Limites: cada modelo rodou uma vez, o Opus leu texto extraído e o Gemini leu o PDF, e o árbitro da etapa 1 mudou. Detalhes em `evidencias/etapa-1/triagem-opus/comparacao.md`.

Validação dos 15 com Fable (09/11/2026, não substitui o resultado acima):
- 15 agentes Claude Fable 5.2 (`claude-fable-5-2`, esforço `high`, Claude Code 2.1.321), um para cada artigo, no máximo 3 ao mesmo tempo, leram o texto extraído do PDF dos 15 incluídos. Prompt da repetição com Opus na versão de um artigo, literal em `evidencias/etapa-1/triagem-fable/README.md`.
- Incluídos: 15 de 15. Mesmo resultado do Gemini e do Opus na leitura do texto completo.
- Limites: só os 15 já incluídos foram lidos, sem excluídos misturados, e cada agente rodou uma vez.

## Resultado da etapa 1

15 trabalhos incluídos: 9 da IEEE (`ieee-003`, `004`, `024`, `033`, `041`, `047`, `074`, `079` e `085`) e 6 da ACM (`acm-001`, `006`, `010`, `021`, `027` e `029`). Lista em `evidencias/etapa-1/incluidos-final.csv`, na ordem da listagem intercalando as bases.

| Passo | Trabalhos |
|---|---|
| Resultados das buscas (IEEE 90 e ACM 38) | 128 |
| Sem o repetido entre as bases | 127 |
| Incluídos ou "talvez" na triagem de título e resumo | 35 |
| Incluídos depois da leitura do texto completo (agy) | 17 |
| Incluídos depois da conferência manual | 15 |
- Planilha em `evidencias/etapa-1/triagem-agy/leitura-agy.csv` (decisão, motivo, estilo-alvo, modelos e trecho de evidência) e saídas brutas em `evidencias/etapa-1/triagem-agy/saidas/`.

## Extração dos dados (etapa 2, 21/10/2026)

- Os 15 incluídos foram lidos por 6 subagentes Sonnet (`claude-sonnet-5-5`), 2 a 3 artigos cada, com o mesmo prompt (`evidencias/etapa-2/extracao/prompt.md`).
- Cada artigo responde as 4 perguntas, com um trecho copiado do PDF e a página. Sem a informação, vale "não informado".
- Conferência por script: os 60 trechos constam no texto e na página indicada. Não foi verificado se a resposta resume adequadamente o trecho.
- Sem keywording separado do Petersen: os rótulos de Q1 e Q4 saíram da leitura dos artigos. Q2 foi agrupado em 4 faixas e Q3 em famílias de modelos. Contagens em `evidencias/etapa-2/contagens.md`.
- Tabela em `evidencias/etapa-2/extracao-4-perguntas.csv`, saídas brutas em `evidencias/etapa-2/extracao/saidas/` e textos dos PDFs em `evidencias/etapa-2/extracao/texto/`.

## Seleção final dos estudos (16/11/2026)

- Em razão do volume e do prazo da disciplina, os 15 incluídos permanecem no mapeamento, mas apenas 5 serão analisados em profundidade. Os outros 10 ficam registrados como "não selecionado para análise aprofundada", reservados para a pesquisa do mestrado.
- Critério: cada artigo recebe nota de 0 a 2 em cada uma das 4 perguntas, e a nota do artigo é a soma (de 0 a 8). A nota mede quanto o artigo diz sobre a pergunta, não a qualidade da pesquisa:
  - 2: responde por completo.
  - 1: responde em parte.
  - 0: não responde.
- O que é responder por completo, em cada pergunta:
  - Pergunta 1 (abordagem): descreve a técnica e como ela é aplicada.
  - Pergunta 2 (quantidade de textos): informa o número de textos, o número de autores e se os textos entram no prompt ou no treino.
  - Pergunta 3 (modelos): informa os nomes e os tamanhos ou as versões.
  - Pergunta 4 (avaliação do estilo): mede o estilo diretamente (classificador de autoria, estilometria, avaliação humana ou juiz de estilo) e informa quantas amostras ou avaliadores. Apenas BLEU, ROUGE ou perplexidade recebe nota 1.
- Avaliação: um agente do Claude Code por artigo e por modelo, lendo o texto inteiro. Haiku 5.5 em `max`, Sonnet 5.5 em `xhigh`, Opus 5.5 e Fable 5.2 em `high`.
- Escolha: cada modelo ordena os 15 e vale a média dos postos. Empate pela soma das notas e no máximo 3 estudos com o mesmo rótulo principal de Q1. Entram os 5 primeiros. Caso um limítrofe (`ieee-003` ou `ieee-079`) seja selecionado, o pesquisador decide avaliando se o estilo é o foco central, uma parte ou apenas um detalhe do artigo.
- Prompt e saídas em `evidencias/etapa-3/selecao-final/`, e cópia dos 5 PDFs em `evidencias/etapa-3/artigos/`. Esforços escolhidos pelo índice do Artificial Analysis (print em `evidencias/etapa-2/teste-resumo-modelos/`).
- Resultado confirmado pelo pesquisador (18/11/2026): **5 estudos selecionados** (`ieee-004`, `ieee-024`, `ieee-033`, `acm-021` e `acm-010`), sendo 3 de prompting e 2 de ajuste fino. No ranking bruto do painel, `ieee-004`, `ieee-024`, `ieee-033` e `ieee-085` empataram com 8 nos 4 modelos (soma 32, posto médio 3,50), seguidos por `acm-021` (8/8/7/8, soma 31, posto médio 4,75) e `acm-010` (7/8/8/8, soma 31, posto médio 4,88). Ao iniciar a leitura do `ieee-085`, o pesquisador o considerou de baixa qualidade e sem nexo com o tema (chatbot espiritual temático, com `foco_em_estilo = parte` em 3 de 4 modelos e erros técnicos graves), substituindo-o pelo próximo da lista (`acm-010`, pastiche literário de autores reais, `foco_em_estilo = central` nos 4 modelos e muito mais aderente ao objetivo). Concordância dos postos entre os modelos (Spearman): 0,71 a 0,91. Os outros 10 ficam como "não selecionado para análise aprofundada".
- Funil final: 128 resultados, 127 únicos, 35 na etapa 1, 17 na etapa 2 (agy), 15 após conferência manual, 5 selecionados na etapa 3 para análise aprofundada.

## Ampliação da síntese (07/12/2026)

- O pesquisador decidiu ampliar a análise aprofundada de 5 para 10 estudos, por haver tempo disponível.
- Entraram os 5 seguintes na ordem do ranking (posições 7 a 11): `acm-006`, `acm-027`, `acm-029`, `ieee-079` e `ieee-041`. O `ieee-085` continua fora.
- O limite de 3 estudos por rótulo de Q1 valeu só para a primeira seleção. Com os 10, prompting passa desse limite.
- Funil atualizado: 15 elegíveis, 10 na análise aprofundada e 5 fora dela.