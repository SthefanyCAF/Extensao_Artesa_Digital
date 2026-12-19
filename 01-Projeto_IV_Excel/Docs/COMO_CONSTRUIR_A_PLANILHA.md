# Como construir a planilha, passo a passo

Este guia leva você do arquivo vazio até a planilha `Controle_Artesa.xlsx` completa, usando os **dados fictícios** do projeto.
Em cada passo há **o que fazer**, **a fórmula** e **o que você deve ver** para conferir. Ao final de cada etapa, o programa
`Tests/conferir_planilha.py` compara a sua planilha com o gabarito.

> **A planilha pronta** está em `02-Desenvolvimento/Controle_Artesa.xlsx` e foi gerada por `Src/construir_planilha.py`, em 12 versões (uma por passo deste guia;
> veja a tabela em `02-Desenvolvimento/README.md`). Este guia mostra **como montar a mesma planilha à mão**: faça pelo menos uma aba sozinha, para entender cada fórmula.
>
> **O que foi testado:** o gerador de dados, o gabarito, as fórmulas de limpeza (datas, tabelas de-para, quantidade, forma de pagamento,
> situação), os cálculos das abas e o conferidor foram testados por programa (no LibreOffice, que faz os mesmos cálculos que o Excel).
> **Não foram testados no Excel:** nomes exatos de menus e a leitura de números com vírgula decimal (`VALOR`). Menus podem variar
> conforme a versão. As fórmulas abaixo estão em **português** (separador `;`), como no Excel do Brasil.

## Antes de começar

1. Gere os dados (se ainda não gerou) e rode os testes:
   ```powershell
   python Src/gerar_dados_brutos.py
   python -m unittest discover -s Tests -v
   ```
   Esperado: `caderno: vendas=281 (pedidos=217) compras=100 despesas=71` e `Ran 28 tests ... OK` (se o `openpyxl` não estiver instalado, 10 testes são ignorados).
2. Abra `Dados_Ficticios/Gabarito/ESPERADO.md`: são os números para você conferir.
3. Instale o pacote do conferidor: `pip install openpyxl`.
4. Crie a pasta de trabalho e salve o arquivo novo como `02-Desenvolvimento/Controle_Artesa.xlsx`.

**Regra de conferência:** ao terminar cada passo marcado com ✅, salve o arquivo (Ctrl + S) e confira o número indicado.

---

## Passo 1. Criar as abas (vazias)

Crie estas abas, **com exatamente estes nomes** (sem acento nos nomes `Financas` e `Limite_MEI`):

`LEIA-ME` · `Produtos` · `Materiais` · `Ficha_Tecnica` · `Entrada_Materiais` · `Vendas` · `Despesas` · `Financas` · `Limite_MEI` · `Analise`

e, para a migração: `DePara_Produtos` · `DePara_Materiais` · `DePara_Despesas` · `DePara_Pagamento` · `Caderno_Vendas` · `Caderno_Compras` · `Caderno_Despesas`.

Na aba `LEIA-ME`, escreva 5 linhas: o que é a planilha, que células amarelas são para preencher, que cinzas são automáticas,
que os dados são fictícios e a data da versão.

## Passo 2. Cadastros (`Produtos`, `Materiais`, `Ficha_Tecnica`)

Os arquivos estão em `Dados_Ficticios/Referencia/` e têm separador `;`. No Excel do Brasil, o jeito mais simples é **abrir o CSV
com duplo clique** (ele já vem com acentos corretos), selecionar tudo, copiar e colar na aba certa.

| Aba | Arquivo | Resultado esperado |
|---|---|---|
| `Produtos` (A a E) | `produtos.csv` | 14 produtos (P01 a P14) |
| `Materiais` (A a D) | `materiais.csv` | 11 materiais (M01 a M11) |
| `Ficha_Tecnica` (A a C) | `ficha_tecnica.csv` | 30 linhas |

