# Contagens por pergunta (15 incluídos)

Fonte: `extracao-4-perguntas.csv`. Um artigo pode estar em mais de uma linha (Q1, Q3 e Q4), então a soma passa de 15.

**Atualizado em 11/11/2026** depois da segunda checagem contra os PDFs (agentes Sonnet 5.5, esforço high, relatórios em `../../artigo-conferencia/segunda-checagem/`). A versão anterior do CSV está em `extracao-4-perguntas-antes-da-segunda-checagem.csv`. Mudaram só estas contagens: Q1 (prompting 7 para 8, agente 3 para 2, treino do zero 2 para 3, outra 3 para 4) e Q4 (métrica automática 8 para 7, classificador 6 para 5, perplexidade segue 4 com `acm-010` no lugar de `ieee-004`). As demais tabelas (Q2, Q3) não mudaram.

## Q1. Abordagem

| Abordagem | Artigos | Quais |
|---|---|---|
| Ajuste fino | 8 | acm-006, acm-027, ieee-024, ieee-033, ieee-041, ieee-074, ieee-079, ieee-085 |
| Prompting | 8 | acm-001, acm-010, acm-021, acm-027, acm-029, ieee-003, ieee-004, ieee-074 |
| Agente | 2 | acm-001, acm-027 |
| Transferência de estilo | 3 | acm-006, acm-027, ieee-041 |
| Recuperação | 2 | acm-001, ieee-003 |
| Treino do zero | 3 | ieee-047, ieee-079, ieee-085 |
| Outra | 4 | acm-001 (reescritor de prompt treinado por reforço), ieee-003 (algoritmo genético sobre descritores de estilo), ieee-047 (dicionário de estilo), ieee-079 (aumento de dados) |

## Q2. Quantos textos da pessoa ou do grupo

| Faixa | Artigos | Quais |
|---|---|---|
| Poucos exemplos no prompt (1 a 10) | 4 | ieee-004 (1 a 2 parágrafos), acm-010 (1 exemplo), acm-021 (3 exemplos), acm-029 (1 texto) |
| Histórico do usuário no prompt (dezenas de textos) | 2 | ieee-003 (17 a 290 itens por usuário, conforme a tarefa), acm-001 (31 a 90 documentos por usuário) |
| Treino com centenas ou mais | 6 | acm-006 (2.316 amostras por conjunto), ieee-024 (115.471 frases), ieee-033 (485 personagens, 3.208 citações), acm-027 (7 livros por autor), ieee-079 (1.000 trechos por autor), ieee-085 (mais de 1.140 amostras) |
| Não informado | 3 | ieee-041, ieee-047, ieee-074 |

As unidades mudam de artigo para artigo (parágrafos, frases, citações, livros, trechos), então a comparação é aproximada.

## Q3. Modelos que geram o texto

Contados só os modelos que geram texto no estilo alvo, inclusive os comparados como linha de base (`ieee-033`). Fora da contagem: avaliadores, o T5-11B do `acm-001` (só reescreve o prompt) e o ChatGPT/ChatGLM do `acm-006` (só referência).

| Família | Artigos | Quais |
|---|---|---|
| GPT da OpenAI (GPT-4-Turbo, GPT-4o, ChatGPT) | 4 | acm-010, acm-021, acm-029, ieee-033 |
| Llama | 4 | acm-010, acm-027, ieee-004, ieee-033 |
| Qwen | 3 | acm-010, ieee-004, ieee-033 |
| T5 (T5-BASE, T5PEGASUS, AraT5v2) | 3 | acm-006, acm-027, ieee-041 |
| GPT-2 e parentes (GPT-Neo, DistilGPT2, GPT-2 Large) | 3 | ieee-024, ieee-079, ieee-085 |
| LSTM ou GRU | 2 | ieee-047, ieee-079 |
| Um artigo cada | 1 | DeepSeek-V3 (ieee-003), PaLM 2 (acm-001), Phi-2 (ieee-074), Mixtral (ieee-004), Claude Haiku, Gemini 1.5 Pro e WizardLM2 (acm-010), AceGPT e Jais (acm-027), ChatGLM, Yi e outros (ieee-033) |

## Q4. Avaliação da fidelidade

| Forma | Artigos | Quais |
|---|---|---|
| Métrica automática de texto (BLEU, ROUGE e parecidas) | 7 | acm-001, acm-006, acm-010, acm-027, ieee-003, ieee-041, ieee-074 |
| Avaliação humana | 7 | acm-006, acm-010, acm-021, acm-029, ieee-024, ieee-047, ieee-085 |
| Classificador ou verificador de autoria | 5 | acm-006, ieee-004, ieee-024, ieee-041, ieee-079 |
| Estilometria | 4 | acm-010, acm-021, ieee-004, ieee-024 |
| Perplexidade | 4 | acm-010, ieee-041, ieee-074, ieee-085 |
| LLM como juiz | 1 | ieee-033 |
| Outra | 2 | ieee-047, ieee-079 |

Ressalvas: `ieee-047` usa avaliação humana para saber se o poema parece humano, não se imita o poeta. `ieee-079` não mede a fidelidade do texto gerado, só o ganho de um verificador de autoria.
