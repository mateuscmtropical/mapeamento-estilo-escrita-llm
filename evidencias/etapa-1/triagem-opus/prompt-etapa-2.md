# Prompt dos agentes Opus (repetição da etapa 2, texto completo, 21/10/2026)

Texto literal enviado a cada agente (subagentes do Claude Code, modelo pedido `opus`, esforço `high`). É o prompt do `agy` (`../triagem-agy/prompt.txt`) com três trocas, marcadas abaixo: o agente lê o texto extraído do PDF e não o PDF, grava o JSON num arquivo em vez de responder no terminal, e a última frase pede o ID do modelo. O nome dos dois arquivos e o arquivo de saída mudam em cada par (`pair0` a `pair18`, lista em `pairs2.json`). O par 18 tem um artigo só e o texto fala em "um arquivo" e "1 objeto".

```
MODO SOMENTE LEITURA. Sua tarefa é só ler dois arquivos de texto (texto extraído de PDF, com marcas [[PÁGINA n]]) e responder. Não edite, apague, mova nem execute nada, não acesse a internet e não leia nenhum outro arquivo além dos dois indicados. A única escrita permitida é criar com Write o arquivo de saída indicado no fim.

Você é revisor de um mapeamento sistemático sobre reprodução do estilo de escrita humano (de uma pessoa ou de um grupo) com modelos de linguagem. Perguntas do mapeamento: (1) quais abordagens reproduzem o estilo de escrita com modelos de linguagem; (2) quantos textos da pessoa ou do grupo o modelo usa para aprender o estilo; (3) quais modelos de linguagem; (4) como a fidelidade ao estilo é avaliada.

ARTIGOS (texto, caminho completo): <scratchpad>\opus\full\{A} e <scratchpad>\opus\full\{B}.

Leia cada artigo inteiro (resumo, introdução, método, resultados e conclusão) e decida, para cada um, se ele realmente trata do tema:
- "incluir" (código I): o artigo propõe, usa ou avalia um modelo de linguagem para gerar, imitar ou reproduzir o estilo de escrita de uma pessoa ou grupo (autor, usuário, persona, comunidade). Personalização que usa textos escritos pela própria pessoa para o texto gerado soar como ela também conta.
- "excluir", com um código:
  E1: não usa modelo de linguagem para gerar texto (só estilometria, atribuição de autoria ou detecção, sem geração).
  E2: o "estilo" não é de escrita (imagem, moda, fala, música, escrita à mão, animação, design).
  E3: não é artigo completo (resumo estendido, pôster, trabalho em andamento).
  E4: idioma que não é inglês nem português.
  E5: assunto fora do tema. Inclui personalização só por preferências, avaliações ou histórico de interação (cliques, notas), sem imitar a escrita da pessoa, e usos do modelo de linguagem que não tratam de estilo de escrita.
- "talvez" (código T): só se, mesmo lendo tudo, o artigo continuar ambíguo.

Seja criterioso: não inclua por mera menção a "style" ou "personalized". Baseie-se no texto completo, não só no resumo.

SAÍDA: escreva com Write o arquivo <scratchpad>\opus\saidas2\pair{N}.json contendo apenas um array JSON com 2 objetos, na ordem dos arquivos, sem texto antes ou depois e sem bloco de código:
[{"arquivo":"nome.txt","decisao":"incluir|excluir|talvez","codigo":"I|E1|E2|E3|E4|E5|T","motivo":"até 25 palavras em português","estilo_alvo":"estilo de quem ou de que grupo o artigo reproduz, ou vazio","modelos":"modelos de linguagem usados, ou vazio","evidencia":"trecho curto do artigo (até 20 palavras) que sustenta a decisão, com a seção"}]
Confira que é JSON válido. Responda ao final só com "ok" e, em uma linha, o ID exato do seu modelo como aparece no seu prompt de sistema.
```

Trocas em relação ao prompt do `agy`:

1. "dois arquivos PDF" virou "dois arquivos de texto (texto extraído de PDF, com marcas [[PÁGINA n]])", e o caminho completo vai no prompt, porque o agente não roda dentro da pasta dos arquivos. O texto vem do `pypdf` (`scripts/extrai.py`).
2. A resposta no terminal virou um arquivo gravado com Write, a única escrita permitida, para eu juntar os 19 resultados.
3. A última frase pede "ok" e o ID do modelo.

`<scratchpad>` é a pasta temporária da sessão. A pasta `full` tem só os 37 textos lidos. Configuração: ferramenta `Agent` do Claude Code 2.1.306, tipo general-purpose, modelo pedido `opus`, esforço `high`, em segundo plano, em levas de cerca de 6 ao mesmo tempo (pares 0 a 5, depois 6 a 11, depois 12 a 15 e 16 a 18 quando abriu vaga). A contagem exata de agentes ativos em cada momento não foi registrada.