**Atenção aos títulos.** Troque os títulos colados pelos da tabela de colunas em
[`02-Desenvolvimento/README.md`](../02-Desenvolvimento/README.md). Em `Produtos`: Código, Produto, Categoria, Preço de venda, Tempo (min).
Em `Materiais`: Código, Material, Unidade, Estoque mínimo. Em `Ficha_Tecnica`: Cód. produto, Cód. material, Qtd por unidade.

**Confira:** os preços devem aparecer como números (89,90), alinhados à direita. Se vierem à esquerda, o Excel leu como texto:
selecione a coluna, use **Dados > Texto para Colunas > Concluir**.

## Passo 3. Tabelas de-para

Cole cada arquivo de `Dados_Ficticios/Referencia/` na aba correspondente (colunas A e B, com título):

| Aba | Arquivo | Linhas de dados |
|---|---|---|
| `DePara_Produtos` | `de_para_produtos.csv` | 44 |
| `DePara_Materiais` | `de_para_materiais.csv` | 33 |
| `DePara_Despesas` | `de_para_despesas.csv` | 21 |
| `DePara_Pagamento` | `de_para_pagamento.csv` | 10 |

Elas dizem, por exemplo, que `bolsinha crochê` e `Bolsa pequena` são o produto `P01`. O Excel não diferencia maiúsculas de minúsculas nessas buscas.

## Passo 4. Importar o caderno **sem converter tipos**

Os arquivos `Dados_Ficticios/Raw/caderno_*.csv` são o "caderno": datas incompletas, nomes diferentes para o mesmo produto, valores com "R$".
Se você abrir esses arquivos com duplo clique, o Excel "ajuda" e **converte `05/03` em 5 de março de 2026** (o ano atual), sem avisar.
Por isso, importe assim:

1. **Dados > Obter Dados > De Arquivo > De Texto/CSV** (o nome do menu varia).
2. Escolha o arquivo. Em *Origem do Arquivo*: **UTF-8**. *Delimitador*: **Ponto e vírgula**.
3. Em *Detecção de Tipo de Dados*: **Não detectar tipos de dados**.
4. **Carregar**. Cole o resultado na aba certa (ou carregue direto) e, se virar "Tabela", use *Design da Tabela > Converter em Intervalo*.

| Aba | Arquivo | Linhas de dados |
|---|---|---|
| `Caderno_Vendas` | `caderno_vendas_2025.csv` | 281 |
| `Caderno_Compras` | `caderno_compras_2025.csv` | 100 |
| `Caderno_Despesas` | `caderno_despesas_2025.csv` | 71 |

**Confira:** `Caderno_Vendas` tem 8 colunas (pedido, data, cliente, descricao, qtd, valor, pagamento, obs) e 282 linhas contando o título.

## Passo 5. Limpar o caderno com fórmulas

Em cada aba `Caderno_*`, escreva as fórmulas nas colunas à direita, na linha 2, e arraste até o fim.

### 5.1 `Caderno_Vendas` (colunas I a M)

| Col. | Título | Fórmula (linha 2) |
|---|---|---|
| I | `data_ok` | `=DATA(SE(NÚM.CARACT(B2)=10;VALOR(DIREITA(B2;4));2025);VALOR(EXT.TEXTO(B2;4;2));VALOR(ESQUERDA(B2;2)))` |
| J | `cod_produto` | `=SEERRO(PROCV(ARRUMAR(D2);DePara_Produtos!$A:$B;2;0);"ERRO")` |
| K | `qtd_ok` | `=SE(E2="";1;VALOR(E2))` |
| L | `forma_ok` | `=SEERRO(PROCV(ARRUMAR(G2);DePara_Pagamento!$A:$B;2;0);"ERRO")` |
| M | `situacao_ok` | `=SE(L2="fiado";SE(ÉNÚM(LOCALIZAR("receb";H2));"pago";"pendente");"pago")` |

Como funcionam:
- **Data:** se o texto tem 10 caracteres (`05/03/2025`), usa o ano que está nele; se tem 5 (`05/03`), assume **2025**. Formate a coluna como Data.
- **Produto:** procura a descrição na tabela de-para. `ARRUMAR` tira espaços sobrando.
- **Quantidade:** célula vazia significa 1 (regra do caderno). `VALOR` transforma o texto "2" no número 2.
- **Situação:** só o fiado precisa de cuidado. Se a observação tem "receb" (de "recebido 20/03"), está pago; senão ("em aberto"), pendente.

