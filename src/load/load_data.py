import pandas as pd
from pathlib import Path
import psycopg2

PROCESSED_DIR = Path("data/processed")


def load_data(customers, products, orders):
    print("Loading data...")

    print(f"Customers: {len(customers)} rows")
    print(f"Products: {len(products)} rows")
    print(f"Orders: {len(orders)} rows")

    # Save transformed data
    customers.to_csv(PROCESSED_DIR / "customers_clean.csv", index=False)
    products.to_csv(PROCESSED_DIR / "products_clean.csv", index=False)
    orders.to_csv(PROCESSED_DIR / "orders_clean.csv", index=False)

    # PostgreSQL connection
    conn = psycopg2.connect(
        host="localhost",
        port=5432,
        database="ecommerce_db",
        user="postgres",
        password="Vicky@123"
    )

    cursor = conn.cursor()

    # Load products into PostgreSQL
    for _, row in products.iterrows():
        cursor.execute(
            """
            INSERT INTO products
            (product_id, product_name, category, price)
            VALUES (%s, %s, %s, %s)
            ON CONFLICT (product_id)
            DO UPDATE SET
                product_name = EXCLUDED.product_name,
                category = EXCLUDED.category,
                price = EXCLUDED.price;
            """,
            (
                row["product_id"],
                row["product_name"],
                row["category"],
                row["price"]
            )
        )

    conn.commit()

    cursor.close()
    conn.close()

    print("Products loaded into PostgreSQL successfully!")
    print("Data loaded successfully.")