# Mudanças deste branch

**Arquivo provisório.** Este branch mostra como o repositório fica na entrega. Este arquivo explica o que saiu e o que mudou em relação à `main`, para o grupo conferir. Ele sai antes do merge. Tudo o que saiu continua na `main` e no histórico do git.

## 1. Como o repositório fica

```
comunicacao/
├── README.md                # o projeto e como a análise foi feita
├── CLAUDE.md                # contexto para agentes de IA
├── projeto.md               # enunciado, roteiro, cronograma e modelo da apresentação
├── requirements.txt         # bibliotecas dos notebooks
├── dados/                   # base original e dicionário de dados final
├── analise/                 # notebooks 01 a 11, na ordem de leitura, e funcoes.py
└── apresentacao/            # apresentacao.html e apresentacao_4_slides.html
```

A apresentação é o rascunho do Caio na versão de 12 slides (`analise/caio/rascunho_apresentacao.html`, de 05/12), movido para `apresentacao/`.

Ao lado dela, `apresentacao/apresentacao_4_slides.html` é uma proposta no limite do enunciado: capa, 4 slides e 2 anexos, com 7:15 de fala. A tecla `N` mostra as notas, e a `R`, o roteiro completo com os tempos. O grupo escolhe qual das duas fica.

## 2. O que saiu

**Caio, confira se algo importante ficou de fora.**

| Arquivo ou pasta | Por que saiu |
| --- | --- |
| `TODO.md` | Os itens foram resolvidos (seção 5) |
| `analise/01_avaliacao_variaveis_hotel`, `02_exploracao_hotel` e `03_relacoes_entre_variaveis` | Refeitos pelos notebooks `01`, `03` e `04` |
| `analise/ana/achados.md` e `analise/caio/achados.md` | Resumos para a reunião de 05/12. As decisões estão nos notebooks, no README e no dicionário. O item 8 do Caio (76 € por ligação × diária) está no `11_ligacao_e_diaria` |
| `analise/caio/04` a `09` | Explorações anteriores (alta de 2017, receita em risco, hipóteses, revenda, baseline, risco e ocupação). O método da perda possível está no `08_prioridade` |
| `analise/caio/10_da_probabilidade_a_prioridade` | Regressão exploratória; o modelo final é o do `06_modelo`, como decidido em 05/12 |
| `analise/caio/da_probabilidade_a_prioridade.html` e `decomposicao_passo_a_passo.html` | Páginas dos notebooks 10 e 04 do Caio |
| `analise/caio/12_safras_de_reserva.png` e `12_temporada.png` | O notebook `10_onde_esta_a_perda` gera as mesmas figuras |
| `analise/caio/apoio/` | Scripts que montam os notebooks e capturam os slides. Não são necessários para ler nem rodar a análise |
| `apresentacao_html/para_quem_vale_ligar.html` | Modelo de referência. O link para o original está no `projeto.md`, seção 5 |

## 3. Notebooks

Uma pasta só, `analise/`, na ordem da análise. Cada notebook só usa o que veio antes, e os resultados de 2017 aparecem a partir do `09`.

| Novo | Antes |
| --- | --- |
| `01_escopo_e_limpeza` | `ana/01_exploratoria` |
| `02_reservas_nao_reembolsaveis` | `caio/13_reservas_nao_reembolsaveis` |
| `03_variaveis` | `ana/02_variaveis` |
| `04_variaveis_em_conjunto` | `ana/03_variaveis_em_conjunto` |
| `05_qualidade_teste` | `ana/04_qualidade_teste` |
| `06_modelo` | `ana/05_modelo` |
| `07_parcelas_por_reserva` | `caio/11_parcelas_por_reserva` |
| `08_prioridade` | `ana/06_prioridade` |
| `09_avaliacao_final` | `ana/07_avaliacao_final` |
| `10_onde_esta_a_perda` | `caio/12_safras_de_reserva` |
| `11_ligacao_e_diaria` | `caio/14_ligacao_e_diaria` |

O que mudou dentro deles (só texto e caminhos; nenhum cálculo):

