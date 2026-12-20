# Projeto de Extensão IV: Digitalização Produtiva para Empreendedores

*Capítulo 1 da série [Artesã Digital](../README.md).* **Faculdade Descomplica, Engenharia de Software.** Capacitação de uma artesã microempreendedora (MEI) para digitalizar o controle de estoque e das finanças do negócio com o Microsoft Excel, saindo do caderno para uma planilha organizada, com **acompanhamento do limite anual do MEI**.

> ## ⚠️ Transparência sobre os dados
> **Todos os dados deste repositório são fictícios.** A artesã ("Ateliê Ponto Feito"), os clientes, os produtos, os preços e todos os valores foram **gerados por um programa** (`Src/gerar_dados_brutos.py`).
> O projeto de extensão real foi feito com uma participante real; os dados dela são privados e **não estão aqui**, e nenhuma informação pessoal dela aparece neste repositório.
> Este repositório é uma **reconstrução para portfólio**: mostra o método, as planilhas e as análises com dados de demonstração.
> Os números apresentados são **demonstrações do que a planilha calcula**, não resultados medidos da intervenção.

## Visão geral

Muitas microempreendedoras controlam vendas, estoque e dinheiro no caderno ou de cabeça. Isso gera erros de conta, falta de material na hora de produzir, dúvida sobre quais produtos compensam e nenhum acompanhamento do total vendido no ano, o que é um risco para quem é MEI.

O projeto segue **quatro etapas**: diagnóstico, desenvolvimento, capacitação e análise com acompanhamento. O resultado é uma planilha (`Controle_Artesa.xlsx`) com cadastros, vendas, compras, despesas, estoque com alerta, custo por produto, resumo financeiro mensal e controle do limite do MEI, além de um guia rápido, uma sessão de análise e um plano de suporte.

## Contexto e objetivos

**Público-alvo:** uma artesã microempreendedora individual (MEI), adulta, com renda modesta e pouca experiência com planilhas. **Participantes:** uma pessoa. **Ação:** 21/08/2025 a 04/09/2025, cerca de 20 horas (segunda a sexta, duas horas por dia).

Este é o **Projeto de Extensão IV** de uma série de projetos com a mesma artesã: depois dele vieram a precificação estratégica, o catálogo digital e as redes sociais (Projeto V) e um banco de dados com painel (Projeto VI). A planilha aqui é a base de tudo.

### Objetivos
1. Digitalizar o controle de estoque e das finanças (do caderno para a planilha).
2. Reduzir erros e o tempo gasto com contas.
3. Capacitar a artesã a usar e atualizar a planilha sozinha.
4. Ajudar a decidir com dados: produtos mais lucrativos, materiais mais caros e ajuste de preços.
5. *(Acréscimo deste portfólio)* Acompanhar o limite anual do MEI.

### As quatro etapas

| Etapa | Horas | O que acontece | Pasta |
|---|---|---|---|
| 1. Diagnóstico e planejamento | 4 h | Entrevista, observação do caderno e definição do escopo | [`01-Diagnostico/`](./01-Diagnostico) |
| 2. Desenvolvimento e personalização | 6 h | Construção da planilha com a linguagem do artesanato | [`02-Desenvolvimento/`](./02-Desenvolvimento) |
| 3. Capacitação e treinamento | 6 h | Sessões com prática orientada e entrega do guia rápido | [`03-Capacitacao/`](./03-Capacitacao) |
| 4. Análise e acompanhamento | 4 h | Sessão de análise e suporte pós-implementação | [`04-Analise_Acompanhamento/`](./04-Analise_Acompanhamento) |

## Uma preocupação extra: o limite do MEI

O MEI só pode **faturar até R$ 81.000,00 por ano** (limite em 2025 e 2026; uma lei aprovada em outubro de 2026 sobe o teto para R$ 110 mil em 2027 e R$ 140 mil em 2028). Esse limite conta a **receita bruta**, isto é, tudo o que foi vendido, antes de descontar material e despesas. Quem só olha "o que sobrou" pode passar do teto sem perceber.

O projeto trata isso de três formas:

