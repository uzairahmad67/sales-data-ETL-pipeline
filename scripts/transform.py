def transform_data(df):

    df = df.drop_duplicates()

    df = df.dropna(
        subset=["order_id", "customer", "product", "price", "quantity"]
    )

    df["total_revenue"] = df["price"] * df["quantity"]

    print("Data transformed successfully!")

    return df