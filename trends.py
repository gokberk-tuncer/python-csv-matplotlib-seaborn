import matplotlib.pyplot as plt
import seaborn as sns
from dataloader import load_data

df = load_data()

if df is not None:
    plt.figure(figsize=(12, 6))

    monthly_sales = df.groupby(df["InvoiceDate"].dt.to_period("M"))[
        "TotalPrice"
    ].sum()  # data frame içindeki tarih verisini ay sonuna göre gruplar

    sns.lineplot(
        x=monthly_sales.index.to_timestamp(),  # X ekseni: Datetime objeleri
        y=monthly_sales.values,  # Y ekseni: Float değerler
        marker="o",  # Data point marker (veri noktası işareti)
        color="coral",
        linewidth=2.5,
    )

    plt.title("Time Series Aggregation", fontsize=14)

    plt.xlabel("Date (DatetimeIndex)")

    plt.ylabel("Total Sales (Float64)")

    plt.tight_layout()

    plt.show()
