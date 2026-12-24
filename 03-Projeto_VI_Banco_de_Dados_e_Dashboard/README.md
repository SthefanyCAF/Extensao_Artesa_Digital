# Projeto de Extensão VI: Banco de Dados e Painel Interativo para Gestão do Negócio

*Capítulo 3 da série [Artesã Digital](../README.md).* **Faculdade Descomplica, Engenharia de Software.** Continuação dos projetos [IV](../01-Projeto_IV_Excel) (planilha de controle) e [V](../02-Projeto_V_Precificacao_e_Canais) (preços e canais digitais): agora as informações saem das **planilhas soltas** e passam a viver em um **banco de dados SQLite**, lido por um **painel para celular** que responde às quatro perguntas que a artesã faz sobre o próprio negócio.

> ## ⚠️ Transparência sobre os dados
> **Todos os dados deste repositório são fictícios**, gerados por programa (`Src/gerar_dados_vi.py`): a artesã ("Ateliê Ponto Feito"), os produtos, as vendas, os formulários e as notas não existem.
> O projeto real foi feito com uma participante real; os dados dela, o relatório, o termo de autorização, as fotos e o diário de campo são privados e **não estão aqui**.
> Os números são **demonstrações do que o banco e o painel calculam**, não resultados medidos da intervenção. As respostas dos formulários antes/depois também são valores de demonstração.

## Em uma frase
**Um banco de dados de um arquivo só, com conferência de 100% da migração, quatro *views* (uma por pergunta do negócio), um painel de coluna única para o celular, a sugestão da comunidade sobre o limite do MEI e 25 testes automáticos.**

## O problema e o objetivo

Depois dos Projetos IV e V, o ateliê tinha **boas planilhas, mas espalhadas**: produtos e preços repetidos em várias abas, vendas com e sem origem anotada e nenhuma regra que impedisse um dado errado. Cada pergunta ("qual canal traz mais venda?") exigia refazer uma tabela. E a artesã, que **usa o celular** e tem um **notebook antigo e lento**, não conseguia consultar nada sozinha.

**Objetivo geral:** estruturar um banco de dados simples e um painel interativo que juntem estoque, vendas e canais de venda, ampliando a capacidade de análise e de decisão da artesã.

**Objetivos específicos** (como estão no plano):
1. Migrar os dados das planilhas para um banco estruturado;
2. Fazer um painel com os indicadores-chave: **faturamento, produtos mais vendidos, canal de venda e margem**;
3. Capacitar a participante a usar o painel de forma autônoma;
4. Aplicar uma metodologia formal de feedback, **antes e depois**;
5. Documentar indicadores de avaliação **mensuráveis**.

## As cinco etapas

```mermaid
flowchart LR
    E1["1. Diagnóstico<br/>4 perguntas e<br/>limites do celular"] --> E2["2. Modelagem<br/>5 tabelas SQLite"]
    E2 --> E3["3. Migração<br/>pandas + conferência<br/>de 100%"]
    E3 --> E4["4. Painel<br/>views, celular<br/>e Power BI"]
    E4 --> E5["5. Capacitação<br/>e feedback<br/>antes/depois"]
```

| Etapa | O que foi feito | Onde |
|---|---|---|
| 1. Diagnóstico | Revisão das planilhas, as 4 perguntas do negócio e as limitações (notebook antigo, preferência pelo celular) | [`01-Diagnostico/`](./01-Diagnostico/diagnostico_e_requisitos.md) |
| 2. Modelagem | 5 tabelas normalizadas, regras de integridade no próprio banco e 9 *views* | [`02-Banco_de_Dados/modelagem.md`](./02-Banco_de_Dados/modelagem.md), [`Banco/sql/`](./Banco/sql) |
| 3. Migração | Planilhas (CSV) para o SQLite com pandas, validação antes de gravar e conferência linha a linha | [`migracao_e_conferencia.md`](./02-Banco_de_Dados/migracao_e_conferencia.md) |
| 4. Painel | Uma coluna, letra grande, filtro de período; versão em imagem para uso sem internet; guia para refazer no Power BI | [`03-Dashboard/`](./03-Dashboard/guia_power_bi.md) |
| 5. Capacitação e feedback | Roteiro de 60 a 75 minutos no celular, guia rápido de uma página, formulários e diário de campo | [`04-Capacitacao_e_Feedback/`](./04-Capacitacao_e_Feedback/plano_da_capacitacao.md) |

