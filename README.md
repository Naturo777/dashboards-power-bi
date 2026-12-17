# Dashboards em Power BI

Seis relatórios em Power BI, no formato **Power BI Project (.pbip)**: o modelo semântico fica em TMDL e o relatório em PBIR, arquivos de texto que dá para ler, comparar e versionar no Git. Cada pasta traz os dados, os scripts em Python que prepararam as tabelas e um README com as perguntas que o relatório responde, o modelo e as medidas DAX principais.

Três são versões em Power BI dos meus dashboards web; os outros três foram feitos só para o Power BI.

## Versões dos dashboards web

| | Projeto | Dados |
|---|---|---|
| [![Danos climáticos](imagens/danos-climaticos.webp)](danos-climaticos) | **[Danos climáticos no Brasil por estação do ano](danos-climaticos)**<br>67 mil ocorrências entre 2000 e 2025. O verão concentra 31% das ocorrências e 57,5% das mortes. | Atlas Digital de Desastres (Sedec/MIDR e Ceped/UFSC) |
| [![Mortalidade global](imagens/mortalidade-global.webp)](mortalidade-global) | **[Os 5 maiores agentes de morte no mundo](mortalidade-global)**<br>183 países de 2017 a 2023, com taxa padronizada por idade ponderada pela população e a relação entre gasto em saúde e mortalidade. | OMS e Banco Mundial |
| [![Acidentes nas rodovias](imagens/acidentes-rodovias.webp)](acidentes-rodovias) | **[Acidentes nas rodovias federais](acidentes-rodovias)**<br>632 mil acidentes de 2017 a 2025, com feriados fixos e móveis no calendário. Fins de semana matam mais por dia que feriadões. | Polícia Rodoviária Federal |

## Feitos para o Power BI

| | Projeto | Dados |
|---|---|---|
| [![Nexo Eletrônicos](imagens/nexo-vendas.webp)](nexo-vendas) | **[Nexo Eletrônicos · vendas e resultado](nexo-vendas)**<br>Receita, margem, despesas, estoque e avaliações da loja virtual que desenvolvi em Django. | Base da loja Nexo (Django) |
| [![People Analytics](imagens/people-analytics.webp)](people-analytics) | **[People Analytics](people-analytics)**<br>Headcount, turnover anualizado, absenteísmo e perfil do quadro, com relacionamentos de data inativos ativados por medida. | Empresa fictícia, dados sintéticos gerados em Python |
| [![Economia brasileira](imagens/economia-brasil.webp)](economia-brasil) | **[Economia brasileira em quatro números](economia-brasil)**<br>IPCA contra a meta, Selic, juro real, desemprego e dólar de dez/2016 a nov/2026. | Banco Central do Brasil (SGS) e IBGE |

## Como abrir

1. Instale o [Power BI Desktop](https://aka.ms/pbidesktopstore) (gratuito, Windows).
2. Baixe o repositório e abra o arquivo `.pbip` da pasta do projeto.
3. Ajuste o parâmetro `PastaDados` em **Transformar dados > Gerenciar parâmetros** para o caminho da pasta `dados` no seu computador (terminado em `\`) e clique em **Atualizar**.

Autor: Marcelo Falcão · [portfólio](https://naturo777.github.io/portfolio/) · [github.com/Naturo777](https://github.com/Naturo777)
