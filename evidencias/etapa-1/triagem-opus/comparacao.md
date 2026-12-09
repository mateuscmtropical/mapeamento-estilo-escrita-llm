# Triagem com Opus 5.5 contra a triagem original (Sonnet 5.5 e Gemini 3.8)

Repetição realizada em 21/10/2026 com `claude-opus-5-5` (esforço `high`) no Claude Code 2.1.306. A triagem original (dois juízes Sonnet na etapa 1 e Gemini pelo `agy` na etapa 2) permanece válida para a lista dos 15 incluídos. Esta repetição verifica apenas se outro modelo alcançaria o mesmo resultado.

**Resposta curta: não chegou ao mesmo resultado.** Na etapa 1 ficou parecido (116 de 127 iguais). Na etapa 2 o Opus incluiu 24 dos 37 lidos, contra 17 do Gemini, e a concordância entre os dois foi de 26 em 35 (kappa 0,52).

## Como foi feito

| | Original | Repetição |
|---|---|---|
| Etapa 1, juízes | 2 subagentes `claude-sonnet-5-5` | 2 subagentes `claude-opus-5-5`, esforço `high` |
| Etapa 1, arbitragem | Claude Sonnet 5.5 da sessão principal | 3º subagente Opus, que viu título, resumo e as duas decisões com os motivos |
| Etapa 2, leitura do texto completo | Gemini 3.8 Flash (High), pelo `agy`, lendo o PDF, 35 trabalhos | 19 subagentes Opus, lendo o texto extraído do PDF, 37 trabalhos |
| Prompts | `../triagem/prompt.md` e `../triagem-agy/prompt.txt` | `prompt-etapa-1.md` e `prompt-etapa-2.md`, iguais aos originais com as trocas descritas neles |

Os 37 trabalhos da etapa 2 são a união dos 31 que o Opus deixou passar na etapa 1 com os 35 do Sonnet (29 em comum, 2 só do Opus e 6 só do Sonnet). Assim o Opus leu o texto completo dos mesmos 35 que o Gemini leu, mais `ieee-034` e `ieee-056`, que o Gemini não leu. Um agente para cada 2 artigos, 19 agentes. Todos informaram o ID `claude-opus-5-5` (informação do próprio agente).

## Etapa 1: título e resumo

| | Sonnet (original) | Opus (repetição) |
|---|---|---|
| Juiz A, incluir / talvez / excluir | 12 / 20 / 95 | 20 / 11 / 96 |
| Juiz B, incluir / talvez / excluir | 19 / 18 / 90 | 18 / 15 / 94 |
| Concordância entre os dois juízes | 117 de 127 (92,1%), kappa 0,82 | 121 de 127 (95,3%), kappa 0,88 |
| Divergências arbitradas | 10 | 6 |
| Final, incluir / talvez / excluir | 16 / 19 / 92 | 19 / 12 / 96 |
| Passam para a etapa 2 (incluir ou talvez) | 35 | 31 |

Os dois kappas foram recalculados com o mesmo script (`scripts/cmp1.py`), e o do Sonnet bateu com o registrado em 21/10.

Entre o resultado final do Sonnet e o do Opus, 116 de 127 trabalhos têm a mesma decisão (91,3%, kappa 0,79). Os 11 que mudaram:

| Trabalho | Sonnet | Opus |
|---|---|---|
| `ieee-002` | talvez T1 | excluir E5 |
| `ieee-005` | talvez T2 | incluir I |
| `ieee-018` | talvez T1 | excluir E5 |
| `ieee-019` | talvez T1 | excluir E5 |
| `ieee-020` | incluir I | talvez T2 |
| `ieee-034` | excluir E5 | incluir I |
| `ieee-056` | excluir E5 | incluir I |
| `ieee-075` | talvez T1 | incluir I |
| `acm-009` | talvez T1 | excluir E2 |
| `acm-024` | talvez T2 | excluir E5 |
| `acm-029` | talvez T2 | excluir E5 |

O caso que pesa: `acm-029` ("Should AI Mimic People?") está entre os 15 finais e, só pelo título e resumo, o Opus o excluiu. Dos 15 finais, 14 passaram na etapa 1 do Opus.

Arquivos: `judgeA.json`, `judgeB.json`, `arbitragem-entrada.json`, `arbitragem.json` e `triagem-etapa-1-opus.csv` (decisão de cada juiz, final e origem, ao lado da decisão do Sonnet).

## Etapa 2: texto completo

Nos 35 trabalhos que o Gemini e o Opus leram:

| | Opus incluir | Opus talvez | Opus excluir |
|---|---|---|---|
| Gemini incluir | 17 | 0 | 0 |
| Gemini excluir | 7 | 2 | 9 |

Concordância 26 de 35 (74,3%), kappa 0,52 (`scripts/cmp2.py`). O Opus incluiu todos os 17 do Gemini e mais 7. No total o Opus incluiu 24 dos 37 e deixou 2 como talvez (`acm-003` e `ieee-088`).

