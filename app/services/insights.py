def generate_business_insights(summary):

    revenue = summary["total_revenue"]
    top_product = summary["top_product"]
    quantity = summary["total_quantity"]

    insight = f"""
    Business Summary:

    Total Revenue: {revenue}
    Total Quantity Sold: {quantity}
    Best Selling Product: {top_product}

    Recommendation:
    Increase stock of {top_product}.
    Consider promoting it to boost revenue further.
    """

    return insight