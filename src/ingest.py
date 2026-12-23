
from pathlib import Path
import duckdb
import polars as pl

# Project directory
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Data directories
RAW_DIR = PROJECT_DIR / "data" / "raw"
PROCESSED_DIR = PROJECT_DIR / "data" / "processed"

def setup_folders():
    """Create required data folders."""
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    print("HarvestIQ folders are ready!")

def check_environment():
    """Check installed data libraries."""
    print("HarvestIQ environment check")
    print("---------------------------")
    print("DuckDB version:", duckdb.__version__)
    print("Polars version:", pl.__version__)
    print("Python data environment is ready!")

if __name__ == "__main__":
    setup_folders()
    check_environment()