1. **Dados fictícios sempre abaixo do limite.** O gerador tem uma trava que se recusa a produzir uma base acima de R$ 81.000,00 por ano, com algum mês acima de R$ 6.750,00 ou com projeção anual acima de 70% do limite. Há testes automáticos.
2. **Aba `Limite_MEI` na planilha**, com acumulado do ano, percentual usado, semáforo (OK, cuidado, atenção, acima do limite) e projeção.
3. **Regra ética:** a aba serve para acompanhar e planejar, **nunca para deixar de registrar vendas**. Se a projeção se aproximar do limite, a orientação é procurar o Sebrae ou um contador.

Regras, valores do DAS, fontes e datas de consulta: [`Docs/LIMITE_MEI.md`](./Docs/LIMITE_MEI.md). *Este material não substitui orientação contábil.*

## Dados fictícios (brutos, de referência e gabarito)

Os dados ficam em [`Dados_Ficticios/`](./Dados_Ficticios) (a pasta não se chama `Data/` de propósito: são dados pequenos e fictícios, pensados para ser públicos). O **caderno** (janeiro a agosto) é **bagunçado como o de verdade**:

- datas às vezes sem o ano (`05/03`), que o Excel completa com o ano errado se você não tomar cuidado;
- o mesmo produto escrito de várias formas (`bolsinha crochê`, `Bolsa pequena`);
- valores como `89,90`, `R$ 89,90` e `89,9`; quantidade vazia significando 1;
- formas de pagamento escritas de vários jeitos (`pix`, `din`, `cartão`);
- fiado com observação (`recebido 20/03` ou `em aberto`);
- **4 erros de digitação** que nenhuma tabela resolve, só uma pessoa.

| Pasta | Conteúdo |
|---|---|
| `Raw/` | Caderno de vendas (281 linhas, 217 pedidos), compras (100) e despesas (71) |
| `Referencia/` | Cadastros limpos e tabelas de-para (descrição do caderno → código) |
| `Pratica/` | Dados de treino da capacitação (8 vendas, 4 compras) |
| `Acompanhamento/` | Setembro já com códigos e os recebimentos de fiado |
| `Gabarito/` | Números esperados (`ESPERADO.md` para ler, `esperado.json` para o conferidor) |

A base é **reprodutível**: `python Src/gerar_dados_brutos.py` gera sempre os mesmos arquivos (semente 42). Descrição completa das colunas: [`Dados_Ficticios/LEIA-ME.md`](./Dados_Ficticios/LEIA-ME.md).

## As etapas em detalhe

### 1. Diagnóstico e planejamento
Entrevista inicial para entender o fluxo de trabalho: produtos, controle de estoque e finanças, dificuldades. Observação do caderno com uma lista de verificação (datas, nomes, fiado, despesas misturadas). Definição do escopo: uma planilha de estoque e outra de finanças básicas, juntas num arquivo.
Arquivos: [`roteiro_de_entrevista.md`](./01-Diagnostico/roteiro_de_entrevista.md), [`fluxo_atual_antes.md`](./01-Diagnostico/fluxo_atual_antes.md) (antes e depois em Mermaid) e [`escopo_do_projeto.md`](./01-Diagnostico/escopo_do_projeto.md).

### 2. Desenvolvimento e personalização
Modelos de planilha com nomes de colunas e abas que fazem sentido no dia a dia dela ("Entrada de Materiais", "Vendas"). Fórmulas básicas: `SOMASE`/`SOMASES` para totalizar e `PROCV` para buscar preços automaticamente. Formatação condicional que alerta quando o estoque de um material está baixo, e semáforo para o limite do MEI. Migração do caderno com tabelas de-para e fórmulas de limpeza.
Arquivos: a planilha pronta [`Controle_Artesa.xlsx`](./02-Desenvolvimento/Controle_Artesa.xlsx) (gerada por [`Src/construir_planilha.py`](./Src/construir_planilha.py) em 12 versões), [`02-Desenvolvimento/README.md`](./02-Desenvolvimento/README.md) (estrutura das abas e versões) e [`Docs/COMO_CONSTRUIR_A_PLANILHA.md`](./Docs/COMO_CONSTRUIR_A_PLANILHA.md) (passo a passo à mão, com conferências).

