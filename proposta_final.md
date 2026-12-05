# Proposta de fechamento do repositório

Este branch mostra como o repositório ficaria na entrega: o que fica, o que sai e o que precisa mudar em cada arquivo para bater com o que foi feito. **Nada disso vai para a `main` sem o grupo combinar.** Os arquivos que saem continuam na `main`.

Cada mudança tem um status:

- **decidido:** já está num notebook, indicado na fonte, ou foi combinado em 05/12 (a regressão da Ana, a nota na ligação de confirmação, a validação por sorteio e a abertura com 2,7 milhões);
- **proposto:** sugestão para o grupo aprovar;
- **a decidir:** entra na pauta da reunião (seção 6).

## 1. O que fica e o que sai

| | Arquivos | Status |
| --- | --- | --- |
| **Fica** | `CLAUDE.md`, `README.md`, `projeto.md`, `requirements.txt`, `dados/` (base e dicionário), `apresentacao/`, `apresentacao_html/` | Mudanças de texto na seção 2 |
| **Fica** | `analise/funcoes.py` | Os notebooks da Ana importam dele |
| **Fica** | `analise/ana/01` a `07` | A cadeia do modelo, das listas e de 2017 |
| **Fica** | `analise/caio/11_parcelas_por_reserva` | O que mais muda a probabilidade (slide 2), a partir do modelo final da Ana |
| **Fica** | `analise/caio/12_safras_de_reserva` e `13_reservas_nao_reembolsaveis` | O tamanho do problema (slide 1), o City em 2015 e o escopo (anexo) |
| **Fica até a apresentação final ir para `apresentacao/`** | `analise/caio/rascunho_apresentacao.html` | O rascunho atual dos slides |
| **Sai** | `TODO.md` | Os itens abertos foram resolvidos nos notebooks ou vão para a reunião (seção 2.5) |
| **Sai** | `analise/ana/achados.md` e `analise/caio/achados.md` | Viram um só `achados.md` final, escrito depois da reunião, com as decisões tomadas (a decidir: quem escreve) |
| **Sai** | `analise/caio/04`, `06` a `08` e `10`, os dois HTML antigos, as duas figuras do 12 e `analise/caio/apoio/` | Explorações anteriores ou superadas. A regressão do 10 foi substituída pela da Ana |
| **Sai depois da reunião** | `proposta_final.md` | As decisões passam para os arquivos do grupo e para o `achados.md` final |
| **Sai** | `analise/01` a `03` do grupo | Refeitos pelos notebooks 01 a 03 da Ana. Com a pasta única (seção 5), os números colidiriam. **A decidir** |
| **Sai** | `analise/caio/05_receita_em_risco` e `09_risco_e_ocupacao` | O `ana/06` cita os dois como origem do método da perda possível. Saem junto com essas duas citações (seção 2.6). **A decidir** |

## 2. Mudanças de texto, arquivo por arquivo

### 2.1 `CLAUDE.md`

| Onde | Hoje diz | Passa a dizer | Fonte | Status |
| --- | --- | --- | --- | --- |
| Onde está cada coisa | `TODO.md`; só `analise/01` a `03` e `apresentacao/` | A estrutura final (seção 5), com `funcoes.py` e o `achados.md` | Seção 1 desta proposta | proposto |
| Regra 2, escopo | "Ainda precisa ser validado pelo grupo" | Escopo: só `No Deposit`. As reservas não reembolsáveis ficam fora porque cancelam 99,4% e parecem blocos de agências | `ana/01`; `caio/13` | decidido |
| Regra 3, validação | "Não use divisão aleatória" | Treino e validação sorteados por reserva inteira, dentro de cada hotel × ano × mês de 2015 e 2016; teste temporal, com as chegadas de 2017, usado uma vez | `ana/02`, seção 1 | decidido em 05/12; falta o grupo aprovar o novo texto da regra |
| Regra 4, numéricas | "`lead_time` entra em faixas" | Os cortes saem de uma árvore de decisão no treino, e o número de faixas, da log-loss na validação; cada corte vale em 2015 e em 2016 | `ana/02`, seção 3.1 | decidido |
| Regra 6, modelo | GLM binomial | Igual, com a escolha das variáveis pelo AIC no treino (stepwise) e o sentido de cada efeito igual ao da comparação direta | `ana/05`, seção 4 | decidido |
| Como colaborar | "Cada um na sua pasta"; "marque `[x]` no TODO" | A estrutura final; sem o TODO | Seções 1 e 5 | proposto |
| Como rodar | pandas, numpy, scipy, matplotlib e statsmodels | Acrescenta: os notebooks importam `analise/funcoes.py`; rodar na ordem da seção 5 | — | proposto |

