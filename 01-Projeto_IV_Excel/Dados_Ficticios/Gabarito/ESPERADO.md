# Números esperados (gabarito)

> Dados **fictícios**, gerados por `Src/gerar_dados_brutos.py` (semente 42). Use estes números para conferir a sua planilha.
> Para conferir automaticamente: `python Tests/conferir_planilha.py <sua planilha>.xlsx --etapa migracao` (ou `acompanhamento`).

## Contagens dos arquivos brutos

| Arquivo | Linhas de dados |
|---|---|
| `Raw/caderno_vendas_2025.csv` | 281 (em 217 pedidos; 76 sem nome de cliente) |
| `Raw/caderno_compras_2025.csv` | 100 |
| `Raw/caderno_despesas_2025.csv` | 71 |
| `Acompanhamento/setembro_2025_vendas.csv` | 27 (em 22 pedidos) |
| `Acompanhamento/setembro_2025_compras.csv` | 9 |
| `Acompanhamento/setembro_2025_despesas.csv` | 9 |
| `Acompanhamento/setembro_2025_recebimentos_fiado.csv` | 2 |
| `Pratica/pratica_orientada_vendas.csv` | 8 (total R$ 573,40; **não entra** nas contas reais) |

Valor somado de todas as linhas do caderno de vendas: **R$ 23.068,80**.

### Os 4 erros de digitação do caderno (não existem na tabela de-para)

| Linha no arquivo | Pedido | Como foi digitado | Produto correto |
|---|---|---|---|
| 120 | 95 | `bolça pequena` | P01 - Bolsa de crochê pequena |
| 200 | 156 | `amigurumi ursso` | P05 - Amigurumi urso |
| 59 | 46 | `porta-copo jogo` | P04 - Jogo de porta-copos (4 un.) |
| 178 | 139 | `tapete barbant` | P10 - Tapete de barbante redondo |

## Etapa 1: depois de migrar o caderno (janeiro a agosto de 2025)

### Totais

| Indicador | Valor |
|---|---|
| Pedidos / linhas de venda | 217 / 281 |
| Receita bruta | R$ 23.068,80 |
| Recebido | R$ 22.789,50 |
| A receber (fiado em aberto) | R$ 279,30 |
| Compras de material (100 entradas) | R$ 9.621,17 |
| Despesas (71 lançamentos) | R$ 2.347,91 |
| Projeção do ano (média x 12) | R$ 34.603,20 (42,7% do limite do MEI) |

### Aba Financas (por mês)

| Mês | Receita bruta | Recebido | A receber | Compras | Despesas | Resultado de caixa |
|---|---|---|---|---|---|---|
| 2025-01 | R$ 1.735,70 | R$ 1.735,70 | R$ 0,00 | R$ 1.225,40 | R$ 271,81 | R$ 238,49 |
| 2025-02 | R$ 2.018,50 | R$ 2.018,50 | R$ 0,00 | R$ 662,34 | R$ 264,24 | R$ 1.091,92 |
| 2025-03 | R$ 2.079,40 | R$ 2.079,40 | R$ 0,00 | R$ 954,82 | R$ 248,75 | R$ 875,83 |
| 2025-04 | R$ 2.272,80 | R$ 2.272,80 | R$ 0,00 | R$ 890,54 | R$ 287,90 | R$ 1.094,36 |
| 2025-05 | R$ 4.257,10 | R$ 4.192,20 | R$ 64,90 | R$ 1.529,57 | R$ 341,15 | R$ 2.321,48 |
| 2025-06 | R$ 3.589,00 | R$ 3.589,00 | R$ 0,00 | R$ 1.488,65 | R$ 307,87 | R$ 1.792,48 |
| 2025-07 | R$ 3.523,90 | R$ 3.523,90 | R$ 0,00 | R$ 1.310,28 | R$ 308,93 | R$ 1.904,69 |
| 2025-08 | R$ 3.592,40 | R$ 3.378,00 | R$ 214,40 | R$ 1.559,57 | R$ 317,26 | R$ 1.501,17 |

### Aba Limite_MEI