## Limite do MEI e as notas fiscais (sugestão da comunidade)

O MEI só pode faturar **R$ 81.000,00 por ano** (2025 e 2026). Uma pessoa da comunidade, no post do Projeto IV, lembrou que o limite tem **faixas de tolerância** e que **a receita deve bater com as notas fiscais emitidas** (vendas para empresas exigem nota). Esta é a primeira parte do projeto depois da sugestão, e ela entrou no banco:

- A view **`vw_limite_mei`** mostra o acumulado do ano, a **projeção** pelo ritmo atual e um **semáforo com a consequência de cada faixa**: até 70% (verde), 70 a 90% (amarelo), 90 a 100% (laranja), até 20% acima do limite (sai do MEI no ano seguinte e paga a diferença no DAS de janeiro) e mais de 20% acima (desenquadramento retroativo a 1º de janeiro).
- A tabela **Vendas** ganhou **`tipo_cliente`** (PF ou PJ) e **`nota_fiscal`** (emitida, pendente ou não se aplica), e a view **`vw_notas_pendentes`** lista o que falta emitir.
- Os dados fictícios respeitam o teto por uma **trava automática** no gerador.

Regras, fontes e a observação de que **não substitui o contador**: [`01-Projeto_IV_Excel/Docs/LIMITE_MEI.md`](../01-Projeto_IV_Excel/Docs/LIMITE_MEI.md).

## Ressalvas do professor

O relatório do Projeto V apontou: atuação pouco estruturada, falta de métricas claras, metodologia de feedback, reflexão crítica e escalabilidade. O mapa de onde cada uma é tratada está em [`Docs/RESSALVAS_DO_PROFESSOR.md`](./Docs/RESSALVAS_DO_PROFESSOR.md); os principais documentos são [`CRONOGRAMA_E_RECURSOS.md`](./Docs/CRONOGRAMA_E_RECURSOS.md), [`INDICADORES_DE_AVALIACAO.md`](./Docs/INDICADORES_DE_AVALIACAO.md) e [`REFLEXAO_CRITICA.md`](./Docs/REFLEXAO_CRITICA.md).

## Estrutura da pasta

```text
03-Projeto_VI_Banco_de_Dados_e_Dashboard/
├── README.md                          # Esta página
├── requirements.txt                   # pandas (e, opcionais, matplotlib e playwright)
├── 01-Diagnostico/                    # As 4 perguntas, as limitações e os requisitos
├── 02-Banco_de_Dados/                 # Modelagem (diagrama e dicionário) e migração
├── 03-Dashboard/                      # Guia do Power BI e o painel em HTML para celular
├── 04-Capacitacao_e_Feedback/         # Roteiro, guia rápido de uma página, formulários e diário
├── Banco/sql/                         # schema.sql, views.sql e consultas de exemplo (artesa.db é gerado, não versionado)
├── Src/                               # Gerador de dados, criação do banco, migração, conferência, registro de venda, painel e gráficos
├── Tests/                             # 25 testes automáticos
├── Dados_Ficticios/                   # "Planilhas" de origem (CSV) e gabarito
├── Exports_PowerBI/                   # CSV prontos para importar no Power BI
└── Docs/                              # Cronograma, indicadores, reflexão, ressalvas, passo a passo e imagens
```

## Como reproduzir

Pré-requisitos: **Python 3.9+** (o SQLite já vem com ele; precisa ser 3.25 ou mais novo) e `pandas` (`pip install -r requirements.txt`). No **Git Bash**, na pasta deste capítulo:

