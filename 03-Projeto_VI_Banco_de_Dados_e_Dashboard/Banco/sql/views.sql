-- Views: cada uma responde a uma pergunta do painel. O painel (Power BI ou HTML) só lê estas views.
-- Em todas, "sobra" = valor vendido menos a taxa de maquininha/Pix menos o custo de produção (que já inclui o trabalho).

-- Base de tudo: uma linha por item vendido, com o produto e a sobra estimada.
CREATE VIEW vw_vendas_detalhe AS
SELECT v.id_venda, v.pedido, v.data_venda, substr(v.data_venda, 1, 7) AS ano_mes,
       CAST(substr(v.data_venda, 1, 4) AS INTEGER) AS ano,
       p.codigo AS codigo_produto, p.nome AS produto, p.categoria,
       v.quantidade, v.canal_venda, v.valor_total,
       ROUND(v.valor_total * (1 - (SELECT valor FROM Parametros WHERE chave = 'taxa_transacao'))
             - v.quantidade * p.custo_producao, 2) AS sobra_estimada,
       v.forma_pagamento, v.tipo_cliente, v.nota_fiscal
FROM Vendas v JOIN Produtos p ON p.id_produto = v.id_produto;

-- Pergunta 1: quanto ela fatura?
CREATE VIEW vw_faturamento_mensal AS
SELECT ano_mes,
       ROUND(SUM(valor_total), 2)            AS faturamento,
       COUNT(DISTINCT pedido)                AS pedidos,
       ROUND(SUM(valor_total) * 1.0 / COUNT(DISTINCT pedido), 2) AS ticket_medio
FROM vw_vendas_detalhe
GROUP BY ano_mes;

-- Pergunta 2: o que mais vende? (e, de quebra, o que mais fatura e o que mais sobra)
CREATE VIEW vw_produto_ranking AS
SELECT codigo_produto, produto,
       SUM(quantidade)                    AS unidades,
       ROUND(SUM(valor_total), 2)         AS faturamento,
       ROUND(SUM(sobra_estimada), 2)      AS sobra_estimada,
       RANK() OVER (ORDER BY SUM(quantidade) DESC)    AS posicao_unidades,
       RANK() OVER (ORDER BY SUM(valor_total) DESC)   AS posicao_faturamento,
       RANK() OVER (ORDER BY SUM(sobra_estimada) DESC) AS posicao_sobra
FROM vw_vendas_detalhe
GROUP BY codigo_produto, produto;

-- Pergunta 3: de onde vêm as vendas? (só a partir de 10/04/2026, quando a origem passou a ser anotada)
CREATE VIEW vw_origem_vendas AS
SELECT canal_venda AS canal,
       COUNT(DISTINCT pedido)             AS pedidos,
       ROUND(SUM(valor_total), 2)         AS faturamento,
       ROUND(SUM(valor_total) * 1.0 / SUM(SUM(valor_total)) OVER (), 6) AS pct_faturamento
FROM vw_vendas_detalhe
WHERE canal_venda <> 'Não registrado'
GROUP BY canal_venda;

-- Pergunta 4: qual produto dá mais lucro? Margem real com o PREÇO DE HOJE e o custo de hoje.
CREATE VIEW vw_margem_produto AS
SELECT p.codigo AS codigo_produto, p.nome AS produto, p.categoria, p.preco_venda, p.custo_producao,
       ROUND(p.preco_venda * (1 - t.valor) - p.custo_producao, 2) AS sobra_por_unidade,
       ROUND((p.preco_venda * (1 - t.valor) - p.custo_producao) / p.preco_venda, 6) AS margem_atual,
       CASE WHEN (p.preco_venda * (1 - t.valor) - p.custo_producao) / p.preco_venda >= m.valor
            THEN 'NA META' ELSE 'ABAIXO DA META' END AS situacao
FROM Produtos p
JOIN Parametros t ON t.chave = 'taxa_transacao'
JOIN Parametros m ON m.chave = 'margem_desejada';

-- Estoque: o que precisa de reposição.
CREATE VIEW vw_estoque_situacao AS
SELECT codigo AS codigo_material, nome AS material, unidade, qtd_estoque, estoque_minimo,
       CASE WHEN qtd_estoque < estoque_minimo THEN 'REPOR' ELSE 'OK' END AS situacao
FROM Materiais;

-- Limite anual do MEI: semáforo com a CONSEQUÊNCIA de cada faixa (sugestão da comunidade no post do Projeto IV).
-- A projeção usa o ritmo do ano até a última venda registrada; nos anos fechados, a projeção é o próprio acumulado.
CREATE VIEW vw_limite_mei AS
WITH anual AS (
    SELECT ano, ROUND(SUM(valor_total), 2) AS acumulado, MAX(data_venda) AS ultima_venda
    FROM vw_vendas_detalhe GROUP BY ano
), calc AS (
    SELECT ano, acumulado, ultima_venda,
           (SELECT valor FROM Parametros WHERE chave = 'limite_mei_anual') AS limite,
           CASE WHEN ultima_venda >= ano || '-12-31' THEN acumulado
                ELSE ROUND(acumulado * 365.0 / (julianday(ultima_venda) - julianday(ano || '-01-01') + 1), 2) END AS projecao
    FROM anual
)
SELECT ano, acumulado, limite, ROUND(acumulado / limite, 6) AS pct_limite, ultima_venda,
       projecao, ROUND(projecao / limite, 6) AS pct_projecao,
       CASE WHEN acumulado / limite < 0.70 THEN 'VERDE'
            WHEN acumulado / limite < 0.90 THEN 'AMARELO'
            WHEN acumulado / limite <= 1.00 THEN 'LARANJA'
            WHEN acumulado / limite <= 1.20 THEN 'VERMELHO'
            ELSE 'VERMELHO ESCURO' END AS faixa,
       CASE WHEN acumulado / limite < 0.70 THEN 'Dentro do limite, com folga.'
            WHEN acumulado / limite < 0.90 THEN 'Atenção: vale conversar com o contador sobre as vendas do resto do ano.'
            WHEN acumulado / limite <= 1.00 THEN 'Perto do teto: segurar encomendas grandes e conferir as notas fiscais.'
            WHEN acumulado / limite <= 1.20 THEN 'Passou do limite em até 20%: sai do MEI em 1º de janeiro do ano seguinte e paga a diferença no DAS de janeiro.'
            ELSE 'Passou de 20% do limite: desenquadramento retroativo a 1º de janeiro do mesmo ano.' END AS consequencia
FROM calc;

-- Notas fiscais: pedidos para empresa (PJ) em que a nota ainda não foi emitida.
CREATE VIEW vw_notas_pendentes AS
SELECT pedido, MIN(data_venda) AS data_venda, ROUND(SUM(valor_total), 2) AS valor_do_pedido
FROM Vendas
WHERE nota_fiscal = 'pendente'
GROUP BY pedido;

-- Formulário antes e depois (só as perguntas com nota).
CREATE VIEW vw_feedback_antes_depois AS
SELECT pergunta,
       MAX(CASE WHEN momento = 'antes'  THEN valor_numerico END) AS antes,
       MAX(CASE WHEN momento = 'depois' THEN valor_numerico END) AS depois
FROM Feedback
WHERE valor_numerico IS NOT NULL
GROUP BY pergunta;
