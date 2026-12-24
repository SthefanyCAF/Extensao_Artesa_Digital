# Cronograma e recursos (10 semanas)

Atende à ressalva do Projeto V: **cronograma, recursos e indicadores explícitos**. Período do projeto: **10/07/2026 a 17/09/2026**.

## Cronograma
| Semana | Período | Atividade | Onde está neste repositório |
|---|---|---|---|
| 1 | 10/07 a 16/07 | Diagnóstico: revisão das planilhas, conversa sobre o que ela precisa acompanhar, limitações de equipamento (notebook antigo, preferência pelo celular) | [`01-Diagnostico/`](../01-Diagnostico/diagnostico_e_requisitos.md) |
| 2 | 17/07 a 23/07 | Formulário pré-intervenção e definição dos indicadores | [`formularios_e_diario_de_campo.md`](../04-Capacitacao_e_Feedback/formularios_e_diario_de_campo.md), [`INDICADORES_DE_AVALIACAO.md`](INDICADORES_DE_AVALIACAO.md) |
| 3 | 24/07 a 30/07 | Modelagem do banco: tabelas, campos e relacionamentos | [`modelagem.md`](../02-Banco_de_Dados/modelagem.md), [`schema.sql`](../Banco/sql/schema.sql) |
| 4 | 31/07 a 06/08 | Migração das planilhas com Python (pandas) e conferência cruzada | [`migrar_para_sqlite.py`](../Src/migrar_para_sqlite.py), [`conferir_migracao.py`](../Src/conferir_migracao.py) |
| 5 | 07/08 a 13/08 | Primeira versão do painel ligada ao banco | [`views.sql`](../Banco/sql/views.sql), [`guia_power_bi.md`](../03-Dashboard/guia_power_bi.md) |
| 6 | 14/08 a 20/08 | Layout para celular (coluna única, fontes maiores) e publicação do link | [`painel_celular.html`](../03-Dashboard/painel_celular.html) |
| 7 | 21/08 a 27/08 | Testes em condições de conexão diferentes e correção de usabilidade | [`REFLEXAO_CRITICA.md`](REFLEXAO_CRITICA.md) |
| 8 | 28/08 a 03/09 | Capacitação prática no celular | [`plano_da_capacitacao.md`](../04-Capacitacao_e_Feedback/plano_da_capacitacao.md) |
| 9 | 04/09 a 10/09 | Acompanhamento do uso, diário de campo, ajustes finais | [`formularios_e_diario_de_campo.md`](../04-Capacitacao_e_Feedback/formularios_e_diario_de_campo.md) |
| 10 | 11/09 a 17/09 | Formulário pós-intervenção, apuração dos indicadores, relatório | [`README.md`](../README.md) |

## Recursos
| Recurso | Para quê | Custo |
|---|---|---|
| Meu notebook | Desenvolver o banco e o painel | já tenho |
| Microsoft Excel | Fonte do histórico (Projetos IV e V) | já tenho |
| Python (pandas) | Tratar e migrar os dados | gratuito |
| SQLite | Banco de dados (um arquivo, sem servidor) | gratuito |
| Power BI Desktop | Construir o painel | gratuito |
| Power BI Mobile / link | Ler o painel no celular | gratuito (sujeito à licença para compartilhar) |
| Google Forms | Formulários antes e depois | gratuito |
| Câmera do celular | Registro da capacitação | já tem |
| Termo de autorização de participação e uso de imagem | Consentimento da participante | documento privado, não está aqui |

**O notebook antigo da artesã não é usado** nesta etapa, de propósito.
