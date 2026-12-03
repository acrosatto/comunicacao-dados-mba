# Revisão da regra do sinal simétrica e da validação com origem móvel

> **Numeração do `05_modelo`:** este texto usa a numeração anterior a 03/12/2026. Desde então, a avaliação em 2017 (antiga seção 8) e a alta de 2017 (antiga 9) estão no `07_avaliacao_final` (seções 2 e 3; a parte de 2017 do ponto de corte e da sensibilidade, nas seções 4 e 5). No `05_modelo`, a antiga seção 10 (ponto de corte) é a 8, a 11 (sensibilidade) é a 9, a 12 (dicionário) é a 10 e a 13 (conclusão) é a 11.

Revisão das mudanças dos dois últimos commits em `analise/` (regra do sinal com `alfa`, `validar_por_janelas`, novos argumentos para `previous_cancellations` e paga por empresa), antes da reunião do grupo.

**Situação das conferências (03/12):** cada item de "O que faltaria verificar" diz o que aconteceu com ele: feito, feito por outro caminho, decidido não fazer, a fazer ou opcional. Só os itens feitos estão marcados.

- **Regras:** 2017 não decide nada; toda conferência proposta usa só o treino (2015 e 2016).
- **Números:** saem das saídas dos notebooks, com a seção. Contas feitas sobre essas saídas (somas e diferenças) dizem de qual tabela saem. O que ainda não foi calculado aparece como `__`.

## Resumo

| # | Ponto | Veredito | Em uma frase |
| --- | --- | --- | --- |
| 1 | Código de `stepwise_com_sinais(alfa=0.05)` | **Se sustenta** | Faz o que a regra diz; as ressalvas são de interpretação, não de código |
| 2 | Código de `validar_por_janelas` | **Se sustenta** (código) / **ajustar** (texto da limitação) | Sem vazamento de linhas entre treino e validação; os cortes das faixas, porém, foram escolhidos com os meses da validação |
| 3 | Desenho da validação e a temporada | **Ajustar o argumento; a saída da temporada se sustenta** | As duas janelas são, para a temporada, um teste só: o mesmo verão no treino (2015) e o mesmo verão na validação (julho e agosto de 2016) |
| 4 | Regra de decisão sem margem | **Ajustar** | Lida ao pé da letra, tem agência substituiria a referência; com qualquer margem mínima, nenhuma alternativa substitui |
| 5 | Registro das mudanças feitas depois de ver resultados | **Ajustar** | O notebook registra a troca da regra, mas não o que já se sabia; e a data de congelamento mudou no `CLAUDE.md` sem mudar no `projeto.md` |
| 6 | Textos sobre a validação | **Ajustar** | "Empatam ou perdem", "mudam de lado" e "fora do treino" dizem mais do que a tabela mostra |
| 7 | Novos argumentos: `previous_cancellations` e paga por empresa | **Ajustar** / **se sustenta** | "O bloco cancela inteiro" é verdade por definição, e "muda muito entre os anos" é um critério que o modelo não aplica às outras variáveis |
| 8 | Regras escritas antes das duas conferências | **Ajustar** | Falta o papel da log-loss e o caso de uma das 9 variáveis sair; a janela para trás não decide nada, e o texto deve dizer isso |
| 9 | Desenho das janelas em momentos diferentes | **Se sustenta** | É o desenho certo para dados que começam em julho de 2015; faltam duas ressalvas no texto |

**O que não muda:** o modelo final (9 variáveis) se sustenta nos sete pontos. Os ajustes são de argumento e de texto. As saídas das seções 6 a 13 do 05 são as mesmas da versão anterior: só mudaram textos e o tamanho de uma figura.

---

## 1. Código da regra do sinal simétrica

### Crítica

O código está correto:

- `filter(regex=r'^p_\d')` pega `p_2015` e `p_2016` e deixa de fora `p_valor`, que é o do treino todo.
- `(p_periodos < alfa).all(axis=1)` exige p-valor abaixo de 0,05 nos dois anos.
- Um nível sem reservas num ano tem p-valor vazio, e a comparação com o vazio dá falso. Ele não conta como inversão, o que está certo.

As ressalvas são de interpretação:

- **A regra nova quase não corta nada.** Ela pergunta "o sinal inverte com certeza?", e não "o efeito é estável?". A temporada alta tem +0,68 em 2015 e −0,05 em 2016: um efeito muito diferente entre os anos, que passa pela regra porque o de 2016 não se distingue de zero. Quem tira a temporada é a validação, não a regra. Isso é defensável, mas o texto precisa dizer que a regra do sinal agora só pega inversões fortes e que a estabilidade fica com a validação.
- **O contraste da temporada continua diferente entre os anos.** Em 2015, alta × resto compara julho e agosto com setembro a dezembro; em 2016, com o ano todo menos julho e agosto. A regra nova não resolve isso.
- **Poder diferente entre os anos.** 2015 tem 18.145 reservas no treino e 2016 tem 49.310 (soma das tabelas da seção 5, "Com e sem agência"). O p-valor abaixo de 0,05 é mais difícil de alcançar em 2015. Por isso, a regra tende a deixar passar inversões cujo lado de 2015 é fraco.
- **Os p-valores são otimistas.** As linhas idênticas não são independentes, e a parcela delas é maior em 2015: 37,3% das linhas do treino de 2015 e 22,7% das de 2016 têm linha idêntica (02, seção 3.9, contas sobre a tabela). Isso deixa a regra mais severa do que parece, não mais branda.
- **"A regra vale para todas as candidatas"** (05, seção 5) vale para as 13 candidatas do 05. Na triagem do 02, as variáveis que saíram por inverter entre os anos (`days_in_waiting_list`, `customer_type`, `meal`, `reserved_room_type` e `is_repeated_guest`) passaram pela conferência de ordem das faixas, que não tem p-valor. Elas não foram reavaliadas com a regra nova.

