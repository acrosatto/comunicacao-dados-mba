# Questionamento da seleção de variáveis

> **Numeração do `05_modelo`:** este texto usa a numeração anterior a 03/12/2026. Desde então, a avaliação em 2017 (antiga seção 8) e a alta de 2017 (antiga 9) estão no `07_avaliacao_final` (seções 2 e 3; a parte de 2017 do ponto de corte e da sensibilidade, nas seções 4 e 5). No `05_modelo`, a antiga seção 10 (ponto de corte) é a 8, a 11 (sensibilidade) é a 9, a 12 (dicionário) é a 10 e a 13 (conclusão) é a 11.

Revisão crítica de cinco escolhas da proposta dos notebooks `01` a `05` (pasta `analise/ana/`), antes da reunião do grupo. Cada ponto traz a crítica, a evidência que os notebooks já mostram, o que faltaria verificar e um veredito: **se sustenta**, **ajustar** ou **trocar**.

**Situação das conferências (03/12):** cada item de "O que faltaria verificar" diz o que aconteceu com ele: feito, feito por outro caminho, decidido não fazer, a fazer ou opcional. Só os itens feitos estão marcados.

- Os números saem das saídas dos notebooks, com a seção. `__` marca o que ainda não foi calculado.
- Nenhuma verificação proposta usa o teste (2017). Todas cabem no treino (2015 e 2016).
- **Congelamento:** os resultados ficam congelados em 01/12 (`CLAUDE.md`, regra 8). Um "ajustar" que muda o modelo só cabe se o grupo mudar a data (`comparacao_decisoes.md`, item 13). Os ajustes de texto cabem a qualquer momento.

## Resumo

| # | Escolha | Veredito | Muda o modelo? |
| --- | --- | --- | --- |
| 1 | Antecedência em 0 / 1–8 / 9–25 / mais de 25 dias, pela árvore | **Se sustenta** | Não. Ajustar os rótulos da apresentação e a leitura do BIC |
| 2 | Regra do sentido, que tira tem agência e o canal | **Ajustar** a justificativa | Não, se a saída for mantida com o argumento da sobreposição |
| 3 | `previous_cancellations` fora por suspeita de vazamento | **Ajustar** o argumento | Não: a saída fica, por dois motivos mais firmes |
| 4a | Temporada fora por inverter o sinal | **Ajustar** a conferência | Talvez: depende da conferência com os mesmos meses (__) |
| 4b | Diária fora por inverter o sinal | **Se sustenta** | Não |
| 5 | Paga por empresa dentro, com `company` quase toda vazia | **Se sustenta** | Não. Acrescentar a ressalva das linhas idênticas |

## 1. Cortes da antecedência pela árvore

### Crítica

- **A comparação favorece a árvore por construção.** A árvore escolhe os cortes que mais separam o cancelamento no treino, e o AIC e o BIC comparam as opções no mesmo treino. Os 62,0 pontos de BIC de vantagem sobre as faixas de negócio e os 49,8 sobre a versão arredondada medem o ajuste ao próprio treino, não a previsão fora dele.
- **A conferência por ano olha só a ordem das faixas, não o tamanho.** De 9 a 25 dias, a reserva cancela 18,3% em 2015 e 26,8% em 2016: a ordem se mantém, mas o degrau muda.
- **O risco de sobreajuste é pequeno no sentido estatístico.** São 3 cortes, a menor faixa tem 6,3% do treino, e o treino tem 67.455 reservas. O que pode estar sobreajustado é a posição exata (8 e não 7 dias; 25 e não 30), e isso muda pouco a ordem das reservas.
- **Os rótulos da apresentação não batem com os cortes.** "Até uma semana" vale para 1 a 8 dias, e "até três semanas", para 9 a 25 dias; 25 dias são três semanas e meia. O técnico vai notar.
- **O corte em 8 dias pesa mais do que parece.** A interação "agência online até 8 dias" usa o mesmo corte e é a quarta variável que mais pesa no modelo.

### Evidência nos notebooks