### 5.2 `Caderno_Compras` (colunas G a I)

| Col. | Título | Fórmula (linha 2) |
|---|---|---|
| G | `data_ok` | `=DATA(SE(NÚM.CARACT(A2)=10;VALOR(DIREITA(A2;4));2025);VALOR(EXT.TEXTO(A2;4;2));VALOR(ESQUERDA(A2;2)))` |
| H | `cod_material` | `=SEERRO(PROCV(ARRUMAR(B2);DePara_Materiais!$A:$B;2;0);"ERRO")` |
| I | `valor_ok` | `=VALOR(SUBSTITUIR(SUBSTITUIR(D2;"R$";"");" ";""))` |

O `valor_ok` tira o "R$" e os espaços e lê `53,60` com vírgula decimal (o Excel do Brasil faz isso). Se o seu Excel estiver em inglês,
troque também a vírgula por ponto dentro da fórmula.

### 5.3 `Caderno_Despesas` (colunas D a F)

| Col. | Título | Fórmula (linha 2) |
|---|---|---|
| D | `data_ok` | `=DATA(SE(NÚM.CARACT(A2)=10;VALOR(DIREITA(A2;4));2025);VALOR(EXT.TEXTO(A2;4;2));VALOR(ESQUERDA(A2;2)))` |
| E | `categoria` | `=SEERRO(PROCV(ARRUMAR(B2);DePara_Despesas!$A:$B;2;0);"ERRO")` |
| F | `valor_ok` | `=VALOR(SUBSTITUIR(SUBSTITUIR(C2;"R$";"");" ";""))` |

✅ **Conferência da limpeza (resultados esperados):**
| Aba | O que verificar | Esperado |
|---|---|---|
| `Caderno_Vendas` | Quantas linhas têm `ERRO` na coluna J | **4** (linhas 59, 120, 178 e 200) |
| `Caderno_Vendas` | Linhas com `ERRO` em L | 0 |
| `Caderno_Compras` | Linhas com `ERRO` em H | 0 |
| `Caderno_Compras` | Soma da coluna `valor_ok` | **R$ 9.621,17** |
| `Caderno_Despesas` | Linhas com `ERRO` em E | 0 |
| `Caderno_Despesas` | Soma da coluna `valor_ok` | **R$ 2.347,91** |

## Passo 6. Corrigir os 4 erros de digitação

Na coluna J de `Caderno_Vendas`, as linhas com `ERRO` têm descrições digitadas errado (`bolça pequena`, por exemplo). Leia a descrição na coluna D,
descubra o produto e **digite o código certo** na coluna J (por cima da fórmula). Depois, confira com `ESPERADO.md` (tabela "Os 4 erros de digitação").
Isso treina o que acontece no mundo real: **nem tudo se resolve com fórmula**.

## Passo 7. Colar valores nas abas finais

Copie e use **Colar Especial > Valores** (Ctrl + Alt + V, depois V), porque as colunas finais não podem depender das abas do caderno.

| De (aba `Caderno_Vendas`) | Para (aba `Vendas`) |
|---|---|
| A `pedido` | A `Pedido` |
| I `data_ok` | B `Data` |
| J `cod_produto` | D `Cód. produto` |
| K `qtd_ok` | F `Qtd` |
| L `forma_ok` | I `Forma de pagamento` |
| M `situacao_ok` | J `Situação` |
| C `cliente` | K `Cliente` |

| De (`Caderno_Compras`) | Para (`Entrada_Materiais`) |
|---|---|
| G `data_ok` | A `Data` |
| H `cod_material` | C `Cód. material` |
| C `qtd` (use a coluna de quantidade em número) | E `Qtd` |
| I `valor_ok` | F `Valor total` |
| E `fornecedor` | H `Fornecedor` |

