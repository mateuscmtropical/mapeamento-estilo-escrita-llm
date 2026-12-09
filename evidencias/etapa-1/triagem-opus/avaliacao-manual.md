# Avaliação manual dos 9 artigos que o Opus incluiu e que não estão nos 15

Avaliação realizada em 21/10/2026 por Claude Sonnet 5.5 (`claude-sonnet-5-5`), na sessão principal do Claude Code 2.1.306. O escopo, definido pelo autor, abrange apenas os trabalhos que o Opus incluiu na leitura do texto completo (24) e que não constam nos 15 finais. São 9 artigos: os 7 incluídos apenas pelo Opus (`acm-002`, `acm-013`, `acm-022`, `ieee-005`, `ieee-027`, `ieee-072`, `ieee-084`) e os 2 que o Gemini também havia incluído e que foram removidos pelo autor na conferência manual (`acm-008` e `ieee-017`).

## Critério aplicado

Inclui-se o artigo quando ele nomeia o estilo de escrita de uma pessoa ou de um grupo como alvo de reprodução pelo modelo, seja no objetivo, no método ou na avaliação. Personalizações por histórico em que o estilo não figura como alvo ficam excluídas. Esse critério foi definido especificamente para esta avaliação manual. O critério do prompt do Gemini (T1) é mais amplo, pois aceita qualquer personalização que utilize textos escritos pela própria pessoa. Aplicado literalmente, o T1 incluiria todos os artigos de LaMP. Esse critério ainda não foi discutido com o orientador.

## Procedimento de leitura

Foram lidos o resumo e a introdução de cada trabalho no texto extraído do PDF, com busca pelas menções a estilo (`style`, `stylistic`, `tone`, `voice`) e leitura dos trechos correspondentes de método ou avaliação. **Os 9 artigos não foram lidos integralmente.** Os trabalhos `ieee-005`, `ieee-027`, `ieee-072` e `ieee-084` receberam leitura mais detalhada por apresentarem maior potencial de mudança de decisão. Os artigos de LaMP (`acm-002`, `acm-008`, `acm-013`, `acm-022`, `ieee-017`) foram examinados no resumo, na introdução e nas menções a estilo.

## Resultado

| Trabalho | Veredito | Por quê |
|---|---|---|
| `ieee-005` redação de notícias de campus | **incluir** (limítrofe leve) | Ajuste fino com LoRA do Qwen2.5-7B em 1.532 notícias do próprio PENS. A primeira contribuição listada é adaptar o estilo de escrita institucional. É estilo de um grupo (a equipe de comunicação). A avaliação não mede estilo (ROUGE e um juiz LLM para fatos, cobertura 5W1H e informatividade). |
| `ieee-084` conversa com ancestrais | **incluir** (limítrofe) | O objetivo declarado é reconstruir os padrões de fala e o estilo linguístico de uma pessoa, o bisavô, com ajuste fino em cartas e conversas dele. O relato é fraco: o resultado apresentado é uma classificação de intenções, e perplexidade, BLEU e avaliação humana são descritas, mas não reportadas. Fala também entra, não só escrita. |
| `ieee-027` aumento de dados para transferência de estilo | **limítrofe** | O artigo é sobre transferência de estilo em geral (formalidade, sentimento). Uma das três tarefas é escrever no estilo de Shakespeare, chamada de "personal style transfer" no resumo, e ela é avaliada. É estilo de uma pessoa, mas como uma de três tarefas e com resultado mais fraco. |
| `acm-013` RAG contra ajuste fino (LaMP) | **limítrofe** | Treina um LoRA por usuário nos documentos escritos por ele. Em três trechos diz que isso serve para o modelo aprender o estilo de escrita do usuário. Mas o estilo não é medido: a avaliação são as métricas do LaMP, e o foco é privacidade e comparação RAG contra ajuste fino. |
| `ieee-072` ECGText | **limítrofe (tendência à exclusão)** | O foco é controle de emoção. A manutenção do estilo do autor é afirmada no resumo e na análise, e os dados são discursos de Obama e obras de Tagore. As medidas são cosseno, tamanho médio de frase e distribuição de classes gramaticais, que são medidas de realismo e não de fidelidade ao estilo do autor. |
| `acm-002` RAG com filtragem colaborativa | **excluir** | É sobre recuperar documentos do histórico do usuário e de usuários parecidos. A palavra estilo aparece uma vez, no prompt da tarefa de tweets, no apêndice. |
| `acm-022` PrLM | **excluir** | Aprendizado por reforço para raciocinar sobre o perfil recuperado. Nenhuma menção a estilo, tom ou voz no texto. |
| `acm-008` otimização de recuperação para LaMP | **excluir** | Otimiza o recuperador de documentos pessoais. Nenhuma menção a estilo, tom ou voz. |
| `ieee-017` compressão de memória em LLM no aparelho | **excluir** | Comprime memórias do usuário. Estilo aparece uma vez, como justificativa da métrica ROUGE-L. |

Resumo: 2 incluir, 3 limítrofes (um deles com tendência à exclusão) e 4 excluir.

## Comparação com os modelos

| Trabalho | Gemini | Opus | Avaliação manual |
|---|---|---|---|
| `ieee-005` | excluir | incluir | incluir |
| `ieee-084` | excluir | incluir | incluir |
| `ieee-027` | excluir | incluir | limítrofe |
| `acm-013` | excluir | incluir | limítrofe |
| `ieee-072` | excluir | incluir | limítrofe (tendência à exclusão) |
| `acm-002` | excluir | incluir | excluir |
| `acm-022` | excluir | incluir | excluir |
| `acm-008` | incluir | incluir | excluir |
| `ieee-017` | incluir | incluir | excluir |

Nos quatro últimos casos (`acm-002`, `acm-022`, `acm-008`, `ieee-017`), a avaliação manual converge com o Gemini e com a decisão prévia do autor para `acm-008` e `ieee-017`. Em `ieee-005` e `ieee-084`, converge com o Opus. Nos três limítrofes, a decisão depende do grau de aceitação para estilo apenas nomeado ou presente só em parte do trabalho.

## O que isso muda

- Os 15 não mudam.
- Se o autor quiser aumentar a lista, os candidatos mais defensáveis são `ieee-005` e `ieee-084`, nesta ordem. Os três limítrofes só entram se o autor aceitar estilo como parte do trabalho, como já aceitou em `acm-001`, `acm-021`, `acm-029`, `ieee-003` e `ieee-079`.
- Os quatro de LaMP seguem o que o autor já tinha decidido (`acm-008` e `ieee-017` fora). Isso fecha o caso que ficou aberto desde o piloto, o da personalização por histórico sem estilo como alvo, mas o orientador ainda não confirmou.

## Limites

- A avaliação foi conduzida pelo mesmo modelo (Claude Sonnet 5.5) utilizado nos juízes da etapa 1, não havendo independência em relação a essa etapa.
- A leitura limitou-se ao resumo, à introdução e aos trechos com menção a estilo, sem leitura integral. Um uso de estilo restrito ao método de algum dos quatro excluídos pode não ter sido detectado.
- O critério aplicado foi definido para esta avaliação. Com a regra do T1 aplicada literalmente, o resultado se altera.
- Trata-se da avaliação de um único revisor. Recomenda-se que o autor ou o orientador confiram os cinco casos não classificados como exclusão.
