# Mapeamento sistemático sobre a reprodução do estilo de escrita humano com modelos de linguagem

Mateus da Silva Rego. Engenharia de Software Empírica, PPGCC-CM, UTFPR, 2026.

## Conteúdo

- `Mapeamento-sistemático-sobre-a-reprodução-do-estilo-de-escrita-humano-com-modelos-de-linguagem.pdf`: o artigo.
- `decisoes.md`: protocolo e decisões da pesquisa (perguntas, strings de busca, critérios e seleção).
- `diario.md`: registro cronológico do processo, incluindo o uso de IA em cada etapa.
- `evidencias/`: material para repetir ou auditar o estudo.
  - `etapa-1/`: consultas e capturas das buscas na IEEE Xplore e na ACM, lista dos 127 trabalhos (`lista-trabalhos.csv`), triagens e os 15 incluídos (`incluidos-final.csv`).
  - `etapa-2/`: extração das quatro perguntas (`extracao-4-perguntas.csv`), contagens e teste de modelos.
  - `etapa-3/`: painel de notas dos quatro modelos, `prompt-avaliacao.md`, saídas JSON e `ranking.py`.
- `fonte-latex/`: fonte do artigo (modelo LaTeX da UTFPR), compilável no Overleaf.

## O que ficou de fora

- Os PDFs dos artigos analisados e os textos extraídos deles (`etapa-2/extracao/texto/`), por serem obras de terceiros. Cada trabalho é identificado por título, autores, evento e DOI em `etapa-1/lista-trabalhos.csv`. Os textos podem ser regenerados dos PDFs com `pdftotext`, e os scripts de conferência dos trechos dependem deles.
