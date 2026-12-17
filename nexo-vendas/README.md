# Nexo Eletrônicos · Vendas e resultado (Power BI)

Relatório de vendas e resultado de uma loja virtual de eletrônicos, montado sobre a base real da loja Nexo, um projeto Django meu ([loja no ar](https://nexo-eletronicos.onrender.com) · [código](https://github.com/Naturo777/loja-eletronicos)).

![Página inicial do relatório](../imagens/nexo-vendas.webp)

## Perguntas que o relatório responde

- Quanto a loja vendeu e quanto sobrou depois do custo da mercadoria, do frete e das despesas?
- Quais categorias e produtos sustentam a receita e a margem?
- As entregas chegam no prazo? Qual transportadora atrasa mais?
- Que produtos estão abaixo do estoque mínimo?

## Páginas

1. **Visão geral**
2. **Produtos**
3. **Operação e estoque**

## Dados

Exportados do banco SQLite da loja com `scripts/exportar_nexo.py` (horários convertidos de UTC para Brasília; nome, e-mail e endereço dos clientes ficam de fora). 1.381 pedidos de dez/2025 a dez/2026.

## Modelo

Esquema estrela: `fVendas` (itens de pedido) liga em `fPedidos` e `dProdutos`; `fPedidos`, `fDespesas`, `fEstoque` e `fAvaliacoes` ligam em `dCalendario`. O filtro de data chega aos itens pelo pedido (`dCalendario → fPedidos → fVendas`), sem caminho ambíguo.

## DAX em destaque

- **Receita e CMV** com `SUMX` linha a linha e `CALCULATE` tirando pedidos cancelados.
- **Resultado líquido**: lucro bruto + frete cobrado − custo do frete − despesas operacionais.
- **Variação mensal** com `DATEADD` e **acumulado no ano** com `TOTALYTD`.
- **Entregas no prazo** e **prazo médio** com `DATEDIFF` sobre os pedidos entregues.

Todas as 24 medidas ficam na tabela `_Medidas`, organizadas em pastas:

| Medida | Pasta |
| --- | --- |
| Receita | Vendas |
| CMV | Vendas |
| Lucro bruto | Vendas |
| Margem bruta % | Vendas |
| Pedidos | Vendas |
| Ticket médio | Vendas |
| Unidades vendidas | Vendas |
| Receita mês anterior | Vendas |
| Variação mensal % | Vendas |
| Receita acumulada no ano | Vendas |
| Participação na receita % | Vendas |
| Frete cobrado | Finanças |
| Custo do frete | Finanças |
| Despesas operacionais | Finanças |
| Resultado líquido | Finanças |
| Margem líquida % | Finanças |
| Taxa de cancelamento % | Operação |
| Entregas no prazo % | Operação |
| Prazo médio de entrega (dias) | Operação |
| Nota média | Operação |
| Estoque atual (un.) | Estoque |
| Produtos abaixo do mínimo | Estoque |
| Falta para o mínimo (un.) | Estoque |
| Giro de estoque | Estoque |

## Como abrir

1. Instale o [Power BI Desktop](https://aka.ms/pbidesktopstore) (gratuito, Windows).
2. Abra o arquivo `NexoVendas.pbip`.
3. Na primeira abertura, clique em **Atualizar** para carregar os dados da pasta `dados`.
4. Se você baixou o projeto em outra pasta, ajuste o parâmetro `PastaDados` em **Transformar dados > Gerenciar parâmetros** (caminho da pasta `dados`, terminado em `\`).

O projeto está no formato **Power BI Project (.pbip)**: o modelo fica em TMDL e o relatório em PBIR, arquivos de texto versionáveis no Git.

## Estrutura

```
NexoVendas.pbip
NexoVendas.SemanticModel/   modelo, consultas Power Query e medidas DAX (TMDL)
NexoVendas.Report/          páginas e visuais (PBIR)
dados/                  arquivos CSV usados pelo modelo
scripts/                preparação dos dados em Python
```

Autor: Marcelo Falcão · [github.com/Naturo777](https://github.com/Naturo777)
