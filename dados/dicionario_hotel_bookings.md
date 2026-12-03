# Dicionário de dados: Hotel Booking Demand

- **Arquivo:** `hotel_bookings.csv`, com 119.390 linhas e 32 colunas. Cada linha é uma reserva.
- **Hotéis:** dois hotéis em Portugal, o City Hotel (Lisboa) e o Resort Hotel (Algarve).
- **Período:** chegadas de julho de 2015 a agosto de 2017.
- **Fonte:** Antonio, Almeida e Nunes (2019), *Hotel booking demand datasets*, Data in Brief. Versão em CSV distribuída pelo TidyTuesday (11/02/2020) e pelo Kaggle.

As evidências de cada decisão estão no notebook [01_avaliacao_variaveis_hotel.ipynb](../analise/01_avaliacao_variaveis_hotel.ipynb).

## Como ler

- **Tipo:** o tipo da variável para a análise, que nem sempre é o tipo da coluna no arquivo. Por exemplo, `agent` vem como número, mas é um código.
- **Quando se sabe:** o modelo será usado no momento em que a reserva entra, então só pode usar o que o hotel sabe nessa hora.
  - *na reserva*: o hotel tem a informação quando a reserva entra;
  - *pode mudar até a chegada*: existe na reserva, mas a base guarda o valor final;
  - *só no fim*: só existe depois do check-in ou do cancelamento (vazamento);
  - *suspeita*: os dados indicam que a informação foi registrada depois.
- **Uso proposto:** *entra*, *testar* (rodar o modelo com e sem) ou *sai*. É uma proposta, a validar pelo grupo.

## Escopo proposto

O modelo usa só as reservas **sem depósito** (`deposit_type = No Deposit`): 104.641 reservas, com 28,4% de cancelamento. A ação em discussão (pedir depósito ou ligar para confirmar) só se aplica a quem ainda não deu garantia de pagamento. As reservas Non Refund cancelam 99,4% e se concentram em blocos de grupos e operadoras, o que distorceria o modelo.

## Variável resposta

| Variável | Descrição | Tipo | Valores |
| --- | --- | --- | --- |
| `is_canceled` | 1 = reserva cancelada (inclui no-show); 0 = o hóspede veio | binária | 37,0% de cancelamento na base toda; 28,4% entre as reservas sem depósito |

## Variáveis explicativas

