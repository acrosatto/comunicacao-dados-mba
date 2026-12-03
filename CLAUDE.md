# CLAUDE.md

Contexto para agentes que trabalham neste repositório.

## O projeto

Apresentação dos resultados de uma regressão logística que apoia uma decisão de negócio, para um público misto: uma pessoa técnica e uma sem conhecimento da técnica. Grupo: Ana, Caio e Paulo. Apresentação na terça, 08/12/2026.

- **Base:** Hotel Booking Demand, escolhida no kickoff (26/11). Cada linha é uma reserva de um de dois hotéis em Portugal, com chegadas de julho de 2015 a agosto de 2017.
- **Y:** `is_canceled` (1 = cancelada, incluindo no-show). 37% na base toda.
- **Decisão em discussão:** em quais reservas pedir depósito, ligar para confirmar ou aceitar overbooking.
- **Público:** Diretoria de Receita (não técnica) e analista de BI (técnico).
- **Formato:** até 8 minutos; até 4 slides principais e 1 ou 2 de anexo técnico. Roteiro: contexto e decisão → como a análise funciona → evidências e interpretação → recomendação e próximos passos. A recomendação precisa ser clara.

O `projeto.md` é a referência para enunciado, motivos da escolha da base, roteiro dos slides, forma de trabalho, cronograma e formato da apresentação. Se uma tarefa contradisser o `projeto.md`, avise quem pediu antes de seguir.

## Onde está cada coisa

| Caminho | Conteúdo |
| --- | --- |
| `projeto.md` | Enunciado, base escolhida e motivos, roteiro dos slides, forma de trabalho, cronograma e modelo da apresentação |
| `TODO.md` | Tarefas e decisões em aberto até a apresentação. Confira antes de começar uma tarefa |
| `dados/hotel_bookings.csv` | Base original. Não editar: toda transformação fica nos notebooks |
| `dados/dicionario_hotel_bookings.md` | Dicionário de dados: tipo, quando se sabe e uso proposto de cada variável |
| `analise/01_avaliacao_variaveis_hotel.ipynb` | Avaliação das variáveis: vazamento, escopo, linearidade no logito e V de Cramér |
| `analise/02_exploracao_hotel.ipynb` | Exploração do problema: tamanho, quando os cancelamentos acontecem, onde se concentram, mudança em 2017 e regras simples que o modelo precisa vencer |
| `analise/03_relacoes_entre_variaveis.ipynb` | Variáveis derivadas, força de cada candidata, relações entre as explicativas, confusão e interação, teste do pedido especial, decomposição da alta de 2017 e VIF |
| `apresentacao/` | A apresentação, num único arquivo HTML |
| `apresentacao_html/para_quem_vale_ligar.html` | Modelo de referência da apresentação (estrutura, bloco JSON, gráficos em SVG e notas). Só consulta: não editar |

## Regras da análise

1. **Sem vazamento.** O modelo é usado quando a reserva entra, então só pode usar o que o hotel sabe nessa hora. Estão fora: `reservation_status`, `reservation_status_date`, `assigned_room_type`, `booking_changes`, `required_car_parking_spaces` e `country`. Antes de usar qualquer variável, confira a coluna "Quando se sabe" do dicionário.
2. **Escopo proposto:** só as reservas com `deposit_type = No Deposit` (104.641 reservas, 28,4% de cancelamento). Ainda precisa ser validado pelo grupo: confirme antes de assumir. O motivo está no dicionário, na seção "Escopo proposto".
3. **Validação temporal:** treino com as chegadas de 2015 e 2016, teste com as de 2017 (janeiro a agosto). Não use divisão aleatória. `arrival_date_year` não entra como variável.
4. **Numéricas:** só entram como número se forem lineares no logito (gráfico do logito por decis). Se não forem, viram faixas. `lead_time` entra em faixas.
5. **Categóricas:** a referência de cada variável é a categoria mais frequente (ou a mais natural para o negócio), e as categorias pequenas são juntadas antes de criar as dummies. Variável derivada que depende de outras linhas (por exemplo, uma mediana de preço) é calculada só com os dados de treino.
6. **Modelo:** regressão logística (`statsmodels`, `GLM` com família binomial). A saída usada no negócio é a probabilidade de cancelamento de cada reserva. Razões de chances ($e^b$) e métricas ficam no anexo técnico.
7. **Dicionário atualizado:** ao incluir, tirar ou transformar uma variável, atualize a coluna "Uso proposto" do dicionário no mesmo commit.
8. **Congelamento:** depois que o grupo escolher o modelo final, ele não muda; só texto e visual. A apresentação fica pronta até terça, 08/12.
9. **Números verificáveis:** todo número de slide, fala ou texto sai de uma saída real de um notebook. Não invente nem estime de cabeça. Enquanto a análise não tiver rodado, use `__`.

## Como rodar

Jupyter, pelo Anaconda. Os notebooks ficam em `analise/`, numerados na ordem de leitura (`01_`, `02_`...), e leem a base de `../dados/hotel_bookings.csv`. Usam pandas, numpy, scipy e matplotlib; o modelo usa statsmodels. Antes de commitar um notebook, rode-o do começo ao fim, para que as saídas salvas batam com o código.

## Como colaborar

- Os três trabalham em todas as etapas, cada um na sua pasta (`analise/<nome>/`), direto na `main`.
- Antes de começar, `git pull`; depois do commit, `git pull` de novo e `git push`.
- Arquivos de todos (`CLAUDE.md`, `projeto.md`, `TODO.md` e o dicionário de dados) só mudam depois de combinar com o grupo.
- No fim, o grupo escolhe o que fica e apaga o resto.
- Commits em português, dizendo o que mudou.
- Dúvidas e decisões em aberto viram *issues*.
- Ao concluir uma tarefa do `TODO.md`, marque `[x]` no mesmo commit.

## Como escrever

- Português do Brasil, frases curtas e voz ativa.
- Escreva só o que o projeto precisa. Não registre de onde veio uma ideia, uma regra ou um texto; justifique pelo negócio ou pelos dados.
- **Slides para público misto:** fale em probabilidade ("esta reserva tem 70% de chance de cancelar"), não em log-odds ou coeficientes. Métricas como AUC, precisão e recall ficam no anexo técnico.
- **Um slide, uma mensagem:** o título diz a conclusão ("Reservas feitas com meses de antecedência concentram os cancelamentos"), não o assunto ("Antecedência").
- **Limitações à vista:** dois hotéis em Portugal, de 2015 a 2017, antes da pandemia; o modelo mostra associação, não causa.

## Apresentação

- Um único arquivo HTML em `apresentacao/`, sem framework, no modelo descrito na seção 5 do `projeto.md` e exemplificado em `apresentacao_html/para_quem_vale_ligar.html`: cada slide num `<section class="slide">`, números num bloco JSON embutido, gráficos em SVG lendo desse bloco e notas com `data-who` e `data-time` em todos os slides.
- Depois que o modelo final for escolhido, qualquer ajuste de número é feito só no bloco JSON.
