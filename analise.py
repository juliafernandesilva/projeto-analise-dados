import pandas as pd
import matplotlib.pyplot as plt

# Carregar dados
df = pd.read_csv("vendas.csv")

# Converter data
df["data"] = pd.to_datetime(df["data"])

# Total de vendas
total = df["valor"].sum()
print("Total de vendas:", total)

# Vendas por produto
vendas_produto = df.groupby("produto")["valor"].sum()
print("\nVendas por produto:\n", vendas_produto)

# Cliente que mais comprou
cliente_top = df.groupby("id_cliente")["valor"].sum().idxmax()
print("\nCliente que mais comprou:", cliente_top)

# Vendas por dia
vendas_dia = df.groupby("data")["valor"].sum()
print("\nVendas por dia:\n", vendas_dia)

# Gráfico
vendas_produto.plot(kind="bar")
plt.title("Vendas por Produto")
plt.ylabel("Valor")
plt.xlabel("Produto")
plt.tight_layout()
plt.show()