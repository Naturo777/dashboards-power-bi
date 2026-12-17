"""Exporta a base da loja Nexo (SQLite do Django) para CSVs em esquema estrela."""
import sqlite3, sys
from pathlib import Path
import pandas as pd

db, out = Path(sys.argv[1]), Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)
c = sqlite3.connect(db)
TZ = "America/Sao_Paulo"

def local(s):  # o Django grava em UTC; o relatório usa o horário de Brasília
    return pd.to_datetime(s, format="mixed", utc=True).dt.tz_convert(TZ).dt.tz_localize(None)

ped = pd.read_sql("select id, codigo, uf, cidade, frete, custo_frete, status, canal, transportadora, "
                  "previsao_entrega, entregue_em, criado_em from loja_pedido", c)
ped["criado_em"] = local(ped["criado_em"])
ped["data"] = ped["criado_em"].dt.date
ped["status"] = ped["status"].map({"pago": "Pago", "separacao": "Em separação", "enviado": "Enviado",
                                   "transito": "Em trânsito", "entregue": "Entregue", "cancelado": "Cancelado"})
ped["canal"] = ped["canal"].map({"site": "Site", "whatsapp": "WhatsApp"})
ped["transportadora"] = ped["transportadora"].replace("", "Sem envio")
ped["entregue_no_prazo"] = ""
m = ped["entregue_em"].notna() & (ped["entregue_em"] != "")
ped.loc[m, "entregue_no_prazo"] = (pd.to_datetime(ped.loc[m, "entregue_em"]) <= pd.to_datetime(ped.loc[m, "previsao_entrega"])).map({True: "Sim", False: "Não"})
ped = ped.rename(columns={"id": "pedido_id", "codigo": "pedido"})
ped[["pedido_id", "pedido", "data", "uf", "cidade", "canal", "status", "transportadora", "frete", "custo_frete",
     "previsao_entrega", "entregue_em", "entregue_no_prazo"]].to_csv(out / "pedidos.csv", index=False)

itens = pd.read_sql("select id as item_id, pedido_id, produto_id, quantidade, preco_unitario, custo_unitario from loja_itempedido", c)
itens = itens.merge(ped[["pedido_id", "data"]], on="pedido_id")
itens[["item_id", "pedido_id", "produto_id", "data", "quantidade", "preco_unitario", "custo_unitario"]].to_csv(out / "itens_venda.csv", index=False)

prod = pd.read_sql("select p.id as produto_id, p.sku, p.nome as produto, c.nome as categoria, p.preco_custo, "
                   "p.preco_venda, p.estoque as estoque_atual, p.estoque_minimo from loja_produto p "
                   "join loja_categoria c on c.id = p.categoria_id", c)
prod.to_csv(out / "produtos.csv", index=False)

desp = pd.read_sql("select data, categoria, descricao, valor from loja_despesa", c)
desp["categoria"] = desp["categoria"].str.capitalize()
desp.to_csv(out / "despesas.csv", index=False)

mov = pd.read_sql("select produto_id, tipo, quantidade, saldo_apos, criado_em from loja_movimentoestoque", c)
mov["data"] = local(mov["criado_em"]).dt.date
mov["tipo"] = mov["tipo"].map({"entrada": "Entrada", "saida": "Saída"})
mov[["data", "produto_id", "tipo", "quantidade", "saldo_apos"]].to_csv(out / "movimentos_estoque.csv", index=False)

av = pd.read_sql("select produto_id, nota, criado_em from loja_avaliacao where aprovada = 1", c)
av["data"] = local(av["criado_em"]).dt.date
av[["data", "produto_id", "nota"]].to_csv(out / "avaliacoes.csv", index=False)

for f in sorted(out.glob("*.csv")):
    print(f.name, sum(1 for _ in open(f, encoding="utf-8")) - 1, "linhas")
print("periodo:", ped["data"].min(), "a", ped["data"].max())
