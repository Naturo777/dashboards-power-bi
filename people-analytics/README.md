# People Analytics · Vértice Logística (Power BI)

Relatório de RH de uma empresa **fictícia** de logística, com cerca de 700 pessoas. Os dados são sintéticos, gerados em Python (`scripts/gerar_rh.py`), com padrões realistas: rotatividade maior em Operações e Atendimento, saídas concentradas no primeiro ano de casa e mais atestados no inverno.

![Página inicial do relatório](../imagens/people-analytics.webp)

## Perguntas que o relatório responde

- Como o quadro de pessoas evoluiu mês a mês?
- Quais departamentos têm a maior rotatividade, e quanto dela é voluntária?
- Por que as pessoas saem e com quanto tempo de casa?
- Qual é a taxa de absenteísmo e onde ela se concentra?

## Páginas

1. **Visão geral**
2. **Rotatividade**
3. **Absenteísmo e perfil**

## Dados

`funcionarios.csv` (histórico com admissão e desligamento de 2.129 pessoas) e `ausencias.csv` (ocorrências de ausência), jan/2022 a nov/2026. Semente fixa: o script gera sempre a mesma base.

## Modelo

`dFuncionarios` tem duas relações **inativas** com a `dCalendario` (admissão e desligamento), ativadas por `USERELATIONSHIP` em cada medida. Assim o headcount é calculado por data, sem que o filtro de mês esconda quem foi admitido antes. `fAusencias` liga em funcionários e no calendário.

## DAX em destaque

- **Headcount em uma data**: pessoas admitidas até o fim do período e ainda não desligadas, com `FILTER` e variáveis.
- **Admissões e desligamentos** com `USERELATIONSHIP` sobre relações inativas.
- **Turnover anualizado**, que compara períodos de tamanhos diferentes na mesma base de 12 meses.
- **Taxa de absenteísmo**: dias de ausência sobre os dias úteis disponíveis do quadro médio.

Todas as 16 medidas ficam na tabela `_Medidas`, organizadas em pastas:

| Medida | Pasta |
| --- | --- |
| Headcount | Quadro |
| Headcount médio | Quadro |
| Admissões | Movimentação |
| Desligamentos | Movimentação |
| Desligamentos voluntários | Movimentação |
| Saldo de contratações | Movimentação |
| Turnover % | Rotatividade |
| Turnover anualizado % | Rotatividade |
| Turnover voluntário anualizado % | Rotatividade |
| Saídas no primeiro ano % | Rotatividade |
| Salário médio | Remuneração |
| Folha mensal | Remuneração |
| Mulheres no quadro % | Quadro |
| Dias de ausência | Absenteísmo |
| Dias úteis | Absenteísmo |
| Taxa de absenteísmo % | Absenteísmo |

## Como abrir

1. Instale o [Power BI Desktop](https://aka.ms/pbidesktopstore) (gratuito, Windows).
2. Abra o arquivo `PeopleAnalytics.pbip`.
3. Na primeira abertura, clique em **Atualizar** para carregar os dados da pasta `dados`.
4. Se você baixou o projeto em outra pasta, ajuste o parâmetro `PastaDados` em **Transformar dados > Gerenciar parâmetros** (caminho da pasta `dados`, terminado em `\`).

O projeto está no formato **Power BI Project (.pbip)**: o modelo fica em TMDL e o relatório em PBIR, arquivos de texto versionáveis no Git.

## Estrutura

```
PeopleAnalytics.pbip
PeopleAnalytics.SemanticModel/   modelo, consultas Power Query e medidas DAX (TMDL)
PeopleAnalytics.Report/          páginas e visuais (PBIR)
dados/                  arquivos CSV usados pelo modelo
scripts/                preparação dos dados em Python
```

Autor: Marcelo Falcão · [github.com/Naturo777](https://github.com/Naturo777)
