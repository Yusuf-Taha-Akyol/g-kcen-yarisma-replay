from src.database import list_tables, get_table_columns, count_rows, fetch_sample_rows


def main():
    print("=== UAV Replay Analyzer - SQLite Read Test ===")

    tables = list_tables()
    print(f"\nTables: {tables}")

    table_name = "Rotalar"

    columns = get_table_columns(table_name)
    print(f"\nColumns in {table_name}: {columns}")

    total_rows = count_rows(table_name)
    print(f"\nTotal rows in {table_name}: {total_rows}")

    sample_rows = fetch_sample_rows(table_name, limit=5)
    print("\nSample rows:")
    for row in sample_rows:
        print(row)


if __name__ == "__main__":
    main()
