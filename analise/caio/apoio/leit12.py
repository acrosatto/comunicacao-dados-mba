import nbformat as nbf
P = 'analise/caio/12_safras_de_reserva.ipynb'
nb = nbf.read(P, 4)
nb.cells[-1].source = """## Leitura

- **Como ler a grade.** A célula abaixo e à esquerda da diagonal é uma chegada no **ano seguinte**: (out, jan) são reservas feitas em outubro para janeiro do outro ano.
- **A chance de cancelar muda com a distância, não com o mês de chegada.** Reservar e chegar no mesmo mês cancela 13,8%; um mês depois, 28,1%; de 2 a 9 meses, entre 33% e 37%.
- **A parte sem reposição muda com o mês de chegada.** Chegadas em janeiro: 90,1% da diária cancelada fica sem reposição; novembro, 66,1%; fevereiro, 59,1%; dezembro, 58,6%. Julho, 8,3%; agosto, 7,8%.
- **O dinheiro está nas chegadas de novembro a fevereiro, reservadas com até 2 meses.** Novembro a fevereiro somam 1,26 milhão dos 2,88 milhões de perda possível dos dois anos (44%), com 26% das reservas. As maiores células: jan → fev (121 mil), dez → jan (106 mil), jan → jan (102 mil) e nov → dez (96 mil). Julho e agosto, com 19% das reservas, somam 339 mil (12%).
- **Isso explica por que a lista só pelo risco falha:** o risco sobe com a distância (matriz 1), mas o dinheiro está nas chegadas próximas da baixa temporada (matriz 3).
- **Ressalvas.** A capacidade é a maior ocupação numa noite até 2016. A reposição supõe que qualquer cancelada caberia em qualquer quarto vago. Ficam fora as reservas com mais de 11 meses de antecedência. A grade inclui as chegadas de 2017 (o teste), só como descrição."""
nbf.write(nb, P)
