# Acrescenta ao nb12 as três matrizes na base do slide 1, com as temporadas separadas, e roda o notebook.
import nbformat as nbf
from nbclient import NotebookClient
P = 'analise/caio/12_safras_de_reserva.ipynb'
nb = nbf.read(P, 4)
M, C = nbf.v4.new_markdown_cell, nbf.v4.new_code_cell
assert not any('matrizes na base do slide 1' in c.source for c in nb.cells)
i = next(j for j, c in enumerate(nb.cells) if 'temporada na base do slide 1' in c.source) + 1
nb.cells[i + 1:i + 1] = [
M("""### As matrizes na base do slide 1

As três matrizes de calor, sem o City de setembro a dezembro de 2015, com as mesmas regras da grade (até 11 meses de distância, margem de até 7 pontos nas matrizes 1 e 2). As linhas verticais separam as temporadas pelo mês de chegada: baixa (nov–fev), demais meses (mar–jun e set–out) e alta (jul–ago). A saída em JSON alimenta o anexo da apresentação."""),
C("""import json
r2 = r[~((r.hotel == 'City Hotel') & (r.arr < '2016-01-01'))]
g2, c2 = r2.groupby(['safra', 'chegada']), r2[r2.is_canceled == 1].groupby(['safra', 'chegada'])
idx = dict(index=range(1, 13), columns=range(1, 13))
n2, nc2 = g2.size().unstack().reindex(**idx), c2.size().unstack().reindex(**idx)
p1 = g2.is_canceled.mean().unstack().reindex(**idx)
p2 = (c2.perda.sum() / c2.V.sum()).unstack().reindex(**idx)
p3 = (g2.perda.sum() / 1000).unstack().reindex(**idx)
p1, p2 = p1.where(margem(p1, n2) <= MARGEM), p2.where(margem(p2, nc2) <= MARGEM)
print(f'reservas: {len(r2):,} | perda: {r2.perda.sum():,.0f} € | células mostradas: matriz 1 {int(p1.notna().sum().sum())}, matriz 2 {int(p2.notna().sum().sum())}')
fig, axs = plt.subplots(1, 3, figsize=(21, 7.6))
for ax, (titulo, m, fmt) in zip(axs, [('1. Chance de cancelar', p1, '{:.0%}'), ('2. Do cancelado, fica vazio', p2, '{:.0%}'), ('3. Perda possível total (mil €)', p3, '{:.0f}')]):
    ax.imshow(m.values, cmap='Reds', vmin=0, aspect='auto')
    for a in range(12):
        for b in range(12):
            v = m.values[a, b]
            if not np.isnan(v): ax.text(b, a, fmt.format(v), ha='center', va='center', fontsize=8, color='white' if v > 0.62 * np.nanmax(m.values) else 'black')
    for x in (1.5, 5.5, 7.5, 9.5): ax.axvline(x, color='black', lw=1.5)
    for x, t in ((0.5, 'baixa'), (3.5, 'demais'), (6.5, 'alta'), (8.5, 'demais'), (10.5, 'baixa')): ax.text(x, -0.9, t, ha='center', fontsize=10, weight='bold')
    ax.set_xticks(range(12), MES); ax.set_yticks(range(12), MES)
    ax.set_xlabel('mês de chegada'); ax.set_ylabel('mês em que a reserva foi feita')
    ax.set_title(titulo, fontsize=13, loc='left', pad=22)
    for s in ax.spines.values(): s.set_visible(False)
plt.tight_layout(); plt.show()
def lista(m, nd): return [[None if pd.isna(v) else round(float(v), nd) for v in linha] for linha in m.values]
print(json.dumps({'cancela': lista(p1, 3), 'vazio': lista(p2, 3), 'perda_mil': lista(p3, 1)}))"""),
]
NotebookClient(nb, timeout=900, kernel_name='python3', resources={'metadata': {'path': 'analise/caio'}}).execute()
for c in nb.cells:
    if c.cell_type == 'code':
        c.outputs = [o for o in c.outputs if o.get('name') != 'stderr']
nbf.write(nb, P)
out = ''.join(o.get('text', '') for o in nb.cells[i + 2].outputs)
open('analise/caio/apoio/matrizes.json', 'w', encoding='utf-8').write(out.strip().splitlines()[-1])
print(out.splitlines()[0])
