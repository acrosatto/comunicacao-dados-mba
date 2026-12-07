# CLAUDE.md

Contexto para agentes que trabalham neste repositório.

## O projeto

Apresentação dos resultados de uma regressão logística que apoia uma decisão de negócio, para um público misto: uma pessoa técnica e uma sem conhecimento da técnica. Grupo: Ana, Caio e Paulo. Apresentação na terça, 08/12/2026.

- **Base:** Hotel Booking Demand, escolhida no kickoff (26/11). Cada linha é uma reserva num de dois hotéis em Portugal, com chegadas de julho de 2015 a agosto de 2017. Linhas idênticas são, provavelmente, quartos da mesma reserva (`01`, seção 4.2).
- **Y:** `is_canceled` (1 = cancelada, incluindo no-show).
- **Decisão:** para quais reservas a equipe liga primeiro, para confirmar a viagem ou oferecer uma reserva com garantia. A lista é ordenada pela prioridade = probabilidade de cancelar × valor da reserva.
- **Público:** Diretoria de Receita (não técnica) e analista de BI (técnico).
- **Formato:** até 8 minutos; até 4 slides principais e 1 ou 2 de anexo técnico. Roteiro: contexto e decisão → como a análise funciona → evidências e interpretação → recomendação e próximos passos. A recomendação precisa ser clara.

O `projeto.md` é a referência para enunciado, motivos da escolha da base, roteiro dos slides, cronograma e formato da apresentação. O `README.md` resume como a análise foi feita. Se uma tarefa contradisser um dos dois, avise quem pediu antes de seguir.

## Onde está cada coisa

| Caminho | Conteúdo |
| --- | --- |
| `projeto.md` | Enunciado, base escolhida e motivos, roteiro dos slides, cronograma e modelo da apresentação |
| `dados/hotel_bookings.csv` | Base original. Não editar: toda transformação fica nos notebooks |
| `dados/dicionario_hotel_bookings.md` | Dicionário de dados final: tipo, quando se sabe e uso no modelo de cada variável |
| `analise/01_escopo_e_limpeza.ipynb` | A base, a qualidade dos dados, o vazamento e o escopo |
| `analise/02_reservas_nao_reembolsaveis.ipynb` | Por que o escopo deixa de fora as reservas não reembolsáveis |
| `analise/03_variaveis.ipynb` | Treino, validação e teste; a forma de cada variável (faixas e grupos) |
| `analise/04_variaveis_em_conjunto.ipynb` | Relações entre as explicativas e multicolinearidade |
| `analise/05_qualidade_teste.ipynb` | Os dados de 2017, sem olhar o cancelamento |
| `analise/06_modelo.ipynb` | Seleção das variáveis, o modelo final, calibração, régua, ponto de corte e sensibilidade |
| `analise/07_parcelas_por_reserva.ipynb` | Quanto cada variável muda a probabilidade de uma reserva |
| `analise/08_prioridade.ipynb` | A perda possível, a chance de sobrar vaga e a escolha do critério da lista, só com 2015 e 2016 |
| `analise/09_avaliacao_final.ipynb` | A avaliação em 2017, feita uma vez, e o que 2017 confirma e o que não confirma |
| `analise/10_onde_esta_a_perda.ipynb` | O tamanho da perda em dois anos, a temporada e os dados do City em 2015 |
| `analise/11_ligacao_e_diaria.ipynb` | A receita perdida que cada ligação alcança em 2017, ao lado da diária dos quartos |
| `analise/12_plano_set_dez.ipynb` | O plano de setembro a dezembro de 2017, com a premissa de que esses meses repetem 2016 |
| `analise/funcoes.py` | Funções usadas pelos notebooks |
| `apresentacao/apresentacao_4_slides.html` | A apresentação, num único arquivo HTML |
| `apresentacao/roteiro_4_slides.html` | O roteiro da fala, com os tempos |


## Como rodar

Jupyter, pelo Anaconda, ou VS Code. Os notebooks ficam em `analise/`, numerados na ordem de leitura (`01_` a `12_`), leem a base de `../dados/hotel_bookings.csv` e importam o `funcoes.py` da mesma pasta. As bibliotecas estão no `requirements.txt`.

## Como colaborar

- Antes de começar, `git pull`; depois do commit, `git pull` de novo e `git push`.
- Arquivos de todos (`CLAUDE.md`, `projeto.md`, `README.md` e o dicionário de dados) só mudam depois de combinar com o grupo.
- Commits em português, dizendo o que mudou.

## Como escrever

- Português do Brasil, frases curtas e voz ativa.
- Escreva só o que o projeto precisa. Não registre de onde veio uma ideia, uma regra ou um texto; justifique pelo negócio ou pelos dados.
- **Slides para público misto:** fale em probabilidade ("esta reserva tem 70% de chance de cancelar"), não em log-odds ou coeficientes. Métricas como AUC, precisão e recall ficam no anexo técnico.
- **Um slide, uma mensagem:** o título diz a conclusão ("Ponderar a probabilidade pelo valor alcança mais que o dobro da receita perdida que a probabilidade sozinha"), não o assunto ("Evidências").
- **Vocabulário:** receita perdida (não perda nem prejuízo); prioridade para probabilidade × valor (não nota); probabilidade para o que o modelo estima; taxa de cancelamento para o que aconteceu.
- **Limitações à vista:** dois hotéis em Portugal, de 2015 a 2017, antes da pandemia; o modelo mostra associação, não causa; a base não registra ligações, então alcançar uma reserva não é evitar o cancelamento.

## Apresentação

- Um único arquivo HTML em `apresentacao/`, sem framework, no modelo descrito na seção 5 do `projeto.md`: cada slide num `<section class="slide">`, números num bloco JSON embutido, gráficos em SVG lendo desse bloco e notas com `data-who` e `data-time` em todos os slides.
- Qualquer ajuste de número é feito só no bloco JSON.
