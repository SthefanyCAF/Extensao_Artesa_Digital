# Etapa 1: diagnóstico e levantamento de dados

> Dados **fictícios** do Ateliê Ponto Feito. O projeto real seguiu o mesmo roteiro com uma participante real, cujos dados são privados.

## O ponto de partida
Depois dos capítulos [IV](../../01-Projeto_IV_Excel) e [V](../../02-Projeto_V_Precificacao_e_Canais), as informações do ateliê estavam em **planilhas soltas**: a de controle (estoque e finanças, jan/2025 a set/2025), a de precificação e o histórico com origem das vendas (a partir de 10/04/2026).
Problemas dessa situação:

| Problema | Consequência |
|---|---|
| Os mesmos produtos e preços repetidos em várias abas e arquivos | Alterar um preço em um lugar e esquecer o outro |
| Vendas com e sem origem anotada (antes e depois de 10/04/2026) | Não dá para somar tudo sem tratar |
| Nada impedia um dado errado (canal escrito de dois jeitos, produto que não existe) | Relatórios que não fecham |
| Sem visão pronta: cada pergunta exigia refazer tabela dinâmica | Quem não domina a planilha não consegue responder sozinha |

## O que a artesã quer saber (as 4 perguntas)
Em conversa com a participante, a lista de tudo que ela gostaria de acompanhar foi reduzida às perguntas que ela **usa para decidir**:

1. **Quanto eu faturo?** (por mês)
2. **O que mais vendo?**
3. **De onde vêm as minhas vendas?** (WhatsApp, Instagram, feira, indicação, encomenda)
4. **Qual peça dá mais lucro?** (margem de cada peça)

Quatro perguntas, quatro respostas na tela. Duas necessidades extras entraram por causa dos capítulos anteriores: o **limite anual do MEI** e a **nota fiscal** das vendas para empresa (veja [`LIMITE_MEI.md`](../../01-Projeto_IV_Excel/Docs/LIMITE_MEI.md)).

## Limitações de equipamento (mudam a solução)
- O **notebook da artesã é antigo e lento**; ela **prefere o celular** no dia a dia.
- Conexão de internet instável em alguns horários.

Decisões que saíram daí:
1. O painel é **construído no meu notebook** e **entregue a ela pelo celular**, em **coluna única, fontes grandes**, no navegador, sem instalar nada.
2. Existe uma **versão estática** (imagem) dos principais indicadores, para ver **sem internet**.
3. O banco é **SQLite**: um arquivo só, sem servidor, sem custo, que roda em qualquer computador.

## Requisitos
| # | Requisito | Como foi atendido |
|---|---|---|
| R1 | Dados em um só lugar, sem repetição | Banco SQLite com tabelas normalizadas ([modelagem](../02-Banco_de_Dados/modelagem.md)) |
| R2 | Nenhum dado se perde na mudança | Migração validada e **conferência de 100% dos registros** ([migração](../02-Banco_de_Dados/migracao_e_conferencia.md)) |
| R3 | Responder às 4 perguntas | Uma *view* SQL para cada pergunta |
| R4 | Ler no celular, com letra grande | Painel em coluna única ([guia do painel](../03-Dashboard/guia_power_bi.md)) |
| R5 | Funcionar sem internet | Versão em imagem do painel |
| R6 | Acompanhar o limite do MEI e as notas fiscais | View `vw_limite_mei` (semáforo com a consequência de cada faixa) e `vw_notas_pendentes` |
| R7 | A artesã registrar uma venda nova | `Src/registrar_venda.py` (com apoio, na primeira fase) |

## Volume de dados levantado (fictício)
768 linhas de venda (583 pedidos) de jan/2025 a 15/09/2026, 14 produtos, 11 materiais, 144 compras e 111 despesas (estas duas últimas ficam na planilha: o painel não as usa).
