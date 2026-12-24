# Etapa 4: o painel (Power BI para construir, celular para usar)

O relatório do projeto prevê um **dashboard no Power BI Desktop** (gratuito), construído no notebook de quem desenvolve e consumido pela artesã **no celular**. Este repositório entrega **duas coisas**:

| O que | Onde | Para quê |
|---|---|---|
| **Painel em HTML** (réplica do layout do Power BI, gerada do banco) | [`painel_celular.html`](painel_celular.html) | Abrir em qualquer navegador, inclusive no celular, **sem internet** e sem instalar nada |
| **Versão estática** (imagem do painel) | [`../Docs/imagens/painel_celular.png`](../Docs/imagens/painel_celular.png) | Ver os indicadores sem internet, como no plano de mitigação de riscos |
| **Este guia** + arquivos CSV prontos | [`../Exports_PowerBI/`](../Exports_PowerBI) | Reconstruir o painel no Power BI em cerca de 1 hora |

> **Por que o `.pbix` não está no repositório?** Arquivos `.pbix` são binários que podem carregar os dados dentro deles; a regra deste portfólio é **nunca subir `.pbix`** (está no `.gitignore`). O painel em HTML mostra o resultado e o guia abaixo mostra como refazê-lo.

## Layout para celular (as 4 perguntas + MEI)
Coluna única, de cima para baixo, **fonte mínima de 16 px** e filtro de período no topo:

1. **Filtro de período** (um seletor grande: todo o período, ano ou mês)
2. **Cartões:** faturamento, pedidos e ticket médio
3. **Quanto eu faturo?** barras por mês
4. **O que mais vendo?** as 5 peças que mais saem (unidades, faturamento ou sobra)
5. **De onde vêm as minhas vendas?** barras por canal (só vendas com origem anotada)
6. **Qual peça dá mais lucro?** margem de cada peça no preço de hoje, com a meta de 20%
7. **Limite do MEI** com semáforo e a consequência da faixa
8. **Avisos:** notas fiscais pendentes e materiais para repor

![Painel no celular](../Docs/imagens/painel_celular.png)

## Passo a passo no Power BI Desktop
**1. Gerar os arquivos** (na pasta do capítulo, depois de rodar a migração):
```bash
python Src/exportar_views_csv.py
```
Sai em `Exports_PowerBI/`: `Vendas.csv`, `Produtos.csv`, `Margem_Produto.csv`, `Limite_MEI.csv`, `Materiais.csv`, `Notas_Pendentes.csv`, `Feedback.csv` e `Calendario.csv`.

> O Power BI Desktop **não tem conector nativo de SQLite**. Dois caminhos: (a) instalar o *driver ODBC do SQLite* e usar **Obter dados > ODBC** apontando para `Banco/artesa.db`; (b) importar os CSV (o caminho deste guia, mais simples). Os CSV usam `;` e vírgula decimal, o padrão de um Windows em português.

**2. Obter dados > Texto/CSV**, uma vez para cada arquivo. Em *Transformar dados*:
- `Vendas[data_venda]` e `Calendario[data]`: tipo **Data**;
- `Vendas[valor_total]`, `sobra_estimada`, `Margem_Produto[margem_atual]`: **Número decimal**;
- Confira **Localidade: Português (Brasil)** ao alterar tipos.

**3. Modelo** (aba *Modelo*): ligue **`Calendario[data]` (1) → `Vendas[data_venda]` (*)** e **`Produtos[codigo]` (1) → `Vendas[codigo_produto]` (*)**. As demais tabelas ficam soltas (cada uma alimenta um visual).

**4. Medidas** (Modelagem > Nova medida):
```DAX
Faturamento = SUM ( Vendas[valor_total] )
Pedidos = DISTINCTCOUNT ( Vendas[pedido] )
Ticket Medio = DIVIDE ( [Faturamento], [Pedidos] )
Unidades = SUM ( Vendas[quantidade] )
Sobra Estimada = SUM ( Vendas[sobra_estimada] )

Faturamento com Origem = CALCULATE ( [Faturamento], Vendas[canal_venda] <> "Não registrado" )
Pct Origem = DIVIDE ( [Faturamento com Origem], CALCULATE ( [Faturamento com Origem], ALLSELECTED ( Vendas[canal_venda] ) ) )

Margem Atual = MAX ( Margem_Produto[margem_atual] )
Acumulado MEI 2026 = CALCULATE ( [Faturamento], REMOVEFILTERS ( Calendario ), Calendario[ano] = 2026 )
Limite MEI = CALCULATE ( MAX ( Limite_MEI[limite] ), Limite_MEI[ano] = 2026 )
Pct do Limite = DIVIDE ( [Acumulado MEI 2026], [Limite MEI] )
Faixa MEI = CALCULATE ( SELECTEDVALUE ( Limite_MEI[faixa] ), Limite_MEI[ano] = 2026 )
Notas Pendentes = COUNTROWS ( Notas_Pendentes )
```

**5. Visuais** (um por pergunta; tudo em **uma coluna**, na ordem do layout acima):

| Visual | Campos |
|---|---|
| Segmentação de dados (lista suspensa) | `Calendario[ano_mes]` (ou ano e mês) |
| Cartão x3 | `[Faturamento]`, `[Pedidos]`, `[Ticket Medio]` |
| Barras horizontais | Eixo `Calendario[ano_mes]`, valor `[Faturamento]` |
| Barras horizontais (Top N = 5) | Eixo `Produtos[nome]`, valor `[Unidades]` (filtro Top N) |
| Barras horizontais | Eixo `Vendas[canal_venda]`, valor `[Pct Origem]` (filtrar fora "Não registrado") |
| Barras horizontais | Eixo `Margem_Produto[produto]`, valor `[Margem Atual]`, linha constante em 20% |
| Medidor (*gauge*) | Valor `[Acumulado MEI 2026]`, máximo `[Limite MEI]` |
| Cartão | `[Faixa MEI]` e `[Notas Pendentes]` |

**6. Layout para celular** (aba *Exibição > Layout de telefone*): arraste os visuais em **uma coluna**, aumente as fontes (16 pt ou mais), tire títulos e legendas desnecessários.

**7. Publicar e abrir no celular**
- *Página Inicial > Publicar* envia o relatório ao Power BI Service; no celular, o aplicativo **Power BI Mobile** (ou o link no navegador) abre o layout de telefone.
- ⚠️ **Privacidade:** a opção *Publicar na Web* torna o relatório **público para qualquer pessoa com o link**. Só use com **dados fictícios** como estes. Com dados reais de uma participante, prefira compartilhar por conta (licença que permita) ou entregar a **versão estática** em imagem.

## Os mesmos números em dois lugares
O painel HTML e o Power BI leem as mesmas *views*; os valores do painel são conferidos contra o gabarito nos testes. Se o seu Power BI mostrar outro número, o erro está na medida ou no tipo de coluna (confira primeiro se `valor_total` virou número decimal).

| Visual | Valor esperado (todo o período) |
|---|---|
| Faturamento | R$ 61.550,80 |
| Pedidos | 583 |
| Ticket médio | R$ 105,58 |
| Peça que mais vende (unidades) | Chaveiro de crochê, 250 un. |
| Maior origem (a partir de 10/04/2026) | WhatsApp, 29,7% (R$ 5.324,60) |
| Peça com maior margem | Jogo de porta-copos, 43,9% |
| Acumulado MEI 2026 (até 15/09) | R$ 24.605,10, 30,4% do limite, faixa VERDE |
