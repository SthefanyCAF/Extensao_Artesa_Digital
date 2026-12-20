# Dados fictícios do Projeto V

**Tudo aqui é inventado por um programa** (`Src/gerar_dados_v.py`). Não há pessoa, cliente, produto ou valor reais. A pasta **não se chama `Data/` de propósito** (regra do repositório: nada de dados reais).

| Pasta | O que é |
|---|---|
| `Referencia/` | Produtos, materiais, ficha técnica (iguais ao capítulo IV), **parâmetros** da calculadora e custos fixos |
| `Historico/` | Continuação do capítulo IV: vendas, compras e despesas de out/2025 a 09/04/2026 (preços antigos, sem origem da venda) |
| `Monitoramento/` | Os 15 dias (10/04 a 24/04/2026): vendas **com origem**, minutos por canal e o questionário antes/depois (valores de demonstração) |
| `Catalogo/` | Descrições técnicas dos 14 produtos (medidas de exemplo; **sem fotos**) |
| `Gabarito/` | `esperado.json` (para o conferidor) e `ESPERADO.md` (para ler) |

Reproduzir: `python Src/gerar_dados_v.py` (semente 42). Mesma semente, mesmos arquivos.
Os dados **continuam o capítulo IV**: o gerador chama o gerador do capítulo IV (semente 42) para saber o estoque e o faturamento até setembro de 2025.
A **trava do MEI** recusa gerar a base se 2025 passar de R$ 81.000,00, se algum mês passar de R$ 6.750,00 ou se a projeção de 2026 passar de 90% do limite.
A semente da fase V foi escolhida (deslocamento 2075) por dar uma amostra equilibrada de 15 dias; isso é uma escolha de demonstração, declarada no código.
