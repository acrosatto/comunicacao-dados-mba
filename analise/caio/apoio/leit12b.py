import nbformat as nbf
P='analise/caio/12_safras_de_reserva.ipynb'
exec(open('analise/caio/apoio/leit12.py',encoding='utf-8').read())
nb=nbf.read(P,4); s=nb.cells[-1].source
add="""
- **Temporada (barras).** Baixa (nov–fev): 24,8% de chance de cancelar, 67,1% sem reposição, 1,26 milhão (43,8% da perda, 25,3% das reservas). Alta (jul–ago): 33,5%, 8,0% e 339 mil (11,8% da perda, 19,1% das reservas). A alta cancela mais e custa menos.
- **O tamanho do problema (período todo).** 12,27 milhões € em reservas canceladas; 9,35 milhões revendidos; 2,92 milhões de perda possível (23,8%).
- **Premissa: os registros do City Hotel antes do segundo semestre de 2015 parecem incompletos (hipótese, não confirmada).** Em julho de 2015 o City tem 1.100 noites ocupadas contra 6.628 em julho de 2016; o Resort fica estável (5.375 e 5.340). O City registra só 1.253 e 1.198 reservas feitas no 1º e no 2º trimestre de 2015, contra 8.997 no 3º. Com reservas faltando, o City parece vazio, e a perda do fim de 2015 infla: 66,3% do cancelado. **Número do slide 1, sem o City de setembro a dezembro de 2015:** 11,88 milhões cancelados, 9,22 milhões revendidos, 2,66 milhões de perda possível (22,4%)."""
assert "\n- **Ressalvas.**" in s
s=s.replace("\n- **Ressalvas.**", add+"\n- **Ressalvas.**"); nb.cells[-1].source=s; nbf.write(nb,P)