| Mês | Receita bruta | Acumulado | % do limite de R$ 81.000,00 |
|---|---|---|---|
| 2025-01 | R$ 1.735,70 | R$ 1.735,70 | 2,14% |
| 2025-02 | R$ 2.018,50 | R$ 3.754,20 | 4,63% |
| 2025-03 | R$ 2.079,40 | R$ 5.833,60 | 7,20% |
| 2025-04 | R$ 2.272,80 | R$ 8.106,40 | 10,01% |
| 2025-05 | R$ 4.257,10 | R$ 12.363,50 | 15,26% |
| 2025-06 | R$ 3.589,00 | R$ 15.952,50 | 19,69% |
| 2025-07 | R$ 3.523,90 | R$ 19.476,40 | 24,04% |
| 2025-08 | R$ 3.592,40 | R$ 23.068,80 | 28,48% |

### Aba Produtos

| Código | Produto | Custo de materiais | Lucro unitário | Margem | Unidades vendidas | Lucro total |
|---|---|---|---|---|---|---|
| P01 | Bolsa de crochê pequena | R$ 63,37 | R$ 26,53 | 29,5% | 16 | R$ 424,46 |
| P02 | Bolsa de crochê grande | R$ 94,98 | R$ 44,92 | 32,1% | 14 | R$ 628,91 |
| P03 | Sousplat de crochê (unidade) | R$ 8,08 | R$ 16,82 | 67,5% | 84 | R$ 1.412,70 |
| P04 | Jogo de porta-copos (4 un.) | R$ 7,04 | R$ 27,86 | 79,8% | 25 | R$ 696,45 |
| P05 | Amigurumi urso | R$ 20,25 | R$ 39,65 | 66,2% | 18 | R$ 713,79 |
| P06 | Amigurumi coelho | R$ 20,03 | R$ 34,87 | 63,5% | 23 | R$ 801,93 |
| P07 | Chaveiro de crochê | R$ 3,63 | R$ 11,27 | 75,7% | 87 | R$ 980,80 |
| P08 | Painel de macramê pequeno | R$ 30,00 | R$ 49,90 | 62,4% | 21 | R$ 1.047,80 |
| P09 | Porta-vaso de macramê | R$ 16,53 | R$ 28,37 | 63,2% | 22 | R$ 624,05 |
| P10 | Tapete de barbante redondo | R$ 67,35 | R$ 52,55 | 43,8% | 10 | R$ 525,49 |
| P11 | Cesto organizador de barbante | R$ 40,41 | R$ 24,49 | 37,7% | 11 | R$ 269,38 |
| P12 | Kit lembrancinha (10 chaveiros) | R$ 36,26 | R$ 82,74 | 69,5% | 11 | R$ 910,09 |
| P13 | Gorro de crochê | R$ 16,07 | R$ 33,83 | 67,8% | 45 | R$ 1.522,51 |
| P14 | Manta de bebê | R$ 53,55 | R$ 136,34 | 71,8% | 26 | R$ 3.544,97 |

Top 5 por **lucro total**: P14 (Manta de bebê), P13 (Gorro de crochê), P03 (Sousplat de crochê (unidade)), P08 (Painel de macramê pequeno), P07 (Chaveiro de crochê)

### Aba Materiais

| Código | Material | Comprado | Consumido | Estoque | Custo médio | Total gasto | Situação |
|---|---|---|---|---|---|---|---|
| M01 | Barbante cru 500 g | 102 | 98,7 | 3,3 rolo | R$ 26,94 | R$ 2.747,94 | OK |
| M02 | Fio de algodão 200 g | 140 | 130,5 | 9,5 novelo | R$ 14,08 | R$ 1.971,80 | OK |
| M03 | Linha para amigurumi 100 g | 150 | 141,1 | 8,9 novelo | R$ 8,84 | R$ 1.325,40 | OK |
| M04 | Enchimento de fibra | 6 | 5,02 | 0,98 kg | R$ 21,16 | R$ 126,98 | OK |
| M05 | Olhos de segurança | 60 | 41 | 19 par | R$ 0,88 | R$ 52,80 | OK |
| M06 | Argola de madeira | 50 | 43 | 7 unidade | R$ 3,06 | R$ 153,20 | OK |
| M07 | Alça de bolsa | 32 | 30 | 2 par | R$ 11,69 | R$ 374,20 | OK |
| M08 | Forro de tecido | 15 | 11,8 | 3,2 metro | R$ 17,19 | R$ 257,85 | OK |
| M09 | Zíper | 40 | 30 | 10 unidade | R$ 4,27 | R$ 170,70 | OK |
| M10 | Argola de chaveiro | 250 | 197 | 53 unidade | R$ 0,76 | R$ 191,00 | OK |
| M11 | Lã acrílica baby 100 g | 210 | 197,5 | 12,5 novelo | R$ 10,71 | R$ 2.249,30 | OK |

