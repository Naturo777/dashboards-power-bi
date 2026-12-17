"""Gera a base de RH de uma empresa FICTÍCIA ("Vértice Logística") para o projeto de People Analytics.

Os dados são sintéticos e seguem padrões realistas: rotatividade maior em Operações e Atendimento,
desligamentos concentrados no primeiro ano de casa, salários por cargo e nível, e absenteísmo
com sazonalidade (mais atestados no inverno). Semente fixa: o resultado é sempre o mesmo.
"""
import sys
from datetime import date, timedelta
from pathlib import Path
import numpy as np
import pandas as pd

out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
rng = np.random.default_rng(2026)
INICIO, FIM = date(2022, 1, 1), date(2026, 11, 30)

# departamento: (headcount inicial, rotatividade anual, cargos [(cargo, salário base, peso)])
DEPTOS = {
    "Operações":       (230, 0.38, [("Auxiliar de Logística", 2100, 6), ("Conferente", 2600, 3), ("Operador de Empilhadeira", 3000, 2), ("Supervisor de Operações", 5200, 1)]),
    "Atendimento":     (90, 0.42, [("Atendente", 1950, 6), ("Analista de Atendimento", 3200, 2), ("Coordenador de Atendimento", 5800, 1)]),
    "Comercial":       (60, 0.26, [("Executivo de Vendas", 4500, 4), ("Analista Comercial", 4200, 2), ("Gerente Comercial", 11000, 1)]),
    "Tecnologia":      (45, 0.18, [("Desenvolvedor", 7800, 4), ("Analista de Dados", 6900, 2), ("Analista de Suporte", 3800, 2), ("Gerente de TI", 15000, 1)]),
    "Financeiro":      (30, 0.12, [("Assistente Financeiro", 2900, 3), ("Analista Financeiro", 5600, 3), ("Controller", 12500, 1)]),
    "Recursos Humanos": (18, 0.14, [("Assistente de RH", 2800, 2), ("Analista de RH", 5100, 3), ("Gerente de RH", 12000, 1)]),
    "Frota":           (55, 0.24, [("Motorista", 3300, 6), ("Mecânico", 3600, 2), ("Coordenador de Frota", 6200, 1)]),
}
UNIDADES = [("Rio de Janeiro", 0.45), ("São Paulo", 0.35), ("Belo Horizonte", 0.20)]
NIVEIS = [("Júnior", 1.0, 0.5), ("Pleno", 1.3, 0.35), ("Sênior", 1.65, 0.15)]
MOTIVOS_VOL = ["Proposta de outra empresa", "Insatisfação com salário", "Mudança de cidade", "Insatisfação com a liderança", "Retorno aos estudos"]
MOTIVOS_INV = ["Desempenho abaixo do esperado", "Reestruturação", "Fim de contrato de experiência", "Falta grave"]

def escolhe(itens, pesos):
    p = np.array(pesos, float); return itens[rng.choice(len(itens), p=p / p.sum())]

def novo(mat, depto, admissao):
    cargos = DEPTOS[depto][2]
    cargo, base, _ = escolhe(cargos, [c[2] for c in cargos])
    lider = cargo.split()[0] in ("Supervisor", "Coordenador", "Gerente", "Controller")
    nivel, mult, _ = ("Sênior", 1.0, 0) if lider else escolhe(NIVEIS, [n[2] for n in NIVEIS])
    mult = 1.0 if lider else dict((n[0], n[1]) for n in NIVEIS)[nivel]
    idade = int(np.clip(rng.normal(33 if not lider else 41, 8), 18, 64))
    nasc = admissao - timedelta(days=365 * idade + int(rng.integers(0, 365)))
    modal = "Presencial" if depto in ("Operações", "Frota") else escolhe(["Presencial", "Híbrido", "Remoto"], [0.35, 0.45, 0.2] if depto == "Tecnologia" else [0.5, 0.4, 0.1])
    return dict(matricula=f"VT{mat:05d}", departamento=depto, cargo=cargo, nivel=nivel,
                genero=escolhe(["Feminino", "Masculino"], [0.38, 0.62] if depto in ("Operações", "Frota") else [0.55, 0.45]),
                data_nascimento=nasc, data_admissao=admissao, unidade=escolhe([u[0] for u in UNIDADES], [u[1] for u in UNIDADES]),
                modalidade=modal, salario=round(base * mult * rng.uniform(0.92, 1.12), -1),
                avaliacao=int(np.clip(round(rng.normal(3.6, 0.8)), 1, 5)))

