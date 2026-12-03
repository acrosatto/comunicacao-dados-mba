# Achados do Caio para discussão

Resumo dos notebooks 04 a 09 desta pasta. A numeração continua a dos notebooks 01 a 03 em `analise/`. São resultados exploratórios: nada aqui muda o modelo sem decisão do grupo. Salvo indicação, os números são das reservas sem depósito.

## O que precisamos decidir

| Decisão | Proposta |
| --- | --- |
| Baseline | agência online primeiro, da maior para a menor antecedência; depois as demais, também por antecedência |
| Método | ordenar as reservas |
| Pedido especial | entra ou não: o momento do registro segue sem prova |
| Receita no slide 1 | citar a faixa de perda possível ao lado dos 13,1 milhões |
| Prioridade no slide 4 | risco × valor × chance de a vaga sobrar |

## 1. A alta de 2017 ([04](04_decomposicao_alta_2017.ipynb))

- De janeiro a agosto, o cancelamento vai de 26,2% (2016) para 31,8% (2017): 5,6 pontos.
- **O perfil das reservas explica de 2,5 a 4,3 pontos**, conforme o ano de referência (comportamento de 2016 ou de 2017). O restante, de 3,1 a 1,3, não é explicado por ele.
- Explicação passo a passo, para abrir no navegador: [decomposicao_passo_a_passo.html](decomposicao_passo_a_passo.html).
- O pedido especial separa menos: quem fez pedido cancelava 15,5% em 2016 e cancela 26,4% em 2017.

## 2. Receita em risco ([05](05_receita_em_risco.ipynb) e [07](07_revenda_e_capacidade.ipynb))

- **Capacidade estimada** pela maior ocupação observada numa noite: 226 quartos no City e 187 no Resort. Pode estar abaixo da real.
- **Perda possível:** de 2,6 a 3,0 milhões dos 12,7 milhões classificados (21% a 24%). Nos cenários de sensibilidade, de 2,3 a 5,5 milhões. São reservas canceladas que ainda caberiam no hotel.
- A premissa que mais pesa é a capacidade, e não o tipo de quarto.
- **Não dá para saber qual quarto foi revendido.** 76,3% das canceladas com aviso têm uma reserva posterior com o mesmo hotel, quarto e chegada, mas isso não prova revenda: a proporção não sobe nas noites cheias.
- "Não caberia" não é prejuízo zero: a base não mostra o preço nem o custo da revenda.

## 3. Baseline ([08](08_baseline_por_ano.ipynb))

Percentual dos cancelamentos encontrados pela lista proposta:

| Contatando | Treino (2015 e 2016) | 2017 |
| --- | --- | --- |
| 10% | 17,6% | 18,1% |
| 20% | 32,9% | 33,2% |
| 30% | 47,0% | 47,1% |
| 40% | 59,3% | 60,6% |

- As regras "mais de 30" e "mais de 90 dias" na agência online são a mesma lista, cortada em pontos diferentes.
- Em 2015, só a antecedência encontra mais que a lista proposta com 10% e 20% de contatos.
- 2017 já tinha sido visto antes: a escolha se justifica pelo treino, mas não foi feita às cegas.

## 4. Risco e ocupação ([09](09_risco_e_ocupacao.ipynb))

Contatando 10% das reservas de 2017:

| Ordenar por | Cancelamentos encontrados | Perda estimada alcançada |
| --- | --- | --- |
| Risco | 18,5% | 13,6% |
| Risco × valor | 17,1% | 31,1% |
| Risco × valor × chance de sobrar vaga (histórico por hotel e mês) | 15,3% | 43,7% |

- Acha menos cancelamentos e mais receita que pode virar perda.
- Usa uma logística rápida, sem o pedido especial (AUC de 0,711 em 2017). Precisa ser refeito com o modelo final.
- A perda é a nossa estimativa, e alcançar uma reserva não é evitar o cancelamento.
- Não foi testada a ocupação no dia da ligação (30, 14 ou 7 dias antes da chegada).

## 5. O que sabemos e o que supomos sobre os dados ([06](06_evidencias_das_hipoteses.ipynb))

| Ponto | Fato | Ainda hipótese |
| --- | --- | --- |
| Non Refund | cancela 99,4%; 62,9% são Groups e 34,3% são Offline TA/TO; 93,2% estão em conjuntos de 10 ou mais reservas iguais | que sejam blocos de quartos: a base não tem número de reserva, e 88,5% são `Transient` |
| Quarto entregue | diferente do reservado em 1,4% das canceladas, 17,2% dos no-shows e 18,8% dos check-outs | a troca não ocorre só no check-in, como escrevemos no notebook 01 |
| Vaga | nenhuma cancelada ou no-show tem vaga | que seja anotada na chegada |
| País | em Groups, 96,8% das canceladas e 29,0% dos check-outs são de Portugal | que seja um valor padrão corrigido no check-in |
| Pedido especial | na agência online, têm pedido 45,1% das canceladas, 59,2% dos no-shows e 73,7% dos check-outs | quando é registrado; "sem sinal de acúmulo", no dicionário, é forte demais |
| Já cancelou | cancela 97,6% em 2015, 58,4% em 2016 e 17,3% em 2017 | que conte cancelamentos do próprio bloco |
| Já veio | cancela 4,8% fora de conjuntos iguais e 8,1% dentro | quando o histórico foi contado |

Também faltam no dicionário as 1.959 reservas com diária igual a zero. A seção sobre segmento e canal já foi incluída nele.
