def sales_analysis_prompt(data: str):
    return [
        {
            "role": "system",
            "content": (
                "You are a senior business analyst. "
                "Analyze business data and return clear, actionable insights. "
                "Avoid generic advice. Use numbers when possible."
            )
        },
        {
            "role": "user",
            "content": f"Analyze the following sales data and give insights:\n{data}"
        }
    ]

def build_sales_prompt(summary):

    revenue = summary["total_revenue"]
    top_product = summary["top_product"]
    quantity = summary["total_quantity"]

    prompt = f"""
You are an AI business analyst.

Sales Data:
Total Revenue: {revenue}
Total Quantity Sold: {quantity}
Best Selling Product: {top_product}

Give 3 business recommendations to increase revenue.
"""

    return prompt

