# Fluxo de trabalho: antes e depois

> Persona fictícia. O diagrama resume o que o diagnóstico encontra e o que a solução propõe.

## Antes (caderno e memória)

```mermaid
flowchart LR
    V["Venda<br/>(feira, WhatsApp, Instagram)"] --> C["Anotação no caderno<br/>(nomes e datas sem padrão)"]
    M["Compra de material"] --> C
    D["Despesas<br/>(DAS, feira, embalagem)"] --> C
    C --> Q{"Quanto vendi? Quanto sobrou?<br/>O que está faltando?"}
    Q --> R["Resposta de cabeça<br/>ou contas à mão no fim do mês"]
```

**Dores:** erros de soma, tempo gasto, dificuldade de saber o que está faltando e o lucro de cada peça, e nenhum acompanhamento
do total vendido no ano (limite do MEI).

## Depois (planilha organizada)

```mermaid
flowchart LR
    V["Venda"] --> PV["Aba Vendas<br/>(escolhe o produto na lista;<br/>o preço vem sozinho)"]
    M["Compra de material"] --> PM["Aba Entrada_Materiais"]
    D["Despesa"] --> PD["Aba Despesas"]
    PV --> E["Estoque<br/>(alerta de estoque baixo)"]
    PM --> E
    PV --> F["Financas<br/>(mês a mês)"]
    PM --> F
    PD --> F
    PV --> L["Limite_MEI<br/>(acumulado do ano e semáforo)"]
    PV --> P["Produtos<br/>(custo, lucro e margem)"]
    PM --> P
```

**Ganhos esperados (qualitativos):** menos erros, menos tempo em contas, visão clara de estoque, custo e lucro por produto
e acompanhamento do limite anual. Não há metas numéricas medidas neste repositório, porque os dados são fictícios.
