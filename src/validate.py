
from pathlib import Path
import polars as pl

# Project folders
PROJECT_DIR = Path(__file__).resolve().parent.parent
PROCESSED_DIR = PROJECT_DIR / "data" / "processed"

PURCHASE_FILE = PROCESSED_DIR / "cleaned_purchases.csv"
MSP_FILE = PROCESSED_DIR / "msp_soybean.parquet"


def validate_purchase_data():
    """Check the cleaned purchase dataset."""

    if not PURCHASE_FILE.exists():
        print("Purchase validation failed: File not found.")
        return False

    df = pl.read_csv(PURCHASE_FILE)

    if df.is_empty():
        print("Purchase validation failed: Dataset is empty.")
        return False

    print("Purchase data validation successful!")
    print("Purchase records:", df.height)
    return True


def validate_msp_data():
    """Validate MSP records while reporting missing markets as warnings."""

    if not MSP_FILE.exists():
        print("MSP validation failed: Parquet file not found.")
        return False

    df = pl.read_parquet(MSP_FILE)

    required_columns = ["TXN_DATE", "VARIETY", "QTY", "RATE", "MARKET"]

    missing_columns = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        print("MSP validation failed. Missing columns:", missing_columns)
        return False

    # Check essential fields, excluding MARKET
    essential_columns = ["TXN_DATE", "VARIETY", "QTY", "RATE"]

    for column in essential_columns:
        missing_count = df[column].null_count()

        if missing_count > 0:
            print(
                f"MSP validation failed: "
                f"{missing_count} missing values in {column}."
            )
            return False

    # Check positive quantity and rate
    if df.filter(
        (pl.col("QTY").cast(pl.Float64, strict=False) <= 0)
        | (pl.col("RATE").cast(pl.Float64, strict=False) <= 0)
        | (pl.col("QTY").cast(pl.Float64, strict=False).is_null())
        | (pl.col("RATE").cast(pl.Float64, strict=False).is_null())
    ).height > 0:
        print("MSP validation failed: Invalid quantity or rate.")
        return False

    # Report blank MARKET values as a warning
    missing_market = df.filter(
        pl.col("MARKET").is_null()
        | (pl.col("MARKET").cast(pl.String).str.strip_chars() == "")
    ).height

    print("MSP data validation successful!")
    print("Total MSP records:", df.height)

    if missing_market > 0:
        print(
            f"Warning: {missing_market} records have blank MARKET values."
        )
        print("These records will remain unassigned.")
    else:
        print("No missing MARKET values found.")

    return True


if __name__ == "__main__":
    print("HARVESTIQ DATA VALIDATION")
    print("-------------------------")

    purchase_status = validate_purchase_data()
    msp_status = validate_msp_data()

    if purchase_status and msp_status:
        print("\nValidation completed. Please review any warnings above.")
    else:
        print("\nValidation completed with errors.")

