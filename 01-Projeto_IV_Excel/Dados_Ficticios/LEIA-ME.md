# Dados fictícios do Projeto de Extensão IV

> **Tudo aqui é inventado por um programa** (`../Src/gerar_dados_brutos.py`, semente 42). Nenhuma pessoa, cliente, preço ou valor é real.
> A pasta tem esse nome (e não `Data/`) de propósito: são dados pequenos e fictícios, feitos para ser públicos. Dados reais ficam fora do GitHub.

## O negócio fictício
**Ateliê Ponto Feito**: crochê e macramê, MEI, 14 produtos e 11 materiais. Período: **janeiro a setembro de 2025**.
O faturamento fica sempre abaixo do limite anual do MEI (R$ 81.000,00): o gerador tem uma **trava** que se recusa a gerar uma base que passe do limite,
de R$ 6.750,00 em algum mês ou de 70% do limite na projeção do ano.

## Pastas

| Pasta | Conteúdo | Para quê |
|---|---|---|
| `Raw/` | O **caderno** de janeiro a agosto (vendas, compras e despesas), **bagunçado** como num caderno de verdade | Dados brutos a migrar e limpar |
| `Referencia/` | Cadastros limpos (produtos, materiais, ficha técnica) e tabelas **de-para** | Montar os cadastros e limpar o caderno |
| `Pratica/` | Vendas e compras **de treino** da capacitação | Prática orientada (não entram nas contas reais) |
| `Acompanhamento/` | Setembro, já com códigos, e os recebimentos de fiado | Etapa de acompanhamento |
| `Gabarito/` | `esperado.json` (para o conferidor) e `ESPERADO.md` (para você ler) | Conferir a planilha |

## Formato dos arquivos
CSV com **ponto e vírgula** como separador, **vírgula decimal** (padrão do Excel no Brasil) e UTF-8 com BOM (acentos corretos no Excel).

### `Raw/caderno_vendas_2025.csv` (uma linha por produto vendido)
| Coluna | Como aparece | Observação |
|---|---|---|
| `pedido` | 1, 2, 3... | Mesmo número para produtos da mesma venda |
| `data` | `05/03/2025` ou `05/03` | 18% das datas vêm **sem o ano** (assumir 2025) |
| `cliente` | Primeiro nome ou vazio | 76 linhas sem nome |
| `descricao` | `bolsinha crochê`, `Bolsa pequena`... | Várias formas para o mesmo produto; 4 linhas com **erro de digitação** |
| `qtd` | Número ou vazio | Vazio significa **1** |
| `valor` | `89,90`, `R$ 89,90` ou `89,9` | Total da linha (quantidade × preço) |
| `pagamento` | `pix`, `Dinheiro`, `din`, `cartão`, `fiado`... | Maiúsculas, acentos e abreviações variados |
| `obs` | Vazio, `recebido 20/03` ou `em aberto` | Só o fiado tem observação |

### `Raw/caderno_compras_2025.csv`
`data`, `material` (nome livre), `qtd`, `valor` (com ou sem "R$"), `fornecedor` (às vezes em minúsculas), `obs` (vazia).

### `Raw/caderno_despesas_2025.csv`
`data`, `descricao` (por exemplo `taxa feira`, `das mei`, `impulsionar insta`), `valor`.

### Tabelas `Referencia/de_para_*.csv`
Ligam o que está escrito no caderno ao código ou à categoria padrão (por exemplo `bolsinha crochê` → `P01`). Não diferenciam maiúsculas de minúsculas.

### `Acompanhamento/`
Setembro já registrado no formato da planilha (com códigos): `setembro_2025_vendas.csv`, `setembro_2025_compras.csv`, `setembro_2025_despesas.csv`
e `setembro_2025_recebimentos_fiado.csv` (pedidos do caderno que estavam em aberto e foram pagos em setembro).

## Regras do gerador (como a "vida" foi simulada)
- Vendas por dia, com sazonalidade (Dia das Mães em maio; gorros e mantas no frio) e mais movimento aos sábados; feira no 1º e no 3º sábado.
- Clientes de renda apertada compram mais itens baratos (a probabilidade de cada produto diminui com o preço).
- 6% do fiado nunca é pago; o resto paga entre 7 e 35 dias.
- Compras de material em lotes, com preço subindo 0,5% ao mês e oscilando até 4%; compra de emergência quando falta material.
- Despesas: DAS do MEI (R$ 76,90 em 2025), internet, embalagem, taxa de maquininha, taxa de feira, entrega e divulgação.
- Mesma semente, mesmos arquivos (há um teste para isso).

## Contagens e totais esperados
Veja `Gabarito/ESPERADO.md`. Resumo: 281 linhas de venda (217 pedidos), 100 compras e 71 despesas no caderno; receita de jan a ago de **R$ 23.068,80**;
receita de jan a set de **R$ 25.458,10** (31,43% do limite do MEI).