| Variável | Descrição | Tipo | Valores | Quando se sabe | Uso proposto |
| --- | --- | --- | --- | --- | --- |
| `hotel` | Hotel da reserva | categórica | City Hotel (66%), Resort Hotel (34%) | na reserva | entra |
| `lead_time` | Dias entre a data da reserva e a chegada | numérica | 0 a 737; mediana de 69 | na reserva | entra, em faixas: até 7, 8–30, 31–90, 91–180 e mais de 180 dias |
| `arrival_date_year` | Ano da chegada | tempo | 2015, 2016, 2017 | na reserva | não entra: separa treino (2015 e 2016) e teste (2017) |
| `arrival_date_month` | Mês da chegada | categórica | January a December | na reserva | entra, em três temporadas: jul–ago, abr–jun e set–mar |
| `arrival_date_week_number` | Semana do ano da chegada | numérica | 1 a 53 | na reserva | sai: repete o mês |
| `arrival_date_day_of_month` | Dia do mês da chegada | numérica | 1 a 31 | na reserva | sai: sem relação com o cancelamento |
| `stays_in_weekend_nights` | Noites de sábado ou domingo | contagem | 0 a 19 | pode mudar até a chegada | testar, somada às noites de semana (ver `faixa_noites`) |
| `stays_in_week_nights` | Noites de segunda a sexta | contagem | 0 a 50 | pode mudar até a chegada | testar, somada às noites de fim de semana (ver `faixa_noites`) |
| `adults` | Adultos | contagem | 0 a 55 (403 reservas com 0) | na reserva | testar: sozinho × acompanhado |
| `children` | Crianças | contagem | 0 a 10 (4 vazios) | na reserva | testar: com × sem criança |
| `babies` | Bebês | contagem | 0 a 10 (99% zero) | na reserva | sai: quase sempre zero |
| `meal` | Regime de refeição | categórica | BB (café da manhã), HB (meia pensão), FB (pensão completa), SC (sem refeição), Undefined | na reserva | testar: sem refeição × com refeição |
| `country` | País de origem do hóspede, em código de três letras | categórica | 177 países; PRT em 41%; 488 vazios | suspeita | sai: o efeito de Portugal aparece só em grupos e operadoras |
| `market_segment` | Segmento de mercado | categórica | Online TA (agência online), Offline TA/TO (agência ou operadora tradicional), Groups, Direct, Corporate, Complementary (cortesia), Aviation, Undefined | na reserva | entra; Complementary, Aviation e Undefined juntas em "Outros" |
| `distribution_channel` | Canal de distribuição | categórica | TA/TO, Direct, Corporate, GDS, Undefined | na reserva | sai: repete o segmento |
| `is_repeated_guest` | Hóspede que já se hospedou antes | binária | 0, 1 (3% de 1) | na reserva | sai: repete `previous_bookings_not_canceled` |
| `previous_cancellations` | Reservas anteriores canceladas pelo cliente | contagem | 0 a 26 (95% zero) | na reserva, mas com contagem suspeita | testar: já cancelou × nunca cancelou |
| `previous_bookings_not_canceled` | Reservas anteriores que o cliente manteve | contagem | 0 a 72 (97% zero) | na reserva | entra: já veio × nunca veio |
| `reserved_room_type` | Tipo de quarto reservado, em código anônimo | categórica | A, B, C, D, E, F, G, H, L, P | na reserva | sai: fraca e sem significado de negócio |
| `assigned_room_type` | Tipo de quarto entregue | categórica | A, B, C, D, E, F, G, H, I, K, L, P | só no fim | sai: definido no check-in |
| `booking_changes` | Alterações feitas na reserva até o check-in ou o cancelamento | contagem | 0 a 21 | só no fim | sai: na hora da reserva, é sempre zero |
| `deposit_type` | Tipo de depósito | categórica | No Deposit (88%), Non Refund (12%), Refundable (0,1%) | na reserva | define o escopo: o modelo usa só No Deposit |
| `agent` | Código da agência que fez a reserva | código | 333 códigos; 14% vazio | na reserva | sai por ora: código sem significado de negócio |
| `company` | Código da empresa que paga a reserva | código | 352 códigos; 94% vazio | na reserva | sai: quase toda vazia |
| `days_in_waiting_list` | Dias em lista de espera até a confirmação | numérica | 0 a 391 (97% zero) | na reserva | sai: fraca entre as reservas sem depósito |
| `customer_type` | Tipo de cliente | categórica | Transient (avulso), Transient-Party (avulso ligado a outra reserva), Contract (contrato), Group | na reserva | entra |
| `adr` | Diária média: soma das diárias dividida pelo número de noites | numérica | −6,38 a 5.400; mediana de 94,58 | na reserva | entra como número |
| `required_car_parking_spaces` | Vagas de garagem pedidas | contagem | 0 a 8 | suspeita | sai: nenhuma das 7.416 reservas com vaga foi cancelada |
| `total_of_special_requests` | Pedidos especiais (cama de casal, andar alto etc.) | contagem | 0 a 5 | na reserva ou nos primeiros dias (sem sinal de acúmulo até a chegada) | testar: fez pedido × não fez. Se entrar, o score é calculado alguns dias depois da reserva |
| `reservation_status` | Último status da reserva | categórica | Check-Out, Canceled, No-Show | só no fim | sai: é a própria resposta |
| `reservation_status_date` | Data do último status | data | 17/10/2014 a 14/09/2017 | só no fim | sai: para quem cancelou, é a data do cancelamento |

**Resumo:** das 31 variáveis explicativas, 7 entram, 7 vão para teste (as duas de noites viram uma só), 6 saem por vazamento ou suspeita, 1 define o escopo e 10 saem por serem fracas, redundantes ou sem uso.

## Segmento e canal: como ler e o que pode ser agrupado

As duas colunas classificam **as mesmas reservas** por critérios diferentes. São duas visões, e não partes de um total: **nunca some uma com a outra**.

- `market_segment`: de que mercado vem a reserva.
- `distribution_channel`: por qual canal ela chegou ao hotel.

**Siglas:** TA (*travel agent*) é agência de viagem; TO (*tour operator*) é operadora de turismo, que monta e vende pacotes; GDS (*global distribution system*) é o sistema eletrônico que liga agências e hotéis.