| O que mostra | Números | Onde |
| --- | --- | --- |
| O primeiro corte faz quase todo o trabalho | Ganho de 0,0319 em 8 dias; os outros cortes, de 0,0009 a 0,0029 | 02, seção 3.1 (árvore) |
| A conferência por ano tirou o que devia | Acima de 315 dias: 82,6% em 2015 e 18,8% em 2016. Acima de 257 dias, 75,6% a 90,5% das reservas são de grupos ou operadoras | 02, seção 3.1 (conferência e "Quem reserva com mais de 257 dias") |
| Comparação, só com a antecedência | Árvore conferida: BIC de 75.086,6. Arredondada (0 / 1–7 / 8–30 / mais de 30): 49,8 atrás, com o mesmo número de coeficientes. Faixas de negócio (até 7 / 8–30 / 31–90 / 91–180 / mais de 180): 62,0 atrás, com um coeficiente a mais. Como número: 2.260,9 atrás | 02, seção 3.1 (comparação) |
| As faixas finais fazem escada nos dois anos | 6,8%, 11,3%, 18,3% e 31,8% em 2015; 6,7%, 11,6%, 26,8% e 33,0% em 2016. Os intervalos de faixas vizinhas não se tocam | 02, seção 3.1 (faixas finais) |
| De 9 a 25 dias não se separa na agência online | Coeficiente de +0,07 em 2015 e −0,11 em 2016 (p-valor de 0,996 no treino todo); a interação fica só com "até 8 dias" | 05, seção 4 |
| Peso da interação | Sem ela, o BIC do modelo final piora 412,0 pontos (só pedido especial, segmento e antecedência pesam mais) | 05, seção 6 |

### O que faltaria verificar (só no treino)

- [x] **Previsão fora da amostra dentro do treino:** escolher os cortes só em 2016 e medir a deviance em 2015, e o contrário, para a árvore, a arredondada e as faixas de negócio (__). Se a árvore continuar à frente, o argumento do BIC fica de pé. **Situação:** feito por outro caminho: nas janelas de validação (05, seção 5), a antecedência arredondada empata com a árvore; os cortes não foram escolhidos de novo em cada janela.
- [x] **A troca dentro do modelo final, e não sozinha:** antecedência arredondada com "agência online até 7 dias", contra o modelo final. ΔBIC (__) e parcela de cancelamentos encontrada com 20% das ligações no treino (__). **Situação:** feito por outro caminho: na validação, a arredondada entra no modelo final com "agência online até 7 dias" e empata; o ΔBIC não foi calculado.
- [x] Se a diferença do item anterior for pequena, a versão arredondada se explica melhor para a Diretoria. Pelo congelamento, entra só como sensibilidade. **Situação:** feito: a árvore fica, porque a arredondada empata na validação.

### Veredito: se sustenta

Os cortes valem nos dois anos, e o risco de sobreajuste está na posição exata dos cortes, não na decisão de usar faixas. Dois ajustes de texto:

- dizer que a vantagem pelo BIC é medida no próprio treino;
- trocar os rótulos por "no mesmo dia", "1 a 8 dias", "9 a 25 dias" e "mais de 25 dias".

## 2. Regra do sentido: tem agência e canal

### Crítica

- **A regra, como está escrita, ignora o paradoxo de Simpson.** Ela compara o sinal do modelo com a comparação direta. Quando os dois discordam, a explicação mais comum é confusão: a taxa direta mistura grupos de composição diferente, e o efeito ajustado é o que mais se aproxima de "com o resto igual". Aplicada sem mais nada, a regra pode tirar justamente a variável bem estimada.
- **A leitura do 05 diz mais do que os dados.** "O modelo fica sem efeitos que contradizem os dados" (05, seção 5): um efeito ajustado não contradiz uma taxa direta, porque responde a outra pergunta.
- **A justificativa escrita é de comunicação** ("não se explica para a Diretoria"). É um critério legítimo, mas de negócio, não estatístico, e precisa aparecer assim.
- **Os próprios notebooks têm um argumento melhor: a sobreposição.** O sinal positivo de "sem agência" parece um termo de correção entre variáveis que contam a mesma história (corporativo, sem agência, pago por empresa), e não um efeito isolado.

