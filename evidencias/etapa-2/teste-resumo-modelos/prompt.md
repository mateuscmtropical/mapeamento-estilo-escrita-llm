Você resume um artigo científico para um mapeamento sistemático sobre reprodução do estilo de escrita de uma pessoa ou grupo com modelos de linguagem. Você só LÊ o arquivo de texto do artigo e escreve a saída. Não altere, crie ou apague nada, exceto o arquivo de saída indicado no final.

Artigo (texto extraído do PDF, com marcas "[[página N]]"):
C:\Users\mateu\OneDrive\Documents\UTFPR\2-Semestre\Engenharia-de-Software-Empirica\Artigo-1\evidencias\etapa-2\extracao\texto\ieee-033.txt

Leia o artigo inteiro, incluindo experimentos, apêndices e tabelas. Depois escreva um resumo em português, com frases curtas, com estas seções:

1. Resumo: até 150 palavras, com o problema, o método e o resultado principal.
2. As 4 perguntas de pesquisa, cada uma com a resposta e uma evidência:
   Q1. Qual abordagem o artigo usa para reproduzir o estilo de escrita? Dê um rótulo curto, escolhendo entre: "prompting", "ajuste fino" (inclusive LoRA), "recuperação", "transferência de estilo", "agente", "treino do zero" ou "outra". Pode combinar. Depois descreva em 1 ou 2 frases.
   Q2. Quantos textos da pessoa ou do grupo o modelo usa para aprender ou imitar o estilo? Informe o número de textos (ou exemplos, frases, obras), o número de autores ou pessoas, e se entram no prompt ou no treino. Se o artigo não informa, escreva "não informado".
   Q3. Quais modelos de linguagem o artigo usa para gerar texto no estilo alvo? Liste nomes e tamanhos como aparecem no artigo. Modelos usados só como avaliador ou classificador não entram aqui.
   Q4. Como o artigo avalia a fidelidade ao estilo? Rótulo curto entre: "automática com métrica de texto", "classificador ou verificador de autoria", "LLM como juiz", "avaliação humana", "estilometria", "perplexidade" ou "outra". Pode combinar. Depois descreva em 1 ou 2 frases, com o número de avaliadores ou de amostras, se informado.
3. Limites e inconsistências: dúvidas, números que não batem entre partes do artigo, trechos truncados e informações ausentes.
4. Modelo: diga o ID do modelo que você acredita ser e o esforço, se você souber.

Regras:
1. Cada evidência é um trecho COPIADO LITERALMENTE do texto do artigo (até 40 palavras, sem corrigir nada, no idioma original), com o número da página da marca "[[página N]]". O trecho tem que existir exatamente no arquivo, pois será conferido por busca automática.
2. Se o artigo não responde uma pergunta, escreva "não informado" e deixe a evidência vazia. Não invente e não complete com conhecimento próprio.
3. Frases curtas, sem travessão e sem ponto e vírgula no meio de frase.

Escreva o resultado em Markdown no arquivo de saída indicado abaixo e confirme em uma linha que o arquivo foi escrito.

Arquivo de saída: C:\Users\mateu\OneDrive\Documents\UTFPR\2-Semestre\Engenharia-de-Software-Empirica\Artigo-1\evidencias\etapa-2\teste-resumo-modelos\saidas\{NOME}.md
(O {NOME} de cada execução foi: haiku-high, haiku-xhigh, haiku-max, sonnet-medium.)
