
from pathlib import Path
import polars as pl

# Project folders
BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"

# Create processed folder
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

# Select purchase file specifically
purchase_file = RAW_DIR / "purchases.csv"

if not purchase_file.exists():
    print("purchases.csv not found!")
    raise SystemExit(1)

# Read purchase data
df = pl.read_csv(purchase_file)

print("Original rows:", df.height)

# Remove duplicate rows
df = df.unique()

# Remove rows with missing values
df = df.drop_nulls()

print("Cleaned rows:", df.height)

# Save cleaned data
output_file = PROCESSED_DIR / "cleaned_purchases.csv"
df.write_csv(output_file)

print("Saved successfully:", output_file)
print(df)

