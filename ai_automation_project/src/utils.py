from __future__ import annotations


def generate_ai_like_summary(
    total_revenue: float,
    total_orders: int,
    top_product: str,
    top_product_qty: float,
    avg_order_value: float,
) -> str:
    """Generate a rule-based AI-style business summary.

    This simulates insight generation without calling an external LLM API.
    """
    if total_revenue > 200:
        revenue_comment = "Revenue performance was strong during this reporting period."
    else:
        revenue_comment = "Revenue was moderate, suggesting room for growth in order volume or basket size."

    if avg_order_value > 40:
        order_value_comment = "Customers tended to place relatively high-value orders."
    else:
        order_value_comment = "Most orders were low to medium in value."

    summary = f"""
AI-GENERATED BUSINESS SUMMARY
-----------------------------
The dataset contains {total_orders} completed orders and generated a total revenue of {total_revenue:.2f}.
{revenue_comment}

The highest-demand product was {top_product}, with {top_product_qty:.0f} units sold.
This suggests that {top_product} should be prioritized in stock monitoring and operational planning.

The average order value was {avg_order_value:.2f}.
{order_value_comment}

Overall, the results show how automated reporting can quickly highlight sales trends, top-performing items, and operational priorities.
""".strip()

    return summary
