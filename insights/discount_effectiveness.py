import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
from io import BytesIO
import base64

def generate_base64_plot():
    buffer = BytesIO()
    plt.savefig(buffer, format="png", bbox_inches="tight")
    plt.close()
    buffer.seek(0)
    img_base64 = base64.b64encode(buffer.read()).decode("utf-8")
    return f"data:image/png;base64,{img_base64}"


OUPUT_DIR = "public"
os.makedirs(OUPUT_DIR, exist_ok=True)

def discount_vs_profit(df):
    plt.figure(figsize=(8, 5))
    sns.scatterplot(x="Discount", y="Profit", data=df, hue="Category", alpha=0.6)
    plt.title("Discount vs Profit")
    plt.xlabel("Discount")
    plt.ylabel("Profit")
    plt.axhline(0, linestyle="--", color="gray")
    plt.tight_layout()

    base64_graph = generate_base64_plot()

    return {
        "insight": "📉 This scatter plot shows how profit varies across discount levels and categories. You can identify which discounts lead to losses.",
        "graph": base64_graph  # return current figure for display
    }

# 🧠 Insight 2: Average Profit by Discount Bucket
def profit_by_discount_range(df):
    df["Discount Bucket"] = pd.cut(df["Discount"], bins=[-0.01, 0, 0.1, 0.2, 0.3, 0.5, 1.0])
    avg_profit = df.groupby("Discount Bucket")["Profit"].mean().reset_index()

    plt.figure(figsize=(8, 5))
    sns.barplot(x="Discount Bucket", y="Profit", data=avg_profit, palette="magma", hue="Discount Bucket", legend=False)
    plt.title("Avg Profit by Discount Range")
    plt.xticks(rotation=45)
    plt.tight_layout()

    base64_graph = generate_base64_plot()

    return {
        "insight": "📊 This chart shows the **average profit** for each discount range. Helps identify the sweet spot where profit isn't hurt.",
        "graph": base64_graph
    }

# ✨ Run test
if __name__ == "__main__":
    df = pd.read_csv("data/retail_data.csv", encoding="ISO-8859-1")
    df["Profit Margin"] = df["Profit"] / df["Sales"]
    
    result1 = discount_vs_profit(df)
    print(result1["insight"])
    print("📊 Graph preview (truncated):", result1["graph"][:100], "...")

    print("\n" + "="*50 + "\n")

    result2 = profit_by_discount_range(df)
    print(result2["insight"])
    print("📊 Graph preview (truncated):", result2["graph"][:100], "...")