| De (`Caderno_Despesas`) | Para (`Despesas`) |
|---|---|
| D `data_ok` | A `Data` |
| E `categoria` | C `Categoria` |
| B `descricao` | D `Descrição` |
| F `valor_ok` | E `Valor` |

Formate as colunas de data como **Data** e as de valor como **Moeda**. Para a quantidade das compras, converta o texto em número
(`=VALOR(C2)` e depois cole como valores).

## Passo 8. Fórmulas das abas finais

Escreva na linha 2 e arraste até o fim dos dados. (Na planilha pronta, as fórmulas já vão até a linha 1000 e vêm no formato `=SE(D2="";"";...)`, para não mostrar erro nas linhas vazias; no seu treino, o formato simples basta.)

**`Vendas`**
| Col. | Título | Fórmula |
|---|---|---|
| C | `Mês` | `=DATA(ANO(B2);MÊS(B2);1)` (formato `mmm/aaaa`) |
| E | `Produto` | `=SEERRO(PROCV(D2;Produtos!$A:$D;2;0);"")` |
| G | `Preço unitário` | `=SEERRO(PROCV(D2;Produtos!$A:$D;4;0);0)` |
| H | `Total` | `=F2*G2` |

**`Entrada_Materiais`**
| Col. | Título | Fórmula |
|---|---|---|
| B | `Mês` | `=DATA(ANO(A2);MÊS(A2);1)` |
| D | `Material` | `=SEERRO(PROCV(C2;Materiais!$A:$B;2;0);"")` |
| G | `Custo unitário` | `=SE(E2>0;F2/E2;0)` |

**`Despesas`**
| Col. | Título | Fórmula |
|---|---|---|
| B | `Mês` | `=DATA(ANO(A2);MÊS(A2);1)` |

✅ **Conferência:** aba `Vendas` com **281 linhas** de dados; `SOMA(Vendas!H:H)` = **R$ 23.068,80**. Aba `Entrada_Materiais` com **100** linhas e
`SOMA(F:F)` = **R$ 9.621,17**. Aba `Despesas` com **71** linhas e `SOMA(E:E)` = **R$ 2.347,91**.

## Passo 9. Ficha técnica e estoque

**`Ficha_Tecnica`**
| Col. | Título | Fórmula |
|---|---|---|
| D | `Custo da linha` | `=C2*SEERRO(PROCV(B2;Materiais!$A:$E;5;0);0)` |
| E | `Unidades vendidas` | `=SOMASE(Vendas!$D:$D;A2;Vendas!$F:$F)` |
| F | `Consumo total` | `=C2*E2` |

**`Materiais`** (títulos E a J: Custo médio, Comprado, Consumido, Estoque, Situação, Total gasto)
| Col. | Título | Fórmula |
|---|---|---|
| E | `Custo médio` | `=SEERRO(SOMASE(Entrada_Materiais!$C:$C;$A2;Entrada_Materiais!$F:$F)/SOMASE(Entrada_Materiais!$C:$C;$A2;Entrada_Materiais!$E:$E);0)` |
| F | `Comprado` | `=SOMASE(Entrada_Materiais!$C:$C;$A2;Entrada_Materiais!$E:$E)` |
| G | `Consumido` | `=SOMASE(Ficha_Tecnica!$B:$B;$A2;Ficha_Tecnica!$F:$F)` |
| H | `Estoque` | `=F2-G2` |
| I | `Situação` | `=SE(H2<D2;"COMPRAR";"OK")` |
| J | `Total gasto` | `=SOMASE(Entrada_Materiais!$C:$C;$A2;Entrada_Materiais!$F:$F)` |

### Alerta de estoque baixo (formatação condicional)
1. Selecione `A2:J12` na aba `Materiais`.
2. **Página Inicial > Formatação Condicional > Nova Regra > Usar uma fórmula para determinar quais células formatar.**
3. Fórmula: `=$I2="COMPRAR"` · Formato: preenchimento vermelho-claro e texto vermelho-escuro.

