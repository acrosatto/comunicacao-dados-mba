# Dicionário de dados: Hotel Booking Demand

- **Arquivo:** `hotel_bookings.csv`, com 119.390 linhas e 32 colunas. Cada linha é uma reserva. As 31.994 linhas idênticas a outra são, provavelmente, quartos de uma mesma reserva.
- **Hotéis:** dois hotéis em Portugal, o City Hotel (Lisboa) e o Resort Hotel (Algarve).
- **Período:** chegadas de julho de 2015 a agosto de 2017.
- **Fonte:** Antonio, Almeida e Nunes (2019), *Hotel booking demand datasets*, Data in Brief. Versão em CSV distribuída pelo TidyTuesday (11/02/2020) e pelo Kaggle.

Este é o dicionário final. As evidências de cada decisão estão nos notebooks: qualidade, vazamento e escopo no [01_escopo_e_limpeza](../analise/01_escopo_e_limpeza.ipynb) (seções 4 e 5), forma de cada variável no [03_variaveis](../analise/03_variaveis.ipynb) (seção 4) e o modelo final no [06_modelo](../analise/06_modelo.ipynb) (seção 9).

## Como ler

- **Tipo:** o tipo da variável para a análise, que nem sempre é o tipo da coluna no arquivo. Por exemplo, `agent` vem como número, mas é um código.
- **Quando se sabe:** a prioridade de cada reserva é calculada na ligação de confirmação, alguns dias depois da reserva. O modelo só pode usar o que o hotel sabe nessa hora.
  - *na reserva*: o hotel tem a informação quando a reserva entra;
  - *pode mudar até a chegada*: existe na reserva, mas a base guarda o valor final;
  - *só no fim*: só existe depois do check-in ou do cancelamento (vazamento);
  - *suspeita*: os dados indicam que a informação pode ter sido registrada depois.
- **No modelo:** *entra*, com a forma usada e a referência (ref.); ou *sai*, com o motivo.
- **Razão de chances:** do modelo final, ajustado no treino. Acima de 1, o nível cancela mais que a referência; abaixo de 1, menos.

## Escopo

O modelo usa só as reservas **sem depósito** (`deposit_type = No Deposit`): 104.641 reservas, com 28,4% de cancelamento, antes da limpeza. A ação (ligar para confirmar ou oferecer uma reserva com garantia) só vale para quem ainda não deu garantia de pagamento. As reservas Non Refund cancelam 99,4% e parecem blocos que agências seguram e devolvem ([01](../analise/01_escopo_e_limpeza.ipynb), seção 5.2; [02](../analise/02_reservas_nao_reembolsaveis.ipynb)).

## Variável resposta

| Variável | Descrição | Tipo | Valores |
| --- | --- | --- | --- |
| `is_canceled` | 1 = reserva cancelada (inclui no-show); 0 = o hóspede veio | binária | 37,0% de cancelamento na base toda; 28,4% entre as reservas sem depósito; 26,6% no treino |

## Variáveis explicativas

O modelo final tem **11 variáveis e 13 coeficientes**.