### 2.2 `README.md`

| Onde | Hoje diz | Passa a dizer | Status |
| --- | --- | --- | --- |
| Status | "Próximo marco: modelo decidido e resultados congelados na terça, 01/12" | Modelo congelado; a recomendação em uma frase; apresentação em 08/12 | proposto, depois da reunião |
| Onde está cada coisa | Linha do `TODO.md`; `analise/` com os notebooks 01 a 03 do grupo | Sem o TODO; `analise/` com a ordem de leitura da seção 5 e o `achados.md` | proposto |
| Como rodar | "pandas, numpy, scipy e matplotlib" | Acrescenta statsmodels, o `funcoes.py` e a ordem dos notebooks | proposto |

### 2.3 `projeto.md`

| Onde | Hoje diz | Passa a dizer | Fonte | Status |
| --- | --- | --- | --- | --- |
| Roteiro, slide 1 | "Taxa de cancelamento e impacto em receita" | A receita perdida: quartos que ficaram vazios. Abre com 2,7 milhões de euros (dois anos) e o peso da baixa temporada | `caio/12` | decidido em 05/12 |
| Roteiro, slide 2 | "Informações disponíveis **no momento da reserva**"; exemplo de uma reserva com mais de 180 dias | O que mais muda a probabilidade: origem da reserva, pedido especial e antecedência. A probabilidade é calculada na ligação de confirmação | `caio/11`; `ana/05` | decidido em 05/12 (momento da nota); **a decidir** (reserva de referência) |
| Roteiro, slide 3 | "Principais fatores, curva de ganho, regra simples" | A nota = probabilidade × valor (as reservas reais A e B de 2017). Com as mesmas ligações, a lista pela nota contra a só pela probabilidade e o acaso | `ana/07`, seções 5 e 7 | decidido |
| Roteiro, slide 4 | "Score no momento da reserva; depósito ou ligação para alto risco; piloto A/B de 3 meses" | Ligar toda semana pela nota; um piloto com um grupo sem ligação; a vaga como próximo passo | `ana/06`, seção 7; `ana/07`, seção 7 | **a decidir** (a vaga) |
| Roteiro, anexo | "Divisão temporal, matriz de confusão, justificativa do limiar (custo)" | Treino, validação e teste; AUC; o corte de 29,9% só como referência, sem custo; razões de chances; notas técnicas da base | `ana/05`, seções 5 e 7; `ana/07` | proposto; **a decidir** o número de anexos (seção 4) |
| Estrutura de pastas | A árvore com `analise/` numerada | A árvore final (seção 5) | — | proposto |
| Equipe | "Cada um na sua pasta (`analise/<nome>/`)… No fim, o grupo escolhe o que fica e apaga o resto" | A estrutura final, já escolhida | — | proposto |

### 2.4 Dicionário de dados

A coluna **"Uso proposto"** passa a se chamar **"No modelo"** e segue a versão final do `ana/05`, seção 9. A seção "Escopo proposto" passa a se chamar "Escopo".

| Variável | Hoje ("Uso proposto") | Passa a ("No modelo") | Fonte |
| --- | --- | --- | --- |
| `lead_time` | entra, em faixas: até 7, 8–30, 31–90, 91–180 e mais de 180 | entra: 0–8 / 9–25 / mais de 25 dias (referência) | `ana/05`, seção 9 |
| `arrival_date_month` | entra, em três temporadas | entra: alta (julho e agosto) × resto do ano. Ressalva na seção 3 | `ana/05`, seção 9 |
| `stays_*_nights` | testar, somadas | sai: não reduz o AIC com as outras variáveis | `ana/05`, seção 4 |
| `adults` | testar: sozinho × acompanhado | entra: sozinho | `ana/05`, seção 9 |
| `children` | testar: com × sem criança | entra: 2 ou mais crianças | `ana/05`, seção 9 |
| `babies` | sai: quase sempre zero | sai: o efeito no modelo contradiz a comparação direta | `ana/05`, seção 4 |
| `meal` | testar | sai: inverte entre 2015 e 2016 | `ana/02` |
| `market_segment` | entra, com "Outros" | entra: agência online (referência) / grupos / demais | `ana/05`, seção 9 |
| agência online × antecedência | testar | entra: agência online com até 8 dias | `ana/05`, seção 9 |
| `distribution_channel` | sai: repete o segmento | sai: repete tem agência | `ana/03` |
| `is_repeated_guest` | sai: repete reservas anteriores | sai: inverte entre 2015 e 2016 | `ana/02` |
| `previous_cancellations` | testar | sai: vazamento possível | `ana/02` |
| `reserved_room_type` | sai: fraca | sai: inverte entre 2015 e 2016 | `ana/02` |
| `agent` | sai por ora | sai: tem agência contradiz a comparação direta | `ana/05`, seção 4 |
| `company` | sai: quase toda vazia | entra: paga por empresa | `ana/05`, seção 9 |
| `days_in_waiting_list` | sai: fraca | sai: inverte entre 2015 e 2016 | `ana/02` |
| `customer_type` | entra | entra: cliente de grupo × demais | `ana/05`, seção 9 |
| `adr` | entra como número | sai: não é linear no logito e, em faixas, não reduz o AIC | `ana/02`; `ana/05`, seção 4 |
| `total_of_special_requests` | testar | entra: fez pedido. A nota é calculada alguns dias depois da reserva | `ana/05`, seção 9 |
| `faixa_noites` (derivada) | testar | sai, como as noites | `ana/05`, seção 4 |

