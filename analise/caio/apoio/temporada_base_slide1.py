# Acrescenta ao nb12 a temporada na mesma base do slide 1 e roda o notebook do começo ao fim.
import nbformat as nbf
from nbclient import NotebookClient
P = 'analise/caio/12_safras_de_reserva.ipynb'
nb = nbf.read(P, 4)
M, C = nbf.v4.new_markdown_cell, nbf.v4.new_code_cell
assert not any('temporada na base do slide 1' in c.source for c in nb.cells)
i = next(j for j, c in enumerate(nb.cells) if c.cell_type == 'code' and c.source.startswith("suspeito = "))
nb.cells[i + 1:i + 1] = [
M("""### A temporada na base do slide 1

As mesmas três medidas por temporada, na base do número do slide 1: período todo (sem o corte de 11 meses da grade) e sem o City de setembro a dezembro de 2015. É a versão usada no slide 2."""),
C("""b = todo[~suspeito].copy()
b['grupo'] = b.arr.dt.month.map(GRUPO).fillna('demais meses')
gb, cb = b.groupby('grupo'), b[b.is_canceled == 1].groupby('grupo')
tb = pd.DataFrame({'reservas': gb.size(), 'parte_das_reservas': gb.size() / len(b), 'canceladas': cb.size(),
                   'chance_cancelar': gb.is_canceled.mean(), 'sem_reposicao': cb.perda.sum() / cb.V.sum(),
                   'perda_total_mil': gb.perda.sum() / 1000, 'parte_da_perda': gb.perda.sum() / b.perda.sum()}).loc[ORD]
print(f'reservas: {len(b):,} | perda possível: {b.perda.sum():,.0f} €')
print(tb.round(3).to_string())"""),
]
NotebookClient(nb, timeout=900, kernel_name='python3', resources={'metadata': {'path': 'analise/caio'}}).execute()
for c in nb.cells:
    if c.cell_type == 'code':
        c.outputs = [o for o in c.outputs if o.get('name') != 'stderr']
nbf.write(nb, P)
for o in nb.cells[i + 2].outputs: print(o.get('text', ''))

# Leitura: acrescenta a temporada na base do slide 1 (rodar só uma vez)
nb = nbf.read(P, 4); s = nb.cells[-1].source
if 'Temporada na base do slide 1' not in s:
    s = s.replace("\n- **Ressalvas.**", """
- **Temporada na base do slide 1** (sem o corte de 11 meses e sem o City de set–dez 2015; usada no slide 2). Baixa (nov–fev): 25,4% de chance de cancelar, 65,8% sem reposição, 1,15 milhão (43,2% da perda, 24,3% das reservas). Alta (jul–ago): 33,4%, 8,0% e 350 mil (13,2% da perda, 21,0% das reservas). Demais meses: 28,6%, 20,2% e 1,16 milhão (43,6% da perda, 54,8% das reservas).
- **Ressalvas.**""")
    nb.cells[-1].source = s; nbf.write(nb, P)
