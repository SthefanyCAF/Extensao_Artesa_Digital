# Números esperados do Projeto V (gabarito)

> Dados **fictícios**, gerados por `Src/gerar_dados_v.py` (semente 42). Use estes números para conferir a sua planilha.
> Conferência automática: `python Tests/conferir_planilha.py 02-Precificacao/Precificacao_Artesa.xlsx` (salve a planilha no Excel antes).

## Contagens dos arquivos

| Arquivo | Linhas de dados |
|---|---|
| `Historico/vendas_out2025_a_abr2026.csv` | 252 (em 189 pedidos) |
| `Historico/compras_out2025_a_abr2026.csv` | 80 |
| `Historico/despesas_out2025_a_abr2026.csv` | 64 |
| `Monitoramento/vendas_15_dias.csv` | 20 (em 15 pedidos) |
| `Monitoramento/tempo_por_canal.csv` | 31 |

## Parâmetros usados na calculadora

| Parâmetro | Valor |
|---|---|
| Valor da hora de trabalho | R$ 8,00 |
| Margem desejada | 20,0% |
| Taxa de transação digital | 2,5% |
| Horas produtivas por mês | 80 |
| Embalagem por unidade | R$ 0,90 |
| Teto de reajuste por ciclo | 15% |
| Custos fixos por mês | R$ 176,95 (R$ 2,2119 por hora) |

## Aba Materiais: custo médio atual x capítulo IV

| Código | Material | Custo médio atual | Custo médio no cap. IV | Variação | Encarecendo (> 8%)? |
|---|---|---|---|---|---|
| M01 | Barbante cru 500 g | R$ 29,44 | R$ 26,93 | 9,3% | SIM |
| M02 | Fio de algodão 200 g | R$ 14,77 | R$ 14,13 | 4,5% | NÃO |
| M03 | Linha para amigurumi 100 g | R$ 9,24 | R$ 8,87 | 4,2% | NÃO |
| M04 | Enchimento de fibra | R$ 22,54 | R$ 21,45 | 5,1% | NÃO |
| M05 | Olhos de segurança | R$ 0,90 | R$ 0,88 | 2,3% | NÃO |
| M06 | Argola de madeira | R$ 3,16 | R$ 3,06 | 3,2% | NÃO |
| M07 | Alça de bolsa | R$ 12,16 | R$ 11,77 | 3,3% | NÃO |
| M08 | Forro de tecido | R$ 18,19 | R$ 17,19 | 5,8% | NÃO |
| M09 | Zíper | R$ 4,45 | R$ 4,27 | 4,3% | NÃO |
| M10 | Argola de chaveiro | R$ 0,79 | R$ 0,76 | 3,7% | NÃO |
| M11 | Lã acrílica baby 100 g | R$ 11,33 | R$ 10,73 | 5,5% | NÃO |

## Aba Calculadora

| Código | Produto | Material | Mão de obra | Fixos | Custo total | Preço atual | Margem real atual | Preço sugerido | Preço aplicado | Margem nova | Situação |
|---|---|---|---|---|---|---|---|---|---|---|---|
| P01 | Bolsa de crochê pequena | R$ 66,37 | R$ 32,00 | R$ 8,85 | R$ 108,12 | R$ 89,90 | -22,8% | R$ 139,90 | R$ 102,90 | -7,6% | REAJUSTAR |
| P02 | Bolsa de crochê grande | R$ 99,55 | R$ 56,00 | R$ 15,48 | R$ 171,93 | R$ 139,90 | -25,4% | R$ 221,90 | R$ 159,90 | -10,0% | REAJUSTAR |
| P03 | Sousplat de crochê (unidade) | R$ 8,83 | R$ 6,00 | R$ 1,66 | R$ 17,39 | R$ 24,90 | 27,7% | R$ 22,90 | R$ 24,90 | 27,7% | OK |
| P04 | Jogo de porta-copos (4 un.) | R$ 7,38 | R$ 8,00 | R$ 2,21 | R$ 18,50 | R$ 34,90 | 44,5% | R$ 23,90 | R$ 34,90 | 44,5% | OK |
| P05 | Amigurumi urso | R$ 21,19 | R$ 24,00 | R$ 6,64 | R$ 52,72 | R$ 59,90 | 9,5% | R$ 68,90 | R$ 67,90 | 19,9% | REAJUSTAR |
| P06 | Amigurumi coelho | R$ 20,96 | R$ 21,33 | R$ 5,90 | R$ 49,09 | R$ 54,90 | 8,1% | R$ 63,90 | R$ 62,90 | 19,4% | REAJUSTAR |
| P07 | Chaveiro de crochê | R$ 3,79 | R$ 3,33 | R$ 0,92 | R$ 8,95 | R$ 14,90 | 37,5% | R$ 11,90 | R$ 14,90 | 37,5% | OK |
| P08 | Painel de macramê pequeno | R$ 32,61 | R$ 20,00 | R$ 5,53 | R$ 59,03 | R$ 79,90 | 23,6% | R$ 76,90 | R$ 79,90 | 23,6% | OK |
| P09 | Porta-vaso de macramê | R$ 17,88 | R$ 12,00 | R$ 3,32 | R$ 34,10 | R$ 44,90 | 21,5% | R$ 44,90 | R$ 44,90 | 21,5% | OK |
| P10 | Tapete de barbante redondo | R$ 73,60 | R$ 40,00 | R$ 11,06 | R$ 125,56 | R$ 119,90 | -7,2% | R$ 162,90 | R$ 136,90 | 5,8% | REAJUSTAR |
| P11 | Cesto organizador de barbante | R$ 44,16 | R$ 16,00 | R$ 4,42 | R$ 65,49 | R$ 64,90 | -3,4% | R$ 84,90 | R$ 73,90 | 8,9% | REAJUSTAR |
| P12 | Kit lembrancinha (10 chaveiros) | R$ 37,91 | R$ 32,00 | R$ 8,85 | R$ 79,65 | R$ 119,00 | 30,6% | R$ 102,90 | R$ 119,00 | 30,6% | OK |
| P13 | Gorro de crochê | R$ 16,99 | R$ 16,00 | R$ 4,42 | R$ 38,31 | R$ 49,90 | 20,7% | R$ 49,90 | R$ 49,90 | 20,7% | OK |
| P14 | Manta de bebê | R$ 56,63 | R$ 80,00 | R$ 22,12 | R$ 159,65 | R$ 189,90 | 13,4% | R$ 206,90 | R$ 206,90 | 20,3% | REAJUSTAR |

