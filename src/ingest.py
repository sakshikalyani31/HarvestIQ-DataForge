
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


def ingest_msp_data():
    """Combine monthly MSP CSV files into one Parquet file."""

    files = sorted(RAW_DIR.glob("MSP_soybean_*.csv"))

    if not files:
        raise FileNotFoundError(
            "No monthly MSP soybean CSV files found!"
        )

    print("Monthly MSP files found:", len(files))

    output_file = PROCESSED_DIR / "msp_soybean.parquet"

    csv_pattern = (RAW_DIR / "MSP_soybean_*.csv").as_posix()
    parquet_path = output_file.as_posix()

    con = duckdb.connect()

    try:
        con.execute(
            f"""
            COPY (
                SELECT *
                FROM read_csv_auto(
                    '{csv_pattern}',
                    union_by_name = true
                )
            )
            TO '{parquet_path}'
            (FORMAT PARQUET);
            """
        )

        total_rows = con.execute(
            f"SELECT COUNT(*) FROM read_parquet('{parquet_path}')"
        ).fetchone()[0]

        print("Total MSP records:", total_rows)
        print("Parquet file saved:", output_file)

    finally:
        con.close()


if __name__ == "__main__":
    setup_folders()
    check_environment()
    ingest_msp_data()

