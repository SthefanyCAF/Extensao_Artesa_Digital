# Reflexão crítica

> Texto de portfólio, a partir do relatório do Projeto VI. Os números vêm do gabarito com **dados fictícios**.

## 1. Desafios
- **Adaptar uma ferramenta pensada para computador ao celular.** Um painel bonito no notebook fica ilegível na tela pequena. Foi preciso **simplificar** (uma coluna, poucas cores, fonte grande) e **testar com conexão ruim**. O aprendizado: a solução tem que se moldar à realidade de acesso de quem usa, e não o contrário.
- **Equipamento antigo.** O notebook dela é lento; por isso construí no meu e **entreguei por link** (e por imagem, para o caso de não haver internet).
- **Resistência a uma ferramenta mais técnica que o Excel.** O Excel já era familiar. Mitigação: treinamento em etapas curtas e um painel que responde às **perguntas dela**, não às da tecnologia.
- **Dados antigos sem origem da venda.** Antes de 10/04/2026 ninguém anotava de onde vinha a venda. Em vez de "adivinhar", o banco guarda **"Não registrado"** e o painel só mostra a origem do que foi anotado.
- **Cuidar do limite do MEI.** Um painel de faturamento mostra o quanto ela vende; precisava também mostrar **o quanto ainda pode vender**. Daí a view `vw_limite_mei`, com semáforo e a consequência de cada faixa.

## 2. Limitações (honestas)
- **A manutenção ainda depende de mim.** Registrar venda, corrigir um dado e atualizar o painel exigem alguém que conheça Python e SQL. **A autonomia plena ainda não existe.** É o ponto central do Projeto VII (um modelo replicável, com manutenção mais simples).
- **O estoque não baixa sozinho ao registrar uma venda.** `registrar_venda.py` grava a venda, mas o consumo de materiais continua na planilha de controle.
- **Dependência de internet no momento da consulta** (mitigada pela versão em imagem, que **não é interativa e fica desatualizada** assim que entra uma venda).
- **Evidência visual limitada.** No relatório real, só há a fotografia da capacitação; o uso do dia a dia depende do **diário de campo** e do formulário, o que exigiu rigor no registro.
- **Período curto (cerca de 10 semanas)** para ver mudança consistente de faturamento. Por isso o faturamento não foi indicador.
- **Dados fictícios aqui.** O repositório mostra o **método**, o código e a estrutura. Os resultados de campo estão no relatório privado.
- **A sobra estimada por peça mistura preços de épocas diferentes** (o histórico foi vendido a preços antigos) com o **custo de hoje**; serve para comparar peças, não como lucro contábil. A **margem atual** (preço de hoje contra custo de hoje) é a medida mais justa para decidir preço.
- **O painel HTML é uma réplica.** O painel real foi feito em Power BI; aqui o guia e os CSV permitem refazê-lo, mas o arquivo `.pbix` não é versionado.

## 3. O que eu faria diferente
1. **Perguntar o formato antes de desenhar**: o celular deveria ter sido requisito desde o início, não descoberta da semana 1.
2. **Automatizar a baixa de estoque** ao registrar a venda (tabela de ficha técnica no banco).
3. **Medir o tempo com cronômetro** em uma semana real, em vez de só perguntar.
4. **Fazer o registro de vendas por um formulário simples** (planilha ou aplicativo de formulário) em vez de linha de comando, que só funciona para quem desenvolve.
5. **Guardar compras e despesas no banco**, para o painel mostrar também o resultado do mês e não só o faturamento.

## 4. Sugestão da comunidade incorporada
Uma pessoa comentou no post do Projeto IV que o limite do MEI tem **faixas de tolerância** e que a **receita deve bater com as notas fiscais**. Entrou aqui como: (a) semáforo com a **consequência** de cada faixa no painel; (b) os campos **tipo de cliente** e **nota fiscal** em Vendas; (c) o aviso de **notas fiscais pendentes**. Regras e fontes: [`LIMITE_MEI.md`](../../01-Projeto_IV_Excel/Docs/LIMITE_MEI.md). *Não substitui orientação do contador ou do Sebrae.*

## 5. Escalabilidade e o próximo ciclo
O ciclo dedicou-se a **uma participante, de propósito**: consolidar **um modelo replicável**. O que já é replicável: o **esquema do banco** (trocar produtos e materiais), as **views** (as quatro perguntas valem para qualquer microempreendedora que venda produtos) e o **método de capacitação**. O que falta fica para os **Projetos VII e VIII**: um grupo de 2 a 4 empreendedoras ou uma associação, parceiros locais, **manutenção mais simples** (um formulário no lugar da linha de comando) e comparação de resultados entre participantes. Nenhum parceiro foi inventado neste repositório.
