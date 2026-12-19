# Etapa 2: Desenvolvimento e Personalização — estrutura da planilha

O arquivo `Controle_Artesa.xlsx` reúne tudo em abas com nomes que fazem sentido no dia a dia do artesanato
(como "Entrada de Materiais" e "Vendas", do relatório). O passo a passo de construção está em
[`../Docs/COMO_CONSTRUIR_A_PLANILHA.md`](../Docs/COMO_CONSTRUIR_A_PLANILHA.md).

> A planilha pronta, [`Controle_Artesa.xlsx`](./Controle_Artesa.xlsx), usa **dados fictícios** (`../Dados_Ficticios/`).
> Ela foi **gerada por um script** ([`../Src/construir_planilha.py`](../Src/construir_planilha.py)), em 12 versões (uma para cada passo do guia), e o guia explica como montá-la **à mão**, aba por aba.
> Os números esperados estão em `../Dados_Ficticios/Gabarito/ESPERADO.md`.

## Abas

| Aba | Para que serve | Quem preenche |
|---|---|---|
| `Produtos` | Cadastro de produtos, preço e, calculados, custo, lucro, margem, unidades vendidas e lucro total | Cadastro: ela. Cálculos: fórmulas |
| `Materiais` | Cadastro de materiais e, calculados, custo médio, comprado, consumido, estoque e alerta "COMPRAR" | Cadastro: ela. Cálculos: fórmulas |
| `Ficha_Tecnica` | Quanto de cada material vai em 1 unidade de cada produto | Ela (uma vez) |
| `Entrada_Materiais` | Compras de material (data, material, quantidade, valor) | Ela, a cada compra |
| `Vendas` | Uma linha por produto vendido; o preço vem sozinho | Ela, a cada venda |
| `Despesas` | DAS, internet, taxa de feira, embalagem, entrega, divulgação, taxa de maquininha | Ela, a cada gasto |
| `Financas` | Resumo mês a mês: receita, recebido, a receber, compras, despesas e resultado de caixa | Automática |
| `Limite_MEI` | Receita acumulada no ano, % do limite de R$ 81.000,00, semáforo e projeção | Automática |
| `Analise` | Top 5 produtos por lucro total e top 5 materiais por gasto | Automática |
| `DePara_*` (4 abas) | Tabelas auxiliares da migração do caderno (podem ser ocultadas depois) | Só na migração |
| `Caderno_*` (3 abas) | Cópia do caderno com colunas de limpeza (só na migração) | Só na migração |

## Colunas (os títulos precisam ser exatamente estes: o conferidor procura por eles)

| Aba | Colunas |
|---|---|
| `Produtos` | A Código · B Produto · C Categoria · D Preço de venda · E Tempo (min) · F Custo de materiais · G Lucro unitário · H Margem · I Unidades vendidas · J Lucro total |
| `Materiais` | A Código · B Material · C Unidade · D Estoque mínimo · E Custo médio · F Comprado · G Consumido · H Estoque · I Situação · J Total gasto |
| `Ficha_Tecnica` | A Cód. produto · B Cód. material · C Qtd por unidade · D Custo da linha · E Unidades vendidas · F Consumo total |
| `Entrada_Materiais` | A Data · B Mês · C Cód. material · D Material · E Qtd · F Valor total · G Custo unitário · H Fornecedor |
| `Vendas` | A Pedido · B Data · C Mês · D Cód. produto · E Produto · F Qtd · G Preço unitário · H Total · I Forma de pagamento · J Situação · K Cliente |
| `Despesas` | A Data · B Mês · C Categoria · D Descrição · E Valor |
| `Financas` | A Mês · B Receita bruta · C Recebido · D A receber · E Compras de material · F Despesas · G Resultado de caixa |
| `Limite_MEI` | Parâmetros em B3:B5; tabela a partir da linha 7: A Mês · B Receita bruta · C Acumulado · D % do limite · E Situação; resumo em A21:B26 |

## Como as abas se ligam

```mermaid
flowchart LR
    EM["Entrada_Materiais"] --> MT["Materiais<br/>(custo médio, estoque)"]
    VD["Vendas"] --> FT["Ficha_Tecnica<br/>(unidades vendidas, consumo)"]
    FT --> MT
    MT --> FT
    FT --> PR["Produtos<br/>(custo, lucro, margem)"]
    VD --> PR
    VD --> FN["Financas"]
    EM --> FN
    DS["Despesas"] --> FN
    VD --> LM["Limite_MEI"]
    PR --> AN["Analise"]
    MT --> AN
```

(O custo médio do material alimenta a ficha técnica, e o consumo calculado na ficha alimenta o estoque. Não há referência circular,
porque cada coluna usa colunas diferentes.)

## Fórmulas principais (Excel em português; separador de argumentos é `;`)

