import nbformat as nbf, sys
from nbclient import NotebookClient
P = 'analise/caio/11_parcelas_por_reserva.ipynb'
M, C = nbf.v4.new_markdown_cell, nbf.v4.new_code_cell
LEITURA = open(sys.argv[1], encoding='utf-8').read() if len(sys.argv) > 1 else '**Leitura.** __'
nb = nbf.v4.new_notebook()
nb.cells = [
M("""# O que pesa na probabilidade de cada reserva

**Pergunta:** no modelo final, quanto cada variável empurra a probabilidade de uma reserva para cima ou para baixo, e como esse empurrão se distribui entre as reservas?

**Por que não a média.** A decomposição da alta de 2017 (notebook 04) explica a mudança da **taxa** entre dois anos. Essa mudança vem das proporções do conjunto, e nenhuma reserva sozinha "muda de perfil". Aqui a pergunta é outra: o que pesa em **cada** reserva. Então dá para olhar a distribuição.

**O método, passo a passo.**

1. A logística soma parcelas no logito: z = intercepto + Σ b·x.
2. Para a reserva *i* e a coluna *j* do modelo, a parcela é b<sub>j</sub> × (x<sub>ij</sub> − média de x<sub>j</sub>). Ela diz quanto aquela característica afasta a reserva da **reserva média**.
3. As colunas de uma mesma variável (por exemplo, as faixas de antecedência) somam numa parcela só.
4. Logito da reserva = logito da reserva média + soma das parcelas. A conta fecha exatamente; a seção 2 confere.
5. A parcela está no logito. Para ler em probabilidade, a seção 4 aplica cada parcela sozinha à reserva média.

Em aprendizado de máquina, isso se chama SHAP. Num modelo linear no logito, a conta é exata.

**Dados:** o modelo final de 11 variáveis do `ana/05_modelo`, ajustado no treino e na validação juntos (2015 e 2016), como no `ana/07_avaliacao_final`. **O teste de 2017 não é usado.** Cada linha é um quarto, a unidade do modelo."""),
C("""import sys
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
sys.path.append('..')
from funcoes import (CORES, aplicar_estilo, usar_tabelas_simples, preparar_base, separar_amostras, montar_variaveis,
                     NOMES_VARIAVEIS, ajustar_logistica)
aplicar_estilo(); usar_tabelas_simples()

hotel = pd.read_csv('../../dados/hotel_bookings.csv')
base, _ = preparar_base(hotel)
dados = montar_variaveis(base).assign(amostra=separar_amostras(hotel, base))
b1516 = dados[dados['amostra'] != 'teste']
FINAIS = ['antecedencia', 'segmento3', 'pedido_especial', 'online_ate8', 'paga_empresa', 'temporada', 'hotel',
          'ja_veio', 'sozinho', 'duas_criancas', 'tipo_cliente']
modelo = ajustar_logistica('is_canceled ~ ' + ' + '.join(FINAIS), b1516)
print(f'quartos: {len(b1516)} | cancelamento: {b1516.is_canceled.mean():.4f} | coeficientes: {len(modelo.params)}')"""),
M("## 1. As parcelas de cada reserva"),
C("""X = pd.DataFrame(modelo.model.exog, columns=modelo.model.exog_names, index=b1516.index)
b = modelo.params
dono = {c: next(v for v in FINAIS if c.startswith(v + '[')) for c in X.columns if c != 'Intercept'}
media = X.mean()
z_media = (media * b).sum()
parcela = ((X - media) * b).drop(columns='Intercept').T.groupby(dono).sum().T[FINAIS]
z = modelo.predict(b1516, which='linear') if 'which' in modelo.predict.__code__.co_varnames else np.log(modelo.predict(b1516) / (1 - modelo.predict(b1516)))
print(f'logito da reserva média: {z_media:.4f} | probabilidade da reserva média: {1 / (1 + np.exp(-z_media)):.4f}')
print(f'maior diferença entre (logito da reserva média + soma das parcelas) e o logito do modelo: {(z_media + parcela.sum(axis=1) - z).abs().max():.2e}')"""),
M("""## 2. Cada variável: valores da parcela e quantas reservas têm cada um

Todas as variáveis são categóricas, então cada uma tem poucos valores possíveis de parcela, um por categoria. Por isso o gráfico mostra pontos com a parte das reservas em cada categoria, e não um boxplot (com duas categorias, um boxplot vira dois tracinhos)."""),
C("""linhas = []
for v in FINAIS:
    t = pd.DataFrame({'categoria': b1516[v].astype(str), 'parcela': parcela[v].round(6)}).groupby('categoria').agg(parcela=('parcela', 'first'), quartos=('parcela', 'size'))
    t['parte'] = t['quartos'] / len(b1516)
    for cat, r in t.iterrows():
        linhas.append({'variavel': NOMES_VARIAVEIS.get(v, v), 'categoria': cat, 'parcela_logito': r.parcela, 'parte_das_reservas': r.parte})
tab = pd.DataFrame(linhas)
resumo = tab.groupby('variavel', sort=False).apply(lambda t: pd.Series({
    'amplitude': t.parcela_logito.max() - t.parcela_logito.min(),
    'media_abs': (t.parcela_logito.abs() * t.parte_das_reservas).sum()})).sort_values('media_abs', ascending=False)
ordem = list(resumo.index)
display(resumo.round(4))
tab.set_index(['variavel', 'categoria']).loc[ordem].round(4)"""),
M("""- `amplitude`: distância entre a categoria que mais sobe e a que mais desce o logito.
- `media_abs`: o empurrão médio, sem sinal, que a variável dá numa reserva. Ordena as variáveis pelo peso **na base**, que junta o tamanho do efeito e quantas reservas o recebem."""),
M("## 3. O gráfico"),
C("""fig, ax = plt.subplots(figsize=(10, 0.62 * len(ordem) + 1.4))
for i, v in enumerate(ordem):
    t = tab[tab.variavel == v]
    ax.axhline(i, color='#e3e6ea', linewidth=1, zorder=0)
    ax.scatter(t.parcela_logito, [i] * len(t), s=40 + 1400 * t.parte_das_reservas, color=CORES['principal'], alpha=0.55, edgecolor='white', zorder=2)
    for _, r in t.iterrows():
        ax.annotate(f"{r.categoria} ({r.parte_das_reservas:.0%})", (r.parcela_logito, i), xytext=(0, 9), textcoords='offset points', ha='center', fontsize=8)
ax.axvline(0, color='#555', linewidth=1)
ax.set_yticks(range(len(ordem)), ordem)
ax.invert_yaxis()
ax.set_xlabel('parcela no logito (0 = reserva média)')
ax.set_title('Quanto cada característica afasta a reserva da reserva média\\n(tamanho do ponto = parte das reservas; 2015 e 2016)')
sec = ax.secondary_xaxis('top', functions=(lambda x: 1 / (1 + np.exp(-(z_media + x))), lambda p: np.log(p / (1 - p)) - z_media))
sec.set_xticks([.1, .2, .3, .5, .7, .8])
sec.set_xticklabels(['10%', '20%', '30%', '50%', '70%', '80%'])
sec.set_xlabel('probabilidade da reserva média se só esta característica mudasse')
plt.tight_layout(); plt.show()"""),
M("""## 4. Em probabilidade: a reserva média com uma característica trocada

Como a parcela soma no logito, o efeito em pontos de probabilidade depende do ponto de partida. Aqui o ponto de partida é a reserva média, e muda uma característica de cada vez."""),
C("""p0 = 1 / (1 + np.exp(-z_media))
tab['prob'] = 1 / (1 + np.exp(-(z_media + tab.parcela_logito)))
tab['pontos'] = (tab.prob - p0) * 100
print(f'reserva média: {p0:.1%}')
tab.set_index(['variavel', 'categoria']).loc[ordem, ['parte_das_reservas', 'prob', 'pontos']].round(3)"""),
C("""# a distribuição que sai da soma: logito de cada reserva e quanto dele cada variável explica
vari = parcela.var()
print('variância do logito das reservas:', round(parcela.sum(axis=1).var(), 4), '| soma das variâncias das parcelas:', round(parcela.var().sum(), 4))
print('variância de cada parcela:'); print(vari.rename(NOMES_VARIAVEIS).sort_values(ascending=False).round(4).to_string())"""),
M(LEITURA),
]
nb.metadata['kernelspec'] = {'name': 'python3', 'display_name': 'Python 3', 'language': 'python'}
NotebookClient(nb, timeout=900, kernel_name='python3', resources={'metadata': {'path': 'analise/caio'}}).execute()
for c in nb.cells:
    if c.cell_type == 'code':
        c.outputs = [o for o in c.outputs if o.get('name') != 'stderr']
nbf.write(nb, P)
for c in nb.cells:
    for o in c.get('outputs', []):
        print(o.get('text') or o.get('data', {}).get('text/plain', ''))
print('Users' in open(P, encoding='utf-8').read())
