import matplotlib.pyplot as plt
import seaborn as sns
from dataloader import load_data

df = load_data()

if df is not None:
    sns.set_style("darkgrid")

    plt.figure(figsize=(10, 8))

    top_products = (
        df.groupby("Description")["Quantity"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )

    sns.barplot(
        x=top_products.values,  # X ekseninin değerleri
        y=top_products.index,  # Y ekseninin değerleri
        palette="magma",  # Renk paleti
        hue=top_products.index,  # Uyarı almamak için hue parametresi
        legend=False,  # Gereksiz lejantı gizle
    )

    plt.title("Top Distributions)", fontsize=14)  # Grafiğin başlığı

    plt.xlabel("Quantity Sum")  # X ekseninin başlığı

    plt.ylabel("Categorical Labels")  # Y ekseninin başlığı

    plt.tight_layout()  # Grafiğin düzenli görünmesini sağlar

    plt.show()
