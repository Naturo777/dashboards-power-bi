"""Baixa as séries do Banco Central (SGS) e grava dados/indicadores_bcb.csv para o Power BI.

Uso: python atualizar_bcb.py [pasta_dados]
Rode em uma rede com acesso a api.bcb.gov.br. A API aceita no máximo 10 anos por consulta.
"""
import csv
import json
import sys
import urllib.request
from datetime import date
from pathlib import Path

SERIES = [(433, "IPCA mensal", "mensal"), (13522, "IPCA 12 meses", "mensal"), (432, "Selic meta", "diaria"),
          (24369, "Desemprego", "mensal"), (3698, "Dólar", "mensal")]


def buscar(codigo: int, inicio: date, fim: date) -> list[dict]:
    url = (f"https://api.bcb.gov.br/dados/serie/bcdata.sgs.{codigo}/dados?formato=json"
           f"&dataInicial={inicio:%d/%m/%Y}&dataFinal={fim:%d/%m/%Y}")
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0", "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


def main() -> None:
    pasta = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / "dados"
    hoje = date.today()
    inicio = date(hoje.year - 10, hoje.month, 1)
    linhas = []
    for codigo, nome, freq in SERIES:
        mensal: dict[str, float] = {}
        for r in buscar(codigo, inicio, hoje):
            d, m, a = r["data"].split("/")
            mensal[f"{a}-{m}-01"] = float(r["valor"])  # série diária: fica o último valor do mês
        linhas += [(k, nome, v) for k, v in sorted(mensal.items())]
        print(f"{nome}: {len(mensal)} meses")
    pasta.mkdir(parents=True, exist_ok=True)
    with open(pasta / "indicadores_bcb.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["data", "indicador", "valor"])
        w.writerows(linhas)
    print("gravado em", pasta / "indicadores_bcb.csv")


if __name__ == "__main__":
    main()