- **Resumo da tabela:** "7 entram, 7 vão para teste…" passa a "11 variáveis entram no modelo, com 13 coeficientes" (`ana/05`, seção 4).
- **Qualidade dos dados, três itens novos:** o City antes do segundo semestre de 2015 parece incompleto (`caio/12`); as reservas não reembolsáveis (`caio/13`); a ressalva da temporada (seção 3).
- **Links:** os links para os notebooks 01 e 03 do grupo passam a apontar para os notebooks finais.

### 2.5 `TODO.md`: onde cada item aberto terminou

| Item do TODO | Onde terminou |
| --- | --- |
| Escopo | Só `No Deposit` (`ana/01`; `caio/13`) |
| Duplicadas | Mantidas como quartos de uma reserva, com a sensibilidade sem elas (`ana/05`, seção 8; `ana/07`, seção 6) |
| Variáveis em teste | Seleção pelo AIC (`ana/05`, seção 4) |
| Momento do score | Na ligação de confirmação, alguns dias depois da reserva (`ana/05`). Decidido em 05/12 |
| Faixas de antecedência | 0–8 / 9–25 / mais de 25 (`ana/02`, seção 3.1) |
| Limpeza | `ana/01` |
| Ação principal do slide 4 | A lista de ligação pela nota (`ana/06`, seção 7) |
| Premissa de custo | Sem custo: a receita perdida alcançada por ligação (`ana/07`, seção 5). **A decidir** o que vai para os slides (seção 4) |
| Quem fala em cada slide | **A decidir** na reunião |

### 2.6 Notebooks

| Notebook | Mudança | Status |
| --- | --- | --- |
| `ana/05`, seção 8 | Acrescentar a conferência da temporada sem o City de 2015 (seção 3) | proposto |
| `ana/06` | Tirar as duas citações a `caio/05` e `caio/09`, se eles saírem | **a decidir** |
| `caio/12` | Registrar que a base não aplica a limpeza do `ana/01`, e que isso não muda a perda possível (seção 3) | proposto |

## 3. Conferências feitas para esta proposta

As contas desta seção foram feitas fora dos notebooks. Por isso, não trazem números. Antes de qualquer número ir para os slides, a conta precisa entrar num notebook (regra 9 do `CLAUDE.md`).

- **O City antes do segundo semestre de 2015 parece incompleto.** Uma contagem independente das noites ocupadas confirma a hipótese do `caio/12`: julho, agosto, novembro e dezembro de 2015 ficam muito abaixo de 2016 no City; setembro e outubro, menos; o Resort fica estável. **Consequência:** os dois períodos de comparação do `ana/06` usam o City de 2015, um na estimativa da vaga e o outro na medida das listas. 2017 é a única comparação sem esse problema. A recomendação não muda, mas a leitura da vaga melhora: as derrotas dela vêm do período afetado.
- **O efeito da temporada alta vem só do City em 2015.** Com o modelo final ajustado sem o City de 2015, o efeito da temporada some. Nos mesmos meses de 2016, o sinal se inverte. O modelo está congelado, então isso entra como **limitação**. O exemplo "em julho ou agosto" (`ana/07`, seção 1) não deve ir para a fala.
- **Os métodos do `caio/12` e do `ana/06`/`ana/07` batem:** o rateio, a capacidade, a ocupação e o valor são iguais. A única diferença é a limpeza do `ana/01`, que o `caio/12` não aplica. Ela tira poucas reservas, nenhuma com perda, e não muda a perda possível.
- **Os períodos são diferentes de propósito:** os 2,7 milhões vão de setembro de 2015 a agosto de 2017, sem o City de set–dez 2015; as listas e a AUC são de janeiro a agosto de 2017. Os slides precisam dizer isso.

## 4. A apresentação

O `caio/rascunho_apresentacao.html` parte dos 4 slides do `ana/07`, seção 7, com estas diferenças:

