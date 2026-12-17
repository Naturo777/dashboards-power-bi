# Danos climáticos no Brasil por estação do ano (Power BI)

Versão em Power BI do meu [dashboard web de danos climáticos](https://naturo777.github.io/dashboard-desastres-clima/): 67 mil ocorrências de desastres climáticos reconhecidas pela Defesa Civil entre 2000 e 2025, analisadas por estação do ano.

![Página inicial do relatório](../imagens/danos-climaticos.webp)

## Perguntas que o relatório responde

- Em que estação do ano acontecem mais desastres, e qual delas mata mais?
- Que tipo de desastre domina cada estação (seca no inverno, enxurradas no verão)?
- Quais estados e regiões concentram as ocorrências, as mortes e os prejuízos?
- Quais foram os eventos mais graves do período?

## Páginas

1. **Visão geral**
2. **Estações e tipos**
3. **Estados e regiões**
4. **Eventos extremos**

## Dados

Base oficial do Atlas Digital de Desastres no Brasil (Sedec/MIDR e Ceped/UFSC), tratada no pipeline em Python do dashboard web: 76 mil registros limpos, classificados por estação e agregados por ano, estação, estado e tipo. A subsidência do solo em Maceió fica de fora, por não ser um evento climático. O script `scripts/exportar_clima.py` converte esse resultado em tabelas para o Power BI.

## Modelo

Esquema estrela: `fDesastres` liga em `dEstados` (com a região), `dTipos` (com o grupo: climatológico, meteorológico, hidrológico, geológico) e `dEstacoes`, ordenada de verão a primavera. `fEventosExtremos` guarda os eventos mais graves.

## DAX em destaque

- **Participação da estação** com `REMOVEFILTERS` na dimensão de estações.
- **Estação com mais ocorrências** e **estação mais letal** com `TOPN`, que devolvem o nome da estação para os cartões.
- Cores fixas por estação, as mesmas do dashboard web: a cor segue a estação em qualquer filtro.
- Barras 100% empilhadas que mostram como cada tipo de desastre se divide entre as estações.

Todas as 12 medidas ficam na tabela `_Medidas`, organizadas em pastas:

| Medida | Pasta |
| --- | --- |
| Ocorrências | Totais |
| Mortes | Totais |
| Desabrigados e desalojados | Totais |
| Pessoas afetadas | Totais |
| Danos econômicos | Totais |
| Danos por ocorrência | Totais |
| Participação da estação % | Estações |
| Participação nas mortes % | Estações |
| Estação com mais ocorrências | Estações |
| Estação mais letal | Estações |
| Anos no período | Totais |
| Ocorrências por ano | Totais |

## Como abrir

1. Instale o [Power BI Desktop](https://aka.ms/pbidesktopstore) (gratuito, Windows).
2. Abra o arquivo `DanosClimaticos.pbip`.
3. Na primeira abertura, clique em **Atualizar** para carregar os dados da pasta `dados`.
4. Se você baixou o projeto em outra pasta, ajuste o parâmetro `PastaDados` em **Transformar dados > Gerenciar parâmetros** (caminho da pasta `dados`, terminado em `\`).

O projeto está no formato **Power BI Project (.pbip)**: o modelo fica em TMDL e o relatório em PBIR, arquivos de texto versionáveis no Git.

## Estrutura

```
DanosClimaticos.pbip
DanosClimaticos.SemanticModel/   modelo, consultas Power Query e medidas DAX (TMDL)
DanosClimaticos.Report/          páginas e visuais (PBIR)
dados/                  arquivos CSV usados pelo modelo
scripts/                preparação dos dados em Python
```

Autor: Marcelo Falcão · [github.com/Naturo777](https://github.com/Naturo777)