### Evidência nos notebooks

| O que mostra | Números | Onde |
| --- | --- | --- |
| A discordância | Sem agência: 14,5% contra 28,8%, e +0,25 no modelo. Canal "demais": 15,4% contra 29,6%, e +0,14 no modelo | 05, seção 5 ("Sentido de cada efeito") |
| Custo da saída | 45,9 pontos de BIC (tem agência) e 33,4 (canal) | 05, seção 5 ("O custo da regra do sentido") |
| Teste parcial do paradoxo | Sem agência cancela menos em 5 das 6 combinações de segmento e ano e em 7 das 8 de antecedência e ano. Isso descarta a forma mais simples do paradoxo (confusão só pelo segmento ou só pela antecedência), mas não a confusão por paga por empresa ou por várias variáveis juntas | 05, seção 5 ("Com e sem agência") |
| Sobreposição | Tem agência × canal: V de 0,71; tem agência × paga por empresa: 0,59. Tem agência é a única acima do limite de VIF (2,67) | 03, seções 2 e 3 |
| Os dois coeficientes trocam peso | Paga por empresa: −0,63 no modelo com tem agência e canal; −0,37 no modelo final | 05, seção 5 ("Sentido de cada efeito") e seção 6 |
| Por que trocam | No corporativo, 87% das reservas não têm agência e 84% têm empresa (base inteira) | 01, seção 4.1 |
| Efeito fraco num ano | Na primeira seleção: +0,26 em 2015 (p-valor de 0,001) e +0,10 em 2016 (0,053) | 05, seção 3 |
| Pouca informação onde importaria | Na agência online, só 63 (2015) e 159 (2016) reservas não têm agência: o coeficiente vem dos outros segmentos | 05, seção 5 |

### O que faltaria verificar (só no treino)

- [ ] Taxa com e sem agência **dentro de paga por empresa** e dentro de segmento × paga por empresa, em cada ano (__). Se sem agência cancelar mais em algum estrato com volume, o sinal ajustado tem base direta, e a palavra "contradiz" cai de vez. **Situação:** não feito; opcional: tem agência sai pela regra do sentido.
- [ ] Coeficiente de paga por empresa no modelo final com e sem tem agência (__ e −0,37), para mostrar a troca de peso no mesmo modelo. **Situação:** parcial: −0,63 no modelo com tem agência, canal e temporada (05, seção 5, "Sentido de cada efeito") e −0,37 no modelo final; não há um modelo que difira só por tem agência.
- [x] Ganho de previsão fora da amostra dentro do treino (2016 → 2015 e o contrário), com e sem tem agência (__). Se o ganho for pequeno, a saída custa pouco também em previsão. **Situação:** feito por outro caminho: nas janelas de validação, tem agência empata (+0,03 e −0,11 ponto com 25% das ligações; 05, seção 5).

### Veredito: ajustar

A decisão de tirar tem agência e o canal pode ficar; a justificativa muda.

- **Texto proposto:** "tem agência e o canal se sobrepõem a paga por empresa e ao segmento (VIF de 2,67 no 03). No modelo, o sinal deles só aparece com todas as outras variáveis juntas e muda o tamanho do efeito de paga por empresa. A análise prefere coeficientes que se leem sozinhos e aceita perder 45,9 pontos de BIC."
- **Tirar** "efeitos que contradizem os dados".
- **Se perguntarem sobre Simpson:** as comparações dentro de cada segmento e de cada faixa de antecedência foram feitas e seguem o sentido direto. A regra é uma escolha de leitura dos coeficientes, não prova de que o efeito ajustado é falso.
- **Alternativa:** manter tem agência no modelo e não interpretar o coeficiente. Melhora o ajuste, mas a tabela de razões de chances do anexo passa a ter um número que se lê ao contrário.

## 3. `previous_cancellations` fora por suspeita de vazamento

### Crítica