### Evidência

| O que | Valor | Onde |
| --- | --- | --- |
| Temporada alta, por ano, na seleção com tem agência e canal | +0,6785 (p 0,0000) / −0,0468 (p 0,1082) | 05, seção 5, "Coeficientes que invertem o sinal" |
| Variáveis que saem pela regra nova | nenhuma | 05, seção 5 |
| Pela regra anterior, a mesma temporada sairia | sinais diferentes, `mesmo_sinal = não` | 05, seção 5 |
| Coeficientes fracos num dos anos no modelo final | já veio em 2015 (p 0,1263); sozinho em 2016 (p 0,0451) | 05, seção 6, "Sinais em 2015 e em 2016" |

### O que faltaria verificar (só no treino)

- [x] A temporada alta com o ajuste por ano só de julho a dezembro nos dois anos (mesmo contraste): coeficiente de 2016 = `__`, p = `__`. **Situação:** feito por outro caminho: a janela para trás (ponto 3) substitui esta conta.
- [ ] As variáveis que saíram no 02 por inverter, reavaliadas com a regra simétrica no modelo: quantas passariam = `__`. Se o grupo não quiser reabrir a triagem, basta trocar "para todas as candidatas" por "para as 13 candidatas do 05". **Situação:** decidido não fazer: o 05 (seção 5) diz que a regra vale para as candidatas do 05, e não para as que saíram na triagem do 02.

### Veredito: se sustenta

O código está certo. No texto, vale dizer que a regra simétrica só barra inversões fortes e que a estabilidade é julgada pela validação.

---

## 2. Código de `validar_por_janelas`

### Crítica

- **Janelas:** `between(a, b)` inclui os dois extremos, e os intervalos não se sobrepõem: o treino da janela 1 termina em 201602 e a validação começa em 201603; na janela 2, 201606 e 201607. O `ano_mes` é `ano*100 + mês`, que ordena certo.
- **Linhas idênticas não atravessam a fronteira.** Linhas idênticas são iguais em todas as colunas, inclusive na data de chegada, então caem sempre no mesmo mês. Não há um quarto do bloco no treino e outro na validação.
- **Diferenças:** `ref.reindex(...)` repete a linha da referência para cada modelo da mesma janela e subtrai; depois, a linha da referência recebe os próprios valores. A conta está certa.
- **Empates na parcela capturada:** `parcela_capturada` reparte proporcionalmente o grupo empatado no corte, e o `round(10)` evita que diferenças de ponto flutuante quebrem empates. Está certo. Um modelo com mais variáveis quebra empates que a referência resolve por sorteio. Isso é informação real, não erro, mas explica parte das diferenças de 0,0001 a 0,0006.
- **O vazamento que existe não é de linhas, é de escolhas.** Os cortes da antecedência (0 / 1–8 / 9–25), a definição de temporada alta (julho e agosto), o segmento em 3 níveis, a interação "até 8 dias" e as faixas da diária foram escolhidos com o treino inteiro, que inclui os meses de validação. Só os coeficientes são reestimados em cada janela. A limitação do notebook diz que "todas sofrem do mesmo jeito", mas isso não vale para a antecedência arredondada: os cortes dela são fixos de negócio e não viram 2016, e os da árvore viram. A comparação árvore × arredondada favorece a árvore.

### Evidência

| O que | Valor | Onde |
| --- | --- | --- |
| Janela 1 | treino 23.522 reservas (24,1%); validação 26.640 (27,2%) | 05, seção 5, "Validação com origem móvel" |
| Janela 2 | treino 41.135 (24,6%); validação 26.320 (30,1%) | idem |
| Texto da limitação | "a triagem viu 2016 inteiro [...] todas sofrem do mesmo jeito" | idem, texto antes da célula |

### O que faltaria verificar (só no treino)

- [ ] Nada no código. Opcional: recalcular os cortes da antecedência só com o treino de cada janela e repetir a comparação com a arredondada: diferença na log-loss = `__`. **Situação:** não feito; opcional.

### Veredito: se sustenta (código); ajustar (texto da limitação)

Sugestão de texto: "Os coeficientes são reestimados em cada janela, mas as faixas e os grupos foram escolhidos com o treino inteiro. A comparação favorece as formas escolhidas pela árvore, como a antecedência, frente às fixadas pelo negócio."

---

## 3. O desenho da validação e a temporada

### Crítica

**O desenho com origem móvel é defensável:** ajusta no passado, mede no futuro e não toca em 2017. O problema é a leitura do resultado da temporada.

