# Scripts de apoio (não commitar sem combinar)

Rodar sempre a partir de `.wt/`, com `../.venv/Scripts/python`.

| Arquivo | O que faz |
|---|---|
| `nb12f.py` | Monta e executa do zero `analise/caio/12_safras_de_reserva.ipynb` (matrizes, temporada, tamanho do problema, checagem do City 2015). Salva as figuras em `apoio/` (`safras.png`, `temporada.png`). |
| `leit12.py` + `leit12b.py` | Reescreve a célula final de leitura do nb12. Rodar `leit12b.py` depois do `nb12f.py` (ele chama o `leit12.py` e acrescenta temporada, tamanho do problema e a premissa do City 2015). |
| `nb11.py` + `leitura11.md` | Monta `11_parcelas_por_reserva.ipynb` (passar `leitura11.md` como argumento). |
| `shots.py` | Captura cada slide do HTML em 1280×720 com o Edge headless: `python analise/caio/apoio/shots.py analise/caio/rascunho_apresentacao.html`. Gera `sl1..6.png` e `slides.png` em `apoio/`. Apague os `sl*.png` antes de rodar de novo. |
| `chk15.py`, `imp15.py` | Checagens avulsas do City 2015 (os números oficiais estão no nb12). |
| `nr.py` | Perfil das reservas não reembolsáveis (base da nota técnica). Os números ainda não estão em notebook. |
| `safra.py` | Rascunho inicial das safras (substituído pelo nb12). |
