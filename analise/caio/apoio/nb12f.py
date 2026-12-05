import nbformat as nbf
from nbclient import NotebookClient
P = 'analise/caio/12_safras_de_reserva.ipynb'
M, C = nbf.v4.new_markdown_cell, nbf.v4.new_code_cell
nb = nbf.v4.new_notebook()
nb.cells = [
M("""# Safras de reserva: onde o cancelamento custa

**Pergunta:** para as reservas feitas em cada mês (a safra), como a chance de cancelar e o custo do cancelamento mudam com o mês de chegada?

**Três matrizes de calor, com a mesma grade** (linha = mês em que a reserva foi feita; coluna = mês de chegada):

1. **Chance de cancelar:** canceladas ÷ reservas.
2. **Quarto sem reposição:** das diárias canceladas, a parte que ficou sem reposição, porque sobrou quarto vazio na noite.
3. **Perda possível total, em milhares de euros:** a soma, nos dois anos, das diárias canceladas que ficaram sem reposição. Junta quantas reservas há, quantas cancelam, quanto valem e quanto fica sem reposição.

**Como se mede "sem reposição" (o método da perda possível, notebooks 05 e 10):**

- capacidade = maior ocupação numa noite até 31/12/2016 (226 quartos no City e 187 no Resort);
- vagos da noite = capacidade − quartos ocupados (com e sem depósito);
- se *k* reservas sem depósito canceladas incluíam a noite, cada uma perde mínimo(*k*, vagos) ÷ *k* da diária.

**Dados:** reservas sem depósito com chegada de setembro de 2015 a agosto de 2017: dois anos completos, então cada mês de chegada aparece duas vezes. Cada célula junta os dois anos: por exemplo, (nov, fev) junta as reservas feitas em novembro de 2015 para fevereiro de 2016 e em novembro de 2016 para fevereiro de 2017. Só entram chegadas até 11 meses depois da reserva.

**Inclui as chegadas de 2017 (o teste).** É uma descrição: nenhuma variável, critério ou corte é escolhido a partir destas matrizes.

**Quais células aparecem.** Uma taxa medida em *n* casos tem margem de erro de 95% de cerca de 1,96 × √(p × (1 − p) ÷ *n*). A diferença que queremos enxergar é de uns 14 pontos (reservar e chegar no mesmo mês, cerca de 14%, contra um mês depois, cerca de 28%). Para isso, cada célula precisa de margem de no máximo 7 pontos.

- **Matriz 1:** a célula aparece se a margem da taxa de cancelamento, sobre as reservas, for de até 7 pontos.
- **Matriz 2:** a mesma regra, com a taxa sem reposição e *n* = número de **canceladas** da célula, porque a taxa é calculada só sobre elas.
- **Matriz 3:** um total não exagera em célula pequena, então todas aparecem.

A fórmula supõe reservas independentes. Blocos de linhas idênticas cancelam juntos, então a margem real é maior. Isso fica como ressalva."""),
C("""import numpy as np, pandas as pd, matplotlib.pyplot as plt
h = pd.read_csv('../../dados/hotel_bookings.csv')
h['arr'] = pd.to_datetime(h.arrival_date_year.astype(str) + '-' + h.arrival_date_month + '-' + h.arrival_date_day_of_month.astype(str), format='%Y-%B-%d')
h['res'] = h.arr - pd.to_timedelta(h.lead_time, unit='D')
h['n'] = h.stays_in_weekend_nights + h.stays_in_week_nights
h['V'] = h.adr.clip(lower=0) * h.n
noites = h.loc[h.index.repeat(h.n)].copy()
noites['noite'] = noites.arr + pd.to_timedelta(noites.groupby(level=0).cumcount(), unit='D')
oc = noites[noites.is_canceled == 0].groupby(['hotel', 'noite']).size()
cap = oc[(oc.index.get_level_values(1) >= '2015-08-01') & (oc.index.get_level_values(1) < '2017-01-01')].groupby(level=0).max()
canc = noites[(noites.deposit_type == 'No Deposit') & (noites.is_canceled == 1)]
k = canc.groupby(['hotel', 'noite']).size()
vagos = (cap.reindex(k.index.get_level_values(0)).values - oc.reindex(k.index, fill_value=0)).clip(lower=0)
f = np.minimum(k, vagos) / k
canc = canc.assign(perda=canc.adr.clip(lower=0) * f.reindex(pd.MultiIndex.from_arrays([canc.hotel, canc.noite])).values)
h['perda'] = canc.groupby(level=0).perda.sum().reindex(h.index).fillna(0)
r = h[(h.deposit_type == 'No Deposit') & (h.n > 0) & h.arr.between('2015-09-01', '2017-08-31') & (h.lead_time < 335)].copy()
r['safra'], r['chegada'] = r.res.dt.month, r.arr.dt.month
r['dist'] = (r.arr.dt.year * 12 + r.arr.dt.month) - (r.res.dt.year * 12 + r.res.dt.month)
r = r[r.dist <= 11]
print('células de 1 a 11 meses; ', end=''); print('capacidade:', cap.to_dict(), '| reservas:', len(r), '| cancelamento:', round(r.is_canceled.mean(), 4), '| perda possível:', round(r.perda.sum()))"""),
C("""MES = 'jan fev mar abr mai jun jul ago set out nov dez'.split()
g = r.groupby(['safra', 'chegada'])
n = g.size().unstack()
cv = r[r.is_canceled == 1].groupby(['safra', 'chegada'])
MARGEM = 0.07
nc = r[r.is_canceled == 1].groupby(['safra', 'chegada']).size().unstack()
def margem(p, k): return 1.96 * np.sqrt(p * (1 - p) / k)
ok1 = margem(g.is_canceled.mean().unstack(), n) <= MARGEM
ok2 = margem((cv.perda.sum() / cv.V.sum()).unstack(), nc) <= MARGEM
mats = {
    '1. Chance de cancelar': (g.is_canceled.mean().unstack(), '{:.0%}', 'Blues'),
    '2. Diária cancelada sem reposição': ((cv.perda.sum() / cv.V.sum()).unstack(), '{:.0%}', 'Oranges'),
    '3. Perda possível total (mil €, 2 anos)': ((g.perda.sum() / 1000).unstack(), '{:.0f}', 'Reds'),
}
fig, axs = plt.subplots(1, 3, figsize=(21, 7.2))
for ax, (titulo, (m, fmt, cmap)) in zip(axs, mats.items()):
    m = m.reindex(index=range(1, 13), columns=range(1, 13))
    ok = {'1': ok1, '2': ok2}.get(titulo[0])
    if ok is not None: m = m.where(ok.reindex(index=range(1, 13), columns=range(1, 13)).fillna(False))
    im = ax.imshow(m.values, cmap=cmap, vmin=0, aspect='auto')
    for i in range(12):
        for j in range(12):
            v = m.values[i, j]
            if not np.isnan(v):
                ax.text(j, i, fmt.format(v), ha='center', va='center', fontsize=8.5, color='white' if v > 0.62 * np.nanmax(m.values) else 'black')
    ax.set_xticks(range(12), MES); ax.set_yticks(range(12), MES)
    ax.set_xlabel('mês de chegada'); ax.set_ylabel('mês em que a reserva foi feita (safra)')
    ax.set_title(titulo, fontsize=13, loc='left')
    for s in ax.spines.values(): s.set_visible(False)
fig.suptitle('Reservas sem depósito, chegadas de set/2015 a ago/2017: a chance de cancelar depende da distância; o custo, do mês de chegada', fontsize=14, x=0.01, ha='left')
plt.tight_layout(); plt.show()"""),
M("""### Alta, baixa e demais meses, sem a safra

Os mesmos três números, agrupados só pelo mês de chegada:

- **alta:** julho e agosto (a definição de temporada do modelo, `ana/02_variaveis`);
- **baixa:** novembro a fevereiro (onde a matriz 2 mostra mais quarto sem reposição);
- **demais:** março a junho, setembro e outubro.

Cada barra soma as reservas de todas as safras. A margem de erro de 95% das taxas fica abaixo de 1 ponto, porque cada grupo tem milhares de reservas."""),
C("""GRUPO = {7: 'alta (jul–ago)', 8: 'alta (jul–ago)', 11: 'baixa (nov–fev)', 12: 'baixa (nov–fev)', 1: 'baixa (nov–fev)', 2: 'baixa (nov–fev)'}
r['grupo'] = r.chegada.map(GRUPO).fillna('demais meses')
ORD = ['baixa (nov–fev)', 'demais meses', 'alta (jul–ago)']
gr, cg = r.groupby('grupo'), r[r.is_canceled == 1].groupby('grupo')
t = pd.DataFrame({'reservas': gr.size(), 'parte_das_reservas': gr.size() / len(r), 'canceladas': cg.size(),
                  'chance_cancelar': gr.is_canceled.mean(), 'sem_reposicao': cg.perda.sum() / cg.V.sum(),
                  'perda_total_mil': gr.perda.sum() / 1000, 'parte_da_perda': gr.perda.sum() / r.perda.sum()}).loc[ORD]
print(t.round(3).to_string())
fig, axs = plt.subplots(1, 3, figsize=(21, 3.6))
cores = {'1': '#3a78b5', '2': '#e0782a', '3': '#c0392b'}
dados = [('1. Chance de cancelar', t.chance_cancelar, lambda v: f'{v:.0%}'),
         ('2. Diária cancelada sem reposição', t.sem_reposicao, lambda v: f'{v:.0%}'),
         ('3. Perda possível total (mil €, 2 anos)', t.perda_total_mil, lambda v: f'{v:,.0f}'.replace(',', '.'))]
for ax, (titulo, v, fmt) in zip(axs, dados):
    ax.barh(range(3), v.values, color=cores[titulo[0]], height=0.6)
    for i, x in enumerate(v.values):
        extra = f'  ({t.parte_da_perda.iloc[i]:.0%} da perda, {t.parte_das_reservas.iloc[i]:.0%} das reservas)' if titulo[0] == '3' else ''
        ax.text(x, i, ' ' + fmt(x) + extra, va='center', fontsize=10)
    ax.set_yticks(range(3), ORD); ax.invert_yaxis(); ax.set_xticks([])
    ax.set_xlim(0, v.max() * (1.9 if titulo[0] == '3' else 1.25))
    ax.set_title(titulo, loc='left', fontsize=12)
    for sp in ax.spines.values(): sp.set_visible(False)
plt.tight_layout(); plt.show()"""),
M("""### O tamanho do problema no período todo

Reservas sem depósito com chegada de setembro de 2015 a agosto de 2017, **sem** o corte de 11 meses da grade: todas entram.

- **receita cancelada:** diária × noites das reservas canceladas;
- **perda possível:** a parte dessa receita que ficou sem reposição (quarto vago na noite), pelo rateio;
- a perda depende da capacidade estimada, então aparece também com a capacidade 5% e 10% maior."""),
C("""todo = h[(h.deposit_type == 'No Deposit') & (h.n > 0) & h.arr.between('2015-09-01', '2017-08-31')]
cn = todo[todo.is_canceled == 1]
print(f'reservas: {len(todo):,} | canceladas: {len(cn):,} ({len(cn) / len(todo):.1%})')
print(f'receita cancelada: {cn.V.sum():,.0f} € | perda possível: {cn.perda.sum():,.0f} € ({cn.perda.sum() / cn.V.sum():.1%} da receita cancelada) | revendida: {cn.V.sum() - cn.perda.sum():,.0f} €')
for a, x in todo.groupby(todo.arr.dt.to_period('Y-AUG')):
    c = x[x.is_canceled == 1]; print(f'  ano set–ago terminando em {a}: receita cancelada {c.V.sum():,.0f} € | perda {c.perda.sum():,.0f} €')
for mult in (1.05, 1.10):
    cap2 = cap * mult
    v2 = (cap2.reindex(k.index.get_level_values(0)).values - oc.reindex(k.index, fill_value=0)).clip(lower=0)
    f2 = np.minimum(k, v2) / k
    p2 = (canc.adr.clip(lower=0) * f2.reindex(pd.MultiIndex.from_arrays([canc.hotel, canc.noite])).values).groupby(level=0).sum()
    print(f'capacidade × {mult}: perda possível {p2.reindex(cn.index).fillna(0).sum():,.0f} €')"""),
M("""### Os registros do City Hotel em 2015 parecem incompletos

Três sinais, comparando os mesmos meses de 2015 e 2016. Faltam, provavelmente, reservas do City feitas no primeiro semestre de 2015 (hipótese: a base não explica). Com reservas faltando, o City parece mais vazio do que estava, e a perda possível dele no fim de 2015 sai superestimada. O Resort não mostra esse padrão."""),
C("""h['mes'], h['ano'] = h.arr.dt.month, h.arr.dt.year
for hot in ['City Hotel', 'Resort Hotel']:
    x = h[(h.hotel == hot) & (h.mes >= 7) & (h.ano < 2017) & (h.is_canceled == 0)]
    print(hot, '| noites ocupadas por mês de chegada:'); print(x.groupby(['mes', 'ano']).n.sum().unstack().to_string())
print(); print('reservas feitas por trimestre:'); print(h.groupby([h.res.dt.to_period('Q'), 'hotel']).size().unstack().loc['2014Q4':'2015Q4'].to_string())
c = h[(h.hotel == 'City Hotel') & (h.mes == 8)]
print(); print('City, chegadas de agosto feitas com 91 a 180 dias:', {a: int(c[(c.ano == a) & c.lead_time.between(91, 180)].shape[0]) for a in (2015, 2016)})"""),
M("""### O tamanho do problema sem o City de setembro a dezembro de 2015

A mesma conta, tirando as chegadas do City de setembro a dezembro de 2015. É o número usado no slide 1. Sem esse trecho, a capacidade estimada (a noite mais cheia) volta a ser um piso, e a perda, um valor mínimo."""),
C("""suspeito = (todo.hotel == 'City Hotel') & (todo.arr < '2016-01-01')
for nome, x in (('período todo', todo), ('sem o City set–dez 2015', todo[~suspeito])):
    c = x[x.is_canceled == 1]
    print(f'{nome}: reservas {len(x):,} | receita cancelada {c.V.sum():,.0f} € | revendida {c.V.sum() - c.perda.sum():,.0f} € | perda possível {c.perda.sum():,.0f} € ({c.perda.sum() / c.V.sum():.1%})')
c = todo[suspeito & (todo.is_canceled == 1)]
print(f'City set–dez 2015: receita cancelada {c.V.sum():,.0f} € | perda {c.perda.sum():,.0f} € ({c.perda.sum() / c.V.sum():.1%} do cancelado)')"""),
C("""print('perda total:', round(r.perda.sum()), '| reservas:', len(r))
for nome, o, k in (('matriz 1', ok1, n), ('matriz 2', ok2, nc)):
    print(f'{nome}: células com dados {int(k.notna().sum().sum())} | mostradas {int(o.sum().sum())} | menor n mostrado {int(k[o].min().min())} | maior n em branco {int(k[~o & k.notna()].max().max())}')
print(); print('n de cada célula (reservas):'); print(n.fillna(0).astype(int).rename(index=dict(enumerate(MES, 1)), columns=dict(enumerate(MES, 1))).to_string())
print(); print('n de cada célula (canceladas):'); print(nc.fillna(0).astype(int).rename(index=dict(enumerate(MES, 1)), columns=dict(enumerate(MES, 1))).to_string())
for a, b in [(8, 8), (2, 12), (1, 2), (12, 1)]:
    x = r[(r.safra == a) & (r.chegada == b)]; c = x[x.is_canceled == 1]
    print(f'safra {a} → chegada {b}: reservas {len(x)} | canceladas {len(c)} | valor cancelado {c.V.sum():,.0f} | sem reposição {c.perda.sum() / c.V.sum():.3f} | perda {x.perda.sum():,.0f}')
# os números por trás: por distância (meses entre reserva e chegada) e por mês de chegada
c = r[r.is_canceled == 1]
print('por distância'); print(pd.DataFrame({'reservas': r.groupby('dist').size(), 'chance_cancelar': r.groupby('dist').is_canceled.mean(), 'sem_reposicao': c.groupby('dist').perda.sum() / c.groupby('dist').V.sum(), 'perda_total_mil': r.groupby('dist').perda.sum() / 1000}).round(3).to_string())
print('\\npor mês de chegada'); print(pd.DataFrame({'reservas': r.groupby('chegada').size(), 'chance_cancelar': r.groupby('chegada').is_canceled.mean(), 'sem_reposicao': c.groupby('chegada').perda.sum() / c.groupby('chegada').V.sum(), 'perda_total_mil': r.groupby('chegada').perda.sum() / 1000}).rename(index=dict(enumerate(MES, 1))).round(3).to_string())"""),
M("**Leitura.** __"),
]
nb.metadata['kernelspec'] = {'name': 'python3', 'display_name': 'Python 3', 'language': 'python'}
NotebookClient(nb, timeout=900, kernel_name='python3', resources={'metadata': {'path': 'analise/caio'}}).execute()
import base64
for c in nb.cells:
    if c.cell_type == 'code':
        c.outputs = [o for o in c.outputs if o.get('name') != 'stderr']
        for o in c.outputs:
            if 'image/png' in o.get('data', {}):
                open(r'analise/caio/apoio/' + ('safras.png' if 'safras_feito' not in globals() else 'temporada.png'), 'wb').write(base64.b64decode(o['data']['image/png']))
            else:
                print(o.get('text') or o.get('data', {}).get('text/plain', ''))
            continue
        if any('image/png' in o.get('data', {}) for o in c.outputs): globals()['safras_feito'] = True
nbf.write(nb, P)