Os 7 que só o Opus incluiu, com o motivo que o Opus deu e o que o Gemini tinha dito:

| Trabalho | Opus | Gemini |
|---|---|---|
| `acm-002` RAG com filtragem colaborativa | usa textos escritos pelo usuário e por usuários parecidos, com paráfrase no estilo do usuário | foco em filtragem colaborativa e preferências, sem reproduzir estilo |
| `acm-013` RAG contra ajuste fino (LaMP) | treina em textos do próprio usuário para aprender o estilo | compara RAG e ajuste fino para personalização e privacidade, sem foco em estilo |
| `acm-022` PrLM | gera títulos e paráfrases a partir de textos do usuário, estilo implícito | RAG personalizado para preferências de conteúdo, sem visar estilo |
| `ieee-005` redação de notícias de campus | ajuste fino com 1.532 notícias para escrever no estilo institucional | automação de redação com 5W1H, avalia factualidade, sem modelar estilo |
| `ieee-027` aumento de dados para transferência de estilo | gera e avalia texto no estilo de Shakespeare | transferência de estilo genérica, Shakespeare só como exemplo |
| `ieee-072` ECGText | GPT ajustado em corpus de autores, mantém o estilo do autor, avaliação de estilo fraca | geração por emoção, sem avaliar estilo |
| `ieee-084` conversa com ancestrais | ajuste fino com cartas do bisavô para reproduzir o estilo dele, avaliação fraca | avalia só classificação de intenções |

O padrão é o mesmo nos sete casos: o Opus aceita como "reprodução de estilo" situações em que o modelo usa textos do próprio autor ou usuário (regra T1 do prompt), enquanto o Gemini exige, em geral, tratamento explícito do estilo. **Trata-se de uma hipótese inferida a partir das justificativas apresentadas pelos dois modelos. Os sete artigos não foram lidos integralmente nesta comparação para arbitrar qual decisão está correta.**

Os dois que o autor excluiu na conferência manual (`ieee-017` e `acm-008`) o Opus incluiu, como o Gemini.

## Se a pipeline fosse só com Opus

| Passo | Trabalhos |
|---|---|
| Resultados das buscas, sem repetido | 127 |
| Passam na etapa 1 (incluir ou talvez) | 31 |
| Incluídos na leitura do texto completo | 23 |

Os 23 têm 14 dos 15 finais. O que falta é o `acm-029`, que o Opus incluiria na etapa 2, mas já tinha excluído na etapa 1. Os outros 9 não estão nos 15: `acm-002`, `acm-008`, `acm-013`, `acm-022`, `ieee-005`, `ieee-017`, `ieee-027`, `ieee-072` e `ieee-084`. A conferência manual (introdução e conclusão) não foi repetida, porque a decisão de ficar com 15 foi do autor.

## O que isso quer dizer

- Os 15 incluídos não ficam em risco por causa do Opus: todos os 15 foram incluídos na leitura do texto completo do Opus. O `acm-029` só caiu porque o Opus o cortou cedo, na etapa 1.
- O Opus teria deixado a lista maior (23 a 24 contra 17), e os acréscimos são casos de borda de personalização com textos do próprio usuário. Se o autor quiser a lista maior (ele queria cerca de 20), esses sete são os candidatos, mas eles pioram o ponto que já era fraco do trabalho, o de artigos que usam estilo só como parte.
- A definição sobre os casos de borda permanece aberta. Foi realizada uma avaliação manual dos 9 artigos incluídos pelo Opus fora dos 15 (`avaliacao-manual.md`): inclusão de `ieee-005` e `ieee-084`, classificação limítrofe para `ieee-027`, `acm-013` e `ieee-072`, e exclusão de `acm-002`, `acm-022`, `acm-008` e `ieee-017`. Essa avaliação depende de critério próprio e não envolveu leitura integral dos artigos.

## Limites desta comparação

- Cada modelo executou **uma única rodada**. Não houve repetição do mesmo modelo para medir sua variabilidade interna. Parte das diferenças nos casos de borda pode decorrer de variação estocástica entre execuções, e não de divergência sistemática entre Opus, Gemini e Sonnet.
- O Opus leu o texto extraído do PDF (`pypdf`), e o Gemini leu o PDF. Tabelas e figuras podem ter se perdido para o Opus. O prompt também mudou em três pontos (`prompt-etapa-2.md`).
- Na etapa 1 o árbitro original foi o Claude Sonnet 5.5 da sessão principal, e agora foi um terceiro agente Opus, então a arbitragem também mudou de quem decide.
- A independência dos agentes depende da instrução do prompt. Os agentes têm acesso ao disco e foram instruídos a ler apenas os arquivos indicados. Não se observaram indícios de leitura das decisões anteriores, embora as transcrições não tenham sido inspecionadas.
- Não foi verificado se cada agente leu o artigo completo. Cada agente realizou de 3 a 9 chamadas de ferramenta, levando de 14 a 39 segundos. O `acm-029` (185 mil caracteres) exigiu o maior número de leituras (9 chamadas em seu par).
- Conferência dos trechos de evidência do Opus por script (`scripts/final2.py`): dos 37, 31 trazem trecho entre aspas. 28 foram achados no texto, 2 (`ieee-005` e `ieee-079`) o script não achou por causa de ligatura e quebra de linha, mas a busca direta no texto confirma o início do trecho, 1 (`ieee-049`) foi achado só em parte, e 6 vêm sem aspas e não foram conferidos. Isso mostra que a citação existe, não que a decisão está certa.
- O esforço `high` foi solicitado na chamada de cada agente, e o ID do modelo corresponde ao informado pelo próprio agente. O ambiente de execução não retornou nenhum desses dois metadados.

