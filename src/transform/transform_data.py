import pandas as pd
from pathlib import Path

PROCESSED_DIR = Path("data/processed")


def transform_customers():
    file = PROCESSED_DIR / "customers.csv"
    df = pd.read_csv(file)

    # Standardize column names
    df.columns = df.columns.str.lower().str.strip()

    # Remove duplicate customers
    df = df.drop_duplicates(subset=["customer_id"])

    # Convert signup date
    df["signup_date"] = pd.to_datetime(df["signup_date"])

    return df


def transform_products():
    file = PROCESSED_DIR / "products.csv"
    df = pd.read_csv(file)

    df.columns = df.columns.str.lower().str.strip()

    # Remove duplicate products
    df = df.drop_duplicates(subset=["product_id"])

    # Ensure price is numeric
    df["price"] = pd.to_numeric(df["price"], errors="coerce")

    return df


def transform_orders():
    file = PROCESSED_DIR / "orders.csv"
    df = pd.read_csv(file)

    df.columns = df.columns.str.lower().str.strip()

    # Remove duplicate orders
    df = df.drop_duplicates(subset=["order_id"])

    # Convert data types
    df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")
    df["order_date"] = pd.to_datetime(df["order_date"])

    # Remove invalid quantities
    df = df[df["quantity"] > 0]

    return df

def transform_data():
    customers = transform_customers()
    products = transform_products()
    orders = transform_orders()
    return customers, products, orders


def main():
    customers = transform_customers()
    products = transform_products()
    orders = transform_orders()

    print("Transformation completed successfully.")
    print(f"Customers: {len(customers)} rows")
    print(f"Products: {len(products)} rows")
    print(f"Orders: {len(orders)} rows")


if __name__ == "__main__":
    main()