# Monta e executa analise/caio/14_ligacao_e_diaria.ipynb (rodar a partir da raiz do repositório)
# Uso: .venv/Scripts/python analise/caio/apoio/nb14.py [leitura.md]
import sys
import nbformat as nbf
from nbclient import NotebookClient

md, code = nbf.v4.new_markdown_cell, nbf.v4.new_code_cell
cells = [
md("# 14. A ligação e a diária\n\n"
   "O slide 7 diz quanto de receita perdida cada ligação teria alcançado em 2017: 76 €, do `07_avaliacao_final` da Ana (seção 5). "
   "Este notebook refaz essa conta e põe o valor ao lado da diária dos quartos do mesmo período, uma régua que a Diretoria conhece.\n\n"
   "- **Mesmas contas do 07:** o modelo final (11 variáveis, reajustado nas chegadas de 2015 e 2016), a receita perdida (perda possível) "
   "por rateio, com a capacidade de 2016, e o período de medida: reservas feitas e com chegada de janeiro a agosto de 2017.\n"
   "- **A lista:** em cada semana, 10% das reservas, as de maior prioridade (probabilidade × valor). Os quartos de uma reserva são uma ligação.\n"
   "- **A diária:** `adr`, a diária média de cada quarto reservado (soma das diárias ÷ noites)."),
code("import sys\n\nimport numpy as np\nimport pandas as pd\n\n"
     "sys.path.append('..')   # o módulo de funções do projeto fica em analise/\n"
     "from funcoes import (preparar_base, separar_amostras, grupo_de_reserva, montar_variaveis, ajustar_logistica,\n"
     "                     noites_por_reserva, capacidade, perda_possivel, pesos_da_lista)\n\n"
     "# as mesmas peças do 07_avaliacao_final (seções 1 e 5)\n"
     "hotel = pd.read_csv('../../dados/hotel_bookings.csv')\n"
     "grupo = grupo_de_reserva(hotel)\n"
     "noites = noites_por_reserva(hotel)\n"
     "base, _ = preparar_base(hotel)\n"
     "dados = montar_variaveis(base)\n"
     "chegada = pd.to_datetime(base['arrival_date_year'].astype(str) + '-' + base['arrival_date_month'] + '-'\n"
     "                         + base['arrival_date_day_of_month'].astype(str), format='%Y-%B-%d')\n"
     "feita = chegada - pd.to_timedelta(base['lead_time'], unit='D')\n"
     "dados = dados.assign(chegada=chegada, feita=feita, semana=feita.dt.to_period('W-SUN').dt.start_time,\n"
     "                     grupo=grupo.loc[base.index], valor=base['adr'] * base['noites'], diaria=base['adr'],\n"
     "                     hotel_nome=base['hotel'], amostra=separar_amostras(hotel, base))\n\n"
     "FINAIS = ['antecedencia', 'segmento3', 'pedido_especial', 'online_ate8', 'paga_empresa', 'temporada', 'hotel',\n"
     "          'ja_veio', 'sozinho', 'duas_criancas', 'tipo_cliente']\n"
     "modelo = ajustar_logistica('is_canceled ~ ' + ' + '.join(FINAIS), dados[dados['amostra'] != 'teste'])\n\n"
     "JANELA = {'estimativa': ('2016-01-01', '2016-12-31'), 'medida': ('2017-01-01', '2017-08-31')}\n"
     "cap = capacidade(noites, *JANELA['estimativa'])\n"
     "teste = dados[dados['amostra'] == 'teste']\n"
     "q = teste[teste['chegada'].between(*JANELA['medida']) & teste['feita'].between(*JANELA['medida'])].copy()\n"
     "q['perda'] = perda_possivel(noites, cap, *JANELA['medida']).reindex(q.index).fillna(0)\n"
     "q['p'] = modelo.predict(q)\n\n"
     "# a reserva: soma o valor e a perda dos seus quartos; entra na lista pela prioridade, 10% por semana\n"
     "reservas = q.groupby('grupo').agg(semana=('semana', 'first'), valor=('valor', 'sum'), perda=('perda', 'sum'),\n"
     "                                  quartos=('valor', 'size'), p=('p', 'first'))\n"
     "reservas['peso'] = pesos_da_lista(reservas['semana'], reservas['p'] * reservas['valor'], 0.10)\n"
     "print('Capacidade:', cap)"),
md("## 1. A conta do slide 7, refeita\n\nDeve repetir o 07 (seção 5): 2.226 ligações, 169.265 € alcançados de 481.519 €, 76,04 € por ligação."),
code("LIGACOES = reservas['peso'].sum()\n"
     "ALCANCADA = (reservas['peso'] * reservas['perda']).sum()\n"
     "POR_LIGACAO = ALCANCADA / LIGACOES\n"
     "SEMANAS = reservas['semana'].nunique()\n"
     "pd.Series({'reservas no período': len(reservas), 'semanas': SEMANAS, 'ligações (10% por semana)': LIGACOES,\n"
     "           'ligações por semana': LIGACOES / SEMANAS, 'receita perdida do período (€)': reservas['perda'].sum(),\n"
     "           'receita perdida nas reservas da lista (€)': ALCANCADA,\n"
     "           'parte alcançada': ALCANCADA / reservas['perda'].sum(), 'por ligação (€)': POR_LIGACAO,\n"
     "           'reservas com peso fracionário (empate no corte)': int(((reservas['peso'] > 0) & (reservas['peso'] < 1)).sum())}\n"
     "          ).rename('2017').to_frame().round(2)"),
md("## 2. As reservas da lista: quantas cancelaram e quanto ficou vazio\n\n"
   "A média de 76 € junta reservas que vieram (receita perdida zero), canceladas cujo quarto foi revendido (zero ou quase) "
   "e canceladas cujo quarto ficou vazio."),
code("lista = reservas[reservas['peso'] == 1]\n"
     "canc = q.groupby('grupo')['is_canceled'].max().reindex(lista.index)\n"
     "pd.Series({'reservas inteiras na lista': len(lista),\n"
     "           'parte que cancelou': canc.mean(),\n"
     "           'parte com receita perdida acima de zero': (lista['perda'] > 0).mean(),\n"
     "           'receita perdida média nas que têm perda (€)': lista.loc[lista['perda'] > 0, 'perda'].mean(),\n"
     "           'valor mediano das canceladas da lista (€)': lista.loc[canc == 1, 'valor'].median(),\n"
     "           'valor mediano da reserva na lista (€)': lista['valor'].median(),\n"
     "           'valor mediano de todas as reservas (€)': reservas['valor'].median()}).rename('2017').to_frame().round(3)"),
md("## 3. A diária dos quartos do mesmo período\n\n"
   "Cada quarto reservado conta uma vez. A caixa do boxplot vai do 1º ao 3º quartil (a metade do meio); as hastes, do percentil 5 ao 95. "
   "Também vão o mínimo, o máximo e as hastes de Tukey (1,5 × a altura da caixa), para comparação. "
   "`abaixo_do_valor_por_ligacao` é a parte dos quartos com diária menor que o valor por ligação da seção 1."),
code("na_lista = q['grupo'].map(reservas['peso']) == 1\n\n"
     "def resumo(s):\n"
     "    q1, q3 = s.quantile([0.25, 0.75])\n"
     "    iqr = q3 - q1\n"
     "    return pd.Series({'quartos': len(s), 'minimo': s.min(), 'p05': s.quantile(0.05), 'q1': q1, 'mediana': s.median(),\n"
     "                      'media': s.mean(), 'q3': q3, 'p95': s.quantile(0.95), 'maximo': s.max(),\n"
     "                      'haste_inf_tukey': s[s >= q1 - 1.5 * iqr].min(), 'haste_sup_tukey': s[s <= q3 + 1.5 * iqr].max(),\n"
     "                      'abaixo_do_valor_por_ligacao': (s < POR_LIGACAO).mean()})\n\n"
     "DIARIA = pd.DataFrame({'todos os quartos': resumo(q['diaria']),\n"
     "                       'quartos das reservas da lista': resumo(q.loc[na_lista, 'diaria']),\n"
     "                       'City Hotel': resumo(q.loc[q['hotel_nome'] == 'City Hotel', 'diaria']),\n"
     "                       'Resort Hotel': resumo(q.loc[q['hotel_nome'] == 'Resort Hotel', 'diaria'])})\n"
     "DIARIA.round(3)"),
md("## 4. A diária por mês de chegada\n\nMediana e quartis da diária em cada mês do período, para ver quanto a alta temporada puxa a distribuição."),
code("MESES = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August']\n"
     "(q.assign(mes=base.loc[q.index, 'arrival_date_month'])\n"
     " .groupby('mes')['diaria'].describe(percentiles=[0.25, 0.5, 0.75])\n"
     " .reindex(MESES)[['count', '25%', '50%', '75%']].round(1))"),
]
if len(sys.argv) > 1:
    cells.append(md(open(sys.argv[1], encoding='utf-8').read()))
nb = nbf.v4.new_notebook(cells=cells)
nb.metadata['kernelspec'] = {'name': 'python3', 'display_name': 'Python 3', 'language': 'python'}
NotebookClient(nb, timeout=600, resources={'metadata': {'path': 'analise/caio'}}).execute()
nbf.write(nb, 'analise/caio/14_ligacao_e_diaria.ipynb')
for cell in nb.cells:
    for o in cell.get('outputs', []):
        print(o.get('text') or o.get('data', {}).get('text/plain', ''))