```bash
export PYTHONUTF8=1
python Src/gerar_dados_vi.py        # planilhas fictícias (CSV) e gabarito
python Src/migrar_para_sqlite.py    # cria Banco/artesa.db e migra
python Src/conferir_migracao.py     # compara planilha x banco, linha a linha
python Src/gerar_dashboard.py       # painel em 03-Dashboard/painel_celular.html
python Tests/test_banco_vi.py       # 25 testes
```

Esperado, em ordem:
- `vendas=768 linhas (583 pedidos) | produtos=14 materiais=11 compras=144 despesas=111 feedback=14`
- `Vendas 768 linhas`, `Integridade do SQLite: ok`, `Chaves estrangeiras com problema: 0`
- `Registros conferidos corretamente: 816 | divergências: 0`
- `Ran 25 tests ... OK`

O passo a passo completo (com o Power BI e o registro de uma venda nova) está em [`Docs/COMO_CONSTRUIR_O_BANCO_E_O_PAINEL.md`](./Docs/COMO_CONSTRUIR_O_BANCO_E_O_PAINEL.md).
*Os dados continuam os dos capítulos IV e V: o gerador do capítulo V ganhou um parâmetro opcional (`ate`) para a simulação continuar até 17/09/2026. Sem ele, os arquivos do capítulo V saem idênticos.*

## Resultados da demonstração (dados fictícios)

### O painel
Coluna única, fonte mínima de 16 px, seletor de período no topo. Abre no navegador do celular, **sem internet** e sem instalar nada ([`painel_celular.html`](./03-Dashboard/painel_celular.html)); a imagem abaixo é a **versão estática** (ano de 2026) para consultar sem conexão.

<p align="center"><img src="./Docs/imagens/painel_celular.png" alt="Painel do ateliê no celular, em coluna única" width="320"></p>

### As quatro perguntas e as respostas do banco

| Pergunta | Resposta (de jan/2025 a 15/09/2026) | *View* |
|---|---|---|
| **Quanto eu faturo?** | R$ **61.550,80** em **583 pedidos** (ticket médio R$ 105,58). Melhor mês: maio de 2025, R$ 4.257,10 | `vw_faturamento_mensal` |
| **O que mais vendo?** | **Chaveiro de crochê** (250 un.), depois o sousplat (230 un.) e o gorro (105 un.). Quem mais **fatura** é a manta de bebê (R$ 10.180,80) | `vw_produto_ranking` |
| **De onde vêm as vendas?** (desde 10/04/2026) | **WhatsApp 29,7%**, feira local 23,5%, Instagram 21,7%, indicação 18,0% e encomenda presencial 7,1%. **Canais digitais somam 51,4%** de R$ 17.920,40 em 155 pedidos | `vw_origem_vendas` |
| **Qual peça dá mais lucro?** | **Jogo de porta-copos** tem a maior margem (**43,9%**). **8 de 14** peças estão na meta de 20%; as **bolsas** continuam abaixo do custo (pequena −8,9%, grande −11,4%), como o capítulo V já indicava | `vw_margem_produto` |

![Margem por peça](./Docs/imagens/grafico_margem_produtos.png)

### Limite do MEI
- 2025: R$ 36.945,70 (**45,6%** do limite de R$ 81.000,00).
- 2026 até 15/09: R$ 24.605,10 (**30,4%**); no ritmo atual, o ano fecha perto de R$ 34.809,54 (**43,0%**). Faixa **VERDE**.
- **2 pedidos para empresa (PJ) estão com a nota fiscal pendente** (R$ 206,90 e R$ 194,10), dos 9 pedidos PJ registrados desde 25/04/2026.

![Limite do MEI em 2026](./Docs/imagens/grafico_limite_mei_2026.png)

### Os indicadores (valores de demonstração)