## Tabela dos 37 trabalhos da etapa 2

"Final" marca os 15 incluídos da triagem original. "Etapa 1" é a decisão final de cada modelo na etapa 1 (Sonnet / Opus). Dados completos em `texto-completo-opus.csv`.

| Trabalho | Etapa 1 (Sonnet / Opus) | Texto completo, Gemini | Texto completo, Opus | Final |
|---|---|---|---|---|
| `acm-001` | talvez / talvez | incluir | incluir | sim |
| `acm-002` | talvez / talvez | excluir | incluir | |
| `acm-003` | talvez / talvez | excluir | talvez | |
| `acm-006` | incluir / incluir | incluir | incluir | sim |
| `acm-008` | talvez / talvez | incluir | incluir | |
| `acm-009` | talvez / excluir | excluir | excluir | |
| `acm-010` | incluir / incluir | incluir | incluir | sim |
| `acm-013` | talvez / talvez | excluir | incluir | |
| `acm-021` | incluir / incluir | incluir | incluir | sim |
| `acm-022` | talvez / talvez | excluir | incluir | |
| `acm-024` | talvez / excluir | excluir | excluir | |
| `acm-027` | incluir / incluir | incluir | incluir | sim |
| `acm-029` | talvez / excluir | incluir | incluir | sim |
| `acm-038` | talvez / talvez | excluir | excluir | |
| `ieee-002` | talvez / excluir | excluir | excluir | |
| `ieee-003` | talvez / talvez | incluir | incluir | sim |
| `ieee-004` | incluir / incluir | incluir | incluir | sim |
| `ieee-005` | talvez / incluir | excluir | incluir | |
| `ieee-017` | talvez / talvez | incluir | incluir | |
| `ieee-018` | talvez / excluir | excluir | excluir | |
| `ieee-019` | talvez / excluir | excluir | excluir | |
| `ieee-020` | incluir / talvez | excluir | excluir | |
| `ieee-024` | incluir / incluir | incluir | incluir | sim |
| `ieee-027` | incluir / incluir | excluir | incluir | |
| `ieee-033` | incluir / incluir | incluir | incluir | sim |
| `ieee-034` | excluir / incluir | não lido | excluir | |
| `ieee-041` | incluir / incluir | incluir | incluir | sim |
| `ieee-047` | incluir / incluir | incluir | incluir | sim |
| `ieee-049` | talvez / talvez | excluir | excluir | |
| `ieee-056` | excluir / incluir | não lido | excluir | |
| `ieee-072` | incluir / incluir | excluir | incluir | |
| `ieee-074` | incluir / incluir | incluir | incluir | sim |
| `ieee-075` | talvez / incluir | excluir | excluir | |
| `ieee-079` | incluir / incluir | incluir | incluir | sim |
| `ieee-084` | incluir / incluir | excluir | incluir | |
| `ieee-085` | incluir / incluir | incluir | incluir | sim |
| `ieee-088` | talvez / talvez | excluir | talvez | |

Para os 6 trabalhos que só o Sonnet tinha deixado passar (`acm-009`, `acm-024`, `acm-029`, `ieee-002`, `ieee-018`, `ieee-019`), o Gemini tinha lido o texto e o Opus também, então a comparação da etapa 2 vale para eles.

## Arquivos desta pasta

- `avaliacao-manual.md`: avaliação manual dos 9 artigos incluídos pelo Opus que não constam nos 15 finais.
- `prompt-etapa-1.md` e `prompt-etapa-2.md`: prompts literais.
- `judgeA.json`, `judgeB.json`, `arbitragem-entrada.json`, `arbitragem.json`, `triagem-etapa-1-opus.csv`: etapa 1.
- `pairs2.json`, `saidas-texto-completo/pair0.json` a `pair18.json`, `texto-completo-opus.csv`: etapa 2 (os pares e as saídas brutas de cada agente).
- `scripts/`: `extrai.py` (texto dos PDFs), `cmp1.py` e `final1.py` (etapa 1), `final2.py` e `cmp2.py` (etapa 2).
