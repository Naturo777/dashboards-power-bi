# Os 5 maiores agentes de morte no mundo (Power BI)

Versão em Power BI do meu [dashboard web de mortalidade global](https://naturo777.github.io/dashboard-mortalidade-global/): as 5 causas que mais mataram entre 2017 e 2023 em 183 países, e a relação entre gasto público em saúde e mortalidade.

![Página inicial do relatório](../imagens/mortalidade-global.webp)

## Perguntas que o relatório responde

- Quais são os 5 maiores agentes de morte e quanto eles representam do total?
- Quais regiões e países têm a maior mortalidade, já descontada a diferença de idade da população?
- Países que gastam mais em saúde por pessoa morrem menos?
- Como a cobertura de prevenção (vacina, hipertensão controlada, cozinha limpa) varia com a renda?

## Páginas

1. **Os 5 maiores agentes**
2. **Regiões e países**
3. **Gasto e prevenção**

## Dados

Coletados pelo pipeline em Python do dashboard web nas APIs da OMS (Global Health Estimates e Global Health Observatory) e do Banco Mundial. O script `scripts/exportar_mortalidade.py` transforma o resultado em tabelas e traduz os nomes dos países para o português.

## Modelo

Cinco tabelas fato (mortes, taxas padronizadas, população, gasto em saúde e prevenção) ligadas às dimensões `dPaises` (região e grupo de renda), `dAno` e `dAgentes`.

## DAX em destaque

- **Taxa padronizada ponderada pela população**: soma a taxa dos agentes por país e ano com `SUMMARIZE` e `ADDCOLUMNS`, e pondera pela população com `LOOKUPVALUE`, em vez de fazer uma média simples entre países.
- **Mortes por todas as causas** com `REMOVEFILTERS` na dimensão de agentes, para servir de denominador.
- **Gráfico de dispersão** com o gasto em saúde em escala logarítmica, que mostra a relação negativa entre gasto e mortalidade.
- Filtros por ano, região, grupo de renda, país e agente.

Todas as 11 medidas ficam na tabela `_Medidas`, organizadas em pastas:

| Medida | Pasta |
| --- | --- |
| Mortes (todas as causas) | Mortes |
| Mortes pelos 5 agentes | Mortes |
| Parcela das mortes % | Mortes |
| População | Mortes |
| Mortes por 100 mil habitantes | Mortes |
| Taxa padronizada por idade | Mortes |
| Taxa padronizada (todas as causas) | Mortes |
| Gasto em saúde per capita (US$) | Gasto |
| Gasto em saúde % do PIB | Gasto |
| Indicador de prevenção | Prevenção |
| Países | Mortes |

## Como abrir

1. Instale o [Power BI Desktop](https://aka.ms/pbidesktopstore) (gratuito, Windows).
2. Abra o arquivo `MortalidadeGlobal.pbip`.
3. Na primeira abertura, clique em **Atualizar** para carregar os dados da pasta `dados`.
4. Se você baixou o projeto em outra pasta, ajuste o parâmetro `PastaDados` em **Transformar dados > Gerenciar parâmetros** (caminho da pasta `dados`, terminado em `\`).

O projeto está no formato **Power BI Project (.pbip)**: o modelo fica em TMDL e o relatório em PBIR, arquivos de texto versionáveis no Git.

## Estrutura

```
MortalidadeGlobal.pbip
MortalidadeGlobal.SemanticModel/   modelo, consultas Power Query e medidas DAX (TMDL)
MortalidadeGlobal.Report/          páginas e visuais (PBIR)
dados/                  arquivos CSV usados pelo modelo
scripts/                preparação dos dados em Python
```

Autor: Marcelo Falcão · [github.com/Naturo777](https://github.com/Naturo777)
