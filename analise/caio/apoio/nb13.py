# Monta e executa analise/caio/13_reservas_nao_reembolsaveis.ipynb (rodar a partir de .wt/)
import nbformat as nbf
from nbclient import NotebookClient
md, code = nbf.v4.new_markdown_cell, nbf.v4.new_code_cell
cells = [
md("# 13. Reservas não reembolsáveis\n\nPerfil das reservas com `deposit_type = Non Refund`, base da nota técnica do anexo. "
   "Objetivo: mostrar por que ficam fora do escopo. Ler 'linhas idênticas' e 'blocos' como hipótese: a base não diz se são quartos de um mesmo grupo."),
code("import pandas as pd\nh = pd.read_csv('../../dados/hotel_bookings.csv')\nh['NR'] = h.deposit_type == 'Non Refund'\nnr = h[h.NR]\nh.groupby('deposit_type').is_canceled.agg(['size', 'mean']).round(3)"),
md("## Perfil por variável\n\nParte de cada categoria dentro das não reembolsáveis, taxa de cancelamento nelas e parte da categoria na base toda."),
code("def perfil(col, top=8):\n    return pd.DataFrame({'nr_reservas': nr[col].value_counts(), 'nr_parte': nr[col].value_counts(normalize=True),\n        'nr_cancel': nr.groupby(col).is_canceled.mean(), 'parte_no_total': h[col].value_counts(normalize=True)}\n        ).sort_values('nr_reservas', ascending=False).head(top).round(3)\nfor c in ['hotel', 'market_segment', 'distribution_channel', 'customer_type', 'agent', 'arrival_date_year', 'total_of_special_requests']:\n    print(); print(c); print(perfil(c).to_string())"),
md("## Antecedência, preço e linhas idênticas"),
code("print('lead_time mediano  NR:', nr.lead_time.median(), '| resto:', h[~h.NR].lead_time.median())\n"
     "print('adr mediano       NR:', nr.adr.median(), '| resto:', h[~h.NR].adr.median())\n"
     "print('linhas que são cópia idêntica de outra  NR:', round(nr.duplicated(keep=False).mean(), 3), '| resto:', round(h[~h.NR].duplicated(keep=False).mean(), 3))\n"
     "g = nr.groupby(['arrival_date_year', 'arrival_date_month', 'arrival_date_day_of_month', 'hotel', 'agent', 'lead_time']).size()\n"
     "print('NR em grupos de 10+ linhas (mesma chegada, hotel, agente e antecedência):', round(g[g >= 10].sum() / len(nr), 3))\n"
     "print('NR não canceladas:', (nr.is_canceled == 0).sum())"),
md("## Quando foram canceladas\n\n`reservation_status_date` só é usada aqui para descrever a base, nunca no modelo."),
code("c = nr[nr.is_canceled == 1]\nchegada = pd.to_datetime(c.arrival_date_year.astype(str) + '-' + c.arrival_date_month + '-' + c.arrival_date_day_of_month.astype(str), format='%Y-%B-%d')\n"
     "print('dias entre cancelamento e chegada (mediana):', (chegada - pd.to_datetime(c.reservation_status_date)).dt.days.median())"),
]
nb = nbf.v4.new_notebook(cells=cells)
nb.metadata['kernelspec'] = {'name': 'python3', 'display_name': 'Python 3', 'language': 'python'}
NotebookClient(nb, timeout=300, resources={'metadata': {'path': 'analise/caio'}}).execute()
nbf.write(nb, 'analise/caio/13_reservas_nao_reembolsaveis.ipynb')
for cell in nb.cells:
    for o in cell.get('outputs', []):
        print(o.get('text') or o.get('data', {}).get('text/plain', ''))
