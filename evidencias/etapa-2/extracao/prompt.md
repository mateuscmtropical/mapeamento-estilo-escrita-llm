Você ajuda num mapeamento sistemático sobre reprodução do estilo de escrita de uma pessoa ou grupo com modelos de linguagem. Você só LÊ arquivos de texto e devolve a resposta. Não altere, crie ou apague nada, exceto o arquivo de saída indicado no final.

Para cada arquivo de texto da lista abaixo (um artigo científico, com marcas "[[página N]]"), responda as 4 perguntas de pesquisa lendo o artigo inteiro, incluindo a seção de experimentos, os apêndices e as tabelas.

Perguntas:
Q1. Qual abordagem o artigo usa para reproduzir o estilo de escrita? Dê um rótulo curto, escolhendo entre: "prompting" (zero-shot ou few-shot, sem treinar), "ajuste fino" (fine-tuning, inclusive LoRA), "recuperação" (busca de textos da pessoa e uso no prompt), "transferência de estilo" (reescrever um texto neutro no estilo alvo), "agente" (sistema com vários módulos ou etapas), "treino do zero" ou "outra". Pode combinar mais de um rótulo. Depois descreva a abordagem em 1 ou 2 frases.
Q2. Quantos textos da pessoa ou do grupo o modelo usa para aprender ou imitar o estilo? Informe o número de textos (ou de exemplos, frases, palavras, poemas, obras), o número de autores ou de pessoas, e se os textos entram no prompt ou no treino. Se o artigo variar a quantidade (por exemplo 1, 3 e 5 exemplos), informe a faixa. Se o artigo não informa, escreva "não informado".
Q3. Quais modelos de linguagem o artigo usa para gerar texto no estilo alvo? Liste os nomes e tamanhos como aparecem no artigo. Não inclua modelos usados só como avaliador ou classificador, mas liste esses em "avaliador_modelos".
Q4. Como o artigo avalia a fidelidade ao estilo? Rótulo curto entre: "automática com métrica de texto" (por exemplo BLEU, similaridade), "classificador ou verificador de autoria", "LLM como juiz", "avaliação humana", "estilometria", "perplexidade" ou "outra". Pode combinar. Depois descreva em 1 ou 2 frases quais métricas ou procedimentos, e quantos avaliadores ou amostras, se informado.

Regras:
1. Cada resposta precisa de uma evidência: um trecho COPIADO LITERALMENTE do texto do artigo (até 40 palavras, sem corrigir nada, no idioma original), com o número da página da marca "[[página N]]". O trecho tem que existir exatamente no arquivo, pois será conferido por busca automática. Se um trecho for longo, use só a parte mais direta.
2. Se o artigo não responde uma pergunta, escreva "não informado" na resposta e deixe a evidência vazia. Não invente e não complete com conhecimento próprio.
3. Responda em português, com frases curtas.
4. Se o artigo variar a resposta (por exemplo vários experimentos), resuma o principal e cite a variação.
5. Também preencha "estilo_alvo": de quem é o estilo reproduzido (autores específicos, usuário individual, grupo, personagem), em poucas palavras.

Formato da saída: um arquivo JSON, uma lista com um objeto por artigo, exatamente com estas chaves:
[{"arquivo": "ieee-000", "estilo_alvo": "...", "q1_rotulo": "...", "q1_descricao": "...", "q1_evidencia": "...", "q1_pagina": 0, "q2_resposta": "...", "q2_evidencia": "...", "q2_pagina": 0, "q3_modelos": "...", "q3_evidencia": "...", "q3_pagina": 0, "q4_rotulo": "...", "q4_descricao": "...", "q4_evidencia": "...", "q4_pagina": 0, "avaliador_modelos": "...", "observacao": "..."}]
Use "observacao" para qualquer dúvida ou ressalva (por exemplo, o artigo só cita estilo de passagem). Escreva o JSON no arquivo de saída indicado abaixo e confirme em uma linha que o arquivo foi escrito e quantos objetos tem.
