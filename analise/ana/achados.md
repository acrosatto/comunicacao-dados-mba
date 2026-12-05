# Achados da Ana para discussão

Resumo dos notebooks 05 a 07 desta pasta, para decidir a recomendação e os slides. Todas as escolhas usam só 2015 e 2016. 2017 aparece só no [07](07_avaliacao_final.ipynb), que rodou uma vez, depois delas. Os números são das reservas sem depósito.

## Em uma frase

**Recomendação: toda semana, ligar primeiro para as reservas com maior risco × valor**, isto é, a chance de cancelar vezes o valor da reserva. Em 2017, com uma ligação para cada dez reservas novas, essa lista alcança 35,2% da perda possível, e a lista dos mais arriscados, 16,1% (07, seção 5).

**Para discutir:** em 2017, multiplicar também pela chance de o quarto ficar vazio (a vaga) alcança de 5,6 a 6,8 pontos a mais. Antes de 2017, a vaga não ganhou sempre. Isso decide o que vai no slide 4.

## A pergunta e a medida

- **A pergunta:** a equipe não consegue ligar para todas as reservas. Com o mesmo número de ligações, que ordem chega às reservas que mais podem fazer o hotel perder?
- **Perda possível:** a receita das reservas canceladas cujo quarto ficou vazio, porque ainda caberiam no hotel. Sai da capacidade e da ocupação de cada noite ([06](06_prioridade.ipynb), seção 2).
- **Alcançar:** a perda está nas reservas da lista. Não quer dizer que a ligação a evita: os dados não registram ligações.

## Treino, validação e teste

O modelo e a lista precisam funcionar em reservas que não viram. Por isso, a base se divide em três partes ([05](05_modelo.ipynb), seção 1; 07, seções 1 e 2):

| Parte | O que entra | Reservas (quartos) | Cancelamento dos quartos | Papel |
| --- | --- | --- | --- | --- |
| **Treino** | 70% das reservas com chegada em 2015 e 2016, por sorteio | 35.601 (47.204) | 26,6% | Escolhe as variáveis (AIC) e estima os coeficientes |
| **Validação** | Os outros 30% de 2015 e 2016 | 15.260 (20.251) | 27,2% | Escolhe quantas faixas cada variável numérica tem (log-loss, no 02). Depois, mede o modelo em reservas que ele não viu: calibração, régua e corte. No 06, as listas são medidas nela |
| **Teste** | Chegadas de janeiro a agosto de 2017 | 29.917 (36.356) | 31,9% | Mede uma vez só, no 07, depois de todas as escolhas |

**Como o sorteio foi feito** ([02](02_variaveis.ipynb), seção 1):

- **Por reserva inteira.** Os quartos de uma mesma reserva ficam do mesmo lado. Sem isso, a validação teria cópias de linhas do treino.
- **Dentro de cada hotel × ano × mês de chegada.** Treino e validação ficam com o mesmo calendário. Uma divisão por data deixaria a validação com outra época do ano, porque 2015 só tem chegadas de julho a dezembro.
- **Com semente fixa:** a separação é sempre a mesma.

**Como as partes são usadas depois:**

- **No 06,** o tempo e o sorteio se combinam. Em cada período de comparação, o risco é estimado nas reservas do treino de um período, e as listas são medidas nas reservas da validação de outro período (06, seções 2 e 4).
- **No 07,** o modelo é reajustado no treino e na validação juntos (50.861 reservas), e 2017 entra só para medir (07, seção 1).
- **Ressalva:** a validação também ajudou a escolher as faixas das variáveis (02), então as medidas nela ficam um pouco otimistas. A medida sem esse viés é a de 2017 (05, seção 10).

## O risco: o modelo

Uma regressão logística estima a chance de cancelar de cada reserva com **11 informações que o hotel tem quando a reserva entra** (05, seção 4).

