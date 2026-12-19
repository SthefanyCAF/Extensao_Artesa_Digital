# Análise: produtos mais lucrativos e materiais que pesam no custo

> **Dados fictícios** (base de janeiro a setembro de 2025 do Ateliê Ponto Feito). Os números vêm do gabarito
> (`../Dados_Ficticios/Gabarito/ESPERADO.md`, etapa 2) e são **uma demonstração do que a planilha mostra**, não resultados de uma pessoa real.

## 1. Quais produtos deixam mais dinheiro?
"Lucro" aqui é **preço de venda menos o custo dos materiais**. O tempo de trabalho entra na seção 4.

| # | Produto | Unidades vendidas | Lucro por unidade | Margem | Lucro total |
|---|---|---|---|---|---|
| 1 | Manta de bebê | 29 | R$ 136,23 | 71,7% | **R$ 3.950,55** |
| 2 | Gorro de crochê | 49 | R$ 33,80 | 67,7% | R$ 1.656,09 |
| 3 | Sousplat de crochê (unidade) | 84 | R$ 16,82 | 67,5% | R$ 1.412,85 |
| 4 | Kit lembrancinha (10 chaveiros) | 14 | R$ 82,61 | 69,4% | R$ 1.156,55 |
| 5 | Painel de macramê pequeno | 22 | R$ 49,90 | 62,5% | R$ 1.097,83 |

**Leitura:** a manta de bebê vendeu só 29 unidades, mas deixa mais do que qualquer outro produto, porque cada unidade rende muito.
O sousplat e o chaveiro (90 unidades) **vendem mais**, mas cada um rende pouco. **Vender muito não é o mesmo que lucrar muito.**

## 2. Onde a margem é menor?
| Produto | Preço | Custo de materiais | Margem |
|---|---|---|---|
| Bolsa de crochê pequena | R$ 89,90 | R$ 63,59 | 29,3% |
| Bolsa de crochê grande | R$ 139,90 | R$ 95,29 | 31,9% |
| Cesto organizador de barbante | R$ 64,90 | R$ 40,40 | 37,7% |
| Tapete de barbante redondo | R$ 119,90 | R$ 67,34 | 43,8% |

As duas bolsas somam 34 unidades e **R$ 1.150,64** de lucro, menos do que o gorro sozinho. Nelas, o material (fio, alça, forro e zíper) consome cerca de
70% do preço.
Já o jogo de porta-copos (79,8%) e o chaveiro (75,6%) têm as maiores margens.

## 3. Quais materiais pesam mais nas compras?
Compras de janeiro a setembro: **R$ 10.587,89**.

| # | Material | Total gasto | % das compras |
|---|---|---|---|
| 1 | Barbante cru 500 g | R$ 3.070,56 | 29,0% |
| 2 | Lã acrílica baby 100 g | R$ 2.469,00 | 23,3% |
| 3 | Fio de algodão 200 g | R$ 2.119,90 | 20,0% |
| 4 | Linha para amigurumi 100 g | R$ 1.507,60 | 14,2% |
| 5 | Alça de bolsa | R$ 423,68 | 4,0% |

**Os três primeiros materiais (barbante, lã e fio de algodão) respondem por R$ 7.659,46, ou 72,3% de tudo o que se compra.**
Negociar preço ou comprar em maior quantidade nesses três faz mais efeito do que nos outros oito somados.

## 4. E o tempo de trabalho? (lucro por hora)
O cadastro tem o tempo de produção de cada peça. Dividindo o lucro unitário pelas horas, aparece algo que a margem esconde:

| Produto | Tempo | Lucro unitário | Lucro por hora |
|---|---|---|---|
| Jogo de porta-copos (4 un.) | 60 min | R$ 27,83 | R$ 27,83 |
| Chaveiro de crochê | 25 min | R$ 11,26 | R$ 27,03 |
| Sousplat de crochê | 45 min | R$ 16,82 | R$ 22,43 |
| Kit lembrancinha | 240 min | R$ 82,61 | R$ 20,65 |
| Manta de bebê | 600 min | R$ 136,23 | R$ 13,62 |
| Tapete de barbante redondo | 300 min | R$ 52,56 | R$ 10,51 |
| Bolsa de crochê pequena | 240 min | R$ 26,31 | **R$ 6,58** |
| Bolsa de crochê grande | 420 min | R$ 44,61 | **R$ 6,37** |

A manta tem a maior margem entre as peças grandes, mas cada manta leva 10 horas. As **bolsas rendem pouco por hora trabalhada**.
Esse cálculo não está na planilha original (é um exercício extra: adicione uma coluna `Lucro por hora` com `=G2/(E2/60)` na aba `Produtos`).

## 5. Simulação de ajuste de preços (para conversar, não para recomendar)
Mantendo as mesmas quantidades vendidas e o mesmo custo de material:

| Produto | Preço atual → simulado | Lucro por unidade | Margem | Receita extra no período |
|---|---|---|---|---|
| Bolsa de crochê pequena | R$ 89,90 → R$ 99,90 | R$ 26,31 → R$ 36,31 | 29,3% → 36,3% | + R$ 200,00 (20 un.) |
| Cesto organizador de barbante | R$ 64,90 → R$ 69,90 | R$ 24,50 → R$ 29,50 | 37,7% → 42,2% | + R$ 70,00 (14 un.) |
| Tapete de barbante redondo | R$ 119,90 → R$ 129,90 | R$ 52,56 → R$ 62,56 | 43,8% → 48,2% | + R$ 120,00 (12 un.) |

**Cuidados:** a simulação supõe que as vendas não caem com o preço novo, o que pode não acontecer; o preço também depende do mercado e do valor que a
artesã dá ao próprio trabalho. A decisão é dela.

## 6. Decisões possíveis (exemplos)
1. Testar um preço maior nas bolsas, ou repensar o modelo para usar menos material.
2. Dar destaque à manta de bebê e ao gorro nos meses frios (os dois vendem mais de abril a setembro).
3. Pesquisar preço e comprar com mais folga barbante, lã e fio de algodão.
4. Manter chaveiro e sousplat como "produtos de entrada", sabendo que rendem pouco por unidade.
5. Conferir a aba `Limite_MEI` todo mês (a base fictícia está em 31,43% do limite em setembro).

## 7. O limite do MEI nesta análise
Receita bruta de janeiro a setembro: **R$ 25.458,10**, ou **31,43%** do limite de R$ 81.000,00. A projeção do ano (média × 12) é de
**R$ 33.944,13**, ou **41,9%** do limite, com folga. Subir preços **aumenta a receita**, então vale refazer a projeção depois de qualquer reajuste.
A aba existe para acompanhar e planejar, nunca para deixar de registrar uma venda.
