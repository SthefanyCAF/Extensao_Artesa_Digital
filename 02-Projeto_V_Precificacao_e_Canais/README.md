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

## Resultados (demonstração com dados fictícios)

### 1. O que vende não é o que sobra
Entre os 14 produtos, **as bolsas e o tapete vendem abaixo do custo** quando se conta o trabalho (sobra estimada de -R$ 368,42 na bolsa pequena e -R$ 568,43 na bolsa grande, em 6 meses), embora estejam entre as maiores receitas. Já o sousplat e o chaveiro, de preço baixo, são os mais vendidos **e** dão sobra.

![Sobra estimada por produto](./Docs/imagens/grafico_ranking_sobra.png)

### 2. A calculadora de preços
Com valor da hora de R$ 8,00, margem desejada de 20% e taxa de transação de 2,5%, **7 dos 14 produtos** estão abaixo da meta de margem. O reajuste é **gradual** (teto de 15% por ciclo): depois do 1º ciclo, 8 de 14 estão na meta, e bolsas e tapete levam de 3 a 4 ciclos. O barbante encareceu **9,3%** desde o capítulo IV.

![Calculadora](./Docs/imagens/print_calculadora.png)
*Print da planilha com dados fictícios.*

![Margem antes e depois](./Docs/imagens/grafico_margem_antes_depois.png)

### 3. De onde vêm as vendas (15 dias)
| Canal | Pedidos | Receita | % | Minutos | Receita por hora |
|---|---|---|---|---|---|
| WhatsApp | 5 | R$ 411,90 | 25,0% | 465 | R$ 53,15 |
| Instagram | 4 | R$ 444,10 | 26,9% | 655 | R$ 40,68 |
| Feira local | 3 | R$ 418,50 | 25,4% | 240 | R$ 104,62 |
| Indicação | 2 | R$ 343,80 | 20,9% | 0 | sem tempo registrado |
| Encomenda presencial | 1 | R$ 29,80 | 1,8% | 0 | sem tempo registrado |

Os canais digitais (WhatsApp + Instagram) trouxeram **51,9%** da receita do período. A receita dos 15 dias depois (R$ 1.648,10) ficou **23,3%** acima dos 15 dias antes (R$ 1.336,30), **mas com 15 pedidos isso não prova que o digital causou o aumento** (veja Limitações).

![Origem das vendas](./Docs/imagens/print_origem_vendas.png)

### 4. Limite do MEI
2025 fechou em **R$ 36.945,70 (45,6% do limite)**. Em 2026, até 24/04, foram R$ 8.332,80; a projeção no ritmo do ano é R$ 26.679,58 (32,9% do limite) e, no teste de estresse (se o ano inteiro tivesse o ritmo dos 15 dias), R$ 40.103,77 (49,5%). Folga confortável, **acompanhada todo mês**.

![Limite do MEI](./Docs/imagens/grafico_limite_mei.png)

### Indicadores
| Indicador | Meta | Resultado (demonstração) | Meta atingida? |
|---|---|---|---|
| Produtos com custo calculado | 14 | 14 | Sim |
| Margem real na meta depois do 1º ciclo | 12 de 14 (ao fim de 3 ciclos) | 8 | Ainda não (ciclo 1 de 3) |
| Vendas com origem registrada | ≥ 90% | 100% | Sim |
| Receita dos canais digitais | ≥ 30% | 51,9% | Sim |
| Variação da receita (15 dias) | ≥ +10% | +23,3% | Sim (com a ressalva da amostra) |
| Satisfação média (1 a 5) | ≥ 4 | 4,4 (demonstração) | Sim |
| Projeção de 2026 sobre o limite do MEI | ≤ 70% | 32,9% | Sim |

![Indicadores](./Docs/imagens/print_indicadores.png)

## Limitações
- **Uma participante e 15 dias**: 15 pedidos é uma amostra pequena; percentuais são instáveis e não provam causa.
- **A calculadora não prevê a reação da clientela** ao preço novo.
- **Valor da hora e horas por mês** são decisões da artesã; mudar um muda todos os preços.
- **A "receita por hora" do canal** não desconta o custo do material.
- **Dados fictícios**: demonstram o método, não um resultado de campo. A semente da fase V foi escolhida (e declarada) por dar uma amostra equilibrada.
- **Sem fotos**: o catálogo é um modelo; fotos devem ser reais e da própria artesã.

Mais em [`Docs/REFLEXAO_CRITICA.md`](./Docs/REFLEXAO_CRITICA.md).

## Evidências
- **Conferência automática**: `Tests/conferir_planilha.py` compara 261 valores da planilha com o gabarito (0 divergências); uma alteração deliberada em um preço é detectada.
- **Recálculo**: as 11 versões da planilha foram recalculadas no LibreOffice, sem erro de fórmula (a versão final tem 2.104 fórmulas). Não foi testada no Excel.
- **Testes**: 11 testes dos dados (reprodutibilidade, trava do MEI, regras da calculadora) e 5 da planilha.
- **Prints e gráficos** em [`Docs/imagens/`](./Docs/imagens), feitos a partir dos dados fictícios.

## O que aprendi
- **Preço é decisão de negócio, e a planilha serve para enxergar a consequência dela.** Ver que a peça mais vendida pode dar prejuízo muda a conversa.
- **Medir antes de concluir.** 15 dias não bastam para eleger um canal; o valor do monitoramento está em criar o hábito de registrar.
- **Registrar a origem exige desenho**: o link do Instagram com a mensagem "Vim pelo Instagram" resolve o que a memória não resolve.
- **Reajuste gradual** respeita a clientela e transforma uma decisão assustadora em experimentos pequenos.
- **Tecnologia humana e personalizada**: o que a artesã passou a dominar foi o que ela usa (o celular, o WhatsApp), não o que era mais moderno.
- **Documentar as limitações** (e as ressalvas do professor) deixa o trabalho mais forte, não mais fraco.

## Próximos passos
- [Projeto VI](../README.md#a-história-em-capítulos): banco de dados SQLite e painel interativo para celular.
- Projetos VII e VIII: kit replicável para um grupo ou associação e formação de multiplicadoras.

## Tecnologias
Microsoft Excel (fórmulas, listas suspensas, formatação condicional, gráfico, proteção de planilha), WhatsApp Business, Instagram, Python 3 (biblioteca padrão), openpyxl, matplotlib, Mermaid e Git/GitHub.

## Referências
- Brasil. Ministério da Educação. Resolução CNE/CES nº 7/2018 (diretrizes para a extensão na educação superior).
- FREIRE, Paulo. *Extensão ou Comunicação?*
- Portal do Empreendedor (MEI): regras de faturamento e DAS (veja `../01-Projeto_IV_Excel/Docs/LIMITE_MEI.md`).

## Autora
Feito por **Sthéfany Ferreira**, em transição para Engenharia de Dados.

- LinkedIn: https://www.linkedin.com/in/sthefanycaf/
- GitHub: https://github.com/SthefanyCAF