**Como as variáveis numéricas viraram faixas** ([02](02_variaveis.ipynb), seção 3). Na regressão logística, uma variável numérica só entra como número se o seu efeito for uma reta no logito. A conferência é o gráfico do logito por decis, no treino. A antecedência, as noites, a diária e as contagens (adultos, crianças, bebês, pedidos especiais e reservas anteriores) não deram reta e viraram faixas, todas pelo mesmo método:

1. **A árvore de decisão cria os cortes no treino,** um por vez, usando só a variável. Cada corte é o que mais separa quem cancela de quem vem (o maior ganho de informação).
2. **A validação escolhe quantas faixas ficam, pela log-loss.** É a medida que a própria regressão logística minimiza. No treino, ela sempre cai com mais faixas. Na validação, para de cair quando os cortes novos só separam o ruído do treino. Se duas opções ficam a até 1 erro padrão uma da outra, fica a de menos faixas: é a regra de 1 erro padrão, usada para escolher o tamanho de árvores.
3. **Cada corte precisa valer em 2015 e em 2016.** Se a ordem das faixas se inverte entre os anos, o corte sai.
4. **As faixas escolhidas são comparadas com alternativas** pela mesma regra: a variável como número, o logaritmo e cortes arredondados.

A antecedência, por exemplo, ficou em três faixas: 0–8, 9–25 e mais de 25 dias (05, seção 4). A árvore e a log-loss decidem só a **forma** de cada variável. Se ela fica no modelo, quem decide é o **AIC no treino**, numa seleção stepwise. Cada efeito também precisa ter o mesmo sentido da comparação direta, para que a Diretoria consiga entendê-lo (05, seção 4).

**O pedido especial e o segmento pesam muito mais que as outras:** sem um deles, o AIC piora perto de 3 mil pontos. Depois vêm a antecedência e a agência online com até 8 dias, com cerca de 300 cada. As outras sete pioram o AIC no máximo em 68 pontos (05, seção 5).

| Variável | Quem cancela mais | Razão de chances | Quanto o AIC piora sem ela |
| --- | --- | --- | --- |
| Pedido especial | quem não fez pedido | fez pedido: 0,25 | 2.971,5 |
| Segmento | agência online | grupos: 0,37; demais: 0,22 | 2.839,5 |
| Antecedência | mais de 25 dias | 0–8 dias: 0,49; 9–25: 0,67 (fora da agência online) | 315,4 |
| Agência online com até 8 dias | na agência online, a reserva de última hora cancela ainda menos | 0,28 | 295,7 |
| Temporada | julho e agosto | 1,25 | 68,0 |
| Hotel | urbano | resort: 0,84 | 54,2 |
| Paga por empresa | quem não tem empresa | 0,63 | 47,4 |
| Já veio | quem nunca veio | 0,54 | 29,0 |
| Sozinho | quem não viaja sozinho | 0,86 | 21,5 |
| 2 ou mais crianças | quem tem | 1,26 | 12,3 |
| Cliente de grupo | os demais | 0,65 | 2,7 |

Razões de chances do modelo do treino (05, seção 5). Abaixo de 1, o nível cancela menos que a referência; acima de 1, mais.

- **Em probabilidade** (05, seção 5): uma reserva da agência online feita com 60 dias, sem pedido especial, tem 62,3% de chance de cancelar. Com um pedido, 28,9%. Com 5 dias de antecedência, 18,4%. Num grupo, com 60 dias, 38,2%.
- **Ficaram de fora** (05, seções 1 e 4): o canal, por repetir a informação da agência; tem agência e com bebê, porque o efeito no modelo contradiz a comparação direta; as noites e a diária, porque não melhoram o AIC com as outras no modelo. O que só se sabe depois da reserva também fica fora, como o quarto entregue, as alterações e o país (07, seção 7, anexo 1).
- **Na validação** (05, seções 6 e 7): ligando para 20% das reservas, o modelo encontra 42,5% dos cancelamentos, contra 32,3% da régua. AUC de 0,737. Em 2017: 38,6% contra 33,1% (07, seção 2).
- **Ressalvas** (05, seção 10; 07, seção 2): a temporada alta vem quase toda de 2015, cliente de grupo vem de 2016, e paga por empresa depende dos blocos de quartos. Em 2017, o pedido especial separa menos: a diferença real entre quem fez e quem não fez pedido é de 11,5 pontos, contra 18,4 previstos.

