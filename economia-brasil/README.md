# Economia brasileira (Power BI)

Relatório de conjuntura com inflação, juros, câmbio e desemprego de dez/2016 a nov/2026, com séries oficiais do Banco Central (SGS) e do IBGE.

![Página inicial do relatório](../imagens/economia-brasil.webp)

## Perguntas que o relatório responde

- A inflação está acima ou abaixo da meta?
- Qual é o juro real hoje, depois de descontar a inflação?
- Como desemprego e dólar evoluíram nos últimos 10 anos?

## Páginas

1. **Panorama**
2. **Inflação**
3. **Juros, câmbio e emprego**

## Dados

Séries do SGS do Banco Central: IPCA mensal (433), IPCA 12 meses (13522), Selic meta (432, último valor de cada mês), taxa de desocupação da PNAD Contínua (24369) e dólar comercial médio mensal (3698), gravadas em `dados/indicadores_bcb.csv`. O script `scripts/atualizar_bcb.py` baixa a janela dos últimos 10 anos da API (limite da própria API) e regrava o arquivo; depois é só clicar em Atualizar no Power BI. A meta de inflação do CMN entra como uma tabela pequena.

## Modelo

Uma tabela `fIndicadores` em formato longo (Data, Indicador, Valor) liga na `dCalendario`. Cada indicador vira medida com filtro no nome da série, e as medidas de último dado ignoram o mês selecionado.

## DAX em destaque

- **Último dado disponível** de cada indicador, independente do mês selecionado.
- **Juro real** = (1 + Selic) / (1 + IPCA 12 meses) − 1.
- **Inflação acumulada no período** com `PRODUCTX`, compondo o IPCA mês a mês.
- Cada indicador no seu próprio gráfico: nada de dois eixos com escalas diferentes.

Todas as 15 medidas ficam na tabela `_Medidas`, organizadas em pastas:

| Medida | Pasta |
| --- | --- |
| IPCA mensal | Inflação |
| IPCA 12 meses | Inflação |
| Meta de inflação | Inflação |
| Inflação acumulada no período | Inflação |
| Selic | Juros |
| Juro real | Juros |
| Desemprego | Emprego |
| Dólar | Câmbio |
| IPCA 12 meses (último) | Último dado |
| Selic (último) | Último dado |
| Juro real (último) | Último dado |
| Desemprego (último) | Último dado |
| Dólar (último) | Último dado |
| Mês do último IPCA | Último dado |
| IPCA acima da meta (p.p.) | Inflação |

## Como abrir

1. Instale o [Power BI Desktop](https://aka.ms/pbidesktopstore) (gratuito, Windows).
2. Abra o arquivo `EconomiaBrasil.pbip`.
3. Na primeira abertura, clique em **Atualizar** para carregar os dados da pasta `dados`.
4. Se você baixou o projeto em outra pasta, ajuste o parâmetro `PastaDados` em **Transformar dados > Gerenciar parâmetros** (caminho da pasta `dados`, terminado em `\`).

O projeto está no formato **Power BI Project (.pbip)**: o modelo fica em TMDL e o relatório em PBIR, arquivos de texto versionáveis no Git.

## Estrutura

```
EconomiaBrasil.pbip
EconomiaBrasil.SemanticModel/   modelo, consultas Power Query e medidas DAX (TMDL)
EconomiaBrasil.Report/          páginas e visuais (PBIR)
dados/                  arquivos CSV usados pelo modelo
scripts/                preparação dos dados em Python
```

Autor: Marcelo Falcão · [github.com/Naturo777](https://github.com/Naturo777)
