# revenue_analysis.py

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import io
import base64

# 📈 Revenue by Category
def highest_revenue_category(df):
    category_sales = df.groupby("Category")["Sales"].sum().sort_values(ascending=False)
    top_category = category_sales.idxmax()
    revenue = category_sales.max()

    # Plot (in-memory)
    plt.figure(figsize=(8, 5))
    sns.barplot(x=category_sales.values, y=category_sales.index, color="skyblue")
    plt.title("Revenue by Product Category")
    plt.xlabel("Total Sales")
    plt.ylabel("Category")
    plt.tight_layout()

    # Save to memory, not file
    buf = io.BytesIO()
    plt.savefig(buf, format='png')
    plt.close()
    buf.seek(0)
    encoded_image = base64.b64encode(buf.read()).decode('utf-8')
    image_data = f"data:image/png;base64,{encoded_image}"

    return {
        "insight": f"💰 The **'{top_category}'** category generates the **highest revenue**: **${revenue:,.2f}**.",
        "graph": image_data
    }

# Test independently
if __name__ == "__main__":
    df = pd.read_csv("data/retail_data.csv", encoding="ISO-8859-1")
    result = highest_revenue_category(df)
    print(result["insight"])
    # You can display result["graph"] inside an HTML <img> tag in frontend
