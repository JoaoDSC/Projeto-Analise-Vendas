import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

PASTA = Path(__file__).resolve().parents[1]
DADOS = PASTA / "data"
GRAFICOS = PASTA / "outputs" / "graficos"

GRAFICOS.mkdir(parents=True, exist_ok=True)

sns.set_theme(style="whitegrid")

clientes = pd.read_csv(DADOS / "clientes.csv")
produtos = pd.read_csv(DADOS / "produtos.csv")
vendas = pd.read_csv(DADOS / "vendas.csv")

vendas["data_venda"] = pd.to_datetime(vendas["data_venda"])

print("Dados carregados com sucesso!")
print("\nInformações das vendas:")
print(vendas.info())
print("\nValores ausentes:")
print(vendas.isnull().sum())

vendas = vendas.drop_duplicates()
vendas = vendas.dropna()

vendas["quantidade"] = vendas["quantidade"].astype(int)
vendas["mes"] = vendas["data_venda"].dt.month
vendas["ano"] = vendas["data_venda"].dt.year

dados = vendas.merge(clientes, on="cliente_id")
dados = dados.merge(produtos, on="produto_id")
faturamento = dados["valor_total"].sum()
total_vendas = dados["venda_id"].nunique()
itens_vendidos = dados["quantidade"].sum()
ticket_medio = faturamento / total_vendas

print("\n===== INDICADORES GERAIS =====")
print(f"Faturamento: R$ {faturamento:,.2f}")
print(f"Total de vendas: {total_vendas}")
print(f"Itens vendidos: {itens_vendidos}")
print(f"Ticket médio: R$ {ticket_medio:,.2f}")

produtos_vendidos = (
    dados.groupby("produto")["quantidade"]
    .sum()
    .sort_values(ascending=False)
)
print("\n===== PRODUTOS MAIS VENDIDOS =====")
print(produtos_vendidos.head(10))

faturamento_categoria = (
    dados.groupby("categoria")["valor_total"]
    .sum()
    .sort_values(ascending=False)
)
print("\n===== FATURAMENTO POR CATEGORIA =====")
print(faturamento_categoria)

faturamento_mensal = (
    dados.groupby("mes")["valor_total"]
    .sum()
)
print("\n===== FATURAMENTO MENSAL =====")
print(faturamento_mensal)
plt.figure(figsize=(10, 5))

sns.lineplot(
    x=faturamento_mensal.index,
    y=faturamento_mensal.values,
    marker="o"
)
plt.title("Faturamento Mensal")
plt.xlabel("Mês")
plt.ylabel("Faturamento (R$)")
plt.tight_layout()
plt.savefig(GRAFICOS / "faturamento_mensal.png")
plt.close()
plt.figure(figsize=(10, 6))

sns.barplot(
    x=produtos_vendidos.head(10).values,
    y=produtos_vendidos.head(10).index
)
plt.title("10 Produtos Mais Vendidos")
plt.xlabel("Quantidade Vendida")
plt.ylabel("Produto")
plt.tight_layout()
plt.savefig(GRAFICOS / "produtos_mais_vendidos.png")
plt.close()
plt.figure(figsize=(10, 5))
sns.barplot(
    x=faturamento_categoria.index,
    y=faturamento_categoria.values
)
plt.title("Faturamento por Categoria")
plt.xlabel("Categoria")
plt.ylabel("Faturamento (R$)")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig(GRAFICOS / "faturamento_categoria.png")
plt.close()

dados.to_csv(
    PASTA / "data" / "dados_analisados.csv",
    index=False
)
print("\nAnálise finalizada com sucesso!")
print("Gráficos salvos na pasta outputs/graficos.")
