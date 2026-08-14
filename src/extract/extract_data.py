import pandas as pd
from pathlib import Path


RAW_DIR = Path("data/raw")
PROCESSED_DIR = Path("data/processed")


def extract_data():
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

    files = [
        "customers.csv",
        "products.csv",
        "orders.csv"
    ]

    for file in files:
        input_file = RAW_DIR / file
        output_file = PROCESSED_DIR / file

        df = pd.read_csv(input_file)

        print(f"Extracted: {file}")
        print(f"Rows: {len(df)}")

        df.to_csv(output_file, index=False)

        print(f"Saved: {output_file}")
        print("-" * 40)


if __name__ == "__main__":
    extract_data()