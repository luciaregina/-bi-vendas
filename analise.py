import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import os

os.makedirs("assets", exist_ok=True)

df = pd.read_csv("data/vendas.csv", parse_dates=["data"])
df_ok = df[df["status"] == "Entregue"].copy()

plt.rcParams.update({
    "figure.facecolor": "#ffffff",
    "axes.facecolor": "#f8f9fa",
    "axes.grid": True,
    "grid.color": "#e0e0e0",
    "grid.linestyle": "--",
    "grid.linewidth": 0.6,
    "font.family": "DejaVu Sans",
    "axes.spines.top": False,
    "axes.spines.right": False,
})

CORES = ["#4F46E5", "#0EA5E9", "#10B981", "#F59E0B", "#EF4444"]

# 1 - Receita mensal
df_ok["mes"] = df_ok["data"].dt.to_period("M")
receita_mensal = df_ok.groupby("mes")["receita"].sum().reset_index()
receita_mensal["mes_str"] = receita_mensal["mes"].astype(str)

fig, ax = plt.subplots(figsize=(10, 4))
ax.bar(receita_mensal["mes_str"], receita_mensal["receita"] / 1000, color=CORES[0], width=0.6, zorder=3)
ax.set_title("Receita Mensal (R$ mil)", fontsize=13, fontweight="bold", pad=12)
ax.set_xlabel("Mês")
ax.set_ylabel("Receita (R$ mil)")
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"R$ {x:.0f}k"))
plt.xticks(rotation=45, ha="right", fontsize=8)
plt.tight_layout()
plt.savefig("assets/receita_mensal.png", dpi=120, bbox_inches="tight")
plt.close()

# 2 - Receita por categoria
receita_cat = df_ok.groupby("categoria")["receita"].sum().sort_values(ascending=True)
fig, ax = plt.subplots(figsize=(7, 4))
bars = ax.barh(receita_cat.index, receita_cat.values / 1000, color=CORES[:len(receita_cat)], zorder=3)
ax.set_title("Receita por Categoria (R$ mil)", fontsize=13, fontweight="bold", pad=12)
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"R$ {x:.0f}k"))
for bar, val in zip(bars, receita_cat.values):
    ax.text(bar.get_width() + 5, bar.get_y() + bar.get_height() / 2,
            f"R$ {val/1000:.0f}k", va="center", fontsize=8, color="#374151")
plt.tight_layout()
plt.savefig("assets/receita_categoria.png", dpi=120, bbox_inches="tight")
plt.close()

# 3 - Receita por canal
receita_canal = df_ok.groupby("canal")["receita"].sum()
fig, ax = plt.subplots(figsize=(5, 5))
wedges, texts, autotexts = ax.pie(
    receita_canal.values,
    labels=receita_canal.index,
    autopct="%1.1f%%",
    colors=CORES,
    startangle=140,
    pctdistance=0.75,
)
for t in autotexts:
    t.set_fontsize(9)
ax.set_title("Distribuição por Canal", fontsize=13, fontweight="bold")
ax.set_facecolor("#ffffff")
plt.tight_layout()
plt.savefig("assets/canal.png", dpi=120, bbox_inches="tight", facecolor="white")
plt.close()

# 4 - Top 10 produtos
top_produtos = df_ok.groupby("produto")["receita"].sum().sort_values(ascending=False).head(10)
fig, ax = plt.subplots(figsize=(8, 5))
ax.bar(top_produtos.index, top_produtos.values / 1000, color=CORES[0], zorder=3)
ax.set_title("Top 10 Produtos por Receita (R$ mil)", fontsize=13, fontweight="bold", pad=12)
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"R$ {x:.0f}k"))
plt.xticks(rotation=35, ha="right", fontsize=9)
plt.tight_layout()
plt.savefig("assets/top_produtos.png", dpi=120, bbox_inches="tight")
plt.close()

# 5 - Receita por região
receita_reg = df_ok.groupby("regiao")["receita"].sum().sort_values(ascending=False)
fig, ax = plt.subplots(figsize=(7, 4))
ax.bar(receita_reg.index, receita_reg.values / 1000, color=CORES[2], zorder=3)
ax.set_title("Receita por Região (R$ mil)", fontsize=13, fontweight="bold", pad=12)
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"R$ {x:.0f}k"))
plt.tight_layout()
plt.savefig("assets/receita_regiao.png", dpi=120, bbox_inches="tight")
plt.close()

print("\n=== SUMÁRIO EXECUTIVO ===")
print(f"Total de pedidos:       {len(df):,}")
print(f"Pedidos entregues:      {len(df_ok):,} ({len(df_ok)/len(df)*100:.1f}%)")
print(f"Receita total:          R$ {df_ok['receita'].sum():,.0f}")
print(f"Ticket médio:           R$ {df_ok['receita'].mean():,.0f}")
print(f"Categoria top:          {receita_cat.idxmax()}")
print(f"Canal top:              {receita_canal.idxmax()}")
print(f"Região top:             {receita_reg.idxmax()}")
print("\nGráficos salvos em assets/")
