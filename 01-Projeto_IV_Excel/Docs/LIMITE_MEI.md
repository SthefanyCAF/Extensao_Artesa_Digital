# Limite de faturamento do MEI: o que o projeto leva em conta

> Esta página resume regras públicas do MEI para explicar **por que a planilha tem uma aba de controle do limite**.
> Não é consultoria contábil nem jurídica. Para decisões reais (enquadramento, DAS complementar, mudança de regime),
> consulte o Portal do Empreendedor, o Sebrae ou um contador. Regras mudam: confira a data da consulta (dezembro de 2026).

## Por que isso importa para uma artesã MEI

O MEI paga um valor fixo por mês (o DAS), mas só pode **faturar até um teto por ano**. O teto conta a **receita bruta**
(tudo o que foi vendido), **antes de descontar** material, taxas ou despesas. Ou seja: ter pouco lucro não protege do limite;
o que importa é o total vendido. Quem controla só o "dinheiro que sobra" pode passar do teto sem perceber.

## Regras verificadas (consulta em 16/12/2026)

| Tema | Regra |
|---|---|
| Limite anual em 2025 e 2026 | **R$ 81.000,00** de receita bruta por ano |
| Média mensal de referência | R$ 6.750,00 (é só referência: o teto é anual, não existe limite mensal fixo) |
| Quem abre o MEI no meio do ano | Limite proporcional: R$ 6.750,00 × meses de atividade, contando o mês de abertura inteiro |
| Passou até 20% (até R$ 97.200,00) | O MEI só sai do SIMEI em **1º de janeiro do ano seguinte** e paga a **diferença junto com o DAS de janeiro** (LC 123/2006, art. 18-A, § 7º, III) |
| Passou mais de 20% (acima de R$ 97.200,00) | O desenquadramento **volta para 1º de janeiro do próprio ano** (LC 123/2006, art. 18-A, § 10), com tributos como Microempresa |
| DAS mensal em 2025 (comércio/indústria) | R$ 76,90 = 5% do salário mínimo de R$ 1.518,00 (R$ 75,90) + R$ 1,00 de ICMS |
| DAS mensal em 2026 (comércio/indústria) | R$ 82,05 = 5% do salário mínimo de R$ 1.621,00 (R$ 81,05) + R$ 1,00 de ICMS |
| Relatório Mensal de Receitas Brutas | O MEI registra o faturamento do mês; a orientação do Portal do Empreendedor é fazê-lo até o dia 20 do mês seguinte |
| Declaração anual (DASN-SIMEI) | Entregue todo ano (em 2026, o prazo foi 31 de maio) |

### Mudança já aprovada para os próximos anos
A **Lei Complementar 238/2026**, publicada em 21/10/2026, sobe o teto para **R$ 110 mil em 2027** e **R$ 140 mil em 2028**
e permite até dois empregados; a maior parte das medidas passa a valer em 1º de janeiro de 2027 (fonte: Agência Senado).
**Este projeto trabalha com 2025, quando o limite era R$ 81.000,00.** Se for reaproveitar a planilha em 2027 ou 2028,
altere a célula do limite na aba `Limite_MEI`.

### Nota fiscal e a conferência com a receita
Para a planilha bater com a receita declarada, **cada venda para empresa (pessoa jurídica) precisa de nota fiscal**; para pessoa física,
só se o cliente pedir (confirme as regras vigentes com o Sebrae ou um contador). Na prática, vale **conferir os registros com as notas emitidas**
no fim de cada mês, antes de fechar o Relatório Mensal de Receitas Brutas.

> **Contribuição da comunidade.** Esta seção (a diferença entre passar até 20% e passar mais de 20%, e a nota fiscal) foi sugerida em um
> comentário na publicação do projeto no LinkedIn. A regra foi incorporada à tabela acima e a melhoria na planilha ficou para as próximas versões
> (veja "Melhorias previstas").

## O que o projeto faz com isso

1. **Os dados fictícios nunca passam do limite.** O gerador (`Src/gerar_dados_brutos.py`) tem uma trava: ele se recusa a gerar uma base
   em que o faturamento do ano ultrapasse R$ 81.000,00, em que algum mês passe de R$ 6.750,00 ou em que a projeção anual
   passe de 70% do limite. Há testes automáticos para isso (`Tests/test_dados_brutos.py`).
2. **A planilha tem a aba `Limite_MEI`**, que soma a receita bruta mês a mês e mostra:
   - o acumulado do ano e o percentual do limite usado;
   - uma situação por cores: OK, cuidado (70% ou mais), atenção (90% ou mais), acima do limite e desenquadramento (acima de 20%);
   - a projeção do ano (média dos meses com venda × 12) e quanto ainda é possível vender até dezembro.
3. **A aba conta a receita pela data da venda**, inclusive a venda fiada ainda não recebida. É a escolha mais cautelosa.
   Confirme com o Sebrae ou com um contador como registrar vendas fiadas no relatório mensal.

## Um cuidado importante
A aba existe para **acompanhar** o limite e planejar (por exemplo, decidir com calma se o negócio vai crescer e precisa mudar de
regime). **Ela nunca deve ser usada para deixar de registrar vendas.** Registrar tudo é a base do controle e da regularidade.
Se a projeção mostrar que o limite será ultrapassado, o caminho é procurar orientação (Sebrae/contador) sobre a mudança de regime.

## Melhorias previstas (próximas versões)
- **Semáforo com duas faixas além do teto:** hoje a aba `Limite_MEI` avisa quando a receita se aproxima do limite e marca "acima do limite" e "desenquadramento (acima de 20%)", mas **não explica a consequência de cada faixa**. A próxima versão deve mostrar, ao lado da situação, uma frase clara:
  - até R$ 97.200,00: "sai do SIMEI em 1º de janeiro do próximo ano e paga a diferença com o DAS de janeiro";
  - acima de R$ 97.200,00: "desenquadramento retroativo a 1º de janeiro deste ano".
- **Coluna "nota fiscal emitida?"** nas vendas (sim/não/não se aplica) e um resumo mensal que compare a receita da planilha com as notas, principalmente nas vendas para empresas.

## Resultado na base fictícia
Na base fictícia de 2025, a receita bruta de janeiro a setembro é de **R$ 25.458,10** (31,43% do limite); a projeção do ano
é de **R$ 33.944,13** (41,9% do limite). O maior mês (maio) tem R$ 4.257,10, abaixo da média mensal de referência de R$ 6.750,00.

## Fontes consultadas
- Ministério do Empreendedorismo, da Microempresa e da Empresa de Pequeno Porte (gov.br/memp): página "Teto do MEI"
  (limite de R$ 81 mil, cálculo proporcional e consequências de ultrapassar o limite).
- Agência Senado, 21/10/2026: "Nova lei amplia limite de faturamento do MEI e prevê perdão de dívidas" (Lei Complementar 238/2026).
- Sebrae PR e Portal Contábeis: resumo do teto de 2026 e dos valores de 2027 e 2028.
- Valores do DAS: Portal do Empreendedor, em reproduções de InfinitePay (2025) e Nubank/Contábeis (2026).
- Relatório Mensal de Receitas Brutas: orientação do Portal do Empreendedor, em reprodução do Times Brasil.
