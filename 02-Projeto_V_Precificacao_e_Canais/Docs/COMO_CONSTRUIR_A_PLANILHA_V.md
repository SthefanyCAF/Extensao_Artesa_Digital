# Como construir `Precificacao_Artesa.xlsx` (11 passos)

Cada passo corresponde a uma versão gerada por `Src/construir_planilha_v.py --todas` e a um commit. Após cada passo, salve e rode o conferidor:
`python Tests/conferir_planilha.py <sua planilha>.xlsx`. Os números esperados estão em `Dados_Ficticios/Gabarito/ESPERADO.md`.

> As fórmulas abaixo estão em **português** (como o Excel mostra). Cores: **amarelo** = a artesã preenche; **cinza** = automático.

| Passo | Abas criadas/alteradas | O que fazer | Conferência |
|---|---|---|---|
| 1 | `Parametros`, `Produtos`, `Materiais` | Digite os parâmetros (valor da hora R$ 8,00; margem 20%; taxa 2,5%; 80 horas/mês; embalagem R$ 0,90; teto 15%; limite do MEI R$ 81.000). Custos fixos: internet R$ 64,90, DAS R$ 82,05, divulgação R$ 30,00. `B14 =SOMA(B11:B13)` e `B15 =B14/B5` (custo fixo por hora = R$ 2,2119). Importe `Referencia/produtos.csv` e `materiais.csv` | `B14` = R$ 176,95 |
| 2 | `Compras_Hist`, `Materiais` | Importe as 80 compras. Em `Materiais`: custo médio atual `=SEERRO(SOMASE(compras;cód;valor)/SOMASE(compras;cód;qtd);F2)`, variação `=G2/F2-1`, situação `=SE(H2>0,08;"ENCARECENDO";"ok")` | Barbante: R$ 29,44 (+9,3% sobre o cap. IV) |
| 3 | `Ficha_Tecnica` | Importe `ficha_tecnica.csv`. Custo da linha: `=C2*PROCV(B2;Materiais!$A$2:$G$12;7;FALSO)` | Soma das linhas da bolsa pequena = R$ 66,37 |
| 4 | `Calculadora` (custos) | Material `=SOMASE(Ficha_Tecnica!A:A;A2;Ficha_Tecnica!D:D)`; mão de obra `=C2/60*Parametros!$B$2`; fixos `=C2/60*Parametros!$B$15`; embalagem `=Parametros!$B$6`; custo total `=SOMA(D2:G2)` | Bolsa pequena: custo total R$ 108,12 |
| 5 | `Calculadora` (preços) | Margem real `=(I2*(1-taxa)-H2)/I2`; sugerido `=ARREDONDAR.PARA.CIMA(H2/(1-taxa-margem);0)-0,1`; aplicado `=SE(K2<=I2;I2;MÁXIMO(I2;MÍNIMO(K2;ARREDONDAR.PARA.BAIXO(I2*(1+teto)+0,1;0)-0,1)))`; margem nova; reajuste %; situação; formatação condicional | 7 produtos "REAJUSTAR" |
| 6 | `Simulador` | Lista suspensa com os produtos (`Dados > Validação de Dados > Lista`). Busque cada custo com `ÍNDICE`/`CORRESP` | Bolsa pequena: preço aplicado R$ 102,90 |
| 7 | `Vendas_Hist`, `Ranking` | Importe as 252 linhas. Valor `=D*E`. Ranking: unidades `=SOMASE(...)`, sobra estimada, posição `=ORDEM(C2;C$2:C$15)` | Sousplat em 1º com 104 unidades |
| 8 | `Vendas_Origem`, `Tempo_Canais` | Importe as 20 linhas de venda e as 31 de tempo. Coluna "1ª linha do pedido" `=SE(COUNTIF($A$2:A2;A2)=1;1;0)` serve para contar pedidos | |
| 9 | `Origem_Vendas` | `SOMASES` por canal; receita por hora `=SE(G2=0;"sem tempo registrado";D2/(G2/60))`; bloco antes x depois; gráfico de colunas da receita | Receita total R$ 1.648,10; 15 pedidos |
| 10 | `Limite_MEI_2026` | Receita mensal (jan a set/2025 vem do cap. IV; o resto por `SOMASES` nas duas abas de vendas); acumulado do ano; projeções; situação | 2025 = R$ 36.945,70 |
| 11 | `Feedback`, `Indicadores`, validações e proteção | Notas de 1 a 5 (validação de dados); indicadores com meta; listas suspensas de origem e pagamento; proteger abas de resumo **sem senha** | 261 conferências, 0 divergências |

## Por que cada fórmula
- **Margem sobre o preço** (e não sobre o custo): `(preço × (1 - taxa) - custo) / preço`. Responde "de cada R$ 100 que a cliente paga, quanto sobra depois de tudo".
- **Preço sugerido** = custo ÷ (1 - taxa - margem). Dá o preço que, depois da taxa, deixa exatamente a margem desejada; arredonda para cima até terminar em `,90`.
- **Preço aplicado** nunca baixa o preço e nunca sobe mais que o teto por ciclo.
