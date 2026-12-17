"""Converte os dados do dashboard de danos climáticos (dados.json) em tabelas para o Power BI."""
import json, sys
from pathlib import Path
import pandas as pd

d = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
out = Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
met = d["metricas"]
df = pd.DataFrame(d["linhas"], columns=["ano", "estacao", "uf", "tipo", *met])
df["estacao"] = df["estacao"].map(dict(enumerate(d["estacoes"])))
df["uf"] = df["uf"].map(dict(enumerate(d["ufs"])))
df["tipo"] = df["tipo"].map(dict(enumerate(d["tipos"])))
df["desabrigados_desalojados"] = df["desabrigados"] + df["desalojados"]
df.drop(columns=["danos_materiais", "prejuizo_publico", "prejuizo_privado"]).to_csv(out / "desastres.csv", index=False)

pd.DataFrame({"uf": d["ufs"], "regiao": [d["regiao_da_uf"][u] for u in d["ufs"]]}).to_csv(out / "estados.csv", index=False)
pd.DataFrame({"tipo": d["tipos"], "grupo": [d["grupo_do_tipo"][t] for t in d["tipos"]]}).to_csv(out / "tipos.csv", index=False)
pd.DataFrame({"estacao": d["estacoes"], "ordem": range(1, len(d["estacoes"]) + 1),
              "meses": ["dez a fev", "mar a mai", "jun a ago", "set a nov"]}).to_csv(out / "estacoes.csv", index=False)
top = pd.DataFrame(d["top_mortos"] + d["top_danos"]).drop_duplicates(subset=["data", "municipio", "tipo"])
top["data"] = pd.to_datetime(top["data"], format="%d/%m/%Y").dt.date
top.to_csv(out / "eventos_extremos.csv", index=False)
print(len(df), "linhas;", int(df["ocorrencias"].sum()), "ocorrências;", int(df["mortos"].sum()), "mortes;",
      f"R$ {df['danos_economicos'].sum() / 1e9:,.1f} bi")
print(df.groupby("estacao")["ocorrencias"].sum().to_dict())