## Como a lista foi escolhida

1. **Uma ligação por reserva.** Os quartos de uma mesma reserva contam como uma ligação: 103.811 quartos viram 80.778 reservas (06, seção 1).
2. **A regra foi escrita antes de medir** (06, seção 4). A cada semana, a lista tem 10% das reservas novas. Uma alternativa só substitui risco × valor se alcançar pelo menos 2 pontos a mais nos dois períodos de comparação. No empate, fica a mais simples.
3. **Dois períodos de comparação dentro de 2015 e 2016** (06, seção 2). Cada um estima as peças num período e mede as listas em outro:

| Mede as listas em | Estima com | Risco × valor | Só valor | Só risco |
| --- | --- | --- | --- | --- |
| ago–dez 2016 | ago 2015 a jul 2016 | 50,1% | 46,3% | 25,7% |
| ago–dez 2015 | jan–dez 2016 | 44,9% | 41,1% | 22,2% |

   O risco acrescenta 3,8 pontos ao valor nos dois períodos, e nenhuma vaga ganha 2 pontos nos dois. **Resultado: risco × valor** (06, seções 5 e 7).

4. **2017 rodou uma vez, só para medir** (07). O modelo de 11 variáveis foi reajustado em 2015 e 2016. Em 2017, ele ordena quase como na validação: AUC de 0,7308, contra 0,7370 (07, seção 2).

## O que 2017 mostrou

Com 10% das reservas de cada semana: 2.226 ligações de janeiro a agosto de 2017, diante de uma perda possível de 481.519 € (07, seção 5).

| Ordenar por | Perda possível alcançada |
| --- | --- |
| Risco × valor × vaga pela ocupação já reservada | 41,9% |
| Risco × valor × vaga pela ocupação já reservada, sem o mês | 41,7% |
| Risco × valor × vaga pelo histórico do mês | 40,7% |
| **Risco × valor (a recomendação)** | **35,2%** |
| Só valor | 33,2% |
| Só risco (os mais arriscados) | 16,1% |
| Régua: agência online primeiro, pela antecedência | 11,8% |
| Ao acaso | 9,2% |

- **Confirma:** a lista pela nota alcança mais que o dobro da lista dos mais arriscados.
- **Não confirma:** o risco acrescenta só 1,9 ponto ao valor, com intervalo de −1,2 a 4,6: pode ser zero (07, seção 5).
- **O modelo prevê menos do que acontece:** 29,4% de cancelamento, contra 31,9% reais. Da alta de 5,5 pontos de 2016 para 2017, as variáveis do modelo explicam 1,2 (07, seções 2 e 3).

**Antes e depois de 2017.** A mesma regra do 06, aplicada com 2017 como mais um período, escolheria outro critério (06, seção 7; 07, seção 5):

| | Antes de 2017 | Com 2017 como mais um período |
| --- | --- | --- |
| O risco acrescenta ao valor? | **Sim:** +3,81 e +3,78 pontos | **Não:** +1,92 |
| Alguma vaga entra? | **Não:** nenhuma ganha 2 pontos nos dois períodos | **Sim:** as três; a de maior ganho é a ocupação já reservada (+6,79) |
| O critério escolhido | **risco × valor** | **valor × vaga pela ocupação já reservada** |

- Valor × vaga pela ocupação já reservada não foi medido em 2017. Em 2015 e 2016, ficou 1,68 ponto à frente de risco × valor em ago–dez 2016 e 3,15 atrás em ago–dez 2015 (06, seção 8).
- A recomendação continua risco × valor, porque foi escolhida antes de 2017. O que 2017 mostra vira a pergunta 1 ao grupo.

