# insights/__init__.py

from .trend_analysis import (
    sales_by_month,
    sales_by_year,
    sales_by_city,
    sales_by_country,
    sales_by_category,
    sales_by_subcategory
)

from .revenue_insights import highest_revenue_category

from .profit_analysis import (
    lowest_profit_margin,
    high_profit_potential
)

from .recommendations import (
    low_margin_high_sales,
    top_selling_subcategories,
    focus_high_profit,
    discount_analysis,
    get_basic_recommendations
)

from .customer_segments import (
    high_value_customers,
    frequent_buyers,
    low_profit_customers,
    analyze_customer_segments
)

from .discount_effectiveness import (
    discount_vs_profit,
    profit_by_discount_range
)

from .inventory_turnover import get_inventory_turnover

from .shipping_efficiency import shipping_efficiency
