import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
import warnings
warnings.simplefilter(action='ignore', category=FutureWarning)


OUTPUT_DIR = "public"
os.makedirs(OUTPUT_DIR, exist_ok=True)

#ensuring the "Profit Margin" column exists
def enrich_profit_margin(df):
    if "Profit Margin" not in df.columns:
        # Load Data
        df["Profit Margin"] = df["Profit"] / df["Sales"]
    return df


# 1. 📉 Low margin but high sales
def low_margin_high_sales(df, threshold=0.05):
    df = enrich_profit_margin(df)
    filtered = df[(df["Sales"] > 500) & (df["Profit Margin"] < threshold)]

    plt.figure(figsize=(10, 6))
    sns.scatterplot(data=filtered, x="Sales", y="Profit Margin", hue="Category")
    plt.title("High Sales, Low Profit Margin")
    plt.xlabel("Sales")
    plt.ylabel("Profit Margin")
    plt.tight_layout()

    graph_path = os.path.join(OUTPUT_DIR, "low_margin_high_sales.png")
    plt.savefig(graph_path)
    plt.close()

    return {
        "insight": f"💡 {len(filtered)} products have high sales but low profit margins. Consider revisiting pricing.",
        "graph": "low_margin_high_sales.png"
    }


# 2. 🏆 Top selling subcategories
def top_selling_subcategories(df):
    top_subcats = df.groupby("Sub-Category")["Quantity"].sum().sort_values(ascending=False).head(5)

    plt.figure(figsize=(8, 5))
    sns.barplot(x=top_subcats.values, y=top_subcats.index, palette="crest")
    plt.title("Top Selling Sub-Categories")
    plt.xlabel("Total Quantity Sold")
    plt.ylabel("Sub-Category")
    plt.tight_layout()

    graph_path = os.path.join(OUTPUT_DIR, "top_selling_subcategories.png")
    plt.savefig(graph_path)
    plt.close()

    return {
        "insight": f"🏆 Top-selling sub-categories based on quantity:\n{top_subcats.to_string()}",
        "graph": "top_selling_subcategories.png"
    }


# 3. 📈 High profit margin categories
def focus_high_profit(df):
    high_profit_items = df[df["Profit Margin"] > 0.4].groupby("Category")["Profit"].sum()

    plt.figure(figsize=(8, 5))
    high_profit_items.plot(kind="bar", color="darkgreen")
    plt.title("High Profit Margin Categories")
    plt.xlabel("Category")
    plt.ylabel("Total Profit")
    plt.tight_layout()

    graph_path = os.path.join(OUTPUT_DIR, "high_profit_categories.png")
    plt.savefig(graph_path)
    plt.close()

    return {
        "insight": f"📈 Categories with high profit margin potential:\n{high_profit_items.to_string()}",
        "graph": "high_profit_categories.png"
    }


# 4. 🔍 Discount strategy vs profit
def discount_analysis(df):
    discounted = df[df["Discount"] > 0]
    avg_profit = discounted["Profit"].mean()

    plt.figure(figsize=(8, 5))
    sns.histplot(discounted["Profit"], bins=30, kde=True, color="orange")
    plt.title("Profit Distribution for Discounted Items")
    plt.xlabel("Profit")
    plt.ylabel("Frequency")
    plt.tight_layout()

    graph_path = os.path.join(OUTPUT_DIR, "discount_profit_distribution.png")
    plt.savefig(graph_path)
    plt.close()

    return {
        "insight": f"🔍 Discounted items have an average profit of ${avg_profit:.2f}. Monitor your discount strategy.",
        "graph": "discount_profit_distribution.png"
    }


# ✨ Main wrapper
def get_basic_recommendations(df):
    insights = []
    graphs = []

    for func in [
        low_margin_high_sales,
        top_selling_subcategories,
        focus_high_profit,
        discount_analysis
    ]:
        result = func(df)
        insights.append(result["insight"])
        graphs.append(result["graph"])

    return {
        "insight": "\n\n".join(insights),
        "graphs": graphs
    }


# 📦 Test standalone
if __name__ == "__main__":
    df = pd.read_csv("data/retail_data.csv", encoding="ISO-8859-1")
    result = get_basic_recommendations(df)
    print(result["insight"])
    print("🖼️ Graphs generated:", result["graphs"])
