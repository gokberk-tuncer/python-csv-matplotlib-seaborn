import matplotlib.pyplot as plt
import seaborn as sns
from dataloader import load_data

df = load_data()

if df is not None:
    sns.set_style("darkgrid")

    plt.figure(figsize=(12, 6))

    country_sales = (
        df.groupby("Country")["TotalPrice"].sum().sort_values(ascending=False).head(10)
    )  # Veri setindeki ülke verilerini gruplar ve en yüksek 10 ülkeyi seçer

    sns.barplot(
        x=country_sales.values,  # X ekseni: Ülke satışları
        y=country_sales.index,  # Y ekseni: Ülkeler
        palette="viridis",  # Renk paleti
        hue=country_sales.index,  # Uyarı almamak için hue parametresi
        legend=False,  # Gereksiz lejantı gizle
    )

    plt.title("Country Analysis (Top 10)", fontsize=14)  # Grafiğin başlığı

    plt.xlabel("Revenue (Sum)")  # X ekseninin başlığı

    plt.ylabel("Country")  # Y ekseninin başlığı

    plt.tight_layout()  # Grafiğin düzenli görünmesini sağlar

    plt.show()