- **Vazamento quer dizer valor gravado depois do desfecho ou por causa dele.** A evidência mostra uma variável muito forte e instável; não mostra quando o valor é gravado.
- **"100% em mais de mil casos" conta linhas, não reservas independentes.** As linhas idênticas são iguais em todas as colunas, inclusive `is_canceled`: cada bloco cancela inteiro ou não cancela. As 1.361 linhas de 2015 podem ser poucos blocos (__). O que a tabela mostra é "todo bloco com cancelamento anterior cancelou", com um número de blocos desconhecido.
- **No total, a coluna não espelha o desfecho.** Um cancelamento anterior dá 92,5%; dois ou mais, 42,7%: nem 100%, nem escada. Fora dos blocos, 92,1% em 2015 e 38,1% em 2016. Parece menos vazamento puro e mais um marcador de blocos cancelados, com um comportamento que muda muito de um ano para o outro.
- **A regra 1 do `CLAUDE.md` não lista a coluna entre as vazadas,** e o grupo propõe testá-la. A divergência precisa de um argumento que resista à reunião.

### Evidência nos notebooks

| O que mostra | Números | Onde |
| --- | --- | --- |
| A variável mais forte de todas | Ganho de 0,0474 (a antecedência tem 0,0319) | 02, seção 3.9 (árvore) |
| Não segue escada | 0: 24,4%; 1: 92,5%; 2 ou mais: 42,7% | 02, seção 3.9 (logito por valor) |
| Muda muito entre os anos | Já cancelou: 97,7% em 2015 e 58,6% em 2016, contra 16,1% e 27,1% | 02, seção 3.9 (árvore e conferência) |
| Nos blocos | Já cancelou: 100% em 2015 (1.361 linhas) e em 2016 (210). Nunca cancelou: 19,7% e 33,7% | 02, seção 3.9 ("suspeita de vazamento") |
| Fora dos blocos | Já cancelou: 92,1% (557) e 38,1% (425). Nunca cancelou: 14,2% e 25,2% | 02, seção 3.9 ("suspeita de vazamento") |
| O que são os blocos | Linhas idênticas: 84% das reservas de grupo e 50% das de operadora; cancelam 58,4%, contra 26,2% | 01, seção 4.2 |
| 2015 tem mais blocos | 37,3% das linhas com gêmea em 2015, contra 22,7% em 2016 | 04, seção 2 |

### O que faltaria verificar (só no treino)

- [x] Quantos blocos distintos formam as 1.361 linhas de 2015 e as 210 de 2016 (__). **Situação:** feito: 176 grupos em 2015 e 32 em 2016, todos cancelados (05, seção 11, "Cancelamentos anteriores: quantos blocos").
- [ ] Se blocos quase idênticos (iguais em tudo menos `previous_cancellations`) têm contagens diferentes entre os quartos (__). Contagens que crescem dentro de um bloco apoiam a explicação "o sistema conta os quartos do próprio bloco". **Situação:** não feito; opcional.
- [ ] "Já cancelou" no modelo final, só nas reservas sem linha idêntica: coeficiente em 2015 e em 2016 e ΔBIC (__). **Situação:** não feito; opcional: a saída já está decidida pelo momento do dado.
- [x] Quando o valor é gravado: só o sistema do hotel responde. Fica como limitação. **Situação:** feito: registrado como limitação (02, seção 3.9).

### Veredito: ajustar (o argumento; a saída fica)

- **Texto proposto:** "a coluna marca blocos de quartos que cancelaram inteiros, sobretudo em 2015, e a base não diz quando o valor foi gravado. Fora dos blocos, o efeito cai de 92,1% para 38,1% de um ano para o outro."
- **Tirar** "comportamento de cliente não dá 100% exato em mais de mil casos": as linhas dos blocos não são casos independentes.
- Com esses dois motivos (marcador de blocos e instabilidade), a saída se sustenta mesmo que o vazamento não se confirme. O cliente que volta continua representado por "já veio".

## 4. Temporada e diária fora por inverter o sinal

### Crítica à regra do sinal

