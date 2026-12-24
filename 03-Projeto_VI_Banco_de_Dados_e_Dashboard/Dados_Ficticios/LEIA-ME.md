# Dados fictícios do Projeto VI

**Tudo aqui é inventado por um programa** (`Src/gerar_dados_vi.py`). Não há pessoa, cliente, produto ou valor reais. A pasta **não se chama `Data/` de propósito** (regra do repositório: nada de dados reais).

| Pasta | O que é |
|---|---|
| `Planilhas_Origem/` | O que a artesã "tinha em planilhas" (CSV): produtos, materiais, vendas (jan/2025 a 15/09/2026), compras, despesas, formulário antes/depois e parâmetros |
| `Gabarito/` | `esperado_vi.json`: números esperados, calculados **direto da simulação** (sem passar pelo banco), para os testes conferirem as views |

Reproduzir: `python Src/gerar_dados_vi.py` (semente 42). Mesma semente, mesmos arquivos.

## De onde vêm os dados
Os dados **continuam os capítulos IV e V**: o gerador chama o simulador do capítulo V (que chama o do IV) e o **estende até 17/09/2026**.

| Período | Origem | Observação |
|---|---|---|
| jan a set/2025 | Capítulo IV | preços antigos, sem origem da venda |
| out/2025 a 09/04/2026 | Capítulo V (histórico) | preços antigos, sem origem da venda |
| 10/04 a 24/04/2026 | Capítulo V (monitoramento) | preços novos, **com** origem da venda |
| 25/04 a 15/09/2026 | Capítulo VI | preços novos, com origem, **tipo de cliente e nota fiscal** |

Nas colunas `tipo_cliente` e `nota_fiscal`, o vazio significa "ainda não registrado" (antes de 25/04/2026).
Em `vendas.csv`, a coluna `origem` vale **"Não registrado"** para as vendas anteriores a 10/04/2026.

## Trava do MEI
O gerador **recusa** a base se 2025 passar de R$ 81.000,00, se algum mês passar de R$ 6.750,00 ou se a projeção de 2026 passar de 90% do limite. Nesta base: 2025 = R$ 36.945,70 (45,6% do limite); 2026 até 15/09 = R$ 24.605,10 (30,4%).

## Valores de demonstração
- O **tipo de cliente** (PF/PJ) e a **situação da nota fiscal** são sorteados com uma semente própria (4242), de modo que mexer neles não altera as vendas.
- O **formulário antes/depois**, o **checklist** da capacitação e a nota de satisfação são **valores de demonstração escritos à mão** no gerador: servem para mostrar como se calculam os indicadores, não são resultado de campo.
- O **custo de produção** de cada peça é o da calculadora do capítulo V, recalculado com o custo médio de todas as compras até setembro de 2026.