**Teste do alerta (faça e desfaça):** na aba `Materiais`, mude o *Estoque mínimo* da Lã acrílica baby (M11) de 3 para **20**.
O estoque da lã é 12,5 (etapa de migração) ou 11,5 (acompanhamento), abaixo de 20, então a linha deve ficar **vermelha** e mostrar `COMPRAR`.
Depois volte o valor para 3. Isso prova que o alerta funciona, já que os dados fictícios não deixam nenhum material abaixo do mínimo.

✅ **Conferência (etapa de migração, jan a ago):** 
| Material | Comprado | Consumido | Estoque |
|---|---|---|---|
| M01 Barbante | 102 | 98,7 | 3,3 |
| M11 Lã acrílica | 210 | 197,5 | 12,5 |

(Os demais valores estão em `ESPERADO.md`, seção "Etapa 1 > Aba Materiais".)

## Passo 10. Custo, lucro e margem por produto

Na aba `Produtos`:
| Col. | Título | Fórmula |
|---|---|---|
| F | `Custo de materiais` | `=SOMASE(Ficha_Tecnica!$A:$A;$A2;Ficha_Tecnica!$D:$D)` |
| G | `Lucro unitário` | `=D2-F2` |
| H | `Margem` | `=SE(D2>0;G2/D2;0)` (formato Porcentagem) |
| I | `Unidades vendidas` | `=SOMASE(Vendas!$D:$D;$A2;Vendas!$F:$F)` |
| J | `Lucro total` | `=I2*G2` |

## Passo 11. Aba `Financas`

Linha 1: títulos `Mês`, `Receita bruta`, `Recebido`, `A receber`, `Compras de material`, `Despesas`, `Resultado de caixa`.

| Col. | Fórmula (linha 2) |
|---|---|
| A | `=DATA(2025;1;1)` e, na linha 3, `=DATA(ANO(A2);MÊS(A2)+1;1)` (arraste até a linha 13) |
| B | `=SOMASES(Vendas!$H:$H;Vendas!$C:$C;$A2)` |
| C | `=SOMASES(Vendas!$H:$H;Vendas!$C:$C;$A2;Vendas!$J:$J;"pago")` |
| D | `=B2-C2` |
| E | `=SOMASES(Entrada_Materiais!$F:$F;Entrada_Materiais!$B:$B;$A2)` |
| F | `=SOMASES(Despesas!$E:$E;Despesas!$B:$B;$A2)` |
| G | `=C2-E2-F2` |

Na linha 14, escreva `Total` e some cada coluna. Formate a coluna A como `mmm/aaaa`.

✅ **Conferência (etapa de migração):** janeiro/2025: receita **R$ 1.735,70** e resultado **R$ 238,49**; maio/2025: receita **R$ 4.257,10**;
total de receita jan–ago: **R$ 23.068,80**; recebido **R$ 22.789,50**; a receber **R$ 279,30**.

## Passo 12. Aba `Limite_MEI`

| Célula | Conteúdo |
|---|---|
| A1 | `Controle do limite anual do MEI` |
| A3 / B3 | `Limite anual do MEI (R$)` / `81000` (célula amarela: troque para 110000 em 2027, conforme a Lei Complementar 238/2026) |
| A4 / B4 | `Com tolerância de 20% (R$)` / `=B3*1,2` |
| A5 / B5 | `Média mensal de referência (R$)` / `=B3/12` |
| Linha 7 | Títulos: `Mês`, `Receita bruta`, `Acumulado`, `% do limite`, `Situação` |
| A8 | `=DATA(2025;1;1)`; A9: `=DATA(ANO(A8);MÊS(A8)+1;1)` (até A19) |
| B8 | `=SOMASES(Vendas!$H:$H;Vendas!$C:$C;$A8)` |
| C8 | `=SOMA($B$8:B8)` |
| D8 | `=C8/$B$3` (formato Porcentagem) |
| E8 | `=SE(D8>1,2;"DESENQUADRAMENTO (acima de 20%)";SE(D8>1;"ACIMA DO LIMITE (DAS complementar)";SE(D8>=0,9;"ATENÇÃO (90% ou mais)";SE(D8>=0,7;"CUIDADO (70% ou mais)";"OK"))))` |

