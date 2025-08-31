import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os


OUTPUT_DIR = "public"
os.makedirs(OUTPUT_DIR, exist_ok=True)

def get_inventory_turnover(df):
    # Group by Sub-Category or Product
    turnover_df = df.groupby("Sub-Category")[["Sales", "Quantity"]].sum()
    turnover_df["Turnover Ratio"] = turnover_df["Sales"] / turnover_df["Quantity"]
    turnover_df = turnover_df.sort_values("Turnover Ratio", ascending=False)

    # Plot
    plt.figure(figsize=(10, 6))
    sns.barplot(x="Turnover Ratio", y=turnover_df.index, data=turnover_df, palette="crest")
    plt.title("Inventory Turnover Ratio by Sub-Category")
    plt.xlabel("Inventory Turnover Ratio")
    plt.ylabel("Sub-Category")
    plt.tight_layout()

    graph_path = os.path.join(OUTPUT_DIR, "inventory_turnover.png")
    plt.savefig(graph_path)
    plt.close()

    top = turnover_df.head(5)
    return {
        "insight": f"📦 Top Sub-Categories with highest inventory turnover:\n\n{top[['Turnover Ratio']].to_string()}",
        "graph": "inventory_turnover.png"
    }

# Run independently for testing
if __name__ == "__main__":
    df = pd.read_csv("data/retail_data.csv", encoding="ISO-8859-1")
    result = get_inventory_turnover(df)
    print(result["insight"])
    print("📊 Graph saved as:", result["graph"])