- **Para a temporada, as duas janelas são um teste só.** As duas treinam com o mesmo verão, o de 2015, porque o treino começa em julho de 2015, e as duas validam julho e agosto de 2016, que estão em março a agosto e em julho a dezembro. Fora do verão, a temporada só desloca o nível de base; o contraste que ela mede está em julho e agosto. "Perde nas duas janelas" soa como duas confirmações; é a mesma pergunta medida duas vezes: o verão de 2015 prevê o de 2016?
- **A comparação é dura com a temporada, mas não injusta com a decisão.** Nas janelas, o coeficiente da temporada sai só do verão de 2015, perto do +0,68 do ajuste de 2015. No modelo final, ele sairia dos dois verões (+0,24 no treino todo). A validação mede, portanto, um efeito maior do que o que iria para o modelo. Isso exagera o prejuízo. A saída continua defensável por outro motivo, que o notebook já mostra: no ajuste só de 2016, o ano mais recente, o efeito some (−0,05, p 0,108). Se 2017 se parecer com 2016, o +0,24 superestima o verão.
- **O verão de 2015 tem mais blocos.** Julho de 2015 cancela 40,8% contra 28,6% em julho de 2016 (02, seção 3.16), e 2015 tem mais linhas idênticas (seção 1 acima). O que a temporada aprende no verão de 2015 pode ser, em parte, blocos.
- **Os 77% de 2015.** O treino da janela 1 tem 23.522 reservas, das quais 18.145 são de 2015 (somas das tabelas do 05, seção 5). A janela 1 é, quase toda, "2015 prevê 2016".

### Evidência

| O que | Valor | Onde |
| --- | --- | --- |
| Temporada alta: diferença contra a referência, janelas 1 e 2 | AUC −0,0082 / −0,0148; log-loss +0,0047 / +0,0102; com 20% das ligações, −5,01 / −1,86 pontos; com 25%, −4,97 / −3,76 | 05, seção 5, "Validação com origem móvel" |
| Temporada alta por ano, no modelo da seleção | +0,6785 em 2015; −0,0468 (p 0,1082) em 2016; +0,2399 no treino todo | 05, seção 5, "Coeficientes que invertem o sinal" e "Sentido de cada efeito" |
| Queda do BIC com a temporada | 125,2 | 05, seção 5, "Passos" |
| Julho de 2015 × julho de 2016 | 40,8% × 28,6% | 02, seção 3.16 |

### O que faltaria verificar (só no treino)

- [x] **Janela para trás:** ajustar em 2016 (ano inteiro, com um verão) e validar em julho a dezembro de 2015. É o único teste dentro do treino em que a temporada aprende um verão e é medida em outro. Diferença na log-loss com a temporada = `__`. Se empatar, confirma que o efeito de 2016 não serve para 2015, e vice-versa. **Situação:** feito: a temporada perde 0,78 ponto com 25% das ligações, e a log-loss confirma (+0,0013; 05, seção 5).
- [ ] **Calibração por mês da referência na validação:** a referência (sem temporada) erra julho e agosto de 2016 para baixo? Diferença entre previsto e real em julho–agosto de 2016 na janela 2 = `__` pontos. Se não errar, não há efeito de verão a capturar em 2016. **Situação:** não feito; opcional: a temporada já saiu pela validação.
- [ ] A mesma validação sem as linhas idênticas: diferença da temporada na log-loss = `__`. **Situação:** não feito; opcional.

### Veredito: ajustar o argumento; a saída da temporada se sustenta

Sugestão de texto: "A temporada alta melhora o BIC, mas o efeito vem de 2015: no ajuste só de 2016, some (−0,05, p 0,108). Um modelo que aprende o verão de 2015 erra o de 2016 (validação, seção 5). As duas janelas testam o mesmo verão, então contam como uma evidência, não duas."

---

## 4. A regra de decisão sem margem

### Crítica

A regra escrita diz: "uma alternativa só substitui a referência se ganhar nas duas janelas. Se as diferenças forem pequenas e mudarem de lado, fica o modelo mais simples." Faltam duas coisas: **em qual medida** e **qual margem**.

**Lida ao pé da letra, tem agência substituiria a referência.** Ela ganha nas duas janelas na AUC, na log-loss e com 20% das ligações; só perde com 25%, na janela 2. O canal ganha nas duas na log-loss e com 25%. O notebook tratou os dois como empate, o que exige uma margem que a regra não escreveu.

| Alternativa | Medidas em que ganha nas duas janelas | Medidas em que perde nas duas |
| --- | --- | --- |
| Tem agência | AUC, log-loss, 20% | nenhuma |
| Canal | log-loss, 25% | nenhuma |
| Diária | nenhuma | AUC, 25% |
| Antecedência arredondada | 20% | log-loss, 25% |
| Temporada alta | nenhuma | as quatro |

(Contagem feita sobre a tabela do 05, seção 5, "Validação com origem móvel".)

**Com uma margem mínima, a decisão fica a mesma.** Para uma alternativa ganhar nas duas janelas por mais que a margem, a menor das duas melhoras precisa passar dela. Na tabela, as maiores dessas "menores melhoras" são 0,0001 na AUC, 0,0004 na log-loss (tem agência) e 0,03 ponto na parcela encontrada (tem agência com 20%; canal com 25%). Qualquer margem acima desses valores faz todas as alternativas empatarem. Já a temporada perde por 0,0047 a 0,0102 na log-loss e por 1,9 a 5,0 pontos, uma ordem de grandeza acima.

**O que a margem não resolve:** se 0,0004 de log-loss é ruído. Com cerca de 26 mil reservas em cada validação, e com blocos, a diferença provavelmente está dentro do ruído, mas isso não foi medido.

**Consequência para tem agência:** a validação não a tira; mostra uma melhora pequena e consistente. Quem a tira é a regra do sentido. O texto precisa deixar isso claro, em vez de dizer que ela "empata".

### Evidência