Resumo (abaixo da tabela):
| Célula | Conteúdo |
|---|---|
| A21 / B21 | `Receita acumulada no ano` / `=C19` |
| A22 / B22 | `Meses com vendas` / `=CONT.SE(B8:B19;">0")` |
| A23 / B23 | `Projeção para o ano (média x 12)` / `=SE(B22>0;B21/B22*12;0)` |
| A24 / B24 | `% do limite projetado` / `=B23/B3` |
| A25 / B25 | `Quanto ainda posso vender até dezembro` / `=B3-B21` |
| A26 / B26 | `Média mensal que ainda posso vender` / `=SE(12-B22>0;B25/(12-B22);0)` |

### Semáforo (formatação condicional) em `D8:E19`
Quatro regras com fórmula (a de cima tem prioridade): `=$D8>1` vermelho · `=$D8>=0,9` laranja · `=$D8>=0,7` amarelo · `=$D8<0,7` verde claro.

✅ **Conferência (etapa de migração):** acumulado de agosto: **R$ 23.068,80** (**28,48%** do limite). Projeção do ano (jan–ago, média × 12): **R$ 34.603,20** (**42,7%**).
Se a sua projeção passar de 100%, algo está errado nos dados (ou o limite foi alterado).

## Passo 13. Listas suspensas e proteção

**Listas (Dados > Validação de Dados > Lista):**
| Onde | Fonte |
|---|---|
| `Vendas!D2:D1000` (Cód. produto) | `=Produtos!$A$2:$A$15` |
| `Vendas!I2:I1000` (Forma de pagamento) | `pix;dinheiro;cartao;fiado` |
| `Vendas!J2:J1000` (Situação) | `pago;pendente` |
| `Entrada_Materiais!C2:C1000` (Cód. material) | `=Materiais!$A$2:$A$12` |
| `Despesas!C2:C1000` (Categoria) | `Feira;Internet e celular;Entrega;Embalagem;Divulgação;DAS MEI;Taxa de maquininha` |

(Se o Excel não aceitar `;`, use vírgula.)

**Proteção:** pinte as células que ela preenche de amarelo e as automáticas de cinza. Selecione as amarelas, em *Formatar Células > Proteção* desmarque *Bloqueadas*;
depois *Revisão > Proteger Planilha* (sem senha, ou com uma senha que fique com ela). Proteja as abas de lançamento e de resumo (`Vendas`, `Entrada_Materiais`, `Despesas`, `Financas` e `Limite_MEI`) e deixe os cadastros livres, para ela poder incluir novos produtos e materiais.

## Passo 14. ✅ Conferir a etapa de migração

```powershell
python Tests/conferir_planilha.py 02-Desenvolvimento/Controle_Artesa.xlsx --etapa migracao
```
Esperado no fim: `Etapa 'migracao': 191 conferências corretas, 0 divergências.` e `Tudo certo: a planilha bate com o gabarito.`
Cada divergência aparece com o valor esperado e o da sua planilha. Tire um print (sem o nome de usuário do Windows) e salve em
`Docs/imagens/conferencia_migracao.png`.

## Passo 15. Acompanhamento (setembro)

Com a planilha já em uso, a artesã registra setembro. Para simular, use os arquivos de `Dados_Ficticios/Acompanhamento/` (já vêm com códigos):

1. `setembro_2025_vendas.csv` → abas `Vendas` (27 linhas; cuidado para não duplicar a coluna de mês e as fórmulas).
2. `setembro_2025_compras.csv` → `Entrada_Materiais` (9 linhas).
3. `setembro_2025_despesas.csv` → `Despesas` (9 linhas).
4. `setembro_2025_recebimentos_fiado.csv` (2 linhas): são pedidos do caderno que estavam "em aberto" e foram pagos em setembro. Na aba `Vendas`, ache o **Pedido** e mude a **Situação** para `pago`.