### 3. Capacitação e treinamento
Sessões de treinamento com **prática orientada**: ela registra vendas e entradas de estoque fictícias para se familiarizar. Ao final, recebe um **guia rápido** com o passo a passo.
Arquivos: [`plano_da_capacitacao.md`](./03-Capacitacao/plano_da_capacitacao.md), [`guia_rapido.md`](./03-Capacitacao/guia_rapido.md) e [`pratica_orientada.md`](./03-Capacitacao/pratica_orientada.md).

### 4. Análise e acompanhamento
Sessão de análise para identificar os produtos mais lucrativos, os materiais que mais pesam no custo e simular ajustes de preço. Suporte pós-implementação por tempo determinado, com lista de autonomia.
Arquivos: [`roteiro_da_sessao_de_analise.md`](./04-Analise_Acompanhamento/roteiro_da_sessao_de_analise.md), [`analise_produtos_e_custos.md`](./04-Analise_Acompanhamento/analise_produtos_e_custos.md) e [`plano_de_suporte_pos_implementacao.md`](./04-Analise_Acompanhamento/plano_de_suporte_pos_implementacao.md).

## Estrutura deste capítulo

```text
01-Projeto_IV_Excel/
├── README.md
├── 01-Diagnostico/                  # Etapa 1: entrevista, fluxo antes/depois, escopo
├── 02-Desenvolvimento/              # Etapa 2: estrutura da planilha e Controle_Artesa.xlsx
├── 03-Capacitacao/                  # Etapa 3: plano das sessões, guia rápido, prática orientada
├── 04-Analise_Acompanhamento/       # Etapa 4: sessão de análise, análise de custos, suporte
├── Dados_Ficticios/                 # Dados brutos, referência, prática, acompanhamento e gabarito
├── Docs/                            # Passo a passo da planilha, limite do MEI e imagens
├── Src/gerar_dados_brutos.py        # Gerador de dados reprodutível, com trava do limite do MEI
├── Src/construir_planilha.py        # Gerador da planilha de referência (12 versões)
└── Tests/                           # Testes dos dados, testes da planilha e conferidor
```

## Como reproduzir

Requisitos: Python 3.9 ou superior (testado no 3.12) e Excel (o passo a passo usa as funções em português). Para o conferidor: `pip install openpyxl`.

```powershell
# (na pasta 01-Projeto_IV_Excel)
# 1) Gerar os dados fictícios (e o gabarito)
python Src/gerar_dados_brutos.py
# Esperado: caderno: vendas=281 (pedidos=217) compras=100 despesas=71
#           receita jan-ago: R$ 23068.80 | jan-set: R$ 25458.10 | projeção do ano: R$ 33944.13 (41.9% do limite do MEI)

# 2) Rodar os testes
python -m unittest discover -s Tests -v
# Esperado: Ran 28 tests ... OK  (sem o openpyxl, 10 testes são ignorados)

# 3) Conferir a planilha pronta (ou a sua, montada à mão com Docs/COMO_CONSTRUIR_A_PLANILHA.md)
python Tests/conferir_planilha.py 02-Desenvolvimento/Controle_Artesa.xlsx --etapa migracao
# Esperado: Etapa 'migracao': 191 conferências corretas, 0 divergências.
python Tests/conferir_planilha.py 02-Desenvolvimento/Controle_Artesa.xlsx --etapa acompanhamento
# Esperado: Etapa 'acompanhamento': 199 conferências corretas, 0 divergências.
```

Para gerar a planilha de referência de novo: `python Src/construir_planilha.py --versao 12 --saida 02-Desenvolvimento/Controle_Artesa.xlsx` (abra no Excel e salve antes de conferir).

Os valores exatos da semente 42 foram calibrados no Python 3.12. O que foi testado e como: os dados, o gabarito, a estrutura da planilha, as fórmulas de limpeza e os cálculos das abas foram testados por programa (LibreOffice); nomes de menus do Excel e a leitura de números com vírgula decimal não foram testados no Excel.

## Resultados (demonstração com dados fictícios)

> Estes números mostram **o que a planilha calcula** com a base fictícia. Não são resultados de uma pessoa real.

### Panorama (janeiro a setembro de 2025)

