import pandas as pd
import matplotlib.pyplot as plt
import io
from io import BytesIO
import base64
import os
import seaborn as sns

def plot_and_return_image(fig, save=False, save_path=None):
    if save and save_path:
        os.makedirs(os.path.dirname(save_path), exist_ok=True)
        fig.savefig(save_path)
        plt.close(fig)
        return {
            "message": f"✅ Graph saved at '{save_path}'",
            "graph_path": save_path,
            "graph_base64": None
        }
    else:
        buffer = io.BytesIO()
        fig.savefig(buffer, format='png')
        buffer.seek(0)
        img_str = base64.b64encode(buffer.read()).decode('utf-8')
        plt.close(fig)
        return {
            "message": "✅ Graph generated as base64.",
            "graph_path": None,
            "graph_base64": img_str
        }


def sales_by_year(df):
    df['Order Date'] = pd.to_datetime(df['Order Date'])
    df['Year'] = df['Order Date'].dt.year
    sales_by_year = df.groupby('Year')['Sales'].sum().reset_index()

    fig, ax = plt.subplots(figsize=(8, 5))
    sns.barplot(x='Year', y='Sales', data=sales_by_year, ax=ax, palette="Blues")
    ax.set_title("Sales by Year")
    plt.tight_layout()

    # Return correct format
    buffer = io.BytesIO()
    fig.savefig(buffer, format='png')
    buffer.seek(0)
    img_str = base64.b64encode(buffer.read()).decode('utf-8')
    plt.close(fig)
    
    return {
    "type": "visual",
    "insight": "📈 Sales trend by year generated.",
    "graph": img_str
}




def sales_by_month(df):
    df['Order Date'] = pd.to_datetime(df['Order Date'])
    df['Month'] = df['Order Date'].dt.month
    sales_by_month = df.groupby('Month')['Sales'].sum().reset_index()

    fig, ax = plt.subplots(figsize=(8, 5))
    sns.barplot(x='Month', y='Sales', data=sales_by_month, ax=ax, palette="Oranges")
    ax.set_title("Sales by Month")
    plt.tight_layout()

    buffer = io.BytesIO()
    fig.savefig(buffer, format='png')
    buffer.seek(0)
    img_str = base64.b64encode(buffer.read()).decode('utf-8')
    plt.close(fig)
    return {
        "type": "visual",
        "graph": img_str,
        "insight": "This shows how sales vary throughout the year across months."
    }



def sales_by_city(df):
    sales_by_city = df.groupby('City')['Sales'].sum().reset_index().sort_values(by='Sales', ascending=False).head(10)

    fig, ax = plt.subplots(figsize=(10, 6))
    sns.barplot(y='City', x='Sales', data=sales_by_city, ax=ax, palette="Purples")
    ax.set_title("Top 10 Cities by Sales")
    plt.tight_layout()

    buffer = io.BytesIO()
    fig.savefig(buffer, format='png')
    buffer.seek(0)
    img_str = base64.b64encode(buffer.read()).decode('utf-8')
    plt.close(fig)
    return {
        "type": "visual",
        "graph": img_str,
        "insight": f"City with highest sales: {sales_by_city.iloc[0]['City']}"
    }



def sales_by_country(df):
    sales_by_country = df.groupby('Country')['Sales'].sum().reset_index().sort_values(by='Sales', ascending=False)

    fig, ax = plt.subplots(figsize=(10, 5))
    sns.barplot(x='Country', y='Sales', data=sales_by_country, ax=ax, palette="BuGn")
    ax.set_title("Sales by Country")
    plt.xticks(rotation=45)
    plt.tight_layout()

    buffer = io.BytesIO()
    fig.savefig(buffer, format='png')
    buffer.seek(0)
    img_str = base64.b64encode(buffer.read()).decode('utf-8')
    plt.close(fig)
    return {
        "type": "visual",
        "graph": img_str,
        "insight": f"Country with highest sales: {sales_by_country.iloc[0]['Country']}"
    }



def sales_by_category(df):
    sales_by_category = df.groupby('Category')['Sales'].sum().reset_index()

    fig, ax = plt.subplots(figsize=(7, 5))
    sns.barplot(x='Category', y='Sales', data=sales_by_category, ax=ax, palette="Set2")
    ax.set_title("Sales by Product Category")
    plt.tight_layout()

    buffer = io.BytesIO()
    fig.savefig(buffer, format='png')
    buffer.seek(0)
    img_str = base64.b64encode(buffer.read()).decode('utf-8')
    plt.close(fig)
    return {
        "type": "visual",
        "graph": img_str,
        "insight": "This shows how different product categories contribute to overall sales."
    }



def sales_by_subcategory(df):
    sales_by_subcat = df.groupby('Sub-Category')['Sales'].sum().reset_index().sort_values(by='Sales', ascending=False)

    fig, ax = plt.subplots(figsize=(10, 6))
    sns.barplot(y='Sub-Category', x='Sales', data=sales_by_subcat, ax=ax, palette="coolwarm")
    ax.set_title("Sales by Sub-Category")
    plt.tight_layout()

    buffer = io.BytesIO()
    fig.savefig(buffer, format='png')
    buffer.seek(0)
    img_str = base64.b64encode(buffer.read()).decode('utf-8')
    plt.close(fig)
    return {
        "type": "visual",
        "graph": img_str,
        "insight": f"Top Sub-Category: {sales_by_subcat.iloc[0]['Sub-Category']} with ₹{sales_by_subcat.iloc[0]['Sales']:.2f} in sales."
    }



# For direct testing
if __name__ == "__main__":

    df = pd.read_csv("data/retail_data.csv", encoding="ISO-8859-1")
    print(sales_by_year(df)["insight"])
    print(sales_by_month(df)["insight"])
    print(sales_by_city(df)["insight"])
    print(sales_by_category(df)["insight"])
    print(sales_by_subcategory(df)["insight"])