✅ **Conferência (acompanhamento):**
```powershell
python Tests/conferir_planilha.py 02-Desenvolvimento/Controle_Artesa.xlsx --etapa acompanhamento
```
Esperado: `199 conferências corretas, 0 divergências`. Números: receita jan–set **R$ 25.458,10**, recebido **R$ 25.274,20**, a receber **R$ 183,90**,
setembro com receita de **R$ 2.389,30** e acumulado de **31,43%** do limite do MEI. Print em `Docs/imagens/conferencia_acompanhamento.png`.

## Passo 16. Aba `Analise`

Dois quadros, lado a lado:

**Top 5 produtos por lucro total (colunas A a C)**
| Col. | Título | Fórmula (linha 2, arraste até a 6) |
|---|---|---|
| A | `Posição` | 1, 2, 3, 4, 5 |
| B | `Lucro total` | `=GRANDE(Produtos!$J$2:$J$15;A2)` |
| C | `Produto` | `=ÍNDICE(Produtos!$B$2:$B$15;CORRESP(B2;Produtos!$J$2:$J$15;0))` |

**Top 5 materiais por gasto (colunas E a H)**
| Col. | Título | Fórmula |
|---|---|---|
| E | `Posição` | 1 a 5 |
| F | `Total gasto` | `=GRANDE(Materiais!$J$2:$J$12;E2)` |
| G | `Material` | `=ÍNDICE(Materiais!$B$2:$B$12;CORRESP(F2;Materiais!$J$2:$J$12;0))` |
| H | `% das compras` | `=F2/SOMA(Materiais!$J$2:$J$12)` |

✅ **Esperado (acompanhamento):** produtos: Manta de bebê (R$ 3.950,55), Gorro de crochê (R$ 1.656,09), Sousplat de crochê (R$ 1.412,85), Kit lembrancinha
(R$ 1.156,55), Painel de macramê pequeno (R$ 1.097,83). Materiais: Barbante cru (R$ 3.070,56), Lã acrílica baby (R$ 2.469,00), Fio de algodão (R$ 2.119,90),
Linha para amigurumi (R$ 1.507,60), Alça de bolsa (R$ 423,68).

---

## Problemas comuns

| Sintoma | Provável causa | Solução |
|---|---|---|
| `#N/D` na coluna Produto | Código digitado errado ou com espaço | Escolher o código na lista; conferir `Produtos!A:A` |
| `#VALOR!` em `valor_ok` | Texto com caractere inesperado ou Excel em inglês | Conferir o texto; trocar vírgula por ponto se o Excel estiver em inglês |
| Datas em 2026 | Importou com tipo "Data" e o Excel completou o ano | Reimportar com "Não detectar tipos de dados" |
| Datas como número (45900) | Falta formato de data | Formatar a coluna como Data |
| Totais menores que o esperado | Linhas de venda sem código (`ERRO`) | Corrigir os 4 erros do Passo 6 |
| Conferidor não acha uma aba ou título | Nome diferente do indicado | Usar exatamente os nomes deste guia |
| Valores `None` no conferidor | Arquivo não foi salvo no Excel (sem valores calculados) | Abrir no Excel, salvar e conferir de novo |
| `Mês` duplicado/errado em `Financas` | Linha com `DATA(ANO...)` quebrada | Refazer a fórmula da linha 3 e arrastar |

## Tradução das funções (inglês → português)

| Inglês | Português | | Inglês | Português |
|---|---|---|---|---|
| VLOOKUP | PROCV | | SUMIF / SUMIFS | SOMASE / SOMASES |
| IFERROR | SEERRO | | COUNTIF | CONT.SE |
| TRIM | ARRUMAR | | LARGE | GRANDE |
| LEN | NÚM.CARACT | | INDEX / MATCH | ÍNDICE / CORRESP |
| MID / LEFT / RIGHT | EXT.TEXTO / ESQUERDA / DIREITA | | DATE | DATA |
| VALUE | VALOR | | YEAR / MONTH | ANO / MÊS |
| SEARCH | LOCALIZAR | | ISNUMBER | ÉNÚM |
| SUBSTITUTE | SUBSTITUIR | | IF | SE |