| Indicador | Valor |
|---|---|
| Pedidos / linhas de venda | 239 / 308 |
| Receita bruta | R$ 25.458,10 |
| Recebido / a receber (fiado) | R$ 25.274,20 / R$ 183,90 |
| Compras de material | R$ 10.587,89 |
| Outras despesas (inclui DAS do MEI) | R$ 2.627,64 |
| **Limite do MEI usado até setembro** | **31,43%** de R$ 81.000,00 |
| Projeção do ano (média × 12) | R$ 33.944,13 (41,9% do limite) |
| Maior mês (maio) | R$ 4.257,10, abaixo da média mensal de referência (R$ 6.750,00) |

### O que a análise mostra
- **Produtos que mais deixam dinheiro:** manta de bebê (R$ 3.950,55), gorro (R$ 1.656,09), sousplat (R$ 1.412,85), kit lembrancinha (R$ 1.156,55) e painel de macramê (R$ 1.097,83).
- **Vender muito não é lucrar muito:** o sousplat e o chaveiro vendem mais unidades, mas cada um rende pouco; as bolsas têm margem de 29% a 32% e, por hora trabalhada, rendem cerca de R$ 6,40 a R$ 6,60.
- **Materiais que pesam:** barbante, lã e fio de algodão somam 72,3% das compras.
- **Simulação de preço:** subir R$ 10 na bolsa pequena leva a margem de 29,3% para 36,3% (mantidas as quantidades).

Detalhes em [`04-Analise_Acompanhamento/analise_produtos_e_custos.md`](./04-Analise_Acompanhamento/analise_produtos_e_custos.md).

### Objetivos do projeto e como o repositório os trata

| Objetivo | O que o projeto entrega | Onde ver |
|---|---|---|
| Digitalização do controle | Planilha com cadastros, vendas, compras, despesas, estoque e finanças; migração do caderno | `02-Desenvolvimento/`, `Docs/COMO_CONSTRUIR_A_PLANILHA.md` |
| Aumento da produtividade | Totais, preços e custos calculados por fórmula, no lugar de contas à mão | Abas `Vendas`, `Financas`, `Produtos` |
| Capacitação e autonomia | Prática orientada, guia rápido e lista de autonomia | `03-Capacitacao/`, `04-.../plano_de_suporte_pos_implementacao.md` |
| Melhora na tomada de decisão | Produtos mais lucrativos, materiais que pesam, ajuste de preços e acompanhamento do limite do MEI | `04-Analise_Acompanhamento/`, aba `Limite_MEI` |

Mudanças de tempo e de produtividade da participante real **não são medidas aqui**: o relatório original descreve o impacto de forma qualitativa, e os dados deste repositório são fictícios.

## Limitações

- **Dados fictícios.** Os padrões (sazonalidade, margens, fiado) vêm de regras programadas; nenhuma conclusão sobre o mercado artesanal pode ser tirada deles.
- **Sem medição de antes e depois.** Não há linha de base nem metas numéricas medidas com uma pessoa real.
- **Lucro "de material".** O lucro desconta só o material; o tempo de trabalho aparece apenas no exercício de lucro por hora.
- **Caixa simplificado.** "Recebido" soma as vendas pagas no mês da venda, não na data do recebimento.
- **Estoque teórico.** O consumo vem da ficha técnica; perdas e sobras não são medidas.
- **Receita do MEI pela data da venda,** inclusive fiado não recebido (escolha cautelosa; confirmar a regra com Sebrae ou contador).
- **Excel como limite.** Com mais produtos, mais pessoas ou mais histórico, a planilha fica difícil de manter, e um banco de dados com painel passa a valer a pena (é o caminho do Projeto de Extensão VI).
- **Não testado no Excel:** nomes de menus e a leitura de números com vírgula decimal.

## Evidências

Imagens geradas **a partir da planilha de referência** e da **saída real do conferidor**, com dados fictícios (sem informação pessoal de ninguém).

### Conferência com o gabarito (saída do comando)

| Etapa de migração | Etapa de acompanhamento |
|---|---|
| ![Saída do conferidor na etapa de migração](./Docs/imagens/conferencia_migracao.png) | ![Saída do conferidor na etapa de acompanhamento](./Docs/imagens/conferencia_acompanhamento.png) |

### A planilha