| Variável | Descrição | Tipo | Quando se sabe | No modelo | Razão de chances |
| --- | --- | --- | --- | --- | --- |
| `hotel` | Hotel da reserva | categórica | na reserva | **entra:** urbano (ref.) / resort | 0,835 |
| `lead_time` | Dias entre a data da reserva e a chegada | numérica | na reserva | **entra**, em faixas: 0–8 / 9–25 / mais de 25 dias (ref.) | 0,49 / 0,67 (fora da agência online) |
| `arrival_date_year` | Ano da chegada | tempo | na reserva | não é variável: separa treino e validação (2015 e 2016) do teste (2017) | |
| `arrival_date_month` | Mês da chegada | categórica | na reserva | **entra**, como temporada: alta (julho e agosto) / resto do ano (ref.). O efeito vem quase todo de 2015 | 1,25 |
| `arrival_date_week_number` | Semana do ano da chegada | numérica | na reserva | sai: o mês representa a época do ano | |
| `arrival_date_day_of_month` | Dia do mês da chegada | numérica | na reserva | sai: o mês representa a época do ano | |
| `stays_in_weekend_nights` | Noites de sábado ou domingo | contagem | pode mudar até a chegada | sai: somadas às noites de semana (1 / 2 ou mais), não reduzem o AIC com as outras variáveis | |
| `stays_in_week_nights` | Noites de segunda a sexta | contagem | pode mudar até a chegada | sai, como acima | |
| `adults` | Adultos | contagem | na reserva | **entra:** sozinho / não (ref.). O efeito vem quase todo de 2015 | 0,86 |
| `children` | Crianças | contagem | na reserva | **entra:** 2 ou mais crianças / não (ref.) | 1,26 |
| `babies` | Bebês | contagem | na reserva | sai: no modelo, com bebê cancelaria mais; na comparação direta, cancela menos | |
| `meal` | Regime de refeição: BB (café da manhã), HB (meia pensão), FB (pensão completa), SC (sem refeição), Undefined | categórica | na reserva | sai: instabilidade entre 2015 e 2016 | |
| `country` | País de origem do hóspede, em código de três letras | categórica | suspeita (provavelmente no check-in) | sai: vazamento | |
| `market_segment` | Segmento de mercado: Online TA (agência online), Offline TA/TO (agência ou operadora tradicional), Groups, Direct, Corporate, Complementary (cortesia), Aviation, Undefined | categórica | na reserva | **entra:** agência online (ref.) / grupos / demais | 0,37 / 0,22 (com mais de 8 dias) |
| `market_segment` × `lead_time` | Agência online com até 8 dias de antecedência | derivada | na reserva | **entra:** sim / não (ref.). Na agência online, a reserva de última hora cancela bem menos | 0,28 |
| `distribution_channel` | Canal de distribuição: TA/TO, Direct, Corporate, GDS, Undefined | categórica | na reserva | sai: repete se a reserva tem agência | |
| `is_repeated_guest` | Hóspede que já se hospedou antes | binária | na reserva | sai: instabilidade; o cliente que volta fica representado por `previous_bookings_not_canceled` | |
| `previous_cancellations` | Reservas anteriores canceladas pelo cliente | contagem | suspeita | sai: vazamento possível. Nas linhas idênticas, todas as reservas com cancelamento anterior cancelaram, em 2015 e em 2016 | |
| `previous_bookings_not_canceled` | Reservas anteriores que o cliente manteve | contagem | na reserva | **entra:** já veio / nunca veio (ref.) | 0,54 |
| `reserved_room_type` | Tipo de quarto reservado, em código anônimo | categórica | na reserva | sai: instabilidade entre 2015 e 2016 | |
| `assigned_room_type` | Tipo de quarto entregue | categórica | só no fim | sai: vazamento; o quarto é definido no check-in | |
| `booking_changes` | Alterações feitas na reserva até o check-in ou o cancelamento | contagem | só no fim | sai: vazamento; na hora da reserva, é sempre zero | |
| `deposit_type` | Tipo de depósito: No Deposit, Non Refund, Refundable | categórica | na reserva | define o escopo: só No Deposit | |
| `agent` | Código da agência que fez a reserva; vazio quer dizer sem agência | código | na reserva | sai: como com × sem agência, o sinal no modelo contradiz a comparação direta | |
| `company` | Código da empresa que paga a reserva; vazio quer dizer que não é paga por empresa | código | na reserva | **entra:** paga por empresa / não (ref.). Depende dos blocos de quartos de empresas | 0,63 |
| `days_in_waiting_list` | Dias em lista de espera até a confirmação | numérica | na reserva | sai: instabilidade entre 2015 e 2016 | |
| `customer_type` | Tipo de cliente: Transient (avulso), Transient-Party (avulso ligado a outra reserva), Contract (contrato), Group | categórica | na reserva | **entra:** cliente de grupo / demais (ref.). Nível pequeno (0,5% do treino); o efeito vem de 2016 | 0,65 |
| `adr` | Diária média: soma das diárias dividida pelo número de noites | numérica | na reserva | sai: em faixas (até 60 € / mais de 60 €), não reduz o AIC com as outras variáveis | |
| `required_car_parking_spaces` | Vagas de garagem pedidas | contagem | só no fim | sai: vazamento; nenhuma reserva com vaga cancelou | |
| `total_of_special_requests` | Pedidos especiais (cama de casal, andar alto etc.) | contagem | pode mudar até a chegada | **entra:** fez pedido / nenhum (ref.). Pode entrar porque a prioridade é calculada alguns dias depois da reserva | 0,25 |
| `reservation_status` | Último status da reserva: Check-Out, Canceled, No-Show | categórica | só no fim | sai: é a própria resposta | |
| `reservation_status_date` | Data do último status | data | só no fim | sai: para quem cancelou, é a data do cancelamento | |

**Motivos de saída:**

- **vazamento:** a informação só existe depois do check-in ou do cancelamento ([01](../analise/01_escopo_e_limpeza.ipynb), seção 5.1); *vazamento possível*, quando os dados indicam isso sem provar ([03](../analise/03_variaveis.ipynb), seção 3.9);
- **instabilidade:** a diferença entre os níveis inverte entre 2015 e 2016 ([03](../analise/03_variaveis.ipynb), seção 3);
- **repete outra variável:** multicolinearidade ([04](../analise/04_variaveis_em_conjunto.ipynb), seção 3);
- **não reduz o AIC** ou **contradiz a comparação direta:** seleção do modelo ([06](../analise/06_modelo.ipynb), seção 4).

## Segmento e canal: como ler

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

## Qualidade dos dados e limpeza

Do [01_escopo_e_limpeza](../analise/01_escopo_e_limpeza.ipynb), seção 4:

- **Linhas idênticas:** 31.994 linhas são cópia idêntica de outra. Ficam na base, como quartos de uma mesma reserva, e o modelo é conferido sem elas ([06](../analise/06_modelo.ipynb), seção 8).
- **Saem:** as 4 reservas sem `children`, as 180 sem nenhum hóspede, as diárias fora de 0 a 1.000 (uma negativa, de −6,38, e uma de 5.400) e as 715 reservas com zero noites.
- **Ficam:** as 1.959 diárias zero (680 são cortesia) e as reservas com mais de um ano de antecedência, que são blocos de operadoras, não erro.
- **`meal`:** Undefined não se comporta como SC e fica separado, como "não informado".
- **Vazios:** `agent` e `company` vazios querem dizer "sem agência" e "não é paga por empresa".
- **City Hotel em 2015:** os registros do City antes do segundo semestre de 2015 parecem incompletos ([10](../analise/10_onde_esta_a_perda.ipynb)).
