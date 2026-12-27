
from pathlib import Path
import csv
import duckdb

PROJECT_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = PROJECT_DIR / "data" / "raw"
PROCESSED_DIR = PROJECT_DIR / "data" / "processed"

DB_FILE = PROCESSED_DIR / "week2_raw.duckdb"
LOG_FILE = PROCESSED_DIR / "load_log.csv"


def load_monthly_files():
    files = sorted(RAW_DIR.glob("MSP_soybean_*.csv"))

    if len(files) != 12:
        raise ValueError(
            f"Expected 12 monthly files, found {len(files)}"
        )

    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

    con = duckdb.connect(str(DB_FILE))
    log_rows = []

    try:
        # Rebuild only the dedicated Week 2 raw table.
        con.execute("DROP TABLE IF EXISTS raw_msp_transactions")

        for index, file in enumerate(files):
            file_path = str(file.resolve())

            original_count = con.execute(
                "SELECT COUNT(*) FROM read_csv_auto(?)",
                [file_path]
            ).fetchone()[0]

            if index == 0:
                con.execute(
                    """
                    CREATE TABLE raw_msp_transactions AS
                    SELECT *, ? AS source_file
                    FROM read_csv_auto(?)
                    """,
                    [file.name, file_path]
                )
            else:
                con.execute(
                    """
                    INSERT INTO raw_msp_transactions BY NAME
                    SELECT *, ? AS source_file
                    FROM read_csv_auto(?)
                    """,
                    [file.name, file_path]
                )

            loaded_count = con.execute(
                """
                SELECT COUNT(*)
                FROM raw_msp_transactions
                WHERE source_file = ?
                """,
                [file.name]
            ).fetchone()[0]

            set_aside = original_count - loaded_count

            log_rows.append({
                "file": file.name,
                "original_rows": original_count,
                "loaded_rows": loaded_count,
                "set_aside_rows": set_aside,
                "difference": original_count - loaded_count - set_aside
            })

            print(
                f"{file.name}: "
                f"original={original_count}, "
                f"loaded={loaded_count}, "
                f"set_aside={set_aside}"
            )

        with open(LOG_FILE, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(
                f,
                fieldnames=[
                    "file",
                    "original_rows",
                    "loaded_rows",
                    "set_aside_rows",
                    "difference"
                ]
            )
            writer.writeheader()
            writer.writerows(log_rows)

        print("\nTotal original rows:",
              sum(r["original_rows"] for r in log_rows))
        print("Total loaded rows:",
              sum(r["loaded_rows"] for r in log_rows))
        print("Total set-aside rows:",
              sum(r["set_aside_rows"] for r in log_rows))

        print("\nLoad log saved:", LOG_FILE)
        print("DuckDB database saved:", DB_FILE)

    finally:
        con.close()


if __name__ == "__main__":
    load_monthly_files()
