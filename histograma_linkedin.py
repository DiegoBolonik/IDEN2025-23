import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("ideb_sc_2023_2025.csv", sep=";", decimal=",", encoding="utf-8-sig")
d = (df["variacao_ideb"] * 10).round().astype(int)  # variação em décimos
contagem = d.value_counts().reindex(range(d.min(), d.max() + 1), fill_value=0)
cores = ["red" if i < 0 else "gray" if i == 0 else "green" for i in contagem.index]

plt.rcParams.update({"font.size": 16})
fig, ax = plt.subplots(figsize=(9, 9))
ax.bar(contagem.index / 10, contagem.values, width=0.085, color=cores, alpha=0.75)
mediana = df["variacao_ideb"].median()
ax.axvline(mediana, color="black", linestyle="--",
           label=f"mediana: {mediana:+.1f}".replace(".", ","))
ax.set(xlabel="variação do Ideb (pontos)", ylabel="número de municípios")
ax.xaxis.set_major_formatter(lambda v, _: f"{v:.1f}".replace(".", ","))
ax.spines[["top", "right"]].set_visible(False)
ax.legend(frameon=False)
fig.suptitle("Quanto mudou o Ideb nos municípios de SC?", fontsize=21, fontweight="bold")
ax.set_title(f"Anos finais, rede pública, 2023–2025\n{(d > 0).sum()} subiram, "
             f"{(d == 0).sum()} ficaram iguais, {(d < 0).sum()} caíram", fontsize=15)
fig.text(0.5, 0.015, "Fonte: Inep.", ha="center", fontsize=13)
fig.tight_layout(rect=(0, 0.04, 1, 1))
fig.savefig("histograma_linkedin.png", dpi=150)
