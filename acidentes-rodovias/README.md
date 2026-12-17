# Acidentes nas rodovias federais · 2017 a 2025 (Power BI)

Relatório sobre os 632 mil acidentes registrados pela Polícia Rodoviária Federal entre 2017 e 2025, com foco no efeito dos feriados. É a versão em Power BI do meu [dashboard web](https://naturo777.github.io/dashboard-acidentes-transito/).

![Página inicial do relatório](../imagens/acidentes-rodovias.webp)

## Perguntas que o relatório responde

- Morre mais gente por dia nas estradas em feriado prolongado do que em dia útil?
- Quais feriados são os mais letais?
- Quais causas e tipos de acidente mais matam, e em que horário?
- Como os estados se comparam?

## Páginas

1. **Visão geral**
2. **Feriados**
3. **Causas e perfil**

## Dados

Dados abertos da PRF (datatran 2017–2025), tratados com `scripts/exportar_prf.py`: remoção de duplicados, padronização de texto e um calendário de feriados nacionais fixos e móveis, com a Páscoa calculada em Python. Cada feriado conta a janela inteira do feriadão.

## Modelo

Uma tabela fato (`fAcidentes`, um acidente por linha, lida direto do CSV compactado) e a `dCalendario`, que traz o feriado e o tipo de dia (feriado prolongado, fim de semana ou dia útil).

## DAX em destaque

- **Mortes por dia** normaliza pelo número de dias do filtro, para comparar janelas de tamanhos diferentes.
- **Diferença vs dia útil %** usa `REMOVEFILTERS` para medir cada feriado contra a média dos dias úteis do mesmo período.
- **Variação anual** com `SAMEPERIODLASTYEAR`.
- **Mortes por 100 acidentes** como índice de gravidade.

Todas as 16 medidas ficam na tabela `_Medidas`, organizadas em pastas:

| Medida | Pasta |
| --- | --- |
| Acidentes | Totais |
| Mortes | Totais |
| Feridos graves | Totais |
| Feridos | Totais |
| Acidentes com mortes | Totais |
| Mortes por 100 acidentes | Gravidade |
| Letalidade % | Gravidade |
| Dias no período | Por dia |
| Mortes por dia | Por dia |
| Acidentes por dia | Por dia |
| Mortes por dia em dia útil | Por dia |
| Diferença vs dia útil % | Por dia |
| Mortes por dia no feriado | Por dia |
| Mortes no ano anterior | Comparação |
| Variação anual de mortes % | Comparação |
| Participação nas mortes % | Comparação |

## Como abrir

1. Instale o [Power BI Desktop](https://aka.ms/pbidesktopstore) (gratuito, Windows).
2. Abra o arquivo `AcidentesRodovias.pbip`.
3. Na primeira abertura, clique em **Atualizar** para carregar os dados da pasta `dados`.
4. Se você baixou o projeto em outra pasta, ajuste o parâmetro `PastaDados` em **Transformar dados > Gerenciar parâmetros** (caminho da pasta `dados`, terminado em `\`).

O projeto está no formato **Power BI Project (.pbip)**: o modelo fica em TMDL e o relatório em PBIR, arquivos de texto versionáveis no Git.

## Estrutura

```
AcidentesRodovias.pbip
AcidentesRodovias.SemanticModel/   modelo, consultas Power Query e medidas DAX (TMDL)
AcidentesRodovias.Report/          páginas e visuais (PBIR)
dados/                  arquivos CSV usados pelo modelo
scripts/                preparação dos dados em Python
```

Autor: Marcelo Falcão · [github.com/Naturo777](https://github.com/Naturo777)
