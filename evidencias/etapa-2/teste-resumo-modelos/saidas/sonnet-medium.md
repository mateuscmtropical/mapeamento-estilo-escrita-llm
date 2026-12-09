# Resumo: ieee-033 (StyleRPA / MRstyle)

## 1. Resumo

Os agentes de role-playing atuais copiam pouco o estilo de fala de personagens reais e só funcionam bem em diálogo. Os autores criam o MRstyle, um conjunto de dados com 485 pessoas reais com citações e 947 sem citações, em sete tarefas. Com ele, ajustam o Qwen2-7B-Base e obtêm o StyleRPA. O modelo usa citações da pessoa, ou de pessoas parecidas, e uma cadeia de raciocínio (CoT) para inferir o estilo. A avaliação usa um modelo GPT como juiz, em taxa de vitória contra o GPT-4o. O StyleRPA ganha dos modelos abertos nas sete tarefas e tem média de 52,2% contra 47,8% do GPT-4o. Em personagens nunca vistos, a média é 48,2%.

## 2. Perguntas de pesquisa

### Q1. Abordagem

Rótulo: **ajuste fino** (com dados sintéticos gerados por prompting e CoT). Parte do pipeline também usa **prompting** do GPT-4o para construir os dados.

O modelo Qwen2-7B-Base recebe ajuste fino de instruções com o MRstyle-instruct. A entrada traz a informação do personagem e suas citações, ou citações de personagens parecidos, e a saída pode ter CoT.

Evidência (página 4): "we devise a two-scenario instruction fine-tuning framework based on potential real-world user inputs and choose Qwen27B-Base as the backbone to develop a multi-tasks RPA named StyleRPA."

### Q2. Quantidade de textos

485 autores (personagens) com citações, com 3 a 10 citações cada. Há também 947 personagens sem citações, ligados a um personagem parecido. A tabela do apêndice informa 3208 citações no total. Entram no treino (ajuste fino) e, em parte dos formatos, no prompt de entrada. Para teste, 10 personagens novos ficaram fora do treino. O número de textos por pessoa é de 3 a 10 citações.

Evidência (página 3): "Ultimately, we acquired 485 seed characters accompanied by quotations, each with 3 to 10 quotations, and 947 budding characters without quotations."

### Q3. Modelos geradores

- StyleRPA, baseado em Qwen2-7B-Base (aparece como "Qwen27B-Base").
- Baselines que geram texto: ChatGLM3-6B, Yi-6B-Chat, CharacterGLM-6B, ChatPLUG e GPT-4o. Na Tabela II aparece também Llama3-7B-Chat, que não está na lista de baselines do texto.
- O GPT-4o também gera os dados de treino (respostas e CoT).

Evidência (página 5): "CharacterGLM-6B [5], ChatPLUG [30]. (3) GPT-4o with role mimicry capability [6]."

### Q4. Avaliação da fidelidade

Rótulo: **LLM como juiz**.

Um modelo GPT compara a resposta de cada modelo com a do GPT-4o e mede a similaridade com o estilo das citações. O resultado é a taxa de vitória. A avaliação principal usa 3000 amostras de teste de instruções novas, mais 10 personagens novos. A ablação usa 200 amostras. Não há avaliação humana do estilo. Três anotadores só revisaram a qualidade dos dados.

Evidência (página 5): "We utilized GPT as the evaluator, as its reliability has been demonstrated [26], [27]."

## 3. Limites e inconsistências

- Tabela I diz 1376 personagens, mas 485 + 947 = 1432.
- O texto diz 31.117 entradas de tarefas. A soma das tarefas na Tabela VII dá 32.217. A diferença é de 1.100.
- O avaliador é descrito como "a lighter model, GPT-4o" por custo do GPT-4o. É contraditório. O modelo real do juiz não fica claro.
- A página 5 traz, no meio da seção de métricas, o texto do resumo do artigo colado. Isso corrompe a descrição da métrica (trecho truncado e misturado).
- As seções "c)" e "d)" da página 6 repetem o mesmo parágrafo sobre personagens não vistos. O item "c" cita "Table 2", mas os resultados de seed e budding estão na Figura 2.
- Llama3-7B-Chat aparece na Tabela II e não está na lista de baselines.
- A Tabela II é de instruções novas, com personagens vistos no treino. Há risco de vazamento de estilo. Os autores admitem que não dá para saber se o GPT-4o viu os personagens.
- Não há número de avaliadores humanos, nem concordância do juiz GPT com humanos. O juiz compara com o GPT-4o, que é também o gerador dos dados de treino.
- Todo o conjunto é em chinês e de pessoas famosas da Wikipedia. Não é estilo de escrita de pessoa comum.
- A Tabela IV mostra o valor 48,2 para S2, igual à média da Tabela III. O resto das tabelas V e VI está truncado na extração (cabeçalhos soltos).
- Não informa hiperparâmetros de treino nem se o código está disponível ("will be released").
- A frase da introdução "exceeding GPT-4o 5%" não é explicada em detalhe. A Tabela IV dá 53,5 para seed, ou seja, 3,5 pontos acima de 50.
- O estilo é de personagens, em tarefas como diálogo e descrição de produto. Não é escrita autoral longa.

## 4. Modelo

ID: claude-sonnet-5-5 (Sonnet 5.5). Esforço: medium (informado pelo nome da execução, não sei por conta própria).
