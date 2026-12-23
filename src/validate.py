
from pathlib import Path
import polars as pl


def validate_dataframe(df: pl.DataFrame) -> bool:
    """Check basic data quality rules."""

    required_columns = [
        "date",
        "crop",
        "purchase_price",
        "quantity"
    ]

    # Check required columns
    missing_columns = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        print("Missing columns:", missing_columns)
        return False

    # Check missing values
    if df.select(
        pl.any_horizontal(pl.all().is_null()).any()
    ).item():
        print("Validation failed: Missing values found.")
        return False

    # Check invalid prices and quantities
    if df.filter(
        (pl.col("purchase_price") <= 0) |
        (pl.col("quantity") <= 0)
    ).height > 0:
        print("Validation failed: Invalid price or quantity.")
        return False

    print("Data validation successful!")
    return True


if __name__ == "__main__":
    sample_data = pl.DataFrame({
        "date": ["2026-12-22"],
        "crop": ["Soybean"],
        "purchase_price": [4500.0],
        "quantity": [100.0]
    })

    validate_dataframe(sample_data)