| Alternativa | AUC (j1 / j2) | log-loss (j1 / j2) | 20% (j1 / j2) | 25% (j1 / j2) |
| --- | --- | --- | --- | --- |
| Tem agência | +0,0011 / +0,0001 | −0,0004 / −0,0006 | +0,0003 / +0,0054 | +0,0003 / −0,0011 |
| Canal | +0,0022 / −0,0007 | −0,0005 / −0,0003 | 0,0000 / +0,0016 | +0,0021 / +0,0003 |
| Diária | −0,0005 / −0,0000 | +0,0001 / −0,0001 | −0,0001 / 0,0000 | −0,0003 / −0,0006 |
| Antecedência arredondada | −0,0013 / −0,0000 | +0,0013 / +0,0003 | +0,0006 / +0,0001 | −0,0038 / −0,0037 |
| Temporada alta | −0,0082 / −0,0148 | +0,0047 / +0,0102 | −0,0501 / −0,0186 | −0,0497 / −0,0376 |

Fonte: 05, seção 5, "Validação com origem móvel". Na AUC e na parcela, + é melhor; na log-loss, − é melhor.

### O que faltaria verificar (só no treino)

- [x] **Medida principal:** escolher uma, com motivo de negócio. A log-loss mede as probabilidades, que são a saída do modelo; a parcela com 25% mede a ação, já que o corte de 30,2% liga para cerca de 1 em cada 4 reservas. **Situação:** feito: a parcela com 25% das ligações é a medida principal; a log-loss só confirma o sentido.
- [ ] **Margem pelo ruído:** bootstrap pareado na validação, sorteando grupos de linhas idênticas (não linhas soltas), para o intervalo da diferença de cada alternativa. Intervalo de tem agência na log-loss, janela 2 = [`__`; `__`]. Regra: substitui só se o intervalo excluir o zero nas duas janelas. **Situação:** decidido não fazer: nenhuma margem razoável muda a decisão.
- [x] Ou uma **margem prática**, escrita antes de olhar de novo. Por exemplo, "pelo menos 0,5 ponto a mais de cancelamentos encontrados com 25% das ligações nas duas janelas" (o valor da margem é escolha do grupo; o exemplo não sai de nenhuma saída). **Situação:** feito: margem de 0,5 ponto, escrita antes das duas conferências.

### Veredito: ajustar

Escrever a medida e a margem e dizer que foram definidas depois de ver a tabela. Junto, mostrar que a decisão é a mesma para qualquer margem acima de 0,0004 na log-loss ou de 0,03 ponto na parcela. E dizer que tem agência sai pela regra do sentido, não pela validação.

---

## 5. O registro das mudanças feitas depois de ver resultados

### Crítica

O notebook registra a troca da regra ("Esta regra mudou depois da revisão das escolhas", 05, seção 5), e isso é bom. Faltam quatro coisas para o registro ser completo:

1. **O que já se sabia.** Quando a regra mudou, já se sabia que a regra anterior tirava a temporada e que o modelo tinha 9 variáveis. A regra nova devolveu a temporada, e a validação, acrescentada no mesmo commit, a tirou de novo. O resultado final é o mesmo modelo. Isso não é um problema, e até ajuda: a troca de regra não mudou o modelo. Mas o leitor precisa saber, para não achar que a validação foi desenhada às cegas.
2. **"Fixada antes de rodar."** A regra de decisão foi fixada antes de rodar a validação, mas depois de saber que a temporada era a variável em dúvida e que o ajuste de 2016 já dava −0,05. O resultado era previsível. Dizer "fixada antes de rodar a validação, depois de ver os coeficientes por ano" é mais exato.
3. **A margem implícita** (ponto 4) não está escrita em lugar nenhum.
4. **O congelamento.** O mesmo commit trocou a regra 8 do `CLAUDE.md` ("os resultados ficam congelados em 01/12") por "depois que o grupo escolher o modelo final". O `projeto.md` (cronograma, "Depois de 01/12 o modelo não muda mais"; seção 5, "depois do congelamento dos resultados (01/12)") e o `TODO.md` ("Terça, 01/12: modelo decidido e resultados congelados") continuam com 01/12. O `comparacao_decisoes.md`, item 13, deixa a data em aberto para o grupo. Hoje os arquivos do grupo se contradizem, e a seção "Respostas" do `questionamento_variaveis.md` cita a mudança no `CLAUDE.md` como se a regra já valesse ("O congelamento de 01/12 deixou de valer").

**O argumento mais forte a favor:** como o modelo final não mudou, esta rodada não precisa da mudança de data. Ela mudou o argumento e a validação, não as variáveis.

### Evidência

| O que | Onde |
| --- | --- |
| Registro da troca da regra | 05, seção 5, regra 1 |
| "Regra de decisão, fixada antes de rodar" | 05, seção 5, "Validação com origem móvel" |
| Mesmo modelo, 9 variáveis; seções 6 a 13 com as mesmas saídas | 05, seção 5 (célula do modelo final); comparação das saídas das duas versões |
| Data de congelamento | `CLAUDE.md`, regra 8 (mudada); `projeto.md`, cronograma e seção 5; `TODO.md`, seção 2; `comparacao_decisoes.md`, item 13 |

### O que faltaria verificar

- [x] Nada a calcular. É texto e acordo do grupo. **Situação:** feito.

### Veredito: ajustar

- No 05, uma nota curta: "Versão anterior: regra do sinal sem p-valor; a temporada e a diária saíam por ela, e o modelo tinha as mesmas 9 variáveis. A regra mudou e a validação entrou depois disso; a margem do empate foi definida depois de ver a tabela."
- No congelamento: levar ao grupo como proposta (item 13 do `comparacao_decisoes.md`) e deixar o `CLAUDE.md` igual ao `projeto.md` até o grupo decidir. Na seção "Respostas", trocar "deixou de valer" por "o modelo não mudou; só o argumento e a validação".