Produtos com margem real dentro da meta ANTES: **7 de 14**; a reajustar: **7**; dentro da meta DEPOIS do reajuste (com teto): **8 de 14**.

## Aba Ranking (histórico out/2025 a 09/04/2026, preços antigos)

| Posição (unidades) | Código | Produto | Unidades | Receita | Sobra estimada |
|---|---|---|---|---|---|
| 1 | P03 | Sousplat de crochê (unidade) | 104 | R$ 2.589,60 | R$ 716,15 |
| 2 | P07 | Chaveiro de crochê | 103 | R$ 1.534,70 | R$ 574,94 |
| 3 | P06 | Amigurumi coelho | 28 | R$ 1.537,20 | R$ 124,12 |
| 4 | P04 | Jogo de porta-copos (4 un.) | 25 | R$ 872,50 | R$ 388,29 |
| 4 | P05 | Amigurumi urso | 25 | R$ 1.497,50 | R$ 141,97 |
| 6 | P09 | Porta-vaso de macramê | 19 | R$ 853,10 | R$ 183,83 |
| 7 | P01 | Bolsa de crochê pequena | 18 | R$ 1.618,20 | R$ -368,42 |
| 8 | P11 | Cesto organizador de barbante | 17 | R$ 1.103,30 | R$ -37,55 |
| 9 | P02 | Bolsa de crochê grande | 16 | R$ 2.238,40 | R$ -568,43 |
| 10 | P08 | Painel de macramê pequeno | 11 | R$ 878,90 | R$ 207,54 |
| 11 | P10 | Tapete de barbante redondo | 9 | R$ 1.079,10 | R$ -77,95 |
| 11 | P12 | Kit lembrancinha (10 chaveiros) | 9 | R$ 1.071,00 | R$ 327,34 |
| 13 | P13 | Gorro de crochê | 7 | R$ 349,30 | R$ 72,37 |
| 14 | P14 | Manta de bebê | 5 | R$ 949,50 | R$ 127,50 |

## Aba Origem_Vendas (10/04 a 24/04/2026)

| Canal | Pedidos | Unidades | Receita | % da receita | Ticket médio | Minutos investidos | Receita por hora |
|---|---|---|---|---|---|---|---|
| WhatsApp | 5 | 11 | R$ 411,90 | 25,0% | R$ 82,38 | 465 | R$ 53,15 |
| Instagram | 4 | 9 | R$ 444,10 | 26,9% | R$ 111,03 | 655 | R$ 40,68 |
| Feira local | 3 | 5 | R$ 418,50 | 25,4% | R$ 139,50 | 240 | R$ 104,62 |
| Indicação | 2 | 2 | R$ 343,80 | 20,9% | R$ 171,90 | 0 | sem tempo registrado |
| Encomenda presencial | 1 | 2 | R$ 29,80 | 1,8% | R$ 29,80 | 0 | sem tempo registrado |

Receita total dos 15 dias de monitoramento: **R$ 1.648,10** (15 pedidos).

### Antes x depois (15 dias cada)

| Período | Pedidos | Unidades | Receita |
|---|---|---|---|
| Antes (26/03 a 09/04) | 14 | 28 | R$ 1.336,30 |
| Depois (10/04 a 24/04) | 15 | 29 | R$ 1.648,10 |
| Variação da receita | | | 23,3% |

## Aba Limite_MEI_2026

| Mês | Receita bruta |
|---|---|
| 2025-01 | R$ 1.735,70 |
| 2025-02 | R$ 2.018,50 |
| 2025-03 | R$ 2.079,40 |
| 2025-04 | R$ 2.272,80 |
| 2025-05 | R$ 4.257,10 |
| 2025-06 | R$ 3.589,00 |
| 2025-07 | R$ 3.523,90 |
| 2025-08 | R$ 3.592,40 |
| 2025-09 | R$ 2.389,30 |
| 2025-10 | R$ 4.006,40 |
| 2025-11 | R$ 3.506,00 |
| 2025-12 | R$ 3.975,20 |
| 2026-01 | R$ 1.748,60 |
| 2026-02 | R$ 1.645,50 |
| 2026-03 | R$ 2.158,00 |
| 2026-04 | R$ 2.780,70 |

- Total de 2025: **R$ 36.945,70** (45,61% do limite de R$ 81.000,00).
- Acumulado de 2026 até 24/04: **R$ 8.332,80** (10,29% do limite).
- Projeção de 2026 no ritmo do ano (114 dias): **R$ 26.679,58** (32,9% do limite).
- Projeção de 2026 se TODO o ano tivesse o ritmo dos 15 dias de monitoramento (teste de estresse): **R$ 40.103,77** (49,5% do limite).

## Aba Feedback

Média antes: **1,4** · média depois: **4,4** (valores de demonstração).
