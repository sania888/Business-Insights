# profit_analysis.py

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from io import BytesIO
import base64
import warnings
warnings.simplefilter(action='ignore', category=FutureWarning)



def generate_base64_plot():
    buffer = BytesIO()
    plt.savefig(buffer, format="png", bbox_inches="tight")
    plt.close()
    buffer.seek(0)
    img_base64 = base64.b64encode(buffer.read()).decode("utf-8")
    return f"data:image/png;base64,{img_base64}"


# 📉 1. Sub-Category with Lowest Profit Margin
def lowest_profit_margin(df):
    if "Profit Margin" not in df.columns:
        df["Profit Margin"] = df["Profit"] / df["Sales"]

    margin_df = df.groupby("Sub-Category")[["Profit", "Sales"]].sum()
    margin_df["Profit Margin"] = margin_df["Profit"] / margin_df["Sales"]
    margin_df = margin_df.sort_values("Profit Margin")

    lowest = margin_df.index[0]
    value = margin_df.iloc[0]["Profit Margin"]

    # Plot
    plt.figure(figsize=(10, 6))
    sns.barplot(x=margin_df["Profit Margin"], y=margin_df.index, palette="coolwarm", hue=margin_df.index, legend=False)
    plt.title("Profit Margin by Sub-Category")
    plt.xlabel("Profit Margin")
    plt.tight_layout()

    base64_graph = generate_base64_plot()

    return {
        "insight": f"📉 The sub-category with the **lowest profit margin** is **'{lowest}'** with a margin of **{value:.2%}**.",
        "graph": base64_graph
    }


# 🚀 2. Products with High Profit Potential
def high_profit_potential(df, top_n=5):
    if "Profit Margin" not in df.columns:
        df["Profit Margin"] = df["Profit"] / df["Sales"]
    

    df_filtered = df[df["Profit Margin"] > 0.3]
    df_top = df_filtered.sort_values("Profit Margin", ascending=False).head(top_n)

    # Plot
    plt.figure(figsize=(10, 6))
    sns.barplot(x="Profit Margin", y="Product Name", data=df_top, palette="viridis", hue="Product Name", legend=False)
    plt.title("Top Products with High Profit Potential")
    plt.xlabel("Profit Margin")
    plt.ylabel("Product")
    plt.tight_layout()

    base64_graph = generate_base64_plot()

    summary = df_top[["Product Name", "Sales", "Profit Margin"]].to_string(index=False)

    return {
        "insight": f"🚀 Top {top_n} products with high profit potential:\n\n{summary}",
        "graph": base64_graph
    }


# ✨ Test independently
if __name__ == "__main__":
    df = pd.read_csv("data/retail_data.csv", encoding="ISO-8859-1")
    res1 = lowest_profit_margin(df)
    print(res1["insight"])
    print("📊 Graph in base64 format (truncated):", res1["graph"][:100], "...")

    print("\n" + "=" * 60 + "\n")

    res2 = high_profit_potential(df)
    print(res2["insight"])
    print("📊 Graph in base64 format (truncated):", res2["graph"][:100], "...")