| Indicador | Meta | Exemplo fictício |
|---|---|---|
| Redução do tempo de controle manual | ≥ 30% | 3,0 h → 1,8 h por semana (**−40%**) |
| Uso autônomo do painel | Navega sozinha | **4 de 5** tarefas sozinha (registrar venda, com apoio) |
| Satisfação | Nota ≥ 4 | **4** |
| Integridade da migração | 100% conferidos | **816 registros, 0 divergências** (medido de verdade, sobre os dados fictícios) |

Detalhes e leitura crítica: [`Docs/INDICADORES_DE_AVALIACAO.md`](./Docs/INDICADORES_DE_AVALIACAO.md).

## Limitações e evidências

**Evidências.** O repositório não guarda fotos nem relatos reais. O que existe aqui: o **código** que gera, migra e confere os dados; o **painel** (HTML e imagem); os **testes**; os **documentos** de cronograma, capacitação e indicadores. No projeto real, a evidência visual da capacitação é uma fotografia, e o uso do dia a dia ficou registrado no **diário de campo** e nos **formulários** (privados).

**Limitações** (detalhes em [`Docs/REFLEXAO_CRITICA.md`](./Docs/REFLEXAO_CRITICA.md)):
- **A manutenção do banco ainda depende de quem desenvolve.** A autonomia plena não foi alcançada; é o tema do Projeto VII.
- O **estoque de materiais não baixa sozinho** quando uma venda é registrada.
- O painel depende de **internet** no momento da consulta; a imagem estática funciona sem ela, mas **não é interativa e fica desatualizada**.
- Cerca de **10 semanas** é pouco para ver efeito no faturamento; por isso o faturamento não é indicador.
- **Dados fictícios:** o repositório demonstra o **método**; os resultados de campo estão no relatório privado.
- A **sobra estimada** por peça mistura preços antigos de venda com o custo de hoje. Para decidir preço, use a **margem atual**.
- O **painel em HTML é uma réplica** do painel do Power BI; o `.pbix` não é versionado (regra do repositório).

## O que aprendi

- **Começar pelas perguntas.** Um painel nasce das perguntas de quem decide, não dos dados que existem. Quatro perguntas viraram quatro *views*.
- **O banco protege o dado.** Regras no próprio banco (chave estrangeira, lista de canais, valor positivo) pegam erros que a planilha deixava passar. E um **teste que estraga o banco de propósito** mostra que o conferidor funciona.
- **Conferir a migração, de verdade.** "Migrei" não basta: 816 registros comparados linha a linha, por outro caminho, é o que dá segurança.
- **A solução se molda a quem usa.** Celular, letra grande, uma coluna e uma imagem para quando falta internet pesaram mais do que o gráfico mais bonito.
- **Ouvir a comunidade melhora o projeto.** A dica sobre as faixas do MEI e as notas fiscais virou semáforo, dois campos e um aviso.
- **Dizer o que ainda não está pronto.** A manutenção depende de mim: escrevi isso no README, não escondi.

## Próximos passos
1. **Projetos VII e VIII:** levar o modelo a um **grupo de 2 a 4 empreendedoras** ou a uma associação, com manutenção mais simples (um formulário no lugar da linha de comando) e comparação de resultados.
2. Baixar o **estoque** automaticamente ao registrar uma venda (ficha técnica no banco).
3. Guardar **compras e despesas** no banco, para o painel mostrar o resultado do mês.
4. Medir o **tempo** com cronômetro em uma semana real, antes e depois.

## Referências
- Documentação do SQLite: <https://www.sqlite.org/docs.html>
- Documentação do pandas: <https://pandas.pydata.org/docs/>
- Documentação do Power BI (medidas DAX e layout de telefone): <https://learn.microsoft.com/power-bi/>
- Limite do MEI e DAS: ver [`LIMITE_MEI.md`](../01-Projeto_IV_Excel/Docs/LIMITE_MEI.md) (Lei Complementar 123/2006 e Portal do Empreendedor).

## Autora
Feita por **Sthéfany Ferreira**, em transição para Engenharia de Dados.

· LinkedIn: <https://www.linkedin.com/in/sthefanycaf/>
· GitHub: <https://github.com/SthefanyCAF>
