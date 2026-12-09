# Resumo: Towards Realistic Generation: A Multi-Task Agent for Imitating Diverse Character Linguistic Styles

Texto lido: ieee-033.txt (IJCNN 2025). As páginas seguem as marcas [[página N]] do texto extraído.

## 1. Resumo

Agentes que interpretam personagens (RPAs) copiam atributos básicos da pessoa, mas quase não copiam o estilo de escrita. Os conjuntos de dados existentes também cobrem só diálogo. Os autores criam o MRstyle, com 485 pessoas reais que têm citações e 947 sem citações, em sete tarefas. Eles ajustam o modelo Qwen27B-Base com esses dados, misturados a dados gerais, e criam o StyleRPA. O GPT-4o avalia os resultados em comparações par a par. O resultado principal: o StyleRPA vence o GPT-4o em 6 das 7 tarefas com instruções novas, com taxa média de vitória de 52,2%. Com personagens não vistas, vence em 3 das 7 tarefas, com média de 48,2%.

## 2. Perguntas de pesquisa

### Q1. Abordagem

**Rótulo:** ajuste fino, prompting, recuperação.

**Descrição:** O artigo ajusta um modelo com instruções. Os dados de treino saem de prompts ao GPT-4o. Para pessoas sem citações, o artigo usa citações de pessoas parecidas.

Evidências:
- Ajuste fino (p. 4): "we devise a two-scenario instruction fine-tuning framework based on potential real-world user inputs"
- Prompting (p. 3): "we will use this character information to prompt GPT-4o to generate instruction-response pairs tailored to different tasks."
- Recuperação (p. 5): "Due to the lack of quotation data, we need to retrieve similar characters and infer the linguistic style of the budding characters based on their quotations."

### Q2. Quantidade de textos

**Resposta:** 3.208 citações (Tabela VII). São 485 pessoas com citações, de 3 a 10 cada, e 947 pessoas sem citações. As citações entram no treino, nos dados de ajuste fino. Também entram como entrada do prompt, em um dos formatos.

Evidências:
- p. 3: "we acquired 485 seed characters accompanied by quotations, each with 3 to 10 quotations, and 947 budding characters without quotations."
- p. 4: "We designed two types of input formats for instruction fine-tuning data for these characters: 1) Providing both character information and quotations."
- p. 8 (Tabela VII): "Characters # Seed Characters # Budding Characters # Quotations" e "485 947 3208"

### Q3. Modelos de linguagem

- StyleRPA, feito sobre o "Qwen27B-Base" (p. 4). Na conclusão aparece "Qwen2" (p. 7). No texto extraído, nome e tamanho aparecem juntos. O artigo não dá o tamanho em outro lugar.
- Linhas de base que geram texto no estilo: ChatGLM3-6B, Yi-6B-Chat, Llama3-7B-Chat, ChatPLUG, CharacterGLM-6B e GPT-4o (p. 5). O artigo não informa o tamanho do ChatPLUG.
- GPT-4o também gera os dados de treino (p. 3).

Evidências:
- p. 4: "choose Qwen27B-Base as the backbone to develop a multi-tasks RPA named StyleRPA."
- p. 7: "we empower Qwen2 to become a multi-task Role-Play Agent StyleRPA"
- p. 5: "(2) Opensource Character Large Language Model(CLLMs) including CharacterGLM-6B [5], ChatPLUG [30]."
- p. 5: "(3) GPT-4o with role mimicry capability [6]."
- p. 3: "we will use this character information to prompt GPT-4o to generate instruction-response pairs tailored to different tasks."

### Q4. Avaliação da fidelidade ao estilo

**Rótulo:** LLM como juiz.

**Descrição:** O GPT-4o compara pares de respostas, com prompts adaptados do AlpacaEval, e o resultado é a taxa de vitória. O texto não usa métrica automática de texto. O texto não relata avaliação humana do estilo. Três anotadores revisaram só dados de treino. Foram 3.000 amostras de teste e 200 no estudo de ablação. O artigo não diz quantas amostras entram em cada tabela.

Evidências:
- p. 5: "We utilized GPT as the evaluator, as its reliability has been demonstrated [26], [27]."
- p. 5: "Therefore, we did not employ automated metrics to evaluate our model."
- p. 4: "For this, we selected 3,000 test samples across seven tasks"
- p. 6: "we randomly selected 200 samples from the test set for evaluation during the ablation experiments."
- p. 4: "we also selected three experienced annotators to check the annotation results and select low-quality responses for re-generation."

## 3. Limites e inconsistências

- **Número de pessoas.** A Tabela I, linha "Ours", mostra 1376 (p. 3). A seção III soma 485 + 947 = 1.432.
- **Número de entradas.** O texto diz "amounting to a total of 31,117 data entries." (p. 4). A soma da Tabela VII dá 32.217 (p. 8: "3469 3033 3276 3573 3604 3306 11956").
- **Avaliador.** O texto diz "Considering the cost of GPT-4o, we opted for a lighter model, GPT-4o, with comparable performance for evaluation." (p. 5). O nome é igual ao do modelo caro. Não está claro qual modelo avaliou.
- **Nome do modelo base.** "Qwen27B-Base" na seção IV (p. 4) e "Qwen2" na conclusão (p. 7). O tamanho não está claro.
- **Comparação indireta.** "Specifically, the performance of each model was compared against GPT-4o," (p. 5). As linhas de base não foram comparadas direto com o StyleRPA. A frase de superioridade sobre as linhas de base depende disso.
- **Dados de treino sintéticos.** "we instructed GPT4o to emulate the character based on their quotes alongside the posterior information to generate responses." (p. 4). Os exemplos de treino são respostas do GPT-4o, não textos das pessoas.
- **Texto e tabela não batem.** O texto diz "on other tasks, our model's performance was generally close to that of GPT4o." (p. 6). Na Tabela III, Música e Diálogo ficam cerca de 15 pontos abaixo (42,3 contra 57,7 e 42,1 contra 57,9).
- **Tabela citada errada.** "As shown in Table 2, For the seed character, StyleRPA outperformed GPT-4o on six tasks." (p. 6). A Tabela II não tem esse corte. O resultado deve estar na Figura 2 (p. 7), que não foi lida como dado.
- **Parágrafo repetido.** "Performance of unseen characters: Table III presents the GPT evaluation scores" aparece nos itens b e d (p. 6).
- **Texto colado.** No item de métricas, o texto do resumo aparece dentro da seção V.A: "b) Evaluation metrics: The similarity of The advent of large language models (LLMs) has significantly propelled the advancement of Role-Playing Agents (RPAs)." (p. 5).
- **Ganho na introdução.** A introdução diz "even exceeding GPT-4o 5% in the scenario of mimicking characters with quotations." (p. 2). A média da Tabela II é 52,2 contra 47,8, ou 4,4 pontos.
- **Poucos personagens novos.** "We selected 10 new characters for testing" (p. 4).
- **Código e dados.** "The code and data will be released." (p. 5). Não há link no texto.
- **Idioma.** Os autores afirmam: "our dataset only contains Chinese data, lacking data in some other languages." (p. 7).
- **Ausente.** Não há número de amostras por tabela (Tabelas II e III), nem avaliação humana do estilo.

## 4. Modelo

Acredito ser claude-haiku-5-5 (Claude Haiku 5.5). Esforço: não sei confirmar. O nome da execução sugere "high", mas esse dado não está no meu contexto.
