-- Consultas de exemplo (para aprender). Abra Banco/artesa.db em um visualizador de SQLite e rode uma de cada vez.

-- 1. Quanto eu faturo, mês a mês?
SELECT ano_mes, faturamento, pedidos FROM vw_faturamento_mensal ORDER BY ano_mes;

-- 2. Quais as 5 peças que mais vendo (em unidades)?
SELECT produto, unidades, faturamento FROM vw_produto_ranking ORDER BY unidades DESC LIMIT 5;

-- 3. De onde vêm as minhas vendas (a partir de 10/04/2026)?
SELECT canal, pedidos, faturamento, ROUND(100 * pct_faturamento, 1) AS pct FROM vw_origem_vendas ORDER BY faturamento DESC;

-- 4. Qual peça dá mais lucro, por unidade, no preço de hoje?
SELECT produto, preco_venda, custo_producao, ROUND(100 * margem_atual, 1) AS margem_pct, situacao
FROM vw_margem_produto ORDER BY margem_atual DESC;

-- 5. Estou perto do limite do MEI? (com a consequência de cada faixa)
SELECT ano, acumulado, ROUND(100 * pct_limite, 1) AS pct, faixa, consequencia FROM vw_limite_mei;

-- 6. Quais pedidos para empresa estão sem nota fiscal?
SELECT * FROM vw_notas_pendentes;

-- 7. Perguntas que a planilha não respondia de primeira: vendas por canal e por mês
SELECT ano_mes, canal_venda, ROUND(SUM(valor_total), 2) AS faturamento
FROM vw_vendas_detalhe WHERE canal_venda <> 'Não registrado' GROUP BY ano_mes, canal_venda ORDER BY ano_mes, faturamento DESC;