---

## 6. Textos sobre a validação que dizem mais do que os dados

### Crítica e evidência

| Onde | Texto atual | O que a tabela mostra | Sugestão |
| --- | --- | --- | --- |
| 05, Resumo | "tem agência, o canal, a diária e a antecedência arredondada empatam com o modelo final" | Tem agência e o canal melhoram um pouco e de forma consistente; a arredondada perde um pouco na log-loss e com 25% (ponto 4) | "As outras alternativas mudam a previsão em menos de 0,003 na AUC e de 0,6 ponto nos cancelamentos encontrados: nenhuma muda a decisão" |
| 05, seção 5, leitura da validação | "As diferenças [...] mudam de lado entre as janelas e as medidas" | Tem agência fica do mesmo lado nas duas janelas em 3 das 4 medidas | "As diferenças são pequenas; algumas ficam do mesmo lado nas duas janelas (tem agência melhora 0,0004 e 0,0006 na log-loss), mas abaixo da margem" |
| 05, seção 5, leitura da validação | "A temporada alta perde nas duas janelas" | Verdade, mas as duas janelas testam o mesmo verão (ponto 3) | Acrescentar: "as duas janelas treinam com o verão de 2015 e validam o de 2016: contam como um teste" |
| 05, seção 5, "O custo da regra do sentido" | "o BIC que elas ganham no treino não vira previsão melhor fora dele" | Vira uma melhora pequena (tem agência: −0,0004 e −0,0006 na log-loss) | "vira uma melhora pequena na validação, que não muda a decisão; elas saem pela regra do sentido" |
| 05, seção 13, item 3 | "As escolhas se repetem fora do treino [...] empatam com o modelo ou perdem para ele" | A validação fica dentro do treino; tem agência e o canal ganham por pouco | "Numa validação no tempo dentro do treino, antes de 2017, nenhuma alternativa melhora a previsão o bastante para trocar o modelo, e a temporada alta piora" |
| 05, seção 5, limitação | "todas sofrem do mesmo jeito" | A árvore viu os meses da validação; a arredondada não (ponto 2) | Ver ponto 2 |
| 05, seção 12, linha `adr` | "sem ela, inverte o sinal com força entre 2015 e 2016" | Nenhuma saída da versão atual do 05 mostra a diária por ano: a seleção atual não roda o stepwise sem a temporada | Mostrar a saída (ver abaixo) ou tirar a frase e deixar "não reduz o BIC com a temporada; empata na validação" |
| `questionamento_variaveis.md`, Respostas, linha 2 | "tem agência e o canal empatam com o modelo final na validação" | Igual ao custo da regra do sentido, acima | Mesma correção |

### O que faltaria verificar (só no treino)

- [x] **O stepwise sem a temporada.** O modelo final é a seleção menos a temporada, sem rodar o stepwise de novo. A seção 6 mostra que cada uma das 9 variáveis ainda reduz o BIC ("O que cada variável acrescenta"), mas não mostra se a diária ou as noites entrariam sem a temporada. `stepwise_com_sinais` sem `temporada_alta`, `tem_agencia` e `canal`, com `alfa=0.05`: variáveis escolhidas = `__`; se a diária entrar, coeficientes por ano = `__` / `__`, com p = `__` / `__`. Essa saída sustenta (ou derruba) a frase da linha `adr`. **Situação:** feito: o stepwise escolhe as mesmas 9 variáveis; a diária entra e sai pela regra do sinal (+0,27 e −0,27, p-valor abaixo de 0,0001 nos dois anos).

### Veredito: ajustar

São trocas de texto. Nenhuma muda o modelo.

---

## 7. Novos argumentos: `previous_cancellations` e paga por empresa

### `previous_cancellations` (02, seção 3.9)

**Crítica.**

- **"O bloco cancela inteiro ou não cancela" é verdade por definição.** As linhas idênticas são iguais em todas as colunas, inclusive `is_canceled`. Se um grupo cancelou 5 quartos e manteve 3, isso aparece como dois grupos de linhas idênticas, cada um com um desfecho. A frase não diz nada sobre como os blocos reais se comportam. O que a tabela mostra de fato: entre as linhas com linha idêntica e cancelamento anterior, nenhuma veio. Quantos grupos são isso: `__`.
- **"Muda muito de um ano para o outro" é um critério que o modelo não aplica às outras variáveis.** Fora dos blocos, já cancelou cancela 92,1% em 2015 e 38,1% em 2016, contra 14,2% e 25,2% de quem nunca cancelou: o sentido é o mesmo nos dois anos. No modelo final, o pedido especial vai de −0,53 em 2015 a −1,63 em 2016, e os grupos de −0,26 a −1,36, e os dois ficam. Pela regra simétrica, a mudança de tamanho não tira ninguém. O argumento da instabilidade enfraquece o caso em vez de reforçá-lo.
- **"Fora dos blocos" só tira os blocos exatos.** Quartos do mesmo grupo com um campo diferente (tipo de quarto, número de adultos) não são idênticos e ficam "fora dos blocos". Parte dos 92,1% pode ainda ser bloco.
- **O argumento mais forte já está no texto, mas não está entre os motivos:** a base guarda o valor final da coluna, não o valor na hora da reserva. A regra 1 do `CLAUDE.md` pede só o que o hotel sabe quando a reserva entra, e o dicionário já marca a coluna como "na reserva, mas com contagem suspeita". Isso não exige provar vazamento: basta não poder garantir o momento do dado.

