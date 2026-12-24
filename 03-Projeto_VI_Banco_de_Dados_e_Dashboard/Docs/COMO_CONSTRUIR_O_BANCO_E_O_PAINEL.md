# Como construir o banco e o painel, passo a passo

Para quem quer **refazer** o capítulo (ou aprender com ele). Cada passo diz **o que fazer** e **o que você deve ver**. Na pasta do capítulo (`03-Projeto_VI_Banco_de_Dados_e_Dashboard`), no **Git Bash** (no Windows, use `py` no lugar de `python` se o `python` abrir a Microsoft Store):

```bash
export PYTHONUTF8=1
pip install -r requirements.txt
```

## Passo 1: gerar as "planilhas" fictícias
```bash
python Src/gerar_dados_vi.py
```
Esperado: `vendas=768 linhas (583 pedidos) | produtos=14 materiais=11 compras=144 despesas=111 feedback=14` e `faturamento total: R$ 61550.80 | 2026 até 17/09: R$ 24605.10 (30.4% do limite)`.

## Passo 2: criar o banco vazio
```bash
python Src/criar_banco.py
```
Esperado: `Tabelas (5): Feedback, Materiais, Parametros, Produtos, Vendas` e `Views (9): ...`.
**Aprenda:** abra `Banco/sql/schema.sql` e leia uma tabela. Os `CHECK` e o `REFERENCES` são o que impede o dado errado.

## Passo 3: migrar as planilhas
```bash
python Src/migrar_para_sqlite.py
```
Esperado: `Vendas 768 linhas`, `Integridade do SQLite: ok`, `Chaves estrangeiras com problema: 0`.

## Passo 4: conferir 100%
```bash
python Src/conferir_migracao.py
```
Esperado: `Registros conferidos corretamente: 816 | divergências: 0`.

## Passo 5: fazer as quatro perguntas ao banco
Abra o banco em qualquer visualizador de SQLite (por exemplo, a extensão *SQLite Viewer* do VS Code) ou pelo Python:
```bash
python -c "import sqlite3; c=sqlite3.connect('Banco/artesa.db'); print(c.execute('SELECT * FROM vw_origem_vendas ORDER BY faturamento DESC').fetchall())"
```
Esperado: WhatsApp na frente (45 pedidos, R$ 5.324,60). Consultas de exemplo para as outras perguntas estão em [`consultas_de_exemplo.sql`](../Banco/sql/consultas_de_exemplo.sql).

## Passo 6: gerar o painel
```bash
python Src/gerar_dashboard.py --png
```
Esperado: o arquivo `03-Dashboard/painel_celular.html` (abra no navegador; reduza a janela para o tamanho de um celular) e a imagem `Docs/imagens/painel_celular.png`. O `--png` precisa de `python -m playwright install chromium`; sem ele, rode só `python Src/gerar_dashboard.py`.

## Passo 7: levar para o Power BI (opcional)
```bash
python Src/exportar_views_csv.py
```
Esperado: `Vendas.csv 768 linhas`, `Produtos.csv 14 linhas`, `Calendario.csv 623 linhas` e mais cinco arquivos em `Exports_PowerBI/`. Siga o [guia do Power BI](../03-Dashboard/guia_power_bi.md).

## Passo 8: registrar uma venda nova
```bash
python Src/registrar_venda.py --produto P07 --qtd 2 --canal WhatsApp --pagamento pix --data 2026-09-18
```
Esperado: `Venda gravada (linha 769, pedido 584, R$ 29.80).` Rode o passo 6 de novo e o painel mostra a venda. (Para voltar ao estado inicial, rode o passo 3 outra vez.)

## Passo 9: rodar os testes
```bash
python Tests/test_banco_vi.py
```
Esperado: `Ran 25 tests ... OK`.
