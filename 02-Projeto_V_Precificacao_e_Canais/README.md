# Projeto de Extensão V: Precificação Estratégica e Canais de Venda Digitais

*Capítulo 2 da série [Artesã Digital](../README.md).* **Faculdade Descomplica, Engenharia de Software.** Continuação do [Projeto IV](../01-Projeto_IV_Excel): com o controle de estoque e das finanças já em planilha, este ciclo usa os dados para **calcular o preço de cada peça**, montar um **catálogo digital**, abrir **WhatsApp Business e Instagram** e **medir de onde vêm as vendas**, sempre de olho no **limite anual do MEI**.

> ## ⚠️ Transparência sobre os dados
> **Todos os dados deste repositório são fictícios**, gerados por programa (`Src/gerar_dados_v.py`): a artesã ("Ateliê Ponto Feito"), os clientes, os preços, as vendas e os 15 dias de monitoramento não existem.
> O projeto real foi feito com uma participante real; os dados dela são privados e **não estão aqui**.
> Os números são **demonstrações do que a planilha calcula**, não resultados medidos da intervenção. As notas do questionário antes/depois também são valores de demonstração.

## Visão geral
Quem vende o que faz à mão costuma definir o preço "por intuição". O resultado pode ser um produto que **vende muito e ainda assim dá prejuízo** quando se conta o próprio trabalho. Este projeto troca a intuição por uma calculadora, e depois mede, com dados, se o esforço nas redes sociais compensa.

**Público-alvo:** uma artesã microempreendedora individual (MEI), que participou do Projeto IV. **Participantes:** uma pessoa. **Ação presencial:** 09/04/2026, seguida de **15 dias de uso e monitoramento** (10/04 a 24/04/2026).

## As quatro etapas
```mermaid
flowchart LR
    A["1. Análise de dados<br/>e viabilidade"] --> B["2. Precificação<br/>e catálogo"]
    B --> C["3. Canais de venda<br/>e capacitação"]
    C --> D["4. Monitoramento<br/>de conversão"]
    D -.->|"ajusta os preços<br/>no próximo ciclo"| B
```

| Etapa | O que se faz | Onde está |
|---|---|---|
| 1. Análise de Dados e Viabilidade | Ver o que vende, o que sobra e o que encareceu; escolher os canais | [`01-Diagnostico/`](./01-Diagnostico/analise_de_dados_e_viabilidade.md) |
| 2. Precificação e Catálogo Digital | Calculadora de preços no Excel, simulador e catálogo | [`02-Precificacao/`](./02-Precificacao/metodologia_da_calculadora.md), [`03-Catalogo_e_Canais/catalogo_digital.md`](./03-Catalogo_e_Canais/catalogo_digital.md) |
| 3. Implementação e Capacitação em Vendas | WhatsApp Business, Instagram e "Social Commerce" | [`03-Catalogo_e_Canais/`](./03-Catalogo_e_Canais/capacitacao_em_vendas.md) |
| 4. Monitoramento e Análise de Resultados | Origem de cada venda, tempo por canal, indicadores e feedback | [`04-Monitoramento/`](./04-Monitoramento/plano_de_monitoramento.md) |