## A vaga

A proposta do Caio ([achados](../caio/achados.md), seção 4) é multiplicar também pela chance de o quarto ficar vazio se a reserva cancelar. O 06 estimou essa chance de três formas (06, seção 2):

- **Pelo histórico do mês** (a forma do Caio): a chance de vaga de cada hotel e mês, no período anterior. O problema é que o mês muda muito de um ano para o outro. No hotel urbano, agosto vai de 0,834 em 2015 para 0,048 em 2016.
- **Pela ocupação já reservada** (no 06, a carteira): quanto o hotel já está cheio para as noites da estadia no dia em que a reserva entra, junto com o mês. Se o hotel já está quase cheio, um cancelamento tende a ser revendido. A ocupação é lida dentro de cada faixa de antecedência, porque quem reserva com meses de antecedência sempre encontra o hotel quase vazio. Entre as reservas feitas com 8 a 30 dias, a parte do valor que viraria perda cai de 0,998, com o hotel mais vazio, para 0,210, com o mais cheio (estimado de agosto de 2015 a julho de 2016).
- **Pela ocupação já reservada, sem o mês:** a mesma ideia, sem depender do mês do período anterior. Dentro de um mesmo ano, o mês ajuda; entre anos, pode enganar.

Diferença para risco × valor, em pontos da perda possível, com 10% das ligações (06, seção 5; 07, seção 5):

| Vaga | ago–dez 2016 | ago–dez 2015 | 2017 |
| --- | --- | --- | --- |
| Pelo histórico do mês | +2,01 | −4,75 | +5,58 |
| Pela ocupação já reservada | +2,87 | −2,23 | +6,79 |
| Pela ocupação já reservada, sem o mês | +7,24 | +0,72 | +6,55 |

- **Onde se confirma:** em 2017, as três vagas ganham, com o intervalo todo acima de zero (07, seção 5). Cada uma ganha 2 pontos em dois dos três períodos. A ocupação já reservada sem o mês nunca perde.
- **Por que a regra não escolheu a ocupação já reservada sem o mês.** A regra pedia 2 pontos a mais nos dois períodos de 2015 e 2016. Ela ganhou 7,24 em ago–dez 2016, mas só 0,72 em ago–dez 2015, com intervalo de −5,81 a 7,24 (06, seção 6). Pela regra, é empate, e fica o critério mais simples. A exigência protege contra um critério que ganha por sorte: eram muitos critérios, e as listas tinham só 303 e 230 ligações (06, seção 7). Trocar agora, depois de ver 2017, seria escolher pelo teste.
- **Ressalva 1: o ganho depende de como a perda é contada.** A base não diz qual cancelada ficaria com o quarto vazio. Na conta usada (rateio), a ocupação já reservada sem o mês ganha 7,2 e 0,7 pontos. Se os quartos vazios ficam com as últimas a cancelar, ganha 3,4 e 0,7. No limite superior (marginal), perde 1,2 e 3,8 (06, seção 8). As outras duas vagas não passaram por essa conferência.
- **Ressalva 2: a proposta foi escolhida olhando 2017.** O achados do Caio registra que 2017 já tinha sido visto. Por isso, o ganho em 2017 não é um teste independente dela.
- **O limite:** mesmo com a vaga real, que só se conhece depois, a lista alcançaria 47,0% em 2017 (07, seção 5).

**Leitura:** a vaga é a melhor candidata para melhorar a lista, mas ainda não ganhou em todos os períodos. A proposta é deixá-la como primeiro próximo passo, medida no piloto.

## O exemplo: duas reservas reais de 2017

Escolhidas por uma regra fixa, sem olhar o desfecho (07, seção 7): A está na lista dos mais arriscados e fora da lista pela nota; B, o contrário.

