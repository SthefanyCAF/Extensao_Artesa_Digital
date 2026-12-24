# Artesã Digital: projetos de extensão em Engenharia de Software

**Faculdade Descomplica.** Série de projetos de extensão sobre **digitalização produtiva de uma artesã microempreendedora (MEI)**: do caderno à planilha, da planilha ao banco de dados e ao painel, e de um caso para um kit que outras empreendedoras possam usar.

> ## ⚠️ Transparência sobre os dados
> **Todos os dados deste repositório são fictícios**, gerados por programas (a artesã "Ateliê Ponto Feito", os clientes, os produtos, os preços e os valores não existem).
> Os projetos de extensão reais foram feitos com uma participante real, cujos dados são privados e **não estão aqui**. Este repositório é uma **reconstrução para portfólio**: mostra o método, os documentos, as planilhas e as análises com dados de demonstração.
> Os números são **demonstrações do que as ferramentas calculam**, não resultados medidos de uma intervenção.

## A história em capítulos

```mermaid
flowchart LR
    IV["IV: Planilhas Excel<br/>(estoque e finanças)"] --> V["V: Precificação, catálogo<br/>e canais digitais"]
    V --> VI["VI: Banco de dados SQLite<br/>+ painel para celular"]
    VI --> VII["VII (1º semestre de 2027):<br/>kit replicável para um grupo"]
    VII --> VIII["VIII (2º semestre de 2027):<br/>formação de multiplicadoras"]
```

| Capítulo | Projeto | O que acontece | Status neste repositório |
|---|---|---|---|
| IV | Digitalização do controle de estoque e das finanças em Excel | Diagnóstico, planilha personalizada, capacitação e análise, com acompanhamento do limite anual do MEI | ✅ Publicado em [`01-Projeto_IV_Excel/`](./01-Projeto_IV_Excel) |
| V | Precificação estratégica, catálogo digital, WhatsApp Business e Instagram | Calculadora de preços, catálogo e monitoramento da origem das vendas | ✅ Publicado em [`02-Projeto_V_Precificacao_e_Canais/`](./02-Projeto_V_Precificacao_e_Canais) |
| VI | Banco de dados e painel interativo | SQLite e Python para migrar as planilhas, painel para celular (guia e arquivos para o Power BI) e acompanhamento do limite do MEI e das notas fiscais | ✅ Publicado em [`03-Projeto_VI_Banco_de_Dados_e_Dashboard/`](./03-Projeto_VI_Banco_de_Dados_e_Dashboard) |
| VII | Kit replicável para um grupo de empreendedoras | Levar o modelo a um grupo de 2 a 4 empreendedoras ou a uma associação, com manutenção mais simples (um formulário no lugar da linha de comando) | 🔜 Planejado (1º semestre de 2027) |
| VIII | Formação de multiplicadoras e avaliação de impacto | Formar multiplicadoras para replicar o kit e avaliar o impacto no longo prazo | 🔜 Planejado (2º semestre de 2027) |

Cada capítulo é uma pasta numerada, com README próprio (objetivo, etapas, resultados da demonstração, limitações, o que aprendi e como reproduzir), no mesmo padrão do portfólio.

## O que atravessa todos os capítulos
- **Dados fictícios, sempre declarados.** Nada de dado real no repositório; os dados são reprodutíveis por programa e acompanham números esperados (gabarito) para conferência.
- **Limite anual do MEI.** O MEI só pode faturar **R$ 81.000,00 por ano** (2025 e 2026; a Lei Complementar 238/2026 sobe o teto para R$ 110 mil em 2027 e R$ 140 mil em 2028). Os dados fictícios respeitam o teto por uma trava automática, e as planilhas têm uma aba para acompanhá-lo. Regras e fontes em [`01-Projeto_IV_Excel/Docs/LIMITE_MEI.md`](./01-Projeto_IV_Excel/Docs/LIMITE_MEI.md). *Não substitui orientação contábil.*
- **Linguagem do negócio.** Abas, alertas e relatórios usam as palavras da artesã, não as da tecnologia.
- **Testes e conferência.** Cada capítulo traz testes automáticos e números esperados.

## Estrutura

```text
Extensao_Artesa_Digital/
├── README.md                  # Esta página
├── .gitignore                 # Protege dados reais, documentos da participante e credenciais
├── 01-Projeto_IV_Excel/       # Capítulo IV: planilhas de estoque e finanças (Excel)
├── 02-Projeto_V_Precificacao_e_Canais/   # Capítulo V: precificação, catálogo e canais digitais
└── 03-Projeto_VI_Banco_de_Dados_e_Dashboard/   # Capítulo VI: banco SQLite, migração e painel para celular
```

Novos capítulos entram como pastas `04-...`, `05-...` e assim por diante.

## Tecnologias
Microsoft Excel, Python 3, WhatsApp Business e Instagram, SQLite, pandas, HTML/JavaScript (painel para celular) e Power BI (guia e CSV), CSV, Mermaid e Git/GitHub.

## Autora

Feito por **Sthéfany Ferreira**, em transição para Engenharia de Dados.

- LinkedIn: https://www.linkedin.com/in/sthefanycaf/
- GitHub: https://github.com/SthefanyCAF
