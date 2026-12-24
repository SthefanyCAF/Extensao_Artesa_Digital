# Etapa 2: modelagem do banco de dados

SQLite, **5 tabelas**: as quatro do plano (Produtos, Materiais, Vendas, Feedback) e **Parametros** (taxa de maquininha, margem desejada e limite do MEI, para que as contas do painel não tenham número "escondido" no código).
Arquivos: [`schema.sql`](../Banco/sql/schema.sql) e [`views.sql`](../Banco/sql/views.sql).

## Diagrama

```mermaid
erDiagram
    Produtos ||--o{ Vendas : "é vendido em"
    Produtos {
        int id_produto PK
        text codigo UK
        text nome
        text categoria
        real custo_producao
        real preco_venda
        int tempo_producao_min
    }
    Vendas {
        int id_venda PK
        int pedido
        int id_produto FK
        text data_venda
        int quantidade
        text canal_venda
        real valor_total
        text forma_pagamento
        text tipo_cliente
        text nota_fiscal
    }
    Materiais {
        int id_material PK
        text codigo UK
        text nome
        text unidade
        real custo_unitario
        real qtd_estoque
        real estoque_minimo
    }
    Feedback {
        int id_registro PK
        text data
        text momento
        text pergunta
        text resposta
        real valor_numerico
    }
    Parametros {
        text chave PK
        real valor
        text descricao
    }
```
*(Materiais, Feedback e Parametros não têm relação por chave: Materiais guarda o estoque como a planilha de controle; Feedback guarda os formulários; Parametros guarda números que as views leem.)*

## Dicionário de dados
**Vendas** (uma linha por produto vendido; um pedido pode ter mais de uma linha)

| Campo | Significado | Regra do banco |
|---|---|---|
| `id_venda` | Identificador da linha | Automático |
| `pedido` | Número do pedido | Obrigatório |
| `id_produto` | Qual peça | **Chave estrangeira**: tem que existir em Produtos |
| `data_venda` | Data no formato AAAA-MM-DD | Formato conferido pelo banco |
| `quantidade` | Quantas unidades | Maior que zero |
| `canal_venda` | De onde veio a venda | Só aceita WhatsApp, Instagram, Feira local, Indicação, Encomenda presencial ou "Não registrado" |
| `valor_total` | Quantidade x preço da época | Zero ou mais |
| `forma_pagamento` | pix, dinheiro, cartao, fiado | Só esses quatro |
| `tipo_cliente` | PF ou PJ | Vazio antes de 25/04/2026 (ainda não registrado) |
| `nota_fiscal` | emitida, pendente, não se aplica | Vazio antes de 25/04/2026 |

**Produtos**: `custo_producao` vem da calculadora do capítulo V (material + trabalho + custos fixos + embalagem); `preco_venda` é o preço aplicado depois do primeiro ciclo de reajuste.
**Materiais**: `custo_unitario` é o custo médio das compras; `qtd_estoque` é o saldo na data final dos dados.
**Feedback**: `momento` é "antes" ou "depois"; `valor_numerico` guarda as notas de 1 a 5 e as horas por semana; `resposta` guarda as perguntas abertas.

## Decisões de modelagem
1. **Por que SQLite?** Um arquivo, sem servidor, sem custo, roda no notebook antigo e no meu. Para um negócio pequeno é suficiente; se crescer, as mesmas tabelas migram para PostgreSQL ou MySQL.
2. **Por que `canal_venda` é texto e não outra tabela?** Para ficar igual ao que ela já escrevia na planilha e simples de ler. A lista fechada é garantida por uma regra (`CHECK`). Em um grupo de empreendedoras (Projetos VII e VIII), vira tabela própria.
3. **Por que Vendas tem `valor_total` e não só o preço?** O histórico foi vendido a **preços antigos**; guardar o valor da época evita "reescrever a história" quando o preço do produto sobe.
4. **Por que `tipo_cliente` e `nota_fiscal`?** Uma pessoa da comunidade lembrou, no post do Projeto IV, que **vendas para empresa (PJ) exigem nota fiscal** e que a receita do MEI deve bater com as notas. Os campos nasceram dessa sugestão (veja [`LIMITE_MEI.md`](../../01-Projeto_IV_Excel/Docs/LIMITE_MEI.md)).
5. **Dados antigos ficam como estão.** As vendas de antes de 10/04/2026 não tinham origem: ficam como "Não registrado" (e não "inventadas"). O painel só mostra a origem do que foi anotado.
6. **Compras e despesas ficam na planilha.** O painel não precisa delas e o relatório pede um banco "enxuto, refletindo o que ela já registra". Elas podem entrar em uma versão seguinte.
