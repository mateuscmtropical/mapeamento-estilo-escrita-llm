# Verificação do teste de resumo (ieee-033), 16/11/2026

Conferido por script contra o texto extraído (`extracao/texto/ieee-033.txt`), sem consulta ao PDF. Script: busca de cada trecho entre aspas (sem considerar espaços e quebras de linha) e comparação da página citada com a marca `[[página N]]`.

| Execução | Trechos entre aspas | Existem no texto | Página diferente | Tempo | Tokens do agente | Usos de ferramenta |
|---|---|---|---|---|---|---|
| haiku-high | 29 | 29 | 0 | 180 s | 103 mil | 6 |
| haiku-xhigh | 22 | 22 | 0 | 223 s | 114 mil | 5 |
| haiku-max | 9 | 9 | 0 | 709 s | 188 mil | 15 |
| sonnet-medium | 7 | 7 | 0 | 32 s | 63 mil | 3 |

No sonnet-medium, 3 linhas de evidência vieram sem número de página.

## Respostas às 4 perguntas

- QP2 e QP4: iguais nas 4 execuções e iguais ao CSV (485 personagens com citações, 947 sem, 3.208 citações, LLM como juiz).
- QP1: o CSV tem só "ajuste fino". Os três Haiku marcaram ajuste fino, prompting e recuperação. O Sonnet marcou ajuste fino e prompting. O haiku-max duvidou do rótulo "recuperação" por escrito.
- QP3: os mesmos modelos nas 4. O Llama3-7B-Chat só aparece na Tabela II e não está na lista de linhas de base do texto (linhas 182 a 213 do texto extraído). O haiku-max e o sonnet-medium notaram isso. O haiku-high e o haiku-xhigh o trataram como linha de base sem ressalva.

## Inconsistências do artigo achadas e confirmadas no texto

- Tabela I com 1376 personagens contra 485 + 947 = 1.432: as 4.
- 31.117 entradas no texto contra 32.217 na soma da Tabela VII: as 4.
- Avaliador descrito como "a lighter model, GPT-4o": as 4.
- "Table 2" onde os resultados estão na Figura 2: as 4.
- Trecho do resumo colado na seção de métricas: as 4.
- Fontes das citações: a página 3 diz Wikipedia mais material "from the internet" e discursos públicos, e a página 8 diz que tudo vem da Wikipedia e da Wikiquote (linhas 121 e 275): só o haiku-max apontou como contradição.
- **Erro do haiku-xhigh (corrigido em 16/11, após registro inicial equivocado como achado válido):** o modelo apontou "sete tarefas" contra "six tasks" como inconsistência. Não se trata de inconsistência. O texto (linha 222) informa que o StyleRPA superou todos os baselines em seis das sete tarefas e ficou abaixo do GPT-4o no diálogo.
- Ganho de "5%" na introdução contra 4,4 pontos (média de 52,2 contra 47,8, Tabela II): haiku-high e haiku-max. O haiku-xhigh (7 pontos) e o sonnet-medium (3,5 acima de 50) aplicaram outro cálculo, não tendo sido verificado qual critério prevalece.

## Erros achados nos resumos (conferidos no texto, em 16/11)

- haiku-xhigh: "sete contra seis tarefas", explicado acima. O cálculo de "7 pontos" para o ganho de 5% usa a suposição de que não há empates. Não é erro, mas não bate com o 5% nem com o 4,4 da Tabela II.
- sonnet-medium: diz que as seções "c)" e "d)" repetem o mesmo parágrafo. São as seções "b)" e "d)" (linhas 223 e 225). Diz também que os autores admitem não saber se o GPT-4o viu os personagens. O texto diz isso dos modelos abertos e dos RPAs, e afirma que o GPT-4o teve acesso às citações no treino (linha 223).
- haiku-high e haiku-max: nenhum erro identificado nas seções verificadas. Nem todos os itens foram auditados (por exemplo, "dados por tarefa" do haiku-xhigh).

## Limites

- Um artigo, uma execução por configuração, sem repetição.
- O PDF original não foi consultado. O texto extraído não traz os dados da Figura 2.
- Nenhum agente confirma o próprio esforço. O ambiente aceitou `xhigh` e `max` no Haiku sem erro, mas isso não prova que o esforço foi aplicado.
- O prompt pedia uma evidência por pergunta, e os Haiku deram várias (esse é o motivo da diferença no total de trechos).
