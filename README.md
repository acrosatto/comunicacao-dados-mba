# Projeto de comunicação com dados

Apresentação dos resultados de uma análise estatística para apoiar uma decisão de negócio, pensada para um público misto (técnico e não técnico).

MBA em Ciência de Dados · **Ana, Caio e Paulo** · Entrega: **terça, 08/12**

## Status

- **Base:** Hotel Booking Demand, com regressão logística (escolhida no kickoff, 26/11).
- **Equipe:** os três trabalham em todas as etapas.
- **Próximo marco:** modelo decidido e resultados congelados na terça, 01/12.

## Onde está cada coisa

| Arquivo ou pasta | Conteúdo |
|---|---|
| [projeto.md](projeto.md) | Enunciado, base escolhida e motivos, roteiro dos slides, forma de trabalho, cronograma e modelo da apresentação |
| [CLAUDE.md](CLAUDE.md) | Contexto e regras do projeto para agentes de IA que trabalham no repositório |
| [TODO.md](TODO.md) | Tarefas e decisões em aberto até a apresentação |
| `dados/` | Base escolhida (CSV) e [dicionário de dados do Hotel Booking](dados/dicionario_hotel_bookings.md) |
| `analise/` | Notebooks da análise e gráficos. [01_avaliacao_variaveis_hotel.ipynb](analise/01_avaliacao_variaveis_hotel.ipynb): avaliação das variáveis, vazamento e escopo. [02_exploracao_hotel.ipynb](analise/02_exploracao_hotel.ipynb): tamanho do problema, quando os cancelamentos acontecem, onde se concentram e regras simples. [03_relacoes_entre_variaveis.ipynb](analise/03_relacoes_entre_variaveis.ipynb): relações entre as variáveis, interações, mudança em 2017 e multicolinearidade |
| `apresentacao/` | Apresentação em um único arquivo HTML, com a fala nas notas do apresentador |
| [apresentacao_html/](apresentacao_html/para_quem_vale_ligar.html) | Modelo de referência para a nossa apresentação: o pitch do Hackathon Terra Signal. Abra no navegador; a tecla `N` mostra as notas |

## Como colaboramos

Os três trabalham em todas as etapas, direto na `main`, cada um na sua pasta (detalhes em [projeto.md](projeto.md#3-equipe)).

1. Antes de começar, `git pull`; depois do commit, `git pull` de novo e `git push`.
2. Arquivos de todos (`CLAUDE.md`, `projeto.md`, `TODO.md` e o dicionário de dados) só mudam depois de combinar com o grupo.
3. O que o grupo aprova ou pede para mudar fica registrado numa *issue*. Quem não usa git pode comentar direto pelo site do GitHub.

Dúvidas e decisões em aberto ficam registradas em *issues*.

## Datas principais

| Data | Marco |
|---|---|
| Qui 26/11 | Kickoff |
| Ter 01/12 | 🔒 Resultados da análise congelados |
| Qui 03/12 | Apresentação v1 (slides e fala) |
| Dom 06/12 | Ensaio geral |
| **Ter 08/12** | **Apresentação** |

## Como rodar a análise

Abra os notebooks de `analise/` no Jupyter (o Anaconda já traz tudo). Eles leem a base de `../dados/hotel_bookings.csv` e usam pandas, numpy, scipy e matplotlib.