- **Rodados de novo, do `01` ao `11`, com a numeração final:** nenhum número mudou; só os rótulos que mostravam a numeração antiga (por exemplo, "o corte do 05" passou a "o corte do 06").
- **Caminho da base:** `../../dados/` passou a `../dados/`. O `funcoes.py` é importado da mesma pasta.
- **Referências entre notebooks:** todas trocadas pela numeração nova e conferidas (o notebook citado existe, e a seção citada é a certa).
- **Quatro referências que já estavam erradas:** a sensibilidade do modelo é a seção 8 do `06` (não a 9); o corte de 29,9% é da seção 7 do `06` (não da 1); e duas citações a "Decisões para o grupo" do `01`, seção que não existe mais.
- **Citações a notebooks que saíram:** reescritas sem a citação (a régua no `06`, a decomposição no `07`, o método da perda no `08` e no `10`).
- **Título do `02`:** sem o número antigo ("13."); o do `11` também ("14.").
- **Sem número de slide no `10` e no `11`:** "o slide 7" passou a "a apresentação", e "a base do slide 1" passou a "sem o City de setembro a dezembro de 2015", porque a numeração dos slides ainda pode mudar.
- **Aviso no gráfico do `07`:** o eixo de probabilidade no topo fazia o Python avisar de uma divisão por zero nas bordas. A conta agora limita a probabilidade entre 0 e 1 antes do log; o gráfico ficou igual.
- **O roteiro dos slides saiu do `09`:** a seção 7 fica com o que 2017 mostra (os números, as duas reservas reais e o que 2017 confirma e o que não confirma). O roteiro é da apresentação; as limitações e os próximos passos foram para o README.

## 4. Arquivos do grupo

- **"Nota" passou a "prioridade"** (probabilidade × valor), como decidido em 05/12, no `CLAUDE.md` (também no vocabulário), no README e no dicionário.
- **`CLAUDE.md`:** a decisão como ficou (ligar pela prioridade = probabilidade × valor); os 11 notebooks; sem TODO, sem pastas por pessoa e sem as regras da análise, que viraram a seção "Como a análise foi feita" do README.
- **`README.md`:** a pergunta e a resposta; a apresentação em primeiro lugar; "Como a análise foi feita", com o notebook de cada etapa; as seções "Limitações" (com onde conferir cada uma) e "Próximos passos", que antes ficavam no fim do `09`. Saíram Status e Datas, que diziam "congelados em 01/12".
- **`projeto.md`:** congelamento em 05/12; a estrutura de pastas final; as referências às regras da análise apontam para o README; saiu a frase sobre pastas por pessoa.
- **Dicionário de dados:** é o dicionário final, no mesmo estilo, com os dados dos notebooks `01`, `03` e `06`: "Uso proposto" virou "No modelo" (forma final ou motivo da saída), entrou a razão de chances, e saíram as tabelas cujos números vinham dos notebooks que saíram.

## 5. Onde terminou cada item do TODO

| Item | Como terminou |
| --- | --- |
| Escopo | Só as reservas sem depósito (`01`, seção 5.2; `02`) |
| Duplicadas | Ficam, como quartos de uma reserva; o modelo é conferido sem elas (`06`, seção 8; `09`, seção 6) |
| Variáveis em teste | Escolhidas pelo AIC (`06`, seção 4): pedido especial, sozinho, 2 ou mais crianças e a interação agência online × antecedência entram; noites e refeição saem; já cancelou sai por vazamento possível (`03`) |
| Momento do score | Na ligação de confirmação, alguns dias depois da reserva (decidido em 05/12) |
| Faixas de antecedência | 0–8 / 9–25 / mais de 25 dias (`03`, seção 3.1) |
| Limpeza | Saem as reservas sem hóspede e as com zero noites (`01`, seção 4) |
| Ação recomendada | Ligar pela prioridade, da maior para a menor (`08`, seção 7). Critério fechado: risco × valor. A vaga é próximo passo: em 2015 e 2016, nenhuma forma da vaga ganhou 2 pontos nos dois períodos de comparação; o ganho só aparece em 2017 (`09`, seção 5) |
| Premissa de custo | Sem custo: o corte do `06` fica só como referência, e o slide mostra a receita perdida alcançada por ligação (`09`, seção 5) |
| Quem fala em cada slide | Nos 8 slides principais: Paulo (1 e 2), Ana (3 e 4) e Caio (5 a 8). Nos anexos, em aberto |

## 6. Falta antes do merge

- [ ] **Roteiro dos slides** no `projeto.md` (seção 2): ainda é o roteiro original. Atualizar quando os slides fecharem.
- [ ] **Número de slides:** a apresentação tem 8 principais e 4 anexos; o enunciado pede até 4 principais e 1 ou 2 anexos. O grupo prefere mais slides com menos tempo cada: confirmar com o professor.
- [ ] **Quem responde aos anexos** (`data-who` com `__` nas notas dos anexos).
- [ ] Apagar este arquivo.
