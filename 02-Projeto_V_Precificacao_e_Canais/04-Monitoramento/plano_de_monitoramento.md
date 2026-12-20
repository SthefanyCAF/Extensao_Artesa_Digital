# Etapa 4: Monitoramento e avaliação

> Responde duas ressalvas do professor: **indicadores de avaliação** e **metodologia de coleta de feedback**. Os resultados citados vêm de **dados fictícios**.

## O que se monitora e por quê
Durante **15 dias (10/04 a 24/04/2026)** a artesã registra, para cada venda, a **origem**, e, por canal, o **tempo investido**. Isso responde: *qual canal trouxe mais retorno sobre o tempo investido?*

## Regras de registro
1. Toda venda entra em `Vendas_Origem` **no mesmo dia**, com a origem escolhida na lista: WhatsApp, Instagram, Feira local, Indicação, Encomenda presencial.
2. **Origem = onde a cliente conheceu o negócio.** Quem viu no Instagram e fechou no WhatsApp conta como **Instagram** (por isso o link com "Vim pelo Instagram").
3. Em dúvida, perguntar à cliente.
4. O tempo gasto em cada canal entra em `Tempo_Canais` (minutos por dia): responder mensagens, postar, fazer stories, ficar na feira.
5. Indicação e Encomenda presencial não têm tempo registrado (não se paga com tempo de rede); a receita por hora fica "sem tempo registrado".

## Indicadores

| # | Indicador | Fórmula | Meta | Fonte | Quem mede |
|---|---|---|---|---|---|
| 1 | Produtos com custo calculado | produtos com custo total ÷ 14 | 14 de 14 | Calculadora | Estudante |
| 2 | Margem real na meta depois do 1º ciclo | produtos com margem ≥ 20% | 12 de 14 ao fim de 3 ciclos | Calculadora | Estudante |
| 3 | Vendas com origem registrada | linhas com origem ÷ linhas | ≥ 90% | Vendas_Origem | Estudante |
| 4 | Receita vinda dos canais digitais | (WhatsApp + Instagram) ÷ total | ≥ 30% | Origem_Vendas | Estudante |
| 5 | Variação da receita | 15 dias depois ÷ 15 dias antes - 1 | ≥ +10% | Origem_Vendas | Estudante |
| 6 | Satisfação | média das notas depois (1 a 5) | ≥ 4 | Feedback | Artesã |
| 7 | Limite do MEI | projeção de 2026 ÷ R$ 81.000 | ≤ 70% | Limite_MEI_2026 | Estudante |
| 8 | Autonomia | tarefas feitas sem ajuda | 5 de 5 | Diário de campo | Estudante |

Os indicadores 1 a 7 são calculados na aba `Indicadores`; o 8 é qualitativo (diário de campo).

## Metodologia de coleta de feedback
| Instrumento | Quando | Como |
|---|---|---|
| Questionário **antes** | Início da capacitação | 5 afirmações com nota de 1 a 5 + 1 pergunta aberta; lido em voz alta se ela preferir |
| Diário de campo | Em cada contato | O que ela fez sozinha, dúvidas, dificuldades, o que a surpreendeu |
| Contato de apoio | A cada 3 dias | Mensagem curta: "alguma dificuldade?" |
| Questionário **depois** | Sessão final (24/04) | As mesmas 5 afirmações + a pergunta aberta |
| Sessão de análise | Sessão final | Olhar juntas `Origem_Vendas`, discutir o que mudar |

**Perguntas (nota de 1 a 5):** (1) Sei quanto ganho em cada peça que vendo. (2) Me sinto segura para definir o preço de uma peça nova. (3) Consigo mostrar meus produtos pelo celular. (4) Sei de onde vêm os meus clientes. (5) Consigo usar a planilha de preços sozinha.
**Pergunta aberta:** "O que foi mais útil e o que ainda está difícil?"

## Resultado da demonstração (dados fictícios)
![Origem e retorno por hora](../Docs/imagens/grafico_origem_e_retorno.png)

| Canal | Pedidos | Receita | % | Minutos | Receita por hora |
|---|---|---|---|---|---|
| WhatsApp | 5 | R$ 411,90 | 25,0% | 465 | R$ 53,15 |
| Instagram | 4 | R$ 444,10 | 26,9% | 655 | R$ 40,68 |
| Feira local | 3 | R$ 418,50 | 25,4% | 240 | R$ 104,62 |
| Indicação | 2 | R$ 343,80 | 20,9% | 0 | sem tempo registrado |
| Encomenda presencial | 1 | R$ 29,80 | 1,8% | 0 | sem tempo registrado |
| **Total** | **15** | **R$ 1.648,10** | 100% | 1.360 | |

**Leitura honesta:** a feira rendeu mais por hora (mas só aconteceu 1 vez no período), o WhatsApp rendeu mais que o Instagram por hora, e o Instagram trouxe a maior receita (R$ 444,10) com o maior tempo investido. Com 15 pedidos, **não dá para concluir** qual canal é "melhor": o certo é continuar medindo por mais semanas. A receita dos 15 dias depois (R$ 1.648,10) ficou 23,3% acima dos 15 dias antes (R$ 1.336,30), mas a variação mistura o reajuste de preços, a época e a sorte.

## Satisfação (demonstração)
Média das 5 notas: **1,4 antes → 4,4 depois** (valores fictícios de demonstração).