- **O contraste não é o mesmo nos dois anos.** 2015 só tem julho a dezembro; 2016, o ano todo. "Alta × resto do ano" compara julho e agosto com setembro a dezembro em 2015 e com os outros dez meses em 2016.
- **2015 é outro ano também na composição:** 37,3% de linhas com gêmea, contra 22,7% em 2016 (04, seção 2). Variáveis ligadas aos blocos tendem a parecer instáveis.
- **A regra olha só o sinal do ponto, sem a incerteza.** Um coeficiente fraco com o mesmo sinal passa: já veio em 2015 (p-valor de 0,126). Um fraco com sinal oposto derruba a variável: temporada alta em 2016 (p-valor de 0,169). Para efeitos pequenos, o resultado depende do acaso.
- **O mesmo acontece nas faixas do 02:** "2 ou mais crianças" passa como binária (27,3% contra 24,6% em 2015), mas inverte na composição B por 0,2 ponto (26,9% contra 27,1%) (02, seções 3.5 e 3.7).

### Temporada

| O que mostra | Números | Onde |
| --- | --- | --- |
| Antes dos ajustes, a alta tinha o mesmo sinal | +0,67 em 2015 e +0,06 em 2016 (p-valor de 0,042). A baixa invertia, mas em 2015 a baixa é só novembro | 05, seção 3 |
| Com o segmento em 3 níveis e a interação | +0,68 em 2015 e −0,04 em 2016 (p-valor de 0,169): o efeito some em 2016, mais do que inverte | 05, seção 5 |
| 2015 pesa um mês | Julho de 2015, o primeiro mês da base, cancela 40,8%, contra 28,6% em julho de 2016 | 02, seção 3.16 |
| Na comparação direta, a ordem se mantém | Baixa, média e alta: 17,9%, 20,1% e 35,2% em 2015; 22,9%, 28,1% e 30,9% em 2016 | 02, seção 3.16 |
| Peso antes dos ajustes | Entrou no primeiro stepwise com queda de 161,3 no BIC | 05, seção 2 |
| Custo de ficar sem a época do ano | De janeiro a agosto de 2016, o modelo prevê 28,0% contra 26,4% reais. As probabilidades precisam de ajuste ao mês para o overbooking | 05, seções 8 e 9 |

Leitura útil para a Diretoria, que está nos dados: julho e agosto cancelam mais na comparação direta, mas o efeito some em 2016 quando o segmento e a antecedência entram. Em 2016, o verão cancela mais porque recebe mais reservas de risco, e não por ser verão.

### Diária

| O que mostra | Números | Onde |
| --- | --- | --- |
| Inversão forte nos dois anos | +0,27 em 2015 e −0,27 em 2016, com p-valor abaixo de 0,0001 nos dois | 05, seção 5 |
| Na comparação direta, não inverte | Até 59 €: 20,6% e 17,0%, contra 25,7% e 29,4% acima | 02, seção 3.3 |
| A diária carrega o hotel e a época | V de 0,42 com o hotel e de 0,26 com a temporada. No stepwise final, a diária foi testada depois que a temporada já tinha saído | 03, seção 2; 05, seção 5 (rodadas 1 e 2) |
| Faixas em euros envelhecem | A diária mediana sobe de 95 € para 108 € entre janeiro e agosto de 2016 e de 2017 (só a variável, sem o cancelamento) | 04, seção 4 |

### O que faltaria verificar (só no treino)

- [x] A conferência do sinal **só com julho a dezembro nos dois anos**, para a temporada alta e para a diária (__). É a comparação com os mesmos meses. **Situação:** feito por outro caminho: a janela para trás (05, seção 5) mede a temporada aprendida em 2016 em julho a dezembro de 2015; ela perde 0,78 ponto.
- [ ] ΔBIC da temporada alta no modelo final (__) e a calibração por mês no treino, com e sem ela (__). **Situação:** parcial: a temporada alta reduz o BIC em 125,2 na seleção (05, seção 5, "Passos"); a calibração por mês não foi feita.
- [x] O sinal da diária por ano com a temporada no modelo (__). **Situação:** feito por outro caminho: no stepwise sem a temporada, a diária entra e inverte entre os anos (05, seção 5).
- [x] Uma regra simétrica: a variável sai só se os sinais forem opostos e os dois p-valores forem menores que 0,05; senão, decide o BIC. Por essa regra, a diária sai, e a temporada fica se reduzir o BIC (__). **Situação:** feito: adotada no 05, seção 5 (`stepwise_com_sinais` com `alfa=0.05`).