**Evidência.**

| O que | Valor | Onde |
| --- | --- | --- |
| Com linha idêntica e já cancelou | 100% em 2015 (1.361 linhas) e em 2016 (210) | 02, seção 3.9, "blocos e vazamento" |
| Sem linha idêntica e já cancelou | 92,1% (557) em 2015; 38,1% (425) em 2016 | idem |
| Sem linha idêntica e nunca cancelou | 14,2% em 2015; 25,2% em 2016 | idem |
| 1 cancelamento anterior × 2 ou mais | 92,5% × 42,7% | 02, seção 3.9, "logito de p por valor" |
| Mudança de tamanho tolerada no modelo | pedido especial −0,53 / −1,63; grupos −0,26 / −1,36 | 05, seção 6, "Sinais em 2015 e em 2016" |
| Quando se sabe | "na reserva, mas com contagem suspeita" | `dados/dicionario_hotel_bookings.md` |

**O que faltaria verificar (só no treino).**

- [x] Número de grupos de linhas idênticas com cancelamento anterior, por ano: `__` em 2015 e `__` em 2016. **Situação:** feito: 176 em 2015 e 32 em 2016 (05, seção 11).
- [ ] Já cancelou × nunca cancelou só nas reservas sem linha idêntica, no modelo final, por ano: coeficientes `__` / `__`, p `__` / `__`. É a conferência que o próprio 02 sugere ao grupo. **Situação:** não feito; opcional.

**Veredito: ajustar o argumento; a saída fica.** Motivos sugeridos, nesta ordem: (1) não se sabe se o valor da base é o da hora da reserva (regra 1 do `CLAUDE.md`); (2) nas linhas idênticas, nenhuma reserva com cancelamento anterior veio, o que é compatível com a contagem nascer junto com o cancelamento do próprio bloco. Tirar "o bloco cancela inteiro" e o argumento da instabilidade, ou dizer que a instabilidade, sozinha, não tiraria a variável.

### Paga por empresa (02, seção 3.17; 05, seções 6 e 12)

**Crítica.**

- **"O código vazio quer dizer não é paga por empresa"** responde bem a "quase toda vazia": a variável sim ou não tem 4.050 reservas (6,0% do treino).
- **"O campo não é preenchido só no check-out: 11,4% cancelam"** é exato, mas prova pouco. Mostra que o campo existe em algumas reservas canceladas, não que é sempre preenchido na reserva. Se ele fosse preenchido com mais frequência para quem chega (na fatura, por exemplo), o efeito protetor apareceria do mesmo jeito. A frase não diz mais do que isso, mas o slide não deve dizer "é preenchido na reserva".
- **A ressalva dos blocos é o ponto certo:** a razão de chances vai de 0,69 para 0,88 sem as linhas idênticas, e a ordenação no teste não muda.
- **Coerência com `previous_cancellations`:** as duas colunas têm o mesmo problema de momento do dado, e só uma sai. A diferença que justifica tratamentos diferentes está nos dados: `previous_cancellations` dá 100% nos blocos; paga por empresa dá 11,4%, longe de espelhar o desfecho. Vale dizer isso em uma linha.

**Evidência.**

| O que | Valor | Onde |
| --- | --- | --- |
| Reservas pagas por empresa | 4.050 (6,0% do treino) | 02, seção 3.17 |
| Taxa | 11,4% × 27,8%; 10,6% × 25,6% em 2015; 11,8% × 28,5% em 2016 | 02, seção 3.17 |
| Razão de chances com e sem linhas idênticas | 0,6890 × 0,8779 | 05, seção 11 |
| Coeficiente por ano no modelo final | −0,3916 (p 0,0002) / −0,2751 (p 0,0000) | 05, seção 6, "Sinais em 2015 e em 2016" |
| Peso no BIC | piora 36,1 pontos sem ela | 05, seção 6, "O que cada variável acrescenta" |

**O que faltaria verificar (só no treino).**

- [x] Paga por empresa no modelo final sem as linhas idênticas, por ano: coeficientes `__` / `__`, p `__` / `__`. Se seguir abaixo de zero nos dois anos, o efeito não depende só dos blocos. **Situação:** feito: 0,0073 em 2015 (p-valor 0,952) e −0,1254 em 2016 (p-valor 0,126); sem as linhas idênticas, tirar a variável melhora o BIC em 7,1 pontos (05, seção 11).

**Veredito: se sustenta.** Acrescentar a linha sobre a diferença de tratamento em relação a `previous_cancellations`.

---

## 8. As regras escritas antes das duas conferências

Depois dos pontos 1 a 7, o 05 (seção 5) passou a ter a medida principal, a margem e as regras das duas conferências, escritas antes de rodá-las.

### Crítica