| Ponto | `ana/07`, seção 7 | Rascunho do Caio | Status |
| --- | --- | --- | --- |
| Número de abertura | 481 mil € (2017) | 2,7 milhões € (dois anos) e a baixa temporada | decidido em 05/12: 2,7 milhões |
| Slide 2 | As reservas A e B | O que mais muda a probabilidade, a partir de uma reserva com o perfil médio (`caio/11`). A e B passam para o slide 3 | proposto; **a decidir** se a referência é a reserva média ou a mais comum |
| Ligações por semana | Cerca de 62 | Sem esse número: a capacidade da equipe é desconhecida. Aparecem as 2.226 ligações do ano, com 10% das reservas de cada semana | **a decidir** |
| Custo por ligação | Até 7,60 € no slide 4 | Sem custo: 169 mil € alcançados com 2.226 ligações, 76 € por ligação | **a decidir** |
| A vaga | Próximo capítulo, no slide 4 | Próximo passo, no slide 4, e um anexo com o ganho de 2017 | proposto |
| Anexos | 2 | 4: ficha técnica, retorno e vaga, matrizes de calor, notas da base (o projeto prevê 1 ou 2) | **a decidir** |
| Vocabulário | Perda possível | Receita perdida; probabilidade para o que o modelo estima; taxa de cancelamento para o que aconteceu | proposto |

## 5. Reorganização, depois de 08/12

**Proposta:** uma pasta só, `analise/`, com o autor no cabeçalho de cada notebook. As pastas `ana/` e `caio/` deixam de existir. É o fechamento do repositório como portfólio e não muda a apresentação. Por isso fica para depois da entrega.

| Novo | Hoje | Conteúdo |
| --- | --- | --- |
| `01_escopo_e_limpeza` | `ana/01_exploratoria` | Escopo, limpeza e vazamento |
| `02_reservas_nao_reembolsaveis` | `caio/13_reservas_nao_reembolsaveis` | Por que só as reservas sem depósito |
| `03_onde_esta_a_perda` | `caio/12_safras_de_reserva` | O tamanho do problema, a temporada e o City em 2015 |
| `04_variaveis` | `ana/02_variaveis` | A forma das variáveis |
| `05_variaveis_em_conjunto` | `ana/03_variaveis_em_conjunto` | Multicolinearidade |
| `06_qualidade_teste` | `ana/04_qualidade_teste` | O teste (2017) é comparável? |
| `07_modelo` | `ana/05_modelo` | O modelo |
| `08_parcelas_por_reserva` | `caio/11_parcelas_por_reserva` | O que mais muda a probabilidade de cada reserva |
| `09_prioridade` | `ana/06_prioridade` | A lista pela nota e a vaga |
| `10_avaliacao_final` | `ana/07_avaliacao_final` | 2017 e a história dos slides |

**Passos:**

1. Mover e renumerar os arquivos (`git mv`).
2. Trocar o caminho da base em todos os notebooks: de `../../dados/` para `../dados/`.
3. Atualizar as referências entre notebooks (cerca de 200, no texto, no código, no `funcoes.py` e no `achados.md`) por script, com revisão do diff.
4. Rodar todos os notebooks do começo ao fim, para que as saídas batam com o código.
5. Atualizar o `CLAUDE.md`, o `README.md` e o `projeto.md` com a estrutura final.

## 6. Pauta da reunião

Já decidido em 05/12, fora da pauta: a regressão da Ana, a nota na ligação de confirmação, a validação por sorteio e a abertura com 2,7 milhões.

1. **O critério do slide 4:** risco × valor ou risco × valor × vaga pela ocupação já reservada, sem o mês.
   - **Risco × valor (a proposta):** foi escolhido antes de 2017 e ficou muito à frente da lista dos mais arriscados nos três períodos (`ana/06`, seção 5; `ana/07`, seção 5). A vaga entra no slide 4 como próximo passo.
   - **Com a vaga:** é a forma mais forte da vaga (nunca perde e ganha 6,55 pontos em 2017, `ana/07`, seção 5), mas seria escolhida depois de ver 2017. O piloto passaria a ser o único teste.
2. **A regra 3 do `CLAUDE.md`:** aprovar o texto novo, que descreve a validação sorteada já feita (`ana/02`, seção 1).
3. **A referência do slide 2:** a reserva com o perfil médio ou a reserva mais comum.
4. **Os números do rascunho:** as ligações, o retorno por ligação e o número de anexos (seção 4).
5. **A composição:** saem os notebooks 01 a 03 do grupo e os `caio/05` e `09`?
6. **A reorganização** depois de 08/12, com pasta única.
7. **O `achados.md` final:** quem escreve.
8. **Quem fala em cada slide.**