Top 5 por **gasto**: M01 (Barbante cru 500 g), M11 (Lã acrílica baby 100 g), M02 (Fio de algodão 200 g), M03 (Linha para amigurumi 100 g), M07 (Alça de bolsa)

## Etapa 2: depois do acompanhamento (janeiro a setembro de 2025)

### Totais

| Indicador | Valor |
|---|---|
| Pedidos / linhas de venda | 239 / 308 |
| Receita bruta | R$ 25.458,10 |
| Recebido | R$ 25.274,20 |
| A receber (fiado em aberto) | R$ 183,90 |
| Compras de material (109 entradas) | R$ 10.587,89 |
| Despesas (80 lançamentos) | R$ 2.627,64 |
| Projeção do ano (média x 12) | R$ 33.944,13 (41,9% do limite do MEI) |

### Aba Financas (por mês)

| Mês | Receita bruta | Recebido | A receber | Compras | Despesas | Resultado de caixa |
|---|---|---|---|---|---|---|
| 2025-01 | R$ 1.735,70 | R$ 1.735,70 | R$ 0,00 | R$ 1.225,40 | R$ 271,81 | R$ 238,49 |
| 2025-02 | R$ 2.018,50 | R$ 2.018,50 | R$ 0,00 | R$ 662,34 | R$ 264,24 | R$ 1.091,92 |
| 2025-03 | R$ 2.079,40 | R$ 2.079,40 | R$ 0,00 | R$ 954,82 | R$ 248,75 | R$ 875,83 |
| 2025-04 | R$ 2.272,80 | R$ 2.272,80 | R$ 0,00 | R$ 890,54 | R$ 287,90 | R$ 1.094,36 |
| 2025-05 | R$ 4.257,10 | R$ 4.192,20 | R$ 64,90 | R$ 1.529,57 | R$ 341,15 | R$ 2.321,48 |
| 2025-06 | R$ 3.589,00 | R$ 3.589,00 | R$ 0,00 | R$ 1.488,65 | R$ 307,87 | R$ 1.792,48 |
| 2025-07 | R$ 3.523,90 | R$ 3.523,90 | R$ 0,00 | R$ 1.310,28 | R$ 308,93 | R$ 1.904,69 |
| 2025-08 | R$ 3.592,40 | R$ 3.592,40 | R$ 0,00 | R$ 1.559,57 | R$ 317,26 | R$ 1.715,57 |
| 2025-09 | R$ 2.389,30 | R$ 2.270,30 | R$ 119,00 | R$ 966,72 | R$ 279,73 | R$ 1.023,85 |

### Aba Limite_MEI

| Mês | Receita bruta | Acumulado | % do limite de R$ 81.000,00 |
|---|---|---|---|
| 2025-01 | R$ 1.735,70 | R$ 1.735,70 | 2,14% |
| 2025-02 | R$ 2.018,50 | R$ 3.754,20 | 4,63% |
| 2025-03 | R$ 2.079,40 | R$ 5.833,60 | 7,20% |
| 2025-04 | R$ 2.272,80 | R$ 8.106,40 | 10,01% |
| 2025-05 | R$ 4.257,10 | R$ 12.363,50 | 15,26% |
| 2025-06 | R$ 3.589,00 | R$ 15.952,50 | 19,69% |
| 2025-07 | R$ 3.523,90 | R$ 19.476,40 | 24,04% |
| 2025-08 | R$ 3.592,40 | R$ 23.068,80 | 28,48% |
| 2025-09 | R$ 2.389,30 | R$ 25.458,10 | 31,43% |

### Aba Produtos

