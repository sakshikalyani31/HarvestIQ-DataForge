

from pathlib import Path
import polars as pl

# Project folders
BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

# Find input CSV
files = list(RAW_DIR.glob("*.csv"))

if not files:
    print("No CSV file found in data/raw!")
    raise SystemExit(1)

# Read raw data
df = pl.read_csv(files[0])

print("Original rows:", df.height)

# Remove duplicate rows
df = df.unique()

# Remove rows with missing essential values
df = df.drop_nulls()

print("Cleaned rows:", df.height)

# Save cleaned data
output_file = PROCESSED_DIR / "cleaned_purchases.csv"
df.write_csv(output_file)

print("Saved successfully:", output_file)
print(df)