### Veredito

- **Temporada: ajustar.** A saída se apoia num contraste que não é o mesmo nos dois anos e num coeficiente de 2016 que não se distingue de zero. Antes de manter a saída, rodar a conferência com julho a dezembro.
  - Se a temporada voltar, o modelo muda: só cabe se o grupo mudar a data do congelamento.
  - Se não voltar, a fala muda: "o efeito de julho e agosto some quando o segmento e a antecedência entram", e não "inverte".
- **Diária: se sustenta.** Inverte com força nos dois anos, e as faixas em euros envelhecem. Fala: "depois do segmento e do hotel, a diária não acrescenta de forma estável". A conferência com julho a dezembro reforça o argumento, mas não é condição.

## 5. Paga por empresa dentro, com `company` quase toda vazia

### Crítica

- **"Quase toda vazia" descreve a coluna de códigos, não a variável usada.** O vazio quer dizer "não é paga por empresa". A binária tem 4.050 reservas no treino (6,0%), muito acima do mínimo de 0,5% usado nas faixas.
- **Os riscos reais são outros três:**
  - o efeito depende das linhas idênticas: sem elas, a razão de chances passa de 0,69 para 0,88;
  - o tamanho do efeito depende de tem agência estar no modelo (ponto 2);
  - **quando se sabe:** se a empresa fosse registrada só no check-out, quase nenhuma reserva cancelada teria empresa.

### Evidência nos notebooks

| O que mostra | Números | Onde |
| --- | --- | --- |
| O vazio é "não se aplica" | Preenchido sobretudo no corporativo (84%) e na tripulação (89%) | 01, seção 4.1 |
| Diferença direta estável | 11,4% contra 27,8%; 10,6% e 25,6% em 2015; 11,8% e 28,5% em 2016 | 02, seção 3.17 |
| No modelo | Razão de chances de 0,69 (IC de 95%: 0,62 a 0,77); −0,39 em 2015 e −0,28 em 2016 (p-valor de 0,0002 e abaixo de 0,0001) | 05, seção 6 |
| Peso e sobreposição | Sem ela, o BIC piora 36,1 pontos; GVIF de 1,32 | 05, seção 6 |
| Sensibilidade | Sem as linhas idênticas: 0,88 | 05, seção 11 |
| Não é gravada só no check-out | 11,4% das reservas pagas por empresa cancelam: o campo também é preenchido em reservas que nunca chegaram | 02, seção 3.17 |
| Estável no tempo (só a variável) | 6,35% das reservas em 2015, 5,88% em 2016 e 5,62% em 2017. Empresas novas não afetam a binária | 04, seção 2 |

### O que faltaria verificar (só no treino)

- [x] Intervalo de 95% da razão de chances sem as linhas idênticas (__). Se cruzar o 1, o efeito vem dos blocos de empresas. **Situação:** feito por outro caminho, com o critério da seleção: sem as linhas idênticas, tirar paga por empresa melhora o BIC em 7,1 pontos, e o coeficiente é 0,0073 em 2015 (p-valor 0,952) e −0,1254 em 2016 (p-valor 0,126) (05, seção 11). O efeito vem dos blocos de quartos de empresas.
- [ ] Quantas empresas puxam o efeito: a taxa nas maiores empresas do treino (__). Se poucas empresas fazem quase todo o efeito, a variável mede essas empresas, e não "empresa paga". **Situação:** não feito; opcional.
- [x] Se o campo é preenchido na reserva ou depois: só o sistema do hotel responde. Fica como limitação. **Situação:** feito: registrado como limitação (02, seção 3.17).

