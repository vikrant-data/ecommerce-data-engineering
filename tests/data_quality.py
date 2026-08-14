import psycopg2
import os
from dotenv import load_dotenv
load_dotenv()



def get_connection():
    return psycopg2.connect(
       host=os.getenv("DB_HOST"),
               port=os.getenv("DB_PORT"),
               database=os.getenv("DB_NAME"),
               user=os.getenv("DB_USER"),
               password=os.getenv("DB_PASSWORD"),
    )


def run_quality_checks():
    conn = get_connection()
    cursor = conn.cursor()

    checks = {
        "Duplicate Orders": """
            SELECT COUNT(*) - COUNT(DISTINCT order_id)
            FROM orders;
        """,

        "Missing Customer IDs": """
            SELECT COUNT(*)
            FROM orders
            WHERE customer_id IS NULL;
        """,

        "Invalid Quantities": """
            SELECT COUNT(*)
            FROM orders
            WHERE quantity <= 0;
        """,

        "Invalid Amounts": """
            SELECT COUNT(*)
            FROM orders
            WHERE total_amount < 0;
        """,

        "Missing Order Dates": """
            SELECT COUNT(*)
            FROM orders
            WHERE order_date IS NULL;
        """,

        "Missing Product Names": """
            SELECT COUNT(*)
            FROM products
            WHERE product_name IS NULL
               OR TRIM(product_name) = '';
        """,

        "Invalid Product Prices": """
            SELECT COUNT(*)
            FROM products
            WHERE price < 0;
        """,

        "Duplicate Products": """
            SELECT COUNT(*) - COUNT(DISTINCT product_id)
            FROM products;
        """
    }

    print("\nDATA QUALITY REPORT")
    print("=" * 50)

    all_passed = True

    for check_name, query in checks.items():
        cursor.execute(query)
        result = cursor.fetchone()[0]

        if result == 0:
            print(f"PASS: {check_name}")
        else:
            print(f"FAIL: {check_name} -> {result}")
            all_passed = False

    cursor.close()
    conn.close()

    print("=" * 50)

    if all_passed:
        print("All data quality checks passed!")
    else:
        print("Some data quality checks failed.")


if __name__ == "__main__":
    run_quality_checks()