| Valor | Coluna | Nome na apresentação | O que contém |
| --- | --- | --- | --- |
| `Online TA` | `market_segment` | agência online | só agências online |
| `Offline TA/TO` | `market_segment` | agência ou operadora tradicional | agências e operadoras juntas; a base não permite separar |
| `Groups` | `market_segment` | grupos | a regra do hotel para classificar não é conhecida; não é o mesmo que `customer_type = Group` |
| `TA/TO` | `distribution_channel` | (não usar) | agências e operadoras, online e tradicionais, e também grupos |

**Os totais batem?** Entre as reservas sem depósito, não. O canal `TA/TO` tem 84.159 reservas, e os segmentos `Online TA` e `Offline TA/TO` somam 75.612:

| Segmento | Reservas | No canal `TA/TO` | Em outros canais |
| --- | --- | --- | --- |
| `Online TA` | 56.403 | 56.088 | 315 |
| `Offline TA/TO` | 19.209 | 18.941 | 268 |
| **Soma dos dois** | **75.612** | **75.029** | **583** |
| `Groups` | 10.509 | 8.546 | 1.963 |
| Demais segmentos | 18.520 | 584 | 17.936 |
| **Total** | **104.641** | **84.159** | **20.482** |

A diferença vem quase toda de `Groups`: 8.546 reservas de grupos chegam pelo canal `TA/TO`.

**O que pode ser agrupado** (sem depósito)

| Agrupamento | Pode? | Por quê |
| --- | --- | --- |
| `Online TA` + `Offline TA/TO` | só para descrever o volume; no modelo, não | cancelam 36,6% e 17,2%: a média esconde a diferença |
| `Offline TA/TO` + `Groups` | só para descrever o volume; no modelo, não sem teste | cancelam 17,2% e 28,3% |
| `Complementary` + `Aviation` + `Undefined` | sim, em "Outros" | são 982 reservas |
| `market_segment` + `distribution_channel` no mesmo modelo | não | V de Cramér de 0,70: fica o segmento |

## Variáveis derivadas avaliadas

Criadas a partir de colunas conhecidas na hora da reserva. As evidências estão no notebook [03_relacoes_entre_variaveis.ipynb](../analise/03_relacoes_entre_variaveis.ipynb).

| Variável | Como é feita | Uso proposto |
| --- | --- | --- |
| `faixa_noites` | soma das noites de fim de semana e de semana, em faixas: até 1 (juntando as 715 reservas com zero noites), 2–3, 4–7 e mais de 7 | testar: escada de 20% (1 noite) a 35% (mais de 7) |
| `dia_chegada` | dia da semana da chegada | sai: fraca |
| `dia_reserva` | dia da semana em que a reserva foi feita (chegada menos antecedência) | sai: fraca |
| `so_fim_de_semana` | nenhuma noite de semana e ao menos uma de fim de semana | sai: fraca e contida no total de noites |
| `preco_relativo` | diária dividida pela mediana do mesmo hotel, mês e tipo de quarto | sai: separa menos que a diária e muda de sentido conforme o segmento |
| agência online × antecedência | termo de interação | testar: na agência online, a taxa sobe de 9% para 54% com a antecedência; na operadora tradicional, de 11% para 20% |

**Referências das variáveis categóricas no modelo:** a categoria mais frequente (ou a mais natural para o negócio), juntando as categorias pequenas antes de criar as dummies. Com referências pequenas, o VIF fica artificialmente alto.

## Qualidade dos dados

- **Linhas duplicadas:** 31.994 linhas são cópia idêntica de outra (27% da base), concentradas em grupos e operadoras. A base não tem número de reserva, então não dá para saber se são quartos diferentes do mesmo grupo ou erro.
- **Reservas sem hóspede:** 180.
- **Reservas com zero noites:** 715.
- **Diárias fora do padrão:** uma negativa (−6,38) e uma de 5.400 (o percentil 99 é 252).
- **`meal`:** a documentação da base trata Undefined e SC como a mesma coisa, mas as duas categorias têm taxas de cancelamento diferentes.
- **Vazios:** `company` (94%), `agent` (14%), `country` (488 linhas) e `children` (4 linhas, tratadas como zero).
