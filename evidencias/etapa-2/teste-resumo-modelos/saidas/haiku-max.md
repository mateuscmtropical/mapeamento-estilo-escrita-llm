# Resumo do artigo ieee-033

Artigo: Towards Realistic Generation: A Multi-Task Agent for Imitating Diverse Character Linguistic Styles (IJCNN 2025).

## 1. Resumo

O artigo trata de agentes que interpretam personagens, chamados RPAs. Esses agentes focam em atributos básicos e deixam de lado o estilo de fala. Os autores criam o MRstyle, com 485 personagens reais que têm citações e 947 que não têm, em sete tarefas. Com esse conjunto, fazem ajuste fino de um Qwen2 7B, o StyleRPA. A avaliação usa um GPT como juiz, com taxa de vitória contra o GPT-4o. Nas novas instruções, o StyleRPA ganha em 52,2% das comparações, contra 47,8% do GPT-4o. Com personagens novos, a média é 48,2%, contra 51,8% do GPT-4o.

## 2. Perguntas de pesquisa

### Q1. Abordagem

**Rótulo:** ajuste fino, prompting, recuperação

O núcleo é o ajuste fino com dados de instrução, que trazem citações na entrada. Para personagens sem citações, o artigo usa citações de personagens parecidos, e o GPT-4o gera respostas de treino por prompt.

Evidências:
- "we devise a two-scenario instruction fine-tuning framework based on potential real-world user inputs" (p. 4)
- "we need to retrieve similar characters and infer the linguistic style of the budding characters" (p. 5)

### Q2. Textos usados

- **Número de citações:** 3.208, na Tabela VII (p. 8).
- **Número de pessoas:** 485 personagens com citações, cada um com de 3 a 10 citações (p. 3). Mais 947 sem citações, que usam citações de personagens parecidos (p. 5).
- **Prompt ou treino:** entram no treino, como entrada dos dados de ajuste fino (p. 4). Também servem de referência na geração, ou seja, no prompt (p. 6).
- As 31.117 entradas de tarefas são respostas geradas pelo GPT-4o (p. 3 e p. 4). Não as incluo na contagem.

Evidências:
- Tabela VII: "485 947 3208" (p. 8)
- "Providing both character information and quotations. In this case, the model infers the character's linguistic style based on the given quotations." (p. 4)
- "When there is no character quotations as a reference, the model can only rely on the knowledge acquired during training" (p. 6)

### Q3. Modelos que geram texto no estilo alvo

- **Qwen27B-Base**, tamanho 7B pelo nome. Base do StyleRPA (p. 4). Na conclusão aparece como Qwen2 (p. 7).
- **GPT-4o**, tamanho não informado. Gera respostas de treino (p. 4) e é baseline (p. 5). Também aparece como avaliador.
- **ChatGLM3-6B**, 6B. Baseline de modelo aberto (p. 5).
- **Yi-6B-Chat**, 6B. Baseline de modelo aberto (p. 5).
- **Llama3-7B-Chat**, 7B. Aparece só na Tabela II (p. 5), sem referência bibliográfica.
- **CharacterGLM-6B**, 6B. Baseline de personagem (p. 5).
- **ChatPLUG**, tamanho não informado. Baseline de personagem (p. 5).

Evidências:
- "choose Qwen27B-Base as the backbone to develop a multi-tasks RPA named StyleRPA" (p. 4)
- "we instructed GPT4o to emulate the character based on their quotes" (p. 4)
- "ChatGLM3-6B [28], Yi-6B-Chat [29]. (2) Opensource Character Large Language Model(CLLMs) including CharacterGLM-6B [5], ChatPLUG [30]. (3) GPT-4o with role mimicry capability [6]" (p. 5)

### Q4. Avaliação da fidelidade ao estilo

**Rótulo:** LLM como juiz

Um GPT compara cada modelo com o GPT-4o e calcula a taxa de vitória, sem métricas automáticas. A ablação usa 200 amostras, e as Tabelas II e III não informam o número.

Evidências:
- "We utilized GPT as the evaluator, as its reliability has been demonstrated" (p. 5)
- "we randomly selected 200 samples from the test set for evaluation during the ablation experiments" (p. 6)

## 3. Limites e inconsistências

**Números que não batem**
- A Tabela I (p. 3) traz 1.376 personagens para o conjunto próprio. Pelo texto e pela Tabela VII, 485 + 947 dá 1.432 (p. 3, p. 4 e p. 8).
- O texto diz 31.117 entradas de tarefas (p. 4). A Tabela VII soma 32.217 (p. 8).
- A contribuição diz 5% acima do GPT-4o (p. 2). A média da Tabela II dá 4,4 pontos.
- As fontes das citações não batem. O texto diz que parte veio da internet e de discursos públicos (p. 3). A seção de ética diz que tudo vem da Wikipedia e da Wikiquote (p. 8).
- O nome do modelo base aparece como Qwen27B-Base (p. 4) e como Qwen2 (p. 7). Parece espaço perdido na extração do PDF.

**Trechos repetidos ou truncados**
- O item de personagens novos aparece duas vezes na seção V.B, com o mesmo texto (p. 6).
- O resumo foi colado no parágrafo de métricas (p. 5). A frase inicial desse parágrafo fica incompleta.

**Referências e comparações**
- A parte sobre personagens com e sem citações aponta para a Tabela 2 (p. 6). Pela legenda, esses resultados parecem estar na Figura 2 (p. 7). O texto extraído não traz dados dessa figura, então não dá para conferir os números de seis e quatro tarefas.
- No diálogo, o texto diz que o modelo fica um pouco abaixo do GPT-4o (p. 6). A Tabela II mostra 44,0 contra 56,0, uma diferença de 12 pontos.
- Na Tabela III, o texto diz que o desempenho fica geralmente perto do GPT-4o (p. 6). As diferenças chegam a 15,4 em música e 15,8 em diálogo.
- Llama3-7B-Chat aparece só na Tabela II (p. 5), sem referência bibliográfica, e fica fora da lista de baselines do texto (p. 5).

**Avaliação**
- O avaliador é descrito como um modelo mais leve, mas tem o nome GPT-4o (p. 5). A versão não é dada.
- O mesmo GPT-4o gera dados de treino, é baseline e é avaliador (p. 4 e p. 5). Isso é um limite da comparação.
- Os três anotadores revisaram dados de treino, não respostas do modelo (p. 4). Não há avaliação humana do modelo.
- Não informado: número de amostras das Tabelas II e III. O texto cita 3.000 amostras de teste para novas instruções (p. 4), mas não diz se a Tabela II usa todas. Também faltam hiperparâmetros do treino, teste estatístico e versão do avaliador. O texto diz que código e dados serão liberados (p. 5), sem link.

**Outros**
- O conjunto de dados é só em chinês (p. 7).

**Dúvida de rótulo**
- O artigo chama o StyleRPA de agente. O texto descreve ajuste fino e prompts, sem ferramentas nem ciclo de decisão. Por isso não marquei o rótulo agente em Q1.
- O rótulo recuperação se apoia numa frase do texto, que diz que é preciso recuperar personagens parecidos (p. 5). Mas o artigo só descreve a associação entre personagens com e sem citações (p. 3). Não há mecanismo de busca descrito. Quem revisa pode trocar o rótulo.

## 4. Modelo

- ID: claude-haiku-5-5 (Claude Haiku 5.5).
- Esforço: não vejo essa configuração no meu contexto. O nome desta execução é haiku-max, o que sugere esforço máximo, mas não confirmei.
