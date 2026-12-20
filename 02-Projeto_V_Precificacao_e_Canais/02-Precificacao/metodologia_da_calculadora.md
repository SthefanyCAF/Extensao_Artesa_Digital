# Etapa 2 (parte 1): A calculadora de preços

> Dados **fictícios**. Planilha: [`Precificacao_Artesa.xlsx`](./Precificacao_Artesa.xlsx) (abas `Parametros`, `Materiais`, `Ficha_Tecnica`, `Calculadora`, `Simulador`).

## A ideia
Antes, a artesã definia o preço "por intuição": olhava o preço dos outros e acrescentava um pouco. A calculadora muda a pergunta: **"quanto custa de verdade fazer esta peça, incluindo o meu trabalho, e quanto quero que sobre?"**

## O que entra no custo de cada peça
| Parte do custo | Como é calculado | Exemplo: Bolsa de crochê pequena (4 h de trabalho) |
|---|---|---|
| Material (custos variáveis) | Soma de quantidade × custo médio de cada material da ficha técnica | R$ 66,37 |
| Mão de obra (tempo) | horas × valor da hora (R$ 8,00) | R$ 32,00 |
| Custos fixos rateados | horas × custo fixo por hora (R$ 176,95 ÷ 80 h = R$ 2,2119) | R$ 8,85 |
| Embalagem | R$ 0,90 por peça | R$ 0,90 |
| **Custo total** | soma | **R$ 108,12** |
| Taxa de transação digital | 2,5% do preço de venda (entra na conta do preço) | |

Os **custos fixos** são os que existem mesmo sem vender: internet e celular (R$ 64,90), DAS do MEI em 2026 (R$ 82,05) e divulgação média (R$ 30,00).

## Do custo ao preço
```text
Margem real     = (preço x (1 - taxa) - custo total) / preço
Preço sugerido  = custo total / (1 - taxa - margem desejada)      (arredondado para cima, terminando em ,90)
Preço aplicado  = preço atual, se o sugerido for menor ou igual
                  senão, o menor entre o sugerido e o teto de reajuste (preço atual + 15%, terminando em ,90)
```
Bolsa pequena: sugerido = R$ 108,12 ÷ (1 - 0,025 - 0,20) = R$ 139,51, que sobe para **R$ 139,90**. Como o preço atual é R$ 89,90 e o teto de 15% dá **R$ 102,90**, esse é o preço aplicado no 1º ciclo. A margem real passa de **-22,8% para -7,6%**; ainda negativa, e por isso a bolsa precisa de **4 ciclos** até o preço sugerido.

## Por que um teto de reajuste
Subir 56% de uma vez (de R$ 89,90 para R$ 139,90) assustaria a clientela. O teto de 15% por ciclo faz o reajuste ser **gradual**, e cada ciclo é uma chance de observar a reação das clientes. A calculadora **nunca baixa** um preço: quando o preço sugerido é menor que o atual (sousplat, porta-copos, chaveiro e kit lembrancinha), a diferença é **folga para promoções**.

## Resultado da 1ª rodada (dados fictícios)
| Situação | Produtos | Qtd |
|---|---|---|
| Margem real já na meta de 20% | Sousplat, Porta-copos, Chaveiro, Painel de macramê, Porta-vaso, Kit lembrancinha, Gorro | 7 |
| A reajustar | Bolsa pequena, Bolsa grande, Urso, Coelho, Tapete, Cesto, Manta | 7 |
| Dentro da meta depois do 1º ciclo (com teto) | Os 7 acima + Manta de bebê (chega a 20,3%); urso (19,9%) e coelho (19,4%) ficam quase na meta | 8 |
| Ciclos até o preço sugerido (custos constantes) | Bolsas e tapete: 3 a 4; urso, coelho e cesto: 2; manta: 1 | |

![Margem real antes e depois](../Docs/imagens/grafico_margem_antes_depois.png)

## Como usar no dia a dia
1. **Mudou o preço do barbante?** Lance a compra em `Compras_Hist`: o custo médio e todos os preços se recalculam.
2. **Quer um preço para uma peça nova?** Use o `Simulador`: escolha a peça (ou copie a ficha técnica de uma parecida), veja o custo e a sobra por peça.
3. **Fim de cada ciclo:** olhe a coluna `Situação` e `Reajuste`, decida com calma e atualize a coluna "Preço de venda atual" em `Produtos`.

## Limites desta calculadora
- Não prevê a reação da clientela ao preço novo.
- O valor da hora e as horas por mês são decisões da artesã; mudar um deles muda todos os preços.
- Usa o **custo médio** das compras do período: se o preço do material sobe depressa, o custo médio atrasa em relação ao custo de reposição.
