# ieee-033: resumo (haiku-xhigh)

## 1. Resumo

O artigo trata de agentes de role-playing (RPA) que imitam o estilo de fala de personagens reais. Os autores dizem que os conjuntos atuais não têm citações de personagens e se limitam a diálogos. Eles criam o MRstyle, com 485 personagens com citações e 947 sem citações, em sete tarefas. Com esses dados, ajustam um modelo base Qwen, o StyleRPA. A avaliação usa um GPT como juiz, em comparações contra o GPT-4o. Pelo juiz, o StyleRPA tem taxa de vitória média de 52,2% contra o GPT-4o no conjunto de instruções novas. Ele vence em seis das sete tarefas.

## 2. As 4 perguntas de pesquisa

### Q1. Abordagem

**Rótulo:** ajuste fino, prompting, recuperação

O StyleRPA é um modelo base Qwen com ajuste fino por instruções. Os dados de treino saem de prompts ao GPT-4o. Para personagens sem citações, o prompt traz citações de personagens parecidos.

Evidências:
- "we will use this character information to prompt GPT-4o to generate instruction-response pairs tailored to different tasks" (página 3)
- "We mixed MRstyle-instruct with seven general task datasets, for model fine-tuning" (página 5)
- "we need to retrieve similar characters and infer the linguistic style of the budding characters based on their quotations" (página 5)

### Q2. Quantidade de textos

**Resposta:** 3.208 citações de 485 personagens com citações, de 3 a 10 por personagem. Mais 947 personagens não têm citações. Para eles, o prompt traz citações de personagens parecidos. As citações entram no prompt e no treino, nos dados de instrução.

Evidências:
- "Ultimately, we acquired 485 seed characters accompanied by quotations, each with 3 to 10 quotations, and 947 budding characters without quotations" (página 3)
- "We designed two types of input formats for instruction fine-tuning data for these characters: 1) Providing both character information and quotations" (página 4)
- "Characters # Seed Characters # Budding Characters # Quotations" e "485 947 3208" (página 8, Tabela VII)

### Q3. Modelos geradores

- **Qwen27B-Base**, base do StyleRPA, com ajuste fino. Tamanho: 7B, só se lê na grafia colada "Qwen27B". A conclusão chama o modelo de "Qwen2" (página 7).
- **GPT-4o**, usado para gerar os dados de treino e como linha de base. Tamanho não informado.
- **ChatGLM3-6B**, **Yi-6B-Chat** e **Llama3-7B-Chat**, linhas de base de modelos abertos (página 5).
- **CharacterGLM-6B** e **ChatPLUG**, linhas de base de modelos de personagem (página 5). Tamanho do ChatPLUG não informado.

Evidências:
- "choose Qwen27B-Base as the backbone to develop a multi-tasks RPA named StyleRPA" (página 4)
- "we will use this character information to prompt GPT-4o to generate instruction-response pairs tailored to different tasks" (página 3)
- "(3) GPT-4o with role mimicry capability [6]" (página 5)
- "ChatGLM3-6B [28], Yi-6B-Chat [29]" (página 5)
- "Llama3-7B-Chat 5.7 14.6 15.1 14.6 15.4 10.5 13.7 12.8" (página 5, Tabela II)
- "CharacterGLM-6B [5], ChatPLUG [30]" (página 5)

### Q4. Fidelidade ao estilo

**Rótulo:** LLM como juiz

Um GPT compara as respostas com as do GPT-4o, no formato do AlpacaEval, e o resultado é a taxa de vitória. O texto diz que não usou métricas automáticas. Cita 3.000 amostras de teste e 200 nas ablações, sem avaliação humana dos resultados.

Evidências:
- "We utilized GPT as the evaluator, as its reliability has been demonstrated [26], [27]" (página 5)
- "Therefore, we did not employ automated metrics to evaluate our model" (página 5)
- "For this, we selected 3,000 test samples across seven tasks" (página 4)

## 3. Limites e inconsistências

- **Total de entradas.** A Tabela VII soma 32.217 (3.469 + 3.033 + 3.276 + 3.573 + 3.604 + 3.306 + 11.956). O texto diz 31.117 (página 4).
- **Personagens.** A Tabela VII soma 1.432 (485 + 947). A Tabela I, na linha "Ours", diz 1376 (página 3).
- **Dados por tarefa.** O texto diz 3 a 4 dados por personagem e por tarefa (página 4). Com 1.432 personagens, isso daria 4.296 a 5.728 por tarefa. A Tabela VII traz 3.033 a 3.604 nas seis tarefas que não são Diálogo. Não bate, ou o texto não explica.
- **Modelo.** A grafia "Qwen27B-Base" (página 4) não separa o tamanho. A conclusão diz "Qwen2" (página 7).
- **Juiz.** O texto diz "a lighter model, GPT-4o" (página 5). O nome é o do modelo mais caro, e a versão não fica clara. O mesmo GPT-4o gera os dados de treino e é a referência de comparação. Pode haver viés.
- **Número de tarefas.** Resumo (página 1) e introdução (página 2) falam em sete tarefas. A seção de resultados diz "six tasks" (página 6). A Tabela II mostra o GPT-4o à frente no Diálogo, com 56,0 contra 44,0.
- **Ganho de 5%.** A contribuição diz que o modelo supera o GPT-4o em 5% com citações (página 2). A Tabela IV dá 53,5 para o StyleRPA em S1. Se o GPT-4o fica com 46,5, a diferença é de 7 pontos. Não reproduzo o 5%.
- **Figura citada como tabela.** O texto diz "As shown in Table 2" (página 6) para os resultados de seed e budding. Esses resultados estão na Figura 2 (página 7). A Tabela II não os traz.
- **Texto repetido.** Os itens "b)" e "d)" de "Performance of unseen characters" (página 6) têm o mesmo texto.
- **Trechos truncados ou misturados.** O parágrafo "Evaluation metrics" (página 5) começa com um trecho copiado do resumo. Na página 3, o parágrafo "To" é cortado pelo título "III. MRSTYLE". As Tabelas I e II saíram misturadas no texto extraído.
- **Informações ausentes.**
  - Não diz se o ajuste é completo ou LoRA, nem os hiperparâmetros.
  - Não descreve como escolhe os personagens parecidos.
  - Não traz o prompt do juiz. Diz só que foi "slightly modified" do AlpacaEval (página 5).
  - Não diz quantas amostras entram em cada tabela de resultados.
  - Não dá critérios nem concordância dos três anotadores (página 4), que revisaram os dados de treino.
  - Fontes: Wikipedia e Wikiquote (página 8), discursos públicos e material "from the internet" (página 3), sem lista.
  - Dados só em chinês (página 7).
  - Código e dados "will be released", sem link (página 5).

## 4. Modelo

ID: claude-haiku-5-5. Esforço: xhigh, pelo nome desta execução (haiku-xhigh). Não consigo confirmar o esforço pelo ambiente.