| | Reserva A | Reserva B |
| --- | --- | --- |
| Hotel e canal | urbano, agência online | urbano, agência online |
| Antecedência | 121 dias | 32 dias |
| Estadia | 1 quarto, 1 noite em julho | 2 quartos, 4 noites em maio |
| Pedido especial | nenhum | fez pedido |
| Valor | 135 € | 1.520 € |
| Chance de cancelar | **67,9%** | 29,1% |
| Nota (risco × valor) | 91,6 | **441,6** |

Pela chance, a ligação vai para A. Pela nota, vai para B, que pode fazer o hotel perder quase cinco vezes mais. Não é um caso isolado: as duas listas de 2017 têm só 43% das ligações em comum.

## A proposta dos slides

Uma história em quatro slides: a situação, a virada, a prova e a decisão. A fala completa está no 07, seção 7. Total: 7 min 30 s.

| Slide | Título | Número ou visual | Tempo |
| --- | --- | --- | --- |
| 1. Contexto e decisão | Em 8 meses de 2017, cancelamentos deixaram quase meio milhão de euros em quartos vazios, e não dá para ligar para todas as reservas | 481 mil € de perda possível; 31,9% dos quartos cancelados, contra 26,4% no mesmo período de 2016 | 1:15 |
| 2. Como a análise funciona | Ligar para quem mais vai cancelar parece o certo, mas não é onde está o dinheiro | As reservas A e B | 2:00 |
| 3. Evidências e interpretação | Com as mesmas ligações, a nota alcança mais que o dobro da perda da lista dos mais arriscados | Barras: 35,2%, 33,2%, 16,1%, 11,8% e 9,2% | 2:15 |
| 4. Decisão e próximos passos | Começar já: ligar toda semana pela nota e medir, num piloto, quanto cada ligação salva | Até 7,60 € por ligação, se ela evitar 10% da perda que alcança (fração ilustrativa) | 2:00 |

- **Anexo 1:** ficha técnica e o modelo (dados, escopo, treino, validação e teste, AUC e o corte de 29,9%).
- **Anexo 2:** as listas (como a perda possível é contada e a tabela dos critérios em 2017, com o intervalo).

## Perguntas ao grupo

1. **Qual regressão vai para a apresentação?** Cada um resume a sua: variáveis, como escolheu, se 2017 entrou em alguma escolha e o resultado em 2017. Os números de 2017 só se comparam com o mesmo escopo e a mesma medida. A proposta é combinar a regra antes de comparar:
   - **eliminatório:** segue as regras do CLAUDE.md (sem vazamento, escopo combinado, 2017 fora das escolhas);
   - **desempenho em 2017, com a mesma medida:** só conta uma diferença maior que a margem combinada antes;
   - **no empate:** fica a que conta melhor a história (menos variáveis, efeitos fáceis de explicar, recomendação clara).

   Esta regressão, em 2017: AUC de 0,7308; com 10% e 20% das ligações, encontra 20,2% e 38,6% dos cancelamentos; prevê 29,4%, contra 31,9% reais (07, seção 2).
2. **Qual critério da lista vai para os slides?**
   - **Risco × valor (a proposta):** foi escolhida antes de 2017 e ficou muito à frente da lista dos mais arriscados nos três períodos (50,1% contra 25,7%, 44,9% contra 22,2% e 35,2% contra 16,1%). A vaga entra no slide 4 como próximo capítulo.
   - **Risco × valor × vaga pela ocupação já reservada, sem o mês:** é a vaga mais forte (nunca perde e ganha 6,55 pontos em 2017), mas seria escolhida depois de ver 2017. O piloto passaria a ser o único teste.
3. **A validação sorteada.** Dentro de 2015 e 2016, as reservas foram sorteadas em treino e validação (ver "Treino, validação e teste"). O CLAUDE.md diz "não use divisão aleatória". O teste continua temporal (2017), e os dois períodos de comparação do 06 também. 
4. **O que entra dos outros trabalhos e quem fala em cada slide?** Mesmo com uma regressão só, a apresentação pode usar partes das outras análises.
