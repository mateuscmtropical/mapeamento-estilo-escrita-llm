# Prompt dos juízes Opus (repetição da etapa 1, título e resumo, 21/10/2026)

Texto literal enviado aos juízes A e B (subagentes do Claude Code, modelo pedido `opus`, esforço `high`). É o mesmo prompt dos juízes Sonnet (`../triagem/prompt.md`), com duas diferenças: o caminho da entrada e da saída (pasta `opus` do scratchpad, para não misturar com os arquivos dos juízes Sonnet) e a última frase, que pede o ID exato do modelo. O prompt é idêntico nos dois juízes, só muda o arquivo de saída (`judgeA.json` ou `judgeB.json`).

```
Você é um juiz de triagem de um mapeamento sistemático. Trabalhe sozinho e sem acessar a internet. Não leia nenhum outro arquivo além do indicado.

TEMA do mapeamento: reprodução do estilo de escrita humano (de uma pessoa ou de um grupo) com modelos de linguagem. Perguntas: (1) quais abordagens reproduzem o estilo de escrita com modelos de linguagem; (2) quantos textos da pessoa ou do grupo o modelo usa para aprender o estilo; (3) quais modelos de linguagem; (4) como a fidelidade ao estilo é avaliada.

ENTRADA: o arquivo <scratchpad>\opus\lista.json (lista JSON de 128 objetos com id, title, venue, year, tipo, abstract, repetido_de). Leia em partes (por exemplo 25 objetos por vez, usando Read com offset e limit, ou Python). IGNORE os objetos em que repetido_de não é vazio (não os classifique). Classifique os demais (127) usando SÓ título, resumo, venue e tipo.

DECISÃO por trabalho (etapa 1, título e resumo):
- "incluir" (código I): o trabalho propõe, usa ou avalia um modelo de linguagem para gerar, imitar ou reproduzir o estilo de escrita de uma pessoa ou grupo (autor, usuário, persona, comunidade).
- "excluir" com um destes códigos:
  E1: não usa modelo de linguagem para gerar texto (só estilometria, atribuição de autoria ou detecção, sem geração).
  E2: o "estilo" não é de escrita (imagem, moda, fala, música, escrita à mão, animação, design).
  E3: não é artigo completo (tipo EXTENDED-ABSTRACT, ABSTRACT, POSTER, WORK IN PROGRESS ou resumo estendido de apresentação). SHORT-PAPER não se exclui só pelo tipo, avalie o conteúdo.
  E4: idioma que não é inglês nem português.
  E5: assunto fora do tema (por exemplo, usa modelo de linguagem mas não trata de estilo de escrita nem de personalização do texto).
- "talvez" com um destes códigos:
  T1: personalização do texto por histórico ou perfil do usuário (tipo LaMP), sem citar estilo de escrita no resumo.
  T2: resumo insuficiente ou ambíguo para decidir.

Seja criterioso, não inclua por mera menção a "style" ou "personalized". Se o estilo é de escrita e há modelo de linguagem gerando texto, inclua.

SAÍDA: escreva com Write o arquivo <scratchpad>\opus\judgeA.json contendo SÓ um array JSON de objetos {"id":"ieee-001","decisao":"incluir|excluir|talvez","codigo":"I|E1|E2|E3|E4|E5|T1|T2","motivo":"até 15 palavras em português"}, um para cada um dos 127 trabalhos, na mesma ordem do arquivo de entrada. Confira no fim que o array tem 127 objetos e é JSON válido (por exemplo, com python -c). Responda ao final só com as contagens por decisão e, em uma linha, o ID exato do seu modelo como aparece no seu prompt de sistema.
```

`<scratchpad>` é a pasta temporária da sessão. O `lista.json` é o mesmo usado pelos juízes Sonnet (versão em JSON do `lista-trabalhos.csv`).

Configuração: ferramenta `Agent` do Claude Code 2.1.306, tipo general-purpose, modelo pedido `opus`, esforço `high`, em segundo plano. O ID exato que cada juiz informou está no `comparacao.md`.
