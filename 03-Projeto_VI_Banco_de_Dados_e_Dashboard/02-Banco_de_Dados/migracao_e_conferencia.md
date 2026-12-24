# Etapa 3: migração das planilhas para o banco e conferência

## O caminho
```mermaid
flowchart LR
    A["Planilhas (CSV)<br/>Dados_Ficticios/Planilhas_Origem"] --> B["migrar_para_sqlite.py<br/>pandas: ler, limpar, validar"]
    B --> C[("Banco/artesa.db")]
    C --> D["conferir_migracao.py<br/>compara linha a linha com as planilhas"]
```

1. **Ler e limpar** (pandas): tudo entra como texto; vírgula decimal vira ponto; data `dd/mm/aaaa` vira `AAAA-MM-DD`; vazio vira nulo.
2. **Validar antes de gravar**: produto que não existe, canal que não existe, forma de pagamento inválida e quantidade ou preço zerado **interrompem a migração, e nada é gravado**.
3. **Gravar** nas tabelas, na ordem das planilhas (as linhas de Vendas ficam com `id_venda` 1, 2, 3... na mesma ordem do CSV).
4. **Conferir**: o `conferir_migracao.py` relê os CSV **por outro caminho** (módulo `csv`, sem pandas) e compara **cada campo de cada linha** com o banco, mais as contagens e a soma de `valor_total`.

## Resultado (dados fictícios)
```text
Migração concluída
  Parametros     3 linhas
  Produtos      14 linhas
  Materiais     11 linhas
  Vendas       768 linhas
  Feedback      14 linhas
Integridade do SQLite: ok
Chaves estrangeiras com problema: 0
Registros conferidos corretamente: 816 | divergências: 0
```
Soma de `valor_total` no banco = soma na planilha = **R$ 61.550,80**.

Isso atende ao indicador **"integridade da migração: 100% dos registros conferidos"** do plano.

## Como eu sei que o conferidor funciona?
Um teste estraga o banco de propósito (muda um valor e apaga uma linha) e verifica que o conferidor **acusa** as divergências ([`Tests/test_banco_vi.py`](../Tests/test_banco_vi.py), `test_conferencia_detecta_divergencia`). Outro teste entrega à migração uma planilha com canal "Telegram" e confirma que ela **recusa**.

## O que a migração não faz (limites)
- **Compras e despesas** não entram no banco (veja [modelagem](modelagem.md)).
- O custo do produto vem da calculadora; **não é recalculado** pelo banco.
- A migração roda **uma vez** sobre um banco vazio (ela recria o arquivo). Depois dela, as vendas novas entram por `registrar_venda.py`.
