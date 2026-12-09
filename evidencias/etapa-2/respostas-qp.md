# Respostas às perguntas de pesquisa (15 incluídos)

Base: `extracao-4-perguntas.csv` e `contagens.md`. Síntese preliminar sujeita a revisão.

**QP1. Quais abordagens reproduzem o estilo de escrita de uma pessoa ou grupo com modelos de linguagem?**
As duas mais usadas são o ajuste fino do modelo com textos do autor (8 de 15) e o prompting, com exemplos ou histórico do usuário no prompt e sem treinar (8 de 15). Aparecem também sistemas com vários módulos (agente, 2), transferência de estilo (reescrever um texto neutro no estilo alvo, 3), recuperação dos textos do usuário (2) e treino do zero (3). Quatro artigos usam abordagens próprias, como algoritmo genético sobre descritores de estilo, aumento de dados e reescritor de prompt treinado por reforço.

**QP2. Quantos textos da pessoa ou do grupo são usados para o modelo aprender o estilo?**
Depende da abordagem. Com prompting, são poucos textos: 1 a 3 exemplos em 4 artigos e o histórico do usuário (dezenas de textos) em 2. Com treino, são centenas ou mais: 6 artigos vão de cerca de mil amostras a 115 mil frases. Três artigos não informam a quantidade. As unidades mudam (parágrafos, frases, livros, citações), então a comparação é aproximada.

**QP3. Quais modelos de linguagem são usados?**
Os mais comuns são os GPT da OpenAI (4 artigos), Llama (4), Qwen (3), T5 (3) e GPT-2 e parentes (3). Os demais aparecem em um artigo cada, como DeepSeek-V3, PaLM 2, Phi-2, Mixtral, Claude, Gemini e Jais. Dois artigos usam LSTM ou GRU, e dois usam modelos T5 menores, não LLMs grandes.

**QP4. Como a fidelidade ao estilo é avaliada?**
As formas mais comuns são a métrica automática de texto, como BLEU e ROUGE (7 de 15), e a avaliação humana (7), seguidas de classificador ou verificador de autoria (5), estilometria (4) e perplexidade (4). Só 1 artigo usa LLM como juiz. 10 artigos combinam formas. Duas ressalvas: no `ieee-047` a avaliação humana mede se o poema parece humano, não se imita o poeta, e o `ieee-079` não mede a fidelidade do texto gerado. O `ieee-074` e o `acm-027` só têm métricas gerais, sem medida direta de estilo.

**Ressalva geral.** Cinco artigos (`acm-001`, `acm-021`, `acm-029`, `ieee-003`, `ieee-079`) usam o estilo só como parte do trabalho, e o `acm-006` transfere estilo entre gêneros, não de um autor. Os números valem para esses 15 artigos e dependem dos rótulos feitos por subagentes, ainda sem revisão humana.
