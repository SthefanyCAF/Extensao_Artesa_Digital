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

## Uma preocupação extra: o limite do MEI
O MEI só pode faturar **R$ 81.000,00 por ano** (2025 e 2026). **Reajustar preços e vender mais aumentam a receita bruta**, então a planilha tem a aba `Limite_MEI_2026` e o gerador de dados tem uma **trava**: recusa a base se 2025 passar do limite, se algum mês passar de R$ 6.750,00 ou se a projeção de 2026 passar de 90% do limite. Regras e fontes: [`../01-Projeto_IV_Excel/Docs/LIMITE_MEI.md`](../01-Projeto_IV_Excel/Docs/LIMITE_MEI.md). *Não substitui orientação contábil.*

## Ressalvas do professor
O Projeto V foi aprovado com ressalvas (recursos, cronograma, indicadores, coleta de feedback, escalabilidade, reflexão crítica e evidências). Este capítulo trata cada uma delas: veja a tabela em [`Docs/RESSALVAS_DO_PROFESSOR.md`](./Docs/RESSALVAS_DO_PROFESSOR.md), o [`cronograma e recursos`](./Docs/CRONOGRAMA_E_RECURSOS.md) e a [`reflexão crítica`](./Docs/REFLEXAO_CRITICA.md).

## Estrutura deste capítulo
```text
02-Projeto_V_Precificacao_e_Canais/
├── README.md
├── 01-Diagnostico/analise_de_dados_e_viabilidade.md
├── 02-Precificacao/
│   ├── metodologia_da_calculadora.md
│   └── Precificacao_Artesa.xlsx            # planilha completa (dados fictícios)
├── 03-Catalogo_e_Canais/
│   ├── catalogo_digital.md · kit_whatsapp_business.md · kit_instagram.md · capacitacao_em_vendas.md
├── 04-Monitoramento/plano_de_monitoramento.md
├── Dados_Ficticios/                         # Referencia, Historico, Monitoramento, Catalogo, Gabarito
├── Docs/                                    # cronograma, ressalvas, reflexão crítica, passo a passo da planilha, imagens
├── Src/                                     # gerar_dados_v.py, construir_planilha_v.py, gerar_graficos_v.py
└── Tests/                                   # testes e conferidor da planilha
```

## Como reproduzir
Precisa de Python 3.9+ (a planilha e o conferidor precisam também de `pip install openpyxl`). Os capítulos IV e V devem estar na mesma pasta (o gerador reaproveita o do capítulo IV).

```bash
# (na pasta 02-Projeto_V_Precificacao_e_Canais)
# 1) Gerar os dados fictícios (e o gabarito)
python Src/gerar_dados_v.py
# Esperado: histórico: vendas=252 (pedidos=189) compras=80 despesas=64 | monitoramento: vendas=20 (pedidos=15)
#           receita 2025: R$ 36945.70 | 2026 até 24/04: R$ 8332.80 | projeção 2026: R$ 26679.58 (32.9% do limite)
#           receita dos 15 dias: R$ 1648.10 (antes: R$ 1336.30, variação 23.3%)

# 2) Rodar os testes
python Tests/test_dados_v.py
python Tests/test_construir_planilha_v.py
# Esperado: 11 testes OK e 5 testes OK

# 3) Conferir a planilha pronta (ou a sua, montada com Docs/COMO_CONSTRUIR_A_PLANILHA_V.md)
python Tests/conferir_planilha.py 02-Precificacao/Precificacao_Artesa.xlsx
# Esperado: Conferências corretas: 261 | divergências: 0
```
Para reconstruir a planilha em 11 versões: `python Src/construir_planilha_v.py --todas --saida-pasta _versoes`. Para refazer os gráficos: `python Src/gerar_graficos_v.py` (precisa de `matplotlib`).

