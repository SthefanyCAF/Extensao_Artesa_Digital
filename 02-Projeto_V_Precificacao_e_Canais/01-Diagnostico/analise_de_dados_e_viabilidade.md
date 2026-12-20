# Etapa 1: Análise de Dados e Viabilidade

> Dados **fictícios** (Ateliê Ponto Feito). Números conferem com `Dados_Ficticios/Gabarito/ESPERADO.md`. Gráficos em `../Docs/imagens/`.

## Pergunta que esta etapa responde
**O que os números do Projeto IV já dizem sobre o negócio, e onde vale a pena investir o tempo da artesã agora?**
Em vez de começar pelas redes sociais, começamos pelos dados que ela já tinha: a planilha do Projeto IV, continuada até 09/04/2026.

## O que foi analisado
| Fonte | O que contém |
|---|---|
| `Controle_Artesa.xlsx` (cap. IV) | Janeiro a setembro de 2025: vendas, compras, despesas, custo por produto |
| `Dados_Ficticios/Historico/` | Continuação: outubro de 2025 a 09/04/2026 (252 linhas de venda em 189 pedidos, 80 compras de material, 64 despesas) |

## Achado 1: o que mais sai não é o que mais sobra
Ranking por unidades vendidas no histórico continuado (preços antigos), com a **sobra estimada** (preço menos todos os custos, inclusive o trabalho):

| Posição | Produto | Unidades | Receita | Sobra estimada |
|---|---|---|---|---|
| 1 | Sousplat de crochê | 104 | R$ 2.589,60 | R$ 716,15 |
| 2 | Chaveiro de crochê | 103 | R$ 1.534,70 | R$ 574,94 |
| 3 | Amigurumi coelho | 28 | R$ 1.537,20 | R$ 124,12 |
| 7 | Bolsa de crochê pequena | 18 | R$ 1.618,20 | **-R$ 368,42** |
| 9 | Bolsa de crochê grande | 16 | R$ 2.238,40 | **-R$ 568,43** |
| 11 | Tapete de barbante redondo | 9 | R$ 1.079,10 | **-R$ 77,95** |

As bolsas e o tapete **geram faturamento alto, mas, contando o trabalho da artesã, vendem abaixo do custo**. Quem olha só a receita acha que são os melhores produtos (as bolsas estão entre as maiores receitas). Este é o achado central que motiva a calculadora.

![Sobra estimada por produto](../Docs/imagens/grafico_ranking_sobra.png)

## Achado 2: o barbante está encarecendo
Comparando o custo médio das compras de out/2025 a 09/04/2026 com o do capítulo IV (jan a set/2025):

| Material | Custo médio no cap. IV | Custo médio atual | Variação |
|---|---|---|---|
| Barbante cru 500 g (M01) | R$ 26,93 | R$ 29,44 | **+9,3%** (acima do alerta de 8%) |
| Os outros 10 materiais | | | de +2,3% a +5,8% |

O barbante pesa em tapete, cesto, painel e sousplat. Ele sobe, o preço de venda não: a margem some sem a artesã perceber.

## Achado 3: o ritmo do ano e o limite do MEI
O ano de 2025 fechou em **R$ 36.945,70 (45,6% do limite de R$ 81.000,00)**. Reajustar preços aumenta a receita bruta, então a análise de viabilidade inclui a aba `Limite_MEI_2026`: mesmo no teste de estresse, a projeção de 2026 fica em 49,5% do limite. Folga confortável, mas acompanhada todo mês.

## Decisão dos canais: WhatsApp Business e Instagram
Critérios (nota de 1 a 3, 3 = melhor para este caso):

| Critério | WhatsApp Business | Instagram | Marketplace | Loja virtual própria |
|---|---|---|---|---|
| Custo para começar | 3 (grátis) | 3 (grátis) | 2 (comissão) | 1 (mensalidade) |
| A artesã já usa no dia a dia | 3 | 2 | 1 | 1 |
| Funciona bem no celular (preferência dela) | 3 | 3 | 2 | 1 |
| Mostra o produto e o processo | 2 | 3 | 2 | 3 |
| Conversa direta para fechar o pedido | 3 | 2 | 1 | 1 |
| Tempo de manutenção por dia | 2 | 2 | 2 | 1 |
| **Total** | **16** | **15** | 10 | 8 |

**Escolha:** WhatsApp Business (fechar a venda) + Instagram (ser encontrada). Marketplace e loja própria ficam para depois: custo e manutenção não cabem no tempo disponível. As notas são um **julgamento do projeto**, não uma medição.

## Viabilidade em uma frase
Viável porque (a) os dados já existem, (b) os dois canais são gratuitos e já cabem no celular, e (c) o risco do limite do MEI está sob controle. O risco principal é **tempo**, medido na etapa 4.