| Vendas (primeiras linhas) | Estoque com o alerta COMPRAR |
|---|---|
| ![Aba Vendas](./Docs/imagens/planilha_vendas.png) | ![Aba Materiais com o alerta](./Docs/imagens/planilha_estoque_alerta.png) |

*O alerta aparece porque, **só nesta imagem**, o estoque mínimo da lã foi alterado para 20 (teste do passo 9 do guia). Na planilha real nenhum material fica abaixo do mínimo.*

| Financas | Limite do MEI |
|---|---|
| ![Aba Financas](./Docs/imagens/planilha_financas.png) | ![Aba Limite_MEI](./Docs/imagens/planilha_limite_mei.png) |

![Aba Analise](./Docs/imagens/planilha_analise.png)

## O que aprendi

- **Entregar uma ferramenta não basta.** O valor do projeto está na **transferência de conhecimento**: ensinar a usar, a ler os dados e a decidir. Uma planilha perfeita que ninguém usa não resolve nada.
- **Personalizar a linguagem ajuda a adoção.** Abas como "Entrada de Materiais" e "Vendas", e mensagens como "COMPRAR", fazem a planilha parecer do negócio dela, não de um programador.
- **Recursos visuais comunicam mais que explicações.** A formatação condicional (estoque baixo em vermelho, semáforo do limite) mostra o que fazer sem ninguém precisar interpretar números.
- **O acompanhamento consolida o aprendizado.** É nele que aparecem os pequenos detalhes e os ajustes.
- **Dados mostram o que a intuição não vê.** Ver que vender muito não é o mesmo que lucrar muito (e quanto rende cada hora de trabalho) muda conversas sobre preço.
- **Dados reais são bagunçados.** O caderno tem datas incompletas, nomes diferentes para o mesmo produto e erros de digitação. Aprendi a padronizar com tabelas de-para, a medir o que sobra (e que só a pessoa resolve) e a separar **dado bruto, dado limpo e gabarito**.
- **Conferir com números esperados evita confiar às cegas.** Os testes automáticos e o conferidor da planilha apontam o que não bate.
- **Conhecer as regras do cliente faz parte do projeto.** O limite do MEI conta receita bruta, não lucro. Planejei para que os dados nunca passem do teto e usei a aba de controle para acompanhar, nunca para esconder vendas.
- **Honestidade sobre os dados.** Deixar claro que os dados são fictícios e o que cada número significa é parte do rigor do trabalho.

## Próximos passos

- Continuar a série: precificação estratégica e canais digitais (Projeto V) e banco de dados com painel no Power BI (Projeto VI), que resolvem os limites do Excel.
- Registrar o recebimento por **data** (caixa real) e acrescentar o **lucro por hora** na aba `Produtos`.
- Incluir inventário físico periódico para comparar com o estoque teórico.
- Atualizar o limite na aba `Limite_MEI` para os novos tetos (R$ 110 mil em 2027 e R$ 140 mil em 2028, conforme a Lei Complementar 238/2026).
- Deixar o semáforo do limite do MEI mais claro: mostrar a consequência de cada faixa (até 20% acima do teto: sai do SIMEI em janeiro do ano seguinte e paga a diferença com o DAS de janeiro; acima de 20%: desenquadramento retroativo a janeiro do mesmo ano) e acrescentar uma coluna de **nota fiscal emitida** para conferir a planilha com a receita (sugestão recebida na publicação do projeto no LinkedIn; detalhes em `Docs/LIMITE_MEI.md`).
- Testar o passo a passo em um Excel em português e em inglês e registrar as diferenças.

## Tecnologias

Microsoft Excel (PROCV, SOMASE, SOMASES, SEERRO, formatação condicional, validação de dados, proteção de planilha), Python 3 (biblioteca padrão), openpyxl (conferidor), CSV, Mermaid e Git/GitHub.

## Referências
Veja [`Docs/LIMITE_MEI.md`](./Docs/LIMITE_MEI.md) para as fontes sobre o MEI (Ministério do Empreendedorismo, Agência Senado, Sebrae e outras).

## Autora

Feito por **Sthéfany Ferreira**, em transição para Engenharia de Dados.

- LinkedIn: https://www.linkedin.com/in/sthefanycaf/
- GitHub: https://github.com/SthefanyCAF
