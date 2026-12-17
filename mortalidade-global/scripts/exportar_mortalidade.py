"""Converte os dados do dashboard de mortalidade global (dados.json) em tabelas para o Power BI."""
import json, sys
from pathlib import Path
import pandas as pd
from babel import Locale

d = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
out = Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
pt = Locale("pt", "BR").territories
REGIAO = {"EAS": "Leste da Ásia e Pacífico", "ECS": "Europa e Ásia Central", "LCN": "América Latina e Caribe",
          "MEA": "Oriente Médio e Norte da África", "NAC": "América do Norte", "SAS": "Sul da Ásia",
          "SSF": "África Subsaariana"}
RENDA = {"LIC": "Renda baixa", "LMC": "Renda média-baixa", "UMC": "Renda média-alta", "HIC": "Renda alta"}
ORDEM_RENDA = {"Renda baixa": 1, "Renda média-baixa": 2, "Renda média-alta": 3, "Renda alta": 4}

p = pd.DataFrame(d["paises"], columns=["iso3", "iso2", "nome_en", "regiao", "renda"])
p["pais"] = [pt.get(i2, n) for i2, n in zip(p["iso2"], p["nome_en"])]
p["regiao"] = p["regiao"].map(REGIAO).fillna("Outra")
p["renda"] = p["renda"].map(RENDA).fillna("Sem classificação")
p["ordem_renda"] = p["renda"].map(ORDEM_RENDA).fillna(9).astype(int)
p["pais_id"] = range(len(p))
p[["pais_id", "iso3", "pais", "regiao", "renda", "ordem_renda"]].to_csv(out / "paises.csv", index=False)

ag = [{"agente_id": 0, "agente": "Todas as causas", "grupo": "Total", "ordem": 0}]
ag += [{"agente_id": i + 1, "agente": a["nome"], "grupo": a["grupo"], "ordem": i + 1} for i, a in enumerate(d["agentes"])]
pd.DataFrame(ag).to_csv(out / "agentes.csv", index=False)

pd.DataFrame(d["mortes"], columns=["pais_id", "ano", "agente_id", "mortes"]).to_csv(out / "mortes.csv", index=False)
pd.DataFrame(d["taxas_padronizadas"], columns=["pais_id", "ano", "agente_id", "taxa_padronizada"]).to_csv(out / "taxas_padronizadas.csv", index=False)
pd.DataFrame(d["populacao"], columns=["pais_id", "ano", "populacao"]).to_csv(out / "populacao.csv", index=False)
pd.DataFrame(d["gasto_paises"], columns=["pais_id", "ano", "gasto_pct_pib", "gasto_per_capita", "gasto_pct_orcamento"]).to_csv(out / "gasto_saude.csv", index=False)
prev = []
for chave, nome in [("pcv3", "Vacina pneumocócica (PCV3) em bebês"), ("hipertensao_controlada", "Hipertensão controlada"),
                    ("combustivel_limpo", "Cozinha com combustível limpo")]:
    t = pd.DataFrame(d[chave], columns=["pais_id", "ano", "valor"]); t["indicador"] = nome; prev.append(t)
pd.concat(prev).to_csv(out / "prevencao.csv", index=False)
print(len(p), "países;", d["agentes"][0]["nome"], "...")
print(p.head(3)[["iso3", "pais", "regiao", "renda"]].to_string())
