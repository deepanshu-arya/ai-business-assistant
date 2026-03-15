import pandas as pd

def analyze_sales_data(file):

    df = pd.read_csv(file)

    # calculate revenue
    df["revenue"] = df["quantity"] * df["price"]

    total_revenue = df["revenue"].sum()

    top_product = (
        df.groupby("product")["quantity"]
        .sum()
        .sort_values(ascending=False)
        .index[0]
    )

    total_quantity = df["quantity"].sum()

    return {
        "total_revenue": float(total_revenue),
        "top_product": top_product,
        "total_quantity": int(total_quantity)
    }