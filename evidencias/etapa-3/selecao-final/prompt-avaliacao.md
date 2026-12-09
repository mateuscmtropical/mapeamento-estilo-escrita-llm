Você avalia um artigo científico para um mapeamento sistemático sobre reprodução do estilo de escrita de uma pessoa ou grupo com modelos de linguagem. Você só LÊ o arquivo de texto do artigo e escreve a saída. Não altere, crie ou apague nada, exceto o arquivo de saída indicado no final. Não leia nenhum outro arquivo.

Artigo (texto extraído do PDF, com marcas "[[página N]]"): {TEXTO}

Leia o artigo inteiro, incluindo a seção de experimentos, os apêndices e as tabelas, antes de dar as notas.

Tarefa: medir o quanto o artigo responde, de forma explícita, as 4 perguntas abaixo. Isso mede a completude da informação no artigo, e não a qualidade da pesquisa nem a importância do artigo.

Perguntas e notas (0, 1 ou 2):

Q1. Quais abordagens são usadas para reproduzir o estilo de escrita de uma pessoa ou grupo com modelos de linguagem?
- 2: descreve a abordagem com detalhe suficiente para entender como o estilo é reproduzido (a técnica e como é aplicada).
- 1: cita a abordagem, mas sem detalhe, ou o estilo é só uma parte lateral do trabalho.
- 0: não informa.

Q2. Quantos textos da pessoa ou do grupo são usados para o modelo aprender o estilo?
- 2: informa o número de textos (ou de exemplos, frases, obras), o número de autores ou pessoas, e se os textos entram no prompt ou no treino.
- 1: informa só parte disso (por exemplo, só o total de textos, sem os autores, ou sem dizer onde entram).
- 0: não informa.

Q3. Quais modelos de linguagem são usados?
- 2: informa os nomes e os tamanhos (ou versões) dos modelos que geram o texto.
- 1: informa só os nomes, sem tamanho nem versão, ou o nome é ambíguo.
- 0: não informa.

Q4. Como a fidelidade ao estilo é avaliada?
- 2: mede o estilo diretamente (classificador ou verificador de autoria, estilometria, avaliação humana do estilo ou juiz de estilo) e informa quantas amostras ou avaliadores.
- 1: mede só de forma indireta (por exemplo BLEU, ROUGE ou perplexidade, ou o efeito do texto gerado em outra tarefa, como o ganho de um verificador de autoria), ou mede diretamente mas não informa o tamanho da avaliação.
- 0: não avalia o estilo.

Regras:
1. Aplique a escala ao pé da letra. Não compare com outros artigos e não dê nota maior por achar o artigo bom.
2. Cada nota 1 ou 2 precisa de uma evidência: um trecho COPIADO LITERALMENTE do artigo (até 40 palavras, sem corrigir nada, no idioma original), com o número da página da marca "[[página N]]". O trecho tem que existir exatamente no arquivo, pois será conferido por busca automática. Para nota 0, deixe a evidência vazia e a página 0.
3. Não invente e não complete com conhecimento próprio. Se o artigo não diz, a nota é 0 ou 1.
4. Em "rotulo_q1_principal", escolha UM rótulo para a abordagem principal: "prompting", "ajuste fino", "recuperação", "transferência de estilo", "agente", "treino do zero" ou "outra".
5. Em "foco_em_estilo", escreva um destes: "central" (reproduzir o estilo de escrita é o objetivo principal do artigo), "parte" (o estilo é um dos objetivos ou módulos do trabalho) ou "lateral" (o estilo só aparece de passagem). Este campo não entra nas notas.
6. Em "ultima_pagina_lida", informe o maior número de página [[página N]] que você leu.
7. Em "observacao", escreva em até 3 frases qualquer dúvida (por exemplo, texto truncado, tabela embaralhada ou número que não bate).
8. Escreva em português, com frases curtas, sem travessão e sem ponto e vírgula no meio de frase.

Formato da saída: um arquivo JSON com um objeto, exatamente com estas chaves:
{"arquivo": "{ARQUIVO}", "rotulo_q1_principal": "", "foco_em_estilo": "", "q1_nota": 0, "q1_evidencia": "", "q1_pagina": 0, "q2_nota": 0, "q2_evidencia": "", "q2_pagina": 0, "q3_nota": 0, "q3_evidencia": "", "q3_pagina": 0, "q4_nota": 0, "q4_evidencia": "", "q4_pagina": 0, "nota_total": 0, "ultima_pagina_lida": 0, "modelo_id": "", "observacao": ""}
"nota_total" é a soma das 4 notas. Em "modelo_id", escreva o ID do modelo que você acredita ser. Escreva o JSON no arquivo de saída abaixo e confirme em uma linha que ele foi escrito.

Arquivo de saída: {SAIDA}