- **A medida e a margem estão coerentes com a tabela.** Com a parcela encontrada ligando para 25% das reservas e margem de 0,5 ponto, todas as alternativas empatam, inclusive a antecedência arredondada (−0,38 e −0,37 ponto), e a temporada perde por 7 a 10 vezes a margem (−4,97 e −3,76). "As duas preveem igual", na seção "Respostas" do `questionamento_variaveis.md`, continua valendo.
- **Falta o papel da log-loss.** O texto diz que ela é "a segunda medida", sem dizer o que faz. Se a parcela e a log-loss discordarem, não há regra.
- **Falta um caso na regra do stepwise sem a temporada.** As regras cobrem duas situações: uma variável nova entrar, e a diária entrar e inverter. Não cobrem uma das 9 variáveis sair. É possível: 2 ou mais crianças entrou com só 5,1 pontos de queda no BIC, com a temporada no modelo (05, seção 5, "Passos").
- **A janela para trás não decide nada.** Pelas regras escritas, a temporada fica fora se perder, empatar ou ganhar. Isso é honesto, porque o modelo é usado para frente e quem decide são as janelas para frente. Mas então a conta só muda o texto, e o notebook deve dizer isso.
- **Números feitos fora do notebook.** "Cerca de 7 a 8 mil cancelamentos em cada validação" e "uns 40 cancelamentos" batem com a tabela das janelas, mas não saem de uma célula (regra 9 do `CLAUDE.md`).
- **As leituras antigas continuam no notebook.** A leitura da validação ainda diz que as diferenças "mudam de lado entre as janelas e as medidas" (ponto 6). A troca fica para depois das duas conferências.

### Evidência

| O que | Valor | Onde |
| --- | --- | --- |
| Diferenças com 25% das ligações (janelas 1 / 2) | tem agência +0,03 / −0,11; canal +0,21 / +0,03; diária −0,03 / −0,06; arredondada −0,38 / −0,37; temporada −4,97 / −3,76 pontos | 05, seção 5, "Validação com origem móvel" |
| Cancelamentos em cada validação | cerca de 7.250 (26.640 × 27,2%) e 7.920 (26.320 × 30,1%); 0,5% disso dá de 36 a 40 | Conta sobre a tabela de tamanhos do 05, seção 5 |
| Entrada de 2 ou mais crianças | queda de 5,1 no BIC | 05, seção 5, "Passos" |
| Regras das conferências | stepwise sem a temporada; janela para trás | 05, seção 5, "Duas conferências da revisão" |

### O que faltaria fazer

- [x] Uma frase sobre a log-loss. Por exemplo: "só confirma o sentido da medida principal; não decide sozinha nem tem margem própria". **Situação:** feito (05, seção 5).
- [x] Acrescentar à regra 1: "se alguma das 9 variáveis sair, paramos e revemos". **Situação:** feito (05, seção 5).
- [x] Acrescentar à regra 2: "nenhum resultado muda o modelo; a conta mede se o efeito do verão é estável". E decidir se ela vale o tempo antes de terça. **Situação:** feito (05, seção 5).
- [x] Calcular numa célula os cancelamentos de cada validação e o que 0,5 ponto representa: `__` e `__` cancelamentos. **Situação:** feito: 7.255 e 7.924 cancelamentos; 0,5 ponto são 36,3 e 39,6 (05, seção 5).

### Veredito: ajustar

São três frases e uma linha de código. Nenhuma muda o modelo.

---

## 9. O desenho das janelas em momentos diferentes

### Crítica

Os dados começam em julho de 2015, então o treino não tem dois anos inteiros. Nesse caso, a origem móvel com treino crescente é o desenho certo:

| O que está bom | Por quê |
| --- | --- |
| Sempre treina no passado e valida no futuro | Imita o uso real e segue a regra 3 do projeto, que divide pela data de chegada |
| Validações de tamanho parecido (26.640 e 26.320) | As duas janelas pesam igual |
| Janela 1 com meses próximos aos do teste | Usa só o calendário do teste, não o resultado |
| Janela 2 com 12 meses de treino | Cada mês do ano aparece uma vez |
| Sem linhas idênticas entre treino e validação | Elas têm a mesma data de chegada e caem sempre no mesmo lado |

Faltam duas ressalvas no texto:

- **As duas validações se sobrepõem em julho e agosto de 2016.** As janelas não são independentes, e não só para a temporada: 2 dos 6 meses de cada validação são os mesmos. Refazer as janelas para evitar isso encurtaria uma validação ou o treino, e a decisão não depende disso.
- **O treino da janela 1 é quase todo de 2015.** São 18.145 das 23.522 reservas, cerca de 77%. Na prática, a janela 1 mede se o padrão de 2015 vale em 2016. Isso é útil, porque testa justamente uma mudança entre anos, mas o texto precisa dizer.

**O que não usar como justificativa:** a alta de 2017. Dizer que a janela 1 imita a mudança de 2016 para 2017 usaria o resultado do teste para defender uma escolha do desenho.

### Evidência

| O que | Valor | Onde |
| --- | --- | --- |
| Janelas | treino até fevereiro e até junho de 2016; validação de março a agosto e de julho a dezembro de 2016 | 05, seção 5, "Validação com origem móvel" |
| Tamanhos | treino 23.522 e 41.135; validação 26.640 e 26.320 | idem |
| Reservas de 2015 no treino | 18.145 | Soma das tabelas do 05, seção 5, "Com e sem agência" |

### O que faltaria fazer

- [x] Uma frase no texto da validação: "as validações compartilham julho e agosto de 2016; as duas janelas não são confirmações independentes". **Situação:** feito (05, seção 5).
- [x] Uma frase sobre a janela 1: "o treino da janela 1 é quase todo de 2015 (18.145 das 23.522 reservas); ela mede se o padrão de 2015 vale em 2016". O 18.145 precisa sair de uma célula. **Situação:** feito: 18.145 das 23.522 reservas, de uma célula (05, seção 5).

### Veredito: se sustenta

O desenho fica como está. Só faltam as duas ressalvas no texto.

---

## Situação dos pontos