| Código | Produto | Custo de materiais | Lucro unitário | Margem | Unidades vendidas | Lucro total |
|---|---|---|---|---|---|---|
| P01 | Bolsa de crochê pequena | R$ 63,59 | R$ 26,31 | 29,3% | 20 | R$ 526,17 |
| P02 | Bolsa de crochê grande | R$ 95,29 | R$ 44,61 | 31,9% | 14 | R$ 624,47 |
| P03 | Sousplat de crochê (unidade) | R$ 8,08 | R$ 16,82 | 67,5% | 84 | R$ 1.412,85 |
| P04 | Jogo de porta-copos (4 un.) | R$ 7,07 | R$ 27,83 | 79,8% | 27 | R$ 751,51 |
| P05 | Amigurumi urso | R$ 20,33 | R$ 39,57 | 66,1% | 20 | R$ 791,35 |
| P06 | Amigurumi coelho | R$ 20,12 | R$ 34,78 | 63,4% | 25 | R$ 869,55 |
| P07 | Chaveiro de crochê | R$ 3,64 | R$ 11,26 | 75,6% | 90 | R$ 1.013,49 |
| P08 | Painel de macramê pequeno | R$ 30,00 | R$ 49,90 | 62,5% | 22 | R$ 1.097,83 |
| P09 | Porta-vaso de macramê | R$ 16,53 | R$ 28,37 | 63,2% | 23 | R$ 652,48 |
| P10 | Tapete de barbante redondo | R$ 67,34 | R$ 52,56 | 43,8% | 12 | R$ 630,76 |
| P11 | Cesto organizador de barbante | R$ 40,40 | R$ 24,50 | 37,7% | 14 | R$ 342,97 |
| P12 | Kit lembrancinha (10 chaveiros) | R$ 36,39 | R$ 82,61 | 69,4% | 14 | R$ 1.156,55 |
| P13 | Gorro de crochê | R$ 16,10 | R$ 33,80 | 67,7% | 49 | R$ 1.656,09 |
| P14 | Manta de bebê | R$ 53,67 | R$ 136,23 | 71,7% | 29 | R$ 3.950,55 |

Top 5 por **lucro total**: P14 (Manta de bebê), P13 (Gorro de crochê), P03 (Sousplat de crochê (unidade)), P12 (Kit lembrancinha (10 chaveiros)), P08 (Painel de macramê pequeno)

### Aba Materiais

| Código | Material | Comprado | Consumido | Estoque | Custo médio | Total gasto | Situação |
|---|---|---|---|---|---|---|---|
| M01 | Barbante cru 500 g | 114 | 109,7 | 4,3 rolo | R$ 26,93 | R$ 3.070,56 | OK |
| M02 | Fio de algodão 200 g | 150 | 143,5 | 6,5 novelo | R$ 14,13 | R$ 2.119,90 | OK |
| M03 | Linha para amigurumi 100 g | 170 | 159 | 11 novelo | R$ 8,87 | R$ 1.507,60 | OK |
| M04 | Enchimento de fibra | 8 | 5,65 | 2,35 kg | R$ 21,45 | R$ 171,60 | OK |
| M05 | Olhos de segurança | 60 | 45 | 15 par | R$ 0,88 | R$ 52,80 | OK |
| M06 | Argola de madeira | 50 | 45 | 5 unidade | R$ 3,06 | R$ 153,20 | OK |
| M07 | Alça de bolsa | 36 | 34 | 2 par | R$ 11,77 | R$ 423,68 | OK |
| M08 | Forro de tecido | 15 | 13 | 2 metro | R$ 17,19 | R$ 257,85 | OK |
| M09 | Zíper | 40 | 34 | 6 unidade | R$ 4,27 | R$ 170,70 | OK |
| M10 | Argola de chaveiro | 250 | 230 | 20 unidade | R$ 0,76 | R$ 191,00 | OK |
| M11 | Lã acrílica baby 100 g | 230 | 218,5 | 11,5 novelo | R$ 10,73 | R$ 2.469,00 | OK |

Top 5 por **gasto**: M01 (Barbante cru 500 g), M11 (Lã acrílica baby 100 g), M02 (Fio de algodão 200 g), M03 (Linha para amigurumi 100 g), M07 (Alça de bolsa)
