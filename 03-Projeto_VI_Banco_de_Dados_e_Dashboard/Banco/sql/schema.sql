-- Banco de dados do Ateliê Ponto Feito (FICTÍCIO). SQLite 3.25 ou mais novo.
-- Cinco tabelas: as quatro do relatório (Produtos, Materiais, Vendas, Feedback) e Parametros (valores que o painel usa).
PRAGMA foreign_keys = ON;

CREATE TABLE Parametros (
    chave  TEXT PRIMARY KEY,
    valor  REAL NOT NULL,
    descricao TEXT
);

CREATE TABLE Produtos (
    id_produto         INTEGER PRIMARY KEY,
    codigo             TEXT    NOT NULL UNIQUE,          -- o código da planilha (P01, P02...)
    nome               TEXT    NOT NULL,
    categoria          TEXT    NOT NULL,
    custo_producao     REAL    NOT NULL CHECK (custo_producao >= 0),   -- da calculadora do capítulo V (material + trabalho + fixos + embalagem)
    preco_venda        REAL    NOT NULL CHECK (preco_venda > 0),
    tempo_producao_min INTEGER NOT NULL CHECK (tempo_producao_min > 0)
);

CREATE TABLE Materiais (
    id_material    INTEGER PRIMARY KEY,
    codigo         TEXT NOT NULL UNIQUE,                 -- M01, M02...
    nome           TEXT NOT NULL,
    unidade        TEXT NOT NULL,
    custo_unitario REAL NOT NULL CHECK (custo_unitario >= 0),     -- custo médio das compras
    qtd_estoque    REAL NOT NULL CHECK (qtd_estoque >= 0),
    estoque_minimo REAL NOT NULL CHECK (estoque_minimo >= 0)
);

CREATE TABLE Vendas (
    id_venda        INTEGER PRIMARY KEY AUTOINCREMENT,
    pedido          INTEGER NOT NULL,                    -- um pedido pode ter mais de uma linha (um produto por linha)
    id_produto      INTEGER NOT NULL REFERENCES Produtos (id_produto),
    data_venda      TEXT    NOT NULL CHECK (data_venda GLOB '[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]'),   -- AAAA-MM-DD
    quantidade      INTEGER NOT NULL CHECK (quantidade > 0),
    canal_venda     TEXT    NOT NULL CHECK (canal_venda IN ('WhatsApp', 'Instagram', 'Feira local', 'Indicação', 'Encomenda presencial', 'Não registrado')),
    valor_total     REAL    NOT NULL CHECK (valor_total >= 0),   -- quantidade x preço da época
    forma_pagamento TEXT    NOT NULL CHECK (forma_pagamento IN ('pix', 'dinheiro', 'cartao', 'fiado')),
    tipo_cliente    TEXT    CHECK (tipo_cliente IS NULL OR tipo_cliente IN ('PF', 'PJ')),      -- NULL = ainda não registrado (antes de 25/04/2026)
    nota_fiscal     TEXT    CHECK (nota_fiscal IS NULL OR nota_fiscal IN ('emitida', 'pendente', 'não se aplica'))
);
CREATE INDEX idx_vendas_data    ON Vendas (data_venda);
CREATE INDEX idx_vendas_produto ON Vendas (id_produto);
CREATE INDEX idx_vendas_pedido  ON Vendas (pedido);

CREATE TABLE Feedback (
    id_registro    INTEGER PRIMARY KEY AUTOINCREMENT,
    data           TEXT NOT NULL CHECK (data GLOB '[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]'),
    momento        TEXT NOT NULL CHECK (momento IN ('antes', 'depois')),
    pergunta       TEXT NOT NULL,
    resposta       TEXT,                                  -- perguntas abertas
    valor_numerico REAL                                   -- notas de 1 a 5 e as horas por semana
);
