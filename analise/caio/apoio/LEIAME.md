# Scripts de apoio (não commitar sem combinar)

Rodar sempre a partir da raiz do repositório, com `.venv/Scripts/python`.

| Arquivo | O que faz |
|---|---|
| `nb12f.py` | Monta e executa do zero `analise/caio/12_safras_de_reserva.ipynb` (matrizes, temporada, tamanho do problema, checagem do City 2015). Salva as figuras em `apoio/` (`safras.png`, `temporada.png`). |
| `leit12.py` + `leit12b.py` | Reescreve a célula final de leitura do nb12. Rodar `leit12b.py` depois do `nb12f.py` (ele chama o `leit12.py` e acrescenta temporada, tamanho do problema e a premissa do City 2015). |
| `nb11.py` + `leitura11.md` | Monta `11_parcelas_por_reserva.ipynb` (passar `leitura11.md` como argumento). |
| `shots.py` | Captura cada slide do HTML em 1280×720 com o Edge headless: `python analise/caio/apoio/shots.py analise/caio/rascunho_apresentacao.html`. Grava as imagens e os perfis do Edge numa pasta temporária fora do repositório (o caminho aparece no fim). Apague os `sl*.png` dessa pasta antes de rodar de novo. |
| `chk15.py`, `imp15.py` | Checagens avulsas do City 2015 (os números oficiais estão no nb12). |
| `temporada_base_slide1.py` | Acrescenta ao nb12 a temporada na base do slide 1 (sem o City set–dez 2015) e roda o notebook. Usado no slide 2. |
| `nb13.py` | Monta e executa do zero `analise/caio/13_reservas_nao_reembolsaveis.ipynb` (perfil das reservas não reembolsáveis, base da nota técnica do anexo). |
| `nb14.py` + `leitura14.md` | Monta e executa do zero `analise/caio/14_ligacao_e_diaria.ipynb` (a conta dos 76 € por ligação, refeita do 07 da Ana, e a diária dos quartos de jan–ago/2017, base do boxplot do slide 7). Passar `leitura14.md` como argumento. |
| `nr.py` | Rascunho inicial do perfil das não reembolsáveis (substituído pelo nb13). |
| `safra.py` | Rascunho inicial das safras (substituído pelo nb12). |
