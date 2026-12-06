# Projeto de comunicação com dados

Apresentação dos resultados de uma regressão logística para apoiar uma decisão de negócio, pensada para um público misto (técnico e não técnico).

MBA em Ciência de Dados · **Ana, Caio e Paulo** · Apresentação: **terça, 08/12**

## A pergunta

Dois hotéis em Portugal perdem receita quando uma reserva cancela e o quarto fica vazio. A equipe pode ligar para confirmar reservas, mas não para todas: **para quais ligar primeiro?** A resposta: ordenar as reservas pela nota = probabilidade de cancelar × valor da reserva.

## Onde está cada coisa

| Arquivo ou pasta | Conteúdo |
|---|---|
| [apresentacao/apresentacao.html](apresentacao/apresentacao.html) | A apresentação. Baixe, abra no navegador e avance com as setas; a tecla `N` mostra as notas |
| [projeto.md](projeto.md) | Enunciado, base escolhida e motivos, roteiro dos slides, cronograma e modelo da apresentação |
| [CLAUDE.md](CLAUDE.md) | Instruções para agentes de IA que trabalham no repositório |
| `dados/` | Base original (CSV) e [dicionário de dados](dados/dicionario_hotel_bookings.md) |
| `analise/` | Os notebooks, na ordem de leitura (abaixo), e o `funcoes.py`, com as funções que eles usam |

## Como a análise foi feita

| Etapa | O que foi feito | Notebook |
|---|---|---|
| 1. Escopo e limpeza | Só as reservas sem depósito, porque a ação (ligar ou pedir garantia) só vale para quem ainda não deu garantia. As não reembolsáveis quase sempre cancelam e parecem blocos que agências seguram e devolvem. Ficam fora as colunas que só se conhecem depois (vazamento) | [01](analise/01_escopo_e_limpeza.ipynb), [02](analise/02_reservas_nao_reembolsaveis.ipynb) |
| 2. Treino, validação e teste | As chegadas de 2015 e 2016 são sorteadas em treino (70%) e validação (30%), por reserva inteira, dentro de cada hotel × ano × mês. As chegadas de 2017 são o teste, usado uma vez só, no fim | [03](analise/03_variaveis.ipynb), seção 1 |
| 3. Forma das variáveis | Cada variável numérica vira faixas: os cortes saem de uma árvore de decisão no treino, o número de faixas sai da validação, e cada corte precisa valer em 2015 e em 2016. As categóricas pequenas são agrupadas. Depois, a multicolinearidade entre as variáveis | [03](analise/03_variaveis.ipynb), [04](analise/04_variaveis_em_conjunto.ipynb) |
| 4. Os dados de 2017 | Conferência de que o teste é comparável, sem olhar o cancelamento | [05](analise/05_qualidade_teste.ipynb) |
| 5. O modelo | Regressão logística. As variáveis são escolhidas por stepwise pelo AIC no treino, e o sentido de cada efeito precisa ser o mesmo da comparação direta. A validação mede a calibração e compara o modelo com regras simples | [06](analise/06_modelo.ipynb) |
| 6. O que pesa em cada reserva | Quanto cada variável muda a probabilidade, a partir de uma reserva média | [07](analise/07_parcelas_por_reserva.ipynb) |
| 7. Da probabilidade à lista | A perda possível (receita das canceladas cujo quarto ficou vazio) e a escolha do critério da lista, com uma regra escrita antes de medir, só em 2015 e 2016 | [08](analise/08_prioridade.ipynb) |
| 8. A avaliação em 2017 | O modelo e as listas medidos uma vez nas reservas de 2017, e a história dos slides | [09](analise/09_avaliacao_final.ipynb) |
| 9. O tamanho do problema | A receita perdida em dois anos, a temporada e os dados do City Hotel em 2015 | [10](analise/10_onde_esta_a_perda.ipynb) |

**Limitações:** dois hotéis em Portugal, de 2015 a 2017, antes da pandemia; o modelo mostra associação, não causa; a base não registra ligações, então estar na lista não quer dizer que a ligação evita o cancelamento. Só um teste com parte da lista sem ligação mede esse efeito.

## Como rodar a análise

Abra os notebooks de `analise/` no Jupyter (pelo Anaconda) ou no VS Code e rode na ordem, de `01` a `10`. Eles leem a base de `../dados/hotel_bookings.csv` e importam o `funcoes.py` da mesma pasta. As bibliotecas e as versões estão no [requirements.txt](requirements.txt).

## Como colaboramos

1. Antes de começar, `git pull`; depois do commit, `git pull` de novo e `git push`.
2. Arquivos de todos (`CLAUDE.md`, `projeto.md`, `README.md` e o dicionário de dados) só mudam depois de combinar com o grupo.
3. Dúvidas e decisões em aberto ficam registradas em *issues*. Quem não usa git pode comentar direto pelo site do GitHub.
