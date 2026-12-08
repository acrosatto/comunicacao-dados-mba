# Projeto de comunicação com dados

Apresentação dos resultados de uma regressão logística para apoiar uma decisão de negócio, pensada para um público misto (técnico e não técnico).

MBA em Ciência de Dados · **Ana, Caio e Paulo** · Apresentação: **terça, 08/12**

## A pergunta

Dois hotéis em Portugal perdem receita quando uma reserva cancela e o quarto fica vazio. A equipe pode ligar para confirmar reservas, mas não para todas: **para quais ligar primeiro?** A resposta: ordenar as reservas pela prioridade = probabilidade de cancelar × valor da reserva.

## Onde está cada coisa

| Arquivo ou pasta | Conteúdo |
|---|---|
| [**Ver a apresentação**](https://acrosatto.github.io/comunicacao-dados-mba/apresentacao/apresentacao_4_slides.html) | Abre no navegador; avance com as setas. O arquivo é o [apresentacao_4_slides.html](apresentacao/apresentacao_4_slides.html) |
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
| 8. A avaliação em 2017 | O modelo e as listas medidos uma vez nas reservas de 2017, e o que 2017 confirma e o que não confirma | [09](analise/09_avaliacao_final.ipynb) |
| 9. O tamanho do problema | A receita perdida em dois anos, a temporada e os dados do City Hotel em 2015 | [10](analise/10_onde_esta_a_perda.ipynb) |
| 10. Quanto vale uma ligação | A receita perdida que cada ligação da lista alcança em 2017, ao lado da diária dos quartos do mesmo período | [11](analise/11_ligacao_e_diaria.ipynb) |
| 11. O plano de setembro a dezembro | Quanto da receita perdida a lista alcança de setembro a dezembro de 2017, com a premissa de que esses meses repetem 2016 | [12](analise/12_plano_set_dez.ipynb) |

## Limitações

| Limitação | O que quer dizer | Onde ver |
|---|---|---|
| Dois hotéis em Portugal | Chegadas de julho de 2015 a agosto de 2017, antes da pandemia | [01](analise/01_escopo_e_limpeza.ipynb) |
| Associação, não causa | O modelo mostra quais reservas cancelam mais, não por que cancelam. Ligar pode não mudar o desfecho | [06](analise/06_modelo.ipynb) |
| Alcançar não é evitar | A base não registra ligações. Estar na lista não quer dizer que a ligação evita o cancelamento: só um teste com ligações reais mede esse efeito | [09](analise/09_avaliacao_final.ipynb), seção 5 |
| A receita perdida é uma estimativa | Depende da capacidade estimada (a noite mais cheia) e de como os quartos vagos se dividem entre as canceladas. Em 2017, a capacidade vem de 2016 | [08](analise/08_prioridade.ipynb), seção 8 |
| Os registros do City Hotel em 2015 parecem incompletos | O hotel parece mais vazio do que estava, e a receita perdida do fim de 2015 sai maior do que foi. O tamanho do problema deixa esse trecho de fora | [10](analise/10_onde_esta_a_perda.ipynb) |
| A base não tem número de reserva | Linhas iguais em todas as colunas conhecidas na hora da reserva são tratadas como quartos de uma mesma reserva. Sem as linhas idênticas, o modelo ordena um pouco melhor em 2017 | [01](analise/01_escopo_e_limpeza.ipynb), seção 4.2; [09](analise/09_avaliacao_final.ipynb), seção 6 |
| A calibração muda de um ano para o outro | Nos grupos, a probabilidade fica 18,3 pontos abaixo da taxa real em 2016 e 13,2 acima em 2015. Em 2017, o modelo prevê 29,4% de cancelamento, contra 31,9% reais, e fica 6,8 pontos abaixo no quinto de maior valor | [08](analise/08_prioridade.ipynb), seção 5; [09](analise/09_avaliacao_final.ipynb), seções 2 e 5 |
| O momento do pedido especial | O modelo supõe que a prioridade é calculada alguns dias depois da reserva, e a base não diz quando o pedido é registrado. Sem ele, a lista não piora em 2015 e 2016 e alcança 2,1 pontos a menos em 2017 | [08](analise/08_prioridade.ipynb), seção 5; [09](analise/09_avaliacao_final.ipynb), seção 5 |
| O ponto de corte | O corte de 29,9% foi achado numa fila de quartos; numa fila de reservas, poderia ser outro. Ele fica só como referência no anexo e não entra na recomendação | [06](analise/06_modelo.ipynb), seção 7; [09](analise/09_avaliacao_final.ipynb), seção 4 |

## Próximos passos

1. **Um teste com ligações reais,** com um grupo de reservas da lista que não recebe ligação, para medir quanto uma ligação evita.
2. **A chance de o quarto ficar vazio na prioridade,** pelos quartos já reservados para as mesmas noites. Em 2015 e 2016, ganhou num período de comparação e não no outro; em 2017, alcançou 6,8 pontos a mais, com o intervalo todo acima de 0 ([09](analise/09_avaliacao_final.ipynb), seção 5). A receita perdida se concentra nas chegadas de novembro a fevereiro, quando o quarto cancelado mais fica vazio ([10](analise/10_onde_esta_a_perda.ipynb)). É a primeira candidata a melhorar a lista, no mesmo teste com ligações reais.
3. **O momento da ligação:** ligar perto da chegada (por exemplo, 30, 14 ou 7 dias antes) é outro desenho, com a ocupação daquele dia.
4. **A mesma prioridade para o depósito e o overbooking:** as outras decisões em discussão podem usar a mesma ordem.

## Como rodar a análise

Abra os notebooks de `analise/` no Jupyter (pelo Anaconda) ou no VS Code e rode na ordem, de `01` a `12`. Eles leem a base de `../dados/hotel_bookings.csv` e importam o `funcoes.py` da mesma pasta. As bibliotecas e as versões estão no [requirements.txt](requirements.txt).

## Como colaboramos

1. Antes de começar, `git pull`; depois do commit, `git pull` de novo e `git push`.
2. Arquivos de todos (`CLAUDE.md`, `projeto.md`, `README.md` e o dicionário de dados) só mudam depois de combinar com o grupo.
3. Dúvidas e decisões em aberto ficam registradas em *issues*. Quem não usa git pode comentar direto pelo site do GitHub.
