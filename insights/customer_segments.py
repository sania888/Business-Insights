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
    return f"data:image/png;base64,{base64.b64encode(buffer.read()).decode('utf-8')}"


#High-value customers
def high_value_customers(df, top_n=10):
    high_value = df.groupby("Customer Name")[["Sales", "Profit"]].sum()
    top = high_value.sort_values(by="Sales", ascending=False).head(top_n)

    plt.figure(figsize=(10, 6))
    sns.barplot(x=top["Sales"], y=top.index, palette="YlGnBu", hue=top.index, legend=False)
    plt.title("Top High-Value Customers by Sales")
    plt.xlabel("Total Sales")
    plt.tight_layout()

    return {
        "insight": f"💰 Top {top_n} customers by sales:\n\n{top.to_string()}",
        "graph": generate_base64_plot()
    }


#Frequent Buyers
def frequent_buyers(df, top_n=10):
    counts = df["Customer Name"].value_counts().head(top_n)

    plt.figure(figsize=(10, 6))
    sns.barplot(x=counts.values, y=counts.index, palette="Blues_r", hue=counts.index, legend=False)
    plt.title("Most Frequent Buyers")
    plt.xlabel("Number of Orders")
    plt.tight_layout()

    return {
        "insight": f"🔄 Top {top_n} customers with most orders:\n\n{counts.to_string()}",
        "graph": generate_base64_plot()
    }

#Low-Profit Customers
def low_profit_customers(df, bottom_n=10):
    profits= df.groupby("Customer Name")["Profit"].sum()
    bottom = profits.sort_values().head(bottom_n)

    plt.figure(figsize=(10, 6))
    sns.barplot(x=bottom.values, y=bottom.index, palette="Reds", hue=bottom.index, legend=False)
    plt.title("Customers with Lowest Profit Contribution")
    plt.xlabel("Total Profit")
    plt.tight_layout()

    return {
        "insight": f"📉 Customers with least profit generated:\n\n{bottom.to_string()}",
        "graph": generate_base64_plot()
    }

def analyze_customer_segments(df):
    return {
        "high_value": high_value_customers(df),
        "frequent": frequent_buyers(df),
        "low_profit": low_profit_customers(df)
    }

if __name__ == "__main__":
    df = pd.read_csv("data/retail_data.csv", encoding="ISO-8859-1")
    df["Profit Margin"] = df["Profit"] / df["Sales"]

    result = analyze_customer_segments(df)
    for key, value in result.items():
        print(f"\n🧠 Insight ({key}):\n{value['insight']}")
        
        # ✅ Show the graph only if it's a matplotlib Figure object
        graph = value["graph"]
        if hasattr(graph, "show"):
            graph.show()  # Shows the plot instead of saving
