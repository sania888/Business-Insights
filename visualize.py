import pandas as pd
from insights.trend_analysis import (
    sales_by_year, sales_by_month, sales_by_city,
    sales_by_country, sales_by_category, sales_by_subcategory
)
from insights.revenue_insights import highest_revenue_category
from insights.profit_analysis import lowest_profit_margin, high_profit_potential
from insights.recommendations import get_basic_recommendations
from insights.discount_effectiveness import discount_vs_profit, profit_by_discount_range
from insights.customer_segments import analyze_customer_segments
from insights.shipping_efficiency import shipping_efficiency

# Load data
df = pd.read_csv("data/retail_data.csv", encoding="ISO-8859-1")
df["Profit Margin"] = df["Profit"] / df["Sales"]

def run_visual_insight(choice):
    try:
        if choice == 1:
            return sales_by_year(df)            
        elif choice == 2:
            return sales_by_month(df)
        elif choice == 3:
            return sales_by_city(df)
        elif choice == 4:
            return sales_by_country(df)
        elif choice == 5:
            return sales_by_category(df)
        elif choice == 6:
            return sales_by_subcategory(df)
        elif choice == 7:
            return highest_revenue_category(df)
        elif choice == 8:
            return lowest_profit_margin(df)
        elif choice == 9:
            return high_profit_potential(df)
        elif choice == 10:
            return get_basic_recommendations(df)
        elif choice == 11:
            return discount_vs_profit(df)
        elif choice == 12:
            return profit_by_discount_range(df)
        elif choice == 13:
            return analyze_customer_segments(df)["high_value"]
        elif choice == 14:
            return shipping_efficiency(df)
        else:
            return {"insight": "❌ Invalid choice.", "graph": None}
    except Exception as e:
        return {"insight": f"❌ Error generating insight: {e}", "graph": None}