| Onde | Fórmula (linha 2) | O que faz |
|---|---|---|
| `Vendas!C` | `=DATA(ANO(B2);MÊS(B2);1)` | Primeiro dia do mês da venda |
| `Vendas!E` | `=SEERRO(PROCV(D2;Produtos!$A:$D;2;0);"")` | Nome do produto a partir do código |
| `Vendas!G` | `=SEERRO(PROCV(D2;Produtos!$A:$D;4;0);0)` | Preço de venda a partir do código |
| `Vendas!H` | `=F2*G2` | Total da linha |
| `Entrada_Materiais!G` | `=SE(E2>0;F2/E2;0)` | Custo por unidade comprada |
| `Materiais!E` | `=SEERRO(SOMASE(Entrada_Materiais!$C:$C;$A2;Entrada_Materiais!$F:$F)/SOMASE(Entrada_Materiais!$C:$C;$A2;Entrada_Materiais!$E:$E);0)` | Custo médio (valor total ÷ quantidade comprada) |
| `Materiais!G` | `=SOMASE(Ficha_Tecnica!$B:$B;$A2;Ficha_Tecnica!$F:$F)` | Quanto do material foi consumido pelas vendas |
| `Materiais!I` | `=SE(H2<D2;"COMPRAR";"OK")` | Alerta de estoque baixo |
| `Ficha_Tecnica!D` | `=C2*SEERRO(PROCV(B2;Materiais!$A:$E;5;0);0)` | Custo daquele material em 1 unidade do produto |
| `Produtos!F` | `=SOMASE(Ficha_Tecnica!$A:$A;$A2;Ficha_Tecnica!$D:$D)` | Custo de materiais do produto |
| `Financas!B` | `=SOMASES(Vendas!$H:$H;Vendas!$C:$C;$A2)` | Receita bruta do mês |
| `Limite_MEI!C` | `=SOMA($B$8:B8)` | Receita acumulada no ano |

## Decisões
- **Um único arquivo, poucas telas.** Mais fácil de abrir, guardar e copiar para o celular ou para um pendrive.
- **Códigos nos cadastros (P01, M01...).** Evitam erro de digitação: na venda ela escolhe o código numa lista e o resto vem sozinho.
- **Preço no cadastro, não na venda.** Muda o preço em um lugar só; o histórico de cada venda guarda o total já calculado
  (se o preço mudar depois, guarde uma cópia do arquivo ou registre o preço na própria venda).
- **Custo médio do material.** Suaviza a variação de preço entre as compras.
- **Lucro "de material".** O lucro unitário desconta só o material. O tempo de trabalho não entra na conta (veja
  `../04-Analise_Acompanhamento/analise_produtos_e_custos.md`, que discute isso).
- **Caixa simplificado.** "Recebido" soma as vendas com situação "pago" no mês da venda. Para um controle por data de recebimento, seria preciso uma coluna a mais.
- **Estoque por consumo teórico.** O consumo vem da ficha técnica (vendas × quantidade por unidade); perdas e sobras não são medidas.

## Conferência
`python Tests/conferir_planilha.py 02-Desenvolvimento/Controle_Artesa.xlsx --etapa migracao` compara a planilha com os números esperados.

## Versões da planilha (uma por passo do guia)

| Versão | Passo do guia | O que a planilha ganha |
|---|---|---|
| 1 | 1 e 2 | Todas as abas com títulos e os cadastros (produtos, materiais e ficha técnica) |
| 2 | 3 | Tabelas de-para |
| 3 | 4 e 5 | Caderno importado e fórmulas de limpeza (4 linhas ficam com `ERRO`) |
| 4 | 6 | Os 4 erros de digitação corrigidos à mão |
| 5 | 7 e 8 | Abas `Vendas`, `Entrada_Materiais` e `Despesas` com os dados de janeiro a agosto |
| 6 | 9 | Ficha técnica, estoque por material e alerta "COMPRAR" |
| 7 | 10 | Custo, lucro e margem por produto |
| 8 | 11 | Aba `Financas` |
| 9 | 12 | Aba `Limite_MEI` com semáforo |
| 10 | 13 | Listas suspensas e proteção (etapa de migração completa) |
| 11 | 15 | Setembro e atualização do fiado recebido |
| 12 | 16 | Aba `Analise` (planilha completa) |

```powershell
# regenerar uma versão (precisa de: pip install openpyxl)
python Src/construir_planilha.py --versao 12 --saida 02-Desenvolvimento/Controle_Artesa.xlsx
```
O arquivo gerado **não traz valores calculados**: abra no Excel e salve (Ctrl + S) antes de rodar o conferidor.
Na planilha pronta, as abas de lançamento têm as fórmulas preparadas até a linha 1000, no formato `=SE(D2="";"";...)`, para não mostrar erro nas linhas vazias.