| Ponto | Situação | O que falta |
| --- | --- | --- |
| 1. Regra simétrica | Aceito | Texto: a regra só barra inversões fortes; "para as 13 candidatas do 05" |
| 2. `validar_por_janelas` | Aceito | Texto da limitação: já está no 05 |
| 3. Temporada | Aceito | Texto: um teste só, com a saída apoiada no ajuste de 2016; rodar a janela para trás (ver ponto 8) |
| 4. Margem | Decidido: parcela com 25% das ligações, margem de 0,5 ponto; bootstrap fora, por ora | Já está no 05; falta o papel da log-loss (ponto 8) |
| 5. Registro | Aceito; o congelamento fica como está | Nota sobre o que já se sabia antes da troca da regra |
| 6. Textos | Aceito | Rodar o stepwise sem a temporada antes de reescrever a linha da diária |
| 7. `previous_cancellations` e paga por empresa | Aceito | Novos motivos e a linha sobre 100% nos blocos × 11,4% |
| 8. Regras das conferências | A ajustar | Três frases e uma célula |
| 9. Desenho das janelas | Se sustenta | Duas frases no texto |

---

## Respostas

As regras das duas conferências e a regra de decisão foram escritas e commitadas antes de rodar as contas (commits `feabb44` e `661a05b`); os resultados entraram num commit separado. **O modelo final continua com as mesmas 9 variáveis**, e as saídas das seções 6 a 13 do 05 são as mesmas da versão anterior.

| # | Ponto | Resposta | Onde |
| --- | --- | --- | --- |
| 1 | Regra simétrica | **Feito.** O texto diz que a regra só barra inversões fortes e que a estabilidade é julgada pela validação, e que ela vale para as candidatas do 05, não para as variáveis que saíram na triagem do 02 | 05, seção 5, regra 1 |
| 2 | `validar_por_janelas` | **Feito.** A limitação diz que as faixas e os grupos foram escolhidos com o treino inteiro e que a comparação favorece a árvore frente à antecedência arredondada | 05, seção 5, "Validação com origem móvel" |
| 3 | Temporada | **Feito.** A leitura diz que as duas janelas contam como um teste só para a temporada e apoia a saída no ajuste por ano (−0,05 em 2016, p-valor de 0,108). A janela para trás foi rodada: a temporada encontra 0,78 ponto a menos com 25% das ligações, e a log-loss confirma (+0,0013) | 05, seção 5, leitura da validação e "Duas conferências da revisão" |
| 4 | Margem | **Feito.** Medida principal: parcela de cancelamentos com 25% das ligações; margem de 0,5 ponto; a log-loss só confirma o sentido. O texto diz quando cada parte foi fixada e que a decisão é a mesma para qualquer margem acima de 0,03 ponto ou de 0,0004 na log-loss. Tem agência sai pela regra do sentido, não pela validação | 05, seção 5 |
| 4 | Bootstrap pareado por blocos | **Fora, por ora.** A decisão não muda com nenhuma margem razoável: a temporada perde por uma diferença dez vezes maior que as outras alternativas, e tem agência sai pela regra do sentido de qualquer jeito. O bootstrap daria uma justificativa mais elegante para o empate, sem mudar o resultado, e custa mais tempo que as outras contas. As diferenças pequenas são chamadas de "pequenas demais para mudar a decisão", não de ruído | — |
| 5 | Registro | **Feito.** A regra 1 diz o que já se sabia: na versão anterior, a temporada e a diária saíam pela regra antiga, e o modelo tinha as mesmas 9 variáveis. O congelamento fica como está: é um acordo interno do grupo. A frase "deixou de valer" saiu das Respostas do `questionamento_variaveis.md` | 05, seção 5; `questionamento_variaveis.md` |
| 6 | Textos | **Feito.** Resumo, leitura da validação, custo da regra do sentido, seção 13, dicionário (linhas `adr` e `arrival_date_month`) e Decisões. O stepwise sem a temporada, sem tem agência e sem o canal escolhe as mesmas 9 variáveis; a diária entra e sai pela regra do sinal (+0,27 em 2015 e −0,27 em 2016, com p-valor abaixo de 0,0001 nos dois anos), o que sustenta a linha `adr` | 05, seções 5, 12 e 13, Resumo e Decisões |
| 7 | `previous_cancellations` | **Feito.** Os motivos passam a ser (1) não se sabe se o valor da base é o da hora da reserva e (2) nas linhas idênticas, 100% das reservas com cancelamento anterior cancelaram. Saíram "o bloco cancela inteiro" e o argumento da instabilidade; o texto diz que a diferença de tamanho entre os anos, sozinha, não tiraria a variável | 02, seção 3.9, Resumo, dicionário e Decisões; `comparacao_decisoes.md` |
| 7 | Paga por empresa | **Feito.** Uma linha explica por que esta coluna fica e `previous_cancellations` sai (11,4% × 100% nas linhas idênticas), e outra diz que a base não mostra que o campo é preenchido na reserva | 02, seção 3.17 |
| 8 | Regras das conferências | **Feito antes de rodar:** papel da log-loss, saída de uma das 9 variáveis e janela para trás sem efeito no modelo. Os cancelamentos de cada validação saem de uma célula: 7.255 e 7.924, e 0,5 ponto são 36,3 e 39,6 cancelamentos | 05, seção 5 |
| 9 | Desenho das janelas | **Feito.** Duas ressalvas no texto: as validações compartilham julho e agosto de 2016, e o treino da janela 1 é quase todo de 2015 (18.145 das 23.522 reservas, de uma célula) | 05, seção 5, "Validação com origem móvel" |
