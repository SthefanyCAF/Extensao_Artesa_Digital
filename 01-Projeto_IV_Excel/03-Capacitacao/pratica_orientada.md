# Prática orientada (dados de treino fictícios)

Na capacitação, a artesã registra **vendas e entradas de estoque fictícias** para se familiarizar com o sistema (como no relatório).
Os arquivos ficam em `../Dados_Ficticios/Pratica/` e **nunca** entram nas contas reais.

## Como fazer
1. Salvar uma **cópia** da planilha com o nome `Controle_Artesa_TREINO.xlsx`.
2. Lançar as compras de `pratica_orientada_compras.csv` na aba `Entrada_Materiais`.
3. Lançar as vendas de `pratica_orientada_vendas.csv` na aba `Vendas` (copie as colunas ou digite uma a uma, para treinar).
4. Conferir os resultados esperados.

## Resultados esperados da prática
| Conferência | Esperado |
|---|---|
| Linhas de venda lançadas | 8 (6 pedidos) |
| Soma dos totais das vendas (aba `Vendas`, coluna Total) | **R$ 573,40** |
| Venda pendente (fiado) | Pedido 3, Amigurumi urso, R$ 59,90 |
| Compras lançadas | 4 (linha de amigurumi, argola de chaveiro, barbante, lã) |

## Erros comuns na prática (e o que dizer)
| O que acontece | O que fazer |
|---|---|
| Aparece `#N/D` no nome do produto | O código foi digitado errado: escolher na lista |
| A data aparece como número (45900) | Formatar a coluna como Data |
| O total ficou zero | A quantidade ficou vazia |
| Digitou "Pix" ou "PIX" | Tudo bem, mas prefira escolher na lista |
| Apagou uma fórmula | Fechar sem salvar e abrir a cópia de segurança |

## Depois da prática
Apagar a cópia de treino. O arquivo de verdade começa com os dados reais do caderno (etapa de migração).
