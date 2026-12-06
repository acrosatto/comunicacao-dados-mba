# Achados do Caio para a reunião

Resumo do que fiz para conversarmos. Para cada achado: o que medi, como medi e o que isso muda na apresentação. Salvo indicação, os números são das reservas sem depósito. O rascunho dos slides está em [rascunho_apresentacao.html](rascunho_apresentacao.html): baixe o arquivo, abra no navegador, avance com as setas e aperte N para ver as falas.

## Em uma frase

Usamos a regressão da Ana como está. O que eu trago é a história em volta dela: quanto dinheiro os cancelamentos custam, por que esse dinheiro está na baixa temporada e não em quem mais cancela, e as limitações da base, explicadas numa nota técnica.

## 1. Qual regressão usar: proponho a da Ana

Também ajustei uma regressão logística: hotel, segmento, antecedência em 5 faixas, interação entre agência online e antecedência, tipo de cliente e "já veio antes". Ela tem AUC de 0,712 em 2017, ou 0,740 com o pedido especial.

Ela não passa no critério eliminatório que a Ana propôs, porque olhei 2017 enquanto trabalhava. 2017 não é um teste limpo para ela, e a medida também não é a mesma da Ana. **Proponho a regressão da Ana** (11 variáveis, AIC, testada uma vez em 2017, AUC 0,7308).

Pelo mesmo motivo, os 43,7% de "risco × valor × vaga" que eu tinha mostrado antes ficam superados: vinham de um modelo rápido, sem o pedido especial. Os números que valem são os da Ana.

## 2. Quanto os cancelamentos custam: proposta para abrir o slide 1

**Pergunta:** quanto o hotel perdeu com cancelamentos que deixaram o quarto vazio? Um cancelamento só custa dinheiro se ninguém ocupar o quarto naquela noite.

**Como medi**, com o mesmo método de perda possível da Ana:

1. Capacidade de cada hotel: a noite com mais quartos ocupados até 2016. São 226 quartos no City e 187 no Resort.
2. Quartos vagos de cada noite: capacidade menos quartos ocupados.
3. Rateio: se 5 reservas canceladas incluíam a noite e sobraram 2 quartos vagos, cada uma perde 2/5 da diária. O resto, consideramos que foi revendido.

**Resultado**, para as chegadas de setembro de 2015 a agosto de 2017 (dois anos completos), sem o City de setembro a dezembro de 2015 (ver item 3):

| | Euros |
| --- | --- |
| Reservas canceladas | 11,9 milhões |
| Outro hóspede ocupou o quarto | 9,2 milhões |
| **Ficou vazio (perda possível)** | **2,7 milhões (22% do cancelado)** |

É um valor mínimo, porque a capacidade real deve ser maior que a noite mais cheia. É receita de diárias que não entrou, não prejuízo contábil.

## 3. Os dados do City antes do segundo semestre de 2015 parecem incompletos (hipótese)

Comparando os mesmos meses de 2015 e 2016:

- **Noites ocupadas no City em julho:** 1.100 em 2015 contra 6.628 em 2016. No Resort, praticamente iguais (5.375 e 5.340).
- **Reservas do City pela data em que foram feitas:** 1.253 no 1º trimestre de 2015, 1.198 no 2º e 8.997 no 3º. O Resort cresce aos poucos.

O mais provável é que faltem reservas antigas do City. Com reservas faltando, o City parece mais vazio do que estava, e a conta do item 2 marca cancelamentos como perda: **66% do que foi cancelado no City de setembro a dezembro de 2015 aparece como perda**. Isso infla o número. Por isso tirei esse trecho; com ele, a perda seria 2,9 milhões.

Isso provavelmente também explica por que, na comparação da Ana, a vaga foi mal no período de agosto a dezembro de 2015.

## 4. Temporada: o dinheiro não está em quem mais cancela

Mesma base do item 2:

| Temporada | Taxa de cancelamento | Do cancelado, fica vazio | Parte das reservas | Parte da perda |
| --- | --- | --- | --- | --- |
| Alta (jul–ago) | 33% | 8% | 21% | 13% |
| Baixa (nov–fev) | 25% | 66% | 24% | 43% |
| Demais meses (mar–jun e set–out) | 29% | 20% | 55% | 44% |

- Na alta temporada cancela-se mais, mas o hotel revende quase tudo. Na baixa, cancela-se menos, mas dois terços ficam vazios.
- Os demais meses também pesam: são mais da metade das reservas e somam quase a mesma perda da baixa.
- A **alta temporada** é a mesma variável do modelo da Ana. A **baixa** (nov–fev) é um corte meu, só para descrever o problema; não está no modelo.