pessoas, mat = [], 1
for depto, (hc, _, _) in DEPTOS.items():
    for _ in range(hc):  # quadro já existente em jan/2022, admitido nos anos anteriores
        p = novo(mat, depto, INICIO - timedelta(days=int(rng.exponential(900)) + 1)); pessoas.append(p); mat += 1

ativos = {p["matricula"]: p for p in pessoas}
dia = INICIO
while dia <= FIM:  # simula mês a mês: desligamentos e reposição com crescimento de ~6% ao ano
    fim_mes = (pd.Timestamp(dia) + pd.offsets.MonthEnd(0)).date()
    for depto, (hc0, rot, _) in DEPTOS.items():
        quadro = [p for p in ativos.values() if p["departamento"] == depto]
        for p in quadro:
            meses_casa = (dia - p["data_admissao"]).days / 30.4
            risco = rot / 12 * (1.9 if meses_casa < 12 else 0.85) * (1.35 if p["avaliacao"] <= 2 else 1) * (1.25 if p["nivel"] == "Júnior" else 1)
            risco *= 1.3 if dia.month in (1, 2) else 1  # pico de saídas no início do ano
            if rng.random() < risco:
                saida = dia + timedelta(days=int(rng.integers(0, (fim_mes - dia).days + 1)))
                vol = rng.random() < (0.35 if p["avaliacao"] <= 2 else 0.68)
                p["data_desligamento"] = saida
                p["tipo_desligamento"] = "Voluntário" if vol else "Involuntário"
                p["motivo_desligamento"] = escolhe(MOTIVOS_VOL, [5, 4, 1, 2, 1]) if vol else escolhe(MOTIVOS_INV, [4, 2, 3, 1])
                del ativos[p["matricula"]]
        anos = (dia - INICIO).days / 365
        alvo = int(hc0 * (1.06 ** anos))
        atual = sum(1 for p in ativos.values() if p["departamento"] == depto)
        for _ in range(max(0, alvo - atual)):
            adm = dia + timedelta(days=int(rng.integers(0, (fim_mes - dia).days + 1)))
            p = novo(mat, depto, adm); pessoas.append(p); ativos[p["matricula"]] = p; mat += 1
    dia = fim_mes + timedelta(days=1)

func = pd.DataFrame(pessoas)
for c in ("data_desligamento", "tipo_desligamento", "motivo_desligamento"):
    if c not in func: func[c] = None
func = func[["matricula", "departamento", "cargo", "nivel", "genero", "data_nascimento", "data_admissao",
             "data_desligamento", "tipo_desligamento", "motivo_desligamento", "unidade", "modalidade", "salario", "avaliacao"]]
func.to_csv(out / "funcionarios.csv", index=False)

# Absenteísmo: ocorrências de ausência por funcionário, com mais atestados em jun-ago (inverno)
aus = []
for p in pessoas:
    ini = max(p["data_admissao"], INICIO)
    fim = p["data_desligamento"] if isinstance(p.get("data_desligamento"), date) else FIM
    d = ini
    taxa = {"Operações": 0.9, "Atendimento": 1.0, "Frota": 0.7}.get(p["departamento"], 0.45)
    while d <= fim:
        n = rng.poisson(taxa * (1.4 if d.month in (6, 7, 8) else 1) / 1.0 / 12 * 1.0)
        for _ in range(n):
            dd = d + timedelta(days=int(rng.integers(0, 28)))
            if dd > fim or dd > FIM: continue
            tipo = escolhe(["Atestado médico", "Falta injustificada", "Licença"], [0.68, 0.22, 0.10])
            dias = int(rng.integers(1, 4)) if tipo != "Licença" else int(rng.integers(3, 15))
            aus.append(dict(data=dd, matricula=p["matricula"], tipo=tipo, dias=dias))
        d = (pd.Timestamp(d) + pd.offsets.MonthBegin(1)).date()
pd.DataFrame(aus).sort_values("data").to_csv(out / "ausencias.csv", index=False)

ativos_fim = func["data_desligamento"].isna().sum()
print(len(func), "pessoas no histórico;", ativos_fim, "ativas em", FIM, ";", len(aus), "ausências")
print(func.groupby(func["data_desligamento"].notna())["tipo_desligamento"].value_counts(dropna=False).to_dict())
