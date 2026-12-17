"""Gera a base de acidentes da PRF (2017-2025) e o calendário de feriados para o Power BI."""
import io, sys, zipfile
from datetime import date, timedelta
from pathlib import Path
import pandas as pd

raw, out = Path(sys.argv[1]), Path(sys.argv[2])
sys.path.insert(0, sys.argv[3])  # pasta scripts/ do dashboard, para reaproveitar o calendário de feriados
import etl  # noqa: E402

out.mkdir(parents=True, exist_ok=True)
partes = []
for z in sorted(raw.glob("datatran*.zip")):
    with zipfile.ZipFile(z) as f:
        partes.append(pd.read_csv(io.BytesIO(f.read(f.namelist()[0])), sep=";", encoding="latin1",
                                  decimal=",", low_memory=False))
df = etl.limpar(pd.concat(partes, ignore_index=True))

df["hora"] = pd.to_numeric(df["horario"].astype(str).str[:2], errors="coerce").fillna(0).astype(int)
def limpa(s):
    return s.astype(str).str.strip().replace({"nan": "Não informado", "": "Não informado", "(null)": "Não informado"})
for col in ["causa_acidente", "tipo_acidente", "classificacao_acidente", "fase_dia", "condicao_metereologica",
            "tipo_pista", "tracado_via", "municipio"]:
    df[col] = limpa(df[col])
df["municipio"] = df["municipio"].str.title()
df["br"] = pd.to_numeric(df["br"], errors="coerce").fillna(0).astype(int)
df["data"] = df["data"].dt.date
cols = ["id", "data", "hora", "uf", "br", "municipio", "causa_acidente", "tipo_acidente", "classificacao_acidente",
        "fase_dia", "condicao_metereologica", "tipo_pista", "tracado_via", "pessoas", "mortos", "feridos_graves",
        "feridos_leves", "veiculos"]
df["id"] = df["id"].astype("int64")
df = df[cols].rename(columns={"condicao_metereologica": "condicao_meteorologica", "classificacao_acidente": "classificacao"})
df.to_csv(out / "acidentes.csv.gz", index=False, compression={"method": "gzip", "mtime": 0})

# Calendário com o tipo de dia: feriado prolongado (janela do feriado), fim de semana comum ou dia útil comum
dias = pd.date_range(f"{min(etl.ANOS)}-01-01", f"{max(etl.ANOS)}-12-31").date
feriado_de = {}
for f in etl.calendario_feriados():
    for d in f["dias"]:
        feriado_de[etl.INICIO + timedelta(days=d)] = f["nome"]
cal = pd.DataFrame({"data": dias})
cal["feriado"] = cal["data"].map(feriado_de).fillna("")
cal["tipo_dia"] = cal.apply(lambda r: "Feriado prolongado" if r["feriado"] else
                            ("Fim de semana" if r["data"].weekday() >= 5 else "Dia útil"), axis=1)
cal.to_csv(out / "calendario_feriados.csv", index=False)
print(len(df), "acidentes;", int(df["mortos"].sum()), "mortes;", (out / "acidentes.csv.gz").stat().st_size // 1024, "KB")
print(cal["tipo_dia"].value_counts().to_dict())