## 5. Matrizes de calor: antecedência × mês de chegada

Cruzei o mês em que a reserva foi feita (linha) com o mês de chegada (coluna), em três medidas: taxa de cancelamento observada, parte do cancelado que fica vazia e perda total. Linhas verticais separam as temporadas. Células com poucos casos ficam em branco: margem de erro acima de 7 pontos, que é metade da diferença que queremos enxergar.

- **Taxa de cancelamento** (o que aconteceu, não a probabilidade do modelo): cresce com a distância entre reserva e chegada, em qualquer temporada. Na grade com todos os dados (incluindo o City do fim de 2015), reservar e chegar no mesmo mês cancela 13,8%; com 2 a 9 meses de distância, de 33% a 37%.
- **Fica vazio:** depende do mês de chegada. Em janeiro chega a 94%; nas colunas de julho e agosto, entre 4% e 14%.
- **Perda:** concentrada nas chegadas da baixa temporada reservadas com poucos meses (por exemplo, janeiro → fevereiro e dezembro → janeiro).

No anexo fica só a matriz do meio (fica vazio), maior, como sugerido na reunião de 05/12. As outras duas seguem no nb12.

## 6. Reservas não reembolsáveis: reforçam o escopo sem depósito

São 14.587 reservas, e 99,4% foram canceladas.

- 93,6% vêm de agências e operadoras;
- 98% são linhas idênticas a outras;
- 83% vêm em grupos de 10 ou mais linhas iguais;
- foram canceladas, em mediana, 102 dias antes da chegada.

O mais provável é que sejam blocos de quartos que agências seguram e devolvem, não hóspedes (hipótese: a base não tem número de reserva). Vai numa nota técnica do anexo, para justificar o escopo.

## 7. O que pesa na probabilidade de cada reserva

O [11_parcelas_por_reserva.ipynb](11_parcelas_por_reserva.ipynb) não ajusta outro modelo: ele decompõe o modelo final da Ana (as 11 variáveis, reajustadas em 2015–2016, 67.455 quartos). Parte de uma reserva com o perfil médio da base (22,7% de probabilidade de cancelar) e troca uma característica por vez:

| Característica | Probabilidade de cancelar |
| --- | --- |
| Origem da reserva | agência online 37,4%; grupos 17,9%; demais origens 11,6% |
| Pedido especial | nenhum 35,3%; fez pedido 11,8% |
| Antecedência | mais de 25 dias 26,8%; 9 a 25 dias 19,4%; até 8 dias 14,5% |

As outras oito variáveis mudam menos. Esses números alimentam o slide 4.

## 8. Quanto vale uma ligação: 76 €, menos que a diária mediana

O [14_ligacao_e_diaria.ipynb](14_ligacao_e_diaria.ipynb) refaz a conta do 07 da Ana (seção 5) e põe o resultado ao lado da diária dos quartos do mesmo período.

- **A conta:** em jan–ago/2017, a lista com 10% das reservas de cada semana, pela prioridade, pede 2.226 ligações (61,8 por semana) e alcança 169.265 € dos 481.519 € de receita perdida (35,2%): 76,04 € por ligação.
- **Por que 76 € e não o valor da reserva:** 58,7% das reservas da lista cancelaram, e as outras vieram. Nas que cancelaram, a receita perdida média é de 129,75 €, com valor mediano de 1.180 €: em 2017, o hotel revendeu a maior parte dos quartos cancelados.
- **A diária dos 25.095 quartos do período:** mediana de 118,66 €; metade entre 85 € e 155 €; nove em cada dez entre 44 € e 230 €. Só 19,1% dos quartos têm diária abaixo de 76 €.
- **No slide 7:** a conta passo a passo e um boxplot da diária com a linha dos 76 €. Alcançar não é recuperar: quanto a ligação recupera, só o teste da recomendação mede.

## 9. O rascunho dos slides

Segue o estilo de storytelling com dados: fundo branco, cinza para o contexto, vermelho só na mensagem e títulos que dizem a conclusão. Todos os números do modelo vêm do modelo final da Ana; os de receita perdida, do nb12, com o mesmo método dela.

