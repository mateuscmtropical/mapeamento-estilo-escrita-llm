# Validação dos 15 incluídos com Fable 5.2 (09/11/2026)

Revalidação dos 15 incluídos finais com o modelo Fable 5.2 no esforço `high`, seguindo a mesma metodologia das rodadas anteriores, com um artigo por agente e no máximo 3 agentes simultâneos.

## Como foi feito

- Modelo: pedido `fable`, esforço `high`. Os 15 agentes relataram o ID `claude-fable-5-2`, conferido na resposta de cada um, sem outra fonte.
- Ferramenta: `Agent` do Claude Code 2.1.321, tipo general-purpose, em segundo plano. Sessão principal: Claude Opus 5.5 (`claude-opus-5-5`).
- 15 agentes novos, sem contexto anterior, 1 artigo cada. Nunca mais de 3 rodando ao mesmo tempo (um novo só era disparado quando outro terminava).
- Textos: os mesmos extraídos com `pypdf` usados na extração (`evidencias/etapa-2/extracao/texto/`), copiados para a pasta temporária da sessão. As marcas de página nesses arquivos são `[[página n]]`, em minúsculas, e o prompt diz `[[PÁGINA n]]`, como no da repetição Opus.
- Prompt: o da repetição com Opus na etapa 2 (`../triagem-opus/prompt-etapa-2.md`), na versão de um artigo. Texto literal abaixo, com `{ID}` trocado pelo id de cada artigo.

```
MODO SOMENTE LEITURA. Sua tarefa é só ler um arquivo de texto (texto extraído de PDF, com marcas [[PÁGINA n]]) e responder. Não edite, apague, mova nem execute nada, não acesse a internet e não leia nenhum outro arquivo além do indicado. A única escrita permitida é criar com Write o arquivo de saída indicado no fim.

Você é revisor de um mapeamento sistemático sobre reprodução do estilo de escrita humano (de uma pessoa ou de um grupo) com modelos de linguagem. Perguntas do mapeamento: (1) quais abordagens reproduzem o estilo de escrita com modelos de linguagem; (2) quantos textos da pessoa ou do grupo o modelo usa para aprender o estilo; (3) quais modelos de linguagem; (4) como a fidelidade ao estilo é avaliada.

ARTIGO (texto, caminho completo): <scratchpad>\fable\full\{ID}.txt

Leia o artigo inteiro (resumo, introdução, método, resultados e conclusão) e decida se ele realmente trata do tema:
- "incluir" (código I): o artigo propõe, usa ou avalia um modelo de linguagem para gerar, imitar ou reproduzir o estilo de escrita de uma pessoa ou grupo (autor, usuário, persona, comunidade). Personalização que usa textos escritos pela própria pessoa para o texto gerado soar como ela também conta.
- "excluir", com um código:
  E1: não usa modelo de linguagem para gerar texto (só estilometria, atribuição de autoria ou detecção, sem geração).
  E2: o "estilo" não é de escrita (imagem, moda, fala, música, escrita à mão, animação, design).
  E3: não é artigo completo (resumo estendido, pôster, trabalho em andamento).
  E4: idioma que não é inglês nem português.
  E5: assunto fora do tema. Inclui personalização só por preferências, avaliações ou histórico de interação (cliques, notas), sem imitar a escrita da pessoa, e usos do modelo de linguagem que não tratam de estilo de escrita.
- "talvez" (código T): só se, mesmo lendo tudo, o artigo continuar ambíguo.

Seja criterioso: não inclua por mera menção a "style" ou "personalized". Baseie-se no texto completo, não só no resumo.

SAÍDA: escreva com Write o arquivo <scratchpad>\fable\saidas\{ID}.json contendo apenas um array JSON com 1 objeto, sem texto antes ou depois e sem bloco de código:
[{"arquivo":"nome.txt","decisao":"incluir|excluir|talvez","codigo":"I|E1|E2|E3|E4|E5|T","motivo":"até 25 palavras em português","estilo_alvo":"estilo de quem ou de que grupo o artigo reproduz, ou vazio","modelos":"modelos de linguagem usados, ou vazio","evidencia":"trecho curto do artigo (até 20 palavras) que sustenta a decisão, com a seção"}]
Confira que é JSON válido. Responda ao final só com "ok" e, em uma linha, o ID exato do seu modelo como aparece no seu prompt de sistema.
```

`<scratchpad>` é a pasta temporária da sessão. Saídas brutas em `saidas/` (um JSON por artigo).

## Resultado

**Os 15 foram incluídos (código I).** Nenhum excluído e nenhum talvez.

| Artigo | Gemini (etapa 2) | Opus 5.5 (etapa 2) | Fable 5.2 |
|---|---|---|---|
| os 15 finais | incluir | incluir | incluir |

O `acm-029`, que o Opus tinha cortado na etapa 1 (título e resumo), foi incluído pelo Fable lendo o texto completo: o ChatGPT continua o texto de cada participante mantendo o tom e o vernáculo dele.

## Conferências

- 15 de 15 arquivos com JSON válido e 1 objeto, com o nome de arquivo certo.
- Trechos de evidência: conferidos por script contra o texto do artigo. 14 achados direto. O do `ieee-074` junta duas partes da mesma linha com "...", e as duas partes existem (linha 131 do texto).

## Limites

- Só valida inclusão. Esta rodada não lê os excluídos, então não diz se faltou algum artigo nos 15.
- Os agentes viram só os 15 que já estavam incluídos, sem artigos excluídos misturados. Isso pode puxar para "incluir".
- Cada agente executou uma única rodada, com 3 a 7 chamadas e duração entre 8 e 28 segundos. Não foi verificado se cada agente leu o artigo inteiro, nem foram inspecionadas as transcrições.
- A leitura utilizou o texto extraído, e não o PDF original (assim como no Opus, diferentemente do Gemini).
- As ressalvas da extração continuam: alguns dos 15 usam estilo só como parte do trabalho (o Fable também incluiu esses).