### Veredito: se sustenta

A crítica "quase toda vazia" não se aplica à variável sim ou não. Na apresentação, acrescentar a ressalva: parte do efeito vem de blocos de empresas (0,69 com as linhas idênticas, 0,88 sem).

## Um ponto comum aos cinco

Todas as escolhas usam o mesmo treino para escolher e para avaliar. A conferência entre 2015 e 2016 é a única checagem independente, e 2015 é um ano parcial (julho a dezembro), com mais blocos. Uma única conta, sem tocar no teste, cobre os pontos 1, 2 e 4: ajustar em 2016 e avaliar de julho a dezembro de 2015 (e o contrário), comparando o modelo final com as alternativas (antecedência arredondada, com tem agência, com a temporada) (__). Se o modelo final empatar ou ganhar, as escolhas se sustentam também fora da amostra.

## Respostas

O modelo não mudou: os ajustes mudaram o argumento e acrescentaram a validação. A revisão seguinte, com as respostas, está em `revisao_validacao.md`.

| # | Ponto | O que foi feito | Onde |
| --- | --- | --- | --- |
| — | Ponto comum aos cinco | **Feito.** Validação com origem móvel dentro do treino, em duas janelas: treino de julho de 2015 a fevereiro de 2016 e validação de março a agosto de 2016; treino de julho de 2015 a junho de 2016 e validação de julho a dezembro de 2016. Uma alternativa só substitui o modelo se ganhar nas duas janelas | 05, seção 5 ("Validação com origem móvel") |
| 1 | Antecedência pela árvore | **Se sustenta, com outro argumento.** A versão arredondada empata fora da amostra (diferenças de até 0,001 na AUC e de até 0,4 ponto nos cancelamentos encontrados). A árvore fica, e o texto deixa de dizer que ela é melhor: com 25% das ligações, a arredondada encontra 0,38 e 0,37 ponto a menos, abaixo da margem de 0,5 ponto, e a comparação favorece a árvore | 05, seção 5 |
| 2 | Regra do sentido | **Ajustado.** A leitura do custo da regra não fala mais em "efeitos que contradizem os dados"; diz que a regra é uma escolha de leitura e que, na validação, tem agência e o canal melhoram um pouco, abaixo da margem de 0,5 ponto: saem pela regra do sentido, não pela validação | 05, seção 5 ("O custo da regra do sentido") |
| 3 | `previous_cancellations` | **Ajustado.** A saída fica por dois motivos: marca blocos que cancelaram inteiros e muda muito entre os anos fora dos blocos. O vazamento passa a "possível, não provado", e sai a frase sobre "100% em mais de mil casos" (as linhas dos blocos não são casos independentes) | 02, seção 3.9, Resumo, dicionário e Decisões; `comparacao_decisoes.md` |
| 4a | Temporada | **Regra do sinal trocada pela simétrica** (`stepwise_com_sinais` com `alfa=0.05`, para todas as candidatas). Pela regra nova, a temporada alta fica e melhora o BIC, mas **piora a previsão nas duas janelas** (AUC −0,008 e −0,015; 5,0 e 1,9 pontos a menos de cancelamentos com 20% das ligações). Sai pela validação, e perde também na janela para trás (0,78 ponto a menos) | 05, seção 5 |
| 4b | Diária | **Se sustenta, com outro motivo.** Com a temporada no modelo, a diária nem entra no stepwise; sem a temporada, empata na validação | 05, seção 5 |
| 5 | Paga por empresa | **Ajustado.** O 02 explica que o vazio quer dizer "não é paga por empresa" (4.050 reservas, 6,0% do treino) e que o campo aparece em reservas canceladas; o 05 traz a ressalva dos blocos (0,69 com as linhas idênticas, 0,88 sem) | 02, seção 3.17; 05, seções 6 e 12; `comparacao_decisoes.md` |

**Resultado:** o modelo final continua o mesmo, com 9 variáveis, e as seções 6 a 13 do 05 não mudam (as saídas foram comparadas célula a célula com a versão anterior).