| Slide | Quem fala | Mensagem |
| --- | --- | --- |
| 1. Contexto e decisão | Paulo | Cancelamentos deixaram 2,7 milhões de euros em quartos vazios: 11,9 mi € cancelados, menos 9,2 mi € revendidos (item 2). |
| 2. Contexto e decisão | Paulo | Na baixa temporada, 66% do valor cancelado fica em quarto vazio; ela tem 24% das reservas e 43% da receita perdida (item 4). Para quais reservas ligar primeiro? |
| 3. Como a análise funciona | Ana | O modelo usa 11 informações que já estão na reserva: o que sai da base (e por quê) e o que entra, numa linha cada. |
| 4. Como a análise funciona | Ana | Agência online, nenhum pedido especial e mais de 25 dias de antecedência elevam a probabilidade de cancelar (item 7). |
| 5. Como a análise funciona | Caio | A probabilidade não basta: prioridade = probabilidade × valor (reservas A e B). |
| 6. Evidências e interpretação | Caio | A lista pela prioridade alcança 35% da receita perdida de 2017, mais que o dobro da lista pela probabilidade (16,1%); ao acaso, 9,2%. |
| 7. Evidências e interpretação | Caio | Cada ligação teria alcançado 76 € de receita perdida, menos que a diária mediana de um quarto, de 119 € (item 8). |
| 8. Recomendação e próximos passos | Caio | Ligar pela prioridade e medir quanto dos 76 € por ligação ela recupera. Próximo passo: incluir na prioridade a probabilidade de o quarto ficar vazio. |
| Anexo 1 | | Ficha técnica: em 2017, o modelo ordena as reservas quase como na validação (AUC de 0,731 e 0,737). |
| Anexo 2 | | A probabilidade de o quarto ficar vazio: como é calculada, quanto alcança em 2017 e por que ainda não entrou. |
| Anexo 3 | | A matriz do quarto vazio, por mês da reserva e mês de chegada (item 5). |
| Anexo 4 | | Notas técnicas da base: itens 3 e 6, capacidade estimada, rateio, linhas idênticas, momento da prioridade, alcançar não é recuperar, validação por sorteio, períodos diferentes. |

Escolhas que fiz:

- **Sem "regressão logística" no corpo dos slides.** Falamos em "probabilidade de a reserva ser cancelada". O termo técnico fica no anexo.
- **Um vocabulário só:** receita perdida (não perda nem prejuízo); probabilidade para o que o modelo estima; taxa de cancelamento para o que aconteceu.
- **Sem custo da ligação nem capacidade da equipe:** não sabemos nenhum dos dois. A lista de 10% serve para comparar critérios; o slide 7 mostra quantas ligações ela pede (2.226, cerca de 62 por semana) só para dar a escala. Quanto dos 76 € por ligação ela recupera fica para o teste da recomendação.
- **Ligar mais alcança mais:** com 20% das reservas, a lista pela prioridade alcançaria 53,2% (07 da Ana, seção 5). O tamanho certo depende da capacidade da equipe.

## 10. Decisões tomadas em 05/12

1. **Regressão:** a da Ana é o modelo final. Os meus modelos (notebooks 09 e 10) foram exploratórios e não alimentam nenhum slide.
2. **Momento da prioridade:** na ligação de confirmação, alguns dias depois da reserva, porque o pedido especial provavelmente é registrado depois (não confirmado). O modelo foi treinado com todas as reservas, inclusive as que cancelam antes da ligação; fica como ressalva.
3. **Validação por sorteio:** fica como a Ana fez; o teste em 2017 continua separado no tempo.
4. **Número de abertura:** 2,7 milhões de euros em dois anos (item 2).
5. **Nome:** a "nota" passou a se chamar "prioridade" nos slides.

Ainda em aberto: quem responde aos anexos (as notas deles têm `__`) e se a referência do slide 4 continua sendo a reserva média ou passa a ser a reserva mais comum.

## Onde conferir os números

| Assunto | Arquivo |
| --- | --- |
| Itens 2, 3, 4 e 5 | [12_safras_de_reserva.ipynb](12_safras_de_reserva.ipynb) |
| Item 7 | [11_parcelas_por_reserva.ipynb](11_parcelas_por_reserva.ipynb) |
| Item 6 | [13_reservas_nao_reembolsaveis.ipynb](13_reservas_nao_reembolsaveis.ipynb) |
| Item 8 | [14_ligacao_e_diaria.ipynb](14_ligacao_e_diaria.ipynb) |
| Item 1 (a minha regressão) | [10_da_probabilidade_a_prioridade.ipynb](10_da_probabilidade_a_prioridade.ipynb) |
| Listas, reservas A e B, retorno por ligação, vaga, AUC | notebooks 05 a 07 da Ana |
| Scripts que montam os notebooks e capturam os slides | [apoio/LEIAME.md](apoio/LEIAME.md) |

Os notebooks 04 a 09 desta pasta são as explorações anteriores: alta de 2017, receita em risco, evidências das hipóteses, revenda e capacidade, baseline e risco com ocupação. O que ainda vale deles está resumido acima.
